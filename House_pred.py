import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression

#pip install scikit-learn pandas matplotlib

st.title("House Price Prediction")

#Read csv data set

df= pd.read_csv ("House.csv")
st.subheader("Rate chart of the Property")
st.dataframe(df)

Prediction = LinearRegression()
Prediction.fit(df[["Area_sqft"]],df["Price"])

#here we will ask for input

Rate = st.number_input("Area of the Property:" ,400,20000)


#Prediction
Pred = Prediction.predict([[Rate]])
st.subheader("Predicted Rate")
st.write(int(Pred[0]))