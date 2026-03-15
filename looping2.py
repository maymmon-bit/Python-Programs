# item = ["Apple","Banana","Orange"]

# print(item)
# print(item[0])

# students = [
#             ["Ma Ma",40,50],
#             ["Hla Hla",50,70]
# ]
# print(students)
# print(students[0])
# print(students[1][0]) # 1 =row,0 =column
# # print(len(students))

# for i in range(1,13,2): # range(start point,stop point,step point) 
#     print(i)

# for i in range(2,21,2):
#     print(i)

# for i in range(1,21,2):
#     print(i)

# decreasement
# for i in range(20,1,-2):
#     print(i)

# num = int(input("Enter number: "))
# for i in range(1,13):
#     print(f"{num} * {i} = {num*i}")

# for i in range(1,6):
#     print(f"{i**2}")
#     print(i*i)

# sum = 0
# pro = 1
# for i in range(1,21):
#     sum = sum +i
#     pro*=i
# print(f"The total sum = {sum}")
# print(f"The average = {sum/20}")
# print(f"The total product = {pro}")

# word = "Python"
# # for i in word:
# #     print(i)

# for i in range(len(word)):
#     print(word[i])

# for i in range(2,21,2):
#     # print(i)

# for i in range (1,31):
#     print(f" i = {i*3}")

# word = ["apple","banana","orange"]
# for i in word:
#     print(i)

# word = "banana"
# count = 0
# for i in word:
#     if i=="a":
#         count+=1
# print(count)

# students = [
#     ["SF1","Ma Ma",90,80],
#     ["SF2","Hla Hla",20,40],
#     ["SF3","Mya Mya",75,82]
# ]

# for i in students:
    # print(i[0],i[1])
    # tmp = i[2]+i[3]
    # if tmp >=80:
    #     result = "Pass"
    # else:
    #     result = "Fail"

    # print(i[0],i[1],result)
# flag=False
# roll_no = input("Enter Roll No:")
# for i in students:
#     if i[0]==roll_no:
#         tmp = i[2] + i[3]
#         if tmp >= 140:
#             result = "Distinction"
#         elif tmp >= 130:
#             result = "Merit"
#         elif tmp >= 80:
#             result = "Pass"
#         else:
#             result = "Fail"
#         print(i[0],i[1],result)
#         flag=True
#         break
# if flag == False:
#      print("Not Found")

libraryRecord =  [
    ["105MS" , "Marcus" , "Smith" , 25 ],
    ["103AZ" , "Anthony" , "Zarrent" , 5 ],
    ["108MW" , "Matt" , "White" , 12 ],
    ["112DB" , "Denise" , "Bilton" , 58 ],
    ["124MK" , "Malcolm" , "Kelly" , 26 ],
    ["116UK" , "Uzere" , "Kevill" , 29 ],
    ["127AL" , "Abduraheim" , "Leahy" , 94 ],
    ["124LS" , "Laura" , "Sampras" , 50 ],
    ["121AP" , "Azra" , "Potter" , 61 ],
    ["115AC" , "Anthony" , "Calik" , 10 ],
    ["117PI" , "Pablo" , "Iilyas" , 49 ],
    ["113MM" , "Mark" , "Montgomerie" , 68 ],
    ["130FH" , "Felicity" , "Heath" , 11 ],
    ["132JA" , "Jill" , "Alexander" , 61 ],
    ["123SG" , "Sara" , "Grimstow" , 9 ],
    ["134KD" , "Kevin" , "Dawson" , 74 ],
    ["122AB" , "Andrew" , "Bertwistle" , 42 ],
    ["125JF" , "Jaide" , "Feehily" , 55 ],
    ["128JS" , "Justin" , "Slater" , 68 ],
    ["126CG" , "Colleen" , "Grohl" , 39 ]
]

total = 0
max = libraryRecord[0][3]
min = libraryRecord[0][3]
first = 0
second = 0
third = 0
first_detail = ""
second_detail= "" 
third_detail = ""
# min = 1000
for i in libraryRecord:
    total += i[3]
print(f"Total numbers of books = {total}")
print(f"The average no of books = {total//len(libraryRecord)}") # // mean to get full number
# print(f"The average no of books = ",round (total/len(libraryRecord))

for i in libraryRecord:
    if i[3] < 10:
        print(f"The IDs of students less than 10 books = ",i[0])
    # for last question

    # if i[3]>max:
    #     max = i[3]
    # if i[3]<min:
    #     min = i[3]
    
    if i[3]>third and i[3]>second and i[3]>first:
        third = second
        second = first
        first = i[3]
        third_detail = second_detail
        second_detail = first_detail
        first_detail = i
    elif i[3]>third and i[3]>second and i[3]<first:
        third = second
        second = i[3]
        third_detail = second_detail
        second_detail = i
    elif i[3]>third and i[3]<second and i[3]<first:
        third=i[3]
        third_detail = i
print("The maximum value:",max)
print("The minimum value: ",min)
# print(first,second,third)
print("\nWinner List")
print("-"*20)
print(f"The gold winner : ",first_detail[0],first_detail[1],first_detail[2],first_detail[3])
print(f"The silver winner: ",second_detail[0],second_detail[1],second_detail[2],second_detail[3])
print(f"The bronze medal winner: ",third_detail[0],third_detail[1],third_detail[2],third_detail[3])










    



















 