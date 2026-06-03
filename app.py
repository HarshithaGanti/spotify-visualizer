import os
from dotenv import load_dotenv
import spotipy
from spotipy.oauth2 import SpotifyOAuth

# Load variables from .env
load_dotenv()

CLIENT_ID = os.getenv("SPOTIFY_CLIENT_ID")
CLIENT_SECRET = os.getenv("SPOTIFY_CLIENT_SECRET")
REDIRECT_URL = os.getenv("SPOTIFY_REDIRECT_URL")

# Login and get permissions
sp = spotipy.Spotify(
    auth_manager=SpotifyOAuth(
        client_id=CLIENT_ID,
        client_secret=CLIENT_SECRET,
        redirect_uri=REDIRECT_URL,
        scope="user-top-read"
    )
)

# Get top 10 tracks
results = sp.current_user_top_tracks(limit=50)

# Extracting the Artists
artist_counts = {}

for track in results["items"]:
    artist = track["artists"][0]["name"]

    if artist in artist_counts:
        artist_counts[artist] += 1
    else:
        artist_counts[artist] = 1

print(artist_counts)

# Converting the Lists for matplotlib
artists = list(artist_counts.keys())
counts = list(artist_counts.values())

# Plotting the final graph
import matplotlib.pyplot as plt

plt.bar(artists, counts)

plt.xlabel("Artist")
plt.ylabel("Songs in Top Tracks")
plt.title("Artists Appearing in My Top Tracks")

plt.xticks(rotation=45)

plt.show()