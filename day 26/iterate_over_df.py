
import pandas
students={
    "names":["Nitin","Priti","Virat"],
    "marks":[80,87,68]
}
new_df=pandas.DataFrame(students)
# print(new_df)

#loop through dataframe
for (index,row) in new_df.iterrows():
    print(index)
    print("\n")
    print(row)