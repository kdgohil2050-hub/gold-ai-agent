<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>GOLD AI AGENT</title>

<style>
*{box-sizing:border-box}
body{
background:#080d18;
color:white;
font-family:Arial,sans-serif;
padding:15px;
margin:0;
}
h1{
color:gold;
text-align:center;
}
.subtitle{
text-align:center;
color:#aaa;
}
.card{
background:#151e30;
padding:20px;
margin:15px 0;
border-radius:15px;
text-align:center;
}
.price{
font-size:34px;
color:gold;
font-weight:bold;
margin:12px;
}
.signal{
font-size:36px;
font-weight:bold;
}
.grid{
display:grid;
grid-template-columns:1fr 1fr;
gap:12px;
}
.box{
background:#263449;
padding:18px 8px;
border-radius:12px;
text-align:center;
}
.value{
font-size:21px;
color:gold;
margin-top:10px;
}
button{
width:100%;
padding:15px;
margin-top:10px;
background:gold;
border:0;
border-radius:9px;
font-weight:bold;
font-size:15px;
}
small{
color:#aaa;
}
</style>
</head>

<body>

<h1>GOLD AI AGENT</h1>
<p class="subtitle">Smart Gold Market Analysis</p>

<div class="card">
Gold Futures Price
<div class="price" id="price">--</div>
<div id="status">Connecting...</div>
</div>

<div class="card">
TRADING SIGNAL
<div class="signal" id="signal">WAIT</div>
<div id="reason">Waiting for market data</div>
</div>

<div class="grid">
<div class="box">
RSI 14
<div class="value" id="rsi">--</div>
</div>

<div class="box">
EMA 20
<div class="value" id="ema20">--</div>
</div>

<div class="box">
EMA 50
<div class="value" id="ema50">--</div>
</div>

<div class="box">
DATA POINTS
<div class="value" id="points">--</div>
</div>
</div>

<div class="card">
<button onclick="refresh()">REFRESH GOLD</button>
<button onclick="voice()">ENABLE VOICE ALERT</button>
<div id="voiceStatus">Voice Disabled</div>
</div>

<p class="subtitle">
Data Source: Yahoo Finance GC=F
</p>

<p class="subtitle">
<small>Educational indicator tool. Not financial advice.</small>
</p>

<script>

let oldSignal="WAIT";
let sound=false;

function ema(data,period){
let k=2/(period+1);
let value=data[0];

for(let i=1;i<data.length;i++){
value=data[i]*k+value*(1-k);
}

return value;
}

function rsi(data){
let gains=0;
let losses=0;

for(let i=data.length-14;i<data.length;i++){
let change=data[i]-data[i-1];

if(change>0){
gains+=change;
}else{
losses-=change;
}
}

if(losses===0)return 100;

let rs=gains/losses;

return 100-(100/(1+rs));
}

function say(message){
if(sound){
let speech=new SpeechSynthesisUtterance(message);
speechSynthesis.speak(speech);
}
}

function voice(){
sound=true;

document.getElementById("voiceStatus").innerText=
"Voice Enabled";

say("Gold voice alert enabled");
}

async function refresh(){

let status=document.getElementById("status");

status.innerText="Loading market data...";

try{

let url=
"https://query1.finance.yahoo.com/v8/finance/chart/GC%3DF?range=5d&interval=5m";

let response=await fetch(url);

if(!response.ok){
throw new Error("Data unavailable");
}

let json=await response.json();

let result=json.chart.result[0];

let prices=result.indicators.quote[0].close;

let data=prices.filter(
value=>value!==null&&Number.isFinite(value)
);

if(data.length<50){
throw new Error("Insufficient data");
}

let price=data[data.length-1];

let ema20=ema(data,20);
let ema50=ema(data,50);
let rsiValue=rsi(data);

document.getElementById("price").innerText=
"$"+price.toFixed(2);

document.getElementById("ema20").innerText=
ema20.toFixed(2);

document.getElementById("ema50").innerText=
ema50.toFixed(2);

document.getElementById("rsi").innerText=
rsiValue.toFixed(2);

document.getElementById("points").innerText=
data.length;

let signal="WAIT";
let reason="No clear trend";

if(price>ema20&&ema20>ema50&&rsiValue>50){

signal="BUY";
reason="Bullish Trend";

}else if(price<ema20&&ema20<ema50&&rsiValue<50){

signal="SELL";
reason="Bearish Trend";

}

document.getElementById("signal").innerText=
signal;

document.getElementById("reason").innerText=
reason;

status.innerText="Data Updated Successfully";

if(signal!==oldSignal&&
(signal==="BUY"||signal==="SELL")){

say("Gold "+signal+" signal");

}

oldSignal=signal;

}catch(error){

status.innerText=error.message;

document.getElementById("price").innerText="--";
document.getElementById("rsi").innerText="--";
document.getElementById("ema20").innerText="--";
document.getElementById("ema50").innerText="--";
document.getElementById("points").innerText="--";

document.getElementById("signal").innerText="WAIT";

document.getElementById("reason").innerText=
"No valid market data";

oldSignal="WAIT";

}

}

refresh();

setInterval(refresh,60000);

</script>

</body>
</html>
