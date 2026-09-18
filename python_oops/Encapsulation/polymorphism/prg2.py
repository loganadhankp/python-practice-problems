class order:
    def f1(self):
        print("This is the order class method f1.")
class customer(order):
    def f1(self):
        print("This is the customer class method f1.")
c=customer()
c.f1()
