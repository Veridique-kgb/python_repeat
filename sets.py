fruits={"mango","apple","strawberry","oranges","Banana"}
print(fruits)
print(type(fruits))

# Membership method: in to check if an item exist if yes it returns True if not it returns False

print("oranges" in fruits)

#           Set Methods

# 1. .add(x): adds lone item anywhere in a set

fruits.add("lemon")
print(fruits)

# 2. .update([multiple items]): adds multiple items anywhere in a set

fruits.update(["Cherry", "Grapes"])
print(fruits)

# 3. .remove(item): removes one item from a set

fruits.remove("apple")
print(fruits)

# 4. .discard(item): same as remove

fruits.discard("oranges")
print(fruits)


# 5. .clear(): delete the entire set

fruits.clear()
print(fruits)

#          Exercise

days = {"monday","tuesday","wednesday","thursday", "friday","saturday","sunday","sunday","sunday","sunday"}
print(days)

# 1. Remove friday and sunday from the set using methods.

days.discard("friday")
days.remove("sunday")
print(days)
# Add them back to the set

days.update(["friday","sunday"])
print(days)

# 2. my_list=[10, 20,30,40,10,30,60] avoid repetition and arrange the items in ascending order

# in order to have unique items we need to convert the list to a set
my_list=[10, 20,30,40,10,30,60]
my_list=set(my_list)
print(my_list)

my_list=list(my_list)
my_list.sort()
print(my_list)
