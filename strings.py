first_name='Veridique'
second_name='Kigabo'

print(type(first_name))

full_name=first_name+second_name

print(full_name)

#Have the name with a space between

full_name=first_name+' '+second_name

print(full_name)


# Indexing and slicing

# Indexing: Every character in a string has a number representation 
# called Index (number position of a charcter in a string)

my_name='Techcamp Kenya'
print(my_name[5])

# Display K

print(my_name[-5])

# from left to the right

print(my_name[9])

# Slicing: To extract a part of a string
# Formula: variable[start_index:end_index+1]

#Display Tech

print(my_name[0:4])

#Display Kenya

print(my_name[9:14])

# Display camp

print(my_name[4:8])

#len(): Used to count the number of characters in a string

#How many characters are in Techcamp Kenya

print(len(my_name))

#Methods: Used to modify (manipulate) a string

text="I am a student"

#.lower()
print(text.lower())

#.upper()
print(text.upper())

#.title()
print(text.title())

#.strip(): used to clean (remove) spaces in a string

text='     I am a student     '
print(text)

text=text.strip()
print(text)

#.split
email='veridiquekgb@gmail.com'
print(email.split('@'))

#exercise: use methods to convert 'tecHCaMP keNYa     ' to "Techcamp Kenya"

school_name='     tecHCaMP keNYa     '
stripped=school_name.strip()
print(stripped)

titled=stripped.title()
print(titled)

#Home work: Slide 27

#




