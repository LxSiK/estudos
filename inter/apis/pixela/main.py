import requests
import os
from datetime import datetime

HOJE = datetime.today()
TOKEN = os.environ['PIXELA_TOKEN']
USER = os.environ['PIXELA_USER']
GRAPH_ID = 'leitura'
HEADER = {'X-USER-TOKEN': TOKEN}

#data = datetime(year=2025, month=2, day=11).strftime('%Y%m%d')
data = HOJE.strftime('%Y%m%d')

pixela_endpoint = 'https://pixe.la/v1/users'

user_params = {'token':TOKEN,
              'username': USER,
              'agreeTermsOfService': 'yes',
              'notMinor': 'yes',
              }

#response = requests.post(url=pixela_endpoint, json=user_params)

graph_endpoint = f'{pixela_endpoint}/{USER}/graphs'
graph_config = {'id': GRAPH_ID,
              'name': 'reading habit',
              'unit': 'pages',
              'type': 'int',
              'color': 'kuro'}


#response = requests.post(url=graph_endpoint, headers=headers, json=graph_config)

pixel_creation_endpoint =f'{graph_endpoint}/{GRAPH_ID}'
graph_pixel = {'date': HOJE.strftime('%Y%m%d'),
               'quantity':'40'}

#response = requests.post(url=pixel_creation_endpoint, headers=HEADER, json=graph_pixel)

pixel_update_endpoint = f'{pixel_creation_endpoint}/{data}'
graph_pixel_update = {'quantity': '20'}

#response = requests.put(url=pixel_update_endpoint, headers=HEADER, json=graph_pixel_update)

response = requests.delete(url=pixel_update_endpoint, headers=HEADER)

print(response.text)