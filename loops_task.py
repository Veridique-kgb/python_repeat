# Qn1. Write a program that displays a numbers 1 to 50 inside a list.

numbers=list(range(1,51))
lst=[]

for i in numbers:
    lst.append(i)
print(lst)

# Qn2. From 1 above display the ones divisible by 7 or 5 inside a list.

numbers=(range(1,51))
div=[]

for i in numbers:
    if i%7==0 or i%5==0:
        div.append(i)
print(div)

# Qn3. Find sum and average of values in the range between 10 to 40

# Qn4. Put in a list the first 10 odd numbers between 10 to 50. 


# Qn5. write a program that takes a number as input and prints its multiplication table up to 10 using a for loop.

# Qn6. write a program that counts and prints the number of even numbers between 1 and 50 using a for loop

num=list(range(1,51))
even=[]

for i in num:
    if i%2==0:
        even.append(i)
print(len(even))
print(even)

# Qn7. ls1 = [ (“Jay”, ‘20’), (“Mo”, ‘30’), (“Mya”, ‘32’) ]
#Display the total quantity of the 3 above.

#Qn8. Write a program that let the user input the password 




