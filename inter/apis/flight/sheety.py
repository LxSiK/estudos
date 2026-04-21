import os, requests
SHEETY_AUTH = os.environ['SHEETY_AUTH']
SHEETY_ENDPOINT = 'https://api.sheety.co/4f27f3295151372770c646596b40d38d/flightDeals'

class Sheety:
    def response(self):
        sheety_request = requests.get(url=f'{SHEETY_ENDPOINT}/prices', headers={'Authorization': SHEETY_AUTH})
        sheety_response = sheety_request.json()
        sheety_data = [{
                        'iataCode': city['iataCode'],
                        'city': city['city'], 
                        'lowestPrice': city['lowestPrice']
                        } for city in sheety_response['prices']]
        return sheety_data
    
    def update(self, key, lowestPrice, datetime):
        new_data = {
                        'price': {
                                    'lowestPrice': lowestPrice,
                                    'datetime': datetime,
                                }}
        requests.put(url=f'{SHEETY_ENDPOINT}/prices/{key}', headers={'Authorization': SHEETY_AUTH}, json=new_data)

    def user_emails(self):
        sheety_request = requests.get(url=f'{SHEETY_ENDPOINT}/users', headers={'Authorization': SHEETY_AUTH})
        sheety_response = sheety_request.json()
        emails = [user['email'] for user in sheety_response['users']]
        return emails