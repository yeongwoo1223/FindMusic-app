"""find_song 결과를 순위표로 보여줌"""

CLOSE_GAP = 3.0


def print_results(results):
    print()
    print("순위  일치율  막대                  곡")
    for rank, song in enumerate(results, start=1):
        bar = "#" * round(song["score"] / 5)
        print(f"{rank:3d}.  {song['score']:5.1f}  {bar:<20}  {song['title']} - {song['artist']}")

    best = results[0]
    print()
    print(f"가장 비슷한 곡: {best['title']} ({best['artist']})")
    print(f"링크: {best['url']}")

    if len(results) > 1 and best["score"] - results[1]["score"] < CLOSE_GAP:
        print(f"1위와 2위의 차이가 {CLOSE_GAP:.0f}점보다 작음: 조금 더 길게 불러 보면 더 정확해짐")