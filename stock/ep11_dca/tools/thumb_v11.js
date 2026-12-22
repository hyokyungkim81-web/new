// 11편 썸네일 v2 (유튜브 인기 적립식 썸네일 벤치마킹: 아래 큰 두 줄+검은 테두리, 위 노란 따옴표, 화면 속 차트+빨간 화살표, 오른쪽 놀란 얼굴 자리)
const { chromium } = require('playwright'); const fs=require('fs');
const d=JSON.parse(fs.readFileSync('../data/chart_data.json')).y26;
const Y='#FFE14A',R='#FF3B3B',G='#3DF08F';
function chart(x,y,w,h,col){const v=d.map(r=>r[1]);const mn=4000,mx=9400;
 const pts=v.map((p,i)=>`${(x+w*i/(v.length-1)).toFixed(1)},${(y+h-h*(p-mn)/(mx-mn)).toFixed(1)}`).join(' ');
 return `<svg style="position:absolute;left:0;top:0" width="1280" height="720"><polyline points="${pts}" fill="none" stroke="${col}" stroke-width="7" stroke-linejoin="round"/></svg>`;}
const bx=JSON.parse(fs.readFileSync('../data/box_2011_2020.json'));
function chartBox(){const mn=1400,mx=2650,x=70,y=190,w=640,h=240;const pts=bx.map((r,i)=>`${(x+w*i/(bx.length-1)).toFixed(1)},${(y+h-h*(r[1]-mn)/(mx-mn)).toFixed(1)}`).join(' ');
 return `<svg style="position:absolute;left:0;top:0" width="1280" height="720"><polyline points="${pts}" fill="none" stroke="#E23030" stroke-width="6" stroke-linejoin="round"/></svg>`;}
const YR=JSON.parse(fs.readFileSync('../data/chart_data.json')).yearly.filter(d=>d.y<2026);
function bars29(){const z=315,sc=2.6;return YR.map((d,i)=>{const v=d.dca1,hh=Math.abs(v)*sc;return `<div style="position:absolute;left:${68+i*22}px;top:${v>0?z-hh:z}px;width:16px;height:${hh}px;background:${v>0?'#22B573':'#E23030'}"></div>`}).join('')+`<div style="position:absolute;left:60px;top:${z}px;width:660px;border-top:2px solid #888"></div>`;}
const css=`@font-face{font-family:P;src:url(../thumbs/Pretendard-ExtraBold.woff2)}
body{margin:0;width:1280px;height:720px;overflow:hidden;font-family:P;background:linear-gradient(160deg,#1b2a44 0%,#0a0f1a 70%)}
.s{position:absolute;color:#fff;letter-spacing:-0.045em;line-height:1;-webkit-text-stroke:14px #000;paint-order:stroke fill;white-space:nowrap}
.scr{position:absolute;left:40px;top:120px;width:700px;height:330px;background:#f4f6fa;border-radius:18px;box-shadow:0 10px 40px rgba(0,0,0,.6)}
.q{position:absolute;left:50%;transform:translateX(-50%);top:22px;background:${Y};color:#111;font-size:54px;padding:6px 30px 12px;border-radius:12px;letter-spacing:-0.04em;white-space:nowrap}
.badge{position:absolute;padding:8px 22px 14px;border-radius:14px;font-size:58px;color:#fff;letter-spacing:-0.04em;border:5px solid #000}
.face{position:absolute;right:20px;top:70px;font-size:380px;line-height:1;font-family:'Noto Color Emoji'}
.arr{position:absolute;font-size:200px;color:${R};-webkit-text-stroke:8px #000;paint-order:stroke fill;font-family:P}`;
const screen=(lab)=>`<div class="scr"></div><div style="position:absolute;left:62px;top:134px;font-size:34px;color:#333;letter-spacing:-0.03em">${lab}</div>`+chart(70,190,640,240,'#E23030');
const V={
V1:`${screen('2026 코스피')}<div class="q">"매달 꼬박꼬박 샀는데…"</div>
<div class="badge" style="left:330px;top:380px;background:${G};color:#08121F;font-size:44px">한 번에 산 사람 +17.5%</div>
<div class="face">😱</div>
<div class="s" style="left:40px;top:470px;font-size:104px">적립식 1년 성적표</div>
<div class="s" style="left:40px;top:585px;font-size:124px;color:${R}">-16.6% <span style="color:${Y}">처참</span></div>`,
V2:`<div class="scr"></div><div style="position:absolute;left:62px;top:134px;font-size:34px;color:#333">1월 시작 1년 적립 · 1997~2025</div>${bars29()}<div class="q" style="left:40px;transform:none">새해 결심 1순위 "매달 적립식"</div>
<div class="face">🫣</div>
<div class="badge" style="left:975px;top:478px;background:${R}">11번 손실</div>
<div class="s" style="left:40px;top:470px;font-size:100px">적립식이면 무조건 번다?</div>
<div class="s" style="left:40px;top:585px;font-size:124px"><span style="color:${Y}">29번 중</span> <span style="color:${R}">11번 잃었다</span></div>`,
V3:`<div class="scr"></div><div style="position:absolute;left:62px;top:134px;font-size:34px;color:#333">2011.1 ~ 2020.3 코스피</div>
${chartBox()}
<div class="q">"9년 동안 매달 부었는데"</div>
<div class="face">😨</div>
<div class="s" style="left:40px;top:470px;font-size:104px">111번 넣고도</div>
<div class="s" style="left:40px;top:585px;font-size:124px"><span style="color:${R}">-29%</span> <span style="color:${Y}">박스피의 배신</span></div>`};
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1280,height:720}});
for(const [k,v] of Object.entries(V)){fs.writeFileSync(k+'.html',`<html><head><meta charset=utf-8><style>${css}</style></head><body>${v}</body></html>`);await p.goto('file://'+process.cwd()+'/'+k+'.html');await p.waitForTimeout(600);await p.screenshot({path:'../thumbs/'+k+'.png'});}
await b.close();})();
