import requests

# HTTP RESPONSE: 1xx - aguarde / 2xx - ok / 3xx - redirecionado / 4xx - erro usuário / 5xx - erro servidor

response = requests.get(url='http://api.open-notify.org/iss-now.json')
response.raise_for_status()

dados = response.json()
longitude = dados['iss_position']['longitude']
latitude = dados['iss_position']['latitude']
iss_posicao = (longitude, latitude)

print(iss_posicao)