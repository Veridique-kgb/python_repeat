fruits=['Banana','Apple','Mango','pineapple','grapes']

print(fruits)
print(type(fruits))

#ordered
print(fruits[1])

#slicing[start_index:end_index+1]
print(fruits[1:3])

#display 'Mango','pineapple','grapes

print(fruits[2:5])

#Updating items in a list ex: 'Mango' to "Oranges"

fruits[2]='oranges'
print(fruits)

# counting number of items in a list

print(len(fruits))

#in operator: used to check for the membership (if an item exist)

print('Apple' in fruits)

#List methods
numbers=[10,20,30,40,50]

#1. append(): adds an item at the end of the list

numbers.append(60)
print(numbers)

#2. insert(): adds an item at a specified index
numbers.insert(1,70)
print(numbers)

#3. pop(): removes an item at the end 

numbers.pop()
print(numbers)

#4. remove(): removes a specified item

numbers.remove(70)
print(numbers)

my_list=['alex','mike',[10,20,['apple','mango',['jane', 'mary']],30],True,False]

#display False

print(my_list[4])

# display 10
print(my_list[2][0])

#display apple

print(my_list[2][2][0])

#display mary

print(my_list[2][2][2][1])
