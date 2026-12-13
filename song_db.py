"""앱에서 사용할 곡 데이터베이스를 불러오고 곡 목록을 출력함."""

from pathlib import Path

import findmusic
from findmusic import load_database
from findmusic.constants import FRAME_RATE


SAMPLE_DB = Path(findmusic.__file__).parent / "data" / "sample_db"


def open_database(folder=None):
    """기본 샘플 DB 또는 지정한 폴더의 DB를 불러옴."""
    if folder is None:
        folder = SAMPLE_DB
    return load_database(folder)


def print_songs(songs):
    """DB에 저장된 곡의 제목, 아티스트, 멜로디 길이를 출력함."""
    print(f"DB에 있는 곡: {len(songs)}개")
    for number, song in enumerate(songs, start=1):
        duration = len(song["melody"]) / FRAME_RATE
        print(
            f'{number:2d}. {song["title"]} - {song["artist"]} '
            f"(멜로디 {duration:.0f}초)"
        )


if __name__ == "__main__":
    print_songs(open_database())
