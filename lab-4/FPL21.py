import pandas as pd
n = int(input())
records = []
for i in range(n):
    category, value = input().split()
    records.append([category, value])
df = pd.DataFrame(records, columns=["category", "value"])

df["value"] = pd.to_numeric(df["value"], errors="coerce")

missing_count = df["value"].isna().sum()

df["value"] = df.groupby("category")["value"].transform(
    lambda x: x.fillna(x.mean())
)

print("Missing Values Filled:", missing_count)

averages = df.groupby("category")["value"].mean()

for category in sorted(averages.index):
    print(f"{category}: {averages[category]:.2f}")

df.to_csv("cleaned_data.csv", index=False)
