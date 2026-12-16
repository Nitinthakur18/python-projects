import csv
# with open("day 25/weather_data.csv") as data_file:
#     data=csv.reader(data_file)
#     for row in data:
#         print(row)


# print temperature list as integer
with open("day 25/weather_data.csv") as data_file:
    data=csv.reader(data_file)
    temperature=[]
    for row in data:
        if row[1]!="temp":
            temperature.append(int(row[1]))
    print(temperature)        