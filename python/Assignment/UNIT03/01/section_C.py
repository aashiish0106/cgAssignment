# Section C — Default and Keyword Arguments

# Q11. Personalized Greeting
def greet_user(name, message="Welcome to Python!"):
    print("Hello",name)
    print(message)

greet_user("Rahul", "Good Morning!")
greet_user("Priya")
greet_user("Aman", message="Keep Learning!")

# Q12. Electricity Bill Calculator

def calculate_electricity_bill(units, rate=7):
    return units*rate

bill_1 = calculate_electricity_bill(100)
bill_2 = calculate_electricity_bill(100, 8)
bill_3 = calculate_electricity_bill(rate=6, units=100)

print(bill_1)
print(bill_2)
print(bill_3)

# Q13. Employee Salary Calculator

def calculate_salary(basic_salary, bonus=2000, deduction=500):
    print(basic_salary+bonus-deduction)

calculate_salary(25000)
calculate_salary(25000, 3000)
calculate_salary(25000, 3000, 1000)
calculate_salary(basic_salary=25000, deduction=800, bonus=4000)

