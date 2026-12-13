# FindMusic-app

흥얼거린 녹음 하나로 노래를 찾는 명령줄 앱입니다. 노래를 찾는 처리는 모두 [findmusic](https://github.com/yeongwoo1223/oss_teamproject) 라이브러리가 하고, 이 앱은 녹음, 결과 표시, 그림 저장만 맡습니다.

한양대학교 ERICA 오픈소스실전인공지능 Team08(oss_team08)의 샘플 애플리케이션입니다.

## 1. 하는 일

| 입력 | 처리 (findmusic) | 출력 |
|---|---|---|
| 녹음 파일(.wav, .mp3) 또는 마이크 녹음 | `load_audio` → `preprocess` → `extract_melody` → `rank_songs` | 비슷한 곡 순위(곡명, 아티스트, 일치율, 링크)와 처리 과정 그림(PNG) |

## 2. 설치

Python 3.10 이상이 필요합니다.

```bash
python -m venv .venv
source .venv/Scripts/activate      # macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt    # findmusic은 TestPyPI, 나머지는 PyPI에서 설치
```

## 3. 사용법

TODO (app.py PR에서 작성)

## 4. 파일 구성

TODO (app.py PR에서 작성)

## 5. 의존성

| 패키지 | 용도 | 라이선스 |
|---|---|---|
| findmusic | 멜로디 추출과 검색 | MIT |
| matplotlib | 처리 과정 그림 | Matplotlib License (PSF 기반) |
| sounddevice | 마이크 녹음 | MIT |

## 6. 팀

oss_team08 · 협업 규칙은 [team-rules.md](https://github.com/yeongwoo1223/oss_teamproject/blob/main/docs/team-rules.md)를 따릅니다.

## 7. License

[MIT License](LICENSE) © 2026 oss_team08