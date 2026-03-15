file=open("Email.txt","r")
file2=open("error.txt","w")

count =0
for i in file:
    if "@" not in i:
        print(count,".",i.strip())
        print(str(count)+".",i.strip())
        count+=1
        file2.write(i)
file2.write("The total number of error is "+str(count))
file.close()
file2.close()
print("Total:",count)

incorrect = 0

file = open("password.txt","r")
for i in file:
    check =False
    if i[0].isupper():
        for j in i:
            if j.isdigit():
                check=True
    if check ==False:
        print(i.strip())
        incorrect+=1
print("Incorrect Acc =",incorrect)


