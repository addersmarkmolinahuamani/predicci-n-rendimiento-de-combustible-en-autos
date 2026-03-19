import streamlit as st
import joblib
import pandas as pd

# Cargar el modelo Random Forest guardado
rf_model = joblib.load("modelo_rf.joblib")

# Título de la aplicación web
st.title("Predicción de MPG con Random Forest")

# Solicitar al usuario que ingrese los valores de las variables
cylinders = st.number_input("Cylinders", min_value=1, step=1)
displacement = st.number_input("Displacement", min_value=0.0, step=0.1)
horsepower = st.number_input("Horsepower", min_value=0.0, step=0.1)
weight = st.number_input("Weight", min_value=0.0, step=0.1)
acceleration = st.number_input("Acceleration", min_value=0.0, step=0.1)
model_year = st.number_input("Model year", min_value=0, step=1)
origin = st.number_input("Origin", min_value=1, max_value=3, step=1)

# Botón para hacer la predicción
if st.button("Predecir"):
    # Preparar las variables de entrada para el modelo
    X_new = pd.DataFrame([{
        "cylinders": cylinders,
        "displacement": displacement,
        "horsepower": horsepower,
        "weight": weight,
        "acceleration": acceleration,
        "model year": model_year,
        "origin": origin
    }])

    # Realizar la predicción
    prediction = rf_model.predict(X_new)[0]

    # Mostrar el resultado de la predicción
    st.write(f"El valor predicho de MPG es: {prediction:.2f}")