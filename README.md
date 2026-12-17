# hifipushie-skill | 4족 여우 GLB 실험

[hifipushie](https://github.com/joeleaver/hifipushie)의 4족 여우 예제에서 눈 주변 메시를 정리하고 몸통·목·꼬리·네 다리용 체인 리그를 추가했습니다. GLB에 제자리 걷기와 달리기 루프를 넣어 Blender와 브라우저에서 재생을 검증했습니다. 여우 털색을 그린 완성 캐릭터가 아니라 비인간형 제작 흐름을 시험하는 샘플입니다.

![내보낸 GLB를 Blender 5.1.2에서 다시 불러온 사선 및 측면](fox-preview.png)

[GLB 다운로드](fox.glb) · [머리 확대 렌더](fox-head.png) · [빌드 스크립트](build_fox.py) · [로컬 뷰어 소스](viewer.html)

| 항목 | GLB 실측 |
| --- | --- |
| 메시 | 2개(몸 17,600개 + 눈 400개), 삼각형 18,000개, 파일 1,210,068바이트 |
| 리그 | 스킨 1개, 조인트 27개(루트·끝 조인트 포함), 실제 가중치를 받는 조인트 19개 |
| 텍스처 | 512×512 PNG 4장 내장: 베이스 컬러, 노멀, ORM(오클루전/러프니스/메탈릭), 스페큘러 |
| 애니메이션 | `Walk` 1.20초, `Run` 0.64초. 두 클립 모두 제자리 반복 |
| 형식 검사 | Khronos glTF Validator: 오류 0개, 경고 0개 |

**눈과 동작 검증:** 원본의 눈 홈을 빼고 매끈한 눈을 별도 메시로 만들었습니다. 다시 내보낸 결과 이전의 머리 접힘 경고가 나오지 않았고, 사선·측면과 [머리 확대 렌더](fox-head.png)를 확인했습니다. Blender로 GLB를 다시 가져온 뒤 클립마다 17개 시점을 검사해 네 다리·목·꼬리 본과 스킨 메시가 움직이는 것을 확인했습니다.

**사용 전 주의:** 털 무늬는 없습니다. 두 동작은 제자리에서 반복하며, 실제 이동과 지면·발 접촉은 게임에서 맞춰야 합니다. 인간형 Mixamo 리그를 사용하지 않습니다.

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

저장소 루트에서 `python -m http.server 8000 --bind 127.0.0.1`을 실행하고 브라우저에서 `http://127.0.0.1:8000/viewer.html`을 엽니다. 뷰어 모듈은 jsDelivr에서, 한글 글꼴은 Google Fonts에서 불러옵니다. 뷰어를 열 때 인터넷 연결이 필요합니다. 뷰어에서 **걷기 / 달리기 / 일시정지**를 선택할 수 있습니다. Blender에서는 `File > Import > glTF 2.0`으로 `fox.glb`를 바로 열 수 있습니다.

## 출처

`fox.glb`와 미리보기는 Joe Leaver의 hifipushie `examples/fox.json`을 바탕으로 만든 파생 샘플입니다. 원본은 MIT 저장소이며 [저작권 및 라이선스 전문](LICENSE-upstream.txt)을 동봉합니다. 별도 참조 이미지나 서드파티 모델·텍스처를 덧붙이지 않았습니다. 이 샘플을 CC0로 표기하지 않습니다.
