"""Find music from a browser recording or uploaded audio file."""

from pathlib import Path
from tempfile import TemporaryDirectory

import streamlit as st
from findmusic import find_song

from melody_plot import save_melody_plot
from results_view import CLOSE_GAP
from song_db import open_database


@st.cache_resource
def get_database():
    return open_database()


def analyze(audio_bytes, suffix):
    with TemporaryDirectory() as directory:
        audio_path = Path(directory) / f"hum{suffix}"
        audio_path.write_bytes(audio_bytes)
        results = find_song(audio_path, get_database(), top_k=3)
        if not results:
            raise ValueError("비교할 곡을 찾지 못했습니다.")
        plot = save_melody_plot(audio_path, Path(directory) / "plot.png")
        return results, plot.read_bytes()


st.set_page_config(page_title="FindMusic")
st.title("FindMusic")
st.write("흥얼거린 녹음으로 노래를 찾습니다.")

database = get_database()
with st.expander(f"DB에 있는 곡 ({len(database)}곡)"):
    for song in database:
        st.write(f"- {song['title']} ({song['artist']})")

source = st.radio("입력 방식", ["마이크 녹음", "파일 업로드"], horizontal=True)
if source == "마이크 녹음":
    audio = st.audio_input("6초 이상 흥얼거린 뒤 녹음을 멈춰 주세요.")
    suffix = ".wav"
else:
    audio = st.file_uploader("녹음 파일 올리기 (.wav, .mp3)", type=["wav", "mp3"])
    suffix = Path(audio.name).suffix.lower() if audio is not None else ""

if audio is None:
    st.stop()

with st.spinner("멜로디를 추출해 DB의 곡과 비교하는 중입니다."):
    try:
        results, plot_png = analyze(audio.getvalue(), suffix)
    except (ValueError, OSError) as exc:
        st.error(f"노래를 찾지 못함: {exc}")
        st.stop()

best = results[0]
st.subheader(f"1위: {best['title']} ({best['artist']})")
st.write(f"일치율 {best['score']:.1f}점 · [곡 정보]({best['url']})")

for rank, song in enumerate(results, start=1):
    label = f"{rank}. {song['title']} - {song['artist']}: {song['score']:.1f}점"
    st.progress(max(0.0, min(song["score"], 100.0)) / 100.0, text=label)

if len(results) > 1 and best["score"] - results[1]["score"] < CLOSE_GAP:
    st.warning(f"1위와 2위 점수 차가 {CLOSE_GAP:.0f}점 미만입니다. 조금 더 길게 불러 보세요.")

st.image(plot_png, caption="원본 파형 → 전처리 후 파형 → 추출한 멜로디")
