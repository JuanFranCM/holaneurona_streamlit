# ¡Hola neurona!

Esta es una aplicación educativa desarrollada con **Streamlit** para visualizar y comprender el funcionamiento básico de una neurona artificial. A través de diferentes experimentos, se muestra cómo los pesos y las entradas interactúan para generar una salida.

---

## 📋 Características

La aplicación está organizada en tres niveles de complejidad creciente:

1.  **Una entrada:** Cálculo simple de una neurona con un solo peso ($x \cdot w$).
2.  **Dos entradas:** Implementación de una suma ponderada con dos señales independientes.
3.  **Tres entradas y sesgo:** Simulación de una neurona completa que incluye un término de **sesgo (bias)**.

---

## 🏗️ Estructura del Código
El código está estructurado para evitar conflictos de identificación en Streamlit mediante el uso de keys únicas.

Identificadores (key): Se utiliza el parámetro key en sliders y botones (ej: key="w2_0") para permitir que etiquetas con el mismo nombre coexistan en diferentes pestañas sin lanzar errores de DuplicateWidgetID.

Organización: Uso de st.columns para mejorar la disposición visual de los controles de entrada y pesos.

## 📐 Lógica Matemática

Dependiendo de la sección, se aplican las siguientes fórmulas:

### 1. Una entrada
En el nivel más básico, la neurona simplemente pondera una única señal de entrada:
$$Salida = x \cdot w$$

### 2. Dos entradas
Se calcula la suma ponderada de dos señales independientes:
$$Salida = (x_0 \cdot w_0) + (x_1 \cdot w_1)$$

### 3. Tres entradas y sesgo (Modelo Completo)
Este nivel representa una neurona más realista, donde se suman múltiples entradas y se añade un término de **sesgo (bias)** para ajustar el umbral de activación:
$$Salida = (x_0 \cdot w_0) + (x_1 \cdot w_1) + (x_2 \cdot w_2) + b$$
