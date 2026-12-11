class Car:
    """ """
    def __init__(self, make, model, year):
        self.make = make
        self.model = model
        self.year = year
        self.odometer_reading = 0

    def get_name(self):
        long_name = str(self.year) + ' ' + self.make + ' ' + self.model
        return long_name.title()

    def read_odometer(self):
        #
        print("this car has " + str(self.odometer_reading) + " miles on it.")

    def update_odometer(self, mile):
        #
        if mile >= self.odometer_reading:
            self.odometer_reading = mile
        else:
            print("You can't roll back an odometer!")

    def icrement_odometer(self, mile):
        #
        self.odometer_reading += mile

class ElectricCar(Car):
    """ """
    def __init__(self, make, model, year):
        super().__init__(make, model, year)
    

new_car = Car('audi', 'a4', 2016)
print(new_car.get_name()) 
new_car.update_odometer(500)
new_car.read_odometer()
new_car.icrement_odometer(100)
new_car.read_odometer()
new_car.update_odometer(400)
new_car.read_odometer()
my_tesla = ElectricCar('tesla', 'model s', 2016)
print(my_tesla.get_name())
print("-" * 30)

class Student:
    """Model a student."""

    def __init__(self, name, age):
        self.name = name
        self.age = age

    def introduce(self):
        print(f"My name is {self.name}.")
        print(f"I am {self.age} years old.")


student1 = Student("Ali", 20)
student1.introduce()

class Book:
    """Model a book."""

    def __init__(self, title, author, pages):
        self.title = title
        self.author = author
        self.pages = pages

    def show_info(self):
        print(f"Title : {self.title}")
        print(f"Author: {self.author}")
        print(f"Pages : {self.pages}")


book = Book("Python Crash Course", "Eric Matthes", 550)

book.show_info()

class Rectangle:
    """Model a rectangle."""

    def __init__(self, length, width):
        self.length = length
        self.width = width

    def area(self):
        return self.length * self.width

    def perimeter(self):
        return 2 * (self.length + self.width)


rect = Rectangle(10, 5)

print("Area:", rect.area())
print("Perimeter:", rect.perimeter())


class Circle:
    """Model a circle."""

    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return 3.14 * self.radius ** 2

    def circumference(self):
        return 2 * 3.14 * self.radius


circle = Circle(7)

print("Area:", circle.area())
print("Circumference:", circle.circumference())

class Employee:
    """Model an employee."""

    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def increase_salary(self, amount):
        self.salary += amount

    def show_salary(self):
        print(f"{self.name}'s salary: {self.salary}")


employee = Employee("Sara", 5000)
employee.show_salary()
employee.increase_salary(1500)
employee.show_salary()


class Movie:
    """Model a movie."""

    def __init__(self, title, director, year):
        self.title = title
        self.director = director
        self.year = year

    def show_movie(self):
        print(f"Movie    : {self.title}")
        print(f"Director : {self.director}")
        print(f"Year     : {self.year}")


movie = Movie("Inception", "Christopher Nolan", 2010)
movie.show_movie()

class Laptop:
    """Model a laptop."""

    def __init__(self, brand, cpu, ram):
        self.brand = brand
        self.cpu = cpu
        self.ram = ram

    def turn_on(self):
        print("Laptop is turning on...")

    def turn_off(self):
        print("Laptop is shutting down...")

    def specifications(self):
        print(f"Brand : {self.brand}")
        print(f"CPU   : {self.cpu}")
        print(f"RAM   : {self.ram} GB")


laptop = Laptop("Lenovo", "Core i7", 16)

laptop.specifications()
laptop.turn_on()
laptop.turn_off()


class BankAccount:
    """Model a bank account."""

    def __init__(self, owner, balance):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount
        print(f"{amount} deposited.")

    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
            print(f"{amount} withdrawn.")
        else:
            print("Insufficient balance!")

    def show_balance(self):
        print(f"Owner  : {self.owner}")
        print(f"Balance: {self.balance}")


account = BankAccount("Ali", 1000)

account.show_balance()

account.deposit(500)

account.withdraw(300)

account.show_balance()


class BankAccount:
    """Model a bank account."""

    def __init__(self, owner, balance):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount
        print(f"{amount} deposited.")

    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
            print(f"{amount} withdrawn.")
        else:
            print("Insufficient balance!")

    def show_balance(self):
        print(f"Owner  : {self.owner}")
        print(f"Balance: {self.balance}")


account = BankAccount("Ali", 1000)

account.show_balance()

account.deposit(500)

account.withdraw(300)

account.show_balance()