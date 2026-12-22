// 8편·9편 썸네일 v2 강한 판 (11편 V2 스타일 + 붉은 방사 배경, 초대형 숫자). 숫자는 각 편 research_and_backtest.md / chart_data.json 그대로
const { chromium } = require('playwright'); const fs=require('fs');
const S='/mnt/project-files/stock/';
const c8=JSON.parse(fs.readFileSync(S+'ep8_darvas/data/chart_data.json')),c9=JSON.parse(fs.readFileSync(S+'ep9_cameron/data/chart_data.json'));
const Y='#FFE14A',R='#FF3B3B',G='#3DF08F';
const base=(w,h,st)=>`@font-face{font-family:P;src:url(Pretendard-ExtraBold.woff2)}
body{margin:0;width:${w}px;height:${h}px;overflow:hidden;font-family:P;background:linear-gradient(180deg,rgba(0,0,0,0) 45%,rgba(0,0,0,.92) 68%),repeating-conic-gradient(from 0deg at 72% 38%,#d3101c 0deg 7deg,#8c0610 7deg 14deg)}
.s{position:absolute;color:#fff;letter-spacing:-0.045em;line-height:1.05;-webkit-text-stroke:${st}px #000;paint-order:stroke fill;white-space:nowrap}
.q{position:absolute;background:${Y};color:#111;letter-spacing:-0.04em;white-space:nowrap}
.scr{position:absolute;background:#f4f6fa;border-radius:18px;box-shadow:0 10px 40px rgba(0,0,0,.6)}
.t{position:absolute;color:#333;letter-spacing:-0.03em;white-space:nowrap;line-height:1.1}
.badge{position:absolute;color:#fff;letter-spacing:-0.04em;border:5px solid #000;border-radius:14px;white-space:nowrap}
.stamp{position:absolute;color:#E23030;border:9px solid #E23030;border-radius:14px;background:rgba(255,255,255,.93);transform:rotate(-9deg);white-space:nowrap;letter-spacing:-0.04em;line-height:1.1}
.face{position:absolute;line-height:1;font-family:'Noto Color Emoji'}`;
const box=(x,y,w,h,c,r=0)=>`<div style="position:absolute;left:${x}px;top:${y}px;width:${w}px;height:${h}px;background:${c};border-radius:${r}px"></div>`;
const t=(x,y,f,s,c='#333')=>`<div class="t" style="left:${x}px;top:${y}px;font-size:${f}px;color:${c}">${s}</div>`;
// 가로 막대 2개: 200만 : 21.6만 실제 비율
function money(x,y,w,k){const W=w;return t(x,y,34*k,'책에 쓴 돈')+box(x,y+42*k,W,62*k,'#22B573',8)+t(x+16*k,y+50*k,42*k,'200만 달러','#fff')
 +t(x,y+122*k,34*k,'뉴욕주 검찰이 확인한 돈')+box(x,y+164*k,W*0.108,62*k,'#E23030',8)+t(x+W*0.108+16*k,y+172*k,44*k,'21만 6천 달러','#E23030');}
// 계좌 100개 중 74개
function dots(x,y,g,sz,cols){let o='';for(let i=0;i<100;i++)o+=box(x+(i%cols)*g,y+Math.floor(i/cols)*g,sz,sz,i<74?'#E23030':'#B9C2CF',sz/2);return o;}
function lines(ss,x,y,w,h,W,H){const all=ss.flatMap(s=>s.v);const mn=Math.min(...all),mx=Math.max(...all);
 return `<svg style="position:absolute;left:0;top:0" width="${W}" height="${H}">`+ss.map(s=>`<polyline points="${s.v.map((p,i)=>`${(x+w*i/(s.v.length-1)).toFixed(1)},${(y+h-h*(p-mn)/(mx-mn)).toFixed(1)}`).join(' ')}" fill="none" stroke="${s.c}" stroke-width="8" stroke-linejoin="round"/>`).join('')+'</svg>';}
