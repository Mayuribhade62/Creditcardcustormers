import streamlit as st
import pandas as pd
import joblib

# Load Model
model = joblib.load("navie_bayes")

st.set_page_config(
    page_title="Customer Attrition Prediction",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Credit Card Customer Attrition Prediction")
st.markdown("Predict whether a customer is likely to leave the bank.")

st.sidebar.header("Customer Details")

# Inputs
Customer_Age = st.sidebar.slider("Customer Age", 18, 80, 35)

Gender = st.sidebar.selectbox(
    "Gender",
    ["M", "F"]
)

Dependent_count = st.sidebar.slider(
    "Dependent Count",
    0, 5, 2
)

Education_Level = st.sidebar.selectbox(
    "Education Level",
    [
        "Uneducated",
        "High School",
        "College",
        "Graduate",
        "Post-Graduate",
        "Doctorate"
    ]
)

Marital_Status = st.sidebar.selectbox(
    "Marital Status",
    ["Single", "Married", "Divorced"]
)

Income_Category = st.sidebar.selectbox(
    "Income Category",
    [
        "Less than $40K",
        "$40K - $60K",
        "$60K - $80K",
        "$80K - $120K",
        "$120K +"
    ]
)

Card_Category = st.sidebar.selectbox(
    "Card Category",
    ["Blue", "Silver", "Gold", "Platinum"]
)

Months_on_book = st.sidebar.slider(
    "Months on Book",
    12, 60, 36
)

Total_Relationship_Count = st.sidebar.slider(
    "Total Relationship Count",
    1, 6, 3
)

Months_Inactive_12_mon = st.sidebar.slider(
    "Inactive Months (Last 12 Months)",
    0, 6, 2
)

Contacts_Count_12_mon = st.sidebar.slider(
    "Contacts Count (Last 12 Months)",
    0, 6, 2
)

Credit_Limit = st.sidebar.number_input(
    "Credit Limit",
    value=5000.0
)

Total_Revolving_Bal = st.sidebar.number_input(
    "Total Revolving Balance",
    value=1000.0
)

Avg_Open_To_Buy = st.sidebar.number_input(
    "Average Open To Buy",
    value=4000.0
)

Total_Amt_Chng_Q4_Q1 = st.sidebar.number_input(
    "Amount Change Q4-Q1",
    value=1.0
)

Total_Trans_Amt = st.sidebar.number_input(
    "Total Transaction Amount",
    value=4000.0
)

Total_Trans_Ct = st.sidebar.number_input(
    "Total Transaction Count",
    value=60
)

Total_Ct_Chng_Q4_Q1 = st.sidebar.number_input(
    "Transaction Count Change Q4-Q1",
    value=1.0
)

Avg_Utilization_Ratio = st.sidebar.slider(
    "Utilization Ratio",
    0.0, 1.0, 0.3
)

# Create DataFrame
input_df = pd.DataFrame({
    "Customer_Age":[Customer_Age],
    "Gender":[Gender],
    "Dependent_count":[Dependent_count],
    "Education_Level":[Education_Level],
    "Marital_Status":[Marital_Status],
    "Income_Category":[Income_Category],
    "Card_Category":[Card_Category],
    "Months_on_book":[Months_on_book],
    "Total_Relationship_Count":[Total_Relationship_Count],
    "Months_Inactive_12_mon":[Months_Inactive_12_mon],
    "Contacts_Count_12_mon":[Contacts_Count_12_mon],
    "Credit_Limit":[Credit_Limit],
    "Total_Revolving_Bal":[Total_Revolving_Bal],
    "Avg_Open_To_Buy":[Avg_Open_To_Buy],
    "Total_Amt_Chng_Q4_Q1":[Total_Amt_Chng_Q4_Q1],
    "Total_Trans_Amt":[Total_Trans_Amt],
    "Total_Trans_Ct":[Total_Trans_Ct],
    "Total_Ct_Chng_Q4_Q1":[Total_Ct_Chng_Q4_Q1],
    "Avg_Utilization_Ratio":[Avg_Utilization_Ratio]
})

st.subheader("Customer Information")
st.dataframe(input_df)

if st.button("🔍 Predict"):

    prediction = model.predict(input_df)

    if prediction[0] == 1:
        st.error("⚠️ Customer is likely to leave the bank.")
    else:
        st.success("✅ Customer is likely to stay with the bank.")