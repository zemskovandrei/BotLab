"""Демо-боты для всех ниш: site/demo/index.html. Импортируется из build.py (make_demo)."""
import json
from demo_data import UI, N

ICON = {
 "salon": '<circle cx="6" cy="6" r="3"/><circle cx="6" cy="18" r="3"/><path d="M20 4 8.1 15.9M14.5 14.5 20 20M8.1 8.1 12 12"/>',
 "dent": '<path d="M12 5.5c-1.5-1.3-3.5-2-5-1-2 1.3-1.7 4.5-1 7 .6 2.2 1 6.5 2.5 6.5s1.5-4 3.5-4 2 4 3.5 4 1.9-4.3 2.5-6.5c.7-2.5 1-5.7-1-7-1.5-1-3.5-.3-5 1z"/>',
 "tour": '<path d="m8 3 4 8 5-5 5 15H2L8 3z"/>',
 "apt": '<path d="M2 20v-8a2 2 0 0 1 2-2h16a2 2 0 0 1 2 2v8M2 16h20M6 10V6a2 2 0 0 1 2-2h8a2 2 0 0 1 2 2v4"/>',
 "estate": '<path d="M3 10.5 12 3l9 7.5"/><path d="M5 9v12h14V9"/><path d="M10 21v-6h4v6"/>',
 "food": '<path d="M3 2v7c0 1.1.9 2 2 2h4a2 2 0 0 0 2-2V2M7 2v20M21 15V2a5 5 0 0 0-5 5v6c0 1.1.9 2 2 2h3zm0 0v7"/>',
 "repair": '<path d="M14.7 6.3a1 1 0 0 0 0 1.4l1.6 1.6a1 1 0 0 0 1.4 0l3.8-3.8a6 6 0 0 1-7.9 7.9l-6.9 6.9a2.1 2.1 0 0 1-3-3l6.9-6.9a6 6 0 0 1 7.9-7.9l-3.8 3.8z"/>',
 "shop": '<path d="M6 2 3 6v14a2 2 0 0 0 2 2h14a2 2 0 0 0 2-2V6l-3-4z"/><path d="M3 6h18M16 10a4 4 0 0 1-8 0"/>',
}

