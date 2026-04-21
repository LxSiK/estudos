from twilio.rest import Client
from sheety import Sheety
import smtplib, os

sheety = Sheety()

class Email:
    def send_email(subject, message):
        email = os.environ['EMAIL']
        token = os.environ['EMAIL_TOKEN']
        adresses = sheety.user_emails()
        with smtplib.SMTP('smtp.gmail.com:587') as connection:
            connection.starttls()
            connection.login(user=email, password=token)
            connection.sendmail(from_addr=email,
                                to_addrs=[adress for adress in adresses],
                                msg=f'Subject:FLIGHT PRICE SEARCH\n\n{message}')

class Notifier:
    def __init__(self):
        self.sid = os.environ['TWILIO_SID']
        self.token = os.environ['TWILIO_TOKEN']
        self.number = os.environ['TWILIO_NUMBER']
        self.client = Client(self.sid, self.token)

    def send(self):
        raise NotImplementedError('?')

class Whats(Notifier):
    def send(self, message):
        msg = self.client.messages.create(from_ = f'whatsapp:+14155238886',
                                          body=message,
                                          to=f'whatsapp:{self.number}')
    
class Sms(Notifier):
    def send(self, message):
        msg = self.client.messages.create(from_='+1 775 600 0719',
                                          body=message,
                                          to=self.number)