'''
Casestudy
'''

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
df = pd.read_csv("C:\Python Programs\metplotlib_exercise\student_mark.csv")
df["Total"] =df["Math"] +df["English"]+df["Science"]
df["Average"]=(df["Total"]/3).round(2)

conditions = [
    df["Average"]>=80,
    (df["Average"]>=70) & (df["Average"]<80),
    (df["Average"]>=50) & (df["Average"]<70),
    df["Average"]<50
]
results = ["Distinction","Merit","Pass","Fail"]

df["Result"]=np.select(conditions,results,default="Unknown")

print(df)

result_count =df["Result"].value_counts()
result_count.plot(kind="pie",y="result_count",autopct="%1.1f%%")
plt.title("Result Percent")
plt.show()

# df.plot(kind="pie",y="count",autopct="%1.1f%%")
# plt.show()