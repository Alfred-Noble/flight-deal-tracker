from twilio.rest import Client
import os
import smtplib

class NotificationManager:
    def __init__(self):
        self.sender_email = os.getenv("SENDER_MAIL")
        self.sender_pass = os.getenv("SENDER_PASS")
        self.host_name="smtp.gmail.com"
        self.port_num=587
        # self.client = Client(os.getenv("Auth_Twilio_SID"), os.getenv("Auth_Twilio_Token"))


    # def send_sms(self, message):
    #     self.client.messages.create(
    #         body=message,
    #         from_=os.getenv("TWILIO_PHONE"),
    #         to=os.getenv("MY_PHONE")
    #     )

    def send_mail(self,r_email,message_part):
        with smtplib.SMTP(host=self.host_name, port=self.port_num) as connection:
            connection.starttls()
            connection.login(user=self.sender_email,password=self.sender_pass)
            connection.sendmail(
                from_addr=self.sender_email,
                to_addrs=r_email,
                msg=f"Flight Alert \n\n:{message_part}"
            )