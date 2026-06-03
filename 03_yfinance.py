# Script 03 — datos reales de mercado con yfinance
# Guarda este archivo como: 03_yfinance.py

import yfinance as yf
import pandas  as pd

# --- Descargar datos de una acción ---
ticker = yf.Ticker("NVDA")

# Precio histórico: últimos 6 meses
df = ticker.history(period="6mo")
print("=== PRECIOS HISTÓRICOS (últimas 5 filas) ===")
print(df[["Open", "High", "Low", "Close", "Volume"]].tail(5))

# --- Calcular retorno total del período ---
precio_inicio = df["Close"].iloc[0]
precio_fin    = df["Close"].iloc[-1]
retorno       = (precio_fin - precio_inicio) / precio_inicio * 100
print(f"\nRetorno en 6 meses: {retorno:.2f}%")

# --- Datos fundamentales de la empresa ---
info = ticker.info
print("\n=== DATOS FUNDAMENTALES ===")
print(f"Empresa:        {info.get('longName', 'N/A')}")
print(f"Sector:         {info.get('sector', 'N/A')}")
print(f"Precio actual:  ${info.get('currentPrice', 'N/A')}")
print(f"P/E ratio:      {info.get('trailingPE', 'N/A')}")
print(f"Market cap:     ${info.get('marketCap', 0):,}")
print(f"52w máximo:     ${info.get('fiftyTwoWeekHigh', 'N/A')}")
print(f"52w mínimo:     ${info.get('fiftyTwoWeekLow', 'N/A')}")

# --- Noticias recientes ---
noticias = ticker.news
print("\n=== NOTICIAS RECIENTES ===")
for n in noticias[:3]:
    print(f"- {n.get('content', {}).get('title', 'Sin título')}")

# --- Comparar varias acciones ---
tickers = ["NVDA", "AMD", "AAPL"]
print("\n=== COMPARATIVA ===")
for t in tickers:
    datos   = yf.Ticker(t).history(period="1mo")
    ret_mes = (datos["Close"].iloc[-1] - datos["Close"].iloc[0]) / datos["Close"].iloc[0] * 100
    print(f"{t:6}: retorno último mes = {ret_mes:+.2f}%") 