import re 

def ph_no(text):
    pattern = re.compile(r'\b\d{3}-\d{3}-\d{4}\b')
    return pattern.findall(text)

sample_text = """
John's phone number is 123-456-7890.
Alice can be reached at 987-654-3210 or 555-123-4567.
Invalid numbers: 12-345-6789, 1234-567-8901.
"""

phone_num = ph_no(sample_text)
print(phone_num)