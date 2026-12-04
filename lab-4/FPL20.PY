import pandas as pd
n = int(input())
records = []
for i in range(n):
    name, marks, attendance = input().split()
    records.append([name, int(marks), int(attendance)])
df = pd.DataFrame(records, columns=["name", "marks", "attendance"])
eligible = df[
    (df["marks"] >= 60) &
    (df["attendance"] >= 75)
]

eligible = eligible.sort_values(
    by=["marks", "name"],
    ascending=[False, True]
)

if eligible.empty:
    print("No Eligible Students")
else:
    print(eligible.to_string(index=False))

print("Total Eligible:", len(eligible))
