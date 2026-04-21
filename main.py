class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def introduce(self):
        print(f"Mening ismim {self.name}, yoshim {self.age}")


student1 = Student("Ali", 20)
student1.introduce()

class Car:
    def __init__(self, model, color):
        self.model = model
        self.color = color

    def info(self):
        print(f"Bu {self.model}, rangi {self.color}")

car1 = Car("Cobalt", "Oq")
car1.info()

class Phone:
    def __init__(self, brand, price):
        self.brand = brand
        self.price = price

    def show_price(self):
        print(f"{self.brand} narxi {self.price}")

phone1 = Phone("Phone", "1200$")
phone1.show_price()

class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author

    def about(self):
        print(f"{self.title}: Python, {self.author}: Aliyev")

book1 = Book("Kitob", "Muallif")
book1.about()

class User:
    def __init__(self, username, email):
        self.username = username
        self.email = email

    def display(self):
        print(f"{self.username}: admin, {self.email}: admin@gmail.com")

user1 = User("User", "email")
user1.display()

class City:
    def __init__(self, name, population):
        self.name = name
        self.population = population

    def show_population(self):
        print(f"{self.name} aholisi {self.population}")

city1 = City("Toshkent", "3 mln")
city1.show_population()

class Animal:
    def __init__(self, type, sound):
        self.type = type
        self.sound = sound

    def make_sound(self):
        print(f"{self.type} {self.sound}")

animal1 = Animal("Mushuk", "miyovlaydi")
animal1.make_sound()
