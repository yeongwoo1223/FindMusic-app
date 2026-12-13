"""마이크로 흥얼거림을 녹음해 WAV 파일로 저장함."""

import time
from pathlib import Path

import sounddevice as sd
import soundfile as sf


RECORD_RATE = 44100


def record(seconds, folder="recordings"):
    """3초 카운트다운 후 모노 오디오를 녹음하고 WAV 경로를 반환함."""
    if seconds <= 0:
        raise ValueError("녹음 시간은 0초보다 길어야 함")

    folder = Path(folder)
    folder.mkdir(parents=True, exist_ok=True)
    path = folder / time.strftime("hum_%Y%m%d_%H%M%S.wav")

    for count in (3, 2, 1):
        print(f"{count}...")
        time.sleep(1)

    print(f"녹음 시작: {seconds:g}초 동안 흥얼거려 주세요")
    audio = sd.rec(
        int(seconds * RECORD_RATE),
        samplerate=RECORD_RATE,
        channels=1,
        dtype="float32",
    )
    sd.wait()
    sf.write(path, audio, RECORD_RATE)

    print(f"녹음 저장: {path}")
    return path


if __name__ == "__main__":
    record(5)
