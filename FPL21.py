import pandas as pd

n = int(input())
records = []

for i in range(n):
    category, value = input().split()
    records.append([category, value])

df = pd.DataFrame(records, columns=["Category", "Value"])

df["Value"] = pd.to_numeric(df["Value"], errors="coerce")

missing_count = df["Value"].isna().sum()

df["Value"] = df["Value"].fillna(
    df.groupby("Category")["Value"].transform("mean")
)

print("Missing Values Filled:", missing_count)

summary = df.groupby("Category")["Value"].mean()

for category, average in summary.items():
    print(f"{category}: {average:.2f}")

df.to_csv("cleaned_data.csv", index=False)