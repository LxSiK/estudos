import os, requests

LA_PAZ = {'lat': -16.4897, 'lon': -68.1193}
PRADO = {'lat': -17.3326, 'lon': -39.2308}
ARACAJU = {'lat': -10.9095, 'lon': -37.0748}

parametros = {'lat': ARACAJU['lat'],
              'lon': ARACAJU['lon'],
              'units': 'metric',
              'cnt': 4,
              'appid': os.environ['OPENWEATHER_ID']}

openweathermap = requests.get(url='https://api.openweathermap.org/data/2.5/forecast', params=parametros)
openweathermap.raise_for_status()

data = openweathermap.json()