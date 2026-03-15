file = open("sales.txt","r")
total = 0

for i in file:
    tmp=i.strip()
    tmp=tmp.split(',') #remove white space/line
    # print(tmp)

    sub=0
    for j in tmp:
        sub+=int(j)
    print(sub)
    total+=sub

print("Final total : ",total)
file.close()