CSS = """
:root{--bg:#f5f8ff;--card:#fff;--ink:#12162a;--mute:#5d6680;--line:#e3e8f3;--soft:#f1f4ff;--a:#3d5afe;--grad:linear-gradient(95deg,#4a5cff,#2f8bff 55%,#22c3f3);--u:#fff;--bo:#eef0ff}
html.dark{--bg:#0d1120;--card:rgba(255,255,255,.055);--ink:#eef1ff;--mute:#a9b1cc;--line:rgba(255,255,255,.12);--soft:rgba(255,255,255,.05);--a:#8fa0ff;--u:#1d2340;--bo:#232b52}
*{box-sizing:border-box;min-width:0}
body{margin:0;font:16px/1.55 Inter,"Noto Sans Georgian",system-ui,sans-serif;color:var(--ink);background:var(--bg);min-height:100vh}
html.dark body{background:radial-gradient(800px 600px at 85% -5%,rgba(61,90,254,.32),transparent 60%),radial-gradient(700px 600px at -10% 60%,rgba(34,195,243,.12),transparent 60%),#0d1120;background-attachment:fixed}
a{color:var(--a)}
.w{max-width:1240px;margin:0 auto;padding:0 20px}
header{display:flex;justify-content:space-between;align-items:center;gap:12px;padding:18px 0;flex-wrap:wrap}
.logo{display:flex;align-items:center;gap:10px;font:800 22px Manrope,"Noto Sans Georgian",sans-serif;color:var(--ink);text-decoration:none}
.logo svg{width:40px;height:40px}
.hr{display:flex;align-items:center;gap:14px;flex-wrap:wrap}
.lg{display:flex;gap:4px}.lg button{font:inherit;font-size:13px;font-weight:700;background:none;border:1px solid var(--line);color:var(--ink);border-radius:999px;padding:6px 11px;cursor:pointer}
.lg button.on{background:var(--grad);color:#fff;border-color:transparent}
.btn{display:inline-flex;align-items:center;min-height:46px;padding:0 22px;border-radius:999px;color:#fff;background:var(--grad);font-weight:700;font-size:14px;text-transform:uppercase;letter-spacing:.03em;text-decoration:none;box-shadow:0 12px 28px -12px rgba(61,90,254,.7)}
h1{font:600 clamp(30px,4vw,48px)/1.1 Manrope,"Noto Sans Georgian",sans-serif;letter-spacing:-.02em;margin:18px 0 10px}
.sub{color:var(--mute);margin:0 0 22px;max-width:680px;font-size:17px}
.tabs{display:flex;gap:10px;overflow-x:auto;padding:4px 2px 14px;scrollbar-width:thin}
.tab{display:flex;align-items:center;gap:8px;white-space:nowrap;font:inherit;font-weight:600;font-size:15px;color:var(--ink);background:var(--card);border:1px solid var(--line);border-radius:999px;padding:10px 16px;cursor:pointer;transition:border-color .2s,transform .2s}
.tab:hover{transform:translateY(-1px);border-color:var(--a)}
.tab[aria-pressed=true]{background:var(--grad);color:#fff;border-color:transparent}
.tab{flex:none}.tab svg{width:18px;height:18px;flex:none}
.grid{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:22px;align-items:start;padding-bottom:50px}
.chat{background:var(--card);border:1px solid var(--line);border-radius:28px;overflow:hidden;display:flex;flex-direction:column;height:640px;box-shadow:0 30px 70px -40px rgba(18,22,42,.5);backdrop-filter:blur(14px)}
.ch{display:flex;align-items:center;gap:12px;padding:14px 18px;background:var(--grad);color:#fff}
.av{width:42px;height:42px;border-radius:50%;background:rgba(255,255,255,.2);display:grid;place-items:center}
.av svg{width:22px;height:22px}
.ch b{display:block}.ch span{font-size:13px;opacity:.85}
.ch button{margin-left:auto;font:inherit;font-size:13px;color:#fff;background:rgba(255,255,255,.18);border:0;border-radius:999px;padding:7px 12px;cursor:pointer}
.msgs{flex:1;overflow-y:auto;padding:18px;display:flex;flex-direction:column;gap:8px}
.m{max-width:84%;padding:10px 14px;border-radius:18px;white-space:pre-line;animation:pop .3s ease-out}
.m.b{align-self:flex-start;background:var(--bo);border-bottom-left-radius:5px}
.m.u{align-self:flex-end;background:var(--grad);color:#fff;border-bottom-right-radius:5px}
.typing{align-self:flex-start;background:var(--bo);border-radius:16px;padding:12px 14px;display:flex;gap:4px}
.typing i{width:7px;height:7px;border-radius:50%;background:var(--a);animation:dot 1s infinite}.typing i:nth-child(2){animation-delay:.15s}.typing i:nth-child(3){animation-delay:.3s}
.qr{display:flex;flex-wrap:wrap;gap:8px;padding:0 18px 12px}
.qb{font:inherit;font-size:14px;font-weight:600;color:var(--a);background:transparent;border:1.5px solid var(--a);border-radius:999px;padding:8px 14px;cursor:pointer;transition:background .2s,color .2s}
.qb:hover{background:var(--a);color:#fff}
form{display:flex;gap:8px;padding:12px 14px;border-top:1px solid var(--line)}
input{flex:1;font:inherit;padding:12px 16px;border-radius:999px;border:1px solid var(--line);background:var(--soft);color:var(--ink)}
input:focus{outline:2px solid var(--a)}
form button{font:inherit;font-weight:700;border:0;border-radius:999px;padding:0 18px;color:#fff;background:var(--grad);cursor:pointer}
.panel{background:var(--card);border:1px solid var(--line);border-radius:28px;padding:22px;min-height:640px;backdrop-filter:blur(14px)}
.panel h2{margin:0;font:700 22px Manrope,"Noto Sans Georgian",sans-serif}
.panel p.ps{margin:4px 0 16px;color:var(--mute);font-size:14px}
.kpi{display:inline-flex;gap:8px;align-items:center;background:var(--soft);border:1px solid var(--line);border-radius:999px;padding:6px 14px;font-weight:700;margin-bottom:14px}
.kpi b{color:var(--a)}
.empty{color:var(--mute);border:1.5px dashed var(--line);border-radius:18px;padding:30px;text-align:center}
.card{border:1px solid var(--line);border-left:4px solid #22c3f3;background:var(--soft);border-radius:16px;padding:14px 16px;margin-bottom:12px;animation:pop .35s ease-out}
.card.q{border-left-color:#ff6f59}
.card header{padding:0;margin-bottom:6px;font-weight:700}
.card header small{color:var(--mute);font-weight:500}
.card dl{display:grid;grid-template-columns:auto 1fr;gap:3px 12px;margin:0;font-size:14px}
.card dt{color:var(--mute)}.card dd{margin:0}
@keyframes pop{from{opacity:0;transform:translateY(8px)}to{opacity:1;transform:none}}
@keyframes dot{50%{transform:translateY(-3px);opacity:.4}}
@media(max-width:860px){.grid{grid-template-columns:1fr}.panel{min-height:0}.chat{height:560px}}
@media(prefers-reduced-motion:reduce){*{animation:none!important}}
"""

