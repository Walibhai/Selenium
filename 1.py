name = "Waliullah"
age = 22
pi = 3.14
is_student = True

print(name, age, pi, is_student)


fruits = ["apple", "banana", "cherry"]

for fruit in fruits:
    print(fruit)

def greet(user):
    return f"Hello, {user}!"

print(greet("Waliullah"))

class Student:
    def __init__(self, name, branch):
        self.name = name
        self.branch = branch

    def details(self):
        return f"{self.name} studies {self.branch}"

s = Student("Waliullah", "CSE-IoT")
print(s.details())
