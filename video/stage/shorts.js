'use strict';
// Upright versions for phones: the scene on top, big words in the middle, the detective below. shorts.html?k=free
const VK=new URLSearchParams(location.search).get('k')||'free',VW=1080,VH=1920,VC=document.createElement('canvas');VC.width=VW;VC.height=VH;const VG=VC.getContext('2d',{willReadFrequently:true});
const SHORTS={
 free:{t:['CHATGPT IS FREE.','SO WHO’S PAYING?'],s:()=>[[.3,End('o4',.3)],[L.y2.a-.12,End('y2',.22)],[L.y7.a-.25,End('y8',1.3)],[L.y9.a-.1,End('y10',1)]]},
 auction:{t:['3 PEOPLE. 1 CASINO.','$44 MILLION.'],s:()=>[[At('p6','in')-.07,End('p7',1)]]},
 bus:{t:['15 PEOPLE CAN','OUTVOTE EVERYBODY'],s:()=>[[At('v3','look')-.07,End('v5',.9)]]},
 tower:{t:['IT SOLD $33B.','IT PROMISED $900B.'],s:()=>[[L.d4.a-.2,End('d6',.9)]]}};
let SEG=null;const segs=()=>SEG||(SEG=(()=>{let o=0;return SHORTS[VK].s().map(([a,b])=>{const s={a,b,o};o+=b-a;return s})})());
const shortDur=()=>segs().reduce((n,s)=>n+s.b-s.a,0),src=u=>{const S=segs();let s=S[0];for(const x of S)if(u>=x.o)s=x;return Math.min(s.b,s.a+u-s.o)};
const VBG=(()=>{const c=document.createElement('canvas');c.width=VW;c.height=VH;const g=c.getContext('2d');g.fillStyle=g.createPattern(wallTile,'repeat');g.fillRect(0,0,VW,VH);g.globalAlpha=.2;g.fillStyle=g.createPattern(deep,'repeat');g.fillRect(0,0,VW,VH);g.globalAlpha=1;const a=g.createRadialGradient(540,1000,300,540,1000,1250);a.addColorStop(0,'#00000000');a.addColorStop(1,'#000000aa');g.fillStyle=a;g.fillRect(0,0,VW,VH);return c})();
// Words in small groups, each with its own time
let WG=null;const groups=()=>WG||(WG=TL.lines.flatMap(l=>{const o=[];let c=null;for(const w of l.words){const t=w[0].toUpperCase();if(!c||c.w.length>=4||(c.n+t.length)>17||/[.,?!:]$/.test(c.w[c.w.length-1][0])){c={w:[],n:0,a:w[1]};o.push(c)}c.w.push([t,w[1]]);c.n+=t.length+1}o.forEach((g,i)=>g.b=i+1<o.length?o[i+1].a:l.b+.25);return o}));
const hidAt=t=>{let h=0;for(const d of DET)h=Math.max(h,Math.min(cl((t-d.a+.4)/.3),cl((d.b+.2-t)/.3)));return io(h)};
const VP=['down','up','hip','shrug','point','wide'];
const flat=frame;function vframe(u){const t=src(u),f=flat(t),g=VG,S=SHORTS[VK],hid=hidAt(t);g.setTransform(1,0,0,1,0,0);g.globalAlpha=1;g.globalCompositeOperation='source-over';g.drawImage(VBG,0,0);
  const y0=400,w=1080,h=608;g.save();g.shadowColor='#000';g.shadowBlur=40;g.fillStyle='#000';g.fillRect(0,y0,VW,h);g.restore();g.save();g.beginPath();g.rect(0,y0,VW,h);g.clip();g.drawImage(f,(VW-w)/2,y0,w,h);g.restore();g.fillStyle='#e9dfc9';g.fillRect(0,y0-5,VW,5);g.fillRect(0,y0+h,VW,5);
  const T1=tape('vt1'+VK,S.t[0],74),T2=tape('vt2'+VK,S.t[1],86,RED,'#fff');T1.keep=T2.keep=1;blit(g,T1,540,196,{rot:-.02,sc:Math.min(1,1000/T1.w)});blit(g,T2,540,308,{rot:.012,sc:Math.min(1,1010/T2.w)});
  g.font=`600 25px ${SANS}`;g.textAlign='center';g.textBaseline='middle';g.fillStyle='#b9b0a2';g.fillText('Research and script: Claude, an AI made by Anthropic. Voice: computer.',540,y0+h+28);
  if(hid<.999){const i=TL.lines.findIndex(l=>t<l.b+.2),l=TL.lines[Math.max(0,i)],r=rng('vp'+i),q=rng('vp'+(i-1));const P=VP[Math.floor(r()*VP.length)],P0=VP[Math.floor(q()*VP.length)],p=pr(two(t),l.a-.1,.3),b=r()*1.3-.3,lk=[(r()-.5)*.6,-.35];detective(g,540,1772+hid*800,1.3,t,{v:viseme(t),look:lk,brow:b,tilt:(r()-.5)*.07,lid:.26,L:['down','down',1],R:[P0,P,p]})}
  const G=groups().find(x=>t>=x.a-.03&&t<x.b);if(G){const cy=mix(1136,1420,hid),mx=1000;let s=mix(104,132,hid);const m=()=>{g.font=`700 ${s}px ${SANS}`;return G.w.map(x=>g.measureText(x[0]).width)};let ws=m(),sp=s*.26,tot=ws.reduce((a,b)=>a+b,0)+sp*(ws.length-1);if(tot>mx){s*=mx/tot;ws=m();sp=s*.26;tot=ws.reduce((a,b)=>a+b,0)+sp*(ws.length-1)}const pop=1+.09*(1-out(pr(t,G.a-.03,.14)));g.save();g.translate(540,cy);g.scale(pop,pop);g.textAlign='left';g.textBaseline='middle';g.lineJoin='round';let x=-tot/2;G.w.forEach(([w,a],i)=>{const on=t>=a-.03&&(i+1>=G.w.length||t<G.w[i+1][1]-.03);g.strokeStyle='#120d0c';g.lineWidth=s*.2;g.strokeText(w,x,0);g.fillStyle=on?'#ffdf5a':'#fff';g.fillText(w,x,0);x+=ws[i]+sp});g.restore()}
  return VC}
frame=vframe;
