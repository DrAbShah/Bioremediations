import streamlit as st
import pickle
import numpy as np

# Load trained model
model = pickle.load(open("model.pkl", "rb"))

st.title("🌱 Plant Biomass Predictor")

st.write("Enter environmental and biological parameters:")

# Input fields
vanadium = st.number_input("Vanadium (µM)")
eps = st.number_input("EPS (mg/L)")
fvfm = st.number_input("Fv/Fm")
mda = st.number_input("MDA")

# Prediction button
if st.button("Predict Biomass"):
    input_data = np.array([[vanadium, eps, fvfm, mda]])
    prediction = model.predict(input_data)

    st.success(f"Predicted Biomass: {prediction[0]:.2f}")
