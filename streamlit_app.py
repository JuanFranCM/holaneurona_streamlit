import streamlit as st
import numpy as np


st.image("img/neurona.jpg")
st.title("¡Hola neurona!")

tab1, tab2, tab3 = st.tabs(["Una entrada", "Dos entradas", "Tres entradas y sesgo"])

with tab1:
    st.header("Una neurona con una entrada y peso")
    peso = st.slider("Peso", 0.0, 5.0)
    x = st.number_input("Introduzca el valor de entrada", value = 0.00)
    calcular1 = st.button("Calcular salida", key="b1")

    if calcular1:
        salida1 = x * peso
        st.write(f"La salida de la neurona es: {salida1}")

with tab2:
    col2_1, col2_2 = st.columns(2)
    with col2_1 :
        w2_0 = st.slider("$w_0$", 0.0, 5.0, key="w2_0")
        x2_0 = st.number_input("Entrada $x_0$", value = 0.00, key="x2_0")

    with col2_2 :
        w2_1 = st.slider("$w_1$", 0.0, 5.0)
        x2_1 = st.number_input("Entrada $x_1$", value = 0.00, key="x2_1")

    calcular2 = st.button("Calcular salida", key="b2")
    if calcular2:
        salida2 = x2_0 * w2_0 + x2_1 * w2_1
        st.write(f"La salida de la neurona es: {salida2}")

with tab3:

    col3_1, col3_2, col3_3 = st.columns(3)

    with col3_1 :
        w3_0 = st.slider("$w_0$", 0.0, 5.0, key="w3_0")
        x3_0 = st.number_input("Entrada $x_0$", value = 0.00, key="x3_0")

    with col3_2 :
        w3_1 = st.slider("$w_1$", 0.0, 5.0, key="w3_1")
        x3_1 = st.number_input("Entrada $x_1$", value = 0.00, key="x3_1")

    with col3_3 :
        w3_2 = st.slider("$w_2$", 0.0, 5.0, key="w3_2")
        x3_2 = st.number_input("Entrada $x_2$", value = 0.00, key="x3_2")

    b = st.number_input("Introduzca el valor de sesgo", value = 0.00)

    calcular3 = st.button("Calcular salida", key="b3")
    if calcular3:
        salida3 = x3_0 * w3_0 + x3_1 * w3_1 + x3_2 * w3_2 + b
        st.write(f"La salida de la neurona es: {salida3}")
