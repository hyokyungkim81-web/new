// 12편 썸네일 v2: 산타랠리 v3와 같은 톤(ep10_santa/thumbs/STYLE.md). 숫자는 research_and_backtest.md 그대로
// 사용: node thumb_v12_face.js <얼굴 png> <출력 폴더>
const { chromium } = require('playwright'); const fs=require('fs'); const path=require('path');
const FACE=path.resolve(process.argv[2]), OUT=path.resolve(process.argv[3]);
const FONT=path.join(__dirname,'../thumbs/Pretendard-ExtraBold.woff2');
const Y='#FFE600',R='#FF1F1F';const d=JSON.parse(fs.readFileSync(path.join(__dirname,'../data/chart_data.json'))).y26;
function chart(W,H,x,y,w,h,sw){const v=d.map(r=>r[1]),mn=Math.min(...v),mx=Math.max(...v);const p=v.map((q,i)=>[x+w*i/(v.length-1),y+h-h*(q-mn)/(mx-mn)]);const s=p.map(a=>a.map(n=>n.toFixed(1)).join(',')).join(' ');const [ex,ey]=p[p.length-1],a=sw*2.2;
 return `<svg style="position:absolute;left:0;top:0;filter:drop-shadow(0 0 14px ${R})" width="${W}" height="${H}"><defs><linearGradient id="g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="${R}" stop-opacity=".45"/><stop offset="1" stop-color="${R}" stop-opacity="0"/></linearGradient></defs><polygon points="${x},${y+h*1.4} ${s} ${ex},${y+h*1.4}" fill="url(#g)"/><polyline points="${s}" fill="none" stroke="${R}" stroke-width="${sw}" stroke-linejoin="round"/><polygon points="${ex-a},${ey-4} ${ex+a},${ey-4} ${ex},${ey+a*1.5}" fill="${R}"/></svg>`;}
const css=(w,h)=>`@font-face{font-family:P;src:url(file://${FONT})}body{margin:0;width:${w}px;height:${h}px;overflow:hidden;font-family:P;position:relative;background:#050507}
.s{position:absolute;color:#fff;letter-spacing:-0.055em;line-height:1;-webkit-text-stroke:20px #000;paint-order:stroke fill;white-space:nowrap;filter:drop-shadow(0 8px 10px rgba(0,0,0,.8))}.c{left:0;right:0;text-align:center}
.r{color:${R};-webkit-text-stroke:16px #fff}.f{position:absolute;filter:contrast(1.12) saturate(1.25) brightness(1.12)}`;
const bg=`<img class="f" src="file://${FACE}" style="width:1750px;left:-270px;top:-20px"><div style="position:absolute;inset:0;background:linear-gradient(90deg,rgba(90,0,6,.75) 0,rgba(60,0,4,.35) 45%,transparent 62%)"></div>`;
const vbg=`<img class="f" src="file://${FACE}" style="height:1600px;left:-1560px;top:0px"><div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(90,0,6,.35) 0,transparent 25%,transparent 48%,rgba(40,0,3,.92) 68%,#120002 100%)"></div>`;
const P={
X1:[1280,720,`${bg}${chart(1280,720,30,60,590,250,14)}
<div class="s" style="left:34px;top:34px;font-size:56px;-webkit-text-stroke-width:14px">2026년 코스피</div>
<div class="s" style="left:34px;top:366px;font-size:98px">1만2600 간다더니</div>
<div class="s" style="left:22px;top:478px;font-size:232px;color:${Y}">5064</div>`],
X2:[1280,720,`${bg}
<div class="s" style="left:36px;top:64px;font-size:112px">증권사 전망</div><div class="s" style="left:36px;top:192px;font-size:112px">믿고 샀더니</div>
<div class="s r" style="left:22px;top:352px;font-size:250px">-43%</div>
<div class="s" style="left:38px;top:636px;font-size:44px;-webkit-text-stroke-width:12px">2026.6.25 코스피 매수 → 12.11</div>`],
X3:[1280,720,`${bg}
<div class="s" style="left:36px;top:64px;font-size:112px">증권사 전망</div>
<div class="s" style="left:36px;top:196px;font-size:112px;color:${Y}">10년 중</div>
<div class="s r" style="left:24px;top:352px;font-size:190px">7번 틀림</div>`],
XS1:[1080,1920,`${vbg}<div class="s c" style="top:1050px;font-size:140px">1만2600 믿었다가</div><div class="s c r" style="top:1215px;font-size:340px">-43%</div>`],
XS2:[1080,1920,`${vbg}<div class="s c" style="top:1055px;font-size:140px">증권사 전망 10년</div><div class="s c" style="top:1225px;font-size:270px;color:${Y}">7번 틀림</div>`]};
(async()=>{const b=await chromium.launch();await Promise.all(Object.entries(P).map(async([k,[w,h,v]])=>{const p=await b.newPage({viewport:{width:w,height:h}});const f=`/tmp/t12_${k}.html`;fs.writeFileSync(f,`<meta charset=utf-8><style>${css(w,h)}</style><body>${v}</body>`);await p.goto('file://'+f);await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);await p.screenshot({path:path.join(OUT,k+'.jpg'),type:'jpeg',quality:92});}));await b.close();})();
