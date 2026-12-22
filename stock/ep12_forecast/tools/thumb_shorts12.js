// 12편 쇼츠 세로 표지(1080x1920), 11편 SH 스타일. 얼굴은 이모지 임시
const { chromium } = require('playwright'); const fs=require('fs'); const path=require('path');
const T=path.join(__dirname,'../thumbs');
const CD=JSON.parse(fs.readFileSync(path.join(__dirname,'../data/chart_data.json')));
const Y='#FFE14A',R='#FF3B3B',G='#3DF08F';
function line(arr,mn,mx,x,y,w,h){const p=arr.map((r,i)=>`${(x+w*i/(arr.length-1)).toFixed(1)},${(y+h-h*(r[1]-mn)/(mx-mn)).toFixed(1)}`).join(' ');
 return `<svg style="position:absolute;left:0;top:0" width="1080" height="1920"><polyline points="${p}" fill="none" stroke="#E23030" stroke-width="9" stroke-linejoin="round"/></svg>`;}
const css=`@font-face{font-family:P;src:url(Pretendard-ExtraBold.woff2)}
body{margin:0;width:1080px;height:1920px;overflow:hidden;font-family:P;background:linear-gradient(170deg,#1b2a44 0%,#0a0f1a 70%)}
.s{position:absolute;left:0;width:1080px;text-align:center;color:#fff;letter-spacing:-0.045em;line-height:1.05;-webkit-text-stroke:18px #000;paint-order:stroke fill;white-space:nowrap}
.q{position:absolute;left:50%;transform:translateX(-50%);background:${Y};color:#111;font-size:66px;padding:10px 36px 16px;border-radius:14px;letter-spacing:-0.04em;white-space:nowrap}
.scr{position:absolute;left:60px;top:740px;width:820px;height:400px;background:#f4f6fa;border-radius:22px;box-shadow:0 10px 40px rgba(0,0,0,.6)}
.lab{position:absolute;left:90px;top:758px;font-size:44px;color:#333;letter-spacing:-0.03em}
.face{position:absolute;font-size:200px;line-height:1;font-family:'Noto Color Emoji'}
.badge{position:absolute;white-space:nowrap;padding:10px 26px 16px;border-radius:16px;letter-spacing:-0.04em;border:6px solid #000}
.t{position:absolute;width:144px;height:165px;border-radius:14px;text-align:center;color:#08121F;font-size:36px;padding-top:12px;box-sizing:border-box}`;
const tiles=CD.table.map((t,i)=>{const bad=t.up||t.dn;return `<div class="t" style="left:${84+(i%5)*157}px;top:${762+Math.floor(i/5)*182}px;background:${bad?R:G}">${t.y}<svg width="90" height="90" viewBox="0 0 100 100" style="display:block;margin:4px auto"><path d="${bad?'M18 18L82 82M82 18L18 82':'M14 54L40 80L86 24'}" stroke="#08121F" stroke-width="17" fill="none" stroke-linecap="round"/></svg></div>`}).join('');
const S={
SH1:`<div class="q" style="top:190px">"코스피 1만 2,600 간다"</div>
<div class="s" style="top:305px;font-size:120px">그날 샀더니</div>
<div class="scr"></div><div class="lab">2026 코스피</div>${line(CD.y26,4000,9400,100,850,740,260)}
<div class="face" style="left:365px;top:1150px">😱</div>
<div class="s" style="top:430px;font-size:280px;color:${R}">-43%</div>`,
SH2:`<div class="q" style="top:190px">"전문가 말이니까 믿어도 되죠?"</div>
<div class="s" style="top:305px;font-size:120px">증권사 전망 10년</div>
<div class="scr"></div>${tiles}
<div class="face" style="left:365px;top:1160px">🤯</div>
<div class="s" style="top:460px;font-size:220px;color:${R}">7번 틀림</div>`};
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
for(const [k,v] of Object.entries(S)){const f=path.join(T,k+'.html');fs.writeFileSync(f,`<html><head><meta charset=utf-8><style>${css}</style></head><body>${v}</body></html>`);await p.goto('file://'+f);await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);await p.screenshot({path:path.join(T,k+'.jpg'),type:'jpeg',quality:92});fs.unlinkSync(f);}
await b.close();})();
