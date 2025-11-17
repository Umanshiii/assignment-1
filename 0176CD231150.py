#Name: Umanshi Gupta
#Enrollment: 0176CD231150
#Batch: 2027
#Batch time:

#conditional statement

#Q1: Check whether a number is positive, negative or zero
'''
num=int(input("Enter the number: "))
if num==0:
    print("The number is zero")
elif num>0:
    print("The number is positive")
else:
    print("The number is negative")

#Q2: Check whether a number is even or odd

num=int(input("Enter the number: "))
if num%2==0:
    print("The number is even")
else:
    print("The number is odd")

#Q3: Check whether a year is a leap year

year=int(input("Enter the year: "))
if (year%4==0 and year%100!=0) or year%400==0:
    print("Leap year")
else:
    print("Not a leap year")

#Q4: Write a program to find the greatest of two numbers.

num1=int(input("Enter the number1: "))
num2=int(input("Enter the number2: "))
if num1==num2:
    print(num1, "is equal to",num2)
elif num1>num2:
    print(num1, "is greater than",num2)
else:
    print(num2, "is greater than",num1)

#Q5: Write a program to check whether a person is eligible to vote (age >= 18)

age=int(input("Enter the age: "))
if age>=18:
    print("The person is eligible to vote")
else:
    print("The person is not eligible to vote")

#Q6: Write a program to check whether a given character is a vowel or consonant.


vowel=['a','e','i','o','u']
vow=input("Enter the alphabet: ").lower()
if vow in vowel:
    print("It is a vowel")
else:
    print("It is a consonant")

#Q7: Write a program to check if a number is divisible by 5.

num=int(input("Enter the number: "))
if num%5==0:
    print("The number is divisible by 5")
else:
    print("The number is not divisible by 5")


#Q8: Write a program to determine whether a given number is a single-digit, two-digit, or more than two-digit number.

num=int(input("Enter the number: "))
count=0
while num!=0:
    remainder=num%10
    num=num//10
    count=count+1
if count==1:
    print("the number is single digit")
elif count==2:
    print("the number is double digit ")
else:
    print("the number is more than double digit")

#Q9: Write a program to check whether a student has passed or failed (passing marks = 40).


marks=int(input("Enter the marks: "))
if marks>=40:
    print("The student has passed")
else:
    print("The student has not passed")

#Q10: Write a program to find whether the entered number is a multiple of both 3 and 7.

num=int(input("Enter the number: "))
if num%3==0 and num%7==0 :
    print("The number is a multiple of both 3 and 7")
else:
    print("The number is not a multiple of both 3 and 7")


#Nested and ladder if

#Q1: Write a program to find the greatest among three numbers.


num1=int(input("Enter the number1: "))
num2=int(input("Enter the number2: "))
num3=int(input("Enter the number3: "))
if num1>=num2:
    if num1>=num3:
        print(num1, "is the greatest")
    else:
        print(num3, "is the greatest")
else:
    if num2>=num3:
        print(num2, "is the greatest")
    else:
        print(num3, "is the greatest")

#Q2: Write a program to classify a person based on age: Child (<13), Teenager (13-19), Adult (20-59), Senior (60+).


age=int(input("Enter the age: "))
if age<13:
    print("The person is a child")
elif age>=13 and age <=19:
    print("The person is a teenager")
elif age>=20 and age<=59:
    print("The person is an adult")
elif age>=60:
    print("The person is senior")
else:
    print("Enter a valid age")

#Q3: Write a program to assign grades based on marks:

marks=int(input("Enter the marks: "))
if marks>=90 and marks<=100:
    print("The student scored A grade")
elif marks>=75 and marks<=89:
    print("The student scored B grade")
elif marks>=50 and marks<=74:
    print("The student scored C grade")
elif marks>=35 and marks<=49:
    print("The student scored D grade")
else:
    print("The student has not passed")

#Q4: Write a program to check the type of triangle (equilateral, isosceles, or scalene) based on sides.

side1=int(input("Enter the sides of triangle : "))
side2=int(input("Enter the sides of triangle : "))
side3=int(input("Enter the sides of triangle : "))
if side1==side2:
    if side2==side3:
        print("It is an equilateral triangle")
    else:
        print("It is an isoceles triangle")
elif side2==side3:
    print("It is an isoceles triangle")
elif side1==side3:
    print("It is an isoceles triangle")
else:
    print("It is an scalene triangle")

#Q5: Write a program to check if a character is uppercase, lowercase, digit, or special symbol.


var=input("Enter the character: ")
if var>='A' and var<='Z':
    print("It is in upper case")
elif var>='a' and var<='z':
    print("It is in lower case")
elif var>='0' and var<='9':
    print("It is digit")

#Q6: Write a program to calculate electricity bill based on units

unit=int(input(" Enter units: "))
if unit<=100:
    bill=unit*5
elif unit>100 or unit<=200:
    bill=unit*7
elif unit>200:
    bill=unit*10
else:
    print("Enter correct unit")
print("Your bill is ₹", bill)


#Q7: Write a program to determine the largest of four numbers using nested if

num1=int(input("Enter the number1: "))
num2=int(input("Enter the number2: "))
num3=int(input("Enter the number3: "))
num4=int(input("Enter the number4: "))
if num1>=num2:
    if num1>=num3:
        if num1>=num4:
            grt=num1
        else:
            grt=num4
    else:
        if num3>=num4:
            grt=num3
        else:
            grt=num4
else:
    if num2>=num3:
        if num2>=num4:
            grt=num2
        else:
            grt=num4
    else:
        if num3>=num4:
            grt=num3
        else:
            grt=num4
print(f"The greatest number is {grt}")

#Q8: Write a program to check if a given year is a century year and also a leap year.

year= int(input("Enter the year:"))
if year%4==0:
    if year%100==0:
        if year%400==0:
            print("The given year is a leap year and also a century year")
        else:
            print("The given year is a century year")
    else:
        print("The given year is a leap year but not a century year")
else:
    print("The given year is neither a leap year nor a century year")

#Q9: Write a program to classify BMI value: Underweight (<18.5), Normal (18.5-24.9), Overweight (25-29.9), Obese (30+).

bmi= int(input("Enter the BMI:"))
if bmi<18.5:
    print("The person is underweight")
elif bmi>=18.5 and bmi<=24.9:
    print("The person is normal")
elif bmi>=25 and bmi<=29.9:
    print("The person is overweight")
else:
    print("The person is obese")

#Q10: Write a program to display the smallest number among three using nested if

num1=int(input("Enter the number1: "))
num2=int(input("Enter the number2: "))
num3=int(input("Enter the number3: "))
if num1>=num2:
    if num2>=num3:
        print(num3, "is the smallest")
    else:
        print(num2, "is the smallest")
else:
    if num1>=num3:
        print(num3, "is the smallest")
    else:
        print(num1, "is the smallest")

#For loop
#Q1: Write a program using a for loop to print all Armstrong numbers between 100 and 999.

l=[]
for num in range(100,1000):
    ans=0
    for temp in str(num):
        ans= ans+int(temp)**3
    if ans==num:
        l.append(num)
print(l)

#Q2: Write a program to generate and display the first n prime numbers using a for loop.

n= int(input("Enter the number: ")) 
for num in range(2, n+1):
    fact=[]
    for x in range(1, n+1): 
        if num>x and num%x==0:
            fact.append(x)
    if len(fact)<2:
        print(num, end=" ")     

#Q3: Write a program to display all numbers from 1 to 500 that are divisible by 3, but the sum of their digits should not exceed 10

for num in range(3, 500, 3):
    sums=0
    for temp in str(num):
        sums= sums+int(temp)
    if sums<=10:
        print(num, end=" ")

#Q4: Write a program using a for loop to print a pyramid of stars (*) of height n.

n=int(input("Enter length:"))
for x in range(1,n+1):
    print("  " * (n - x), end="")
    print("*" * (2 * x - 1))

#Q5: Write a program to accept a string and check whether it is a pangram (contains all 26 alphabets at least once) using a for loop.

s=input("Enter a string: ").lower()
lis=[]
for pan in s:
    if pan not in lis:
        lis.append(pan)
if len(lis)==26:
    print("The string is a pangram")
else:
    print("The string is not a pangram")

#Q6: Write a program using a for loop to print all twin primes between 1 and 100.

prime=[]
for num in range(1, 101):
    fact=[]
    for x in range(1, 101): 
        if num>x and num%x==0:
            fact.append(x)
    if len(fact)<2:
        prime.append(num)
for i in range(len(prime)-1):
    if prime[i+1]-prime[i]==2:
        print((prime[i],prime[i+1]), end=' ')

#Q7: Write a program that accepts a number from the user and prints whether it is a Harshad number using a for loop.

n=int(input(" Enter the number:"))
ans=0
for temp in str(n):
    ans= ans+int(temp)
if n%ans==0:
    print("The string is a harshad number")
else:
    print("The string is not a harshad number")
'''
#Q8: Write a program to generate Pascal’s Triangle up to n rows using a for loop.

