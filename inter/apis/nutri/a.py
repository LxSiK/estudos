from datetime import datetime
HOJE = datetime.today()

import os
NUTRIONIX_ID = os.environ['NUTRIONIX_ID']
NUTRIONIX_KEY = os.environ['NUTRIONIX_KEY']
SHEETY_AUTH = os.environ['SHEETY_AUTH']

import requests
nutrionix_header = {'x-app-id': NUTRIONIX_ID,
           'x-app-key': NUTRIONIX_KEY}
nutritionix_api = 'https://trackapi.nutritionix.com'
language_endpoint = f'{nutritionix_api}/v2/natural/exercise'
nutrionix_request = requests.post(url=language_endpoint, 
                                   headers=nutrionix_header, 
                                   json={'query': input('Tell me which exercises you did: ')})
response = nutrionix_request.json()

if response['exercises']:
    sheety_api = 'https://api.sheety.co/4f27f3295151372770c646596b40d38d/workoutTraining/workouts'
    sheety_headers = {'Authorization': SHEETY_AUTH}
    for exercise in response['exercises']:
        body = {'workout': {'date': HOJE.strftime(f'%d/%m/%Y'),
                         'time': HOJE.strftime(f'%H:%M:%S'),
                         'exercise': exercise['name'].title(),
                         'duration': int(exercise['duration_min']),
                         'calories': int(exercise['nf_calories'])}}
        sheety_request = requests.post(url=sheety_api, json=body, headers=sheety_headers)
    print("Updated!")
else:
    print("Sorry, I can't understand.")