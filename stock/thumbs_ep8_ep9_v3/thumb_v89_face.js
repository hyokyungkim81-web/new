// 8편·9편 썸네일 v3 (산타랠리 v3와 같은 얼굴판). 얼굴 = stock/thumb_common/face_base.png (가상 인물, 다바스·카메론 아님)
// 숫자는 각 편 research_and_backtest.md / data/chart_data.json 그대로
const { chromium } = require('playwright'); const fs=require('fs');
const Y='#FFE600',R='#FF1F1F',G='#2BFF88',S='/mnt/project-files/stock/';
const css=(w,h)=>`@font-face{font-family:P;src:url(Pretendard-ExtraBold.woff2)}body{margin:0;width:${w}px;height:${h}px;overflow:hidden;font-family:P;position:relative;background:#050507}
.s{position:absolute;color:#fff;letter-spacing:-0.055em;line-height:1;-webkit-text-stroke:20px #000;paint-order:stroke fill;white-space:nowrap;filter:drop-shadow(0 8px 10px rgba(0,0,0,.8))}
.r{color:${R};-webkit-text-stroke:16px #fff}.c{left:30px;right:200px;text-align:center}
.f{position:absolute;filter:contrast(1.12) saturate(1.25) brightness(1.12)}`;

const bg=`<img class="f" src="face.png" style="width:1750px;left:-270px;top:-20px"><div style="position:absolute;inset:0;background:linear-gradient(90deg,rgba(90,0,6,.75) 0,rgba(60,0,4,.35) 45%,transparent 62%)"></div>`;
const vbg=`<img class="f" src="face.png" style="height:1600px;left:-1560px;top:-20px"><div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(90,0,6,.35) 0,transparent 25%,transparent 48%,rgba(40,0,3,.92) 68%,#120002 100%)"></div>`;
const s=(x,y,f,t,o='')=>`<div class="s" style="left:${x}px;top:${y}px;font-size:${f}px;${o}">${t}</div>`;
const v=(y,f,t,cl='',o='')=>`<div class="s c ${cl}" style="top:${y}px;font-size:${f}px;${o}">${t}</div>`;
const P={
ep8_V:[1280,720,`${bg}${s(36,40,66,'책: 200만 달러 벌었다','-webkit-text-stroke-width:16px')}${s(36,170,112,'검찰이 찾은 건')}
${s(28,295,150,'겨우',`color:${Y}`)}<div class="s r" style="left:22px;top:455px;font-size:236px">21만$</div>`],
ep9_V:[1280,720,`${bg}${s(36,40,66,'583달러로 100만 달러?','-webkit-text-stroke-width:16px')}${s(36,160,100,'단타왕 수강생')}${s(36,270,100,'모의 계좌')}
${s(26,376,150,'74%가',`color:${Y}`)}<div class="s r" style="left:22px;top:515px;font-size:196px">손실</div>`],
ep8_SH1:[1080,1920,`${vbg}${v(1045,132,'검찰이 찾은 건')}${v(1205,198,'겨우 21만$','',`color:${Y}`)}`],
ep8_SH2:[1080,1920,`${vbg}${v(1045,122,'코스피 +17%일 때')}${v(1190,268,'+56%','',`color:${G}`)}`],
ep9_SH1:[1080,1920,`${vbg}${v(1045,132,'승률 79%의 배신')}${v(1200,212,'고작 1.9배','',`color:${Y}`)}`],
ep9_SH2:[1080,1920,`${vbg}${v(1045,122,'수강생 모의 계좌')}${v(1210,180,'74%가 손실','',`color:${Y}`)}`]};
(async()=>{const b=await chromium.launch();for(const [k,[w,h,x]] of Object.entries(P)){const p=await b.newPage({viewport:{width:w,height:h}});fs.writeFileSync(k+'.html',`<meta charset=utf-8><style>${css(w,h)}</style><body>${x}</body>`);await p.goto('file://'+process.cwd()+'/'+k+'.html');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);
console.log(k,JSON.stringify(await p.$$eval('.s',e=>e.map(x=>{const r=document.createRange();r.selectNodeContents(x);const q=r.getBoundingClientRect();return [x.textContent,q.left|0,q.right|0]}))));
await p.screenshot({path:k+'.jpg',type:'jpeg',quality:92});await p.close();}await b.close();})();
