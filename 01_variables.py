# Script 01 — variables y estructuras de datos financieros
# Guarda este archivo como: 01_variables.py

# --- Variables básicas ---
ticker     = "NVDA"          # nombre de la acción
precio     = 245.80          # precio actual en USD
acciones   = 10              # cuántas acciones tenemos
en_cartera = True            # ¿la tenemos en portafolio?

# --- Operaciones básicas ---
valor_total = precio * acciones
print(f"Valor total de {ticker}: ${valor_total:.2f}")

# --- Lista de acciones a seguir (watchlist) ---
watchlist = ["NVDA", "AMD", "AAPL", "MSFT", "TSLA"]
print(f"Siguiendo {len(watchlist)} acciones: {watchlist}")

# --- Diccionario: acción → precio ---
precios = {
    "NVDA": 245.80,
    "AMD":  142.30,
    "AAPL": 189.50,
    "MSFT": 415.20,
}

# Acceder a un precio específico
print(f"Precio de AMD: ${precios['AMD']}")

# --- Loop: calcular valor si tuvieras 5 acciones de cada una ---
for accion, precio_actual in precios.items():
    valor = precio_actual * 5
    print(f"{accion}: 5 acciones = ${valor:.2f}") 