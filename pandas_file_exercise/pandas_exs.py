'''
Exercise 1
convert csv to excel file Read students.csv
read students.csv Display first row save data to student.xlsx
'''

import pandas as pd
# df = pd.read_csv("c:/Python Programs/pandas_file_exercise/student.csv")
# print(df.head())
# df.to_excel("student.xlsx",index=False)
# print("Excel file created")

'''
Exercise 2: Excel file analysis
Read students.xlsx
Calculate: Average mark,highest mark,lowest mark
'''
# df = pd.read_excel("student.xlsx")
# print("Average Marks:",df["Marks"].mean().round(2))
# print("Highest Marks:",df["Marks"].max())
# print("Lowest Marks:",df["Marks"].min())

'''
Exercise 3:Add New Column 
Read student.xlsx
Created Column Grade
save to report.xlsx
'''

# df = pd.read_excel("student.xlsx")
# df["Grade"] = df["Marks"].apply(lambda x: "Good" if x>=80 else "Average")
# df.to_excel("report.xlsx",index=False)
# print(df)

'''
Exercise 4: sales revenue(CSV)
Read sale1.csv Calculate Revenue = Qty*Price
Find total Revenue
Save report
'''
# df = pd.read_csv("c:/Python Programs/pandas_file_exercise/sale1.csv")
# df["Revenue"] = df["Qty"] * df["Price"]
# print("Total Revenue:",df["Revenue"].sum())
# df.to_excel("sales_report.xlsx",index=False)

'''
Erercise 5
'''
# df = pd.read_excel("c:/Python Programs/student.xlsx")
# high_marks = df[df["Marks"]>80]
# print(high_marks)

''' 
Exercise 6: Sorting
Sort students by highest marks first
'''
# df = pd.read_excel("student.xlsx")
# sorted_df = df.sort_values(by="Marks",ascending=False)
# print(sorted_df)

'''
Exercise 7: Top student
find the student with highest marks.
'''
# df = pd.read_excel("student.xlsx")
# top = df[df["Marks"] == df["Marks"].max()]
# print("Top student:")
# print(top)