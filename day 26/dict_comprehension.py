#syntax: new_dict={ney_key:new_value for item in list}
# using dictionary
# new_dict={ney_key:new_value for (key,value) in dict.items()}
import random

#using list
names=["Nitin","Priti","Virat","Rohit"]
dict={student:random.randint(50,99) for student in names}
print(dict)
# {'Nitin': 89, 'Priti': 84, 'Virat': 80, 'Rohit': 81}

#using dict
passed_students={student:marks for (student,marks) in dict.items() if marks>60}
print(passed_students)