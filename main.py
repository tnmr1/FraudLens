import pandas as pd

df = pd.read_csv("transactions.csv")

print(df)

print("\nFirst 5 transactions:")
print(df.head())

print("\nDataset information:")
df.info()

print("\nMissing values:")
print(df.isnull().sum())

print("\nStatistical summary:")
print(df.describe())

# Calculate the total number of transactions
total_transactions = len(df)

# Filter fraudulent transactions
fraud_transactions = df[df["is_fraud"] == 1]

# Calculate the number of fraudulent transactions
total_fraud = len(fraud_transactions)

# Calculate fraud percentage
fraud_rate = (total_fraud / total_transactions) * 100

# Calculate the total value of fraudulent transactions
fraud_amount = fraud_transactions["amount"].sum()

print("\n--- Fraud Analytics Summary ---")
print(f"Total transactions: {total_transactions}")
print(f"Fraudulent transactions: {total_fraud}")
print(f"Fraud rate: {fraud_rate:.2f}%")
print(f"Total fraudulent amount: £{fraud_amount:.2f}")

print("\nFraudulent transaction details:")
print(fraud_transactions)

print("\nFraudulent transaction value by country:")

fraud_by_country = fraud_transactions.groupby("country")["amount"].sum()

print(fraud_by_country)