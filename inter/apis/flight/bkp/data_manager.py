import os
amadeus_payload = {'grant_type':'client_credentials',
                   'client_id': os.environ['AMADEUS_KEY'],
                   'client_secret': os.environ['AMADEUS_SECRET']}

import requests
amadeus_response = requests.post(url= 'https://test.api.amadeus.com/v1/security/oauth2/token', 
                                 data= amadeus_payload)

amadeus_token = amadeus_response.json().get('access_token')
amadeus_headers = {'Authorization': f'Bearer {amadeus_token}',
                    }

amadeus_params = {'keyword':'CUBA'}
flight_response = requests.get(url='https://test.api.amadeus.com/v1/reference-data/locations/cities',
                                      headers=amadeus_headers,
                                      params=amadeus_params)
print(flight_response.json())