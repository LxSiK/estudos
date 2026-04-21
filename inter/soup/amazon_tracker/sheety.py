import os, requests
SHEETY_AUTH = os.environ["SHEETY_AUTH"]
SHEETY_ENDPOINT = "https://api.sheety.co/4f27f3295151372770c646596b40d38d/amazonTracker/fraldas"

class Sheety:
    def get_prices(self):
        request = requests.get(url=SHEETY_ENDPOINT, headers={"Authorization":SHEETY_AUTH})
        response = request.json()
        new_dict = dict()
        
        for index, data in enumerate(response['fraldas']):
            new_dict[data["produto"]] = {"id": index + 1,
                                        "preço":data["preço"]}
        
        return new_dict

s = Sheety()
s.get_prices()