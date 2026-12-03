import random
import urllib.parse
import requests

#supported emotions to search terms/genres
EMOTION_TO_QUERY = {
    "happy": ["pop", "dance", "indie pop"],
    "sad": ["acoustic", "blues", "piano"],
    "angry": ["metal", "rock", "punk"],
    "relaxed": ["ambient", "chill", "classical"],
    "energetic": ["electronic", "hip hop", "funk"],
    "anxious": ["ambient", "classical", "jazz"],
    "cheerful": ["pop", "indie", "reggae"],
    "stressed": ["jazz", "chill", "lo-fi"],
    "dreamy": ["dream pop", "ambient", "shoegaze"],
    "excited": ["dance", "electronic", "pop"],
    "bored": ["alternative", "indie", "chill"],
    "nostalgic": ["classic rock", "folk", "retro"],
    "hopeful": ["pop", "uplifting", "inspirational"],
    "content": ["soft rock", "acoustic", "country"],
    "romantic": ["r&b", "soul", "pop"],
}


def recommend_tracks(emotion: str) -> list[dict]:
    """Fetch up to 10 songs from the free iTunes Search API for the given emotion."""
    queries = EMOTION_TO_QUERY.get(emotion.lower(), ["pop"])
    selected_query = random.choice(queries)

    params = urllib.parse.urlencode({
        "term": selected_query,
        "media": "music",
        "entity": "song",
        "limit": 10,
    })
    url = f"https://itunes.apple.com/search?{params}"

    response = requests.get(url, timeout=10)
    response.raise_for_status()
    items = response.json().get("results", [])

    return [
        {
            "name": track.get("trackName", "Unknown Track"),
            "artist": track.get("artistName", "Unknown Artist"),
            "url": track.get("trackViewUrl", "N/A"),
        }
        for track in items
    ]


def main() -> None:
    """Run the mood-based music recommendation loop."""
    while True:
        emotion = input(
            "\nEnter your emotion (happy, sad, angry, relaxed, energetic, anxious, cheerful, "
            "stressed, dreamy, excited, bored, nostalgic, hopeful, content, romantic) "
            "or type 'exit' to quit: "
        ).strip().lower()

        if emotion == "exit":
            print("Goodbye my Love!!!")
            break

        if emotion not in EMOTION_TO_QUERY:
            print("The emotion you entered is NOT in the list, so we will show you pop music instead.")

        playlist = recommend_tracks(emotion)
        if not playlist:
            print("No songs found right now. Try another mood.")
            continue

        print(f"\nHere are some songs for your '{emotion if emotion in EMOTION_TO_QUERY else 'pop'}' mood:")
        for idx, song in enumerate(playlist, 1):
            print(f"{idx}. {song['name']} — {song['artist']} | {song['url']}")


if __name__ == "__main__":
    main()
