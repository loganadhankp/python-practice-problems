students = {}

n = int(input("Enter number of students: "))

for i in range(n):
    print("\nStudent", i + 1)

    name = input("Enter Name: ")
    reg = input("Enter Register Number: ")

    m1 = int(input("Enter Mark 1: "))
    m2 = int(input("Enter Mark 2: "))
    m3 = int(input("Enter Mark 3: "))

    total = m1 + m2 + m3
    avg = total / 3

    students[reg] = {
        "name": name,
        "marks": [m1, m2, m3],
        "total": total,
        "avg": avg
    }

def class_report():
    print("\nCLASS REPORT")
    print("Reg No\tName\tTotal\tAverage")

    for reg in students:
        print(reg, "\t", students[reg]["name"], "\t",
            students[reg]["total"], "\t",
            students[reg]["avg"])

def student_report():
    reg = input("Enter Register Number: ")

    if reg in students:
        print("\nSTUDENT REPORT")
        print("Name    :", students[reg]["name"])
        print("Marks   :", students[reg]["marks"])
        print("Total   :", students[reg]["total"])
        print("Average :", students[reg]["avg"])
    else:
        print("Student not found")

while True:
    print("\n1. Class Report")
    print("2. Student Report")
    print("3. Exit")

    ch = input("Enter your choice: ")

    if ch == "1":
        class_report()
    elif ch == "2":
        student_report()
    elif ch == "3":
        print("Program Ended")
        break
    else:
        print("Invalid Choice")