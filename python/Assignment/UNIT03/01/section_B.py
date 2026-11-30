# # Q6. Find the Larger Number

def find_largest(number_1, number_2):
    if number_1>number_2:
        return (f"Largest number: {number_1}")
    else:
        return (f"Largest number: {number_2}")

result = find_largest(25, 40)
print("Largest number:", result)

# # Q7. Temperature Converter

def celsius_to_fahrenheit(celsius):
    return (celsius*(9/5)+32)

def fahrenheit_to_celsius(fahrenheit):
    return ((fahrenheit-32)/(9/5))

fahrenheit = celsius_to_fahrenheit(0)
print(fahrenheit)

celsius = fahrenheit_to_celsius(98.6)
print(celsius)

# Q8. Understand the Difference Between print() and return

# def calculate_sum_1(a, b):
#     print(a + b)


# def calculate_sum_2(a, b):
#     return a + b

# # calculate_sum_1(10,20)
# # calculate_sum_2(10,20)

# result01=calculate_sum_1(10,20)
# result02=calculate_sum_2(10,20)

# print(result01)
# print(result02)

# Which function returns a value?
# calculate_sum_2

# Why does the first variable contain None?
# because the valuable contains nothing to print

# Can the value displayed by print() be directly stored as the function's return value?

# no

# Q9. Total Marks and Percentage

def calculate_result(mark_1, mark_2, mark_3, mark_4, mark_5):
    total=mark_1+mark_2+mark_3+mark_4+mark_5
    percentage=(total/500)*100
    return total,percentage

total, percentage = calculate_result(75, 80, 65, 90, 70)

print(total)
print(percentage)

# Q10. Rectangle Area and Perimeter

def rectangle_details(length, breadth):
    area=length*breadth
    perimeter=2*(length+breadth)
    return area,perimeter

area, perimeter = rectangle_details(10, 5)

print(area)
print(perimeter)

