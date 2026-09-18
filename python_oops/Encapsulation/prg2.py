class company:
    company="google"
    def __init__(self,id,name,salary,address,role):
        self.id=id
        self.name=name
        self.salary=salary
        self.address=address
        self.role=role
    def display(self):
        print("Id:",self.id)
        print("Name:",self.name)
        print("Salary:",self.salary)
        print("Address:",self.address)
        print("Role:",self.role)
        print("Company:",company.company)
s1=company(101,"John",50000,"New York","Manager")
s1.display()