# Section B — Statement-Based Programming Questions (Q19–Q35)

# Q19. Personal Greeting Function

# def greet_student():
#     student_name=input("Enter Your Name: ")
#     print("Welcome to Python",student_name)

# greet_student()
# greet_student()

# Q20. Simple Calculator Using Functions

# def addition(num1,num2):
#     return num1+num2

# def subtraction(num1,num2):
#     return num1-num2

# def multiplication(num1,num2):
#     return num1*num2

# def division(num1,num2):
#     return num1/num2



# result=addition(2,3)
# print(result)

# result=subtraction(2,3)
# print(result)

# result=multiplication(2,3)
# print(result)

# result=division(2,3)
# print(result)


# Q21. Student Marks and Result Display

# def display_result(name,marks):
#     percentage=(marks/100)*100
#     print(name)
#     print(marks)
#     print(percentage)

# display_result("Unnatii",98)
# display_result("Unna",97)
# display_result("Aashiii",99)

# # Q22. Counter Using a Global Variable

# visitor_count=0

# def record_visit():
#     global visitor_count
#     visitor_count+=1
    

# record_visit()
# record_visit()
# record_visit()
# record_visit()
# record_visit()
# record_visit()

# print("Visitor Count",visitor_count)


# Q23. Shopping Cart Total Using a Global Variable

total_amount=0

def add_item(price):
    global total_amount
    total_amount+=price

add_item(100)
add_item(200)
add_item(100)
add_item(200)

print(total_amount)

# Q24. Temperature Conversion Functions

def celsius_to_fahrenheit(temp):
    converted_temp=(temp*(9/5)+32)
    print(converted_temp)

def fahrenheit_to_celsius(temp):
    converted_temp=((temp-32)/(9/5))
    print(converted_temp)

celsius_to_fahrenheit(0)
fahrenheit_to_celsius(100)

# Q25. Find the Largest of Three Numbers Using a Function

def find_largest(num1,num2,num3):
    if num1>num2 and num1>num3 :
        print(f"{num1} is the highest.")
    elif num2>num1 and num2>num3:
        print(f"{num2} is the highest.")
    else:
        print(f"{num3} is the highest.")

find_largest(10,20,5)

# Q26. Employee Salary Calculator

def calculate_salary(salary):
    hra=salary*(20/100)
    tra=salary*(10/100)
    gross_salary=salary+hra+tra
    print(f"Basic Salary: {salary}")
    print(f"House rent allowance: {hra}")
    print(f"Travel allowance: {tra}")
    print(f"Gross Salary: {gross_salary}")

calculate_salary(20000)
calculate_salary(60000)
calculate_salary(40000)

# Q27. Exam Attempt Tracker

attempt_count=0

def record_attempt():
    global attempt_count
    attempt_count+=1
    print(f"Current Attempts: {attempt_count}")

record_attempt()
record_attempt()

# Q28. Login System with a Nested Function

def login_system():
    userName="aashiish0106"
    password="unnatisays01"
    def check_credentials(entered_user_name,entered_password):
        # entered_user_name=input("Enter the user name: ")
        # entered_password=input("Enter the password: ")

        if entered_user_name==userName:
            print("Login successful")
        else:
            print("Invalid username or password")

    check_credentials("sdnjnw","dj3hniu")
    check_credentials("wj2nd","jwdn2ujdn")
    check_credentials("efnk3jn","2jdnj")

login_system()

        

# Q29. Bank Account with a Nested Function

def bank_account():
    balance=2000
    def show_balance():
        print(balance)
    show_balance()
    balance+=1000
    show_balance()

bank_account()

# Q30. Bank Deposit and Withdrawal Using nonlocal

def bank_account():
    balance=5000
    def deposite(amount):
        nonlocal balance
        balance=balance+amount
        print(balance)

    def withdrawl(amount):
        nonlocal balance
        if amount<=balance:
            balance=balance-amount
            print(balance)
        else:
            print("Insufficient fund")
        print(balance)
    deposite(1000)
    withdrawl(2000)


bank_account()

# Q31. Student Performance Analyzer with Nested Functions

def analyze_student(name,marks01,marks02,marks03):
    def calculate_total():
        total=marks01+marks02+marks03
        print(total)
        def calculate_average():
            average=total/3
            print(average)
            def display_report():
                print("Name: ",name)
                print("Total: ",total)
                print("Average: ",average)
            display_report()
        calculate_average()
    calculate_total()

analyze_student("Aashiish",85,95,75)
analyze_student("Unnatiii",98,99,100)
analyze_student("Unna",98,78,100)


# Q32. Digital Wallet with Nested Functions

def digital_wallet():
    balance=1000
    def add_money(amount):
        nonlocal balance
        balance+=amount
    def spend_money(amount):
        nonlocal balance
        balance-=amount
    def show_balance():
        print(balance)

    add_money(100)
    spend_money(400)
    show_balance()

digital_wallet()

# Q33. Electricity Bill Calculator with Nested Functions

# def electricity_bill(unit_used):
    
#     def calculate_charge():
#         charge=0
#         if unit_used<=100 and unit_used>0 :
#             charge=unit_used*2
#         elif unit_used>100 and unit_used<=200 :
#             after_100=200-unit_used
#             charge=(100*2)+(after_100*3)
#         elif unit_used>500:
#             charge=unit_used*5
#         def calculate_surcharge():
#             surcharge=charge*(5/100)
#             def display_bill():
#                 print(charge+surcharge)
#             display_bill()
#         calculate_surcharge()
#     calculate_charge()

# electricity_bill(300)





