# hifipushie-skill | 4족 여우 GLB 실험

[hifipushie](https://github.com/joeleaver/hifipushie)의 4족 여우 예제에 몸통·목·꼬리·네 다리용 체인 리그를 추가하고, Blender에서 내보낸 GLB를 검증했습니다. 털색을 그린 완성 캐릭터가 아니라, 비인간형 메시·리그·텍스처를 한 파일로 내보낼 수 있는지 확인하는 샘플입니다.

![내보낸 GLB를 Blender 5.1.2에서 다시 불러온 사선 및 측면](fox-preview.png)

[GLB 다운로드](fox.glb) · [머리 확대 렌더](fox-head.png) · [빌드 스크립트](build_fox.py) · [로컬 뷰어 소스](viewer.html)

| 항목 | GLB 실측 |
| --- | --- |
| 메시 | 1개, 삼각형 18,000개, 파일 1,194,616바이트 |
| 리그 | 스킨 1개, 조인트 27개(루트·끝 조인트 포함), 실제 가중치를 받는 조인트 19개 |
| 텍스처 | 512×512 PNG 4장 내장: 베이스 컬러, 노멀, ORM(오클루전/러프니스/메탈릭), 스페큘러 |
| 애니메이션 | 0개. 웨이트는 있지만 걷기·달리기 등 클립은 따로 제작해야 함 |
| 형식 검사 | Khronos glTF Validator: 오류 0개, 경고 0개 |

**사용 전 주의:** 사선·측면에서 네 다리와 꼬리 형태를 확인했습니다. 머리 확대에서는 눈 둘레에 거친 경계가 보이며, 내보내기 도구도 머리 주변 접힘을 경고했습니다. GLB를 읽어 꼬리·왼쪽 앞다리·오른쪽 뒷다리의 조인트를 각각 20° 회전시키면 메시가 따라 움직였습니다. 형식 검사를 통과했어도 눈 주변 메시 정리와 실제 동작에서의 변형·관통 검수는 남았습니다. 샘플에는 여우 털 무늬가 없고 재질은 회백색입니다. 이 파일에는 인간형 Mixamo 리그가 들어 있지 않습니다.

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
- 스크립트는 지정한 작업공간에 `fox`를 저장합니다. 기존 모델을 보존하려면 새 `HIFIPUSHIE_HOME`을 지정하세요. 출력 `fox.glb`에는 스킨과 텍스처가 들어 있어 별도 PNG 없이 열립니다.

## 로컬에서 회전해 보기

저장소 루트에서 `python -m http.server 8000 --bind 127.0.0.1`을 실행하고 브라우저에서 `http://127.0.0.1:8000/viewer.html`을 엽니다. 뷰어 모듈은 jsDelivr에서, 한글 글꼴은 Google Fonts에서 불러옵니다. 뷰어를 열 때 인터넷 연결이 필요합니다. Blender에서는 `File > Import > glTF 2.0`으로 `fox.glb`를 바로 열 수 있습니다.

## 출처

`fox.glb`와 미리보기는 Joe Leaver의 hifipushie `examples/fox.json`을 바탕으로 만든 파생 샘플입니다. 원본은 MIT 저장소이며 [저작권 및 라이선스 전문](LICENSE-upstream.txt)을 동봉합니다. 별도 참조 이미지나 서드파티 모델·텍스처를 덧붙이지 않았습니다. 이 샘플을 CC0로 표기하지 않습니다.
