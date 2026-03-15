import re

# def contains_python(input_string):
# #     pattern = re.compile(r'python',re.IGNORECASE)
#     pattern = re.compile(r'\bpython\b',re.IGNORECASE) #\b is the matching pure word.
#     return bool(pattern.search(input_string))

# test_string1 = "i love python programming language."
# test_string2 = "Java is difficult language."
# test_string3 = "easypython"

# print(contains_python(test_string1))
# print(contains_python(test_string2))
# print(contains_python(test_string3))

text = "I love Python programming. Pythonaaa is great! Python" 
print(re.findall(r'\bython',text))
print(re.findall(r'\bPython\b',text))