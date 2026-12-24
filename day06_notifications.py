class EmailNotifications:
    def send(self, message):
        return(f"Email sent:{message}")

class SmsNotification:
    def send(self, message):
        return(f"SMS Sent:{message}")

class WhatsappNotification:
    def send(self, message):
        return(f"Whatsapp sent:{message}")

def notify(channel, message):
    print(channel.send(message))

notify(EmailNotifications(),"Hello")
notify(SmsNotification(),"Hello")
notify(WhatsappNotification(), "Hello")