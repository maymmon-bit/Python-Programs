#pandas supports visualization(charts) by using Metaplotlib.
#pip install mataplotlib

import pandas as pd
import matplotlib.pyplot as plt

data ={
    "Products": ["Coffee","Cake","Tea"],
    "Sales": [110,68,99]
}
df = pd.DataFrame(data)

# df.plot(x ="Products",y="Sales",kind ="pie")
# plt.title("Product Sales")
# plt.show()

# df.plot(kind="pie",y="Sales",autopct="%1.1f%%")
# plt.show()

#autopct - percentage labels on the pie chart.
# % formatting symbol,1.1- 1 decimal number,f-float number,%% show percentage

df["Sales"].plot(kind="hist")
plt.show()
#Histogram shows how many values fall into ranges.
