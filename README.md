# gold-ai-agent
GOLD AI AGENT – AI-powered Gold Market Analysis Dashboard with RSI, EMA indicators, BUY/SELL signals and voice alerts.
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>GOLD AI AGENT V5</title>

<style>
*{box-sizing:border-box}
body{
 margin:0;background:#080d18;color:white;
 font-family:Arial,sans-serif;padding:15px
}
.container{max-width:750px;margin:auto}
header{text-align:center;padding:15px}
h1{color:#f5c542;margin-bottom:5px}
.subtitle{color:#9ca3af}
.card{
 background:#151e30;border:1px solid #29364c;
 border-radius:15px;padding:20px;margin:14px 0;
 text-align:center
}
.price{font-size:34px;color:#f5c542;font-weight:bold}
.signal{font-size:35px;font-weight:bold;margin:12px}
.buy{color:#22c55e}
.sell{color:#ef4444}
.wait{color:#facc15}
.grid{
 display:grid;grid-template-columns:1fr 1fr;gap:12px
}
.box{
 background:#202c40;padding:17px;border-radius:12px
}
.value{font-size:21px;font-weight:bold;margin-top:8px}
button{
 width:100%;padding:15px;border:0;border-radius:10px;
 background:#eabf36;color:#111827;font-size:17px;
 font-weight:bold;margin-top:12px
}
.status{color:#9ca3af;font-size:13px}
.note{font-size:12px;color:#9ca3af;line-height:1.6}
</style>
</head>

<body>
<div class="container">

<header>
<h1>🟡 GOLD AI AGENT V5</h1>
<div class="subtitle">Gold Market Analysis Dashboard</div>
</header>

<div class="card">
<div>GOLD SPOT PRICE (USD / OUNCE)</div>
<div class="price" id="price">Loading...</div>
<div id="market">Connecting to market...</div>
<div class="status" id="updated">Waiting for data</div>
</div>

<div class="card">
<div>TRADING SIGNAL</div>
<div class="signal wait" id="signal">WAIT</div>
<div id="reason">Collecting market data...</div>
</div>

<div class="grid">
<div class="box">
<div>RSI (14)</div>
<div class="value" id="rsi">--</div>
</div>

<div class="box">
<div>EMA 20</div>
<div class="value" id="ema20">--</div>
</div>

<div class="box">
<div>EMA 50</div>
<div class="value" id="ema50">--</div>
</div>

<div class="box">
<div>DATA POINTS</div>
<div class="value" id="points">--</div>
</div>
</div>

<div class="card">
<div>DATA SOURCE</div>
<div id="source">XAUS Gold Spot API</div>
<div class="status" id="freshness">Checking freshness...</div>
<button onclick="refreshData()">REFRESH GOLD DATA</button>
<button onclick="enableVoice()">ENABLE VOICE ALERT</button>
<div class="status" id="voiceStatus">Voice alert not enabled</div>
</div>

<div class="card">
<div>⚠️ IMPORTANT</div>
<p class="note">
This dashboard provides technical analysis for educational purposes.
Gold Spot price is not necessarily identical to MT5 XAUUSD.
Signals are not guaranteed trading advice.
Always verify prices and indicators on your broker chart.
No automatic trading is enabled.
</p>
</div>

</div>

<script>
const API = "https://xaus.com/api/v1";
let lastSignal = "WAIT";
let voiceEnabled = false;

function ema(values, period){
 let k = 2/(period+1);
 let result = values[0];

 for(let i=1;i<values.length;i++){
  result = values[i]*k + result*(1-k);
 }
 return result;
}

function calculateRSI(values){
 let gains=0, losses=0;
 let start=Math.max(1,values.length-14);

 for(let i=start;i<values.length;i++){
  let diff=values[i]-values[i-1];
  if(diff>0) gains+=diff;
  else losses-=diff;
 }

 let count=values.length-start;
 if(count<=0)return 50;

 let avgGain=gains/count;
 let avgLoss=losses/count;

 if(avgLoss===0)return 100;

 return 100-(100/(1+avgGain/avgLoss));
}

function speak(text){
 if(!voiceEnabled || !("speechSynthesis" in window))return;
 speechSynthesis.cancel();
 let msg=new SpeechSynthesisUtterance(text);
 msg.lang="en-US";
 speechSynthesis.speak(msg);
}

function setSignal(value,reason){
 const el=document.getElementById("signal");
 el.textContent=value;
 el.className="signal "+value.toLowerCase();
 document.getElementById("reason").textContent=reason;

 if(value!==lastSignal && (value==="BUY"||value==="SELL")){
  speak("Gold "+value+" signal");
 }
 lastSignal=value;
}

async function refreshData(){
 document.getElementById("market").textContent="Fetching gold data...";
 document.getElementById("freshness").textContent="Updating...";

 try{
  const responses=await Promise.all([
   fetch(API+"/spot?compact=1"),
   fetch(API+"/intraday?symbol=xau&hours=48")
  ]);

  if(!responses[0].ok || !responses[1].ok){
   throw new Error("Market data unavailable");
  }

  const spot=await responses[0].json();
  const history=await responses[1].json();

  if(!spot.spot_usd_oz || !history.points || history.points.length<50){
   throw new Error("Not enough market data");
  }

  if(spot.data_state && spot.data_state.status!=="fresh"){
   throw new Error("Gold price is stale or unavailable");
  }

  const price=Number(spot.spot_usd_oz);
  const values=history.points.map(x=>Number(x.p)).filter(x=>Number.isFinite(x));

  if(values.length<50)throw new Error("Insufficient history");

  const e20=ema(values,20);
  const e50=ema(values,50);
  const rsiValue=calculateRSI(values);

  document.getElementById("price").textContent="$"+price.toFixed(2);
  document.getElementById("rsi").textContent=rsiValue.toFixed(2);
  document.getElementById("ema20").textContent=e20.toFixed(2);
  document.getElementById("ema50").textContent=e50.toFixed(2);
  document.getElementById("points").textContent=values.length;

  document.getElementById("updated").textContent=
   "Quote: "+new Date(spot.price_as_of).toLocaleString();

  document.getElementById("market").textContent=
   "SPOT DATA CONNECTED";

  document.getElementById("freshness").textContent=
   "Data status: "+spot.data_state.status+
   " | Age: "+spot.data_state.age_seconds+" seconds";

  let signal="WAIT";
  let reason="No clear trend. Wait for confirmation.";

  if(price>e20 && e20>e50 && rsiValue>50){
   signal="BUY";
   reason="Bullish trend: Price > EMA20 > EMA50 and RSI above 50.";
  }
  else if(price<e20 && e20<e50 && rsiValue<50){
   signal="SELL";
   reason="Bearish trend: Price < EMA20 < EMA50 and RSI below 50.";
  }

  setSignal(signal,reason);

 }catch(error){
  document.getElementById("market").textContent="DATA UNAVAILABLE";
  document.getElementById("freshness").textContent=error.message;
  document.getElementById("price").textContent="--";
  document.getElementById("rsi").textContent="--";
  document.getElementById("ema20").textContent="--";
  document.getElementById("ema50").textContent="--";
  document.getElementById("points").textContent="--";
  setSignal("WAIT","Market data unavailable. No trading signal.");
 }
}

function enableVoice(){
 if(!("speechSynthesis" in window)){
  document.getElementById("voiceStatus").textContent="Voice not supported";
  return;
 }
 voiceEnabled=true;
 document.getElementById("voiceStatus").textContent="Voice alert enabled";
 speak("Gold AI Agent voice alert enabled");
}

refreshData();
setInterval(refreshData,60000);
</script>
</body>
</html>
