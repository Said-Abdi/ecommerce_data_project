import pandas as pd

# 1. Soo rar xogta
df = pd.read_csv("raw_sales.csv")
print("--- Xogtii Ceeriinka Ahayd ---")
print(df)

# 2. Nadiifinta xogta: Meelaha eberka ah (nulls) ka buuxi wax ku haboon
df['amount'] = df['amount'].fillna(0)  # Haddii amount uu maqan yahay ka dhig 0
df['status'] = df['status'].fillna('unknown')  # Haddii status maqan yahay ka dhig unknown

print("\n--- Xogtii Kadib Nadiifinta ---")
print(df)

# 3. Kaydi xogta nadiifta ah
df.to_csv("clean_sales.csv", index=False)
print("\nXogtii si sax ah ayaa loo kaydiyay! (clean_sales.csv)")