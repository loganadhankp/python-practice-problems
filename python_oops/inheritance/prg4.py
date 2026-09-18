class sbi:
    def sbidisc(self,num):
        self.num=num*0.05
class hdfc:
    def hdfcdisc(self,num1):
        self.num1=num1*0.07
class employee(sbi,hdfc):
    def f1(self):
        print(f"Discount from sbi is: {self.num}")
        print(f"Discount from hdfc is: {self.num1}")
e=employee()
e.sbidisc(1000)
e.hdfcdisc(1000)
e.f1()