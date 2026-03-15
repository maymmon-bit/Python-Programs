# wordList = ["Apple","Banana","Orange","grape","apricot"]
# Startswith method is used after converting each string to lowercase to ensute a case-insensitive comparison.
# filtered_strings =[s for s in wordList if s.lower().startswith('a')]
# print("Filtered words: ",filtered_strings)

# Exercise 8
# import re

# text = "Some dates in the text: 1/15/2022, 02/28/2023, 12/31/2021, 1/1/2023"

# date_pattern = re.compile(r'\b\d{1,2}/\d{1,2}/\d{4}\b')
# use findall to extract all dates from the text
# dates = date_pattern.findall(text)
# print("Extracted Dates:",dates)

# Exercise 9
# origin = "I have an apple. Apples are delicious!"

# updated = origin.lower().replace("apple","orange",-1)

# print ("Original Text:",origin)
# print("Updated Text:",updated)

# Exercise 10
import re

# Example usage
time = "14:30"

# Define regex pattern for HH:MM format
time_pattern = re.compile(r'^([01]\d|2[0-3]):([0-5]\d)$')
match = time_pattern.match(time)

# Print the validation result
print(f'Time "{time}" is valid: {bool(match)}')

'''
^                 string start
([01]\d|2[0-3])   hours (00-19 or 20-23)
:                 colon separator
([0-5]\d)         minutes (00-59)
                  ([0-5]\d) ဆိုတာ
                  first digit = 0-5
                  second digit = 0-9
                   
$                 string end
'''