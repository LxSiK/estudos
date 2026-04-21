import os, requests

class Amadeus:
    def return_token(self):
        amadeus_payload = {'grant_type': 'client_credentials',
                       'client_id': os.environ['AMADEUS_KEY'],
                       'client_secret': os.environ['AMADEUS_SECRET']}
        amadeus_apirequest = requests.post(url='https://test.api.amadeus.com/v1/security/oauth2/token',
                                    data= amadeus_payload)
        amadeus_token = amadeus_apirequest.json().get('access_token')
        return amadeus_token
    
    def return_headers(self):
        amadeus_token = self.return_token()
        amadeus_headers = {'Authorization': f'Bearer {amadeus_token}',
                   'Content-Type':'application/json'}
        return amadeus_headers

    def check_offers(self, origin, destination, dates):
        amadeus_headers = self.return_headers()
        promo = dict()
        index = 2
        for destiny in destination:
            better_price = False
            lowest_price = float(destiny['lowestPrice'])
            for data in dates:
                amadeus_params = {'originLocationCode': origin,
                                  'destinationLocationCode': destiny['iataCode'],
                                  'departureDate': data,
                                  'adults': 1,
                                  'currencyCode': 'USD',
                                  'max': 1}
                flight_request = requests.get(url='https://test.api.amadeus.com/v2/shopping/flight-offers',
                                              headers= amadeus_headers,
                                              params= amadeus_params)
                ticket_price = float(flight_request.json()['data'][0]['price']['grandTotal'])
                if lowest_price == 0 or lowest_price > ticket_price:
                    lowest_price = ticket_price
                    lowest_data = data
                    better_price = True
            if better_price:
                promo[index] = {
                            'promo': better_price,
                            'iataCode': destiny['iataCode'],
                            'city': destiny['city'],
                            'datetime': lowest_data,
                            'lowestPrice': lowest_price
                            }
            index += 1
        
        return promo