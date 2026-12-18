lst=["Apple", "Banana", "Lemon", "Mango"]

for i in lst:
    print(i)

for x in lst:
    print('Hello')

# Example Display your name 5 times using loops

taples=(1,2,3,4,5)

for t in taples:
    print("Veridique")

print(type((taples)))

strin="nikocomfort"

for i in strin:
    print(i)

# display your name 100 times
# range(): used to create a sequence of numbers

nums=list(range(1,101))

for num in nums:
    print("Alex")
    print(nums)

# Display even numbers between 1 and 50 with loops

my_list=list(range(1,51))

for i in my_list:
    if i%2==0:
        print(i)

# Display numbers divisible by 5 between 100 and 200 using loops

divisible_by5=list(range(100,201))

for i in divisible_by5:
    if i%5==0:
        print(i)

# Display numbers divisible by 5 and 7 between 1 and 200 using loops

divisible_by5and7=list(range(1,201))

for x in divisible_by5and7:
    if x%5==0 and x%7==0:
        print(x)

# in order to have a list horizontally not not vertically we use the .append() method after filtering 

#Display even numbers between 1 and 50 with loops inside a list (Horizongtally)

y=list(range(1,51))
div=[]

for n in y:
    if i%2==0:
        div.append(n)

print(div)

# Display numbers divisible by 5 between 100 and 200 using loops inside a list (horizontally)

divisible_by5=list(range(100,201))

number_list=[]

for d in divisible_by5:
    if d%5==0:
        number_list.append(d)

print(number_list)

# Display numbers divisible by 5 and 7 between 1 and 200 using loops inside a list

numbers=list(range(1,201))
lst=[]

for n in numbers:
    if n%5==0 and n%7==0:
        lst.append(n)
print(lst)




# break-> used to stop/exit the loop