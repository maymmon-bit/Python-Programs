import pandas as pd

df = pd.read_csv("sale1.csv")
df["Revenue"]=df["Qty"] *df["Price"]
print("Total Revenue:",df["Revenue"].sum())
print("Hightest Revenue:",df["Revenue"].max())