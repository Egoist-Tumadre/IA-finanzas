# Script 02 — funciones financieras básicas
# Guarda este archivo como: 02_funciones.py

# --- Función básica: calcular retorno ---
def calcular_retorno(precio_compra, precio_actual):
    """Retorna el % de ganancia o pérdida."""
    retorno = (precio_actual - precio_compra) / precio_compra * 100
    return retorno

# --- Función: evaluar si es ganancia o pérdida ---
def evaluar_posicion(ticker, compra, actual):
    ret = calcular_retorno(compra, actual)
    estado = "GANANCIA" if ret > 0 else "PÉRDIDA"
    print(f"{ticker}: comprado a ${compra} | hoy ${actual}")
    print(f"  → {estado} de {ret:.2f}%")
    return ret

# --- Función: analizar portafolio completo ---
def analizar_portafolio(portafolio):
    """
    portafolio: lista de diccionarios con
    ticker, precio_compra, precio_actual, acciones
    """
    print("=== REPORTE DE PORTAFOLIO ===")
    total_invertido = 0
    total_actual    = 0

    for pos in portafolio:
        invertido = pos["precio_compra"] * pos["acciones"]
        actual    = pos["precio_actual"] * pos["acciones"]
        ret       = calcular_retorno(pos["precio_compra"], pos["precio_actual"])

        total_invertido += invertido
        total_actual    += actual

        print(f"{pos['ticker']:6} | invertido: ${invertido:8.2f} | hoy: ${actual:8.2f} | {ret:+.2f}%")

    retorno_total = calcular_retorno(total_invertido, total_actual)
    print(f"\nTOTAL  | invertido: ${total_invertido:8.2f} | hoy: ${total_actual:8.2f} | {retorno_total:+.2f}%")

# --- Datos de ejemplo: tu portafolio ---
mi_portafolio = [
    {"ticker": "NVDA", "precio_compra": 180.0, "precio_actual": 245.8, "acciones": 5},
    {"ticker": "AMD",  "precio_compra": 160.0, "precio_actual": 142.3, "acciones": 8},
    {"ticker": "AAPL", "precio_compra": 155.0, "precio_actual": 189.5, "acciones": 10},
]

analizar_portafolio(mi_portafolio)