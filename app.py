import gradio as gr
import yfinance as yf
import pandas as pd
from datetime import datetime

def gold_analysis():
    try:
        data = yf.Ticker("GC=F").history(period="5d", interval="5m")

        if data.empty or len(data) < 50:
            return "DATA UNAVAILABLE", "Gold data not available"

        close = data["Close"]
        price = float(close.iloc[-1])

        ema20 = float(close.ewm(span=20).mean().iloc[-1])
        ema50 = float(close.ewm(span=50).mean().iloc[-1])

        delta = close.diff()
        gain = delta.clip(lower=0).ewm(alpha=1/14, adjust=False).mean()
        loss = -delta.clip(upper=0).ewm(alpha=1/14, adjust=False).mean()
        rs = gain / loss.replace(0, float("nan"))
        rsi = float((100 - (100 / (1 + rs))).iloc[-1])

        if price > ema20 > ema50 and rsi > 50:
            signal = "BUY"
        elif price < ema20 < ema50 and rsi < 50:
            signal = "SELL"
        else:
            signal = "WAIT"

        result = f"""
        <div style="background:#111827;color:white;padding:25px;border-radius:15px;text-align:center">
        <h1>GOLD AI AGENT V5</h1>
        <h2>{signal}</h2>
        <h2>Gold Price: ${price:.2f}</h2>
        <h3>RSI: {rsi:.2f}</h3>
        <p>EMA 20: {ema20:.2f}</p>
        <p>EMA 50: {ema50:.2f}</p>
        <p>Updated: {datetime.now().strftime('%d-%m-%Y %H:%M:%S')}</p>
        <p>Yahoo GC=F data - Not exact MT5 XAUUSD</p>
        </div>
        """
        return signal, result

    except Exception as e:
        return "ERROR", str(e)

with gr.Blocks(title="GOLD AI AGENT") as app:
    gr.Markdown("# 🟡 GOLD AI AGENT V5")
    signal = gr.Textbox(label="Trading Signal")
    dashboard = gr.HTML()
    refresh = gr.Button("REFRESH GOLD DATA")
    refresh.click(gold_analysis, outputs=[signal, dashboard])
    app.load(gold_analysis, outputs=[signal, dashboard])
    gr.Timer(60).tick(gold_analysis, outputs=[signal, dashboard])

app.launch()
