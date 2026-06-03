# Analizador de acciones — Mini-proyecto Fase 1
# Guarda como: analizador.py
# Requiere: pip install yfinance pandas plotly

import yfinance as yf
import pandas as pd
import plotly.graph_objects as go
from plotly.subplots import make_subplots

# =============================================
# CONFIGURACIÓN — cambia estas acciones
# =============================================
WATCHLIST = ["NVDA", "AMD", "AAPL", "MSFT", "TSLA", "GOOGL"]
PERIODO   = "1y"   # 1mo, 3mo, 6mo, 1y, 2y

# =============================================
# FUNCIÓN 1 — descargar y analizar una acción
# =============================================
def analizar_accion(ticker_symbol):
    ticker = yf.Ticker(ticker_symbol)
    df     = ticker.history(period=PERIODO)

    if df.empty:
        return None

    # Métricas de precio
    precio_actual  = df["Close"].iloc[-1]
    precio_inicio  = df["Close"].iloc[0]
    retorno        = (precio_actual - precio_inicio) / precio_inicio * 100
    volatilidad    = df["Close"].pct_change().std() * 100
    max_precio     = df["High"].max()
    min_precio     = df["Low"].min()

    # Medias móviles
    df["MA20"] = df["Close"].rolling(window=20).mean()
    df["MA50"] = df["Close"].rolling(window=50).mean()

    # Señal simple: MA20 por encima de MA50 = tendencia alcista
    ma20_actual = df["MA20"].iloc[-1]
    ma50_actual = df["MA50"].iloc[-1]
    if ma20_actual > ma50_actual:
        señal = "COMPRAR"
    elif ma20_actual < ma50_actual:
        señal = "VENDER"
    else:
        señal = "NEUTRAL"

    # Fundamentales
    info       = ticker.info
    pe_ratio   = info.get("trailingPE", "N/A")
    market_cap = info.get("marketCap", 0)
    sector     = info.get("sector", "N/A")

    return {
        "ticker":       ticker_symbol,
        "precio":       round(precio_actual, 2),
        "retorno":      round(retorno, 2),
        "volatilidad":  round(volatilidad, 2),
        "max":          round(max_precio, 2),
        "min":          round(min_precio, 2),
        "ma20":         round(ma20_actual, 2),
        "ma50":         round(ma50_actual, 2),
        "señal":        señal,
        "pe_ratio":     pe_ratio,
        "market_cap":   market_cap,
        "sector":       sector,
        "df":           df
    }

# =============================================
# FUNCIÓN 2 — imprimir reporte en consola
# =============================================
def imprimir_reporte(resultados):
    print("\n" + "="*65)
    print("           REPORTE DE ANÁLISIS — IA FINANCIERA")
    print("="*65)
    print(f"{'TICKER':<8} {'PRECIO':>8} {'RETORNO':>10} {'VOLATIL':>9} {'SEÑAL':>10}")
    print("-"*65)

    for r in resultados:
        print(f"{r['ticker']:<8} ${r['precio']:>7.2f} {r['retorno']:>+9.2f}% {r['volatilidad']:>8.2f}% {r['señal']:>10}")

    print("="*65)

    # Mejor y peor acción
    mejor = max(resultados, key=lambda x: x["retorno"])
    peor  = min(resultados, key=lambda x: x["retorno"])
    comprar = [r for r in resultados if r["señal"] == "COMPRAR"]

    print(f"\nMejor retorno:     {mejor['ticker']} ({mejor['retorno']:+.2f}%)")
    print(f"Peor retorno:      {peor['ticker']} ({peor['retorno']:+.2f}%)")
    print(f"Señales COMPRAR:   {', '.join([r['ticker'] for r in comprar]) or 'Ninguna'}")

# =============================================
# FUNCIÓN 3 — gráfica comparativa de retornos
# =============================================
def graficar_comparativa(resultados):
    tickers  = [r["ticker"]  for r in resultados]
    retornos = [r["retorno"] for r in resultados]
    colores  = ["green" if r > 0 else "red" for r in retornos]

    fig = go.Figure(go.Bar(
        x=tickers,
        y=retornos,
        marker_color=colores,
        text=[f"{r:+.1f}%" for r in retornos],
        textposition="outside"
    ))

    fig.update_layout(
        title=f"Retorno comparativo — último {PERIODO}",
        yaxis_title="Retorno (%)",
        template="plotly_dark",
        height=450
    )

    fig.show()

# =============================================
# FUNCIÓN 4 — gráfica de precio de una acción
# =============================================
def graficar_accion(r):
    df  = r["df"].reset_index()
    fig = make_subplots(rows=2, cols=1, row_heights=[0.75, 0.25], shared_xaxes=True)

    fig.add_trace(go.Candlestick(
        x=df["Date"],
        open=df["Open"], high=df["High"],
        low=df["Low"],   close=df["Close"],
        name=r["ticker"]
    ), row=1, col=1)

    fig.add_trace(go.Scatter(
        x=df["Date"], y=df["MA20"],
        name="MA 20", line=dict(color="orange", width=1.5)
    ), row=1, col=1)

    fig.add_trace(go.Scatter(
        x=df["Date"], y=df["MA50"],
        name="MA 50", line=dict(color="blue", width=1.5)
    ), row=1, col=1)

    fig.add_trace(go.Bar(
        x=df["Date"], y=df["Volume"],
        name="Volumen", marker_color="lightblue"
    ), row=2, col=1)

    fig.update_layout(
        title=f"{r['ticker']} — precio, medias móviles y volumen",
        xaxis_rangeslider_visible=False,
        template="plotly_dark",
        height=600
    )

    fig.show()

# =============================================
# MAIN — ejecuta todo
# =============================================
print("Analizando acciones... esto toma 20-30 segundos")

resultados = []
for ticker in WATCHLIST:
    print(f"  → Descargando {ticker}...")
    datos = analizar_accion(ticker)
    if datos:
        resultados.append(datos)

# Reporte en consola
imprimir_reporte(resultados)

# Gráfica comparativa de retornos
graficar_comparativa(resultados)

# Gráfica detallada de la mejor acción
mejor = max(resultados, key=lambda x: x["retorno"])
print(f"\nAbriendo gráfica detallada de {mejor['ticker']}...")
graficar_accion(mejor)