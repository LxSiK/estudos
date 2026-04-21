from sheety import Sheety
from amadeus import Amadeus
from dates import Dates
from notify import Whats, Email

sheety = Sheety()
amadeus = Amadeus()
dates = Dates()
email = Email()
whats = Whats()

ORIGIN = 'BSB'
DESTINATION = sheety.response()
PROMO = amadeus.check_offers(ORIGIN, DESTINATION, dates.in_six_months())

for key in PROMO:
    if PROMO[key]['promo']:
        message = f"Destination: {PROMO[key]['city']}\nData: {PROMO[key]['datetime']}\nPrice: {PROMO[key]['lowestPrice']}"
        whats.send(message)
        email.send_email(message)

        sheety.update(key, PROMO[key]['lowestPrice'], PROMO[key]['datetime'])