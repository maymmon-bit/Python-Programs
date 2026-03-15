import pandas as pd
# df = pd.read_csv("student.csv")

#add new column
# df["Grade"] = df["Marks"].apply(lambda x: "Good" if x>=80 else "Average")

#save to Excel
# df.to_excel("output.xlsx",index=False)   

df = pd.read_excel("output.xlsx") 
print(df.head())

average_marks = round(df["Marks"].mean(),2)
print("Average Marks:",average_marks)

highest_marks = df["Marks"].max()
print("Highest Marks:",highest_marks)

df.to_excel("sudents_report.xlsx",index=False)
print("Report saved to students_report.xlsx")