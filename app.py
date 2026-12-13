"""FindMusic 앱: 흥얼거린 녹음 하나로 노래를 찾음 (findmusic 라이브러리 사용)

사용 예:
    python app.py samples/hum_twinkle.wav
    python app.py --record 8 --plot
    python app.py --list
"""

import argparse
from pathlib import Path

from findmusic import find_song

from results_view import print_results
from song_db import open_database, print_songs


def main():
    parser = argparse.ArgumentParser(description="흥얼거린 녹음으로 노래를 찾습니다.")
    parser.add_argument("audio", nargs="?", type=Path, help="녹음 파일 (.wav / .mp3)")
    parser.add_argument("--record", type=float, metavar="SECONDS", help="마이크로 SECONDS초 녹음한 뒤 검색")
    parser.add_argument("--db", type=Path, help="곡 DB 폴더 (기본값: findmusic에 들어 있는 샘플 DB)")
    parser.add_argument("--top", type=int, default=3, help="보여줄 결과 개수 (기본값: 3)")
    parser.add_argument("--plot", action="store_true", help="처리 과정 그림을 녹음 파일 옆에 PNG로 저장")
    parser.add_argument("--list", action="store_true", help="DB에 있는 곡 목록만 보기")
    args = parser.parse_args()

    try:
        database = open_database(args.db)
    except (FileNotFoundError, ValueError) as exc:
        parser.error(f"DB를 불러올 수 없음: {exc}")

    if args.list:
        print_songs(database)
        return 0

    if args.record is not None:
        if args.record <= 0:
            parser.error("--record 에는 0보다 큰 초를 입력해 주세요")
        from recorder import record

        audio = record(args.record)
    elif args.audio:
        audio = args.audio
    else:
        parser.error("녹음 파일 경로나 --record 초 를 입력해 주세요")

    try:
        results = find_song(audio, database, top_k=args.top)
    except (FileNotFoundError, ValueError) as exc:
        print(f"노래를 찾지 못함: {exc}")
        return 1

    print_results(results)

    if args.plot:
        from melody_plot import save_melody_plot

        print(f"처리 과정 그림: {save_melody_plot(audio)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())