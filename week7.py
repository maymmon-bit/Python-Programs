# import csv

# data = [
#     ['Name','Age','Country'],
#     ['Alice',25,'USA'],
#     ['Bob',30,'Canada'],
#     ['Charlie',22,'UK']
# ]
# with open('output.csv','w',newline='') as file:
#     csv_writer=csv.writer(file)
#     csv_writer.writerows(data)

# with open('output.csv','r') as file:
#     csv_reader = csv.reader(file)
#     for row in csv_reader:
#          print(row)

# import os
# tmp = os.getcwd()
# print("Current working directory:",tmp) 

# import math
# print(math.sqrt(63))

# from random import randint
# random_no = randint(1,50)
# print("Random No: ",random_no)

# import datetime as dt
# current_time = dt.datetime.now()
# print("Time:",current_time)

# (Pattern Matching)
# "re" is regular expression. 
# "\d" is digit(0 to 9).
import re
def validate_car_registration(code):
    pattern = re.compile(r'^[A-Z]{2}\d{2}[A-Z]{3}$')
    return bool(pattern.match(code))

# Test cases
# valid_codes = ["DV34JFI","SJ93OJJ","NV09IUR"]
# invalid_codes = ["ABcjfo","CS7475H","vci24ldf","BV24OJN"]

# print("Valid Codes: ")
# for code in valid_codes:
#     print(f"{code}: {validate_car_registration(code)}")

# print("\nInvalid Codes: ")
# for code in invalid_codes:
#     print(f"{code}: {validate_car_registration(code)}")

codes=["DV27XBC","SB27NJ","VZ28NVI","XVBf382","BC23YRS"]
print("Codes:")
for valid_code in codes:
    print(f"{valid_code}: {validate_car_registration(valid_code)}")


