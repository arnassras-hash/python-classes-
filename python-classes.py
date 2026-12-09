
class Car:
    def __init__(self, color="", year=0, model=""):
        self.color = color
        self.year = year
        self.model = model

    def start(self):
        print(f"{self.model} ({self.color}) started.")

    def stop(self):
        print(f"{self.model} stopped.")

    def accelerate(self, speed_up=10):
        print(f"{self.model} accelerates by +{speed_up} km/h.")


class Book:
    def __init__(self, title, author, pages):
        self.title = title
        self.author = author
        self.pages = pages
        self.current_page = 1

    def read(self, pages_count):
        self.current_page = min(self.pages, self.current_page + pages_count)
        print(f"Reading '{self.title}' on page {self.current_page}/{self.pages}.")


class Student:
    def __init__(self, name, group, gpa=0.0):
        self.name = name
        self.group = group
        self.gpa = gpa

    def update_gpa(self, new_gpa):
        self.gpa = new_gpa
        print(f"{self.name} ({self.group}) new GPA: {self.gpa}.")


class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount
        print(f"Deposited {amount}. Balance: {self.balance}.")

    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
            print(f"Withdrew {amount}. Balance: {self.balance}.")
        else:
            print("Insufficient funds.")


class Player:
    def __init__(self, nickname, hp=100, attack=15):
        self.nickname = nickname
        self.hp = hp
        self.attack = attack

    def take_damage(self, damage):
        self.hp = max(0, self.hp - damage)
        print(f"{self.nickname} took {damage} dmg. HP left: {self.hp}.")


# Примеры объектов (как Red Car, Blue Car, Black Car на слайде)
red_car = Car("Red", 2022, "Toyota")
blue_car = Car("Blue", 2024, "BMW")
black_car = Car("Black", 2020, "Audi")

red_car.start()
book = Book("Clean Code", "Robert Martin", 464)
book.read(30)
student = Student("Alex", "CS-101", 4.5)
student.update_gpa(4.7)
acc = BankAccount("Alex", 1000)
acc.deposit(500)
player = Player("ProGamer", 100, 25)
player.take_damage(20)
