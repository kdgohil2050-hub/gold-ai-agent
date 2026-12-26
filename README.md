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

function voice(){
sound=true;
document.getElementById("voiceStatus").innerText="Voice enabled";
let u=new SpeechSynthesisUtterance("Gold voice alert enabled");
speechSynthesis.speak(u);
}

function say(t){
if(sound){
speechSynthesis.speak(new SpeechSynthesisUtterance(t));
}
}

async function refresh(){
let status=document.getElementById("status");
status.innerText="Loading...";
try{
let url="https://query1.finance.yahoo.com/v8/finance/chart/GC%3DF?range=5d&interval=5m";
let res=await fetch(url);
if(!res.ok)throw Error("Data unavailable");
let j=await res.json();
let a=j.chart.result[0].indicators.quote[0].close.filter(x=>x!==null);
if(a.length<50)throw Error("Not enough data");

let p=a[a.length-1];
let e1=ema(a,20);
let e2=ema(a,50);
let rv=rsi(a);

document.getElementById("price").innerText="$"+p.toFixed(2);
document.getElementById("rsi").innerText=rv.toFixed(2);
document.getElementById("ema20").innerText=e1.toFixed(2);
document.getElementById("ema50").innerText=e2.toFixed(2);

let s="WAIT";
let reason="No clear trend";

if(p>e1&&e1>e2&&rv>50){
s="BUY";
reason="Bullish trend";
}else if(p<e1&&e1<e2&&rv<50){
s="SELL";
reason="Bearish trend";
}

document.getElementById("signal").innerText=s;
document.getElementById("reason").innerText=reason;
status.innerText="Data received";

if(s!==old&&(s==="BUY"||s==="SELL"))say("Gold "+s);
old=s;

}catch(e){
status.innerText=e.message;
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
