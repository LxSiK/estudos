from os import environ
from spotipy import Spotify
from spotipy.oauth2 import SpotifyOAuth
from billboard import Billboard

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

bill = Billboard()
playlist_titulo = f"Sucessos de {bill.nome_aniversariante()} ~"
cancoes = bill.musicas_por_data()
bill.imprime(playlist_titulo,cancoes)

SP = Spotify(auth_manager=SPOTIFY_AUTH)
USER_ID = SP.current_user()["id"]
#TOKEN = f"Bearer {SPOTIFY_AUTH.get_cached_token()['access_token']}"
#DISPLAY_NAME = sp.current_user()["display_name"]

SP_CANCOES = [[SP.search(q=f"track:{cancao['titulo']} artist:{cancao['autor']}", type="track,artist", limit=1), [cancao['index'], cancao['titulo'], cancao['autor']]] for cancao in cancoes]
SP_CANCOES_URIS = []

for cancao in SP_CANCOES:
    try:
        SP_CANCOES_URIS.append(cancao[0]["tracks"]["items"][0]["uri"])
    except:
        print(f"Não encontrada: [{cancao[1][0]}] {cancao[1][1]} - {cancao[1][2]}")
        continue

playlist = SP.user_playlist_create(user=USER_ID, name=playlist_titulo, public=False)
PLAYLIST_ID = playlist["id"]
SP.playlist_add_items(playlist_id=PLAYLIST_ID, items=SP_CANCOES_URIS)

print("Link:", playlist["external_urls"]["spotify"])