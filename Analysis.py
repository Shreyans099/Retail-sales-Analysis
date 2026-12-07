import pandas as pd

df = pd.read_csv(r"C:\Users\Ninja\retail-sales-analysis\Data\sales.csv")

print(df.head())


print("Dataset Shape:")
print(df.shape)

print("\nColumn Names:")
print(df.columns.tolist())

print("\nDataset Information:")
df.info()

print("Missing Values:")
print(df.isnull().sum())

print("\nDuplicate Rows:")
print(df.duplicated().sum())

df.drop_duplicates(inplace=True)

print("Dataset shape after removing duplicates:")
print(df.shape)

print("\nDuplicate rows remaining:")
print(df.duplicated().sum())


print("Statistical Summary:")
print(df.describe())

category_sales = df.groupby("Category")["Sales"].sum()

print("Total Sales by Category:")
print(category_sales)




import matplotlib.pyplot as plt

category_sales = df.groupby("Category")["Sales"].sum()

category_sales.plot(kind="bar")

plt.title("Total Sales by Product Category")
plt.xlabel("Product Category")
plt.ylabel("Total Sales")

plt.xticks(rotation=0)
plt.tight_layout()
plt.show()





category_profit = df.groupby("Category")["Profit"].sum()

print("Total Profit by Category:")
print(category_profit)



category_summary = df.groupby("Category").agg({
    "Sales": "sum",
    "Profit": "sum"
})

category_summary["Profit Margin (%)"] = (
    category_summary["Profit"] / category_summary["Sales"]
) * 100

print(category_summary)



furniture_data = df[df["Category"] == "Furniture"]

furniture_profit = furniture_data.groupby("Sub-Category")["Profit"].sum()

print("Furniture Profit by Sub-Category:")
print(furniture_profit.sort_values(ascending=False))



furniture_discount = furniture_data.groupby("Sub-Category").agg({
    "Discount": "mean",
    "Sales": "sum",
    "Profit": "sum"
})

print("Furniture Discount Analysis:")
print(furniture_discount)





plt.figure(figsize=(8, 5))

plt.scatter(
    furniture_data["Discount"],
    furniture_data["Profit"],
    alpha=0.5
)

plt.title("Furniture: Discount vs Profit")
plt.xlabel("Discount")
plt.ylabel("Profit")

plt.axhline(y=0)
plt.tight_layout()
plt.show()




correlation = furniture_data["Discount"].corr(
    furniture_data["Profit"]
)

print("Discount-Profit Correlation:", correlation)



overall_correlation = df["Discount"].corr(df["Profit"])

print("Overall Discount-Profit Correlation:",
      overall_correlation)



category_correlation = df.groupby("Category").apply(
    lambda x: x["Discount"].corr(x["Profit"])
)

print("Discount-Profit Correlation by Category:")
print(category_correlation)




category_correlation.plot(kind="bar")

plt.title("Discount vs Profit Correlation by Category")
plt.xlabel("Category")
plt.ylabel("Correlation")

plt.axhline(y=0)
plt.xticks(rotation=0)

plt.tight_layout()
plt.show()




region_analysis = df.groupby("Region").agg({
    "Sales": "sum",
    "Profit": "sum",
    "Quantity": "sum"
})

print("Regional Sales and Profit Analysis:")
print(region_analysis)



region_analysis["Profit Margin (%)"] = (
    region_analysis["Profit"] / region_analysis["Sales"]
) * 100

print("Regional Profit Margin:")
print(region_analysis)



region_category = df.pivot_table(
    index="Region",
    columns="Category",
    values="Profit",
    aggfunc="sum"
)

print("Profit by Region and Category:")
print(region_category)



region_category.plot(
    kind="bar",
    figsize=(10, 6) ,
    color=['Red','blue','orange']
)

plt.title("Profit by Region and Product Category")
plt.xlabel("Region")
plt.ylabel("Total Profit")

plt.xticks(rotation=0)
plt.legend(title="Category")

