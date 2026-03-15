# addition = lambda x,y: x+y
# result = addition(3,5)
# print("Result of Addition:",result)

# sub = lambda y,z: y-z
# print("Result of Subtraction:",sub(10,2))

# num = int(input("Enter = "))
# result = lambda a: 1/a
# print(result(num))

# min = lambda x,y:x if(x < y) else y
# print("The smaller num is ",min(23,139))

# max = lambda x,y:x if (x > y) else y
# print("The greater num is ",max(23,493))

# check_num = lambda x: "Number is greater than 5" if x>5 else "Number is less than 5"
# print(check_num(1))

# num = int(input("Enter: "))
# check_num = lambda x:"Number is grater than 10" if x>10 else "Number is not greater than 10"
# print(check_num(num))

# result = lambda x:"P" if x>0 else "N" if x<0 else "Zero"
# print(result(-12))

# example = "Get the soul"
# list_from_string = list(example)
# print("Original string:",example)
# print("list from string:",list_from_string)

# turple_example = (1,2,3,4,5)
# list_turple = list(turple_example)

# print("Original Turple:",turple_example)
# print("List from Turple: ",list_turple)

# we can use range when the numbers in ordering.
# range_example = range(1,6)
# list_range = list(range_example)
# print("Orginal range:",range_example)
# print("List from range:",list_range)

# original_list = [10,20,30,40,50]
# copied_list = list(original_list)
# print("Original List:",original_list)
# print("Copied list",copied_list)

# nums = [2,5,0,8,27,19,47,85,7,4]
# nums.sort()
# print("Sorted list(Ascending): ",nums)

# nums = [2,5,0,8,27,19,47,85,7,4]
# nums.sort(reverse=True)
# print("Sorted list(Descending): ",nums)

# num = [1,2,3,4,5,6,7,8,9,10]
# Define the function to filter even numbers
# def is_even(x):
#     return x % 2==0
# Use filter to get even numbers from the list
# even_num = filter(is_even,num)
# Convert the reult to a list and print it
# print(list(even_num))

# num = [1,2,3,4,5,6,7,8,9,10]
# even_num = list(filter(lambda x: x % 2 == 0,num))
# print("Original Numbers:",num)
# print("Even Numbers",even_num)

# num = [1,2,3,4,5,6,7,8,9,10]
# my_list = list(filter(lambda x:(x%2)!=0,num))
# print(my_list)

# num = [1,2,3,4,5,6,7,8,9,10]
# def double(x):
#     return x*2

# double_num = map(double,num)
# print(list(double_num))

# num = [1,2,3,4,5,6,7,8,9,10]
# squared_num = list(map(lambda x:x**2,num))
# print("Orginal numbers:",num)
# print("Squared numbers:",squared_num)

# num = [1,2,3,4,5,6,7,8,9,10]
# newList = list(map(lambda a:a**2,num))
# print(newList)

# "map" use when we want all the data that have in the array. "filter" use when we want the data that we check with some conditions.

# num1=[1,2,3,4,5]
# num2=[6,7,8,9,10]
# even_num = list(map(lambda x,y: x+y,num1,num2))
# print(even_num)

# num = [1,2,3,4,5,6,7,8,9,10]
# squared_even_num = [x**2 for x in num if x % 2 == 0]
# print(squared_even_num)

# students = [
#     ["Alice",85],
#     ["Bob",90],
#     ["Charlie",92],
#     ["David",80],
#     ["May",99]
# ]

# list = max(students,key=lambda a:a[1])
# print(list)

# max_name_student = max(students,key=lambda x: len(x[0]))
# print("Student with the maximum length of name: ",max_name_student[0])

# first = max(students,key=lambda a:a[1])
# students.remove(first)
# second=max(students,key=lambda a:a[1])
# print(first)
# print(second)

# num = [1,2,3,4,5,6,7,8,9,10]
# sum_num = sum(num)
# print("Original Number:",num)
# print("Sum of Numbers: ",sum_num)

# num = [1,2,3,4,5,6,7,8,9,10]
# sum_with_start = sum(num,10)
# print("Original numbers: ",num)
# print("Sum with Start Value:",sum_with_start)

# fruits =["apple","sunkist","banana","Kiwi","grape"]
# print("Original List:",fruits)
# fruits.remove("banana")
# print("List after removing 'banana':",fruits)

staffSales=[
["101TGY" , "George" , "Taylor" , 3260 , 5262 , 3745 , 7075 , 1943 , 4400],
["103FCY" , "Fehlix" , "Chayne" , 8717 , 2521 , 5777 , 6189 , 5089 , 6957],
["102SBY" , "Sumren" , "Bergen" , 5012 , 1063 , 7937 , 9560 , 1115 , 5499],
["104SBK" , "Samira" , "Beckle" , 1140 , 9206 , 3898 , 8544 , 5937 , 8705],
["105NBT" , "Nellie" , "Bogart" , 3017 , 3342 , 5939 , 2479 , 3374 , 2297],
["106CGT" , "Cheryl" , "Grouth" , 9620 , 7160 , 5113 , 4803 , 5492 , 2195],
["107DGT" , "Danuta" , "Graunt" , 1583 , 7450 , 1026 , 7463 , 2390 , 6509],
["108JDN" , "Jaiden" , "Deckle" , 4064 , 4978 , 2984 , 3159 , 1464 , 4858],
["109JCK" , "Jimran" , "Caliks" , 6253 , 7962 , 2732 , 7504 , 2771 , 5193],
["110DDN" , "Deynar" , "Derran" , 6305 , 8817 , 5200 , 3647 , 3365 , 1256]
]

for i in staffSales:
    eachTotal = sum(i[3:])
    print(i[1],i[2],eachTotal)

teamtotal = sum(sum(i[3:]) for i in staffSales)
print("\nTeam Total",teamtotal)

highlist = sorted(staffSales,key=lambda x:sum(x[3:]),reverse=True)
for i in range(2):
    member = highlist[i]
    print(f"{member[1]} {member[2]} {sum(member[3:])}")