import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# Constants
property_price = 10000000   # ₹1 crore
down_payment = 0.20 * property_price
loan_amount = property_price - down_payment
annual_interest_rate = 0.09
loan_years = 20
months = loan_years * 12
monthly_interest_rate = annual_interest_rate / 12

# Rent and Investment
initial_rent = 30000
annual_rent_increase = 0.05
investment_return = 0.10
property_appreciation = 0.06
annual_maintenance = 30000

# EMI calculation
emi = loan_amount * monthly_interest_rate * ((1 + monthly_interest_rate) ** months) / ((1 + monthly_interest_rate) ** months - 1)
print(f"Monthly EMI: ₹{emi:,.0f}")

# DataFrame initialization
df = pd.DataFrame({
    'Month': np.arange(1, months + 1)
})

# Rent calculation with yearly increments
rent = []
current_rent = initial_rent
for i in range(months):
    if i % 12 == 0 and i != 0:
        current_rent *= (1 + annual_rent_increase)
    rent.append(current_rent)

df['Rent'] = rent

# Investment simulation (Renter invests EMI - Rent)
investment_value = 0
investment_growth = []
for i in range(months):
    monthly_investment = emi - df.loc[i, 'Rent']
    investment_value = (investment_value + max(monthly_investment, 0)) * (1 + investment_return / 12)
    investment_growth.append(investment_value)

df['Investment_Value'] = investment_growth

# Property value appreciation
property_values = [property_price * ((1 + property_appreciation) ** (i / 12)) for i in range(months)]
df['Property_Value'] = property_values

# Maintenance cost
df['Cumulative_Maintenance'] = (df['Month'] / 12).apply(lambda x: int(x) * annual_maintenance)

# Buyer net worth = Property Value - Total EMI paid - Maintenance
df['Total_EMI_Paid'] = df['Month'] * emi
df['Buyer_Net_Worth'] = df['Property_Value'] - df['Total_EMI_Paid'] - df['Cumulative_Maintenance']

# Renter net worth = Investment value
df['Renter_Net_Worth'] = df['Investment_Value']

# Final comparison
final_buyer = df['Buyer_Net_Worth'].iloc[-1]
final_renter = df['Renter_Net_Worth'].iloc[-1]

print(f"\nAfter 20 years:")
print(f"Buyer Net Worth: ₹{final_buyer:,.0f}")
print(f"Renter Net Worth (Investing difference): ₹{final_renter:,.0f}")
df.to_csv('rentvsbuy.csv')
# Visualization
# plt.figure(figsize=(10,6))
# plt.plot(df['Month'], df['Buyer_Net_Worth'], label='Buyer Net Worth')
# plt.plot(df['Month'], df['Renter_Net_Worth'], label='Renter Net Worth')
# plt.title('Buy vs Rent - Bangalore (20 Years)')
# plt.xlabel('Month')
# plt.ylabel('Net Worth (₹)')
# plt.legend()
# plt.grid(True)
# plt.show()
df.to_csv('buy_vs_rent',index = False)