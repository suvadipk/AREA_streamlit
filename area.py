import streamlit as st

# Title
st.title("Simple Interest Calculator")

# User Inputs
principal = st.number_input("Please enter your principal amount (₹):", min_value=0.0)
rate = st.number_input("Please enter the rate of interest (%):", min_value=0.0)
year = st.number_input("Please enter time in years:", min_value=0, step=1)
month = st.number_input("Please enter time in months:", min_value=0, max_value=11, step=1)

# Calculate button
if st.button("Calculate"):
    time = year + (month / 12)
    interest = (principal * rate * time) / 100
    maturity_amount = principal + interest

    st.success(f"Your Simple Interest is ₹{interest:.2f}")
    st.success(f"Maturity Amount would be ₹{maturity_amount:.2f}")