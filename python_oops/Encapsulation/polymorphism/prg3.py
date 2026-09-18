class order:
    def __ini__(self,order_id):
        self.__order_id=order_id
class customer(order):
    def __init__(self,order_id):
        super().__init__(self,order_id)
        print("This is the customer class method f1.")