person={
    'name':'Alex',
    'id':345362,
    'age':22,
    'city':'Kisumu'
}
print(person)
print(type(person))

# We use the Key to display values

print(person['name'])
print(person['age'])

# adding an item: adding an non existing item (key:value)

person['state']='Kenya'
print(person)

# updating a dictionary: assigning a new value to the existing key

person['age']=40
print(person)

# deleting a specific item (removing a key:value pair from a dictionary) from a dict

del person['city']
print(person)

#N.B: be sure to specify the item you want to delete otherwise the entire dictionary will be cleared

#                 Dict Methods

# Keys(): displays a list of all keys
print(person.keys())

# values(): displays a list of all values
print(person.values())

# items(): displays a list of tuples of each property
print(person.items())
# .get(key): displays a specific value of the mentioned key
print(person.get('age'))

# .clear(): deletes the entire dictionary
