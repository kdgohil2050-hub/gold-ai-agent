<!DOCTYPE html>
<html>
<head>
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>GOLD AI AGENT</title>
<style>
body{background:#080d18;color:white;font-family:Arial;padding:15px}
h1{color:gold;text-align:center}
.card{background:#151e30;padding:20px;margin:12px 0;border-radius:15px;text-align:center}
.price{font-size:32px;color:gold}
.signal{font-size:35px}
button{width:100%;padding:15px;background:gold;border:0;margin:8px 0}
</style>
</head>
<body>
<h1>GOLD AI AGENT</h1>
<div class="card">
Gold Price
<div class="price" id="price">--</div>
<div id="status">Connecting...</div>
</div>
<div class="card">
TRADING SIGNAL
<div class="signal" id="signal">WAIT</div>
<div id="reason">Waiting for data</div>
</div>
<div class="card">
RSI: <span id="rsi">--</span><br><br>
EMA 20: <span id="ema20">--</span><br><br>
EMA 50: <span id="ema50">--</span>
</div>
<button onclick="refresh()">REFRESH GOLD</button>
<button onclick="voice()">ENABLE VOICE</button>
<div id="voiceStatus">Voice disabled</div>
