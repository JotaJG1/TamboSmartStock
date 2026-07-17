import streamlit as st
import pandas as pd
import numpy as np
from sklearn.ensemble import GradientBoostingRegressor


# ============================
# Configuración inicial
# ============================
st.set_page_config(
    page_title="Tambo Smart-Stock",
    page_icon="🏪",
    layout="wide",
)


# ============================
# Estilos corporativos (CSS)
# ============================
TAMBO_PURPLE = "#4a148c"
TAMBO_YELLOW = "#ffeb3b"

st.markdown(
    f"""
    <style>
        /* Fondo limpio */
        body {{
            background-color: #fbfbfd;
        }}

        /* Cabeceras */
        .tambo-title {{
            color: {TAMBO_PURPLE};
            font-weight: 800;
            letter-spacing: 0.2px;
        }}

        /* Botones principales */
        div.stButton > button:first-child {{
            background-color: {TAMBO_PURPLE};
            color: white;
            border: 1px solid {TAMBO_PURPLE};
            border-radius: 10px;
            padding: 0.6rem 1rem;
            font-weight: 700;
        }}

        div.stButton > button:hover {{
            background-color: #3b0f73;
            border-color: #3b0f73;
        }}

        /* Acentos */
        .tambo-accent {{
            color: {TAMBO_YELLOW};
            font-weight: 800;
        }}

        /* Tarjetas (métricas) */
        .metric-card {{
            background: white;
            border: 1px solid rgba(74, 20, 140, 0.15);
            border-radius: 16px;
            padding: 1rem;
            box-shadow: 0 6px 18px rgba(17, 24, 39, 0.04);
        }}

        /* Subtítulos */
        .tambo-subtitle {{
            color: #475569;
            font-weight: 600;
        }}

        /* Separador */
        hr {{
            border: none;
            border-top: 1px solid rgba(74, 20, 140, 0.18);
            margin: 1rem 0;
        }}
    </style>
    """,
    unsafe_allow_html=True,
)


# ============================
# Backend ML (dataset + modelo)
# ============================
@st.cache_data(show_spinner=False)
def generar_modelo_y_rmse(seed: int = 42):
    """Genera dataset simulado (200 días), entrena un GradientBoostingRegressor
    y retorna el modelo entrenado junto con su RMSE.

    Variables:
    - Temperatura: aleatoria entre 15 y 30
    - Feriado: 0/1 con 10% de probabilidad
    - Demanda_Real: 40 + impacto_temp + impacto_feriado + ruido
    """

    rng = np.random.default_rng(seed)
    n_dias = 200

    temperatura = rng.uniform(15, 30, size=n_dias)
    feriado = rng.choice([0, 1], size=n_dias, p=[0.9, 0.1])

    # Impactos (definición simple y coherente para simulación)
    # - A mayor temperatura, mayor demanda (pendiente moderada)
    # - Feriado incrementa demanda (impacto discreto)
    impacto_temp = 1.8 * (temperatura - 15)  # 0 a ~27
    impacto_feriado = 12.0 * feriado

    ruido = rng.normal(0, 10, size=n_dias)  # ruido realista

    demanda_real = 40 + impacto_temp + impacto_feriado + ruido

    df = pd.DataFrame(
        {
            "Temperatura": temperatura,
            "Feriado": feriado,
            "Demanda_Real": demanda_real,
        }
    )

    X = df[["Temperatura", "Feriado"]].copy()
    y = df["Demanda_Real"].copy()

    # Entrenamiento (sin split para mantener enfoque en simplicidad del demo)
    modelo = GradientBoostingRegressor(random_state=seed)
    modelo.fit(X, y)

    preds = modelo.predict(X)
    mse = float(np.mean((y - preds) ** 2))
    rmse = float(np.sqrt(mse))

    return modelo, rmse


# ============================
# UI - Barra lateral (Sidebar)
# ============================
with st.sidebar:
    st.markdown("<div class='tambo-title' style='font-size: 18px;'>Panel de Control</div>", unsafe_allow_html=True)
    st.caption("Ajusta las variables y observa el impacto en el pronóstico.")

    temperatura_m = st.slider(
        "Temperatura de mañana (°C)",
        min_value=15,
        max_value=30,
        value=24,
        step=1,
    )

    feriado_evento = st.selectbox(
        "Revisión de Feriados/Eventos",
        options=["No", "Sí"],
        index=0,
    )

    feriado_flag = 1 if feriado_evento == "Sí" else 0

    # Stock manual (interactivo) para ajuste en interfaz
    stock_actual = st.number_input(
        "Stock Actual en Trastienda (unidades)",
        min_value=0,
        max_value=100,
        value=12,
        step=1,
    )


# ============================
# Carga del modelo (cacheado)
# ============================
modelo, rmse = generar_modelo_y_rmse()


# ============================
# UI - Cabecera principal
# ============================
st.markdown("<div class='tambo-title' style='font-size: 34px;'>🏪 Tambo Smart-Stock</div>", unsafe_allow_html=True)
st.markdown("<div class='tambo-subtitle' style='font-size: 14px;'>Panel de Inteligencia Logística</div>", unsafe_allow_html=True)

st.markdown("<hr>", unsafe_allow_html=True)

st.markdown(
    f"""
    <div style='font-size: 13px; color: #64748b;'>
        Precisión del modelo (RMSE): <span class='tambo-accent'>{rmse:.2f}</span>
    </div>
    """,
    unsafe_allow_html=True,
)


# ============================
# Predicción en tiempo real
# ============================
X_input = pd.DataFrame({"Temperatura": [temperatura_m], "Feriado": [feriado_flag]})

demanda_predicha = float(modelo.predict(X_input)[0])
demanda_predicha_int = int(round(demanda_predicha))

# Pedido sugerido: si el stock cubre la demanda, el pedido es 0
pedido_sugerido = max(0, demanda_predicha_int - int(stock_actual))


# ============================
# Dashboard de métricas (con st.metric)
# ============================
col1, col2, col3 = st.columns(3, gap="large")

with col1:
    st.metric(
        label="Stock Actual en Trastienda",
        value=f"{int(stock_actual)} u",
    )

with col2:
    st.metric(
        label="Demanda Predicha (IA)",
        value=f"{demanda_predicha_int} u",
    )

with col3:
    st.metric(
        label="Pedido Sugerido al CEDI",
        value=f"{pedido_sugerido} u",
    )


# ============================
# Alertas visuales (Semáforo)
# ============================
if pedido_sugerido > 20:
    st.error("🚨 Alerta Roja: Alto riesgo de quiebre de stock por alta demanda")
elif 0 < pedido_sugerido <= 20:
    st.warning("⚠️ Alerta Amarilla: Demanda relevante. Recomendado revisar stock y reposición")
else:
    st.success("✅ Estado Verde: No se requiere pedido adicional al CEDI")


# ============================
# Acción final (One-Click Approval)
# ============================
st.markdown("<div style='height: 10px;'></div>", unsafe_allow_html=True)

boton = st.button(
    "Aprobar Pedido y Enviar al CEDI Tambo",
    type="primary",
    use_container_width=True,
)

if boton:
    st.success(
        "📦 Envío confirmado: el pedido fue aprobado y despachado al CEDI Tambo. "
        f"Cantidad: {pedido_sugerido} unidades."
    )
    st.balloons()

