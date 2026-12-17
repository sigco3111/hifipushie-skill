"""Bake in-place walk and run loops into the hifipushie fox GLB."""
from __future__ import annotations

import argparse
import json
import math
from pathlib import Path
import struct


def read_glb(path):
    raw = Path(path).read_bytes()
    magic, version, size, n, kind = struct.unpack_from('<4sIIII', raw)
    if (magic, version, size, kind) != (b'glTF', 2, len(raw), 0x4E4F534A):
        raise ValueError('Expected a glTF 2.0 binary with a JSON chunk')
    doc = json.loads(raw[20:20+n])
    m, bin_kind = struct.unpack_from('<II', raw, 20+n)
    if bin_kind != 0x004E4942 or 28+n+m != size or len(doc['buffers']) != 1:
        raise ValueError('Expected a single embedded BIN chunk')
    return doc, bytearray(raw[28+n:])


def quat_x(theta):
    return (math.sin(theta/2), 0, 0, math.cos(theta/2))


def limb_angles(a, b, target, rear):
    """Two link IK in glTF Y(height)/Z(forward) with a level paw at the tip."""
    y,z = target
    l1,l2 = math.hypot(*a),math.hypot(*b)
    d0 = math.hypot(y,z)
    d = max(abs(l1-l2)+1e-5, min(d0, l1+l2-1e-5))
    u,v = y/d0,z/d0
    mid = (l1*l1-l2*l2+d*d)/(2*d)
    h = math.sqrt(max(0, l1*l1-mid*mid)) * (-1 if rear else 1)
    k = (u*mid-v*h, v*mid+u*h)
    q1 = math.atan2(k[1],k[0])-math.atan2(a[1],a[0])
    q2 = math.atan2(v*d-k[1],u*d-k[0])-math.atan2(b[1],b[0])
    q1,q2 = (math.remainder(q,2*math.pi) for q in (q1,q2))
    return q1,q2-q1,-q2


def add_gaits(path):
    path = Path(path)
    doc,data = read_glb(path)
    if doc.get('animations'):
        raise ValueError('Animate a freshly exported, static fox.glb')
    ids = {n['name']:i for i,n in enumerate(doc['nodes'])}
    def accessor(rows, kind, bounds=False):
        off = len(data)
        for row in rows:
            data.extend(struct.pack('<'+'f'*len(row), *row))
        vi = len(doc['bufferViews'])
        doc['bufferViews'].append({'buffer':0,'byteOffset':off,'byteLength':len(data)-off})
        ac = {'bufferView':vi,'componentType':5126,'count':len(rows),'type':kind}
        if bounds:
            ac.update(min=list(rows[0]),max=list(rows[-1]))
        doc['accessors'].append(ac)
        return len(doc['accessors'])-1

    def rest(name):
        n = doc['nodes'][ids[name]]
        if n.get('rotation', [0,0,0,1]) != [0,0,0,1] or 'matrix' in n:
            raise ValueError(f'Unexpected rest transform for {name}')
        return n.get('translation', [0,0,0])

    legs = ('front_L', 'front_R', 'hind_L', 'hind_R')
    doc['animations'] = []
    for name,duration,stance,stride,lift,bob,lower,phases in (
        ('Walk',1.20,0.66,0.084,0.044,0.006,0.022,(0.25,0.75,0.0,0.5)),
        ('Run',0.64,0.38,0.142,0.085,0.016,0.044,(0.48,0.57,0.02,0.15)),
    ):
        frames = 48
        anim = {'name':name,'samplers':[],'channels':[]}
        time = accessor([(duration*k/frames,) for k in range(frames+1)], 'SCALAR', bounds=True)
        tracks = {}
        def key(bone,channel,value):
            tracks.setdefault((bone,channel),[]).append(value)
        for k in range(frames+1):
            t = (k%frames)/frames
            angle = 2*math.pi*t
            body = -lower+bob*math.sin(2*angle if name=='Walk' else angle-0.6)
            x,y,z = rest('root')
            key('root','translation',(x,y+body,z))
            for leg,offset in zip(legs,phases):
                phase = (t+offset)%1
                if phase < stance:
                    fore = stride*(0.5-phase/stance)
                    up = 0
                else:
                    u = (phase-stance)/(1-stance)
                    fore = stride*(u*u*(3-2*u)-0.5)
                    up = lift*math.sin(math.pi*u)**2
                a,b = (rest(leg+end)[1:] for end in ('_02','_03'))
                target = (a[0]+b[0]+up-body, a[1]+b[1]+fore)
                for j,q in enumerate(limb_angles(a,b,target,leg.startswith('hind')),1):
                    key(f'{leg}_{j:02d}','rotation',quat_x(q))
            key('neck_01','rotation',quat_x((0.018 if name=='Walk' else 0.075)*math.sin(angle-0.4)))
            key('tail_01','rotation',quat_x((0.095 if name=='Walk' else 0.175)*math.sin(angle-0.5)))
            key('tail_02','rotation',quat_x((0.055 if name=='Walk' else 0.11)*math.sin(angle-1.3)))
        for (bone,path_),points in tracks.items():
            sampler = len(anim['samplers'])
            anim['samplers'].append({'input':time,'output':accessor(points,'VEC4' if path_=='rotation' else 'VEC3'),'interpolation':'LINEAR'})
            anim['channels'].append({'sampler':sampler,'target':{'node':ids[bone],'path':path_}})
        doc['animations'].append(anim)
    doc['buffers'][0]['byteLength'] = len(data)
    js = json.dumps(doc, ensure_ascii=True, separators=(',',':')).encode()
    js += b' '*(-len(js)%4)
    header = struct.pack('<4sIIII', b'glTF', 2, 28+len(js)+len(data), len(js), 0x4E4F534A)
    path.write_bytes(header+js+struct.pack('<II',len(data),0x004E4942)+data)


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('glb')
    add_gaits(p.parse_args().glb)
