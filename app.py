import streamlit as st
import pandas as pd
import joblib
from pathlib import Path

model_path = Path(__file__).parent / "cnc_wear_model.pkl"
model = joblib.load(model_path)

st.title("CNC Tool Wear Prediction")
st.write("Predict CNC lathe tool flank wear.")

feed = st.number_input("Feed Rate", 0.3, 2.0, 1.2, 0.1)
depth = st.number_input("Depth of Cut (mm)", 0.25, 2.0, 1.0, 0.05)
speed = st.number_input("Spindle Speed (rpm)", 250, 1500, 800, 1)

if st.button("Predict Flank Wear"):
    data = pd.DataFrame({
        "Feed_rate": [feed],
        "Depth_of_cut": [depth],
        "Speed_rpm": [speed]
    })

    prediction = model.predict(data)[0]

    st.metric("Predicted Flank Wear", f"{prediction:.4f}")

    if prediction < 0:
        st.warning("Negative wear is not physically meaningful.")