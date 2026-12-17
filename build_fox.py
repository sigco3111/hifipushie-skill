"""Run with the hifipushie virtual environment. Requires Blender on PATH or HIFIPUSHIE_BLENDER."""
import argparse
import json
from pathlib import Path

from animate_fox import add_gaits


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("checkout", type=Path, help="Path to the pinned upstream checkout")
    p.add_argument("output", type=Path, help="Directory for the exported asset")
    args = p.parse_args()
    from hifipushie.tools_export import export_asset
    from hifipushie.tools_model import put_model

    spec = json.loads((args.checkout / "examples/fox.json").read_text())
    # Carving bowls into the body and welding the eyes produced torn-looking rims.
    # Keep the skull continuous, and export the eyes as smooth, separately skinned parts.
    spec["blobs"].pop("eye_socket.L", None)
    spec["blobs"]["eye.L"] = {
        "at": "head", "offset": [0.049, -0.066, 0.015],
        "size": [0.014, 0.015, 0.014], "part": "eyes",
    }
    spec["parts"] = {"eyes": {"color": [0.058, 0.037, 0.026],
                              "roughness": 0.30, "rig_bone": "neck_03"}}
    chains = {
        "spine": {"joints": ["pelvis", "chest"]},
        "neck": {"from": "spine", "joints": ["chest", "neck", "head", "snout"]},
        "tail": {"from": "spine", "joints": ["tail0", "tail1", "tail2", "tail3"]},
    }
    for side in ("L", "R"):
        for name, joints in (
            ("front", ("shoulder", "elbow", "fwrist", "fpaw")),
            ("hind", ("hip", "knee", "hock", "hpaw")),
        ):
            chains[f"{name}_{side}"] = {
                "from": "spine", "joints": [f"{j}.{side}" for j in joints]
            }
    spec["rig"] = {"type": "chains", "root": "pelvis", "chains": chains}
    print(put_model("fox", spec, note="Upstream fox with refined eye geometry and quadruped export rig"))
    print(export_asset("fox", str(args.output.resolve()), triangles=18000,
                       texture=512, resolution=192, preview=False,
                       rig=True, correctives=False))
    add_gaits(args.output / "fox.glb")


if __name__ == "__main__":
    main()