plt.tight_layout()
plt.show()



# Total profit by region
print("Total Profit by Region:")
print(region_category.sum(axis=1).sort_values(ascending=False))

# Total profit by category
print("\nTotal Profit by Category:")
print(region_category.sum(axis=0).sort_values(ascending=False))

# Identify loss-making combinations
print("\nLoss-making Categories:")
print(region_category[region_category < 0].stack())

#Segment-wise Sales and Profit Analysis

segment_analysis = df.groupby("Segment").agg({
    "Sales": "sum",
    "Profit": "sum",
    "Quantity": "sum"
})

print("\nSegment-wise Sales and Profit:")
print(segment_analysis)

# Segment-wise Sales and Profit Visualization

segment_analysis[["Sales", "Profit"]].plot(
    kind="bar",
    figsize=(9, 5) ,
    color = ['red','green']
)

plt.title("Sales and Profit by Customer Segment")
plt.xlabel("Customer Segment")
plt.ylabel("Amount")
plt.xticks(rotation=0)
plt.tight_layout()
plt.show()

# Step 24: Ship Mode Analysis

ship_analysis = df.groupby("Ship Mode").agg({
    "Sales": "sum",
    "Profit": "sum",
    "Quantity": "sum"
})

print("\nShip Mode Analysis:")
print(ship_analysis)


# Step 25: Ship Mode Sales and Profit Visualization

ship_analysis[["Sales", "Profit"]].plot(
    kind="bar",
    figsize=(9, 5),
    color=['blue','orange']
)

plt.title("Sales and Profit by Ship Mode")
plt.xlabel("Ship Mode")
plt.ylabel("Amount")
plt.xticks(rotation=0)
plt.tight_layout()
plt.show()


# Step 26: State-wise Sales and Profit Analysis

state_analysis = df.groupby("State").agg({
    "Sales": "sum",
    "Profit": "sum"
})

state_analysis = state_analysis.sort_values(
    by="Profit",
    ascending=False
)

print("\nTop 10 States by Profit:")
print(state_analysis.head(10))

print("\nBottom 10 States by Profit:")
print(state_analysis.tail(10))

# Step 27: State-wise Profit Visualization

top_states = state_analysis.head(10)
bottom_states = state_analysis.tail(10)

# Top 10 States
top_states["Profit"].sort_values().plot(
    kind="barh",
    figsize=(9, 5),
    color='green'
)

plt.title("Top 10 States by Profit")
plt.xlabel("Total Profit")
plt.ylabel("State")
plt.tight_layout()
plt.show()


# Bottom 10 States
bottom_states["Profit"].sort_values().plot(
    kind="barh",
    figsize=(9, 5),
    color='red'

)

plt.title("Bottom 10 States by Profit")
plt.xlabel("Total Profit")
plt.ylabel("State")
plt.tight_layout()
plt.show()

# Step 28: City-wise Sales and Profit Analysis

city_analysis = df.groupby("City").agg({
    "Sales": "sum",
    "Profit": "sum"
})

city_analysis = city_analysis.sort_values(
    by="Profit",
    ascending=False
)

print("\nTop 10 Cities by Profit:")
print(city_analysis.head(10))

print("\nBottom 10 Cities by Profit:")
print(city_analysis.tail(10))


# Step 29: City-wise Profit Visualization

top_cities = city_analysis.head(10)
bottom_cities = city_analysis.tail(10)

# Top 10 Profitable Cities
top_cities["Profit"].sort_values().plot(
    kind="barh",
    figsize=(9, 5)
)

plt.title("Top 10 Cities by Profit")
plt.xlabel("Total Profit")
plt.ylabel("City")
plt.tight_layout()
plt.show()


# Bottom 10 Cities
bottom_cities["Profit"].sort_values().plot(
    kind="barh",
    figsize=(9, 5)
)

plt.title("Bottom 10 Cities by Profit")
plt.xlabel("Total Profit")
plt.ylabel("City")
plt.tight_layout()
plt.show()

