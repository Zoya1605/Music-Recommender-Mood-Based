import os
import random
import spotipy
from spotipy.oauth2 import SpotifyClientCredentials

# Load Spotify API credentials from environment variables for security.
# Replace the fallback strings only if testing locally without env vars.
CLIENT_ID = os.getenv("SPOTIFY_CLIENT_ID", "your_spotify_client_id")
CLIENT_SECRET = os.getenv("SPOTIFY_CLIENT_SECRET", "your_spotify_client_secret")

# Authenticate with Spotify using the Client Credentials 
auth_manager = SpotifyClientCredentials(client_id=CLIENT_ID, client_secret=CLIENT_SECRET)
sp = spotipy.Spotify(auth_manager=auth_manager)

# Map supported user emotions to relevant Spotify search genres
EMOTION_TO_GENRE = {
    "happy": ["pop", "dance", "indie"],
    "sad": ["acoustic", "blues", "piano"],
    "angry": ["metal", "rock", "punk"],
    "relaxed": ["ambient", "chill", "classical"],
    "energetic": ["electronic", "hip-hop", "funk"],
    "anxious": ["ambient", "classical", "jazz"],
    "cheerful": ["pop", "indie", "reggae"],
    "stressed": ["jazz", "chill", "lo-fi"],
    "dreamy": ["dream-pop", "ambient", "shoegaze"],
    "excited": ["dance", "electronic", "pop"],
    "bored": ["alternative", "indie", "chill"],
    "nostalgic": ["classic rock", "folk", "retro"],
    "hopeful": ["pop", "inspirational", "uplifting"],
    "content": ["soft rock", "acoustic", "country"],
    "romantic": ["pop", "r&b", "soul"],
}


def recommend_tracks(emotion: str) -> tuple[list[dict], list[str]]:
    """Fetch 10 Spotify tracks matching a randomly chosen genre for the given emotion."""
    # Default to 'pop' if the entered emotion is not in the dictionary
    genres = EMOTION_TO_GENRE.get(emotion.lower(), ["pop"])
    selected_genre = random.choice(genres)

    # Use a random offset so repeated searches return different sets of songs
    offset = random.randint(0, 40)
    results = sp.search(q=f'genre:"{selected_genre}"', type="track", limit=10, offset=offset)
    tracks = results.get("tracks", {}).get("items", [])

    # Fallback: search by keyword without strict genre filter if no results are returned
    if not tracks:
        results = sp.search(q=selected_genre, type="track", limit=10)
        tracks = results.get("tracks", {}).get("items", [])

    # Extract only the fields needed for display
    playlist = [
        {
            "name": track["name"],
            "artist": track["artists"][0]["name"],
            "url": track["external_urls"]["spotify"],
        }
        for track in tracks
    ]
    return playlist, genres


def get_max_lengths(playlist: list[dict]) -> tuple[int, int, int]:
    """Calculate maximum string lengths for song name, artist, and URL to align table columns."""
    max_name_length = max((len(song["name"]) for song in playlist), default=0)
    max_artist_length = max((len(song["artist"]) for song in playlist), default=0)
    max_url_length = max((len(song["url"]) for song in playlist), default=0)
    return max_name_length, max_artist_length, max_url_length


def main() -> None:
    """Run the interactive CLI loop for mood-based song recommendations."""
    while True:
        emotion = input(
            "\nEnter your emotion (happy, sad, angry, relaxed, energetic, anxious, cheerful, "
            "stressed, dreamy, excited, bored, nostalgic, hopeful, content, romantic) "
            "or type 'exit' to quit: "
        ).strip().lower()

        # Exit condition
        if emotion == "exit":
            print("Goodbye my Love!!!")
            break

        # Fetch recommended tracks and compute column widths for clean formatting
        playlist, _ = recommend_tracks(emotion)
        max_name_length, max_artist_length, max_url_length = get_max_lengths(playlist)

        # Enforce minimum column widths so headers never get clipped
        min_name_length = max(20, max_name_length)
        min_artist_length = max(15, max_artist_length)

        # Notify the user if their input fell back to the default genre
        if emotion not in EMOTION_TO_GENRE:
            print("The emotion you entered is NOT in the list, so we will show you pop music instead.")

        # Print table header and horizontal divider
        print(
            f"Here are some songs for your '{emotion}' mood:"
            if emotion in EMOTION_TO_GENRE
            else "Here are some pop songs for you:"
        )
        print(f"STT | Song Name{' ' * (min_name_length - 9)} | Artist{' ' * (min_artist_length - 6)} | URL")
        print("-" * (11 + min_name_length + min_artist_length + max_url_length))

        # Print each track row aligned to the calculated column widths
        for idx, song in enumerate(playlist, 1
