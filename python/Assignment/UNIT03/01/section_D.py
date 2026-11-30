# Section D — Applying Functions with Previously Learned Topics

# Q14. Number Digit Counter
import math
def count_digits(number):
    digits=int(math.log10(number))+1
    return digits

count = count_digits(48262)
print("Total digits:", count)

# Q15. Sum of Digits

def sum_of_digits(number):
    digits=int(math.log10(number))+1
    sum=0
    for i in range(1,digits+1):
        lst=number%10
        sum=sum+lst
        number=number//10

    return sum

result = sum_of_digits(482)
print("Sum of digits:", result)

# Q16. Reverse a Number


def reverse_number(number):
    digits=int(math.log10(number))+1
    rev=0
    for i in range(1,digits+1):
        lst=number%10
        rev=(rev*10)+lst
        number=number//10

    return rev

result = reverse_number(4826)
print("Reversed number:", result)


# Q17. Palindrome Number Checker

def is_palindrome(number):
    checkNum=number
    digits=int(math.log10(number))+1
    rev=0
    for i in range(1,digits+1):
        lst=number%10
        rev=(rev*10)+lst
        number=number//10
    if rev==checkNum:
        return True
    else:
        return False

result = is_palindrome(121)
print(result)
    
# Q18. Prime Number Checker

def is_prime(number):
    count=0
    for i in range(1,number+1):
        if count>2:
            return False
        if number%i==0:
            count+=1
    if count==2:
        return True

result = is_prime(8)
print(result)


# Q19. Display Prime Numbers in a Range

def display_primes(start, end):
    countPrime=0
    for i in range(start,end+1):
        count=0
        for j in range(1,i+1):
            if count>2:
                break
            if i%j==0:
                count+=1
        if count==2:
            print(i,end=" ")
            countPrime+=1
    print()
    print(countPrime)
    
display_primes(10, 30)


# Q20. Student Result Report

def display_student_report(name, mark_1, mark_2, mark_3):
    total=mark_1+mark_2+mark_3
    percentage=(total/300)*100
    if percentage>=40:
        result="Pass"
    else:
        result="Fail"

    print("================================")
    print("         STUDENT REPORT")
    print("================================")
    print(f"Name       : Rahul\nSubject 1  : {mark_1}\nSubject 2  : {mark_2}\nSubject 3  : {mark_3}")
    print("--------------------------------")
    print(f"Total      : {total} / 300\nPercentage : {percentage}%\nResult     : {result}")
    print("================================")

display_student_report("Rahul", 75, 80, 65)