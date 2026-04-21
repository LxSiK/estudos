import os, smtplib

class Email:
    def send_email(self, product, url):
        email = os.environ["EMAIL"]
        token = os.environ["EMAIL_TOKEN"]

        with smtplib.SMTP("smtp.gmail.com:587") as connection:
            connection.starttls()
            connection.login(user=email, password=token)
            connection.sendmail(from_addr=email,
                                to_addrs=[email],
                                msg=f"Subject:{product}\n\nLink da promocao:{url}")
            
email = Email()
email.send_email("teste", "oi meu amo")
            
