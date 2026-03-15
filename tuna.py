tbl_tuna = [["Yellowfin",105,15,3],
            ["Albacore",90,15,5],
            ["Skipjack",50,3,4],
            ["Bigeye",105,25,4],
            ["Atlantic Bonito",50,4,2],
            ["Northern Bluefin",190,120,11],
            ["Southern Bluefin",190,120,11],
            ["Tongol",90,20,4]]

# code_no=100
# files=open("tuna.txt",'w')
# for i in tbl_tuna:
#     code_no+=1
#     tmp=str(code_no)+":"+str(i[0])+","+str(i[1])+","+str(i[2])+","+str(i[3])+"\n"

# with open("tuna.txt","w") as files:
#     files.write(tmp)
# files.close()

#csv style
code_no = 101
for row in tbl_tuna:
    row.insert(0,code_no)
    # insert(index,value)
    code_no+=1
print(tbl_tuna)

import csv
with open('output.csv','w',newline='') as file:
    # newline = ' ',format for csv file ထဲကိုlineအသစ်ထပ်မထည့်ပါနဲ့
    writer = csv.writer(file)
    writer.writerows(tbl_tuna)