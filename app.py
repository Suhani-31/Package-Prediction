import streamlit as st
import joblib
import numpy as np

# Load trained model
model = joblib.load("regression_model.joblib")

# App title
st.title("💼 Package Prediction App")

st.write("Predict your expected placement package based on CGPA.")
# User input
cgpa = st.number_input(
    "Enter CGPA",
    min_value=0.0,
    max_value=10.0,
    value = 7.0,
    step=0.1
)

# Predict button
if st.button("Predict Package"):
    
    # Convert input into 2D array
    input_data = np.array([[cgpa]])
    
    # Prediction
    prediction = model.predict(input_data)
    
    # Show output
    st.success(f"Predicted Package: {float(prediction[0][0]):.2f}")
