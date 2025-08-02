import pandas as pd

df_a = pd.read_csv('branch_a.csv')
df_b = pd.read_csv('branch_b.csv')
df_c = pd.read_csv('branch_c.csv')

df = pd.concat([df_a, df_b, df_c], ignore_index=True)

df = df.dropna(subset=['transaction_id', 'date', 'customer_id'])

df['date'] = pd.to_datetime(df['date'], errors='coerce')

df = df.dropna(subset=['date'])

df = df.sort_values(by='date', ascending=False)
df = df.drop_duplicates(subset='transaction_id', keep='first')

df['total_sales'] = df['quantity'] * df['price']
total_sales_per_branch = df.groupby('branch')['total_sales'].sum().reset_index()

total_sales_per_branch.to_csv('total_sales_per_branch.csv', index=False)

print("Data berhasil diproses dan disimpan ke total_sales_per_branch.csv")
