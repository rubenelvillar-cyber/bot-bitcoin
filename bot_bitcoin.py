import requests
import pandas as pd
import time
import ta

TOKEN = "8663725340:AAFjR-8MgVFgu-AmOufHMIor-rn_vurAzqc"
CHAT_ID = "877324877"

def enviar_mensaje(texto):
    url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"
    requests.post(url, data={"chat_id": CHAT_ID, "text": texto})

def obtener_datos():
    url = "https://api.binance.com/api/v3/klines?symbol=BTCUSDT&interval=15m&limit=100"
    data = requests.get(url).json()
    
    df = pd.DataFrame(data)
    df[4] = df[4].astype(float)
    return df

def analizar():
    df = obtener_datos()
    
    close = df[4]

    rsi = ta.momentum.RSIIndicator(close).rsi()
    ema20 = ta.trend.EMAIndicator(close, window=20).ema_indicator()

    precio = close.iloc[-1]
    rsi_actual = rsi.iloc[-1]
    ema_actual = ema20.iloc[-1]

    # 🟢 COMPRA → inicio de subida
    if precio > ema_actual and rsi_actual > 52:
        return f"🟢 COMPRA Bitcoin\nPrecio: {precio}"

    # 🔴 VENDE → inicio de bajada
    elif precio < ema_actual and rsi_actual < 48:
        return f"🔴 VENDE Bitcoin\nPrecio: {precio}"

    else:
        return None

ultima = None

while True:
    señal = analizar()
    
    if señal and señal != ultima:
        enviar_mensaje(señal)
        ultima = señal
    
    time.sleep(300)