JS = r"""
var U=__UI__,NI=__N__,ICON=__ICON__,ORDER=Object.keys(NI);
var qs=new URLSearchParams(location.search),ref=document.referrer||'',L=qs.get('l');
if(!U[L]){try{L=localStorage.getItem('lang')}catch(e){}}
if(!U[L])L=/\/ru\//.test(ref)?'ru':/\/en\//.test(ref)?'en':'ka';
var NK=NI[qs.get('n')]?qs.get('n'):'salon',S={},wait=null,leads=0,busy=false,queue=[];
var $=function(i){return document.getElementById(i)};
function esc(s){return String(s).replace(/[&<>"']/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]})}
function T(){return U[L]} function D(){return NI[NK][L]}
function scroll(){var m=$('msgs');m.scrollTop=m.scrollHeight}
function add(c,t){var d=document.createElement('div');d.className='m '+c;d.textContent=t;$('msgs').appendChild(d);scroll()}
function bot(t,btns){setQ([]);var ty=document.createElement('div');ty.className='typing';ty.innerHTML='<i></i><i></i><i></i>';$('msgs').appendChild(ty);scroll();
 setTimeout(function(){ty.remove();add('b',t);setQ(btns||[])},matchMedia('(prefers-reduced-motion: reduce)').matches?50:650)}
function setQ(btns){var q=$('qr');q.innerHTML='';btns.forEach(function(b){var e=document.createElement('button');e.type='button';e.className='qb';e.textContent=b[0];e.onclick=function(){add('u',b[0]);b[1]()};q.appendChild(e)});scroll()}
function menu(){var d=D(),t=T();return [[d.btn,flow],[t.prices,info],[t.faq,faq],[t.ask,ask]]}
function home(){wait=null;bot(T().help,menu())}
function start(){$('msgs').innerHTML='';S={};wait=null;var d=D();$('biz').textContent=d.biz;$('bico').innerHTML=svg(NK);bot(d.greet,menu())}
function info(){bot(D().info,[[D().btn,flow],[T().menu,home]])}
function faq(){bot(T().pickq,D().faq.map(function(f){return[f[0],function(){bot(f[1],[[D().btn,flow],[T().faq,faq],[T().menu,home]])}]}).concat([[T().menu,home]]))}
function ask(){wait='q';bot(T().askq,[[T().menu,home]])}
function flow(){S={a:[]};wait=null;step(0)}
function step(i){var st=D().steps;if(i>=st.length)return after();
 bot(st[i][0],st[i][1].map(function(o){return[o,function(){S.a[i]=o;step(i+1)}]}).concat(i?[[T().back,function(){step(i-1)}]]:[[T().menu,home]]))}
function after(){var n=NI[NK];if(n.calc){var A=[30,55,85,120],R=[80,180,300],st=D().steps;
  var a=A[st[1][1].indexOf(S.a[1])],r=R[st[2][1].indexOf(S.a[2])],v=a*r;S.est=fmt(Math.round(v*.9/100)*100)+'–'+fmt(Math.round(v*1.2/100)*100)+' ₾'}
 if(n.date)return pickDate();if(n.times)return pickTime();askName()}
function fmt(n){return n.toLocaleString(L==='en'?'en-US':'ru-RU').replace(/\u00a0/g,' ')}
function pickDate(){var t=T(),b=[],loc=L==='ka'?'ka-GE':L==='en'?'en-GB':'ru-RU';for(var i=0;i<4;i++){(function(i){var d=new Date();d.setDate(d.getDate()+i);
  var l=i===0?t.today:i===1?t.tomorrow:d.toLocaleDateString(loc,{weekday:'short',day:'numeric',month:'short'});b.push([l,function(){S.d=l;NI[NK].times?pickTime():askName()}])})(i)}
 bot(t.when,b.concat([[t.back,function(){step(D().steps.length-1)}]]))}
function pickTime(){var sl=NK==='food'?['12:00','14:00','17:00','19:00','21:00']:['10:00','12:00','14:00','16:00','18:00'];
 bot(T().time,sl.map(function(s){return[s,function(){S.t=s;askName()}]}))}
function askName(){var t=T();if(S.est){bot(t.est+': '+S.est,[]);setTimeout(function(){wait='name';bot(t.name)},900)}else{wait='name';bot(t.name)}}
function rows(){var t=T(),st=D().steps,r=S.a.map(function(v,i){return[st[i][0].replace(/\?$/,''),v]});
 if(S.d)r.push([t.date_l,S.d]);if(S.t)r.push([t.time_l,S.t]);if(S.est)r.push([t.est,S.est]);r.push([t.name_l,S.name]);r.push([t.phone_l,S.ph]);return r}
function confirmIt(){var t=T();bot(t.check+'\n\n'+rows().map(function(x){return x[0]+': '+x[1]}).join('\n'),[[t.ok,done],[t.cancel,home]])}
function done(){card(D().lead,rows(),false);bot(T().done,[[T().menu,home]])}
function card(title,r,q){leads++;$('cnt').textContent=leads;$('t_empty').hidden=true;var c=document.createElement('article');c.className='card'+(q?' q':'');
 var tm=new Date().toLocaleTimeString('ru-RU',{hour:'2-digit',minute:'2-digit'});
 c.innerHTML='<header>'+esc((q?'💬 ':'🔔 ')+title)+' <small>'+tm+' · '+esc(D().biz)+'</small></header><dl>'+r.map(function(x){return'<dt>'+esc(x[0])+'</dt><dd>'+esc(x[1])+'</dd>'}).join('')+'</dl>';
 $('feed').prepend(c)}
$('f').onsubmit=function(e){e.preventDefault();var v=$('in').value.trim();if(!v)return;$('in').value='';add('u',v);
 if(wait==='name'){S.name=v;wait='ph';bot(T().phone)}
 else if(wait==='ph'){S.ph=v;wait=null;confirmIt()}
 else if(wait==='q'){wait=null;card(T().question,[[T().msg_l,v]],true);bot(T().qsent,[[T().menu,home]])}
 else{var low=v.toLowerCase(),hit=null;D().faq.forEach(function(f){f[0].toLowerCase().split(/[\s,?]+/).forEach(function(w){if(w.length>3&&low.indexOf(w.slice(0,5))>=0)hit=f})});
  if(hit)bot(hit[1],menu());else{card(T().question,[[T().msg_l,v]],true);bot(T().unknown,menu())}}};
function svg(k){return'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'+ICON[k]+'</svg>'}
function texts(){var t=T();document.documentElement.lang=L;document.title=t.title;
 ['h','sub','order','panel','panelsub','empty','send'].forEach(function(k){var e=$('t_'+k);if(e)e.textContent=t[k]});$('in').placeholder=t.ph;$('rs').textContent=t.restart;$('st').textContent=t.online;$('t_leads').textContent=t.leads;
 $('t_order').href='https://wa.me/__WA__?text='+encodeURIComponent(t.wa+' ('+D().tab+')');
 $('t_home').href=L==='ka'?'../':'../'+L+'/';
 document.querySelectorAll('.lg button').forEach(function(b){b.classList.toggle('on',b.dataset.l===L)});
 var tb=$('tabs');tb.innerHTML='';ORDER.forEach(function(k){var b=document.createElement('button');b.type='button';b.className='tab';b.setAttribute('aria-pressed',k===NK);b.innerHTML=svg(k)+esc(NI[k][L].tab);
  b.onclick=function(){NK=k;history.replaceState(null,'','?n='+k+'&l='+L);texts();start()};tb.appendChild(b)});var act=tb.querySelector('[aria-pressed=true]');if(act)tb.scrollLeft=act.offsetLeft-tb.clientWidth/2+act.offsetWidth/2}
document.querySelectorAll('.lg button').forEach(function(b){b.onclick=function(){L=b.dataset.l;try{localStorage.setItem('lang',L)}catch(e){}history.replaceState(null,'','?n='+NK+'&l='+L);texts();start()}});
$('rs').onclick=start;
texts();start();
"""


