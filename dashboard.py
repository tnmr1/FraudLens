
import pandas as pd
import streamlit as st
import plotly.express as px

# Configure the web application
st.set_page_config(page_title="FraudLens", layout="wide")

st.title("FraudLens")
st.subheader("Fraud Detection and Risk Analytics Dashboard")

# Load the transaction dataset
df = pd.read_csv("transactions.csv")

# Create a sidebar for filtering transactions
st.sidebar.header("Transaction Filters")

countries = st.sidebar.multiselect(
    "Select countries",
    options=df["country"].unique(),
    default=df["country"].unique()
)

min_amount = st.sidebar.number_input(
    "Minimum transaction amount (£)",
    min_value=0,
    value=0
)

# Apply the selected filters to the dataset
filtered_df = df[
    (df["country"].isin(countries)) &
    (df["amount"] >= min_amount)
]

# Identify fraudulent transactions
fraud_df = filtered_df[filtered_df["is_fraud"] == 1]

# Calculate key performance indicators (KPIs)
total_transactions = len(filtered_df)
total_fraud = len(fraud_df)
fraud_amount = fraud_df["amount"].sum()

# Avoid dividing by zero when no transactions match
fraud_rate = (
    total_fraud / total_transactions * 100
    if total_transactions > 0 else 0
)

# Display summary metrics in four columns
col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Transactions", total_transactions)
col2.metric("Fraudulent Transactions", total_fraud)
col3.metric("Fraud Rate", f"{fraud_rate:.2f}%")
col4.metric("Fraud Value", f"£{fraud_amount:,.2f}")

st.divider()

# Create labels for the transaction categories
chart_data = filtered_df.copy()

chart_data["status"] = chart_data["is_fraud"].map({
    0: "Legitimate",
    1: "Fraudulent"
})

# Create a pie chart showing the fraud distribution
pie_chart = px.pie(
    chart_data,
    names="status",
    title="Transaction Distribution",
    color="status",
    color_discrete_map={
        "Legitimate": "#16a34a",
        "Fraudulent": "#dc2626"
    }
)

# Group fraudulent transaction amounts by country
fraud_by_country = fraud_df.groupby(
    "country", as_index=False
)["amount"].sum()

# Create a bar chart showing fraud value by country
bar_chart = px.bar(
    fraud_by_country,
    x="country",
    y="amount",
    title="Fraudulent Transaction Value by Country",
    labels={"amount": "Amount (£)", "country": "Country"},
    color_discrete_sequence=["#dc2626"]
)

# Display the charts side by side
chart1, chart2 = st.columns(2)

chart1.plotly_chart(pie_chart)
chart2.plotly_chart(bar_chart)

# Create a chart comparing individual transactions
scatter_chart = px.scatter(
    chart_data,
    x="transaction_id",
    y="amount",
    color="status",
    hover_data=["country", "transaction_type"],
    title="Transaction Amount Analysis",
    labels={
        "transaction_id": "Transaction ID",
        "amount": "Amount (£)"
    },
    color_discrete_map={
        "Legitimate": "#16a34a",
        "Fraudulent": "#dc2626"
    }
)

st.plotly_chart(scatter_chart)

# Display suspicious transaction records
st.subheader("Fraudulent Transactions")
st.dataframe(fraud_df, hide_index=True)

# Display all filtered transactions
st.subheader("All Transactions")
st.dataframe(filtered_df, hide_index=True)

# Allow users to download the fraud report
st.download_button(
    label="Download Fraud Report",
    data=fraud_df.to_csv(index=False),
    file_name="fraud_report.csv",
    mime="text/csv"
)

st.caption("FraudLens | Educational fraud analytics project using synthetic data")
