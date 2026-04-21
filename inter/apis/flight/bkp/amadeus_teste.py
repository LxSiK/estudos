import os, requests

amadeus_payload = {'grant_type': 'client_credentials',
           'client_id': os.environ['AMADEUS_KEY'],
           'client_secret': os.environ['AMADEUS_SECRET']}

api_request = requests.post(url= 'https://test.api.amadeus.com/v1/security/oauth2/token',
                            data= amadeus_payload)

amadeus_token = api_request.json().get('access_token')

amadeus_headers = {'Authorization': f'Bearer {amadeus_token}',
           'Content-Type': 'application/json'}

amadeus_params = {'originLocationCode': 'BSB',
          'destinationLocationCode': 'JFK',
          'departureDate': '2025-05-30',
          'adults': 1}

amadeus_request = requests.get(url='https://test.api.amadeus.com/v2/shopping/flight-offers',
                       headers=amadeus_headers,
                       params=amadeus_params)

print(amadeus_request.json()['data'][0])