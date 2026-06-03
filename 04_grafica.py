# Script 04 — gráfica interactiva de precio + media móvil
# Guarda este archivo como: 04_grafica.py

import yfinance as yf
import plotly.graph_objects as go
from plotly.subplots import make_subplots

# --- Descargar datos ---
TICKER = "NVDA"   # cambia esto a cualquier acción
df = yf.Ticker(TICKER).history(period="1y")
df = df.reset_index()  # convierte el índice de fechas a columna

# --- Calcular medias móviles ---
df["MA20"] = df["Close"].rolling(window=20).mean()  # media 20 días
df["MA50"] = df["Close"].rolling(window=50).mean()  # media 50 días

# --- Crear gráfica con 2 paneles: precio arriba, volumen abajo ---
fig = make_subplots(
    rows=2, cols=1,
    row_heights=[0.75, 0.25],
    shared_xaxes=True
)

# Velas japonesas
fig.add_trace(go.Candlestick(
    x=df["Date"],
    open=df["Open"], high=df["High"],
    low=df["Low"],   close=df["Close"],
    name=TICKER
), row=1, col=1)

# Media móvil 20 días
fig.add_trace(go.Scatter(
    x=df["Date"], y=df["MA20"],
    name="MA 20", line=dict(color="orange", width=1.5)
), row=1, col=1)

# Media móvil 50 días
fig.add_trace(go.Scatter(
    x=df["Date"], y=df["MA50"],
    name="MA 50", line=dict(color="blue", width=1.5)
), row=1, col=1)

# Volumen en panel inferior
fig.add_trace(go.Bar(
    x=df["Date"], y=df["Volume"],
    name="Volumen", marker_color="lightblue"
), row=2, col=1)

# --- Configuración visual ---
fig.update_layout(
    title=f"{TICKER} — precio y volumen (1 año)",
    xaxis_rangeslider_visible=False,
    template="plotly_dark",
    height=600
)

fig.show()  # abre en tu navegador automáticamente