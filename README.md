<!DOCTYPE html>
<html>
<head>
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>GOLD AI AGENT</title>
<style>
body{background:#080d18;color:white;font-family:Arial;padding:15px}
.card{background:#151e30;padding:20px;margin:12px 0;border-radius:15px;text-align:center}
h1{color:gold}
.price{font-size:32px;color:gold}
.signal{font-size:35px;font-weight:bold}
button{width:100%;padding:15px;margin-top:10px;background:gold;border:0;border-radius:8px;font-weight:bold}
.grid{display:grid;grid-template-columns:1fr 1fr;gap:10px}
.box{background:#263449;padding:15px;border-radius:10px;text-align:center}
</style>
</head>
<body>

<h1 align="center">GOLD AI AGENT</h1>
<p align="center">Gold Market Analysis Dashboard</p>

<div class="card">
Gold Price
<div class="price" id="price">Loading...</div>
<div id="status">Connecting...</div>
</div>

<div class="card">
TRADING SIGNAL
<div class="signal" id="signal">WAIT</div>
<div id="reason">Waiting for data</div>
</div>

<div class="grid">
<div class="box">RSI 14<div id="rsi">--</div></div>
<div class="box">EMA 20<div id="ema20">--</div></div>
<div class="box">EMA 50<div id="ema50">--</div></div>
<div class="box">DATA POINTS<div id="points">--</div></div>
</div>

<div class="card">
<button onclick="refresh()">REFRESH GOLD</button>
<button onclick="voice()">ENABLE VOICE</button>
<div id="voiceStatus">Voice disabled</div>
</div>

<script>
let old="WAIT";
let sound=false;

function ema(a,n){
let k=2/(n+1),v=a[0];
for(let i=1;i<a.length;i++){
v=a[i]*k+v*(1-k);
}
return v;
}

function rsi(a){
let g=0,l=0;
for(let i=a.length-14;i<a.length;i++){
let d=a[i]-a[i-1];
if(d>0)g+=d;
else l-=d;
}
if(l===0)return 100;
return 100-100/(1+g/l);
}

function say(t){
if(sound){
let u=new SpeechSynthesisUtterance(t);
speechSynthesis.speak(u);
}
}

function voice(){
sound=true;
document.getElementById("voiceStatus").innerText="Voice enabled";
say("Gold voice alert enabled");
}

async function refresh(){
document.getElementById("status").innerText="Loading...";
try{
let url="https://query1.finance.yahoo.com/v8/finance/chart/GC%3DF?range=5d&interval=5m";
let res=await fetch(url);
if(!res.ok)throw Error("Data unavailable");
let j=await res.json();
let r=j.chart.result[0];
let a=r.indicators.quote[0].close.filter(x=>x!==null);

if(a.length<50)throw Error("Not enough data");

let p=a[a.length-1];
let e1=ema(a,20);
let e2=ema(a,50);
let rv=rsi(a);

document.getElementById("price").innerText="$"+p.toFixed(2);
document.getElementById("rsi").innerText=rv.toFixed(2);
document.getElementById("ema20").innerText=e1.toFixed(2);
document.getElementById("ema50").innerText=e2.toFixed(2);
document.getElementById("points").innerText=a.length;
document.getElementById("status").innerText="Yahoo Finance data received";

let s="WAIT";
let reason="No clear trend";

if(p>e1&&e1>e2&&rv>50){
s="BUY";
reason="Bullish trend";
}
else if(p<e1&&e1<e2&&rv<50){
s="SELL";
reason="Bearish trend";
}

document.getElementById("signal").innerText=s;
document.getElementById("reason").innerText=reason;

if(s!==old&&(s==="BUY"||s==="SELL"))say("Gold "+s+" signal");
old=s;

}catch(e){
document.getElementById("status").innerText=e.message;
document.getElementById("price").innerText="--";
document.getElementById("signal").innerText="WAIT";
document.getElementById("reason").innerText="No valid data";
}
}

refresh();
setInterval(refresh,60000);
</script>
</body>
</html>
