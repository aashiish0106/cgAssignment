# Q1. Display a Welcome Message

def display_welcome():
    print("================================\n\tWelcome to Python Programming\n\t\tLet's learn Functions!\n================================")

display_welcome()
display_welcome()
display_welcome()


# Q2. Student Introduction Card

def display_student_card(name, age, course):
    print("+--------------------------------+\n|         STUDENT CARD           |\n+--------------------------------+")

    print(f"| Name  : {name:<23}|\n| Age   : {age:<23}|\n| Course: {course:<23}|")

    print("+--------------------------------+")

display_student_card("Aashiish",19,"Btech")

# Q3. Square, Cube, and Double

def calculate_square(number):
    print(f"Square: {number*number}")

def calculate_cube(number):
    print(f"Cube: {number*number*number}")

def calculate_double(number):
    print(f"Double: {number*2}")


calculate_square(4)
calculate_cube(4)
calculate_double(4)


# Q4. Simple Interest Calculator

def calculate_simple_interest(principal, rate, time):
    print(f"Principal: {principal}\nRate: {rate}\nTime: {time}")
    si=(principal*rate*time)/100
    print(f"Simple Interest: {si}")
    print(f"Total: {principal+si}")

calculate_simple_interest(1000,7,6)

# Q5. Even or Odd Checker

def check_even_odd(number):
    if number%2==0:
        print(f"{number} is an Even number.")
    else:
        print(f"{number} is an Odd number.")

check_even_odd(12)
check_even_odd(7)

    