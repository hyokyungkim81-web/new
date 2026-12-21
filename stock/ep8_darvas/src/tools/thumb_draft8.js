// 8편 썸네일 무료 시안 (실사 사진 없음: 무대 조명 + 무용수 실루엣 + 책 표지)
const { chromium } = require('playwright');
const Y='#FFD23C',R='#FF5A5A',G='#38D98A';
const dancer=`<svg viewBox="0 0 120 200" width="300" height="500"><circle cx="62" cy="22" r="15" fill="#f5e6c0"/><path d="M60 38 L56 100 L30 170 M56 100 L84 160 L110 150 M60 50 L20 30 M60 50 L100 70" stroke="#f5e6c0" stroke-width="11" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>`;
const book=`<svg viewBox="0 0 180 250" width="230" height="320" style="transform:rotate(-8deg)"><rect x="6" y="6" width="168" height="238" rx="8" fill="#F2EBDD" stroke="${Y}" stroke-width="5"/><rect x="6" y="6" width="20" height="238" fill="${Y}"/><text x="100" y="62" font-size="17" fill="#3A3226" text-anchor="middle" font-family="P">HOW I MADE</text><text x="100" y="112" font-size="25" fill="#1F7A4A" text-anchor="middle" font-family="P">$2,000,000</text><text x="100" y="148" font-size="13" fill="#3A3226" text-anchor="middle" font-family="P">IN THE STOCK MARKET</text><text x="100" y="214" font-size="13" fill="#3A3226" text-anchor="middle" font-family="P">NICOLAS DARVAS · 1960</text></svg>`;
const base=(inner)=>`<html><head><style>@font-face{font-family:P;src:url(Pretendard-ExtraBold.woff2)}body{margin:0;width:1280px;height:720px;overflow:hidden;font-family:P;background:radial-gradient(ellipse at 22% 8%,rgba(255,230,160,.55) 0%,rgba(255,230,160,.08) 38%,rgba(0,0,0,0) 55%),radial-gradient(ellipse at 30% 60%,#22304a 0%,#0b0f18 70%)}
.t{position:absolute;color:#fff;letter-spacing:-0.04em;line-height:1.02;text-shadow:0 6px 18px rgba(0,0,0,.8),0 0 4px #000}
.d{position:absolute;left:130px;top:170px}.b{position:absolute;left:40px;top:360px}</style></head><body><div class="d">${dancer}</div><div class="b">${book}</div>${inner}</body></html>`;
const T={
T1:`<div class="t" style="right:50px;top:50px;font-size:92px;text-align:right">200만 달러 벌었다는<br>무용수의 매매법</div>
<div class="t" style="right:50px;top:300px;font-size:80px;text-align:right">코스피 <span style="color:#7FB2F0">+17%</span> 때</div>
<div class="t" style="right:50px;top:400px;font-size:150px;text-align:right;color:${Y}">+56%</div>
<div class="t" style="right:50px;top:610px;font-size:46px;text-align:right;color:${Y}">[ 그런데 29년 성적은? ]</div>`,
T2:`<div class="t" style="right:50px;top:60px;font-size:84px;text-align:right">책엔 <span style="color:${G}">200만 달러</span></div>
<div class="t" style="right:50px;top:190px;font-size:84px;text-align:right">검찰은</div>
<div class="t" style="right:50px;top:300px;font-size:150px;text-align:right;color:${R}">21만 달러</div>
<div class="t" style="right:50px;top:500px;font-size:62px;text-align:right">그 방법, 코스피에 돌려 봤다</div>
<div class="t" style="right:50px;top:610px;font-size:46px;text-align:right;color:${Y}">[ 니콜라스 다바스 ]</div>`,
T3:`<div class="t" style="right:50px;top:60px;font-size:96px;text-align:right">폭락장마다</div>
<div class="t" style="right:50px;top:180px;font-size:200px;text-align:right;color:${G}">0% 손실</div>
<div class="t" style="right:50px;top:430px;font-size:84px;text-align:right">29년 성적은 <span style="color:${R}">반전</span></div>
<div class="t" style="right:50px;top:610px;font-size:46px;text-align:right;color:${Y}">[ 다바스 박스 이론 검증 ]</div>`};
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1280,height:720}});
for(const [k,v] of Object.entries(T)){require('fs').writeFileSync(k+'.html',base(v));await p.goto('file://'+process.cwd()+'/'+k+'.html');await p.waitForTimeout(400);await p.screenshot({path:k+'.png'});}
await b.close();})();