def make_demo(ROBOT, WA):
    data = {k: {"ru": v["ru"], "en": v["en"], "ka": v["ka"], "date": v["date"], "times": v["times"], "calc": v.get("calc", False)} for k, v in N.items()}
    js = (JS.replace("__UI__", json.dumps(UI, ensure_ascii=False)).replace("__N__", json.dumps(data, ensure_ascii=False))
            .replace("__ICON__", json.dumps(ICON)).replace("__WA__", WA))
    return f"""<!DOCTYPE html>
<html lang="ka">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{UI["ka"]["title"]}</title><link rel="canonical" href="https://botumi.arrive.com.ge/demo/"><meta property="og:image" content="https://botumi.arrive.com.ge/og.jpg"><meta property="og:title" content="{UI["ka"]["title"]}"><meta name="twitter:card" content="summary_large_image">
<meta name="description" content="Demo chatbots for salons, clinics, tours, apartments, real estate, restaurants, renovation and shops — Botumi, Batumi.">
<link rel="icon" href="../favicon.ico" sizes="48x48"><link rel="apple-touch-icon" href="../apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Manrope:wght@600;700;800&family=Inter:wght@400;600;700&family=Noto+Sans+Georgian:wght@400;600;700&display=swap" rel="stylesheet">
<script>try{{if(localStorage.getItem("theme")==="dark")document.documentElement.classList.add("dark")}}catch(e){{}}</script>
<style>{CSS}</style>
</head>
<body>
<div class="w">
<header><a class="logo" id="t_home" href="../"><svg viewBox="160 70 400 400" aria-hidden="true">{ROBOT}</svg>Botumi</a>
<div class="hr"><div class="lg"><button type="button" data-l="ka">GE</button><button type="button" data-l="ru">RU</button><button type="button" data-l="en">EN</button></div>
<a class="btn" id="t_order" target="_blank" rel="noopener" href="https://wa.me/{WA}"></a></div></header>
<h1 id="t_h">{UI["ka"]["h"]}</h1><p class="sub" id="t_sub">{UI["ka"]["sub"]}</p>
<div class="tabs" id="tabs"></div>
<div class="grid">
<section class="chat" aria-label="Chat"><div class="ch"><div class="av" id="bico"></div><div><b id="biz"></b><span id="st"></span></div><button type="button" id="rs"></button></div>
<div class="msgs" id="msgs" aria-live="polite"></div><div class="qr" id="qr"></div>
<form id="f"><input id="in" autocomplete="off" aria-label="Message"><button type="submit" id="t_send"></button></form></section>
<section class="panel"><h2 id="t_panel"></h2><p class="ps" id="t_panelsub"></p><div class="kpi"><b id="cnt">0</b> <span id="t_leads"></span></div>
<div class="empty" id="t_empty"></div><div id="feed"></div><div id="empty" hidden></div></section>
</div>
</div>
<script>{js}</script>
</body>
</html>
"""
