<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>GOLD AI AGENT V5</title>
<style>
*{box-sizing:border-box}
body{margin:0;background:#080d18;color:white;font-family:Arial;padding:15px}
.container{max-width:750px;margin:auto}
header{text-align:center;padding:15px}
h1{color:#f5c542}
.subtitle,.status{color:#9ca3af}
.card{background:#151e30;border:1px solid #29364c;border-radius:15px;padding:20px;margin:14px 0;text-align:center}
.price{font-size:34px;color:#f5c542;font-weight:bold}
.signal{font-size:35px;font-weight:bold;margin:12px}
.buy{color:#22c55e}
.sell{color:#ef4444}
.wait{color:#facc15}
.grid{display:grid;grid-template-columns:1fr 1fr;gap:12px}
.box{background:#202c40;padding:17px;border-radius:12px}
.value{font-size:21px;font-weight:bold;margin-top:8px}
button{width:100%;padding:15px;border:0;border-radius:10px;background:#eabf36;color:#111827;font-size:17px;font-weight:bold;margin-top:12px}
.note{font-size:12px;color:#9ca3af;line-height:1.6}
</style>
</head>
<body>
<div class="container">
<header>
<h1>GOLD AI AGENT V5</h1>
<div class="subtitle">Gold Market Analysis Dashboard</div>
</header>

<div class="card">
<div>GOLD PRICE (USD / OUNCE)</div>
<div class="price" id="price">Loading...</div>
<div id="market">Connecting...</div>
<div class="status" id="updated">Waiting for data</div>
</div>

<div class="card">
<div>TRADING SIGNAL</div>
<div class="signal wait" id="signal">WAIT</div>
<div id="reason">Collecting data...</div>
</div>

<div class="grid">
<div class="box">RSI (14)<div class="value" id="rsi">--</div></div>
<div class="box">EMA 20<div class="value" id="ema20">--</div></div>
<div class="box">EMA 50<div class="value" id="ema50">--</div></div>
<div class="box">DATA POINTS<div class="value" id="points">--</div></div>
</div>

<div class="card">
<div>DATA SOURCE</div>
<div>Yahoo Finance GC=F</div>
<div class="status" id="freshness">Not connected</div>
<button onclick="refreshData()">REFRESH GOLD DATA</button>
<button onclick="enableVoice()">ENABLE VOICE ALERT</button>
<div class="status" id="voiceStatus">Voice alert not enabled</div>
</div>

<div class="card">
<div>IMPORTANT</div>
<p class="note">
Educational technical analysis only. Yahoo Gold Futures data may differ from MT5 XAUUSD. Signals are not guaranteed. Verify prices with your broker. No automatic trading.
</p>
</div>
</div>

<script>
let lastSignal="WAIT";
let voiceEnabled=false;

function ema(values,period){
let k=2/(period+1);
let result=values[0];
for(let i=1;i<values.length;i++){
result=values[i]*k+result*(1-k);
}
return result;
}

function calculateRSI(values){
let gains=0,losses=0;
let start=Math.max(1,values.length-14);
for(let i=start;i<values.length;i++){
let diff=values[i]-values[i-1];
if(diff>0)gains+=diff;
else losses-=diff;
}
let count=values.length-start;
if(count<=0)return 50;
let avgGain=gains/count;
let avgLoss=losses/count;
if(avgLoss===0)return 100;
return 100-(100/(1+avgGain/avgLoss));
}

function speak(message){
if(!voiceEnabled)return;
if(!("speechSynthesis" in window))return;
speechSynthesis.cancel();
let msg=new SpeechSynthesisUtterance(message);
msg.lang="en-US";
speechSynthesis.speak(msg);
}

function setSignal(value,reason){
let el=document.getElementById("signal");
el.textContent=value;
el.className="signal "+value.toLowerCase();
document.getElementById("reason").textContent=reason;
if(value!==lastSignal&&(value==="BUY"||value==="SELL")){
speak("Gold "+value+" signal");
}
lastSignal=value;
}

async function refreshData(){
document.getElementById("market").textContent="Fetching data...";
document.getElementById("freshness").textContent="Updating...";
try{
let url="https://query1.finance.yahoo.com/v8/finance/chart/GC%3DF?range=5d&interval=5m";
let response=await fetch(url);
if(!response.ok)throw new Error("Gold data unavailable");
let data=await response.json();
let result=data.chart.result[0];
if(!result)throw new Error("No market data");
let values=result.indicators.quote[0].close.filter(x=>x!==null).map(Number);
if(values.length<50)throw new Error("Not enough data");
let price=values[values.length-1];
let e20=ema(values,20);
let e50=ema(values,50);
let rsiValue=calculateRSI(values);
document.getElementById("price").textContent="$"+price.toFixed(2);
document.getElementById("rsi").textContent=rsiValue.toFixed(2);
document.getElementById("ema20").textContent=e20.toFixed(2);
document.getElementById("ema50").textContent=e50.toFixed(2);
document.getElementById("points").textContent=values.length;
let timestamp=result.timestamp[result.timestamp.length-1]*1000;
document.getElementById("updated").textContent="Last candle: "+new Date(timestamp).toLocaleString();
document.getElementById("market").textContent="DATA RECEIVED";
document.getElementById("freshness").textContent="Yahoo Finance GC=F";
let signal="WAIT";
let reason="No clear trend. Wait for confirmation.";
if(price>e20&&e20>
