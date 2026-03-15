# num = int(input("Enter number : "))
# if num > 0:
#     print("Positive Number.")
# elif num<0:
#      print("Negative Number.")
# else:
#      print("Zero")

# num1 = str(input("Enter num1: "))
# num2 = str(input("Enter num2: "))
# num3 = str(input("Enter num3: "))
# if num1>num2:
#     if num1>num3:
#         print(num1)
#     else:
#         print(num3)
# elif num2>num3:
#     print(num2)
# else:
#     print(num3)

#compound condition (use logical operator)
# postcode = str(input("Enter postcode: "))
# length = len(postcode)
# if length>=6 and length<=8:
#     print("Valid")
# else:
#     print("Invalid!")

# password = str(input("Enter password: "))
# length = len(password)
# if length<6:
#     print("The password length is not enough")
# else:
#     print("Length of password is okay.")

# array
# text = "Computer Science"
# print (text[0:3])
# print (text[0])
# print (text[-2])
# print (text[:5])
# print (text[1:-1])

# first_name=input("Enter first name: ")
# second_name=input("Enter last name: ")
# length = len(second_name)
# if length>=4:
#     print(second_name[0:4]+first_name[0])
# else:

#     print(second_name+(4-length)*"X"+first_name[0].upper())
# age = int(input("Enter age: "))
# if age >= 18:
#     print("The lesson = ",20 + (age-18)*2)
# else:
#     print("The lessons = 20")

quantity = int(input("Enter quantity: "))
if quantity>=1 and quantity<=5:
   cost=20
   price = cost*quantity
elif quantity>=6 and quantity<=9:
   cost = 15
   price = cost * quantity
else:
   cost = 12
   price = cost * quantity

print("\t\tInvoice")
print("-"*45)
print("Quantity\t\t\tPrice per book")
print("-"*45)
print(quantity,"\t\t\t\t",cost)
print("-"*45)
print("total","\t\t\t\t",price)









