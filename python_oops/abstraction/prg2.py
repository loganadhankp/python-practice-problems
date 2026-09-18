from abc import ABC,abstractmethod
class notification(ABC):
    @abstractmethod
    def notify(self,message):
        pass
class email(notification):
    def notify(self,message):
        print(f"Notification sent via email: {message}")
class sms(notification):
    def notify(self,message):
        print(f"Notification sent via sms: {message}")
class whatsapp(notification):
    def notify(self,message):
        print(f"Notification sent via whatsapp: {message}")
c=email().notify("Your order has been shipped.")
d=email().notify("Vinayak is gay")