n=int(input(" Enter the number:"))
for i in range(n):
    print("  " * (n - i), end="")
    num=1
    for j in range(i+1):
        print(num, end=" ")
        num = num * (i - j) // (j + 1)
    print()
'''
#Q9: Write a program using a for loop to display the sum of the series:

n=int(input(" Enter the number:"))
ans=0
for digit in range(n+1):
    ans=ans+(digit)**2
print(ans)

#Q10: Write a program that accepts a number from the user and prints whether it is a Strong number using a for loop.

num = int(input("Enter a number: "))
ans= 0
for digit in str(num):
    fact = 1
    for i in range(1,int(digit)+1):
        fact= fact*i
    ans=ans+fact
if ans==num:
    print("Strong number")
else:
    print("Not a strong number")

#While loop
#Q1:  Write a program using a while loop to find the reverse of a number and check if the reversed number is prime

num=int(input("Enter the number: "))
temp=num
rev=0
while temp>0:
    rem=temp%10
    rev=rev*10 +rem
    temp=temp//10
if rev>2 and rev%2==0:
    print("Not a prime number")
elif rev==1:
    print("Neither prime nor composite")
else:
    print("prime number")

#Q2: Write a program that continues to accept numbers from the user until the sum of digits of all numbers entered becomes greater than 100.

sum=0
while sum<=100:
    num=int(input("Enter value: "))
    sum=sum + num
    print("sum=", sum)

#Q3: Write a program using a while loop to check whether a number is a Duck number

num=int(input("Enter the number: "))
if '0' in str(num):
    temp=num
    while(temp>=10):
        temp=temp//10
    if temp!=0:
        print("Duck number")
    else:
        print("Not a duck number")
else:
    print("Not a duck number")

#Q4: Write a program using a while loop to accept a number and check if it is a Happy number.

num=int(input(" Enter the number:"))
ans=0
while num != 1 and num != 4:
    for d in str(num):
        ans = ans+ int(d) ** 2
    num = ans
if ans==1:
    print("It is a happy number")
else:
    print("It is not a happy number")

#Q5: Write a program using a while loop to find the largest prime factor of a given number

num=int(input(" Enter the number:"))
i = 2
while i * i <= num:
    if num % i == 0:
        num=num// i
    else:
        i = i+1
print(num)

#Q6: Write a program to repeatedly accept a string from the user until the string entered is a palindrome.

while True:
    string=input("Enter a string: ")
    i= len(string)-1
    rev=""
    while i>=0:
        rev=rev+string[i]
        i=i-1
    if rev==string:
        print("It is a palindrome string")
        break

#Q7: Write a program using a while loop to compute the sum of digits of a number until the result becomes a single-digit number (Digital root). 

num=int(input("Enter a number: "))
while True:
    ans=0
    for digit in str(num):
        ans = ans+ int(digit)
    num=ans
    if ans<10:
        print(ans)
        break

#Q8: Write a program using a while loop to generate the Collatz sequence for a given number

n=int(input("Enter a number: "))
while n != 1:
    print(n, end=" ")
    if n % 2 == 0:
        n //= 2
    else:
        n = 3 * n + 1
print(1)

#Q9:Write a program using a while loop to accept a number and check whether it is a Kaprekar number. 

num = int(input("Enter a number: "))
sq = num * num

d = 0
temp = num
while temp > 0:
    d += 1
    temp //= 10
left = sq // (10 ** d)
right = sq % (10 ** d)

if left + right == num:
    print("Kaprekar number")
else:
    print("Not a Kaprekar number")

#Q10: Write a program to simulate an ATM machine using a while loop where a user can:
#Check balance
#Deposit money
#Withdraw money (only if balance is sufficient)
#Exit
#Continue until the user chooses to exit.

bal = 0

while True:
    print(" WELCOME TO ATM ")
    print("1. Check Balance")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. Exit")
    
    choice = int(input("Enter your choice: "))
    
    if choice == 1:
        print(f"Your balance is: {balance}")
    
    elif choice == 2:
        amount = int(input("Enter amount to deposit: "))
        if amount > 0:
            bal=bal + amount
            print(f"{amount} deposited")
            print(f"New balance: {bal}")
        else:
            print("Invalid deposit amount")
    
    elif choice == 3:
        amount = int(input("Enter amount to withdraw: "))
        if amount <= bal:
            bal= bal- amount
            print(f"{amount} withdrawn")
            print(f"New balance: {bal}")
        else:
            print("Insufficient balance")
            
    elif choice == 4:
        print("Thank you for using the ATM!")
        break
    
    else:
        print("Invalid choice, try again.")
'''











