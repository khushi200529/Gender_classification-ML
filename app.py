import streamlit as st
import pickle

model = pickle.load(open('gender_model.pkl', 'rb'))

st.title("Gender Classification App")

long_hair = st.number_input("Long Hair")
forehead_width = st.number_input("Forehead Width")
forehead_height = st.number_input("Forehead Height")
nose_wide = st.number_input("Nose Wide")
nose_long = st.number_input("Nose Long")
lips_thin = st.number_input("Lips Thin")
distance_nose_lip = st.number_input("Distance Nose To Lip Long")

if st.button("Predict"):

    prediction = model.predict([[
        long_hair,
        forehead_width,
        forehead_height,
        nose_wide,
        nose_long,
        lips_thin,
        distance_nose_lip
    ]])

    st.success(f"Prediction: {prediction[0]}")