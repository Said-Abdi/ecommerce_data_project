import pandas as pd

# 1. Soo aqri xogta nadiifta ah ee aan hore u dhalinay
df = pd.read_csv("clean_sales.csv")

print("\n==========================================")
print("   XOG-KOOBISTA GUUD EE GANACSIGA (KPIs)   ")
print("==========================================")

# 2. Xisaabi wadarta guud ee iibka (Total Revenue)
total_revenue = df['amount'].sum()
print(f"💰 Wadarta Guud ee Iibka: ${total_revenue:,.2f}")

# 3. Xisaabi tirada dalabaadka (Total Orders)
total_orders = len(df)
print(f"📦 Tirada Dalabaadka (Total Orders): {total_orders}")

# 4. Xisaabi celceliska lacagta hal dalab lagu iibsado (Average Order Value)
avg_order = df['amount'].mean()
print(f"📊 Celceliska Hal Dalab (Avg Order Value): ${avg_order:,.2f}")

# 5. Kooxe iibka marka loo eego 'status' (Sales by Status)
print("\n==========================================")
print("        IIBKA MARKA LOO EEGO STATUS        ")
print("==========================================")
status_summary = df.groupby('status')['amount'].agg(['sum', 'count']).rename(
    columns={'sum': 'Wadarta Iibka', 'count': 'Tirada Dalabaadka'})

# Habayn qurxoon oo lacagta ah
status_summary['Wadarta Iibka'] = status_summary['Wadarta Iibka'].map(
    '${:,.2f}'.format)
print(status_summary)
