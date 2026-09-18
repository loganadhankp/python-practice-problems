class student:
    college = "XYZ College"  # class variable
    def __init__(self, name, age):
        self.name = name  # instance variable
        self.age = age    # instance variable
    def f1(self):
        print("Name:", self.name)
        print("Age:", self.age)
        print("College:", student.college)  # accessing class variable