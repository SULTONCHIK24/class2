class Animal:
    type = "Mammal"
    def __init__(self, name, age):
        self.name = name
        self.age = age
hayvon = Animal("Lion", 5)
# print(hayvon.name)
# print(hayvon.age)
# hayvon.age = 6
# print(hayvon.age)
print("*" * 20)
class Laptop:
    def __init__(self, brand, model, price,ram):
        self.brand = brand
        self.model = model
        self.price = price
        self.ram = ram
    def __str__(self):
        return f"Mening noutbookim {self.brand} {self.model} -narxi ${self.price}, RAM(tezkor xotira): {self.ram}GB"
laptop1 = Laptop("DELL", "Precision 5510", 500,32)
print(laptop1)
print("*" * 20)

class Student:
    school="mars school"
    def __init__(self, name, age, grade):
        self.name = name
        self.age = age
        self.grade = grade
    def __str__(self):
        return f"Talaba: {self.name}, Yoshi: {self.age}, Sinfi: {self.grade}, Maktab: {self.school}"
student1 = Student("Ali", 20, "10-sinf")
print(student1)
student1.name = "Vali"
print(student1)
print("*" * 20)
class Phone:
    genation = 8
    def __init__(self, brand, model, price):
        self.brand = brand
        self.model = model
        self.price = price
        
    def __str__(self):
        return f"Telefon: {self.brand} {self.model}, Narxi: ${self.price},avlod: {self.genation}"
phone1 = Phone("Apple", "iPhone 12", 999)
print(phone1)

