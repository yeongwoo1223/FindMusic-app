# FindMusic-app

흥얼거린 녹음 하나로 노래를 찾는 명령줄 및 브라우저 앱입니다. 노래를 찾는 처리는 모두 [findmusic](https://github.com/yeongwoo1223/oss_teamproject) 라이브러리가 하고, 이 앱은 녹음, 결과 표시, 그림 저장만 맡습니다.

한양대학교 ERICA 오픈소스실전인공지능 Team08(oss_team08)의 샘플 애플리케이션입니다.

## 1. 하는 일

| 입력 | 처리 (findmusic) | 출력 |
|---|---|---|
| 녹음 파일(.wav, .mp3) 또는 마이크 녹음 | `load_audio` → `preprocess` → `extract_melody` → `rank_songs` | 비슷한 곡 순위(곡명, 아티스트, 일치율, 링크)와 처리 과정 그림(PNG) |

## 2. 설치

Python 3.10 이상이 필요합니다.

```bash
git clone https://github.com/yeongwoo1223/FindMusic-app.git
cd FindMusic-app
python -m venv .venv               # macOS/Linux에서 python이 없으면 python3
```

가상환경 켜기 (사용하는 터미널에 맞는 한 줄):

```text
.venv\Scripts\Activate.ps1         # Windows PowerShell
.venv\Scripts\activate.bat         # Windows 명령 프롬프트
source .venv/Scripts/activate      # Windows Git Bash
source .venv/bin/activate          # macOS/Linux
```

```bash
pip install -r requirements.txt    # findmusic은 TestPyPI, 나머지는 PyPI에서 설치
```

- PowerShell에서 실행 정책 때문에 켜지지 않으면 `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass`를 먼저 실행합니다.
- Linux에서 `--record`로 마이크 녹음을 하려면 PortAudio가 필요합니다: `sudo apt install libportaudio2`

## 3. 사용법

```bash
python app.py samples/hum_twinkle.wav        # 들어 있는 예시 녹음으로 검색
python app.py --record 8 --plot              # 마이크로 8초 녹음 → 검색 → 처리 과정 그림 저장
python app.py --list                         # DB에 있는 곡 목록
python app.py my_hum.wav --top 5 --db my_db  # 결과 5개, 직접 만든 DB 사용
```

`--plot`을 주면 녹음 파일 옆에 같은 이름의 PNG가 생깁니다. 위에서부터 원본 파형, 전처리 후 파형, 추출한 멜로디(MIDI 음 번호)입니다. 직접 DB를 만드는 방법은 findmusic README의 Quick start를 참고하세요.

### 브라우저에서 실행

```bash
streamlit run web_app.py
```

브라우저에서 <http://localhost:8501>을 열고 마이크로 녹음하거나 `.wav`, `.mp3` 파일을 올리면 상위 3곡과 처리 과정 그림을 볼 수 있습니다.

## 4. 파일 구성

| 파일 | 하는 일 | 사용하는 findmusic 기능 | 담당 |
|---|---|---|---|
| `app.py` | 명령줄 옵션, 전체 흐름 | `find_song` | 김영우 |
| `web_app.py` | 브라우저에서 녹음·업로드, 순위와 처리 과정 그림 표시 | `find_song` | 반영석 |
| `song_db.py` | DB 불러오기, 곡 목록 | `load_database`, 샘플 DB | 이호천 |
| `recorder.py` | 마이크 녹음 → WAV 저장 | 없음 (sounddevice, soundfile) | 이호천 |
| `melody_plot.py` | 처리 과정 그림 | `load_audio`, `preprocess`, `extract_melody` | 이호천 |
| `results_view.py` | 순위표 출력 | `rank_songs` 결과 형식 | 김영우 |

## 5. 의존성

| 패키지 | 용도 | 라이선스 |
|---|---|---|
| findmusic | 멜로디 추출과 검색 | MIT |
| matplotlib | 처리 과정 그림 | Matplotlib License (PSF 기반) |
| sounddevice | 마이크 녹음 | MIT |
| streamlit | 웹 화면 | Apache-2.0 |

## 6. 팀

oss_team08 · 협업 규칙은 [team-rules.md](https://github.com/yeongwoo1223/oss_teamproject/blob/main/docs/team-rules.md)를 따릅니다.

## 7. License

[MIT License](LICENSE) © 2026 oss_team08

## AI 활용 내역

본 프로젝트의 개발 과정에서 ChatGPT를 활용하였습니다.

- `song_db.py`: 데이터베이스 로드 및 곡 목록 출력 기능 구현 보조
- `recorder.py`: 마이크 녹음 및 WAV 파일 저장 기능 구현 보조
- `melody_plot.py`: 원본 오디오, 전처리 결과, 추출된 멜로디의 시각화 기능 구현 보조
- 코드 구조 검토, 구현 방향 제안 및 오류 해결 과정에서 AI 활용

AI가 제안한 코드를 바탕으로 개발을 진행하였으며, 프로젝트 적용 및 최종 검토는 팀원이 수행하였습니다.
