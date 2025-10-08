# Challenge 1: Class Design & Inheritance
class Account:
    def __init__(self, deposit, withdraw, balance):
        self.deposit = deposit
        self.withdraw = withdraw
        self.balance = balance
        

class SavingsAccount(Account):
    def __init__(self, deposit, withdraw, balance, interest_rate):
        super().__init__(deposit, withdraw, balance)
        self.interest_rate = interest_rate

    def calculate_interest(self):
        return self.balance * self.interest_rate / 100

class CheckingAccount(Account):
    def __init__(self, deposit, withdraw, balance, overdraft_limit):
        super().__init__(deposit, withdraw, balance)
        self.overdraft_limit = overdraft_limit
            
    def can_withdraw(self, amount):
        return self.balance - amount >= -self.overdraft_limit
    
    def account_summary(self):
        return f"Checking Account - Balance: ${self.balance}, Overdraft Limit: ${self.overdraft_limit}"
# Usage of Loop
savings1 = SavingsAccount(1000, 200, 800, 5)
savings2 = SavingsAccount(500, 100, 400, 3)
checking1 = CheckingAccount(1200, 300, 900, 200)
accounts = [savings1, savings2, checking1]

# Challenge 2: Refactoring with Composition
class Product:
    def __init__(self, name, price, quantity=0):
        self.name = name
        self.price = price
        self.quantity = quantity
    
    def total_value(self):
        return self.price * self.quantity
    
    def __str__(self):
        return f"{self.name} | Price: ${self.price:.2f} | Quantity: {self.quantity} | Total: ${self.total_value():.2f}"
    

class Inventory:
    def __init__(self):
        self.products = []
    
    def add_product(self, product):
        self.products.append(product)

    def restock(self, product_name, amount):
        for product in self.products:
            if product.name == product_name:
                product.quantity += amount
                print(f"Restocked {amount} units of {product_name}.")
        
        print(f"{product_name} not found - adding as a new product.")
        new_product = Product(product_name, price=0, quantity=amount)
        self.products.append(new_product)
    
    def total_value(self):
        return sum(product.price for product in self.products)
    
    def __str__(self):
        product_lines = "\n".join(str(product) for product in self.products)
        return f"\n--- Inventory ---\n{product_lines}\nTotal Value: ${self.total_value():.2f}\n-------------------"

class Supplier:
    def __init__ (self, name, contact_info):
        self.name = name
        self.contact_info = contact_info
        self.products = []

    def add_product(self, product):
        self.products.append(product)

    def list_products(self):
        return [product.name for product in self.products]
    
    def __str__(self):
        product_names = ", ".join(self.list_products()) or "No products yet"
        return f"Supplier: {self.name}\nContact: {self.contact_infor}\nProducts: {product_names}"
    
# Challenge 3: OOP + File I/O
import csv

class Student:
    def __init(self, name, age, gpa):
        self.name = name
        self.age = int(age)
        self.gpa = float(gpa)

    def __str__(self):
        return f"{self.name} (Age: {self.age}, GPA: {self.gpa:.2f})"
    
class StudentManager:
    def __init__(self, filename):
        self.filename = filename
        self.students = []

    def load_data(self):
        """Read student data from a CSV file and store in Student Objects."""
        try:
            with open(self.filename, more='r', newline='') as file:
                reader = csv.DictReader(file)
                for row in reader:
                    try:
                        student = Student(row['name'], row['age'], row['grade'])
                        self.students.append(student)
                    except (ValueError, KeyError) as e:
                        print(f"Skipping row {row} due to error: {e}")
            print(f"Successfully loaded {len(self.students)} students from {self.filename}")

        except FileNotFoundError:
            print(f"Error: The file '{self.filename}' was not found.")
        except Exception as e:
            print(f"An unexpected error occurred while reading the file: {e}")

    def display_students(self):
        """Prints all student information using the __str__ method."""
        if not self.students:
            print("No students to display.")
            return
        print("\n--- Student List ---")
        for student in self.students:
            print(student)
        print("--------------------")

    def filter_by_gpa(self, min_gpa):
        """Returns a list of students with GPA >= min_gpa."""
        return [student for student in self.students if student.gpa >= min_gpa]
    
    def export_filtered(self, filtered_students, output_file):
        """Exports filtered students to a new CSV file."""
        try:
            with open(output_file, mode='w', newline='', encoding='utf-8') as file:
                writer = csv.writer(file)
                writer.writerow(['name', 'age', 'gpa'])
                for student in filtered_students:
                    writer.writerow([student.name, student.age, student.gpa])
            print(f"Exported {len(filtered_students)} students to '{output_file}'")
        except Exception as e:
            print(f"Error exporting to file: {e}")

            
     
    