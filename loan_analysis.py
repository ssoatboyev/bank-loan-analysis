import pandas as pd
import numpy as np

data = {
    'Client_ID':,
    'Age':,
    'Income_USD':,
    'Loan_Amount_USD':,
    'Term_Months':,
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
