# hifipushie-skill | 비인간형 리깅 GLB 샘플

[hifipushie](https://github.com/joeleaver/hifipushie)의 4족 여우 예제에서 눈 주변 메시를 정리하고 몸통·목·꼬리·네 다리용 체인 리그를 추가했습니다. GLB에 제자리 걷기와 달리기 루프를 넣어 Blender와 브라우저에서 재생을 검증했습니다. 여우 털색을 그린 완성 캐릭터가 아니라 비인간형 제작 흐름을 시험하는 샘플입니다.

![내보낸 GLB를 Blender 5.1.2에서 다시 불러온 사선 및 측면](fox-preview.png)

**[웹에서 3D 데모 열기](https://sigco3111.github.io/hifipushie-skill/)** · [GLB 다운로드](fox.glb) · [머리 확대 렌더](fox-head.png) · [빌드 스크립트](build_fox.py) · [로컬 뷰어 소스](viewer.html)

| 항목 | GLB 실측 |
| --- | --- |
| 메시 | 2개(몸 17,600개 + 눈 400개), 삼각형 18,000개, 파일 1,210,068바이트 |
| 리그 | 스킨 1개, 조인트 27개(루트·끝 조인트 포함), 실제 가중치를 받는 조인트 19개 |
| 텍스처 | 512×512 PNG 4장 내장: 베이스 컬러, 노멀, ORM(오클루전/러프니스/메탈릭), 스페큘러 |
| 애니메이션 | `Walk` 1.20초, `Run` 0.64초. 두 클립 모두 제자리 반복 |
| 형식 검사 | Khronos glTF Validator: 오류 0개, 경고 0개 |

**눈과 동작 검증:** 원본의 눈 홈을 빼고 매끈한 눈을 별도 메시로 만들었습니다. 다시 내보낸 결과 이전의 머리 접힘 경고가 나오지 않았고, 사선·측면과 [머리 확대 렌더](fox-head.png)를 확인했습니다. Blender로 GLB를 다시 가져온 뒤 클립마다 17개 시점을 검사해 네 다리·목·꼬리 본과 스킨 메시가 움직이는 것을 확인했습니다.

**사용 전 주의:** 털 무늬는 없습니다. 두 동작은 제자리에서 반복하며, 실제 이동과 지면·발 접촉은 게임에서 맞춰야 합니다. 인간형 Mixamo 리그를 사용하지 않습니다.

## 샘플 02: 그립혼 (Gribhorn)

짧은 뿔과 굵은 꼬리가 있는 4족 판타지 크리처입니다. hifipushie에서 생성한 [원본 GLB](gribhorn.glb)를 수정하지 않고 추가했습니다.

| 항목 | GLB 실측 |
| --- | --- |
| 메시 | 몸 16,482개 + 눈 376개 + 뿔 1,142개 = 삼각형 18,000개, 파일 1,866,020바이트 |
| 리그 | 스킨 1개, 조인트 27개, 가중치를 받는 조인트 19개, 정점당 최대 4개 |
| 텍스처 | 1024×1024 PNG 4장 내장: 베이스 컬러, 노멀, ORM(오클루전/러프니스/메탈릭), 스페큘러 |
| 애니메이션 | `Walk` 1.20초, `Run` 0.64초. 두 클립 모두 제자리 반복 |
| 형식 검사 | Khronos glTF Validator: 오류 0개, 경고 0개 |

Blender로 다시 불러와 외형을 렌더링했습니다. 각 클립의 17개 시점에서 몸, 눈, 뿔이 움직이며 처음과 끝의 메시 자세가 같은 것을 확인했습니다. 게임 엔진의 이동·발 접촉은 별도 확인이 필요합니다. 그립혼의 별도 재배포 라이선스는 표기하지 않습니다.

## 웹 데모 사용법

- 상단에서 **01 · 4족 여우** 또는 **02 · 그립혼**을 선택하세요. 모델을 드래그하면 회전하고, 마우스 휠이나 두 손가락으로 확대·축소할 수 있습니다.
- **걷기** 또는 **달리기**를 누르면 GLB에 담긴 클립을 반복 재생합니다. **일시정지**는 현재 자세를 유지하고, **시점 복원**은 처음 카메라로 돌아갑니다.
- 데모는 완성된 GLB를 보는 페이지입니다. 브라우저에서 모델을 만들거나 편집하지 않습니다.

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

`fox.glb`와 미리보기는 Joe Leaver의 hifipushie `examples/fox.json`을 바탕으로 만든 파생 샘플입니다. 원본은 MIT 저장소이며 [저작권 및 라이선스 전문](LICENSE-upstream.txt)을 동봉합니다. 별도 참조 이미지나 서드파티 모델·텍스처를 덧붙이지 않았습니다. 이 샘플을 CC0로 표기하지 않습니다.

Pages에 포함한 Noto Sans KR 글꼴은 데모에 쓰는 문자만 담았으며 [SIL Open Font License 1.1](OFL-noto-kr.txt)을 따릅니다.
