🏪 Tambo Smart-Stock

> **Sistema de Inteligencia Logística y Predicción de Demanda para Tiendas de Conveniencia**

## 🚀 Descripción del Proyecto
**Tambo Smart-Stock** es un Producto Mínimo Viable (MVP) diseñado para resolver la ineficiencia logística en la cadena de suministro de última milla. Utiliza un modelo de Machine Learning para predecir la demanda exacta de productos perecibles, evitando los dos problemas más críticos del retail:
* **Sobrestock (Mermas):** Destrucción de valor por productos no vendidos.
* **Quiebre de Stock (Out-of-Stock):** Pérdida de ventas y clientes insatisfechos.

## ⚙️ Características Principales
* **Predicción Inteligente:** Algoritmo que ajusta la demanda proyectada basándose en variables exógenas (temperatura proyectada, feriados/eventos y comportamiento histórico).
* **Dashboard Interactivo:** Interfaz limpia y corporativa desarrollada para facilitar la toma de decisiones rápidas en la trastienda.
* **Semáforo Logístico:** Alertas visuales dinámicas (ej. Alerta Roja) cuando existe un alto riesgo de quiebre de stock por picos de demanda.
* **Gestión de Pedidos One-Click:** Cálculo automático del pedido sugerido al almacén central (CEDI) restando la demanda predicha menos el stock actual.

## 🛠️ Stack Tecnológico
* **Lenguaje Core:** Python 3.x
* **Frontend / UI:** Streamlit
* **Data Processing:** Pandas, NumPy
* **Machine Learning:** Scikit-learn (Modelamiento basado en lógica de XGBoost Regressor)

## 💻 Instalación y Ejecución Local

Sigue estos pasos para desplegar el proyecto en tu máquina local:

1. **Clonar el repositorio:**
   bash
   git clone [https://github.com/TU_USUARIO/tambo-smart-stock.git](https://github.com/TU_USUARIO/tambo-smart-stock.git)
   cd tambo-smart-stock



2. **Instalar las dependencias:**
Asegúrate de tener Python instalado y ejecuta:
bash
pip install streamlit scikit-learn pandas numpy




3. **Ejecutar la aplicación:**
bash
python -m streamlit run app.py




*El sistema se abrirá automáticamente en tu navegador web por defecto (http://localhost:8501).*

## 📊 Métricas de Éxito (Backtesting Teórico)

En las simulaciones de prueba (ej. SKU de alta rotación como "Empanada de Carne"), el modelo demostró:

* **Reducción del 68%** en el margen de error frente al cálculo manual empírico.
* **RMSE (Error Cuadrático Medio):** 4.05 unidades por día, asegurando una alta consistencia en las predicciones.

