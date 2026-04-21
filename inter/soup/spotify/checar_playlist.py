from os import environ
from spotipy import Spotify
from spotipy.oauth2 import SpotifyOAuth

SPOTIFY_URL = "https://api.spotify.com/v1/users"
SPOTIFY_URI = "https://example.org/callback"
SPOTIFY_CLIENT = environ["SPOTIFY_CLIENT"]
SPOTIFY_SECRET = environ["SPOTIFY_SECRET"]
SPOTIFY_AUTH = SpotifyOAuth(
        scope="playlist-modify-private",
        client_id=SPOTIFY_CLIENT,
        client_secret=SPOTIFY_SECRET,
        redirect_uri=SPOTIFY_URI,
        )

SP = Spotify(auth_manager=SPOTIFY_AUTH)
USER_ID = SP.current_user()["id"]

playlists = SP.user_playlists(user=USER_ID)

for item in playlists["items"]:
    print(item["external_urls"])