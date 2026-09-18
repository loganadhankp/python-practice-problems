class insurance:
    def salary(self,salary):
        self.num1=salary*0.20
        super().amount(salary)
class emi:
    def amount(self,salary):
        self.num2=salary*0.10
class employee(insurance,emi):
    def f1(self,name,salary):
        super().salary(salary)
        print(f"Name of the employee is: {name}")
        print(f"Insurance amount is: {self.num1}")
        print(f"EMI amount is: {self.num2}")
        print(f"Balance amount is: {salary-(self.num1+self.num2)}")
c=employee()
c.f1("John",10000)
