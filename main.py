# ==========================================
# Assessment 2 - Object Oriented Programming
# ==========================================

print("\n========== Task 1: Animal, Dog, Cat ==========")

class Animal:
    def sound(self):
        print("Animals make different sounds.")

class Dog(Animal):
    def sound(self):
        print("Dog says: Bark")

class Cat(Animal):
    def sound(self):
        print("Cat says: Meow")

dog = Dog()
cat = Cat()

dog.sound()
cat.sound()


print("\n========== Task 2: Vehicle -> Car -> ElectricCar ==========")

class Vehicle:
    def start(self):
        print("Vehicle Started")

class Car(Vehicle):
    def drive(self):
        print("Car is Driving")

class ElectricCar(Car):
    def charge(self):
        print("Electric Car is Charging")

tesla = ElectricCar()
tesla.start()
tesla.drive()
tesla.charge()


print("\n========== Task 3: Method Overriding ==========")

class Bird:
    def fly(self):
        print("Bird can fly")

class Penguin(Bird):
    def fly(self):
        print("Penguin cannot fly")

bird = Bird()
penguin = Penguin()

bird.fly()
penguin.fly()


print("\n========== Task 4: Multiple Inheritance ==========")

class Camera:
    def click_photo(self):
        print("Photo Captured")

class Phone:
    def make_call(self):
        print("Calling...")

class SmartPhone(Camera, Phone):
    pass

mobile = SmartPhone()
mobile.click_photo()
mobile.make_call()


print("\n========== Task 5: Polymorphism ==========")

class Circle:
    def draw(self):
        print("Drawing Circle")

class Rectangle:
    def draw(self):
        print("Drawing Rectangle")

class Triangle:
    def draw(self):
        print("Drawing Triangle")

def show_shape(shape):
    shape.draw()

show_shape(Circle())
show_shape(Rectangle())
show_shape(Triangle())


print("\n========== Task 6: Bank System ==========")

class BankAccount:
    def __init__(self, balance):
        self.balance = balance

    def display(self):
        print("Balance:", self.balance)

class SavingsAccount(BankAccount):
    def add_interest(self):
        self.balance += 500

class CurrentAccount(BankAccount):
    def withdraw(self, amount):
        self.balance -= amount

saving = SavingsAccount(10000)
saving.add_interest()
saving.display()

current = CurrentAccount(15000)
current.withdraw(2000)
current.display()


print("\n========== Task 7: Private Attribute ==========")

class Student:
    def __init__(self):
        self.__marks = 0

    def set_marks(self, marks):
        self.__marks = marks

    def get_marks(self):
        return self.__marks

student = Student()
student.set_marks(95)

print("Marks:", student.get_marks())


print("\n========== Task 8: Teacher and Student ==========")

class Person:
    def __init__(self, name):
        self.name = name

class Teacher(Person):
    def introduce(self):
        print(f"Teacher: {self.name}")

class SchoolStudent(Person):
    def introduce(self):
        print(f"Student: {self.name}")

teacher = Teacher("Mr. Sharma")
student = SchoolStudent("Virat")

teacher.introduce()
student.introduce()


print("\n========== Task 9: MusicPlayer ==========")

class MusicPlayer:
    def play(self):
        print("Playing Music")

class Spotify(MusicPlayer):
    def play(self):
        print("Playing Music on Spotify")

music = Spotify()
music.play()


print("\n========== Task 10: super() ==========")

class Parent:
    def __init__(self):
        print("Parent Constructor")

class Child(Parent):
    def __init__(self):
        super().__init__()
        print("Child Constructor")

child = Child()