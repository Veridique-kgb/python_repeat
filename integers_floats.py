num1="1000"
num2="2000"

total=num1+num2
print(total)

#In order to get a summation we need to convert the string into integers first using the int() function

num1=int(num1)
num2=int(num2)

total=num1+num2
print(total)

#converting int from floats ignores all the numbers after the comma
num3=1234.5678
num4=int(num3)
print(num4)

#Rounding function for floats 

num4=round(num3)
print(num4)

num5=round(num3,2)
print(num5)

#Converting to string for manipulation

# make 566 become 56.6

num6=566
num7=float(num6)

num8=str(num7)
print(type(num8))

num9=num8[0:2]+'.'+num8[2]
print(num9)


