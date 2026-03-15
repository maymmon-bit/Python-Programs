import re

def validate_email(email):
    pattern = re.compile(r'^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-z0-9-.]+$')
    return bool(pattern.match(email))

# Test cases
valid_email_1 = "user123@example.com"
valid_email_2 = "john_doe.42@example.co.uk"
invalid_email_1 = "invalid.email@"
invalid_email_2 = "missing_at_sign.com"

print(validate_email(valid_email_1))
print(validate_email(valid_email_2))
print(validate_email(invalid_email_1))
print(validate_email(invalid_email_2))