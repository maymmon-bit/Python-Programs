import pandas as pd
marks = pd.Series([80, 75, 90, 60])
print(marks)

data = {
    "Name": ["May","Myat","Mon","Kay","Tir","Jane","Aug"],
    "Marks":["100","85","80","78","90","99","83"]
}

df = pd.DataFrame(data)
print(df)

# shows the first 5 rowsof the DataFrame.
print(df.head()) #df.head(3),first 3 rows
print(df.head(2))

print(df.tail()) #display last 5 rows
print(df.tail(2))

print(df.shape)
print(df.columns)
print(df.info())

print(df["Marks"])

# Basic calculations
# print(df["Marks"].mean().round(2))
# print(df["Marks"].max())
# print(df["Marks"].min())
# print(df["Marks"].sum())

df = pd.read_csv("student.csv")
print(df)

df.to_csv("output.csv",index=False)