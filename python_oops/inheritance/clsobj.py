class car:
    def __init__(self,model,brand):
        self.model=model
        self.brand=brand
    def display(self):
        print("Model:",self.model)
        print("Brand:",self.brand)
c=car("toyota","corolla")
c.display()