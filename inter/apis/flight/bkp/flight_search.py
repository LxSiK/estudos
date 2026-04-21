ORIGIN_LOCATION = 'BSB'
DESTINATION_LOCATION = ['JFK', 'EZE', 'LIM', 'SCL', 'HAV'] 

import os, requests
from datetime import datetime, timedelta

def dates():
    initial_date = datetime.today()
    final_date = initial_date + timedelta(weeks=1)
    current_day = final_date

    dates = []
    while current_day <= final_date:
        dates.append(current_day.strftime(f'%Y-%m-%d'))
        current_day += timedelta(days=1)

    return dates

def require_token():
    amadeus_response = requests.post(url= 'https://test.api.amadeus.com/v1/security/oauth2/token', 
                                     data= {'grant_type':'client_credentials',
                                            'client_id': os.environ['AMADEUS_KEY'],
                                            'client_secret': os.environ['AMADEUS_SECRET']})
    amadeus_token = amadeus_response.json().get('access_token')
    return amadeus_token

def check_offers():
    amadeus_headers = {'Authorization': f'Bearer {require_token()}',
                    }
    date = dates()
    for destination in DESTINATION_LOCATION:
        cheapest_price = 0
        for data in date:
            amadeus_params = {'originLocationCode':ORIGIN_LOCATION,
                          'destinationLocationCode':destination,
                          'departureDate':data,
                          'adults':1,
                          'currencyCode':'USD',
                          'max':1
                          }
            flight_response = requests.get(url='https://test.api.amadeus.com/v2/shopping/flight-offers',
                                              headers=amadeus_headers,
                                              params=amadeus_params)
            price = float(flight_response.json()['data'][0]['price']['grandTotal'])
            if cheapest_price == 0 or cheapest_price > price:
                cheapest_price = price

        print(destination, cheapest_price)
    
check_offers()
