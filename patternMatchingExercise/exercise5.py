import re

def checkedPassword(password):
    pattern = re.compile(r'^(?=.*[a-z])(?=.*[A-Z])(?=.*\d).{8,}$')
    return bool(pattern.match(password))

# Test cases
valid_password_1 = "Passw0rd"
valid_password_2 = "Secure123"
invalid_password_1 = "weakpass"
invalid_password_2 = "NoNumOrUpperCase"

print(checkedPassword(valid_password_1))
print(checkedPassword(valid_password_2))
print(checkedPassword(invalid_password_1))
print(checkedPassword(invalid_password_2))

def validate_password(password):
    pattern = re.compile(
        (r'^(?=.*[a-z])(?=.*[A-Z])(?=.*\d)(?=.*[!@#$%^&*]).{8,}$')
    )
    return bool(pattern.match(password))

# Test cases
valid_password_1 = "Passw0rd!"     # OK → lowercase, uppercase, digit, special
valid_password_2 = "Secure#123"    # OK
invalid_password_1 = "weakpass1"   # no uppercase, no special
invalid_password_2 = "StrongPass"  # no digit, no special
invalid_password_3 = "Pass1234"    # no special

print(validate_password(valid_password_1))
print(validate_password(valid_password_2))
print(validate_password(invalid_password_1))
print(validate_password(invalid_password_2))
print(validate_password(invalid_password_3))