const i0=c8.long.findIndex(r=>r[0]>='2026'), L=c8.long.slice(i0);
console.log('2026 rebased',L[0][0],(L.at(-1)[1]/L[0][1]).toFixed(3),(L.at(-1)[2]/L[0][2]).toFixed(3),'| ep9 end',c9.long.at(-1));
const top_=(q)=>`<div class="q" style="left:40px;top:20px;font-size:58px;padding:6px 28px 12px;border-radius:12px;border:5px solid #000">${q}</div>`;
const card=`<div class="scr" style="left:40px;top:122px;width:660px;height:290px"></div>`;
const face=(f)=>`<div class="face" style="right:30px;top:45px;font-size:330px;transform:rotate(7deg);filter:drop-shadow(0 0 28px rgba(0,0,0,.75))">${f}</div>`;
const main={
ep8_V:`${top_('"주식으로 200만 달러 벌었다"')}${card}${money(66,140,608,1)}
<div class="stamp" style="left:425px;top:172px;font-size:50px;padding:4px 18px 10px">확인 안 됨</div>${face('😱')}
<div class="s" style="left:40px;top:425px;font-size:102px">검찰이 찾아낸 돈은</div>
<div class="s" style="left:40px;top:533px;font-size:168px"><span style="color:${Y}">겨우</span> <span style="color:${R}">21만 달러</span></div>`,
ep9_V:`${top_('"583달러로 100만 달러 벌었다"')}${card}${t(62,136,34,'수강생 모의 계좌 100개라면')}${dots(66,186,30.5,25,20)}
${box(66,354,26,26,'#E23030',13)}${t(102,348,34,'손실 74개','#E23030')}${t(290,348,34,'미국 정부 소장 기준','#555')}${face('😱')}
<div class="s" style="left:40px;top:425px;font-size:102px">단타왕 수강생 모의 계좌</div>
<div class="s" style="left:40px;top:533px;font-size:168px"><span style="color:${Y}">74%</span><span style="font-size:130px">가</span> <span style="color:${R}">손실</span></div>`};
const sh=(q,l1,big,bc,bf,inner,lab,badge,face)=>`<div class="q" style="left:50%;transform:translateX(-50%);top:175px;font-size:70px;padding:10px 36px 16px;border-radius:14px;border:6px solid #000">${q}</div>
<div style="position:absolute;left:0;top:425px;width:1080px;height:285px;background:rgba(0,0,0,.88)"></div>
<div class="s" style="left:0;width:1080px;text-align:center;top:300px;font-size:116px">${l1}</div>
<div class="s" style="left:0;width:1080px;text-align:center;top:${425+(285-bf*1.05)/2}px;font-size:${bf}px;color:${bc}">${big}</div>
<div class="scr" style="left:60px;top:740px;width:820px;height:400px"></div>${lab?t(90,762,42,lab):''}${inner}${badge||''}
<div class="face" style="left:350px;top:1155px;font-size:235px;filter:drop-shadow(0 0 20px #000)">${face}</div>`;
const bd=(x,y,bg,c,s)=>`<div class="badge" style="left:${x}px;top:${y}px;font-size:40px;padding:6px 20px 12px;background:${bg};color:${c}">${s}</div>`;
const shorts={
ep8_SH1:sh('"200만 달러 벌었다"','검찰이 찾아낸 돈','겨우 21만 달러',Y,170,money(95,775,750,1.35)+'<div class="stamp" style="left:590px;top:812px;font-size:64px;padding:4px 18px 10px">확인 안 됨</div>','','','😱'),
ep8_SH2:sh('올해 코스피는 +17%','70년 전 박스 규칙','+56%',G,300,lines([{v:L.map(r=>r[1]/L[0][1]),c:'#8A94A3'},{v:L.map(r=>r[2]/L[0][2]),c:'#22B573'}],100,860,740,250,1080,1920),'2026년',`${bd(250,752,'#22B573','#fff','박스 규칙')}${bd(480,752,'#8A94A3','#fff','코스피 보유')}`,'😱'),
ep9_SH1:sh('"승률 79% 매매법"','29년 돌려 보니','고작 1.9배',Y,225,lines([{v:c9.long.map(r=>r[1]),c:'#22B573'},{v:c9.long.map(r=>r[2]),c:'#E23030'}],100,860,740,250,1080,1920),'',`${bd(85,756,'#22B573','#fff','그냥 보유 12.8배')}${bd(85,835,'#E23030','#fff','RSI 규칙 1.9배')}`,'😱'),
ep9_SH2:sh('"583달러로 100만 달러"','수강생 모의 계좌','74%가 손실',Y,215,dots(94,840,38.5,31,20)+box(94,1062,30,30,'#E23030',15)+t(136,1054,42,'손실 74개','#E23030')+t(380,1054,42,'미국 정부 소장 기준','#555'),'모의 계좌 100개라면','','😱')};
(async()=>{const b=await chromium.launch();
for(const [set,w,h,st] of [[main,1280,720,14],[shorts,1080,1920,18]]){const p=await b.newPage({viewport:{width:w,height:h}});
for(const [k,v] of Object.entries(set)){fs.writeFileSync(k+'.html',`<html><head><meta charset=utf-8><style>${base(w,h,st)}</style></head><body>${v}</body></html>`);await p.goto('file://'+process.cwd()+'/'+k+'.html');await p.waitForTimeout(600);
 console.log(k,JSON.stringify(await p.$$eval('.s,.q,.badge,.t',e=>e.map(x=>{const r=document.createRange();r.selectNodeContents(x);const q=r.getBoundingClientRect();return [x.textContent.slice(0,14),q.left|0,q.right|0]}))));
 await p.screenshot({path:'out/'+k+'.png'});await p.screenshot({path:'out/'+k+'.jpg',type:'jpeg',quality:92});}}
await b.close();})();
