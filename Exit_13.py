class Appliance:
    def turn_on(self):
        print("Appliance is turned on")


class WashingMachine(Appliance):
    def wash(self):
        print("Washing clothes")


# 1. Appliance and WashingMachine
washing_machine = WashingMachine()
washing_machine.turn_on()
washing_machine.wash()


class Payment:
    def pay(self):
        print("Processing payment")


class CreditCard(Payment):
    def pay(self):
        print("Processing credit card payment")


class PayPal(Payment):
    def pay(self):
        print("Processing PayPal payment")


# 2. Payment Methods
CreditCard().pay()
PayPal().pay()


class BankAccount:
    def __init__(self, account_holder, balance):
        self.account_holder = account_holder
        self.balance = balance

    def display_balance(self):
        print(f"Account holder: {self.account_holder}")
        print(f"Balance: ${self.balance:.2f}")


class SavingsAccount(BankAccount):
    def __init__(self, account_holder, balance, interest_rate):
        super().__init__(account_holder, balance)
        self.interest_rate = interest_rate

    def display_account_info(self):
        self.display_balance()
        print(f"Interest rate: {self.interest_rate}%")


# 3. Bank Account
savings_account = SavingsAccount("Avery Patel", 2500, 3.5)
savings_account.display_account_info()


class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def calculate_salary(self):
        return 3000


class Manager(Employee):
    def __init__(self, name, salary, department):
        super().__init__(name, salary)
        self.department = department

    def calculate_salary(self):
        return 5000


# 4. Employee and Manager
manager = Manager("Jordan Lee", 5000, "Engineering")
print(f"Manager: {manager.name}, salary: ${manager.salary}, department: {manager.department}")
print(f"Calculated salary: ${manager.calculate_salary()}")


class Person:
    def role(self):
        print("I am a person")


class Teacher(Person):
    def role(self):
        print("I am a teacher")


# 5. Person and Teacher
Person().role()
Teacher().role()


class Shape:
    def area(self):
        print("Calculating area")


class Rectangle(Shape):
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height


class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return 3.14 * self.radius * self.radius


# 6. Shape Area
rectangle = Rectangle(5, 4)
circle = Circle(3)
print(f"Rectangle area: {rectangle.area()}")
print(f"Circle area: {circle.area():.2f}")


class Student:
    def __init__(self, name, student_id):
        self.name = name
        self.student_id = student_id

    def display_info(self):
        print(f"Student: {self.name} (ID: {self.student_id})")


class ExamStudent(Student):
    def __init__(self, name, student_id, math_marks, science_marks, english_marks):
        super().__init__(name, student_id)
        self.math_marks = math_marks
        self.science_marks = science_marks
        self.english_marks = english_marks

    def calculate_average(self):
        return (self.math_marks + self.science_marks + self.english_marks) / 3

    def get_grade(self):
        average = self.calculate_average()
        if average >= 90:
            return "A"
        if average >= 80:
            return "B"
        if average >= 70:
            return "C"
        return "F"

    def display_result(self):
        self.display_info()
        print(f"Average: {self.calculate_average():.2f}")
        print(f"Grade: {self.get_grade()}")


# 7. School Grading System
exam_student = ExamStudent("Sam Rivera", "S104", 92, 85, 89)
exam_student.display_result()


class Transport:
    def __init__(self, distance):
        self.distance = distance

    def calculate_fare(self):
        raise NotImplementedError("A transport type must define its fare rate")


class Bus(Transport):
    def calculate_fare(self):
        return self.distance * 2


class Train(Transport):
    def calculate_fare(self):
        return self.distance * 5


class Taxi(Transport):
    def calculate_fare(self):
        return self.distance * 10


# 8. Transport Fares
for transport in (Bus(10), Train(10), Taxi(10)):
    print(f"{transport.__class__.__name__} fare: ${transport.calculate_fare():.2f}")


class Customer:
    def __init__(self, customer_name, customer_id):
        self.customer_name = customer_name
        self.customer_id = customer_id

    def display_customer(self):
        print(f"Customer: {self.customer_name} (ID: {self.customer_id})")


class ElectricityBill(Customer):
    def __init__(self, customer_name, customer_id, units_consumed):
        super().__init__(customer_name, customer_id)
        self.units_consumed = units_consumed

    def calculate_bill(self):
        units = self.units_consumed
        first_tier = min(units, 100) * 2
        second_tier = min(max(units - 100, 0), 100) * 3
        remaining_tier = max(units - 200, 0) * 5
        return first_tier + second_tier + remaining_tier

    def display_bill(self):
        self.display_customer()
        print(f"Units consumed: {self.units_consumed}")
        print(f"Electricity bill: ${self.calculate_bill():.2f}")


# 9. Electricity Bill Calculator
electricity_bill = ElectricityBill("Taylor Morgan", "C208", 250)
electricity_bill.display_bill()
