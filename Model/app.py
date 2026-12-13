import streamlit as st
import pandas as pd
import pickle
from pathlib import Path
# Load trained model

model_path = Path(__file__).resolve().parent / "kmeans_model.pkl"

with open(model_path, "rb") as file:
    model = pickle.load(file)

# Customer segment names
segment_names = {}

segment_names[0] = 'Low-Frequency Customers'
segment_names[1] = 'High-Frequency Customers'

# Application title
st.title("E-Commerce Customer Segmentation")

st.write("Predict customer segments using K-Means Clustering.")

st.header("Enter Customer Information")

# Customer inputs
tenure = st.number_input("Tenure", min_value=0, value=12)

hours = st.number_input("Hours Spent on App", min_value=0, value=3)

satisfaction = st.slider("Satisfaction Score", 1, 5, 4)

order_hike = st.number_input("Order Amount Increase (%)", min_value=0, value=15)

coupon = st.number_input("Coupons Used", min_value=0, value=2)

orders = st.number_input("Order Count", min_value=0, value=5)

days = st.number_input("Days Since Last Order", min_value=0, value=3)

cashback = st.number_input("Cashback Amount", min_value=0.0, value=180.0)

# Create customer dataframe
new_customer = pd.DataFrame()

new_customer['Tenure'] = [tenure]
new_customer['HourSpendOnApp'] = [hours]
new_customer['SatisfactionScore'] = [satisfaction]
new_customer['OrderAmountHikeFromlastYear'] = [order_hike]
new_customer['CouponUsed'] = [coupon]
new_customer['OrderCount'] = [orders]
new_customer['DaySinceLastOrder'] = [days]
new_customer['CashbackAmount'] = [cashback]

# Predict customer segment
if st.button("Predict Customer Segment"):

    prediction = model.predict(new_customer)

    cluster = prediction[0]

    st.subheader("Prediction Result")

    st.write("Customer Cluster:", cluster)

    st.success(segment_names[cluster])

    if cluster == 0:
        st.write("Recommendation: Encourage repeat purchases through promotions and retention campaigns.")

    else:
        st.write("Recommendation: Provide loyalty rewards and personalized offers.")