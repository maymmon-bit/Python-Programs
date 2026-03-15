# number =[1,2,4]
# number.append(10) #to add data in list .append is at the end of sentence
# number=[]
# item=""
# num=0
# print(number)

# number.insert(0,100)
# print(number)

# number.remove(5)
# print(number)

# number.clear()
# print(number)

# number.pop()#to delete the last word in array
# print(number)

# print(number.count(5))

# number.sort()
# print(number)

# number.sort(reverse=Tr             ue)#descending order
# print(number)

# next=number.copy()
# print(number)
# print(next)

# max=number[0]
# min=number[0]
# for i in number:
#     if i >min:
#         max = i
#     if i<min:
#         min=i
# print("min value =",min)
# print("max value =",max)

# import random
# num=random.randint(100,200)
# print(num)

#List,Dail sales data
# sales = [120,150,180,200]
#Calculate average sales
# average = sum(sales)/len(sales)
# print("Average Sales:",average)

# sales[0]=100
# print(sales)

# student=("Aung Aung",80,85,90)
# average=sum(student[1:])/3
# print("Student Average:",average)
# student[1]=90

# student={
#     "name":"Aung Aung",
#     "math":80,
#     "science":85,
#     "english":90,
# }
# average=(student["math"]+student["science"]+student["english"])/3
# print("Student Average:",average)

# Dictionary building
text={
    "hello":"hi",
    "How are u?":"Fine,Thank u",
    ":)": "😊"
}

message=input("Enter = ")
print(text.get(message,"🤓"))

