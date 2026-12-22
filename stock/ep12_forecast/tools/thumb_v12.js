// 12편 썸네일: 11편 V2 방식(아래 큰 두 줄, 위 노란 띠, 실제 데이터 화면, 놀란 얼굴 자리)
const { chromium } = require('playwright'); const fs=require('fs');
const CD=JSON.parse(fs.readFileSync('../data/chart_data.json')); const d=CD.y26;
const Y='#FFE14A',R='#FF3B3B',G='#22B573';
const x0=70,w=600,y0=185,h=245,mn=3800,mx=13200; const PX=i=>x0+w*i/(d.length-1), PY=v=>y0+h-h*(v-mn)/(mx-mn);
const line=`<polyline points="${d.map((r,i)=>PX(i).toFixed(1)+','+PY(r[1]).toFixed(1)).join(' ')}" fill="none" stroke="#1F5FD0" stroke-width="7" stroke-linejoin="round"/>`;
const st=[['2026-05-04',8400],['2026-05-26',11000],['2026-06-25',12600]].map(([a,v])=>[d.findIndex(r=>r[0]>=a),v]);
let step=`M${PX(0)},${PY(4931)} L${PX(st[0][0])},${PY(4931)}`; st.forEach(([i,v],k)=>{const e=k<2?st[k+1][0]:d.length-1; step+=` L${PX(i)},${PY(v)} L${PX(e)},${PY(v)}`;});
const svg=b=>`<svg style="position:absolute;left:0;top:0" width="1280" height="720">${b}</svg>`;
const grid=CD.table.map((t,i)=>{const bad=t.up||t.dn;return `<div style="position:absolute;left:${62+(i%5)*132}px;top:${192+Math.floor(i/5)*124}px;width:122px;height:114px;border-radius:14px;background:${bad?'#E23030':G};color:#fff;text-align:center"><div style="font-size:30px;line-height:40px">${t.y}</div><div style="font-size:62px;line-height:62px">${bad?'✕':'✓'}</div></div>`}).join('');
const css=`@font-face{font-family:P;src:url(../thumbs/Pretendard-ExtraBold.woff2)}
body{margin:0;width:1280px;height:720px;overflow:hidden;font-family:P;background:linear-gradient(160deg,#1b2a44 0%,#0a0f1a 70%)}
.s{position:absolute;left:40px;color:#fff;letter-spacing:-0.045em;line-height:1;-webkit-text-stroke:14px #000;paint-order:stroke fill;white-space:nowrap}
.scr{position:absolute;left:40px;top:120px;width:700px;height:330px;background:#f4f6fa;border-radius:18px;box-shadow:0 10px 40px rgba(0,0,0,.6)}
.lab{position:absolute;left:62px;top:134px;font-size:34px;color:#333;letter-spacing:-0.03em}
.q{position:absolute;left:40px;top:22px;background:${Y};color:#111;font-size:54px;padding:6px 30px 12px;border-radius:12px;letter-spacing:-0.04em;white-space:nowrap}
.face{position:absolute;right:40px;top:80px;font-size:360px;line-height:1;font-family:'Noto Color Emoji'}`;
const V={
W1:`<div class="scr"></div><div class="lab"><span style="color:#E23030">전망</span> vs <span style="color:#1F5FD0">실제 코스피</span></div>${svg(`<path d="${step}" fill="none" stroke="#E23030" stroke-width="8"/>`+line)}<div class="q">2027 코스피 전망 믿기 전에</div><div class="face">😱</div>
<div class="s" style="top:470px;font-size:108px">1만2600 간다더니</div><div class="s" style="top:585px;font-size:124px;color:${R}">5064 <span style="color:${Y}">됐다</span></div>`,
W2:`<div class="scr"></div><div class="lab">증권사 코스피 전망 채점표</div>${grid}<div class="q">2027 코스피 전망 믿기 전에</div><div class="face">🫣</div>
<div class="s" style="top:470px;font-size:108px">증권사 전망 10년</div><div class="s" style="top:585px;font-size:124px;color:${R}">7번 <span style="color:${Y}">빗나갔다</span></div>`,
W3:`<div class="scr"></div><div class="lab">2026 코스피</div>${svg(line+`<circle cx="${PX(st[2][0])}" cy="${PY(8930)}" r="15" fill="#E23030" stroke="#000" stroke-width="4"/>`)}<div style="position:absolute;left:${PX(st[2][0])+26}px;top:${PY(8930)-62}px;font-size:40px;color:#E23030">목표치 올린 날</div><div class="q">"전문가가 더 오른다길래"</div><div class="face">😨</div>
<div class="s" style="top:470px;font-size:108px">그날 샀더니</div><div class="s" style="top:585px;font-size:124px;color:${R}">-43% <span style="color:${Y}">반년 만에</span></div>`};
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1280,height:720}});
for(const [k,v] of Object.entries(V)){fs.writeFileSync(k+'.html',`<html><head><meta charset=utf-8><style>${css}</style></head><body>${v}</body></html>`);await p.goto('file://'+process.cwd()+'/'+k+'.html');await p.waitForTimeout(500);await p.screenshot({path:'../thumbs/'+k+'.jpg',type:'jpeg',quality:92});}
await b.close();})();
