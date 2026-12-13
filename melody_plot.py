"""원본 파형, 전처리 파형, 추출 멜로디를 3단 그래프로 저장함."""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from findmusic import extract_melody, load_audio, preprocess
from findmusic.constants import FRAME_RATE, SAMPLE_RATE


def save_melody_plot(audio_path, out_path=None):
    """녹음 파일의 처리 과정을 PNG로 저장하고 저장 경로를 반환함."""
    audio_path = Path(audio_path)
    if out_path is None:
        out_path = audio_path.with_suffix(".png")
    else:
        out_path = Path(out_path)

    raw = load_audio(audio_path, sr=SAMPLE_RATE)
    clean = preprocess(raw, sr=SAMPLE_RATE)
    melody = extract_melody(clean, sr=SAMPLE_RATE)

    fig, axes = plt.subplots(
        3, 1, figsize=(10, 7), constrained_layout=True
    )

    axes[0].plot(
        np.arange(raw.size) / SAMPLE_RATE, raw, linewidth=0.4
    )
    axes[0].set_title("1. Recording (load_audio)")
    axes[0].set_xlabel("seconds")

    axes[1].plot(
        np.arange(clean.size) / SAMPLE_RATE,
        clean,
        linewidth=0.4,
        color="tab:green",
    )
    axes[1].set_title(
        "2. After preprocess: silence trimmed, peak normalized to 1.0"
    )
    axes[1].set_xlabel("seconds")

    axes[2].plot(
        np.arange(melody.size) / FRAME_RATE,
        melody,
        "o-",
        markersize=3,
        color="tab:red",
    )
    axes[2].set_title(
        f"3. Melody (extract_melody): {melody.size} voiced frames"
    )
    axes[2].set_xlabel(
        f"seconds of voiced humming ({FRAME_RATE} frames per second)"
    )
    axes[2].set_ylabel("MIDI note")

    out_path.parent.mkdir(parents=True, exist_ok=True)
    try:
        fig.savefig(out_path, dpi=120)
    finally:
        plt.close(fig)

    return out_path


if __name__ == "__main__":
    print(save_melody_plot("samples/hum_twinkle.wav"))
