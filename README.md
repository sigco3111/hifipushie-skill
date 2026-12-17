# hifipushie-skill | 비인간형 3D 모델 제작·리깅

Blender와 로컬 MCP 도구 [hifipushie](https://github.com/joeleaver/hifipushie)로 4족 캐릭터를 만들고, 스킨과 제자리 동작이 들어 있는 GLB로 내보내는 제작 가이드입니다. 이 저장소에는 4족 여우의 재현 스크립트, 별도 제작한 그립혼 GLB, 두 모델을 비교할 수 있는 한국어 웹 뷰어가 있습니다.

**[웹 3D 데모 열기](https://sigco3111.github.io/hifipushie-skill/)** · [여우 GLB](fox.glb) · [그립혼 GLB](gribhorn.glb) · [설치와 MCP 연결](#설치와-mcp-연결)

## 실제 데모 화면

![공개 웹 데모에서 제자리 걷기를 재생 중인 4족 여우](demo-fox-walk.png)

**01 · 4족 여우:** 원본의 눈 홈을 없애고 별도 눈 메시를 붙인 샘플입니다. 털 무늬가 없는 회백색 모델로, 실루엣과 다리 움직임을 보기 좋습니다. [Blender 재가져오기 화면](fox-preview.png) · [눈과 머리 확대](fox-head.png)

![공개 웹 데모에서 제자리 달리기를 재생 중인 그립혼](demo-gribhorn-run.png)

**02 · 그립혼 (Gribhorn):** 짧은 뿔과 굵은 꼬리를 가진 연녹색 4족 크리처입니다. 받은 GLB를 수정하지 않고 데모에 추가했습니다. 이 저장소에는 그립혼을 재생성하는 원본 모델 정의나 빌드 스크립트가 없습니다.

## 웹 데모 사용법

1. **01 · 4족 여우** 또는 **02 · 그립혼**을 고릅니다. 로딩이 끝나면 애니메이션 버튼이 켜집니다.
2. **걷기 / 달리기**로 모델의 `Walk` / `Run` 클립을 반복 재생합니다. **일시정지**는 현재 자세를 유지합니다. 다시 동작을 누르면 처음부터 재생합니다.
3. 드래그로 회전하고, 휠이나 두 손가락으로 확대·축소합니다. **시점 복원**은 원래 카메라 각도와 거리를 되돌립니다. **GLB 다운로드**는 현재 고른 모델의 파일입니다.

웹 데모는 이미 만들어진 GLB를 표시합니다. 브라우저에서 모델을 만들거나 편집하지 않으며, 걷기와 달리기는 월드 위치를 옮기지 않습니다.

## 구현된 시스템 상세

### 여우의 원본 모델과 눈 메시

[`build_fox.py`](build_fox.py)는 고정 버전의 원본 `examples/fox.json`을 읽습니다. 원본에서 몸 표면을 깎던 눈 홈 `eye_socket.L`을 제거하고, 머리 기준 위치와 크기를 가진 눈을 `eyes` 파트로 분리합니다. 눈의 색과 거칠기는 몸과 별도이고, 눈 파트는 `neck_03`에 따라 움직입니다. 스크립트는 이 정의를 `put_model`로 작업 공간의 `fox`에 저장합니다.

### 4족 리그와 GLB 내보내기

원본 여우 JSON의 모델링 기준점만으로는 4족 스킨 리그가 만들어지지 않습니다. 스크립트가 `pelvis`를 루트로 두고 척추·목·꼬리와 좌우 앞다리·뒷다리의 7개 체인을 `rig.type="chains"`로 지정합니다. 다리는 어깨/엉덩이에서 앞·뒤 발까지 연결합니다. 인간형 Mixamo 규격이나 사람용 애니메이션 리타게팅을 사용하지 않습니다.

`export`는 OBJ를 내보냅니다. 여우 제작 스크립트는 `export_asset(..., rig=True)`로 스킨과 텍스처가 포함된 GLB를 내보냅니다. 이때 `triangles=18000`, `texture=512`, `resolution=192`, `preview=False`, `correctives=False`를 넘깁니다. 내보내기 목표와 최종 파일 수치는 아래 검증 표로 따로 확인할 수 있습니다.

### 제자리 걷기와 달리기

[`animate_fox.py`](animate_fox.py)는 내보낸 정지 GLB에 `Walk`와 `Run`을 추가합니다. 클립마다 48구간과 양 끝을 포함한 49개 키 시점을 사용합니다. 네 발의 지면 지지와 들어올리는 구간을 따로 계산하고, 앞다리와 뒷다리의 굽힘 방향을 반영한 2링크 역기구학으로 관절 회전을 계산합니다. 루트 높이와 목·꼬리 움직임을 별도로 더하고, 첫 자세를 마지막 시점에 반복해 루프를 잇습니다.

여우의 클립마다 루트 이동(높이) 1개와 관절 회전 15개 채널이 들어갑니다. 대상 GLB의 조인트 이름과 정지 변환을 전제로 하므로 임의의 다른 캐릭터에 그대로 쓰는 스크립트는 아닙니다. 그립혼 GLB에는 클립당 18개 채널이 이미 들어 있습니다.

### 샘플 전환과 로딩 상태

[`index.html`](index.html)은 선택한 모델의 `<model-viewer>` 요소를 새로 만듭니다. 이전 모델을 멈추고 재생 버튼을 잠근 다음 새 파일과 카메라 시작값을 적용합니다. `load` 이벤트가 오면 실제 들어 있는 클립만 활성화합니다. 오류나 15초 이상 지연 시 안내를 표시하고, 3D 렌더가 실패해도 직접 다운로드 링크는 남겨 둡니다.

## 기술 상세

| 구성 | 담당 |
| --- | --- |
| Python 3.12 이상, `uv` | 원본 의존성 설치, 로컬 stdio MCP 서버와 샘플 스크립트 실행 |
| hifipushie MCP, Blender | 모델 정의 저장, 메시와 스킨 생성, UV·재질 베이크와 GLB 내보내기 |
| Python 표준 라이브러리 | GLB 2.0의 JSON 및 내장 BIN 청크 읽기, float32 키 데이터·accessor·애니메이션 채널 기록 |
| HTML, CSS, JavaScript | 한국어 뷰어 UI, 샘플 선택, 상태 안내, 클립 재생 및 카메라 초기화. 680px 이하에서는 모델과 조작 패널을 세로로 배치합니다. |
| `@google/model-viewer` 4.4.0 | WebGL에서 GLB 로드·표시, 입력에 따른 카메라 회전·확대, 내장 애니메이션 재생. jsDelivr에서 읽습니다. |
| GitHub Pages | HTML·GLB·글꼴을 정적 파일로 제공. 페이지에서 MCP나 Blender를 호출하지 않습니다. |

`index.html`은 두 모델을 지원하는 메인 데모입니다. [`viewer.html`](viewer.html)은 여우 전용 간단 뷰어입니다. 메인 데모는 저장소에 동봉한 `noto-kr-demo.ttf`를 사용합니다.

## 실측과 검증 범위

| 항목 | 01 · 4족 여우 | 02 · 그립혼 |
| --- | ---: | ---: |
| 파일 | 1,210,068바이트 | 1,866,020바이트 |
| 삼각형 합계 | 18,000 | 18,000 |
| 메시별 삼각형 | 몸 17,600 / 눈 400 | 몸 16,482 / 눈 376 / 뿔 1,142 |
| 스킨 / 조인트 | 1 / 27 | 1 / 27 |
| 내장 PNG | 512×512 4장 | 1024×1024 4장 |
| 제자리 클립 | `Walk` 1.20초 / `Run` 0.64초 | `Walk` 1.20초 / `Run` 0.64초 |
| Khronos glTF Validator | 오류 0 / 경고 0 | 오류 0 / 경고 0 |

PNG는 베이스 컬러, 노멀, 오클루전·러프니스·메탈릭(ORM), 스페큘러 맵입니다. 두 GLB의 메시·스킨·클립은 파일에서 직접 읽었고, GitHub Pages에서 받은 GLB가 저장소 파일과 바이트 단위로 같은 것을 SHA-256으로 확인했습니다. 위 두 화면은 공개 데모에서 클립을 구동한 상태를 직접 캡처한 것입니다.

이전 제작 검증에서는 Blender로 여우를 다시 불러와 눈 주위의 사선·측면을 보고, 두 모델에서 각 클립 17개 시점의 스킨 변형을 확인했습니다. 이번 문서 작업에서 Blender 빌드를 다시 돌리지 않았습니다. 게임 엔진에서의 발 접촉, 루트 이동과 속도 동기화, 실기기 성능, 다른 리그에 대한 재사용은 별도 검증이 필요합니다.

## 설치와 MCP 연결

이 저장소는 여우 샘플과 재현 스크립트입니다. 실제 모델링 도구와 Claude Code 스킬은 [원본 hifipushie](https://github.com/joeleaver/hifipushie)에 있습니다. 데모 보기만 할 때는 로컬 설치가 필요 없습니다.

1. **Git, uv, Blender 4.1 이상**을 준비합니다. `uv`는 프로젝트에 필요한 Python 3.12 이상과 의존성을 설치합니다. `blender --version`으로 실행을 확인하고, PATH에 없으면 `HIFIPUSHIE_BLENDER`에 실제 실행 파일의 절대 경로를 지정합니다.
2. 아래 [재현 절차](#재현-linux에서-검증)의 고정 커밋과 `uv sync` 명령으로 `upstream/`을 준비합니다.
3. **Claude Code**에서는 `upstream/` 디렉터리에서 `claude`를 실행합니다. `.mcp.json`의 `hifipushie` 서버 연결을 승인한 뒤 `/mcp`에서 상태를 확인합니다. 원본 스킬은 `upstream/.claude/skills/hifipushie/SKILL.md`에 있습니다.
4. **다른 stdio MCP 클라이언트**에서는 아래 예시처럼 `uv`와 `upstream/`의 절대 경로를 지정합니다. 필요하면 `env`에 `HIFIPUSHIE_BLENDER`를 추가합니다. `HIFIPUSHIE_HOME`은 모델이 저장될, 쓰기 가능한 전용 경로로 정합니다.
5. 연결 확인은 읽기 전용 `guide`와 `list_models`부터 합니다. 연결 성공과 Blender 렌더 성공은 별개이므로, 렌더는 별도 테스트 모델로 확인합니다.

```json
{
  "mcpServers": {
    "hifipushie": {
      "command": "/absolute/path/to/uv",
      "args": ["--directory", "/absolute/path/to/hifipushie-skill/upstream", "run", "hifipushie-mcp"],
      "env": { "HIFIPUSHIE_HOME": "/absolute/path/to/hifipushie-models" }
    }
  }
}
```

## 복사해서 쓰는 예제 프롬프트

아래 문장을 **이 저장소와 로컬 Blender에 접근할 수 있는 에이전트**에게 붙여넣으세요. 웹 데모에 입력하는 프롬프트가 아닙니다.

### 1. 처음 설치하고 연결 확인하기

```text
이 저장소의 README에서 설치와 MCP 연결, 재현 절차를 먼저 읽어줘.
Git, uv, Blender 4.1 이상이 준비됐는지 확인하고, README의 고정 커밋에서 uv sync를 진행해줘.
Blender가 PATH에 없으면 실제 경로를 찾아 HIFIPUSHIE_BLENDER 설정을 안내해줘.
Claude Code라면 upstream에서 .mcp.json을 확인하고, 다른 클라이언트라면 stdio 설정 초안을 보여줘.
기존 MCP 설정은 덮어쓰지 말고, 신뢰 승인이나 앱 재시작이 필요하면 알려줘.
연결이 되면 guide와 list_models를 호출해. 연결과 Blender 렌더 상태를 구분해서 보고하고, 검증하지 못한 것은 표시해줘.
```

### 2. 저장소와 같은 여우를 다시 만들기

```text
README의 재현 절차대로 4족 여우를 다시 만들어줘. 기존 모델과 저장소 루트의 fox.glb는 그대로 두고, 새 HIFIPUSHIE_HOME과 출력 디렉터리를 사용해줘.
고정 커밋의 hifipushie-import 대신 build_fox.py로 예제를 불러와 눈을 별도 메시로 만들고, 몸통·목·꼬리·네 다리 리그가 있는 GLB를 내보내줘.
스킨, 내장 텍스처, Walk(1.20초), Run(0.64초)을 검사하고, 가능하면 Blender나 뷰어에서 클립을 모두 재생해줘. 최종 파일 경로, 삼각형 수, 용량과 확인하지 못한 부분을 알려줘.
```

### 3. 새 크리처 만들고 게임용 GLB로 내보내기

```text
hifipushie의 guide부터 읽고, 짧고 둥근 뿔과 굵은 꼬리가 있는 작은 4족 판타지 크리처를 만들어줘.
기존 여우 파일은 건드리지 말고, 새 모델 이름으로 정면·측면 실루엣을 잡아줘. 뼈대와 큰 덩어리부터 만들고 look과 check로 검토한 다음 관절과 눈 주위를 다듬어줘.
몸통·목·꼬리·네 다리를 별도 체인으로 정의해 export_asset으로 스킨이 든 GLB를 새 위치에 저장해줘. 18,000 삼각형과 512px 텍스처를 출발점으로 삼되 형태가 무너지면 예산을 조정하고 이유를 알려줘.
기본 내보내기가 걷기·달리기를 자동 생성한다고 가정하지 말고, 클립이 필요하면 이 모델의 리그에 맞춰 따로 제작하고 검증해줘. 최종 파일, 렌더, 수치와 엔진에서 아직 시험하지 않은 항목을 정리해줘.
```

## 재현 (Linux에서 검증)

`uv`, Git, Blender 4.1+가 필요합니다. 이 결과는 Python 3.12.16과 Blender 5.1.2로 만들었습니다. 별도의 모델 생성 API, 참조 이미지, 유료 서비스는 사용하지 않았습니다.

```sh
# 이 저장소를 복제한 뒤, 그 저장소 루트에서 실행합니다.
git clone https://github.com/joeleaver/hifipushie.git upstream
git -C upstream checkout 0e65e2517a2e8d072c0bed01fde218219ffe08d1
uv --directory upstream sync --frozen --no-dev
export HIFIPUSHIE_HOME="$PWD/.hifipushie-work"
export HIFIPUSHIE_NO_LIVE=1
# Blender가 PATH에 없으면 실제 실행 파일의 절대 경로를 지정합니다.
# export HIFIPUSHIE_BLENDER=/path/to/blender
uv --directory upstream run --no-sync python ../build_fox.py . ../output
```

- 고정 커밋의 `hifipushie-import`는 `server.import_main`이 없어 실패합니다. 스크립트는 같은 예제 JSON을 Python `put_model`로 불러옵니다.
- 원본 여우의 모델링 뼈와 내보낼 리그는 별개입니다. `rig.type="chains"`로 몸통·목·꼬리·다리를 정의한 뒤 `export_asset(..., rig=True)`를 호출합니다. `export`는 OBJ용입니다.
- 스크립트는 지정한 작업공간에 `fox`를 저장합니다. 기존 모델을 보존하려면 새 `HIFIPUSHIE_HOME`을 지정하세요. [애니메이션 스크립트](animate_fox.py)는 내보낸 GLB에 두 클립을 추가합니다. 출력 `fox.glb`에는 스킨, 텍스처, 클립이 들어 있어 다른 파일 없이 열립니다.

## 로컬에서 회전해 보기

저장소 루트에서 `python -m http.server 8000 --bind 127.0.0.1`을 실행하고 브라우저에서 `http://127.0.0.1:8000/`을 열면 Pages와 같은 [데모](index.html)를 볼 수 있습니다. 기존 [간단 뷰어](viewer.html)는 `/viewer.html`에서 열립니다. 두 뷰어 모두 jsDelivr에서 모듈을 읽습니다. Pages는 한국어 글꼴을 저장소에서, 기존 간단 뷰어는 Google Fonts에서 읽습니다. 뷰어를 열 때 인터넷 연결이 필요합니다. 뷰어에서 **걷기 / 달리기 / 일시정지**를 선택할 수 있습니다. Blender에서는 `File > Import > glTF 2.0`으로 `fox.glb`를 바로 열 수 있습니다.

## 출처

`fox.glb`와 여우 미리보기는 Joe Leaver의 hifipushie `examples/fox.json`을 바탕으로 만든 파생 샘플입니다. 원본은 MIT 저장소이며 [저작권 및 라이선스 전문](LICENSE-upstream.txt)을 동봉합니다. 별도 참조 이미지나 서드파티 모델·텍스처를 덧붙이지 않았습니다. 이 샘플을 CC0로 표기하지 않습니다. 그립혼의 별도 재배포 라이선스는 명시되지 않았습니다. 원본 도구의 MIT 라이선스를 그립혼에 자동으로 적용하지 않습니다.

Pages에 포함한 Noto Sans KR 글꼴은 데모에 쓰는 문자만 담았으며 [SIL Open Font License 1.1](OFL-noto-kr.txt)을 따릅니다.
