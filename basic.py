import random

#variable
a = float(input("enter 1st num "))
b = float(input("enter 2nd num "))

op = input("select any +,-,*,/ ")

if op == "+":
    print(a+b)
elif op == "-":
    print(a-b)
elif op == "*":
    print(a*b)
elif op == "/":
    print(a/b)
else:
    print("invalid operator")


#loop
n = int(input("enter number: "))
is_prime = True
for i in range(2,n):
    if n%i == 0:
        is_prime = False
        break

if is_prime and n>1:
    print("prime")
else:
    print("not prime")


#function and args
def calculate_grade(marks):
    if marks >= 90:
        return "A"
    elif marks >= 75:
        return "B"
    elif marks >= 60:
        return "C"
    else:
        return "Fail"

marks = int(input("enter mark: "))
grade = calculate_grade(marks)
print("grade: ", grade)


#list

students = []

for i in range(3):
    name = input("Enter name: ")
    students.append(name)

print("\nStudent List:")

for name in students:
    print(name)

students.remove(students[0])

print("\nAfter Removal:")

for name in students:
    print(name)


#dictionary
employee ={
    "name":"Rozy",
    "age": 21,
    "salary" :50000
}

print("Employee Details")

for key, value in employee.items():
    print(key, ":", value)


#Number guessing game
secret = random.randint(1,100)

while True:
    guess = int(input("enter num"))

    if guess == secret:
        print("wonn")
        break
    
    elif guess<secret:
        print("too low")
       
    else:
         print("too high")


#file read and write

with open("notes.txt","w") as file:
    file.write("Pyhton is awesome")

with open("notes.txt","r") as file:
    print(file.read())

#student management sys CRUD

students = {}

while True:

    print("\n1. Add Student")
    print("2. View Students")
    print("3. Update Student")
    print("4. Delete Student")
    print("5. Exit")

    choice = input("Enter choice: ")

    if choice =="1":

        roll = input("Roll No: ")
        name = input("Name: ")
        students[roll] = name
        print("Student Added")
    
    elif choice == "2":
        print("\nstudents list")
        for roll, name in students.items():
            print(roll, "-", name)
    
    elif choice =="3":
        roll = input("Enter roll no: ")

        if roll in students:
            students[roll] = input("new name: ")

            print("updated")
        
        else:
            print("not found")
    
    elif choice == "4":
        roll = input("Enter roll no: ")

        if roll in students:

            del students[roll]

            print("deleted")
        else:
            print("student not found")
            
    elif choice == "5":

        print("Goodbye")
        break

    else:

        print("Invalid Choice")



