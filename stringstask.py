# Q1. Clean up the following variable to give the clean version in lower case. Using inbuilt methods in the str class 
#name = “  JOHn  .“ to “john”

name="  JOHn  ."
class_name=name.replace('.','').strip().lower()
print(class_name)

#Q2. Slice the below string to get you the resulting sentence:
#sentence_one = “The Dog Breed is German Shepherd” only display “Breed is German”
#sentence_two = “Defeats for the Clinton forces, this was her moment of triumph” only display “Clinton forces”

sentence_one='The Dog Breed is German Shephered'
print(sentence_one.index('B'))
print(sentence_one.index('n'))

print(sentence_one[8:23])

sentence_two='Defeats for the Clinton forces, this was her moment of triumph'
print(sentence_two.index('C'))
print(sentence_two.index('s',16))

print(sentence_two[16:30])

name="   Veridique     L"
name1=name.strip('L')
print(name1)

#Q3. Split the below sentence using a semicolon i.e ; And display length of the result. 
#“The lazy dog; ran so fast; it hit the wall.”

sentence_three="The lazy dog; ran so fast; it hit the wall."
result=sentence_three.split(';')
print(result)

print(len(result))

#Q4. first_name="  Joh.n"  last_name="   Do,e" Clean up and display Full name i.e John Doe

first_name='  Joh.n'
first_name=first_name.lstrip().replace('.','')
print(first_name)
last_name='   Do,e'
last_name=last_name.lstrip().replace(',','')
print(last_name)

full_name=first_name+" "+last_name
print(full_name)

#Q5. Having the string r = '["E","W","C"]' , Manipulate it to display EWC
r = '["E","W","C"]'
r=r.replace(",","")
r=r.replace('"','')
r=r.replace("[","")
r=r.replace("]","")
print(r)