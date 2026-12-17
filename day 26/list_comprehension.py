list=[1,2,4,8]
# new_list=[]
# for i in list:
#     mult_2=i*2
#     new_list.append(mult_2)
# print(new_list)

new_list=[i*2 for i in list]
print(new_list)
name="Nitin"
letter_list=[x for x in name]
print(letter_list)
new_listt=[x*2 for x in range(1,5)]
print(new_listt)

names=["nitin","priti","virat","rohit","sara","goru"]
names_list=[name for name in names if len(name)==4]
print(names_list)
upper_list=[name.upper() for name in names if len(name)>4]
print(upper_list)