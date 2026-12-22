// 11편 쇼츠 세로 썸네일(1080x1920), 본편 V2 스타일: 위 노란 따옴표, 실제 코스피 차트, 큰 숫자, 놀란 얼굴(이모지 임시)
const { chromium } = require('playwright'); const fs=require('fs');
const CD=JSON.parse(fs.readFileSync('../data/chart_data.json')); const bx=JSON.parse(fs.readFileSync('../data/box_2011_2020.json'));
const Y='#FFE14A',R='#FF3B3B',G='#3DF08F';
function line(arr,mn,mx,x,y,w,h){const p=arr.map((r,i)=>`${(x+w*i/(arr.length-1)).toFixed(1)},${(y+h-h*(r[1]-mn)/(mx-mn)).toFixed(1)}`).join(' ');
 return `<svg style="position:absolute;left:0;top:0" width="1080" height="1920"><polyline points="${p}" fill="none" stroke="#E23030" stroke-width="9" stroke-linejoin="round"/></svg>`;}
const css=`@font-face{font-family:P;src:url(../thumbs/Pretendard-ExtraBold.woff2)}
body{margin:0;width:1080px;height:1920px;overflow:hidden;font-family:P;background:linear-gradient(170deg,#1b2a44 0%,#0a0f1a 70%)}
.s{position:absolute;left:0;width:1080px;text-align:center;color:#fff;letter-spacing:-0.045em;line-height:1.05;-webkit-text-stroke:18px #000;paint-order:stroke fill;white-space:nowrap}
.q{position:absolute;left:50%;transform:translateX(-50%);background:${Y};color:#111;font-size:66px;padding:10px 36px 16px;border-radius:14px;letter-spacing:-0.04em;white-space:nowrap}
.scr{position:absolute;left:60px;top:740px;width:820px;height:400px;background:#f4f6fa;border-radius:22px;box-shadow:0 10px 40px rgba(0,0,0,.6)}
.lab{position:absolute;left:90px;top:758px;font-size:44px;color:#333;letter-spacing:-0.03em}
.face{position:absolute;font-size:200px;line-height:1;font-family:'Noto Color Emoji'}
.badge{position:absolute;white-space:nowrap;padding:10px 26px 16px;border-radius:16px;font-size:60px;letter-spacing:-0.04em;border:6px solid #000}`;
const S={
SH1:`<div class="q" style="top:190px">"올해 매달 꼬박꼬박 샀는데…"</div>
<div class="s" style="top:305px;font-size:120px">적립식 1년 성적표</div>
<div class="scr"></div><div class="lab">2026 코스피</div>${line(CD.y26,4000,9400,100,850,740,260)}
<div class="badge" style="left:400px;top:752px;font-size:40px;background:${G};color:#08121F">한 번에 산 사람 +17.5%</div>
<div class="face" style="left:365px;top:1150px">😱</div>
<div class="s" style="top:440px;font-size:250px;color:${R}">-16.6%</div>`,
SH2:`<div class="q" style="top:190px">"9년 동안 매달 부었는데"</div>
<div class="s" style="top:305px;font-size:120px">111번 넣고도</div>
<div class="scr"></div><div class="lab">2011.1 ~ 2020.3 코스피</div>${line(bx,1400,2650,100,850,740,260)}
<div class="badge" style="left:615px;top:752px;font-size:40px;background:${R};color:#fff">박스피 10년</div>
<div class="face" style="left:365px;top:1150px">😨</div>
<div class="s" style="top:430px;font-size:270px;color:${R}">-29%</div>`};
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
for(const [k,v] of Object.entries(S)){fs.writeFileSync(k+'.html',`<html><head><meta charset=utf-8><style>${css}</style></head><body>${v}</body></html>`);await p.goto('file://'+process.cwd()+'/'+k+'.html');await p.waitForTimeout(600);await p.screenshot({path:'../thumbs/'+k+'.png'});}
await b.close();})();
