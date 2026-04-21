import os
sheety_auth = os.environ['SHEETY_AUTH']
amadeus_payload = {'grant_type':'client_credentials',
                   'client_id': os.environ['AMADEUS_KEY'],
                   'client_secret': os.environ['AMADEUS_SECRET']}

import requests

amadeus_response = requests.post(url= 'https://test.api.amadeus.com/v1/security/oauth2/token', 
                                 data= amadeus_payload)
amadeus_token = amadeus_response.json().get('access_token')
amadeus_headers = {'Authorization': f'Bearer {amadeus_token}',
                   'Content-Type':'application/json'}
amadeus_params = {'originLocationCode':'SYD',
                  'destinationLocationCode': 'BKK',
                  'departureDate': '2025-11-02',
                  'adults': 1,
                  }
flight_offer_response = requests.get(url='https://test.api.amadeus.com/v2/shopping/flight-offers',
                                      headers=amadeus_headers,
                                      params=amadeus_params,)
prices = [data['price']['total'] for data in flight_offer_response.json().get('data')]

print(prices)