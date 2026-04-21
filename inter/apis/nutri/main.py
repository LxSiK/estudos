from datetime import datetime
import os
HOJE = datetime.today()

import requests
NUTRIONIX_ID = os.environ['NUTRIONIX_ID']
NUTIONIX_KEY = os.environ['NUTRIONIX_KEY']
HEADER = {'x-app-id': NUTRIONIX_ID,
           'x-app-key': NUTIONIX_KEY}
nutritionix_api = 'https://trackapi.nutritionix.com'
language_endpoint = f'{nutritionix_api}/v2/natural/exercise'
nutrionix_request = requests.post(url=language_endpoint, 
                                   headers=HEADER, 
                                   json={'query': input('Tell me which exercises you did: ')})
response = nutrionix_request.json()

sheety_api = 'https://api.sheety.co/4f27f3295151372770c646596b40d38d/workoutTraining/workouts'

for exercise in response['exercises']:
    body = {'workout': {'date': HOJE.strftime(f'%d/%m/%Y'),
                     'time': HOJE.strftime(f'%H:%M:%S'),
                     'exercise': exercise['name'].title(),
                     'duration': int(exercise['duration_min']),
                     'calories': int(exercise['nf_calories'])}}
    
    sheety_request = requests.post(url=sheety_api, json=body)
    print(sheety_request.status_code)
