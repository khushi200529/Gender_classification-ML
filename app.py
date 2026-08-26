import streamlit as st
import pickle


# Page configuration
st.set_page_config(
    page_title="Gender Classification",
    page_icon="👤",
    layout="centered"
)


# Load trained model
@st.cache_resource
def load_model():
    with open("gender_model.pkl", "rb") as file:
        return pickle.load(file)


model = load_model()


# App title
st.title("👤 Gender Classification App")
st.write(
    "Enter the required features below to get a prediction."
)


# Input section
st.subheader("Enter Features")

col1, col2 = st.columns(2)

with col1:
    long_hair = st.number_input(
        "Long Hair (0 or 1)",
        min_value=0,
        max_value=1,
        step=1
    )

    nose_wide = st.number_input(
        "Nose Wide (0 or 1)",
        min_value=0,
        max_value=1,
        step=1
    )

    nose_long = st.number_input(
        "Nose Long (0 or 1)",
        min_value=0,
        max_value=1,
        step=1
    )

    lips_thin = st.number_input(
        "Lips Thin (0 or 1)",
        min_value=0,
        max_value=1,
        step=1
    )


with col2:
    forehead_width = st.number_input(
        "Forehead Width (cm)",
        min_value=0.0,
        step=0.1,
        format="%.1f"
    )

    forehead_height = st.number_input(
        "Forehead Height (cm)",
        min_value=0.0,
        step=0.1,
        format="%.1f"
    )

    distance_nose_lip = st.number_input(
        "Distance Nose to Lip Long (0 or 1)",
        min_value=0,
        max_value=1,
        step=1
    )


# Prediction
if st.button("🔮 Predict", use_container_width=True):

    input_data = [[
        long_hair,
        forehead_width,
        forehead_height,
        nose_wide,
        nose_long,
        lips_thin,
        distance_nose_lip
    ]]

    prediction = model.predict(input_data)

    st.success(f"Prediction: {prediction[0]}")
