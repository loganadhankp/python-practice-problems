from abc import ABC,abstractmethod
class payment(ABC):
    @abstractmethod
    def pay(self,amount):
        pass
class creditcard(payment):
    def pay(self,amount):
        print(f"Payment of {amount} made using credit card.")
class upi(payment):
    def pay(self,amount):
        print(f"Payment of {amount} made using upi.")
pay1=creditcard()
pay1.pay(1000)