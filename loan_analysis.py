import pandas as pd
import numpy as np

data = {
    'Client_ID': list(range(101, 109)),
    'Age': list((24, 35, 42, 29, 51, 38, 27, 45)),
    'Income_USD': list((600, 1200, 1800, 750, 2500, 1400, 800, 1600)),
    'Loan_Amount_USD': list((2000, 5000, 10000, 4000, 15000, 7000, 2500, 9000)),
    'Term_Months': list((12, 24, 36, 24, 48, 36, 12, 36)),
    'Status': ['Paid', 'Paid', 'Active', 'Overdue', 'Paid', 'Active', 'Paid', 'Overdue']
}

df = pd.DataFrame(data)

mean_loan = np.mean(df['Loan_Amount_USD'])
median_income = np.median(df['Income_USD'])
df['Debt_to_Income_Ratio'] = (df['Loan_Amount_USD'] / (df['Income_USD'] * 12)).round(2)

status_summary = df.groupby('Status')['Loan_Amount_USD'].agg(['count', 'mean'])

print(f"Average Loan Amount: ${mean_loan:.2f}")
print(f"Median Client Income: ${median_income:.2f}\n")
print("Loan Status Summary:")
print(status_summary)
