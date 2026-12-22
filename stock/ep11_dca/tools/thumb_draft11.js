// 11편 썸네일 무료 시안 (실사 없음: 2026 코스피 달별 매수가 막대)
const { chromium } = require('playwright');
const Y='#FFD23C',R='#FF4A4A',G='#38D98A';
const px=[4309,4949,5791,5478,6936,8788,8303,6257,6835,6971,5859,5284];
const bars=px.map((v,i)=>`<div style="position:absolute;left:${40+i*42}px;top:${700-v/9114*420}px;width:30px;height:${v/9114*420}px;background:${v>5064?R:G};opacity:.55"></div>`).join('')
 +`<div style="position:absolute;left:30px;width:520px;top:${700-5064/9114*420}px;border-top:4px dashed #fff;opacity:.7"></div>`;
const base=(inner)=>`<html><head><style>@font-face{font-family:P;src:url(Pretendard-ExtraBold.woff2)}body{margin:0;width:1280px;height:720px;overflow:hidden;font-family:P;background:radial-gradient(ellipse at 25% 40%,#3a1414 0%,#0b0f18 72%)}
.t{position:absolute;color:#fff;letter-spacing:-0.04em;line-height:1.02;text-shadow:0 6px 18px rgba(0,0,0,.85),0 0 4px #000;text-align:right;right:50px}</style></head><body>${bars}${inner}</body></html>`;
const T={
T1:`<div class="t" style="top:40px;font-size:100px">1년 매달 샀는데</div>
<div class="t" style="top:150px;font-size:250px;color:${R}">-16.6%</div>
<div class="t" style="top:430px;font-size:66px">한 번에 산 사람은 <span style="color:${G}">+17.5%</span></div>
<div class="t" style="top:530px;font-size:58px">적립식의 배신, 코스피 30년</div>
<div class="t" style="top:625px;font-size:46px;color:${Y}">[ 적립식 무조건 번다? ]</div>`,
T2:`<div class="t" style="top:40px;font-size:96px">적립식 무조건 번다?</div>
<div class="t" style="top:160px;font-size:90px">29번 중</div>
<div class="t" style="top:255px;font-size:240px;color:${R}">11번 손실</div>
<div class="t" style="top:525px;font-size:58px">2008년엔 -26%</div>
<div class="t" style="top:625px;font-size:46px;color:${Y}">[ 새해 결심 검증 ]</div>`,
T3:`<div class="t" style="top:40px;font-size:100px">9년 동안 부었는데</div>
<div class="t" style="top:150px;font-size:250px;color:${R}">-29%</div>
<div class="t" style="top:430px;font-size:66px">111번 넣고도 마이너스</div>
<div class="t" style="top:530px;font-size:58px">박스피 10년, 적립식의 배신</div>
<div class="t" style="top:625px;font-size:46px;color:${Y}">[ 적립식 무조건 번다? ]</div>`};
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1280,height:720}});
for(const [k,v] of Object.entries(T)){require('fs').writeFileSync(k+'.html',base(v));await p.goto('file://'+process.cwd()+'/'+k+'.html');await p.waitForTimeout(500);await p.screenshot({path:k+'.png'});}
await b.close();})();
