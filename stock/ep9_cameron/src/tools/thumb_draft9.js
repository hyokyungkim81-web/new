// 9편 썸네일 무료 시안 (실사 없음: 모니터 앞 트레이더 실루엣 + 승패 칸)
const { chromium } = require('playwright');
const Y='#FFD23C',R='#FF5A5A',G='#38D98A',B='#7FB2F0';
const trader=`<svg viewBox="0 0 200 200" width="420" height="420"><rect x="8" y="30" width="86" height="60" rx="6" fill="#0d1626" stroke="${B}" stroke-width="5"/><rect x="106" y="30" width="86" height="60" rx="6" fill="#0d1626" stroke="${B}" stroke-width="5"/><path d="M18 80 L40 58 L56 70 L84 42" stroke="${G}" stroke-width="6" fill="none"/><path d="M116 50 L138 74 L160 52 L184 78" stroke="${R}" stroke-width="6" fill="none"/><circle cx="100" cy="128" r="24" fill="#1c2638"/><path d="M52 200 Q56 152 100 150 Q144 152 148 200 Z" fill="#1c2638"/></svg>`;
const W=[0,1,0,1,1,1,1,1,1,1,1,1,0,1,1,1,1,1,1,1,0,0,1,1,1,0,1,1,1];
const grid=W.map((w,i)=>`<div style="position:absolute;left:${40+(i%10)*44}px;top:${520+Math.floor(i/10)*44}px;width:36px;height:36px;border-radius:8px;background:${w?G:R}"></div>`).join('');
const base=(inner)=>`<html><head><style>@font-face{font-family:P;src:url(Pretendard-ExtraBold.woff2)}body{margin:0;width:1280px;height:720px;overflow:hidden;font-family:P;background:radial-gradient(ellipse at 20% 30%,#22304a 0%,#0b0f18 70%)}
.t{position:absolute;color:#fff;letter-spacing:-0.04em;line-height:1.02;text-shadow:0 6px 18px rgba(0,0,0,.8),0 0 4px #000}
.d{position:absolute;left:40px;top:70px}</style></head><body><div class="d">${trader}</div>${grid}${inner}</body></html>`;
const T={
T1:`<div class="t" style="right:50px;top:40px;font-size:96px;text-align:right">승률 <span style="color:${G}">79%</span></div>
<div class="t" style="right:50px;top:150px;font-size:84px;text-align:right">RSI 매매법인데</div>
<div class="t" style="right:50px;top:280px;font-size:190px;text-align:right;color:${R}">7분의 1</div>
<div class="t" style="right:50px;top:500px;font-size:60px;text-align:right">코스피 29년 돌려 봤다</div>
<div class="t" style="right:50px;top:610px;font-size:46px;text-align:right;color:${Y}">[ 로스 카메론 ]</div>`,
T2:`<div class="t" style="right:50px;top:50px;font-size:80px;text-align:right">583달러 → 100만 달러</div>
<div class="t" style="right:50px;top:170px;font-size:84px;text-align:right">배운 사람들은</div>
<div class="t" style="right:50px;top:280px;font-size:200px;text-align:right;color:${R}">74% 손실</div>
<div class="t" style="right:50px;top:520px;font-size:56px;text-align:right">모의 계좌 · 미국 FTC 소장</div>
<div class="t" style="right:50px;top:610px;font-size:46px;text-align:right;color:${Y}">[ 로스 카메론 ]</div>`,
T3:`<div class="t" style="right:50px;top:60px;font-size:90px;text-align:right">RSI 거꾸로 썼더니</div>
<div class="t" style="right:50px;top:190px;font-size:200px;text-align:right;color:${G}">5배</div>
<div class="t" style="right:50px;top:430px;font-size:76px;text-align:right">원래대로는 <span style="color:${R}">1.9배</span></div>
<div class="t" style="right:50px;top:610px;font-size:46px;text-align:right;color:${Y}">[ 로스 카메론 RSI 검증 ]</div>`};
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1280,height:720}});
for(const [k,v] of Object.entries(T)){require('fs').writeFileSync(k+'.html',base(v));await p.goto('file://'+process.cwd()+'/'+k+'.html');await p.waitForTimeout(400);await p.screenshot({path:k+'.png'});}
await b.close();})();
