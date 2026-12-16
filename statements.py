# CONDITIONAL STATEMENTS

#1. IF STATEMENT

#syntax
#if statement:
    #block of code
# examples

if 20>10:
    print("20 is greater")

if 20>50:
    print("20 is greater")
# This is executed because the condition is met (true) otherwise it couldn't be executed

password='Hello'

Correct_password='Admin1234'

if Correct_password==password:
    print('Access granted')

Email='Kgb123@gmail.com'

Correct_email='Kgb123@gmail.com'

if Correct_email==Email:
    print('Access granted')

# 2. IF ELSE STATEMENT

#syntax

#if statement:
    # if block of Code
#else:
     # else block of code

# examples
# Ex1.

if 20>50:
    print("20 is greater")
else:
    print('20 is less')

# Ex2. a).

password='Hello'

Correct_password='Admin1234'

if Correct_password==password:
    print('Access granted')
else:
    print('Access denied')

# Ex2. b). 

Correct_password='Hello'

if Correct_password==password:
    print('Access granted')
else:
    print('Access denied')

#Ex3. Chech if a variable temeperature is above 30 print "Too hot" otherwise print 'Normal temperature'

temperature=27

if temperature>30:
    print('Too hot')
else:
    print('Normal temperature')

# IF ELIF ELSE STATEMENTS: used when we have multiple conditions with different outcomes

# Syntax 

# if condition:
        #if block
# elif condition:
        # elif block
# else condition:
        # else block

# Examples

# Ex1. 
# Age above 60: old
# Age above 25: Adult
# Age above 13: Teen
# otherwise: Child

# a). 

age=70

if age>60:
    print('Old')
elif age>25:
    print("Adult")
elif age>13:
    print("Teen")
else:
    print('Child')

# b). 

age=5

if age>60:
    print('Old')
elif age>25:
    print("Adult")
elif age>13:
    print("Teen")
else:
    print('Child')

#Ex2.: Check if a varibale temeperature is above 40 print "Too hot", temperature above 25 print "Normal temperature", 
# temperature above 15 print "Warm temperature" otherwise print "Cold temperature"

temperature=17

if temperature>40:
    print("Too hot")
elif temperature>25:
    print('Normal temperature')
elif temperature>15:
    print("Warm temperature")
else:
    print("Cold temperature")

# NESTED IF STATEMENT

# A nested if statement is a series of if statements inside one another. 
# Each if statement is executed based on the condition of the previous one
    
# Syntax

# if condition1:
#     code block for condition1
#     if condition2:
#         code block for condition2
#     else:
#         code block for the else case of condition2
# else:
#     code block for the else case of the condition1 if statement

# Examples 

# 1. write a program that takes users age as input
# if the age is 18 and above ,check if they have  drivers license if they do we print you are eligible to drive
# if they dont have a drivers license print you are not eligible to drive
# otherwise you are too young to drive

age=int(input('Enter your age: '))

if age>=18:
    dl_status=str(input('Do you have a driver license: ')).lower()
    if dl_status=="Yes":
        print('You are eligible to drive')
    else:
        print("You are not eligible to drive")
else:
    print("You are too young to drive")

2.# Write a program that:
# = > Takes the user's credit score and annual income as input.
# =>If the credit score is above 700, check if the income is above 50,000:
# =>If both conditions are met, print "Loan approved."
# =>If only the credit score is high, print "Income requirement not met."
# =>If the credit score is below 700, print "Credit score too low."

credit_score=int(input("Enter your credit score: "))
annual_income=float(input("Enter your annual income: "))

if credit_score>700:
    if annual_income>50000:
        print("Loan approved")
    else:
        print("Income requirement not met")
else:
    print('credit score too low')







