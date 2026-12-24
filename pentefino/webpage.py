"""Página da interface web (HTML + CSS + JS em um único texto)."""

PAGE = r"""<!doctype html>
<html lang="pt-BR"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Deep Space</title>
<link href="https://fonts.googleapis.com/css2?family=Jost:wght@200;300;400;500&display=swap" rel="stylesheet">
<link rel="icon" type="image/svg+xml" href="data:image/svg+xml,%3Csvg xmlns=%22http://www.w3.org/2000/svg%22 viewBox=%220 0 32 32%22%3E%3Cpath d=%22M20 20l9 9%22 stroke=%22%23b9aefc%22 stroke-width=%225%22 stroke-linecap=%22round%22/%3E%3Ccircle cx=%2213%22 cy=%2213%22 r=%2211.5%22 fill=%22%230b0e22%22 stroke=%22%23b9aefc%22 stroke-width=%223%22/%3E%3Ccircle cx=%2213%22 cy=%2213%22 r=%225%22 fill=%22%23ffb648%22/%3E%3Cellipse cx=%2213%22 cy=%2213%22 rx=%228.5%22 ry=%222.6%22 fill=%22none%22 stroke=%22%23fff%22 stroke-width=%221.4%22 transform=%22rotate(-22 13 13)%22/%3E%3C/svg%3E">
<style>
:root{color-scheme:dark;--bg:#141414;--panel:#1f1f1f;--line:#333;--soft:#e5e5e5;--mut:#b3b3b3;--red:#e50914;--bad:#ff5252;--warn:#f5a524;--ok:#46d369;--unk:#808080;--gut:max(4vw,calc((100vw - 1200px)/2));
--display:Bahnschrift,"Helvetica Neue",Helvetica,Arial,sans-serif;--text:"Helvetica Neue",Helvetica,Arial,"Segoe UI",sans-serif;--mono:"Cascadia Mono",Consolas,ui-monospace,monospace}
*{box-sizing:border-box}[hidden]{display:none!important}
body{margin:0;background:var(--bg);color:var(--soft);font:14px/1.55 var(--text);padding-bottom:60px}
.top{position:fixed;inset:0 0 auto 0;z-index:10;display:flex;align-items:center;gap:28px;padding:14px var(--gut);background:linear-gradient(rgba(0,0,0,.85),transparent);transition:background .3s}
.top.solid{background:var(--bg)}
.logo{display:flex;align-items:center;gap:9px;font:800 26px/1 var(--display);letter-spacing:.06em;color:var(--red)}
.tabs{display:flex;gap:4px;flex:1}.tabs button{background:none;padding:6px 10px;color:var(--mut)}.tabs button:hover{background:none;color:var(--soft)}.tabs .on{color:#fff;font-weight:700}
.quota{min-width:200px;text-align:right;color:var(--mut);font-size:12.5px}
.meter{height:3px;border-radius:3px;background:#333;margin-top:5px;overflow:hidden}.meter i{display:block;height:100%;width:0;background:var(--red);transition:width .4s}
section[id^=tab-]{padding-inline:var(--gut)}
.hero{margin-inline:calc(var(--gut) * -1);padding:120px var(--gut) 44px;background:linear-gradient(to top,var(--bg) 4%,transparent 60%),radial-gradient(110% 130% at 85% 0%,rgba(229,9,20,.38),transparent 58%),#141414}
.hero.small{padding-bottom:20px}
.hero h1{font:800 clamp(30px,5.2vw,54px)/1.05 var(--display);color:#fff;margin:0 0 10px;max-width:18ch;letter-spacing:-.01em}
.hero p{margin:0 0 22px;color:var(--soft);font-size:17px;max-width:46ch}
h2{font:700 20px/1.2 var(--display);color:#fff;margin:26px 0 10px}
.row{display:flex;gap:10px;flex-wrap:wrap;align-items:center;margin:8px 0}.row h2{margin:0 10px 0 0}
input[type=text],input[type=password],input[type=number],textarea,select{padding:11px 13px;border:1px solid #4d4d4d;border-radius:4px;background:rgba(20,20,20,.75);color:#fff;font:inherit}
input[type=text],input[type=password]{flex:1;min-width:240px;font:13px var(--mono)}textarea{width:100%;min-height:100px;font:13px var(--mono)}
button{padding:9px 18px;border:0;border-radius:4px;background:rgba(109,109,110,.7);color:#fff;font:600 14px var(--text);cursor:pointer;transition:background .15s}
button:hover{background:rgba(109,109,110,.5)}button.main{background:#fff;color:#000}button.main:hover{background:rgba(255,255,255,.75)}
button:disabled{opacity:.5;cursor:default}:focus-visible{outline:2px solid #fff;outline-offset:2px}
input[type=checkbox]{accent-color:var(--red)}
.chips{display:flex;gap:10px;overflow-x:auto;padding:6px 2px 14px;scroll-snap-type:x proximity}
.chips label{position:relative;flex:0 0 118px;scroll-snap-align:start;display:flex;flex-direction:column;justify-content:flex-end;gap:2px;height:84px;padding:10px 12px;border-radius:6px;cursor:pointer;background:linear-gradient(160deg,#2f2f2f,#1c1c1c);border:2px solid transparent;transition:transform .15s,border-color .15s}
.chips label:hover{transform:scale(1.06)}
.chips label.risky::after{content:"";position:absolute;top:9px;right:9px;width:8px;height:8px;border-radius:50%;background:var(--warn)}
.chips label:has(input:checked){border-color:#fff;background:linear-gradient(160deg,#5a0b10,#2a0a0d)}
.chips input{position:absolute;opacity:0;pointer-events:none}.chips label:has(input:focus-visible){outline:2px solid #fff}
.chips b{font:700 22px/1 var(--display);color:#fff}
.opts{display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:6px 28px;margin:10px 0}.opts label{display:flex;gap:8px;align-items:flex-start}
dialog{max-width:min(560px,92vw);max-height:85vh;padding:4px 24px 20px;border:1px solid var(--line);border-radius:8px;background:var(--panel);color:var(--soft)}dialog::backdrop{background:rgba(0,0,0,.7)}
#aboutbtn{position:fixed;right:16px;bottom:16px;z-index:10;background:#333}
#est{color:var(--mut);margin:4px 0 8px}
.mut{color:var(--mut)}.bad{color:var(--bad)}.warn{color:var(--warn)}.ok{color:var(--ok)}.unk{color:var(--unk)}.err{color:var(--bad);margin-top:8px}.v{font-weight:700}
#prog{margin:18px 0}.bar{height:4px;background:#333;border-radius:2px;overflow:hidden}.bar i{display:block;height:100%;width:0;background:var(--red);transition:width .4s}#pt{margin-top:8px;font-size:12.5px;color:var(--mut)}
#diff{margin:18px 0;padding:14px 18px;border-radius:6px;background:var(--panel);border-left:4px solid var(--warn)}
.strip{display:flex;gap:3px;height:16px;border-radius:3px;overflow:hidden;margin-bottom:14px}.strip i{display:block;min-width:6px}
.strip .bad{background:var(--bad)}.strip .warn{background:var(--warn)}.strip .ok{background:var(--ok)}.strip .unk{background:var(--unk);opacity:.6}
.legend{display:flex;flex-wrap:wrap;gap:6px 26px;margin-bottom:16px}.legend b{font:800 34px/1 var(--display);margin-right:6px;font-variant-numeric:tabular-nums}
.wrap{overflow-x:auto}table{border-collapse:collapse;width:100%}
th{font-weight:600;color:var(--mut);font-size:12.5px;text-align:left;padding:8px 12px;border-bottom:1px solid var(--line)}
td{padding:10px 12px;border-bottom:1px solid #262626;vertical-align:top;text-align:left}
td.path{word-break:break-all;font:12.5px var(--mono)}td.path small{font-family:var(--text)}
tr.r{cursor:pointer}tr.r:hover td,tr.det td{background:var(--panel)}
tr.r td:first-child{box-shadow:inset 3px 0 var(--unk)}tr.r.bad td:first-child{box-shadow:inset 3px 0 var(--bad)}
tr.r.warn td:first-child{box-shadow:inset 3px 0 var(--warn)}tr.r.ok td:first-child{box-shadow:inset 3px 0 var(--ok)}
small{color:var(--mut)}a{color:#fff}ul{margin:4px 0;padding-left:20px}details summary{cursor:pointer}
@media (max-width:700px){.top{gap:12px}.quota{display:none}.hero{padding-top:96px}}
@keyframes rise{from{opacity:0;transform:translateY(18px)}to{opacity:1;transform:none}}
@keyframes fade{from{opacity:0}to{opacity:1}}
@keyframes drop{from{opacity:0;transform:translateY(-6px)}to{opacity:1;transform:none}}
@keyframes wipe{from{clip-path:inset(0 100% 0 0)}to{clip-path:inset(0)}}
@keyframes drift{from{background-position:0 0,0% 0%}to{background-position:0 0,100% 28%}}
@keyframes glow{0%,100%{text-shadow:0 0 0 transparent}50%{text-shadow:0 0 16px rgba(229,9,20,.95)}}
@keyframes sheen{from{transform:translateX(-100%)}to{transform:translateX(260%)}}
.logo{animation:fade .6s ease-out both}
.hero{background-size:100% 100%,140% 140%,auto;animation:drift 18s ease-in-out infinite alternate}
.hero h1{animation:rise .7s .1s cubic-bezier(.2,.7,.2,1) both}.hero p{animation:rise .7s .25s cubic-bezier(.2,.7,.2,1) both}.hero .row{animation:rise .7s .4s cubic-bezier(.2,.7,.2,1) both}
section[id^=tab-]:not([hidden]){animation:fade .35s ease-out}
.chips label{animation:rise .45s calc(min(var(--i,0),12) * 45ms) cubic-bezier(.2,.7,.2,1) backwards}
#prog:not([hidden]),#diff:not([hidden]){animation:drop .3s ease-out}
.strip{animation:wipe .7s cubic-bezier(.2,.7,.2,1)}
tr.in td{animation:fade .5s ease-out backwards}tr.det td{animation:drop .25s ease-out}
button:active{transform:scale(.97)}
.bar i{position:relative;overflow:hidden}
body.busy .logo{animation:glow 1.8s ease-in-out infinite}
body.busy .bar i::after{content:"";position:absolute;inset:0;width:40%;background:linear-gradient(90deg,transparent,rgba(255,255,255,.55),transparent);animation:sheen 1.2s linear infinite}
.logo svg{width:30px;height:30px;flex:none}.t{transform-box:fill-box;transform-origin:top}
@keyframes comb{0%,100%{transform:scaleY(1)}50%{transform:scaleY(.45)}}
@keyframes beam{0%{transform:translateX(-25vw);opacity:0}12%,88%{opacity:1}100%{transform:translateX(105vw);opacity:0}}
.hero{position:relative;overflow:hidden}.hero>*{position:relative;z-index:1}
.hero::after{content:"";position:absolute;top:0;bottom:0;left:0;width:22vw;pointer-events:none;background:linear-gradient(90deg,transparent,rgba(229,9,20,.2) 70%,rgba(255,120,120,.55) 99%,transparent);animation:beam 6s linear infinite}
body.busy .hero::after{animation-duration:1.8s}
body.busy .t{animation:comb .9s ease-in-out infinite;animation-delay:calc(var(--k)*90ms)}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{transition:none!important;animation:none!important}}

html{scroll-behavior:smooth}
body{--bg:#020308;--panel:#0b0e1a;--line:#1d2236;--red:#8f7bff;--soft:#dfe4f2;--mut:#98a1bd;--display:Jost,"Century Gothic",sans-serif;--text:Jost,"Segoe UI",sans-serif;--gut:max(5vw,calc((100vw - 1200px)/2));font-weight:300;font-size:15px;padding:0 0 90px}
h2{font-weight:300;font-size:26px}button{border-radius:99px;font-weight:400;background:rgba(143,123,255,.14);transition:background .25s,transform .25s,box-shadow .25s,letter-spacing .25s}
button:hover{background:rgba(143,123,255,.32);transform:translateY(-1px)}button.main{background:#fff}
.top{background:linear-gradient(rgba(2,3,8,.8),transparent)}.logo{font:300 18px var(--display);letter-spacing:.42em;color:#fff;text-decoration:none}
.menu{flex:1;display:flex;justify-content:center;gap:6px}.menu button,.tabs button{background:none}
.stage-hero{height:100vh;height:100svh;min-height:560px;position:relative;overflow:hidden;background:#000}
.cam{position:absolute;left:0;top:0;will-change:transform}.zoom{position:absolute;inset:0;animation:zoom 50s ease-in-out infinite alternate}
@keyframes zoom{to{transform:scale(1.07)}}
.layer{position:absolute;inset:0;width:100%;height:100%;will-change:transform;transition:transform .5s cubic-bezier(.2,.7,.2,1)}
.glow{position:absolute;left:64.6%;top:55.3%;width:22%;aspect-ratio:1;transform:translate(-50%,-50%);border-radius:50%;background:radial-gradient(circle,rgba(255,226,196,.5),rgba(120,150,255,.16) 30%,transparent 68%);mix-blend-mode:screen;animation:breathe 7s ease-in-out infinite}
.rim{position:absolute;inset:0;width:100%;height:100%;mix-blend-mode:screen;animation:breathe 9s ease-in-out infinite}
.lit{position:absolute;inset:0;background:radial-gradient(28% 40% at 33% 52%,rgba(150,170,255,.55),transparent 70%);mix-blend-mode:screen;-webkit-mask:url(/fg.webp) 0 0/100% 100%;mask:url(/fg.webp) 0 0/100% 100%;animation:breathe 8s ease-in-out infinite}
@keyframes breathe{50%{opacity:.4}}
.glow{animation:sun 4.5s ease-in-out infinite}
@keyframes sun{0%,100%{opacity:.55;transform:translate(-50%,-50%) scale(.92)}45%{opacity:1;transform:translate(-50%,-50%) scale(1.22);filter:brightness(1.7)}70%{opacity:.75}}
#sky{position:absolute;inset:0;width:100%;height:100%;pointer-events:none}
.copy{position:absolute;left:34vw;top:12vh;max-width:min(48vw,640px)}
.copy h1{font:200 clamp(34px,4.3vw,68px)/1.05 var(--display);letter-spacing:.14em;color:#fff;margin:0 0 14px;text-shadow:0 2px 30px #000}
.copy p{font-size:clamp(15px,1.3vw,19px);margin:0 0 26px;max-width:34ch;text-shadow:0 1px 12px #000}
.cta{letter-spacing:.14em;padding:14px 30px;background:rgba(5,6,14,.5);box-shadow:inset 0 0 0 1px rgba(255,255,255,.55)}
.cta:hover{letter-spacing:.2em;background:#fff;color:#000;box-shadow:0 0 34px rgba(143,123,255,.75)}
.cue{position:absolute;left:50%;bottom:14px;width:1px;height:46px;background:linear-gradient(transparent,#fff);animation:breathe 2.4s infinite}
.block{padding:90px var(--gut) 20px;scroll-margin-top:30px}
#fact{font:200 clamp(20px,2.4vw,30px)/1.4 var(--display);color:#fff;min-height:4.4em;max-width:62ch}
 #discover{text-align:center}#discover #fact{margin-inline:auto}#discover .pick{justify-content:center}#fact-die{display:grid;place-items:center;padding:10px}
#fact-art{display:block;width:min(480px,100%);height:auto;margin:0 auto}
#fact-title{margin:22px 0 0;font-weight:400;color:#b9aefc}#fact-n{align-self:center;color:var(--mut);margin-left:8px}
.pick{display:flex;gap:8px;flex-wrap:wrap;margin:14px 0}.pick .on{background:#fff;color:#000}
#console{padding-inline:0}.tabs{display:flex;justify-content:center;flex-wrap:wrap}
.hero{margin:0;padding:24px 0;background:none;animation:none;overflow:visible}.hero::after{display:none}.hero h1{font-weight:200;font-size:clamp(26px,3.6vw,42px);max-width:none}
section[id^=tab-]{padding-inline:var(--gut)}
.lang{display:flex;gap:2px}.lang button{background:none;padding:5px 10px;font-size:12.5px;color:var(--mut)}.lang button.on{background:rgba(143,123,255,.25);color:#fff}
.top{padding-left:14px}
body:not(.app) #console,body:not(.app) section[id^=tab-],body.app #home,body.app #discover{display:none}
body.app{min-height:100vh;background:linear-gradient(rgba(2,3,8,.82),rgba(2,3,8,.93)),url(/bg.webp) center/cover fixed #020308}
body.app #console{padding-top:84px}#back{margin:0 var(--gut) 18px}
@media (max-width:900px){body.app #console{padding-top:128px}}
.hero h1,.hero p,.hero .row{animation:none}
#aboutbtn{background:rgba(20,22,40,.85)}
.glow{animation:sun 4.5s ease-in-out infinite}.lit,.rim{animation:light 4.5s ease-in-out infinite}
@keyframes light{0%,100%{opacity:.3}45%{opacity:1}70%{opacity:.65}}
body{-webkit-user-select:none;user-select:none;-webkit-tap-highlight-color:transparent}input,textarea{-webkit-user-select:text;user-select:text}
#home{transition:transform .9s cubic-bezier(.6,0,1,1),filter .9s}body.leaving #home{transform:scale(1.35);filter:blur(3px)}
#warp{position:fixed;inset:0;width:100%;height:100%;z-index:20;pointer-events:none;transition:opacity .6s}
body.app #console,body.app section[id^=tab-]:not([hidden]){animation:arrive .9s cubic-bezier(.2,.7,.2,1)}
@keyframes arrive{from{opacity:0;transform:scale(.92)}to{opacity:1;transform:none}}
.cur{display:none}
@media (pointer:fine){body,body button,body a,body label,body summary,body tr.r{cursor:none}.cur{display:block;position:fixed;left:0;top:0;width:22px;height:22px;margin:-11px;border:1px solid rgba(255,255,255,.7);border-radius:50%;pointer-events:none;z-index:99;translate:-50px -50px;transition:width .2s,height .2s,margin .2s,background .2s}
.cur.big{width:40px;height:40px;margin:-20px;background:rgba(143,123,255,.2)}dialog,dialog *{cursor:auto!important}}
@media (max-width:900px){.top{flex-wrap:wrap;gap:6px;justify-content:center;padding:12px}.quota{display:none}.menu{flex-basis:100%}.lang{position:absolute;left:8px;top:6px}.top{padding-top:42px}
.copy{left:7vw;right:7vw;max-width:none;top:150px}.copy h1{font-size:clamp(34px,10vw,64px)}}
@media (max-width:640px){.cta{width:100%}#res table,#res tbody,#res tr,#res td{display:block;width:auto}#res thead{display:none}#res tr{border-bottom:1px solid var(--line);padding:6px 0}#res td{border:0;padding:3px 12px}}
@media (max-height:520px){.copy{top:70px}.copy h1{font-size:32px}.copy p{margin-bottom:12px}}

/* ---------- tela das ferramentas: ouro em chamas ---------- */
#fire{display:none;position:fixed;left:0;top:0;width:100%;height:100vh;height:100lvh;z-index:-1;pointer-events:none}
body.app #fire{display:block}
body.app .logo{display:none} /* só o botão "Voltar ao início" leva de volta, com animação */
body.app{background:#eda915;--soft:#241000;--mut:#3f2400;--line:rgba(60,30,0,.35)}
#fire.nogl{background:radial-gradient(120% 90% at 50% 110%,#ffe58a,#f2ae18 45%,#c97d05);animation:burn 3.5s ease-in-out infinite}
@keyframes burn{50%{filter:brightness(1.14)}}
body.app .top{background:none}body.app .top.solid{background:#e9a514}
body.app .logo,body.app .quota,body.app .lang button,body.app h1,body.app h2{color:#241000}
body.app .meter{background:rgba(60,30,0,.25)}body.app .meter i{background:#241000}
body.app .hero h1,body.app .hero p,body.app h2{text-shadow:0 1px 0 rgba(255,240,190,.55)}
body.app p,body.app li,body.app .mut,body.app .opts,body.app .row>span{font-weight:400}
body.app a{color:#241000}
body.app button{background:rgba(50,24,0,.82);color:#ffefc4}body.app button:hover{background:#3b1d00}
body.app button.main,body.app .lang button.on,body.app .tabs button.on{background:#1f0d00;color:#ffd45c}
body.app .tabs button:not(.on),body.app .lang button:not(.on){background:none;color:#241000}
body.app .tabs button:not(.on):hover,body.app .lang button:not(.on):hover{background:rgba(50,24,0,.14)}
body.app :focus-visible{outline-color:#1f0d00}
body.app input[type=checkbox]{accent-color:#3b1d00}
body.app .warn,body.app .bad,body.app .err{color:#7d0000}body.app .ok{color:#0d4a12}
/* superfícies escuras: mantêm o texto claro e as cores de veredito */
body.app input:not([type=checkbox]),body.app textarea,body.app select,body.app .chips label,body.app #res,body.app #diff,body.app #prog,body.app .wrap,body.app dialog,body.app #aboutbtn{--soft:#fbeecb;--mut:#d3bc8e;--line:#4a3210;--panel:#2b1a05;color:var(--soft)}
body.app input:not([type=checkbox]),body.app textarea,body.app select{background:rgba(31,13,0,.86);border-color:#6b4200}
body.app ::placeholder{color:#c8ad79}
body.app .chips label{background:rgba(31,13,0,.82)}body.app .chips label:has(input:checked){background:#6a0f08;border-color:#fff6d0}
body.app #res,body.app #diff,body.app #prog,body.app #tab-ind .wrap{background:rgba(27,12,0,.9);border-radius:10px;padding:14px 18px;margin-top:18px}
body.app #res h2{color:#fbeecb;text-shadow:none;margin-top:0}
body.app :is(#res,#diff,.wrap,dialog) a{color:#ffd45c}
body.app :is(#res,#diff,.wrap,dialog) .warn{color:var(--warn)}body.app :is(#res,#diff,.wrap) .bad{color:var(--bad)}body.app :is(#res,.wrap) .ok{color:var(--ok)}
body.app dialog h2{color:#fbeecb;text-shadow:none}
body.app #aboutbtn{background:#1f0d00}
body.app .cur{border-color:#241000}body.app .cur.big{background:rgba(60,30,0,.18)}
#home.instant{transition:none}
#home.returning{transition:transform 2.2s cubic-bezier(.2,.6,.2,1),filter 2.2s}

/* ---------- barras de rolagem no tema ---------- */
html{--sb:rgba(143,123,255,.45);--sbh:#8f7bff;--sbt:#020308}
html:has(body.app){--sb:#5a3400;--sbh:#241000;--sbt:#eda915}
::-webkit-scrollbar{width:10px;height:10px}
::-webkit-scrollbar-button{display:none}
::-webkit-scrollbar-track,::-webkit-scrollbar-corner{background:transparent}
html::-webkit-scrollbar-track{background:var(--sbt)}
::-webkit-scrollbar-thumb{background:var(--sb);border:2px solid transparent;background-clip:padding-box;border-radius:99px}
::-webkit-scrollbar-thumb:hover{background:var(--sbh);background-clip:padding-box}
body.app :is(textarea,.wrap,#res,dialog){--sb:#8a6420;--sbh:#ffd45c}
dialog{--sb:rgba(143,123,255,.45);--sbh:#8f7bff}
@supports not selector(::-webkit-scrollbar){ /* Firefox */
  *{scrollbar-width:thin;scrollbar-color:var(--sb) transparent}
  html{scrollbar-color:var(--sb) var(--sbt)}
}
</style></head><body>
<canvas id="fire" aria-hidden="true"></canvas>
<div class="cur" aria-hidden="true"></div>
<nav class="top"><div class="lang"><button data-lang="en">English</button><button data-lang="pt">Português</button></div><a class="logo" href="#home">DEEP SPACE</a><div style="flex:1"></div><div class="quota"><span id="quota"></span><div class="meter"><i id="qfill"></i></div></div></nav>
<button id="aboutbtn" aria-haspopup="dialog">Sobre</button>
<dialog id="about" aria-labelledby="abouttitle">
  <h2 id="abouttitle">Sobre o Deep Space</h2>
  <p>O Deep Space (antes Pente-fino) verifica arquivos e pastas do seu computador usando o VirusTotal, um serviço que reúne dezenas de antivírus. Também consulta URLs, domínios e IPs.</p>
  <p><b>Como funciona</b></p>
  <ol>
    <li>Cadastre sua chave na aba <b>Chave de API</b>.</li>
    <li>Escolha um arquivo ou uma pasta e clique em <b>Escanear selecionados</b>.</li>
    <li>O programa calcula a impressão digital (SHA-256) de cada arquivo e pergunta ao VirusTotal se ele já é conhecido.</li>
    <li>O resultado mostra quantos antivírus detectaram alguma ameaça.</li>
  </ol>
  <p><b>Privacidade:</b> por padrão, só a impressão digital é enviada. O arquivo em si só é enviado se você marcar essa opção e confirmar, e então fica acessível a terceiros.</p>
  <p><b>Limites:</b> arquivos acima de 650 MB são ignorados. Ele não substitui um antivírus e não remove ameaças, e um resultado “limpo” não garante que o arquivo seja seguro.</p>
  <form method="dialog"><button class="main">Fechar</button></form>
</dialog>

<header class="stage-hero" id="home">
  <div class="cam" id="cam" aria-hidden="true"><div class="zoom">
    <div class="layer"><img class="layer" src="/bg.webp" alt="" fetchpriority="high"><canvas class="layer" id="earth" width="1672" height="941"></canvas><svg class="rim" viewBox="0 0 1672 941"><path d="M0 242C200 270 420 318 600 366S930 462 1080 520S1330 660 1500 848" fill="none" stroke="#7fa4ff" stroke-width="7" opacity=".55" style="filter:blur(6px)"/></svg><div class="glow"></div></div>
    <div class="layer"><img class="layer" src="/fg.webp" alt=""><div class="lit"></div></div>
  </div></div>
  <canvas id="sky" aria-hidden="true"></canvas>
  <div class="copy"><h1>ALÉM DO CONHECIDO</h1><p>Nem tudo que chega do espaço é amigo. Verifique antes de abrir.</p><button class="cta" data-go="console">EXPLORAR O UNIVERSO</button></div>
  <i class="cue" aria-hidden="true"></i>
</header>
<div class="block" id="console"><button id="back">← Voltar ao início</button><div class="tabs"><button data-tab="files" class="on">Arquivos</button><button data-tab="ind">URLs, domínios e IPs</button><button data-tab="key">Chave de API</button></div></div>
<section id="tab-files">
<div class="hero"><h1>Investigue arquivos e pastas</h1><p>Escolha um arquivo ou uma pasta, marque os tipos de arquivo e veja o que é perigoso.</p><div class="row"><input type="text" id="path" placeholder="Cole o caminho do arquivo ou da pasta, ex.: C:\Users\voce\Downloads"><button id="pickfile">Escolher arquivo…</button><button id="pick">Escolher pasta…</button><button id="list" class="main">Listar arquivos</button></div>
<div id="msg" class="err"></div></div>
<section id="types" hidden>
  <div class="row" id="typehead"><h2>Tipos de arquivo</h2>
    <button data-p="risky">Só executáveis e scripts</button><button data-p="all">Todos</button><button data-p="none">Nenhum</button></div>
  <div class="chips" id="chips"></div>
  <div class="mut" id="est"></div>
  <h2>Opções</h2><div class="opts">
    <label><input type="checkbox" id="sig" checked> Verificar assinatura digital dos executáveis <span class="mut" id="signote">(Windows)</span></label>
    <label><input type="checkbox" id="trust"> Pular arquivos com assinatura válida de editoras conhecidas (economiza cota)</label>
    <label><input type="checkbox" id="up"> Enviar arquivos desconhecidos ao VirusTotal</label>
  </div>
  <div class="row" id="upopt" hidden><span>Enviar só arquivos até</span><input type="number" id="upmax" value="32" min="1" max="650" style="width:80px;padding:4px"><span>MB</span></div>
  <div class="mut" id="upnote" hidden>Atenção: arquivos enviados ficam acessíveis a terceiros. Cada envio gasta de 3 a 5 requisições da cota diária.</div>
  <div class="row"><span>Ignorar:</span><input type="text" id="ign" placeholder="padrões separados por vírgula, ex.: *.log, saves, cache"></div>
  <div class="row"><button id="start" class="main">Escanear selecionados</button><button id="stop" hidden>Parar</button></div>
</section>
<section id="prog" hidden><div class="bar"><i id="fill"></i></div><div class="mut" id="pt"></div></section>
<section id="diff" hidden><b>Mudanças desde a varredura anterior</b><div id="difftxt"></div></section>
<section id="res" hidden><h2>Resultados</h2>
  <div class="sum" id="sum"></div>
  <div class="row"><select id="filter"></select><button id="csv">Baixar CSV</button><button id="sendunk" hidden></button><span class="mut">Clique em uma linha para ver os detalhes.</span></div>
  <div class="wrap"><table><thead><tr><th>Veredito</th><th>Detecções</th><th>Arquivo</th><th>Tamanho</th><th>Assinatura</th><th>SHA-256</th></tr></thead><tbody id="rows"></tbody></table></div>
</section>
</section>

<section id="tab-ind" hidden><div class="hero small"><h1>Verifique URLs, domínios e IPs</h1></div>
  <p class="mut">Um alvo por linha: URL, domínio ou IP (até 50). Cada consulta gasta 1 requisição.</p>
  <textarea id="items" placeholder="example.com&#10;https://site-suspeito.xyz/baixar.exe&#10;8.8.8.8"></textarea>
  <div class="opts"><label><input type="checkbox" id="subm"> Enviar URLs desconhecidas para análise (gasta mais requisições)</label></div>
  <div class="row"><button id="indgo" class="main">Verificar</button><button id="indstop" hidden>Parar</button></div>
  <div id="indmsg" class="mut"></div>
  <div class="wrap"><table><thead><tr><th>Veredito</th><th>Detecções</th><th>Tipo</th><th>Alvo</th><th>Extra</th><th>VirusTotal</th></tr></thead><tbody id="indrows"></tbody></table></div>
</section>

<section id="tab-key" hidden><div class="hero small"><h1>Sua chave do VirusTotal</h1></div>
  <p id="keystate" class="mut"></p>
  <div class="row"><input type="password" id="key" placeholder="Cole aqui sua chave de API" autocomplete="off"><button id="keysave" class="main">Testar e salvar</button></div>
  <div id="keymsg" role="status"></div>
  <h2>Como conseguir sua chave (grátis)</h2>
  <ol>
    <li>Crie uma conta em <a href="https://www.virustotal.com/gui/join-us" target="_blank" rel="noopener">virustotal.com/gui/join-us</a>.</li>
    <li>Confirme o cadastro pelo e-mail que o VirusTotal enviar (veja também o spam).</li>
    <li><a href="https://www.virustotal.com/gui/sign-in" target="_blank" rel="noopener">Entre na sua conta</a>.</li>
    <li>Clique no seu nome de usuário, no canto superior direito, e escolha <b>API key</b>.</li>
    <li>Copie a chave, cole no campo acima e clique em <b>Testar e salvar</b>.</li>
  </ol>
  <p class="mut">A chave gratuita permite 4 consultas por minuto e 500 por dia, e não pode ser usada em produtos ou serviços comerciais. Ela é pessoal: não compartilhe. Aqui ela fica salva em texto no arquivo .env, neste computador.</p>
</section>

<section class="block" id="discover"><h2>Curiosidades do universo</h2><canvas id="fact-art" width="640" height="360" aria-hidden="true"></canvas><div aria-live="polite"><h3 id="fact-title"></h3><p id="fact"></p></div><div class="pick"><button id="fact-die" aria-label="Sortear outra" title="Sortear outra"><svg viewBox="0 0 48 48" width="34" height="34" aria-hidden="true"><rect x="4" y="4" width="40" height="40" rx="10" fill="none" stroke="currentColor" stroke-width="3"/><g fill="currentColor"><circle cx="15" cy="15" r="3.5"/><circle cx="33" cy="15" r="3.5"/><circle cx="24" cy="24" r="3.5"/><circle cx="15" cy="33" r="3.5"/><circle cx="33" cy="33" r="3.5"/></g></svg></button></div></section>

<script>
const $=s=>document.querySelector(s),$$=s=>[...document.querySelectorAll(s)];
const seen=new Set(),busy=()=>document.body.classList.toggle("busy",bf||bi);
const el=(t,c,x)=>{const e=document.createElement(t);if(c)e.className=c;if(x!=null)e.textContent=x;return e};
const CLS={malicioso:"bad",suspeito:"warn",limpo:"ok",assinado:"ok"};
let bf=false,bi=false,exts=[],rows=[],timer=null,indTimer=null,lastRoot="",single=false,wasActive=false,remaining=500,lastJson="";
async function api(url,body){
  const r=await fetch(url,body?{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify(body)}:{});
  const j=await r.json();if(!r.ok)throw new Error(j.error||r.status);return j;
}
function fmt(n){const u=["B","KB","MB","GB"];let i=0;n=n||0;while(n>=1024&&i<3){n/=1024;i++}return (i?n.toFixed(1):n)+" "+u[i]}
function notify(t,b){document.title=t+" · Deep Space";if("Notification" in window&&Notification.permission==="granted")new Notification(tr(t),{body:tr(b)})}
$$("[data-tab]").forEach(b=>b.onclick=()=>{
  $$("[data-tab]").forEach(x=>x.classList.toggle("on",x===b));
  for(const t of ["files","ind","key"])$("#tab-"+t).hidden=b.dataset.tab!==t;
});
const ignoreList=()=>$("#ign").value.split(",").map(s=>s.trim()).filter(Boolean);
const checked=()=>$$("#chips input:checked").map(i=>i.value);

/* ---------- arquivos ---------- */
function estimate(){
  const sel=new Set(checked()),n=exts.filter(e=>sel.has(e.ext)).reduce((a,e)=>a+e.count,0);
  if(single){$("#est").textContent="1 arquivo selecionado · cota restante hoje: "+remaining;return}
  $("#est").textContent=n+" arquivos selecionados · até "+n+" consultas (menos se já estiverem em cache) · ~"+Math.ceil(n*15.5/60)+" min · cota restante hoje: "+remaining+($("#up").checked?" · com envio, cada arquivo desconhecido gasta 3 a 5 requisições":"");
}
function picker(btn,url){
  const label=btn.textContent;
  btn.onclick=async()=>{
    $("#msg").textContent="";btn.disabled=true;btn.textContent="Aguardando seleção…";
    try{const j=await api(url,{});if(j.path){$("#path").value=j.path;$("#list").click()}}
    catch(e){$("#msg").textContent=e.message}
    finally{btn.disabled=false;btn.textContent=label}
  };
}
picker($("#pick"),"/api/pick-folder");picker($("#pickfile"),"/api/pick-file");
$("#list").onclick=async()=>{
  $("#msg").textContent="";
  try{
    const j=await api("/api/preview",{path:$("#path").value,ignore:ignoreList()});
    exts=j.exts;remaining=j.remaining;single=j.is_file;
    $("#typehead").hidden=$("#chips").hidden=single;
    const box=$("#chips");box.replaceChildren();
    for(const e of exts){
      const l=el("label",e.risky?"risky":"");const i=el("input");i.type="checkbox";i.value=e.ext;i.checked=single||e.risky;i.onchange=estimate;
      l.style.setProperty("--i",box.children.length);l.append(i,el("b",null,"."+e.ext),el("small",null,e.count+(e.count===1?" arquivo":" arquivos")));box.appendChild(l);
    }
    $("#types").hidden=false;estimate();
    if(!j.sig_supported){$("#sig").checked=$("#sig").disabled=$("#trust").disabled=true;$("#sig").checked=false;$("#signote").textContent="(disponível só no Windows)"}
    if(!j.has_key)$("#msg").textContent="Atenção: VT_API_KEY não encontrada. Cadastre a sua na aba Chave de API para poder escanear.";
    else if(!single&&!exts.length)$("#msg").textContent="Nenhum arquivo com extensão encontrado nessa pasta.";
    else if(j.oversized)$("#msg").textContent=j.oversized+" arquivo(s) acima de 650 MB: serão ignorados automaticamente.";
  }catch(e){$("#msg").textContent=e.message}
};
$$("[data-p]").forEach(b=>b.onclick=()=>{
  $$("#chips input").forEach(i=>{const e=exts.find(x=>x.ext===i.value);i.checked=b.dataset.p==="all"||(b.dataset.p==="risky"&&e.risky)});estimate();
});
$("#up").onchange=()=>{$("#upopt").hidden=$("#upnote").hidden=!$("#up").checked;estimate()};
$("#trust").onchange=()=>{if($("#trust").checked)$("#sig").checked=true};
const WARN="Arquivos que o VirusTotal não conhece serão ENVIADOS para análise e ficarão acessíveis a terceiros (pesquisadores e empresas de segurança).\n\nNão envie documentos pessoais ou confidenciais. Continuar?";
async function begin(path,list,upload){
  $("#msg").textContent="";
  if(upload&&!confirm(tr(WARN)))return;
  if("Notification" in window&&Notification.permission==="default")Notification.requestPermission();
  try{
    await api("/api/start",{path,exts:list,upload,confirm_upload:upload,upload_max_mb:+$("#upmax").value||32,
      signatures:$("#sig").checked,skip_trusted:$("#trust").checked,ignore:ignoreList()});
    $("#diff").hidden=true;poll();if(!timer)timer=setInterval(poll,1500);
  }catch(e){$("#msg").textContent=e.message}
}
$("#start").onclick=()=>begin($("#path").value,checked(),$("#up").checked);
$("#sendunk").onclick=()=>{
  const set=new Set();
  rows.filter(r=>r.veredito==="desconhecido").forEach(r=>{
    const n=r.arquivo.split(/[\\/]/).pop(),i=n.lastIndexOf(".");if(i>0)set.add(n.slice(i+1).toLowerCase());
  });
  begin(lastRoot,[...set],true);
};
$("#stop").onclick=()=>api("/api/stop",{});

async function poll(){
  const s=await api("/api/status");
  const active=["listing","hashing","signing","scanning"].includes(s.state);bf=active;busy();
  $("#quota").textContent="Cota de hoje: "+s.used+" de "+s.limit+" requisições";$("#qfill").style.width=Math.min(100,100*s.used/s.limit)+"%";
  $("#prog").hidden=s.state==="idle";$("#stop").hidden=!active;$("#start").disabled=active;
  $("#fill").style.width=(s.total?Math.round(100*s.done/s.total):0)+"%";
  $("#pt").textContent=(s.message||"")+(s.total?" · "+s.done+"/"+s.total:"")+(s.current?" · "+s.current:"");
  lastRoot=s.root;
  rows=await api("/api/results");
  const js=JSON.stringify(rows);if(js!==lastJson){lastJson=js;render()}
  const unk=rows.filter(r=>r.veredito==="desconhecido").length;
  $("#sendunk").hidden=active||!unk;$("#sendunk").textContent="Enviar "+unk+" desconhecidos ao VirusTotal";
  if(wasActive&&!active){
    const bad=rows.filter(r=>r.veredito==="malicioso").length;
    notify("Escaneamento concluído",bad?bad+" arquivo(s) malicioso(s) encontrado(s).":"Nenhum arquivo malicioso encontrado.");
    loadDiff();
  }
  wasActive=active;
  if(!active&&timer){clearInterval(timer);timer=null}
}
async function loadDiff(){
  const d=await api("/api/diff");$("#diff").hidden=!d.has;if(!d.has)return;
  const t=$("#difftxt");t.replaceChildren();
  const add=(label,list,cls)=>{if(!list.length)return;const det=el("details");det.appendChild(el("summary",cls,label+": "+list.length));
    const ul=el("ul");list.slice(0,50).forEach(x=>ul.appendChild(el("li","path",x)));det.appendChild(ul);t.appendChild(det)};
  add("Novos",d.new);add("Alterados",d.changed,"warn");add("Removidos",d.removed);
  add("Com mais detecções que antes",d.worse.map(w=>w.path+" ("+w.before+" → "+w.after+")"),"bad");
  if(!t.children.length)t.textContent="Nenhuma mudança desde "+new Date(d.previous*1000).toLocaleString()+".";
}
async function toggle(tr,r){
  if(tr.nextSibling&&tr.nextSibling.className==="det"){tr.nextSibling.remove();return}
  try{
    const d=await api("/api/details",{path:r.arquivo});
    const row=el("tr","det"),td=el("td");td.colSpan=6;
    if(d.label)td.appendChild(el("div","warn","Ameaça sugerida: "+d.label));
    if(d.type)td.appendChild(el("div","mut","Tipo: "+d.type));
    td.appendChild(el("div","mut","Assinatura: "+(d.assinatura||"não verificada")+(d.editora?" · "+d.editora:"")));
    if(d.observacao)td.appendChild(el("div","warn",d.observacao));
    if(d.engines.length){
      td.appendChild(el("div","v",d.engines.length+" engines detectaram:"));
      const ul=el("ul");d.engines.forEach(e=>ul.appendChild(el("li",e.c==="malicious"?"bad":"warn",e.e+": "+(e.r||e.c))));td.appendChild(ul);
    }else td.appendChild(el("div","mut","Nenhuma engine detectou (ou o arquivo ainda não foi consultado)."));
    row.appendChild(td);tr.after(row);
  }catch(e){$("#msg").textContent=e.message}
}
function render(){
  $("#res").hidden=!rows.length;
  const c={};rows.forEach(r=>c[r.veredito]=(c[r.veredito]||0)+1);
  const sum=$("#sum");sum.replaceChildren();
  const strip=el("div","strip"),lg=el("div","legend");
  for(const k in c){const i=el("i",CLS[k]||"unk");i.style.flex=c[k];i.title=k+": "+c[k];strip.appendChild(i);
    const l=el("span",CLS[k]||"unk");l.append(el("b",null,c[k]),k);lg.appendChild(l)}
  sum.append(strip,lg);
  const f=$("#filter"),cur=f.value;f.replaceChildren(new Option("Todos os vereditos",""));
  for(const k in c)f.appendChild(new Option(k,k));f.value=cur;
  const tb=$("#rows");tb.replaceChildren();
  for(const r of rows.filter(r=>!f.value||r.veredito===f.value).slice(0,1000)){
    const tr=el("tr","r "+(CLS[r.veredito]||"unk")),key=r.arquivo+"|"+r.veredito;
    if(!seen.has(key)){seen.add(key);tr.classList.add("in")}
    const td=(t,cls)=>{const d=el("td",cls,t);tr.appendChild(d);return d};
    td(r.veredito,"v "+(CLS[r.veredito]||"unk"));td(r.deteccoes);
    const pc=td(r.arquivo,"path");
    if(r.ameaca){pc.append(el("br"),el("small","warn","ameaça: "+r.ameaca))}
    if(r.observacao){pc.append(el("br"),el("small","mut",r.observacao))}
    if(r.engines.length){
      const det=el("details"),ul=el("ul");det.open=true;det.onclick=e=>e.stopPropagation();
      det.appendChild(el("summary","warn",r.engines.length+(r.engines.length===1?" antivírus detectou":" antivírus detectaram")));
      r.engines.forEach(e=>ul.appendChild(el("li",e.c==="malicious"?"bad":"warn",e.e+": "+(e.r||(e.c==="malicious"?"malicioso":"suspeito")))));
      det.appendChild(ul);pc.appendChild(det);
    }
    td(fmt(r.tamanho));
    const sg=td(r.assinatura||"");if(r.editora)sg.append(el("br"),el("small","mut",r.editora));
    const d=el("td");
    if(r.link){const a=el("a",null,r.sha256.slice(0,10)+"…");a.href=r.link;a.target="_blank";a.rel="noopener";a.onclick=e=>e.stopPropagation();d.appendChild(a)}
    tr.appendChild(d);tr.onclick=()=>toggle(tr,r);tb.appendChild(tr);
  }
}
$("#filter").onchange=render;
$("#csv").onclick=()=>{
  const q=v=>'"'+String(v==null?"":v).replace(/"/g,'""')+'"';
  const cols=["veredito","deteccoes","arquivo","tamanho","assinatura","editora","ameaca","sha256","link","observacao"];
  const body=rows.map(r=>cols.map(c=>q(r[c])).join(","));
  const a=document.createElement("a");
  a.href=URL.createObjectURL(new Blob(["\ufeff"+[cols.join(","),...body].join("\n")],{type:"text/csv"}));
  a.download="relatorio.csv";a.click();
};

/* ---------- URLs, domínios e IPs ---------- */
$("#indgo").onclick=async()=>{
  $("#indmsg").textContent="";
  try{
    await api("/api/ind/start",{items:$("#items").value.split("\n"),submit_urls:$("#subm").checked});
    pollInd();if(!indTimer)indTimer=setInterval(pollInd,1500);
  }catch(e){$("#indmsg").textContent=e.message}
};
$("#indstop").onclick=()=>api("/api/ind/stop",{});
async function pollInd(){
  const s=await api("/api/ind/status");const active=s.state==="running";bi=active;busy();
  $("#indstop").hidden=!active;$("#indgo").disabled=active;
  $("#indmsg").textContent=(s.message||"")+(s.total?" "+s.done+"/"+s.total:"");
  const tb=$("#indrows");tb.replaceChildren();
  for(const r of s.rows){
    const tr=el("tr"),td=(t,cls)=>{const d=el("td",cls,t);tr.appendChild(d);return d};
    td(r.veredito,"v "+(CLS[r.veredito]||"unk"));td(r.deteccoes);td(r.tipo);
    const al=td(r.alvo,"path");
    if(r.engines.length){const det=el("details");det.appendChild(el("summary",null,r.engines.length+" engines"));
      const ul=el("ul");r.engines.forEach(e=>ul.appendChild(el("li",null,e.e+": "+(e.r||e.c))));det.appendChild(ul);al.appendChild(det)}
    td(Object.entries(r.extra).map(([k,v])=>k+": "+v).join(" · "));
    const d=el("td");if(r.link){const a=el("a",null,"abrir");a.href=r.link;a.target="_blank";a.rel="noopener";d.appendChild(a)}
    tr.appendChild(d);tb.appendChild(tr);
  }
  if(!active&&indTimer){clearInterval(indTimer);indTimer=null;if(s.state==="done")notify("Verificação concluída",s.rows.length+" alvo(s) verificados.")}
}

$("#aboutbtn").onclick=()=>{$("#about").showModal();$("#about").scrollTop=0;};

/* ---------- chave de API ---------- */
function keyState(has){$("#keystate").textContent=has?"Já existe uma chave salva. Para trocar, cole a nova abaixo.":"Nenhuma chave cadastrada ainda."}
$("#keysave").onclick=async()=>{
  const m=$("#keymsg");m.className="mut";m.textContent="Testando a chave…";$("#keysave").disabled=true;
  try{await api("/api/key",{key:$("#key").value});$("#key").value="";$("#msg").textContent="";keyState(true);m.className="ok";m.textContent="Chave salva. Já pode escanear."}
  catch(e){m.className="err";m.textContent=e.message}
  finally{$("#keysave").disabled=false}
};
api("/api/key").then(j=>{keyState(j.has_key);if(!j.has_key)$("[data-tab=key]").click()}).catch(()=>{});

addEventListener("scroll",()=>$(".top").classList.toggle("solid",scrollY>20));
const ping=()=>fetch("/api/ping").catch(()=>{});ping();setInterval(ping,5000);
addEventListener("pagehide",()=>navigator.sendBeacon("/api/bye",new Blob(["{}"],{type:"application/json"})));
poll().catch(()=>{});pollInd().catch(()=>{});
const q0=new URLSearchParams(location.search).get("path");
if(q0){$("#path").value=q0;$("#list").click()}

/* ---------- cena, mapa e curiosidades ---------- */
const calm=matchMedia("(prefers-reduced-motion:reduce)").matches,go=id=>$("#"+id).scrollIntoView({behavior:calm?"auto":"smooth"});
let warping=false,painted;
/* acha as estrelas pintadas no fundo e cria uma cópia do fundo sem elas */
function paintedStars(){
  if(painted)return painted;
  const img=$('#cam img[src="/bg.webp"]'),fg=$('#cam img[src="/fg.webp"]');
  if(!img.complete||!img.naturalWidth||!fg.complete||!fg.naturalWidth)return null;
  const W=1672,H=941,read=i=>{const c=el("canvas"),g=c.getContext("2d",{willReadFrequently:true});c.width=W;c.height=H;g.drawImage(i,0,0,W,H);return[c,g,g.getImageData(0,0,W,H)]};
  const [c,g,out]=read(img),d=new Uint8ClampedArray(out.data),front=read(fg)[2].data,found=[];
  const L=i=>(d[i]+d[i+1]+d[i+2])/3,ring=[-5,5,-5*W,5*W,-4*W-4,-4*W+4,4*W-4,4*W+4];
  for(let y=5;y<H-5;y++)for(let X=5;X<W-5;X++){
    const q=y*W+X,i=q*4;
    if(front[i+3]>40||Math.hypot(X-24.1,y-2467.7)<2212||Math.hypot(X-1480.5,y-231.5)<90)continue;
    const near=ring.map(o=>(q+o)*4).sort((m,n)=>L(m)-L(n)),n=L(i)-L(near[4]);
    if(n<9)continue;
    for(let k=0;k<3;k++)out.data[i+k]=(d[near[1]+k]+d[near[2]+k]+d[near[3]+k])/3;
    if(n>22&&L(i)>50&&[-1,1,-W,W].every(o=>L(i)>=L((q+o)*4)))found.push({x:X,y,n});
  }
  g.putImageData(out,0,0);c.className="layer";
  return painted={list:found.sort((m,n)=>n.n-m.n).slice(0,700),sky:c,img};
}
addEventListener("load",()=>setTimeout(paintedStars,300));
/* posição do Sol e de cada estrela na tela (usado na ida e na volta) */
function scene(bg,W,H){
  const sr=sky.getBoundingClientRect(),cr=cam.getBoundingClientRect();
  const SX=Math.max(0,Math.min(W,cr.left+cr.width*.646)),SY=Math.max(0,Math.min(H,cr.top+cr.height*.553));
  const max=Math.hypot(Math.max(SX,W-SX),Math.max(SY,H-SY)),hr=hero.getBoundingClientRect();
  hero.style.transformOrigin=(SX-hr.left)+"px "+(SY-hr.top)+"px";
  const sky2=s=>{const X=(s.x+sr.left-cr.left)*1672/cr.width,Y=(s.y+sr.top-cr.top)*941/cr.height;return Math.hypot(X-24.1,Y-2467.7)>2216&&Math.hypot(X-1480.5,Y-231.5)>90};
  stars.forEach(s=>s.go=sky2(s));
  const st=stars.filter(s=>s.go).map(s=>({x:sr.left+s.x,y:sr.top+s.y,w:s.r*2,c:s.p>6?"#b9a8ff":"#fff",a:s.dust?.35:.85}))
    .concat((bg?bg.list:[]).map(s=>({x:cr.left+s.x/1672*cr.width,y:cr.top+s.y/941*cr.height,w:s.n>60?2.2:1.4,c:"#dfe8ff",a:Math.min(1,.35+s.n/90)})))
    .filter(s=>s.x>=0&&s.x<=W&&s.y>=0&&s.y<=H)
    .map(s=>({...s,dx:s.x-SX,dy:s.y-SY,d:Math.random()*.25,v:Math.random()*.8+.6}));
  return {SX,SY,max,st};
}
/* clarão dourado centrado no Sol */
function sunLight(x,SX,SY,r,a){
  const g=x.createRadialGradient(SX,SY,0,SX,SY,r);
  g.addColorStop(0,`rgba(255,250,225,${a})`);g.addColorStop(.18,`rgba(255,214,90,${a*.9})`);g.addColorStop(.5,`rgba(240,165,20,${a*.45})`);g.addColorStop(1,"rgba(220,130,0,0)");
  x.fillStyle=g;x.beginPath();x.arc(SX,SY,r,0,7);x.fill();
}
const GOLD="#eda915",smooth=k=>{k=Math.max(0,Math.min(1,k));return k*k*(3-2*k)};
function warp(){
  if(calm){location.hash="app";return}
  if(warping)return;
  const bg=paintedStars(),c=el("canvas"),x=c.getContext("2d"),W=c.width=innerWidth,H=c.height=innerHeight;c.id="warp";warping=true;
  const {SX,SY,max,st}=scene(bg,W,H);
  draw(performance.now());
  if(bg)bg.img.after(bg.sky); /* as estrelas saem da imagem */
  document.body.append(c);
  const t0=performance.now(),IN=1100,GROW=1500;
  const line=(s,m,n)=>{x.beginPath();x.moveTo(SX+s.dx*m,SY+s.dy*m);x.lineTo(SX+s.dx*n+.01,SY+s.dy*n);x.stroke()};
  (function step(now){
    if(!c.isConnected)return;const t=Math.max(0,now-t0);x.lineCap="round";
    if(t<IN){ /* 1: todas vão para o Sol */
      x.clearRect(0,0,W,H);
      const k=t/IN,at=(s,k)=>{const q=Math.max(0,Math.min(1,(k-s.d)/(1-s.d)));return 1-.97*q*q*q};
      for(const s of st){x.strokeStyle=s.c;x.globalAlpha=s.a;x.lineWidth=s.w;line(s,at(s,k-.09),at(s,k))}
    }else{ /* 2: o Sol incha e se expande até abrir o portal */
      x.clearRect(0,0,W,H);
      const u=t-IN;
      x.globalAlpha=1;
      /* uma única pulsada lenta: o Sol cresce até a luz cobrir a tela inteira */
      const k=Math.min(1,u/GROW),e=k*k*(3-2*k);
      sunLight(x,SX,SY,1+e*max*2.2,1);
      x.globalAlpha=e*e;x.fillStyle=GOLD;x.fillRect(0,0,W,H);x.globalAlpha=1;
    }
    requestAnimationFrame(step);
  })(t0);
  setTimeout(()=>document.body.classList.add("leaving"),IN+GROW/3);
  setTimeout(()=>{location.hash="app";document.body.classList.remove("leaving")},IN+GROW+50);
  setTimeout(()=>{c.style.transition="opacity 1.1s";c.style.opacity=0},IN+GROW+200); /* o clarão vira o fogo do fundo */
  setTimeout(()=>{c.remove();if(bg)bg.sky.remove();warping=false;hero.style.transformOrigin=""},IN+GROW+1350);
}
/* volta: o ouro recolhe para o Sol e as estrelas retornam aos seus lugares */
function unwarp(){
  if(calm){location.hash="home";return}
  if(warping)return;warping=true;
  const c=el("canvas"),x=c.getContext("2d"),W=c.width=innerWidth,H=c.height=innerHeight;c.id="warp";c.style.pointerEvents="auto";
  document.body.append(c);
  const COVER=600,SHRINK=1700,OUT=1300;
  let t0,bg,geo;
  const line=(s,m,n)=>{x.beginPath();x.moveTo(geo.SX+s.dx*m,geo.SY+s.dy*m);x.lineTo(geo.SX+s.dx*n+.01,geo.SY+s.dy*n);x.stroke()};
  function cover(now){ /* 1: a tela das ferramentas se dissolve em luz */
    t0??=now;const k=smooth((now-t0)/COVER);
    x.clearRect(0,0,W,H);x.globalAlpha=k;x.fillStyle=GOLD;x.fillRect(0,0,W,H);
    if(k<1){requestAnimationFrame(cover);return}
    addEventListener("hashchange",reveal,{once:true});location.hash="home";
  }
  function reveal(){
    bg=paintedStars();geo=scene(bg,W,H);
    if(bg){bg.sky.style.transition="";bg.sky.style.opacity=1;bg.img.after(bg.sky)}
    draw(performance.now());
    hero.classList.add("instant");document.body.classList.add("leaving");hero.offsetWidth;
    hero.classList.remove("instant");hero.classList.add("returning");document.body.classList.remove("leaving");
    t0=null;requestAnimationFrame(back);
  }
  function back(now){
    t0??=now;const t=now-t0,{SX,SY,max,st}=geo;
    x.clearRect(0,0,W,H);
    /* 2: a luz diminui até voltar ao Sol */
    const u=1-smooth(t/SHRINK),sun=Math.min(W,H)*.09;
    const fade=1-smooth((t-SHRINK)/(OUT*.8));
    x.globalAlpha=u*u;x.fillStyle=GOLD;x.fillRect(0,0,W,H);
    x.globalAlpha=1;if(fade>0)sunLight(x,SX,SY,sun+u*max*2.2,fade);
    /* 3: as estrelas saem do Sol; começam antes de a luz terminar de recolher */
    const k=(t-SHRINK*.65)/OUT;
    if(k>0){
      x.lineCap="round";
      const at=(s,q)=>{q=Math.max(0,Math.min(1,q/(1-s.d)));return .03+.97*(1-Math.pow(1-q,3))};
      for(const s of st){x.strokeStyle=s.c;x.globalAlpha=s.a*Math.min(1,k*5);x.lineWidth=s.w;line(s,at(s,k-.07),at(s,k))}
    }
    if(t<SHRINK*.65+OUT){requestAnimationFrame(back);return}
    /* 4: as estrelas desenhadas dão lugar às do cenário */
    c.style.pointerEvents="none";c.style.transition="opacity .6s";c.style.opacity=0;
    if(bg){bg.sky.style.transition="opacity .6s";bg.sky.style.opacity=0}
    setTimeout(()=>{c.remove();if(bg){bg.sky.remove();bg.sky.style.transition=bg.sky.style.opacity=""}
      hero.classList.remove("returning");hero.style.transformOrigin="";warping=false},650);
    for(const s of stars)s.go=false; /* o céu volta a desenhá-las enquanto o efeito some */
    draw(performance.now());
  }
  requestAnimationFrame(cover);
}
$$("[data-go]").forEach(b=>b.onclick=warp);
$("#back").onclick=unwarp;
function route(){const app=location.hash==="#app";document.body.classList.toggle("app",app);scrollTo({top:0,behavior:"instant"});if(!app&&(sky.width!==hero.clientWidth||sky.height!==hero.clientHeight))fit()}
addEventListener("hashchange",route);
const hero=$("#home"),cam=$("#cam"),sky=$("#sky"),cx=sky.getContext("2d");let stars=[],visible=true;
function fit(){
  const w=hero.clientWidth,h=hero.clientHeight,tall=w/h<1,ch=Math.max(tall?h*.68:h,w/1672*941)*1.03,cw=ch*1672/941;
  const x=Math.min(0,Math.max(w-cw,w/2-cw*(tall?.27:.5)));
  Object.assign(cam.style,{width:cw+"px",height:ch+"px",transform:`translate(${x}px,${h-ch+h*.015}px)`});
  cam.style.webkitMaskImage=cam.style.maskImage=tall?"linear-gradient(transparent,#000 22%)":"";
  sky.width=w;sky.height=h;
  stars=Array.from({length:Math.min(170,w*h/7000|0)},(_,i)=>{const dust=i%4===0;return{x:Math.random()*w,y:Math.random()*h*(dust?1:.55),r:dust?Math.random()*1.6+.4:Math.random()*.9+.2,v:dust?Math.random()*.22+.04:0,p:Math.random()*7,dust}});
  draw(0);
}
function draw(t){
  cx.clearRect(0,0,sky.width,sky.height);const boost=document.body.classList.contains("busy")?6:1;
  for(const s of stars){if(warping&&s.go)continue;
    if(!calm&&s.dust){s.x+=s.v*boost;s.y-=s.v*.35*boost;if(s.x>sky.width)s.x=0;if(s.y<0)s.y=sky.height}
    cx.globalAlpha=s.dust?.3:Math.min(1,.2+.8*Math.abs(Math.sin(t/900*(.3+s.p/3)+s.p*5)*Math.sin(t/1700*s.p+s.p))+(Math.sin(t/600+s.p*40)>.96?.8:0));
    cx.fillStyle=s.p>6?"#b9a8ff":"#fff";cx.beginPath();cx.arc(s.x,s.y,s.r,0,7);cx.fill();
  }
}
new IntersectionObserver(e=>visible=e[0].isIntersecting).observe(hero);
addEventListener("resize",()=>{if(hero.clientWidth)fit()});fit();route();
if(!calm){(function loop(t){if(visible)draw(t||0);requestAnimationFrame(loop)})()}
const cur=$(".cur");
addEventListener("pointermove",e=>{
  cur.style.translate=e.clientX+"px "+e.clientY+"px";cur.classList.toggle("big",!!e.target.closest("button,a,label,summary,tr.r"));
});
const FACTS=[
[0,"Luz do Sol","A luz do Sol leva cerca de 8 minutos e 20 segundos para chegar até nós.","Sunlight","Sunlight takes about 8 minutes and 20 seconds to reach us."],
[0,"Vênus","Em Vênus, uma volta em torno de si mesmo demora mais que uma volta em torno do Sol.","Venus","On Venus, one spin takes longer than one orbit around the Sun."],
[0,"Sentido contrário","Vênus gira ao contrário: lá o Sol nasce no oeste.","Backwards spin","Venus spins backwards: the Sun rises in the west there."],
[0,"Gigante","Júpiter tem mais que o dobro da massa de todos os outros planetas somados.","Giant","Jupiter has more than twice the mass of all the other planets combined."],
[0,"Mancha Vermelha","A Grande Mancha Vermelha de Júpiter é uma tempestade maior que a Terra.","Red Spot","Jupiter's Great Red Spot is a storm wider than Earth."],
[0,"Saturno","A densidade média de Saturno é menor que a da água.","Saturn","Saturn's average density is lower than that of water."],
[0,"Monte Olimpo","Em Marte há um vulcão com cerca de 22 km de altura, o Monte Olimpo.","Olympus Mons","Mars has a volcano about 22 km high, Olympus Mons."],
[0,"Pôr do sol azul","Em Marte, o céu ao redor do pôr do sol fica azulado.","Blue sunset","On Mars, the sky around the setting Sun looks bluish."],
[0,"Urano deitado","Urano é inclinado cerca de 98 graus e gira praticamente deitado.","Tilted Uranus","Uranus is tilted about 98 degrees and spins almost on its side."],
[0,"Ano de Netuno","Netuno leva cerca de 165 anos terrestres para dar uma volta no Sol.","Neptune's year","Neptune takes about 165 Earth years to orbit the Sun."],
[0,"Mercúrio","Mercúrio é o planeta mais próximo do Sol, mas Vênus é o mais quente.","Mercury","Mercury is closest to the Sun, but Venus is the hottest planet."],
[0,"Massa do Sol","O Sol concentra cerca de 99,8% da massa do Sistema Solar.","Mass of the Sun","The Sun holds about 99.8% of the Solar System's mass."],
[1,"Lua","A Lua se afasta da Terra cerca de 3,8 centímetros por ano.","Moon","The Moon moves about 3.8 centimetres away from Earth each year."],
[1,"Mesma face","A Lua gira no mesmo ritmo em que nos orbita, por isso vemos sempre a mesma face.","Same face","The Moon spins at the same rate it orbits us, so we always see one face."],
[1,"Pegadas","Sem vento nem chuva, pegadas na Lua podem durar milhões de anos.","Footprints","With no wind or rain, footprints on the Moon can last millions of years."],
[1,"Europa","Sob o gelo de Europa, lua de Júpiter, deve existir um oceano de água líquida.","Europa","Under the ice of Jupiter's moon Europa there is likely a liquid water ocean."],
[1,"Titã","Titã, lua de Saturno, tem lagos e rios de metano líquido.","Titan","Saturn's moon Titan has lakes and rivers of liquid methane."],
[1,"Io","Io, lua de Júpiter, é o corpo com mais atividade vulcânica do Sistema Solar.","Io","Jupiter's moon Io is the most volcanically active body in the Solar System."],
[1,"Encélado","Encélado, lua de Saturno, lança jatos de água para o espaço.","Enceladus","Saturn's moon Enceladus shoots jets of water into space."],
[1,"Ganimedes","Ganimedes é uma lua maior que o planeta Mercúrio.","Ganymede","Ganymede is a moon bigger than the planet Mercury."],
[1,"Velocidade da Terra","A Terra viaja ao redor do Sol a cerca de 107 mil km/h.","Earth's speed","Earth travels around the Sun at about 107,000 km/h."],
[1,"Dias mais longos","A rotação da Terra está desacelerando e os dias ficam um pouco mais longos.","Longer days","Earth's rotation is slowing, so days are getting slightly longer."],
[1,"Idade da Terra","A Terra tem cerca de 4,5 bilhões de anos.","Age of Earth","Earth is about 4.5 billion years old."],
[1,"Eclipse perfeito","O Sol é cerca de 400 vezes maior que a Lua e está cerca de 400 vezes mais longe.","Perfect eclipse","The Sun is about 400 times wider than the Moon and about 400 times farther."],
[2,"Estrelas de nêutrons","Uma colher de chá do material delas pesaria bilhões de toneladas.","Neutron stars","A teaspoon of their material would weigh billions of tonnes."],
[2,"Pulsares","Algumas estrelas de nêutrons giram centenas de vezes por segundo.","Pulsars","Some neutron stars spin hundreds of times per second."],
[2,"Vizinha","A estrela mais próxima depois do Sol, Proxima Centauri, está a 4,2 anos-luz.","Neighbour","The closest star after the Sun, Proxima Centauri, is 4.2 light-years away."],
[2,"Cores","Estrelas azuis são mais quentes que estrelas vermelhas.","Colours","Blue stars are hotter than red stars."],
[2,"Átomos","Boa parte dos átomos do seu corpo foi forjada dentro de estrelas.","Atoms","Many of the atoms in your body were forged inside stars."],
[2,"Futuro do Sol","Daqui a uns 5 bilhões de anos, o Sol vai virar uma gigante vermelha.","The Sun's future","In about 5 billion years, the Sun will become a red giant."],
[2,"Anã branca","O Sol deve terminar como uma anã branca, do tamanho aproximado da Terra.","White dwarf","The Sun should end as a white dwarf, roughly the size of Earth."],
[2,"Núcleo solar","No centro do Sol a temperatura chega a cerca de 15 milhões de graus Celsius.","Solar core","The centre of the Sun reaches about 15 million degrees Celsius."],
[2,"UY Scuti","Há estrelas tão grandes que, no lugar do Sol, engoliriam a órbita de Júpiter.","UY Scuti","Some stars are so big that, in the Sun's place, they would swallow Jupiter's orbit."],
[2,"Estrelas duplas","Muitas estrelas vivem em pares ou grupos, orbitando umas às outras.","Double stars","Many stars live in pairs or groups, orbiting each other."],
[2,"Supernova","Uma supernova pode brilhar por semanas tanto quanto uma galáxia inteira.","Supernova","For weeks, a supernova can shine as brightly as a whole galaxy."],
[2,"Ouro","Colisões de estrelas de nêutrons produzem elementos pesados, como o ouro.","Gold","Neutron star collisions make heavy elements such as gold."],
[3,"Via Láctea","Nossa galáxia tem algo entre 100 e 400 bilhões de estrelas.","Milky Way","Our galaxy has somewhere between 100 and 400 billion stars."],
[3,"Ano galáctico","O Sol leva cerca de 230 milhões de anos para contornar a galáxia.","Galactic year","The Sun takes about 230 million years to circle the galaxy."],
[3,"Andrômeda","A galáxia de Andrômeda está a cerca de 2,5 milhões de anos-luz de nós.","Andromeda","The Andromeda galaxy is about 2.5 million light-years away."],
[3,"Buraco negro central","No centro da Via Láctea há um buraco negro com cerca de 4 milhões de massas solares.","Central black hole","At the centre of the Milky Way is a black hole of about 4 million solar masses."],
[3,"Primeira foto","A primeira imagem da sombra de um buraco negro foi divulgada em 2019.","First picture","The first image of a black hole's shadow was released in 2019."],
[3,"Tempo lento","Perto de um buraco negro, o tempo passa mais devagar para quem observa de longe.","Slow time","Near a black hole, time runs slower as seen from far away."],
[3,"Passado","Olhar longe é olhar para o passado: a luz traz imagens antigas.","The past","Looking far means looking back in time: light brings old images."],
[3,"Idade do Universo","O Universo tem cerca de 13,8 bilhões de anos.","Age of the Universe","The Universe is about 13.8 billion years old."],
[3,"Expansão","O Universo está se expandindo cada vez mais depressa.","Expansion","The Universe is expanding faster and faster."],
[3,"Matéria comum","Tudo o que é feito de átomos é só cerca de 5% do Universo.","Ordinary matter","Everything made of atoms is only about 5% of the Universe."],
[3,"Eco do Big Bang","Ainda detectamos a radiação que sobrou do Universo jovem.","Big Bang echo","We still detect radiation left over from the young Universe."],
[3,"Exoplanetas","Já foram confirmados milhares de planetas em torno de outras estrelas.","Exoplanets","Thousands of planets around other stars have been confirmed."],
[4,"Silêncio","O som não se propaga no vácuo do espaço.","Silence","Sound does not travel through the vacuum of space."],
[4,"Primeiro satélite","O Sputnik 1, lançado em 1957, foi o primeiro satélite artificial.","First satellite","Sputnik 1, launched in 1957, was the first artificial satellite."],
[4,"Primeiro humano","Yuri Gagarin foi o primeiro ser humano no espaço, em 1961.","First human","Yuri Gagarin was the first human in space, in 1961."],
[4,"Primeira mulher","Valentina Tereshkova foi a primeira mulher no espaço, em 1963.","First woman","Valentina Tereshkova was the first woman in space, in 1963."],
[4,"Na Lua","Doze pessoas já caminharam na Lua, entre 1969 e 1972.","On the Moon","Twelve people walked on the Moon between 1969 and 1972."],
[4,"Brasileiro","Marcos Pontes foi o primeiro brasileiro no espaço, em 2006.","A Brazilian","Marcos Pontes was the first Brazilian in space, in 2006."],
[4,"Estação Espacial","Quem está na Estação Espacial vê cerca de 16 nasceres do sol por dia.","Space Station","People on the Space Station see about 16 sunrises a day."],
[4,"Voyager 1","A Voyager 1, lançada em 1977, é o objeto humano mais distante da Terra.","Voyager 1","Voyager 1, launched in 1977, is the most distant human-made object."],
[4,"James Webb","O telescópio James Webb observa a cerca de 1,5 milhão de km da Terra.","James Webb","The James Webb telescope works about 1.5 million km from Earth."],
[4,"Crescer no espaço","Sem peso, a coluna se alonga e astronautas ficam alguns centímetros mais altos.","Growing in space","Weightless, the spine stretches and astronauts get a few centimetres taller."],
[4,"Lágrimas","Em microgravidade, as lágrimas não escorrem: formam bolhas no rosto.","Tears","In microgravity tears do not fall: they pool on your face."],
[4,"Hubble","O telescópio Hubble está em órbita desde 1990.","Hubble","The Hubble telescope has been in orbit since 1990."]];
/* animações das curiosidades: uma cena por título (320x180) */
const showScene=(()=>{
const cv=$("#fact-art"),g=cv.getContext("2d"),TAU=Math.PI*2;
g.scale(2,2);
const C=(x,y,r,f)=>{g.fillStyle=f;g.beginPath();g.arc(x,y,Math.max(0,r),0,TAU);g.fill()};
const L=(x,y,a,b,s,w=2)=>{g.strokeStyle=s;g.lineWidth=w;g.beginPath();g.moveTo(x,y);g.lineTo(a,b);g.stroke()};
const E=(x,y,a,b,s="#556",w=1,r=0,i=0,f=TAU)=>{g.strokeStyle=s;g.lineWidth=w;g.beginPath();g.ellipse(x,y,Math.max(0,a),Math.max(0,b),r,i,f);g.stroke()};
const R=(x,y,w,h,f)=>{g.fillStyle=f;g.fillRect(x,y,w,h)};
const T=(s,x,y,f="#fff",z=14)=>{g.fillStyle=f;g.font=z+"px sans-serif";g.textAlign="center";g.fillText(s,x,y)};
const P=(x,y,a,b,t)=>[x+a*Math.cos(t),y+b*Math.sin(t)];
const O=(x,y,a,b,t,r,f)=>{E(x,y,a,b);C(...P(x,y,a,b,t),r,f)};
const stars=(n=40)=>{for(let i=0;i<n;i++)C(i*97%320,i*53%180,.8,"#778")};
const F1=v=>v%1;
const sun=(x=160,y=90,r=28)=>{C(x,y,r+6,"rgba(255,180,40,.25)");C(x,y,r,"#ffc53d")};
const earth=(x,y,r)=>{C(x,y,r,"#2f7de0");C(x-r*.3,y-r*.2,r*.35,"#3fae6a");C(x+r*.35,y+r*.3,r*.25,"#3fae6a")};
const moon=(x,y,r)=>{C(x,y,r,"#c9c9d1");C(x-r*.3,y-r*.2,r*.22,"#999aa6");C(x+r*.3,y+r*.3,r*.16,"#999aa6")};
const spin=(x,y,r,a,f="#e8e8ff")=>L(x,y,...P(x,y,r,r,a),f);
const man=(x,y,h=1,f="#fff")=>{C(x,y-24*h,7,f);L(x,y-17*h,x,y,f,4);L(x,y-12*h,x-10,y-6*h,f);L(x,y-12*h,x+10,y-6*h,f);L(x,y,x-7,y+14*h,f);L(x,y,x+7,y+14*h,f)};
const rocket=(x,y)=>{R(x-7,y-18,14,30,"#eee");L(x-7,y-18,x,y-30,"#f66",3);L(x+7,y-18,x,y-30,"#f66",3);C(x,y-8,4,"#4af");C(x,y+18+Math.random()*3,6,"#fa3")};
const sat=(x,y)=>{R(x-6,y-6,12,12,"#ddd");R(x-30,y-4,20,8,"#47c");R(x+10,y-4,20,8,"#47c")};
const hole=(x,y,r,t)=>{for(let i=3;i>0;i--)E(x,y,r+i*12,(r+i*12)*.35,`rgba(255,150,50,${.9-i*.2})`,5,-.2);C(x,y,r,"#000");E(x,y,r+2,r+2,"#fc8",2);C(...P(x,y,r+26,(r+26)*.35,t*2),3,"#fff")};
const galaxy=(x,y,s,t)=>{for(let i=0;i<150;i++){const d=3+i%50*1.7,a=(i%3)*TAU/3+d*.07+t*.3+(i%7)*.05;C(x+d*s*Math.cos(a),y+d*s*.5*Math.sin(a),1.3,"#cbd0ff")}C(x,y,9*s,"#ffe9b0")};
const jupiter=(x,y,r)=>{C(x,y,r,"#d9a878");for(const k of[-.5,0,.45])L(x-r*.82,y+r*k,x+r*.82,y+r*k,"#a96f4c",r*.13)};
const planetMoon=(t,f,p="#d9a878")=>{stars();C(40,90,70,p);f(210,90,42)};
const SCENES={
"Luz do Sol":t=>{sun(40,90);earth(285,90,16);const k=F1(t/4);for(let i=0;i<4;i++)C(70+k*195-i*12,90,4-i,"#ffe27a");T("8 min 20 s",165,140)},
"Vênus":t=>{sun();const p=P(160,90,115,65,t);E(160,90,115,65);C(...p,16,"#e8b56b");spin(...p,16,-t*.9)},
"Sentido contrário":t=>{C(90,90,34,"#2f7de0");spin(90,90,34,t);C(230,90,34,"#e8b56b");spin(230,90,34,-t);T("↺",90,150);T("↻",230,150)},
"Gigante":t=>{jupiter(95,90,62+Math.sin(t*2)*2);for(let i=0;i<7;i++)C(215+i%3*30,60+Math.floor(i/3)*30+Math.sin(t*2+i)*3,9-i,"#9ad");T(">",175,96,"#fff",24)},
"Mancha Vermelha":t=>{jupiter(160,90,85);for(let i=4;i>0;i--)E(195,112,i*8,i*5,"#c0432f",3,0,t*3+i,t*3+i+5)},
"Saturno":t=>{R(0,110,320,70,"#1d5fa8");const y=92+Math.sin(t*2)*6;C(160,y,32,"#e6cf8f");E(160,y,58,13,"#c9b27a",5,-.2);E(160,112,70+Math.sin(t*2)*8,7,"#8cf")},
"Monte Olimpo":t=>{stars();g.fillStyle="#b5522f";g.beginPath();g.moveTo(30,170);g.lineTo(145,30);g.lineTo(175,30);g.lineTo(290,170);g.fill();for(let i=0;i<6;i++){const k=F1(t/2+i/6);C(160+(i-3)*8*k,30-k*25,3+k*5,`rgba(255,140,60,${1-k})`)}T("22 km",265,60)},
"Pôr do sol azul":t=>{const y=60+F1(t/6)*100;R(0,0,320,180,"#7a4a35");C(160,y,55,"rgba(90,160,255,.45)");C(160,y,14,"#eaf6ff");R(0,135,320,45,"#4a2316")},
"Urano deitado":t=>{stars();C(160,90,40,"#8fe0e6");E(160,90,12,68,"#bdf",3,.14);L(70,82,250,98,"#fff",1);spin(160,90,40,t*2,"#267")},
"Ano de Netuno":t=>{sun(160,90,16);O(160,90,45,28,t*4,6,"#2f7de0");O(160,90,140,75,t*.1,11,"#46d");T("165",285,30)},
"Mercúrio":t=>{sun(30,90);C(95,90,8,"#aaa");C(180,90,17,"#e8b56b");for(let i=0;i<5;i++){const k=F1(t+i/5);E(180,90,17+k*25,17+k*25,`rgba(255,90,40,${1-k})`,2)}T("464 °C",180,160,"#fa7")},
"Massa do Sol":t=>{sun(100,90,66+Math.sin(t*2)*3);for(let i=0;i<6;i++)C(250+Math.cos(t+i)*28,90+Math.sin(t+i)*45,2,"#9cf");T("99,8%",100,96,"#421",22)},
"Lua":t=>{const k=F1(t/5),x=200+k*70;earth(80,90,36);moon(x,90,16);L(125,90,x-22,90,"#889",1);T("+3,8 cm",200,140)},
"Mesma face":t=>{earth(160,90,24);E(160,90,100,62);const p=P(160,90,100,62,t);moon(...p,17);C(...P(...p,10,10,Math.atan2(90-p[1],160-p[0])),5,"#f55")},
"Pegadas":t=>{stars();R(0,100,320,80,"#77777f");const n=Math.floor(t*2)%10;for(let i=0;i<n;i++){g.fillStyle="#44444c";g.beginPath();g.ellipse(40+i*28,130+(i%2)*18,10,5,0,0,TAU);g.fill()}},
"Europa":t=>planetMoon(t,(x,y,r)=>{C(x,y,r+8,"#dceeff");g.save();g.beginPath();g.arc(x,y,r-2,0,TAU);g.clip();R(x-r,y-r,2*r,2*r,"#1763a6");for(let i=0;i<5;i++)E(x,y-24+i*13,30+Math.sin(t*2+i)*8,3,"#7cd",2);g.restore()}),
"Titã":t=>{R(0,0,320,180,"#6b4a1c");C(260,40,28,"#e6cf8f");E(260,40,46,9,"#c9b27a",3,-.2);R(0,105,320,75,"#2b1c0d");for(let i=0;i<5;i++)E((i*70+t*20)%360-20,125+i*11,26,3,"#b98",2,0,0,Math.PI)},
"Io":t=>planetMoon(t,(x,y,r)=>{C(x,y,r,"#e8d24a");for(const a of[-1.4,.3,2.4]){C(...P(x,y,r*.7,r*.7,a),7,"#a43");for(let i=0;i<5;i++){const k=F1(t+i/5);C(...P(x,y,r+k*30,r+k*30,a+(i-2)*.08),3,`rgba(255,100,30,${1-k})`)}}}),
"Encélado":t=>planetMoon(t,(x,y,r)=>{C(x,y,r,"#eef6ff");for(let i=0;i<30;i++){const k=F1(t*.6+i/30);C(x+(i%5-2)*16*k,y+r+k*45,2,`rgba(180,225,255,${1-k})`)}},"#e6cf8f"),
"Ganimedes":t=>{stars();moon(100,90,48+Math.sin(t*2)*2);C(230,90,36,"#a89c8c");T(">",175,96,"#fff",24)},
"Velocidade da Terra":t=>{sun(160,90,22);const a=t*2;E(160,90,120,65);for(let i=1;i<9;i++)C(...P(160,90,120,65,a-i*.08),9-i,"rgba(90,170,255,.4)");earth(...P(160,90,120,65,a),13);T("107 000 km/h",160,175)},
"Dias mais longos":t=>{const k=t%8;earth(160,85,50);spin(160,85,66,k*4-k*k*.18);E(160,85,68,68);T("24 h +",160,170)},
"Idade da Terra":t=>{earth(160,75,46);const k=F1(t/5);R(40,145,240,6,"#334");R(40,145,240*k,6,"#8f7bff");T((4.5*k).toFixed(1)+" × 10⁹",160,172)},
"Eclipse perfeito":t=>{stars();sun(160,90,42);const x=160+Math.sin(t*.8)*110;C(x,90,42,"#05060c");E(x,90,42,42,"#445")},
"Estrelas de nêutrons":t=>{const y=Math.min(1,F1(t/3)*2);C(160,45+y*75,7,"#dff");E(160,45+y*75,16,6,"#ccc",3);L(176,45+y*75,215,30+y*75,"#ccc",4);R(90,135+y*8,140,8,"#789");if(y==1)for(let i=-3;i<4;i++)L(160,143,160+i*30,170,"#f96")},
"Pulsares":t=>{stars();for(const s of[0,Math.PI]){const a=t*7+s;g.fillStyle="rgba(150,200,255,.45)";g.beginPath();g.moveTo(160,90);g.lineTo(...P(160,90,150,90,a-.12));g.lineTo(...P(160,90,150,90,a+.12));g.fill()}C(160,90,14,"#fff")},
"Vizinha":t=>{stars();sun(45,90,20);C(275,90,8,"#f76");for(let x=75;x<260;x+=14)C(x,90,1.5,"#99a");C(75+F1(t/5)*185,90,4,"#fff");T("4,2 ly",165,130)},
"Cores":t=>{C(90,90,42+Math.sin(t*6)*3,"#6aa8ff");C(230,90,42+Math.sin(t*2),"#ff6a4a");T("30 000 °C",90,165);T("3 000 °C",230,165)},
"Átomos":t=>{man(160,110,2.2,"#8f7bff");for(let i=0;i<24;i++){const k=F1(t/3+i/24),a=i*2.4;C(160+Math.cos(a)*150*(1-k),90+Math.sin(a)*100*(1-k),2.5,"#ffd36b")}},
"Futuro do Sol":t=>{const k=F1(t/6);C(100,90,22+k*66,`rgb(255,${200-k*140},${60-k*20})`);earth(215,90,9)},
"Anã branca":t=>{const k=Math.min(1,F1(t/6)*1.5),r=70-k*55;for(let i=0;i<3;i++)E(160,90,r+k*(30+i*18),r+k*(30+i*18),`rgba(140,180,255,${.6-i*.18})`,4);C(160,90,r,k<1?"#ff8a4a":"#f4f8ff")},
"Núcleo solar":t=>{sun(160,90,78);C(160,90,45,"#ff8a1f");C(160,90,22+Math.sin(t*5)*4,"#fff6d0");T("15 000 000 °C",160,175)},
"UY Scuti":t=>{C(20,90,135+Math.sin(t)*4,"#d9542f");E(20,90,118,118,"#fff",1);sun(20,90,3);C(...P(20,90,118,118,Math.sin(t*.5)*.7),5,"#d9a878")},
"Estrelas duplas":t=>{stars();E(160,90,70,35);C(...P(160,90,70,35,t*1.5),24,"#ffc53d");C(...P(160,90,70,35,t*1.5+Math.PI),16,"#6aa8ff")},
"Supernova":t=>{stars();const k=F1(t/3);for(let i=0;i<30;i++)C(...P(160,90,k*170,k*110,i*TAU/30),4*(1-k),"#fb6");C(160,90,8+45*Math.sin(Math.PI*k),`rgba(255,250,220,${1-k})`)},
"Ouro":t=>{const k=F1(t/4);stars();if(k<.6){const r=90*(1-k/.6);C(...P(160,90,r,r*.5,k*25),10,"#dff");C(...P(160,90,r,r*.5,k*25+Math.PI),10,"#dff")}else for(let i=0;i<30;i++){const d=(k-.6)*330*(.5+i%3*.25);C(...P(160,90,d,d*.6,i*2.4),4,"#ffd23d")}},
"Via Láctea":t=>galaxy(160,90,1.5,t),
"Ano galáctico":t=>{galaxy(160,90,1.4,t*.3);O(160,90,85,45,t,6,"#ff5");T("230 × 10⁶",265,170)},
"Andrômeda":t=>{galaxy(230,70,.9,t);earth(35,150,12);const k=F1(t/4);C(200-k*155,80+k*65,4,"#ffe27a")},
"Buraco negro central":t=>{galaxy(160,90,1.6,t);hole(160,90,15,t)},
"Primeira foto":t=>{R(80,10,160,160,"#000");for(let i=0;i<5;i++)E(160,90,42+i*2,42+i*2,`rgba(255,${120+i*20},30,.5)`,9);E(160,92,45,45,"#ffd27a",10,0,.4,2.7);if(t%3<.15)R(0,0,320,180,"#fff");T("2019",280,165)},
"Tempo lento":t=>{hole(70,90,24,t);for(const[x,s]of[[155,.5],[260,3]]){E(x,90,28,28,"#fff",2);spin(x,90,23,t*s)}},
"Passado":t=>{C(270,60,13,"#ffc");earth(35,120,18);for(let i=0;i<4;i++){const k=F1(t/4+i/4);E(270,60,k*240,k*240,`rgba(255,230,150,${1-k})`,2,0,2.4,3.3)}},
"Idade do Universo":t=>{const k=F1(t/5);for(let i=0;i<60;i++)C(...P(160,80,k*(20+i*3),k*(12+i*1.7),i*2.4),1.6,"#cde");T((13.8*k).toFixed(1)+" × 10⁹",160,172)},
"Expansão":t=>{const k=F1(t/6),s=.4+k*k;for(let i=0;i<14;i++)galaxy(160+Math.cos(i*2.4)*(20+i*9)*s,90+Math.sin(i*2.4)*(12+i*5)*s,.09,t)},
"Matéria comum":t=>{for(let i=0;i<100;i++){const x=110+i%10*11,y=30+Math.floor(i/10)*11;C(x,y,4,i<5?`rgba(255,210,70,${.6+.4*Math.sin(t*4)})`:"#2b2d50")}T("5%",70,40,"#ffd246",22)},
"Eco do Big Bang":t=>{for(let i=0;i<220;i++)C(i*83%320,i*47%180,3,`hsla(${20+200*(i%3)/2},80%,55%,${.25+.25*Math.sin(t*2+i)})`);for(let i=0;i<3;i++){const r=F1(t/4+i/3)*170;E(160,90,r,r,"#fff")}},
"Exoplanetas":t=>{sun(90,90,30);O(90,90,55,20,t*2,5,"#6cf");sun(245,60,16);O(245,60,45,15,t*3,4,"#f9a");sun(230,140,11);O(230,140,32,10,t*4,3,"#9f8")},
"Silêncio":t=>{stars();man(60,100,1.4);man(260,100,1.4);for(let i=0;i<3;i++){const k=F1(t/2+i/3);E(70,70,k*70,k*70,`rgba(255,255,255,${1-k})`,2,0,-.8,.8)}T("✕",165,75,"#f66",26)},
"Primeiro satélite":t=>{earth(160,240,120);const x=F1(t/6)*360-20,y=70-Math.sin(x/320*Math.PI)*30;for(const d of[-6,0,6,12])L(x,y,x-40,y+d,"#ccd",1);C(x,y,10,"#e8e8f0");T("1957",280,30)},
"Primeiro humano":t=>{stars();earth(160,250,130);rocket(160,150-F1(t/4)*190);T("1961",280,30)},
"Primeira mulher":t=>{stars();earth(40,190,80);const y=80+Math.sin(t)*15;C(180,y,30,"#ddd");C(180,y,18,"#247");C(180,y,9,"#f3c7a0");T("1963",280,30)},
"Na Lua":t=>{stars();moon(160,270,140);man(160,112-Math.abs(Math.sin(t*2))*35,1.3);L(230,135,230,90,"#ccc");R(230,90,28,17,"#e55");T("12",50,40,"#fff",24)},
"Brasileiro":t=>{stars();rocket(100,170-F1(t/4)*200);R(195,60,80,52,"#1b9e4b");L(205,86,235,66,"#fd3",3);L(235,66,265,86,"#fd3",3);L(265,86,235,106,"#fd3",3);L(235,106,205,86,"#fd3",3);C(235,86,11,"#236");T("2006",235,140)},
"Estação Espacial":t=>{const a=t*2.5,day=Math.cos(a)>0;sun(20,90,16);earth(175,90,45);C(175,90,45,"rgba(0,0,20,.2)");sat(...P(175,90,95,60,a+Math.PI));T("×16",290,30,day?"#fff":"#fc5",18)},
"Voyager 1":t=>{stars();sun(20,150,10);const x=110+F1(t/8)*170,y=95-F1(t/8)*55;L(22,148,x,y,"#445",1);E(x,y,14,18,"#eee",4,.5,1.6,4.7);L(x,y,x+30,y+10,"#ccc");R(x+26,y+6,10,8,"#999")},
"James Webb":t=>{stars();earth(35,90,20);L(60,90,205,90,"#445",1);const y=90+Math.sin(t)*6;for(let i=0;i<7;i++){const[a,b]=i?P(255,y,18,18,i*TAU/6):[255,y];C(a,b,10,"#ffd04a")}L(215,y+32,295,y+32,"#c9f",6);T("1,5 × 10⁶ km",135,80)},
"Crescer no espaço":t=>{const h=1.6+Math.min(1,F1(t/4)*2)*.5;man(150,120,h);L(200,151,200,45,"#99a");for(let y=50;y<150;y+=10)L(200,y,210,y,"#99a",1);T("↑",150,30,"#8f8",20)},
"Lágrimas":t=>{C(160,90,60,"#f3c7a0");for(const x of[138,182]){C(x,75,7,"#333");C(x+(x<160?-9:9),90,3+F1(t/4)*13,"rgba(110,190,255,.85)")}E(160,112,20,9,"#633",3,0,0,Math.PI)},
"Hubble":t=>{stars();earth(160,260,140);const x=160+Math.sin(t*.6)*80;g.save();g.translate(x,70);g.rotate(-.3);R(-32,-12,58,24,"#cfd4e0");R(26,-14,6,28,"#888");R(-18,-42,20,28,"#47c");R(-18,14,20,28,"#47c");g.restore();T("1990",280,30)}
};
const still=matchMedia("(prefers-reduced-motion: reduce)").matches;
let scene=null;
function paintScene(ms){g.clearRect(0,0,320,180);g.lineCap="round";if(scene)scene(still?1.5:ms/1000)}
(function loop(ms){if(!still&&scene&&cv.offsetParent)paintScene(ms||0);requestAnimationFrame(loop)})();
return k=>{scene=SCENES[k];paintScene(performance.now())};
})();
let bag=[],last=null;
function drawFact(){
  if(!bag.length){bag=FACTS.slice();for(let i=bag.length-1;i>0;i--){const j=Math.floor(Math.random()*(i+1));[bag[i],bag[j]]=[bag[j],bag[i]]}
    if(bag[bag.length-1]===last)bag.unshift(bag.pop())}
  last=bag.pop();$("#fact-title").textContent=last[1];$("#fact").textContent=last[2];
  showScene(last[1]);
}
$("#fact-die").onclick=()=>{drawFact();if(!matchMedia("(prefers-reduced-motion: reduce)").matches)$("#fact-die svg").animate([{rotate:"0deg"},{rotate:"360deg"}],{duration:500,easing:"ease-out"})};
drawFact();
if(q0)location.hash="app";

/* ---------- rotação da Terra (WebGL) ---------- */
(function(){
  const c=$("#earth"),gl=c.getContext("webgl",{premultipliedAlpha:false});if(!gl)return;
  const sh=(type,src)=>{const s=gl.createShader(type);gl.shaderSource(s,src);gl.compileShader(s);return s},p=gl.createProgram();
  gl.attachShader(p,sh(gl.VERTEX_SHADER,"attribute vec2 a;void main(){gl_Position=vec4(a,0,1);}"));
  gl.attachShader(p,sh(gl.FRAGMENT_SHADER,`precision highp float;uniform sampler2D b,e,g;uniform float off,t,hide;
  float h(vec2 c){return fract(sin(dot(c,vec2(127.1,311.7)))*43758.5453);}
  float tw(vec2 c){float r=h(c);return sin(t*(.8+r*4.)+r*40.)*sin(t*(.3+h(c+7.)*1.7)+r*9.);}
  vec3 img(vec2 q){return texture2D(g,q/vec2(1672.,941.)).rgb;}
  vec3 soft(vec2 q,float k){return (img(q+vec2(k,0.))+img(q-vec2(k,0.))+img(q+vec2(0.,k))+img(q-vec2(0.,k))+img(q+k*.7)+img(q-k*.7)+img(q+vec2(k,-k)*.7)+img(q-vec2(k,-k)*.7))/8.;}
  void main(){vec2 px=vec2(gl_FragCoord.x,941.-gl_FragCoord.y),v=px-vec2(24.1405,2467.6975);vec2 m=(px-vec2(1480.5,231.5))/76.;float r2=dot(m,m);
  if(r2<1.){float z=sqrt(1.-r2),cl=sqrt(1.-m.y*m.y),lon=atan(m.x,z)+t*.09;
    lon=abs(mod(lon+1.,4.)-2.)-1.;vec2 q=vec2(1480.5,231.5)+76.*vec2(sin(lon)*cl,m.y);
    vec3 alb=clamp((img(q)+.03)/(soft(q,11.)+.03),.5,1.7);
    gl_FragColor=vec4(soft(px,6.)*alb,smoothstep(1.,.9,r2));return;}
  float d=2209.0459-length(v);if(d<0.){float star=dot(img(px)-soft(px,4.),vec3(.333));
    float a=clamp((star-.05)*5.,0.,1.)*max(0.,tw(floor(px/7.)));gl_FragColor=vec4(.85,.9,1.,a*(1.-hide));return;}
  float u=fract(((atan(v.y,v.x)-(-1.5834))*2209.0459-off)/672.0000);
  vec3 col=texture2D(b,px/vec2(1672.,941.)).rgb+texture2D(e,vec2(u,d/332.5487)).rgb-.502;
  gl_FragColor=vec4(col,smoothstep(6.,45.,d));}`));
  gl.linkProgram(p);gl.useProgram(p);
  gl.bindBuffer(gl.ARRAY_BUFFER,gl.createBuffer());gl.bufferData(gl.ARRAY_BUFFER,new Float32Array([-1,-1,3,-1,-1,3]),gl.STATIC_DRAW);
  gl.enableVertexAttribArray(0);gl.vertexAttribPointer(0,2,gl.FLOAT,false,0,0);
  const load=(url,unit,name)=>new Promise(ok=>{const i=new Image();i.onload=()=>{
    gl.activeTexture(gl.TEXTURE0+unit);gl.bindTexture(gl.TEXTURE_2D,gl.createTexture());
    gl.texImage2D(gl.TEXTURE_2D,0,gl.RGB,gl.RGB,gl.UNSIGNED_BYTE,i);
    for(const k of [gl.TEXTURE_WRAP_S,gl.TEXTURE_WRAP_T])gl.texParameteri(gl.TEXTURE_2D,k,gl.CLAMP_TO_EDGE);
    gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MIN_FILTER,gl.LINEAR);gl.uniform1i(gl.getUniformLocation(p,name),unit);ok()};i.src=url});
  Promise.all([load("/base.webp",0,"b"),load("/earth.webp",1,"e"),load("/bg.webp",2,"g")]).then(()=>{
    const off=gl.getUniformLocation(p,"off"),time=gl.getUniformLocation(p,"t"),hide=gl.getUniformLocation(p,"hide");let last=-99;
    const frame=t=>{if(visible&&t-last>33){last=t;gl.uniform1f(off,t/1000*9);gl.uniform1f(time,t/1000);gl.uniform1f(hide,warping?1:0);gl.drawArrays(gl.TRIANGLES,0,3)}if(!calm)requestAnimationFrame(frame)};
    frame(0);
  });
})();

/* ---------- fundo dourado em chamas (WebGL) ---------- */
(function(){
  const c=$("#fire"),gl=c.getContext("webgl",{alpha:false});
  if(!gl){c.classList.add("nogl");return}
  const sh=(type,src)=>{const s=gl.createShader(type);gl.shaderSource(s,src);gl.compileShader(s);return s},p=gl.createProgram();
  gl.attachShader(p,sh(gl.VERTEX_SHADER,"attribute vec2 a;void main(){gl_Position=vec4(a,0,1);}"));
  gl.attachShader(p,sh(gl.FRAGMENT_SHADER,`precision mediump float;uniform vec2 res;uniform float t;
  float h(vec2 c){c=fract(c*vec2(.1031,.1137));c+=dot(c,c.yx+19.19);return fract((c.x+c.y)*c.x);}
  float n(vec2 q){vec2 i=floor(q),f=fract(q);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+1.),f.x),f.y);}
  float fbm(vec2 q){float v=0.,a=.5;for(int i=0;i<5;i++){v+=a*n(q);q=q*2.03+vec2(1.7,9.2);a*=.5;}return v;}
  void main(){vec2 uv=gl_FragCoord.xy/res,q=vec2(uv.x*res.x/res.y,uv.y)*2.6;
    float w=fbm(q*1.3-vec2(0.,t*.55));
    float f=fbm(q+vec2(w*1.4-.7,-t*.42+w));
    float pulse=.5+.5*sin(t*1.8),low=1.-uv.y;
    float heat=clamp((f-.5)*1.9+.42+low*low*.38+(pulse-.5)*.2,0.,1.);
    vec3 col=mix(vec3(.80,.48,.02),vec3(.97,.70,.08),smoothstep(0.,.45,heat));
    col=mix(col,vec3(1.,.84,.30),smoothstep(.4,.75,heat));
    col=mix(col,vec3(1.,.95,.70),smoothstep(.72,1.,heat));
    float tongue=fbm(vec2(q.x*2.4+w,q.y*1.1-t*1.3));
    col+=vec3(.20,.13,.02)*smoothstep(.48,.8,tongue)*smoothstep(.65,0.,uv.y)*(.7+.6*pulse);
    vec2 g=vec2(q.x*11.+sin(q.y*3.+t)*.6,q.y*11.-t*3.2),id=floor(g);
    float spark=step(.95,h(id))*smoothstep(.22,0.,length(fract(g)-.5))*(.5+.5*sin(t*6.+h(id+3.)*40.));
    col+=vec3(.5,.42,.2)*spark;
    gl_FragColor=vec4(col,1.);}`));
  gl.linkProgram(p);
  if(!gl.getProgramParameter(p,gl.LINK_STATUS)){c.classList.add("nogl");return}
  gl.useProgram(p);
  gl.bindBuffer(gl.ARRAY_BUFFER,gl.createBuffer());gl.bufferData(gl.ARRAY_BUFFER,new Float32Array([-1,-1,3,-1,-1,3]),gl.STATIC_DRAW);
  gl.enableVertexAttribArray(0);gl.vertexAttribPointer(0,2,gl.FLOAT,false,0,0);
  const res=gl.getUniformLocation(p,"res"),time=gl.getUniformLocation(p,"t");
  const paintFire=t=>{
    const w=Math.ceil(c.clientWidth*.5),h=Math.ceil(c.clientHeight*.5);if(!w)return;
    if(c.width!==w||c.height!==h){c.width=w;c.height=h;gl.viewport(0,0,w,h)}
    gl.uniform2f(res,w,h);gl.uniform1f(time,t/1000%600);gl.drawArrays(gl.TRIANGLES,0,3);
  };
  if(calm){const still=()=>paintFire(2000);addEventListener("hashchange",still);addEventListener("resize",still);still();return}
  let last=-99;
  (function frame(t){if(t-last>33&&document.body.classList.contains("app")){last=t;paintFire(t)}requestAnimationFrame(frame)})(0);
})();

/* ---------- idioma ---------- */
const EN={"← Voltar ao início": "← Back to home", "Explorar": "Explore", "Descobrir": "Discover", "Sobre": "About", "Sobre o Deep Space": "About Deep Space", "O Deep Space (antes Pente-fino) verifica arquivos e pastas do seu computador usando o VirusTotal, um serviço que reúne dezenas de antivírus. Também consulta URLs, domínios e IPs.": "Deep Space (formerly Pente-fino) checks files and folders on your computer using VirusTotal, a service that combines dozens of antivirus engines. It also checks URLs, domains and IPs.", "Como funciona": "How it works", "Cadastre sua chave na aba": "Add your key in the tab", "Escolha um arquivo ou uma pasta e clique em": "Choose a file or folder and click", "O programa calcula a impressão digital (SHA-256) de cada arquivo e pergunta ao VirusTotal se ele já é conhecido.": "The app computes each file’s fingerprint (SHA-256) and asks VirusTotal whether it already knows it.", "O resultado mostra quantos antivírus detectaram alguma ameaça.": "The result shows how many antivirus engines detected a threat.", "Privacidade:": "Privacy:", "por padrão, só a impressão digital é enviada. O arquivo em si só é enviado se você marcar essa opção e confirmar, e então fica acessível a terceiros.": "by default only the fingerprint is sent. The file itself is sent only if you tick that option and confirm, and it then becomes available to third parties.", "Limites:": "Limits:", "arquivos acima de 650 MB são ignorados. Ele não substitui um antivírus e não remove ameaças, e um resultado “limpo” não garante que o arquivo seja seguro.": "files over 650 MB are skipped. It does not replace an antivirus or remove threats, and a “clean” result does not guarantee a file is safe.", "Fechar": "Close", "ALÉM DO CONHECIDO": "BEYOND THE KNOWN", "Nem tudo que chega do espaço é amigo. Verifique antes de abrir.": "Not everything from space is friendly. Check before you open it.", "EXPLORAR O UNIVERSO": "EXPLORE THE UNIVERSE", "Arquivos": "Files", "URLs, domínios e IPs": "URLs, domains and IPs", "Chave de API": "API key", "Investigue arquivos e pastas": "Investigate files and folders", "Escolha um arquivo ou uma pasta, marque os tipos de arquivo e veja o que é perigoso.": "Choose a file or folder, pick the file types and see what is dangerous.", "Escolher arquivo…": "Choose file…", "Escolher pasta…": "Choose folder…", "Aguardando seleção…": "Waiting for selection…", "Listar arquivos": "List files", "Tipos de arquivo": "File types", "Só executáveis e scripts": "Executables and scripts only", "Todos": "All", "Nenhum": "None", "Opções": "Options", "Verificar assinatura digital dos executáveis": "Check the digital signature of executables", "(disponível só no Windows)": "(Windows only)", "Pular arquivos com assinatura válida de editoras conhecidas (economiza cota)": "Skip files validly signed by known publishers (saves quota)", "Enviar arquivos desconhecidos ao VirusTotal": "Upload unknown files to VirusTotal", "Enviar só arquivos até": "Upload only files up to", "Atenção: arquivos enviados ficam acessíveis a terceiros. Cada envio gasta de 3 a 5 requisições da cota diária.": "Warning: uploaded files become available to third parties. Each upload uses 3 to 5 requests of the daily quota.", "Ignorar:": "Ignore:", "Escanear selecionados": "Scan selected", "Parar": "Stop", "Mudanças desde a varredura anterior": "Changes since the previous scan", "Resultados": "Results", "Baixar CSV": "Download CSV", "Clique em uma linha para ver os detalhes.": "Click a row to see details.", "Veredito": "Verdict", "Detecções": "Detections", "Arquivo": "File", "Tamanho": "Size", "Assinatura": "Signature", "Verifique URLs, domínios e IPs": "Check URLs, domains and IPs", "Um alvo por linha: URL, domínio ou IP (até 50). Cada consulta gasta 1 requisição.": "One target per line: URL, domain or IP (up to 50). Each lookup uses 1 request.", "Enviar URLs desconhecidas para análise (gasta mais requisições)": "Submit unknown URLs for analysis (uses more requests)", "Verificar": "Check", "Tipo": "Type", "Alvo": "Target", "Sua chave do VirusTotal": "Your VirusTotal key", "Testar e salvar": "Test and save", "Como conseguir sua chave (grátis)": "How to get your key (free)", "Crie uma conta em": "Create an account at", "Confirme o cadastro pelo e-mail que o VirusTotal enviar (veja também o spam).": "Confirm your sign-up through the email VirusTotal sends (check spam too).", "Entre na sua conta": "Sign in to your account", "Clique no seu nome de usuário, no canto superior direito, e escolha": "Click your username in the top-right corner and choose", "Copie a chave, cole no campo acima e clique em": "Copy the key, paste it in the field above and click", "A chave gratuita permite 4 consultas por minuto e 500 por dia, e não pode ser usada em produtos ou serviços comerciais. Ela é pessoal: não compartilhe. Aqui ela fica salva em texto no arquivo .env, neste computador.": "The free key allows 4 lookups per minute and 500 per day, and may not be used in commercial products or services. It is personal: do not share it. Here it is saved as plain text in the .env file on this computer.", "Cole o caminho do arquivo ou da pasta, ex.: C:\\Users\\voce\\Downloads": "Paste the file or folder path, e.g. C:\\Users\\you\\Downloads", "padrões separados por vírgula, ex.: *.log, saves, cache": "comma-separated patterns, e.g. *.log, saves, cache", "Cole aqui sua chave de API": "Paste your API key here", "Já existe uma chave salva. Para trocar, cole a nova abaixo.": "A key is already saved. To change it, paste the new one below.", "Nenhuma chave cadastrada ainda.": "No key saved yet.", "Testando a chave…": "Testing the key…", "Chave salva. Já pode escanear.": "Key saved. You can scan now.", "O VirusTotal recusou essa chave.": "VirusTotal rejected this key.", "A chave tem 64 caracteres (letras de a a f e números). Copie de novo.": "The key has 64 characters (letters a to f and digits). Copy it again.", "Não consegui testar a chave agora. Confira a internet e tente de novo em um minuto.": "Could not test the key now. Check your connection and try again in a minute.", "Arquivo ou pasta não encontrado.": "File or folder not found.", "Digite pelo menos um alvo.": "Enter at least one target.", "Marque pelo menos um tipo de arquivo.": "Tick at least one file type.", "Atenção: VT_API_KEY não encontrada. Cadastre a sua na aba Chave de API para poder escanear.": "Warning: VT_API_KEY not found. Add yours in the API key tab to scan.", "Nenhum arquivo com extensão encontrado nessa pasta.": "No files with an extension found in this folder.", "Calculando hashes": "Computing hashes", "Verificando assinaturas digitais": "Checking digital signatures", "Consultando VirusTotal": "Querying VirusTotal", "Consultando e enviando": "Querying and uploading", "Concluído.": "Done.", "Parado pelo usuário.": "Stopped by user.", "Cota diária atingida.": "Daily quota reached.", "Cota diária atingida. Rode de novo amanhã para continuar.": "Daily quota reached. Run again tomorrow to continue.", "Chave de API inválida ou sem permissão.": "Invalid API key or no permission.", "Verificação concluída": "Check complete", "Escaneamento concluído": "Scan complete", "Nenhum arquivo malicioso encontrado.": "No malicious files found.", "Todos os vereditos": "All verdicts", "malicioso": "malicious", "suspeito": "suspicious", "limpo": "clean", "desconhecido": "unknown", "ignorado": "skipped", "erro": "error", "assinado": "signed", "pendente": "pending", "em análise": "analyzing", "abrir": "open", "Nenhuma engine detectou (ou o arquivo ainda não foi consultado).": "No engine detected it (or the file has not been looked up yet).", "Novos": "New", "Alterados": "Changed", "Removidos": "Removed", "Curiosidades do universo": "Wonders of the universe", "Luz do Sol": "Sunlight", "Vênus": "Venus", "Lua": "Moon", "Via Láctea": "Milky Way", "Estrelas de nêutrons": "Neutron stars", "A luz que sai do Sol leva cerca de 8 minutos e 20 segundos para chegar até nós.": "Light leaving the Sun takes about 8 minutes and 20 seconds to reach us.", "Em Vênus, uma volta em torno de si mesmo demora mais que uma volta em torno do Sol.": "On Venus, one spin on its axis takes longer than one orbit around the Sun.", "A Lua se afasta da Terra cerca de 3,8 centímetros por ano.": "The Moon drifts away from Earth by about 3.8 centimetres a year.", "Nossa galáxia tem algo entre 100 e 400 bilhões de estrelas.": "Our galaxy has somewhere between 100 and 400 billion stars.", "Uma colher de chá do material delas pesaria bilhões de toneladas.": "A teaspoon of their material would weigh billions of tonnes.", "Arquivos que o VirusTotal não conhece serão ENVIADOS para análise e ficarão acessíveis a terceiros (pesquisadores e empresas de segurança).\n\nNão envie documentos pessoais ou confidenciais. Continuar?": "Files unknown to VirusTotal will be UPLOADED for analysis and become available to third parties (researchers and security companies).\n\nDo not upload personal or confidential documents. Continue?"},RX=[["^Cota de hoje: (\\d+) de (\\d+) requisições$", "Today’s quota: $1 of $2 requests"], ["^(\\d+) arquivos selecionados · até \\d+ consultas \\(menos se já estiverem em cache\\) · ~(\\d+) min · cota restante hoje: (\\d+)(.*)$", "$1 files selected · up to $1 lookups (fewer if cached) · ~$2 min · quota left today: $3"], ["^1 arquivo selecionado · cota restante hoje: (\\d+)$", "1 file selected · quota left today: $1"], ["^(\\d+) arquivos?$", "$1 file(s)"], ["^(\\d+) antivírus detect(?:ou|aram)$", "$1 antivirus detected it"], ["^(\\d+) engines detectaram:$", "$1 engines detected it:"], ["^Enviar (\\d+) desconhecidos ao VirusTotal$", "Upload $1 unknown files to VirusTotal"], ["^(\\d+) arquivo\\(s\\) acima de 650 MB.*$", "$1 file(s) over 650 MB will be skipped."], ["^(\\d+) arquivo\\(s\\) malicioso\\(s\\) encontrado\\(s\\)\\.$", "$1 malicious file(s) found."], ["^(\\d+) alvo\\(s\\) verificados\\.$", "$1 target(s) checked."], ["^Ameaça sugerida: (.*)$", "Suggested threat: $1"], ["^Tipo: (.*)$", "Type: $1"], ["^ameaça: (.*)$", "threat: $1"], ["^maior que (\\d+) MB: (?:ignorado|não enviado)$", "over $1 MB: skipped"], ["^(Novos|Alterados|Removidos): (\\d+)$", "$1: $2"], ["^Cadastre sua chave em .*$", "Add your key under “API key”."]].map(([a,b])=>[new RegExp(a),b]);
FACTS.forEach(f=>{EN[f[1]]=f[3];EN[f[2]]=f[4]});
Object.assign(EN,{"Sortear outra":"Draw another"});
let lang="pt";try{lang=localStorage.getItem("lang")||"pt"}catch(e){}
function tr(s){
  if(lang!=="en"||!s)return s;const k=s.trim();if(!k)return s;
  if(EN[k])return s.replace(k,()=>EN[k]);
  for(const [a,b] of RX)if(a.test(k))return s.replace(k,()=>k.replace(a,b));
  const i=k.indexOf(" · ");return i>0?k.split(" · ").map(tr).join(" · "):s;
}
const ATTR=["placeholder","aria-label","alt"];
function paint(n){
  if(n.nodeType===3){if(n.data!==n._out)n._pt=n.data;const v=tr(n._pt);n._out=v;if(n.data!==v)n.data=v;return}
  if(n.nodeType!==1||n.matches("script,style,td.path,#key,textarea.x"))return n.nodeType===1&&n.matches("td.path")?n.querySelectorAll("small,details").forEach(paint):undefined;
  for(const a of ATTR){const v=n.getAttribute(a);if(!v)continue;n._a=n._a||{};const m=n._a[a]=n._a[a]&&v===n._a[a].out?n._a[a]:{pt:v};m.out=tr(m.pt);if(v!==m.out)n.setAttribute(a,m.out)}
  n.childNodes.forEach(paint);
}
new MutationObserver(l=>l.forEach(m=>m.type==="childList"?m.addedNodes.forEach(paint):paint(m.target))).observe(document.body,{subtree:true,childList:true,characterData:true,attributes:true,attributeFilter:ATTR});
function setLang(l){
  lang=l;try{localStorage.setItem("lang",l)}catch(e){}
  document.documentElement.lang=l==="en"?"en":"pt-BR";paint(document.body);
  $$("[data-lang]").forEach(b=>b.classList.toggle("on",b.dataset.lang===l));
}
$$("[data-lang]").forEach(b=>b.onclick=()=>setLang(b.dataset.lang));setLang(lang);
</script></body></html>
"""
