import ccxt # Librería para conectar con exchanges

# 1. Configurar conexión
exchange = ccxt.binance({
    'apiKey': 'TU_API_KEY',
    'secret': 'TU_SECRET_KEY',
})

# 2. Función para analizar y operar
def ejecutar_agente():
    precio_btc = exchange.fetch_ticker('BTC/USDT')['last']
    print(f"El precio actual es: {precio_btc}")
    
    # Aquí iría tu lógica de IA o estrategia
    if precio_btc < 90000: # Ejemplo simple
        print("Comprando Bitcoin...")
        # exchange.create_market_buy_order('BTC/USDT', 0.001)

# ejecutar_agente()
