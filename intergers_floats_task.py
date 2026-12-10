# Convert a float to an integer with an inbuilt function in Python
# temp = 56.8926 to 57

temp=56.8926
temp1=round(temp)
print(temp1)

#Convert the float below to give the results as follows
#temp = 56.8926 to 56.89 

temp=56.8926
print(round(temp,2))

#Convert the float below to give the results as follows
#temp = 56.8926 to 56.893 

temp=56.8926
print(round(temp,3))

#Convert the float below to give the results as follows
#temp=56.8926 to 8.926 

temp=56.8926
temp1=str(temp)

temp2=temp1[3:]
print(temp2)

temp3=temp2[0]+'.'+temp2[1:4]
print(temp3)

temp4=float(temp3)
print(type(temp4))

# Convert x=1234.45567 to 1.234

x=1234.45567
x=str(x)

print(type(x))

x1=x[0:4]
print(x1)

x2=x1[0]+'.'+x1[1:]
print(x2)

x2=float(x2)

print(type(x2))


