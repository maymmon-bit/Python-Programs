import re

# def mm_phone(text):
#     pattern = re.compile(r'\+95-\d{7,9}\b')
#     return pattern.findall(text)

# # Test case
# sample_text = """
# John's Myanmar number is +95-945678901.
# Alice can be reached at +95-987654321 or +95-912345678.
# Invalid numbers: +95-12345, 095-987654321.
# """

# phone_number = mm_phone(sample_text)
# print(phone_number)

pattern = re.compile(r'\+95-\d{7,9}')
text = "Call me at +95-3823829474444693bd"
print(pattern.findall(text))
