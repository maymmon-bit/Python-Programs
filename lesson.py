# word = "Hello"
# print(word[-1])
# word = input("Enter Word: ")
# if word==(word[::-1]):
#     print("Palindrome")
# else:
#     print("Not")

# Exercise
# Tbl_city = ["Reggane", "Cairo", "New Delhi", "Muscat", "Athens", "Barcelona", "Havana", "Phoenix", "Brisbane"]
# Tbl_temps = ["F103", "F82", "C34", "F95", "C29", "F79", "F84", "C35", "F77"]

# while True:
#     print("\n--- Temperature Monitoring System ---")
#     print("1. Display Table")
#     print("2. Update City Temperature")
#     print("3. Exit")
#     choice = input("Enter your choice: ")
#     C_total=0
#     F_total=0
#     if choice == "1":
#         print("\nCity\t\tCelsius\t\tFahrenheit")
#         print("-"*43)
#         for i in range(len(Tbl_city)):
#             tmp=Tbl_temps[i]
#             if tmp[0]=="F":
#                 F_value=int(tmp[1::])
#                 C_value=round((F_value-32)+1.8)
#             else:
#                 C_value=int(tmp[1::])
#                 F_value=round((C_value*1.8)+32)

#             F_total+=F_value
#             C_total+=C_value
#             print(f"{Tbl_city[i]:<15} {F_value:>5}{C_value:>15}")
        # print(F_total,C_total)
    #     print("-"*43)
    #     print(f"{"Overall Average":<13}{round(F_total/len(Tbl_city)):>6}{round(C_total/len(Tbl_city)):>15}")
    
    # elif choice=="2":
    #     city=input("Enter name of city:").lower()
    #     flag=False
    #     for c in range(len(Tbl_city)):
    #         if city==Tbl_city[c].lower():
    #             flag=True
    #             print(Tbl_temps[c])
    #             change_value=input("Enter New Temperature Value:")
    #             Tbl_temps[c]=change_value
    #             print(Tbl_city[c],Tbl_temps[c],"Updated!")
    #     if flag==False:
    #         print("Invalid city!")
    # else:
    #     print("Program Finished!")
    #     break
            
            
    