# no.1
#  pupilAttendance = [
#     ["Faroukh" , "Salah" , 70],
#     ["Kelvin", "Glintode" , 85],
#     ["Lara" , "Godfrey" , 90],
#     ["Amara" , "Grzinski" , 70],
#     ["Aaron" , "Grimshaw" , 90],    
#     ["Farihaa" , "Mohan" , 95],
#     ["Taz" , "Grimstow" , 60],
#     ["Ali" , "Aisha" , 95],
#     ["Charlene" , "Hall" ,85],
#     ["Asra" , "Ashiq" , 90],
#     ["Sadia" , "Bhatti" , 65],
#     ["Ria" , "Hall" , 90],
#     ["Fernado" , "Askabat" , 60],
#     ["Richard" , "Hawkins" , 80],
#     ["Siyao" , "Wang" , 60],
#     ["Marketta" , "Hosier" , 100]
# ]

# count = 0
# number = 1
# print("The student list under 75%")
# print("="*27)
# for i in pupilAttendance:
#     if i[2]<75:
#         print(str(number)+"."+i[0],i[1])
#         number+=1
#     if i[2]>=90:
#         count += 1
# print("\nThe total count: ",count)

# no.2
# staffSales=[
#     ["101TGY" , "George" , "Taylor" , 3260 , 5262 , 3745 , 7075 , 1943 , 4400],
#     ["103FCY" , "Fehlix" , "Chayne" , 8717 , 2521 , 5777 , 6189 , 5089 , 6957],
#     ["102SBY" , "Sumren" , "Bergen" , 5012 , 1063 , 7937 , 9560 , 1115 , 5499],
#     ["104SBK" , "Samira" , "Beckle" , 1140 , 9206 , 3898 , 8544 , 5937 , 8705],
#     ["105NBT" , "Nellie" , "Bogart" , 3017 , 3342 , 5939 , 2479 , 3374 , 2297],
#     ["106CGT" , "Cheryl" , "Grouth" , 9620 , 7160 , 5113 , 4803 , 5492 , 2195],
#     ["107DGT" , "Danuta" , "Graunt" , 1583 , 7450 , 1026 , 7463 , 2390 , 6509],
#     ["108JDN" , "Jaiden" , "Deckle" , 4064 , 4978 , 2984 , 3159 , 1464 , 4858],
#     ["109JCK" , "Jimran" , "Caliks" , 6253 , 7962 , 2732 , 7504 , 2771 , 5193],
#     ["110DDN" , "Deynar" , "Derran" , 6305 , 8817 , 5200 , 3647 , 3365 , 1256]
# ]

# total = 0
# first = 0
# second = 0
# first_name = "" 
# second_name = ""
# first_sum = 0
# second_sum = 0
# print("Each total:")
# for i in staffSales:
#     sum = i[3]+i[4]+i[5]+i[6]+i[7]+i[8]
#     print("\t",i[1],i[2],sum)

#     total += sum

#     if sum>second and sum>first:
#         second = first
#         first = sum
#         second_name = first_name
#         first_name = i
#         second_sum = first_sum
#         first_sum = sum
#     elif sum>second and sum<first:
#         second = sum
#         second_name = i
#         second_sum = sum
# print(f"\nThe total sales of whole team:",total)
# print(f"\nThe highest sale")
# print("="*17)
# print(first_name[1],first_name[2],first_sum)
# print(second_name[1],second_name[2],second_sum)
    
# userList = [
#     [110,"Cashin","Bonnie","Cae110",7005],
#     [101,"Cheruit","Madeleine","Che101",1507],
#     [103,"Chanel","Coco","Cho103",7333],
#     [107,"Gres","Madame","Gre107",3054],
#     [114,"Hamnett","Katharine","Hae114",4807],
#     [118,"Herrera","Carolina","Hea118",5567],
#     [111,"Hulanicki","Barbara","Hua111",5125],
#     [116,"Johnson","Betsey","Joy116",8869],
#     [104,"Lanvin","Jeanne","Lae104",8580],
#     [109,"McCardell","Claire","Mce109",5991],
#     [102,"Paquin","Jeanne","Pae102",6495],
#     [112,"Quant","Mary","Quy112",9028],
#     [113,"Rykiel","Sonia","Rya113",1177],
#     [105,"Schiaparelli","Elsa","Sca105",2980],
#     [108,"Schlee","Valentina","Sca108",6801],
#     [106,"Vionnet","Madeleine","Vie106",9042],
#     [117,"Von Furstenberg","Diane","Voe117",2553],
#     [119,"Wang","Vera","Waa119",2004],
#     [115,"Westwood","Vivienne","Wee115",7806]
#  ]

# user_acc = input("Enter user acc: ")
# password = int(input("Enter Password: "))
# Flag=False

# for i in userList:
#     if i[3] == user_acc and i[4] == password:
#         print("Welcome!",i[2],i[3])
#         Flag=True
#         break

# if Flag==False:
#     print("Invalid account!")
#Another way
# for i in userList:
#     if i[3]==user_acc and i[4]==password:
#         print("Welcome!",i[2],i[3])
#         break
# else:
#     print("Invalid Account!")

# studentTestScores = [
#     ["Kevin", "Horney", 71, 55],
#     ["Tony", "Tison", 36, 50],
#     ["David", "Smith", 39, 48],
#     ["Vicky", "Bertwistle", 58, 71],
#     ["Jason", "Blashaw", 49, 80],
#     ["Louise","Smith", 81, 67],
#     ["Sara", "Acton", 37, 66],
#     ["Donna", "Alexander", 84, 86],
#     ["Michael", "Mitchelle", 65, 55],
#     ["Anthony", "Lewis", 48, 50],
#     ["Sharon", "Grant", 53, 70],
#     ["Peter", "Hughes", 82, 90],
#     ["Deborah", "Biddle", 51, 47],
#     ["Dawn", "Doens", 35, 44],
#     ["William", "Dennis", 72, 73],
#     ["Selim", "Biddle", 52, 67],
#     ["Ian", "Nadeem", 40, 36],
#     ["Jenny", "Thomson", 56, 43],
#     ["Rowena", "Moore", 50, 77],
#     ["Jane", "Murphy", 44, 48]
#     ]
# print(f"{"no":>5} {"Name":^10} {"Total marks":^30} {"Average marks":^10} {" Grade":^19}")
# print("-"*75)
# no=0
# for i in studentTestScores:
#     no +=1
#     total=i[2]+i[3]
#     avg = round(total/2)
#     if avg>=70:
#         grade="Distinction"
#     elif avg>=65:
#         grade="Merit"
#     elif avg>=40:
#         grade="Pass"
#     else:
#         grade="Fall"
#     print(f"{no:>5}.{i[0]+i[1]:<20} {total:^15} {avg:^25} {grade:<3}")

# stblWords = [
#     ["apple", "banana"],
#     ["wrist", "leg"],
#     ["blue", "yellow"],
#     ["speaker", "keyboard"],
#     ["lavender", "tulip"],
#     ["pencil", "chalk"],
#     ["apartment", "house"],
#     ["bottom", "top"],
#     ["snow", "fog"],
#     ["beach", "mountain"],
#     ["", ""]
#     ]

# word1 = "newspaper"
# word2 = "book"
# l=len(stblWords)
# stblWords[l-1][0]=word1
# stblWords[l-1][1]=word2
# print(stblWords)

# for i in stblWords:
#     print (i[0],i[1])

#     if (len(i[0])>len(i[1])):
#         print("\t",i[0])
#     else:
#         print("\t",i[1])
#     if i[0]>i[1]:
#         print("\t",i[1],i[0])
