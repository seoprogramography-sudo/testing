import numpy as np
import streamlit as st 
import joblib
from sklearn.preprocessing import PolynomialFeatures

model = joblib.load("icecreen.joblib")

ploy = PolynomialFeatures(degree = 3)

st.title("Predict your ice cream Sales")

temp = st.number_input("Enter today's temprature..")

new_temp = ploy.fit_transform([[temp]])

if st.button("Predict Sale", type = "primary"):
    
    sales = model.predict(new_temp)
    
    st.success(f"Today's Unit Sold Predict is : {str(sales[0])[ : 4]}")








# this is a nice car