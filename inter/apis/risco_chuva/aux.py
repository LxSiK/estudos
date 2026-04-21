import time, os
from twilio.rest import Client

sid_conta = os.environ['TWILLIO_ACCOUNT']
auth_token = os.environ['TWILLIO_TOKEN']
client = Client(sid_conta,auth_token)
mensagem = client.messages.create(from_=f'whatsapp:{os.environ['TWILIO_NUMBER']}',
                                  body='NO PAIN NO GAIN',
                                  to=f'whatsapp:{os.environ['TWILIO_NUMBER']}')

time.sleep(10)
status = mensagem.status
print(status)