<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>GOLD AI AGENT</title>

<style>
* {
  box-sizing: border-box;
}

body {
  margin: 0;
  padding: 15px;
  background: #080d18;
  color: white;
  font-family: Arial, sans-serif;
}

.container {
  max-width: 500px;
  margin: auto;
}

.header {
  text-align: center;
  padding: 20px;
  color: #f5c542;
  font-size: 26px;
  font-weight: bold;
}

.subtitle {
  text-align: center;
  color: #9ba8bd;
  font-size: 13px;
  margin-bottom: 20px;
}

.card {
  background: #141e30;
  border: 1px solid #293750;
  border-radius: 14px;
  padding: 18px;
  margin-bottom: 15px;
}

.label {
  color: #aab6c9;
  font-size: 14px;
}

.price {
  color: #f5c542;
  font-size: 34px;
  font-weight: bold;
  margin-top: 10px;
}

.signal {
  text-align: center;
  font-size: 28px;
  font-weight: bold;
  color: #f5c542;
  padding: 15px;
}

.row {
  display: flex;
  justify-content: space-between;
  padding: 12px 0;
  border-bottom: 1px solid #293750;
}

.value {
  color: #f5c542;
  font-weight: bold;
}

button {
  width: 100%;
  padding: 14px;
  border: none;
  border-radius: 9px;
  background: #f5c542;
  color: #111827;
  font-size: 16px;
  font-weight: bold;
  margin-top: 10px;
}

.status {
  text-align: center;
  color: #ffcc66;
  font-size: 13px;
  margin-top: 12px;
}

.footer {
  text-align: center;
  color: #78869d;
  font-size: 12px;
  padding: 15px;
}
</style>
</head>

<body>

<div class="container">

<div class="header">GOLD AI AGENT</div>
<div class="subtitle">SMART GOLD MARKET ANALYSIS</div>

<div class="card">
<div class="label">GOLD PRICE (GC=F)</div>
<div class="price" id="goldPrice">DATA UNAVAILABLE</div>
<div class="status" id="marketStatus">Waiting for market data...</div>
</div>

<div class="card">
<div class="label">AI TRADING SIGNAL</div>
<div class="signal" id="signal">WAIT</div>
<div class="status" id="signalReason">Waiting for analysis...</div>
</div>

<div class="card">
<div class="label">TECHNICAL INDICATORS</div>

<div class="row">
<span>RSI (14)</span>
<span class="value" id="rsi">--</span>
</div>

<div class="row">
<span>EMA 20</span>
<span class="value" id="ema20">--</span>
</div>

<div class="row">
<span>EMA 50</span>
<span class="value" id="ema50">--</span>
</div>

<div class="row">
<span>Last Update</span>
<span class="value" id="lastUpdate">--</span>
</div>
</div>

<div class="card">
<div class="label">VOICE ALERT</div>
<button onclick="enableVoice()">ENABLE VOICE ALERT</button>
<div class="status" id="voiceStatus">Voice alert is OFF</div>
</div>

<div class="card">
<button onclick="getGoldData()">REFRESH GOLD DATA</button>
<div class="status" id="connectionStatus">Connecting...</div>
</div>

<div class="footer">
GOLD AI AGENT | Analysis Tool Only
</div>

</div>

<script>

let voiceEnabled = false;

function calculateEMA(data, period) {
  let multiplier = 2 / (period + 1);
  let ema = data[0];

  for (let i = 1; i < data.length; i++) {
    ema = (data[i] * multiplier) + (ema * (1 - multiplier));
  }

  return ema;
}

function calculateRSI(data, period = 14) {
  if (data.length <= period) return null;

  let gains = 0;
  let losses = 0;

  for (let i = 1; i <= period; i++) {
    let change = data[i] - data[i - 1];

    if (change > 0) {
      gains += change;
    } else {
      losses += Math.abs(change);
    }
  }

  let avgGain = gains / period;
  let avgLoss = losses / period;

  for (let i = period + 1; i < data.length; i++) {
    let change = data[i] - data[i - 1];

    let gain = change > 0 ? change : 0;
    let loss = change < 0 ? Math.abs(change) : 0;

    avgGain = ((avgGain * (period - 1)) + gain) / period;
    avgLoss = ((avgLoss * (period - 1)) + loss) / period;
  }

  if (avgLoss === 0) return 100;

  let rs = avgGain / avgLoss;

  return 100 - (100 / (1 + rs));
}

function speak(message) {
  if (!voiceEnabled) return;

  let speech = new SpeechSynthesisUtterance(message);
  speech.lang = "en-US";

  speechSynthesis.speak(speech);
}

function enableVoice() {
  voiceEnabled = true;

  document.getElementById("voiceStatus").innerText =
    "Voice alert is ON";

  speak("Gold AI agent voice alert enabled");
}

async function getGoldData() {
  let connection = document.getElementById("connectionStatus");

  connection.innerText = "Loading gold data...";

  try {
    let url =
      "https://query1.finance.yahoo.com/v8/finance/chart/GC%3DF?range=5d&interval=5m";

    let response = await fetch(url);

    if (!response.ok) {
      throw new Error("Data unavailable");
    }

    let result = await response.json();

    let chart = result.chart.result[0];
    let prices = chart.indicators.quote[0].close;

    prices = prices.filter(
      price => price !== null && Number.isFinite(price)
    );

    if (prices.length < 50) {
      throw new Error("Not enough price data");
    }

    let price = prices[prices.length - 1];

    let ema20 = calculateEMA(prices.slice(-100), 20);
    let ema50 = calculateEMA(prices.slice(-150), 50);
    let rsi = calculateRSI(prices, 14);

    if (rsi === null) {
      throw new Error("RSI unavailable");
    }

    document.getElementById("goldPrice").innerText =
      "$" + price.toFixed(2);

    document.getElementById("ema20").innerText =
      ema20.toFixed(2);

    document.getElementById("ema50").innerText =
      ema50.toFixed(2);

    document.getElementById("rsi").innerText =
      rsi.toFixed(2);

    document.getElementById("lastUpdate").innerText =
      new Date().toLocaleTimeString();

    let signal = "WAIT";
    let reason = "No clear trend";

    if (price > ema20 && ema20 > ema50 && rsi > 50) {
      signal = "BUY";
      reason = "Bullish trend detected";
    } else if (price < ema20 && ema20 < ema50 && rsi < 50) {
      signal = "SELL";
      reason = "Bearish trend detected";
    }

    document.getElementById("signal").innerText = signal;

    document.getElementById("signalReason").innerText =
      reason;

    speak("Gold signal " + signal);

    connection.innerText = "Data updated successfully";

  } catch (error) {

    document.getElementById("goldPrice").innerText =
      "DATA UNAVAILABLE";

    document.getElementById("signal").innerText =
      "WAIT";

    document.getElementById("signalReason").innerText =
      "Live data unavailable. No signal.";

    document.getElementById("rsi").innerText = "--";
    document.getElementById("ema20").innerText = "--";
    document.getElementById("ema50").innerText = "--";

    connection.innerText =
      "Connection failed. Please try again.";
  }
}

getGoldData();

setInterval(getGoldData, 60000);

</script>

</body>
</html>
