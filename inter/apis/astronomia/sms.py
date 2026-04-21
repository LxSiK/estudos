from twilio.rest import Client
import os

client = Client(os.environ['TWILIO_SID'], os.environ['TWILIO_TOKEN'])
whatsapp = client.messages.create(from_='+1 775 600 0719',
    body='Ola',
    to=f'{os.environ['TWILIO_NUMBER']}')
print(whatsapp.status)

