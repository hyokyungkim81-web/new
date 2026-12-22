// 11편 썸네일 v3: 산타랠리 v3와 같은 톤(ep10_santa/thumbs/STYLE.md). 숫자는 research_and_backtest.md 그대로.
// 실행 폴더에 face.png(thumb_common/face_base.png), Pretendard-ExtraBold.woff2 필요
const { chromium } = require('playwright'); const fs=require('fs');
const Y='#FFE600',R='#FF1F1F';
const css=(w,h)=>`@font-face{font-family:P;src:url(Pretendard-ExtraBold.woff2)}body{margin:0;width:${w}px;height:${h}px;overflow:hidden;font-family:P;position:relative;background:#050507}
.s{position:absolute;color:#fff;letter-spacing:-0.055em;line-height:1;-webkit-text-stroke:20px #000;paint-order:stroke fill;white-space:nowrap;filter:drop-shadow(0 8px 10px rgba(0,0,0,.8))}
.r{color:${R};-webkit-text-stroke:16px #fff}.f{position:absolute;filter:contrast(1.12) saturate(1.25) brightness(1.12)}`;
const bg=`<img class="f" src="face.png" style="width:1750px;left:-250px;top:-20px"><div style="position:absolute;inset:0;background:linear-gradient(90deg,rgba(90,0,6,.75) 0,rgba(60,0,4,.35) 45%,transparent 62%)"></div>`;
const vbg=`<img class="f" src="face.png" style="height:1450px;left:-1300px;top:-20px"><div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(90,0,6,.35) 0,transparent 25%,transparent 42%,rgba(40,0,3,.92) 57%,#120002 100%)"></div>`;
const P={
M1:[1280,720,`${bg}<div class="s" style="left:36px;top:34px;font-size:56px;-webkit-text-stroke-width:14px">코스피 · 1년 적립</div>
<div class="s" style="left:34px;top:110px;font-size:122px">29번 중</div>
<div class="s" style="left:20px;top:238px;font-size:280px;color:${Y}">11번</div>
<div class="s r" style="left:26px;top:512px;font-size:190px">잃었다</div>`],
C1:[1080,1920,`${vbg}<div class="s" style="left:44px;top:930px;font-size:122px">올해 매달 샀는데</div><div class="s r" style="left:36px;top:1105px;font-size:258px">-16.6%</div>`],
C2:[1080,1920,`${vbg}<div class="s" style="left:44px;top:930px;font-size:132px">9년 부었는데</div><div class="s" style="left:48px;top:862px;font-size:52px;-webkit-text-stroke-width:12px">2020년 3월 코스피</div><div class="s r" style="left:36px;top:1090px;font-size:300px">-29%</div>`]};
(async()=>{const b=await chromium.launch();await Promise.all(Object.entries(P).map(async([k,[w,h,v]])=>{const p=await b.newPage({viewport:{width:w,height:h}});fs.writeFileSync(k+'.html',`<meta charset=utf-8><style>${css(w,h)}</style><body>${v}</body>`);await p.goto('file://'+process.cwd()+'/'+k+'.html');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);await p.screenshot({path:k+'.jpg',type:'jpeg',quality:92});
console.log(k,await p.evaluate(()=>[...document.querySelectorAll('.s')].map(e=>{const r=e.getBoundingClientRect();return [e.textContent,Math.round(r.right),Math.round(r.bottom)]}).join(' | ')));}));await b.close();})();
