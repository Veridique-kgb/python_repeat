fruits=('apple','pineapple','quava','grapes','banana')
print(fruits)
print(type(fruits))

#display grapes
print(fruits[3])

# display pineapple,quava,grapes

print(fruits[1:4])

# Since tuples are not changeable (immutable) to do any update (change) you need to convert it to list first

# example; change banana to lemon

fruits=list(fruits)
print(type(fruits))

fruits[4]='lemon'
print(fruits)

# convert it back to tuple
fruits=tuple(fruits)
print(type(fruits))

#Exercises

days = ("monday","tuesday","wednesday","thursday", "friday","saturday","sunday")
#1. Find wednesday using an index

print(days[2])
#2. Using a function a find the length of the tuple.

print(len(days))
#3. Replace Thursday with Thur

days=list(days)
print(type(days))

days[3]="Thur"
print(days)

days=tuple(days)
print(type(days))
