// ===== ДВИЖОК =====
// Общий для всех глав. Главы лежат в glava1.js, glava2.js, места в mesta1.js, mesta2.js.
const $=i=>document.getElementById(i),still=matchMedia('(prefers-reduced-motion:reduce)').matches;
const INK='#282623',PAP='#fafafa',RED='#d62428',B4=[0,8,2,10,12,4,14,6,3,11,1,9,15,7,13,5].map(v=>(v+.5)/16);
const h2=(x,y)=>{let n=Math.imul(x,374761393)+Math.imul(y,668265263)|0;n=Math.imul(n^n>>>13,1274126177);return((n^n>>>16)&65535)/65535},cl=(x,a,b)=>x<a?a:x>b?b:x,ss=(a,b,x)=>{x=cl((x-a)/(b-a),0,1);return x*x*(3-2*x)},wait=ms=>new Promise(r=>setTimeout(r,ms));
const PL={},ditherDot=(x,y,v)=>v>B4[(y&3)*4+(x&3)];
/* ---------- сохранение ---------- */
const CH=window.CHAPTER,KEY='krasny-1',KN=window.UZLY[CH],KALL=Object.assign({},...Object.values(window.UZLY)),MUS=window.MUSIC1;Object.assign(PL,window.PLACES);let F={},K=[],place='hut',me={x:44,y:130,d:0,t:0,mv:0},pet={x:0,y:0,d:0,t:0};
const pack=()=>({v:3,ch:CH,F,K,place,x:Math.round(me.x),y:Math.round(me.y),ts:Date.now()});
function clean(s){if(!s||typeof s!='object'||typeof s.F!='object'||!s.F||!Array.isArray(s.K))return null;const ch=[1,2,3,4,5,6].includes(s.ch)?s.ch:1,f={};for(const k in s.F)if(/^\w{1,20}$/.test(k)&&Number.isFinite(s.F[k]))f[k]=s.F[k];const o={v:3,ch,F:f,K:[...new Set(s.K)].filter(k=>k in KALL),place:String(s.place).slice(0,12),x:+s.x||0,y:+s.y||0,ts:+s.ts||0};
 if(ch!=CH||s.place=='start')return o;if(!(s.place in PL))return null;f.step=cl(f.step|0,0,window.STEPS);const p=PL[s.place];if(!(s.v>=2)&&s.place=='hut'||!(o.x>0&&o.y>-20&&o.x<p.w+5&&o.y<p.h+5))[o.x,o.y]=p.in0;return o}
const put=(k,o)=>{try{localStorage.setItem(k,JSON.stringify(o));return true}catch{return false}},take=k=>{try{return clean(JSON.parse(localStorage.getItem(k)))}catch{return null}};
const save=()=>put(KEY,pack()),load=()=>take(KEY);
/* ---------- звук ---------- */
let AC,master,cur=null;const bufs=new Map();
function audio(){try{if(!AC){AC=new(window.AudioContext||webkitAudioContext)();master=AC.createGain();master.gain.value=mute?0:1;master.connect(AC.destination)}AC.resume()}catch{}}
const getB=u=>{if(!bufs.has(u))bufs.set(u,fetch(u).then(r=>r.arrayBuffer()).then(b=>AC.decodeAudioData(b)).catch(()=>null));return bufs.get(u)};
async function sound(u,v,loop,fade,pan){const b=await getB(u);if(b){const n=AC.createBufferSource(),g=AC.createGain();n.buffer=b;n.loop=loop;g.gain.setValueAtTime(fade?0:v,AC.currentTime);if(fade)g.gain.linearRampToValueAtTime(v,AC.currentTime+fade);if(pan&&AC.createStereoPanner){const q=AC.createStereoPanner();q.pan.value=pan;n.connect(g).connect(q).connect(master)}else n.connect(g).connect(master);n.start();return{vol(x,t){g.gain.cancelScheduledValues(AC.currentTime);g.gain.setValueAtTime(g.gain.value,AC.currentTime);g.gain.linearRampToValueAtTime(x,AC.currentTime+t)},stop(t){this.vol(0,t);try{n.stop(AC.currentTime+t+.1)}catch{}}}}
 const a=new Audio(u);a.loop=loop;a.volume=v;a.play().catch(()=>{});return{vol(x){a.volume=x},stop(){a.pause()}}}
let mute=false;try{mute=localStorage.getItem('krasny-mute')=='1'}catch{}
const sfx=(n,v=.5,pan=0)=>{if(AC&&!mute)sound('sounds/'+n+'.mp3',v,false,0,pan)};
let mus={k:'',f:'',p:null};function music(k){if(!AC||mus.k==k)return;const m=MUS[k];if(m&&m.file==mus.f){mus.k=k;mus.p?.then(s=>s.vol(m.vol,1));return}mus.p?.then(s=>s.stop(1.5));mus={k,f:m?.file,p:m?sound(m.file,m.vol,true,1.5):null}}
let wind=null;function amb(on){if(!AC)return;if(on&&!wind)wind=sound('sounds/wind.mp3',.22,true,2);if(!on&&wind){wind.then(s=>s.stop(1));wind=null}}
function blip(f){if(!AC||mute)return;const o=AC.createOscillator(),g=AC.createGain(),t=AC.currentTime;o.type='triangle';o.frequency.value=f*(1+Math.random()*.12);g.gain.setValueAtTime(.05,t);g.gain.exponentialRampToValueAtTime(.001,t+.05);o.connect(g).connect(master);o.start();o.stop(t+.06)}
document.addEventListener('visibilitychange',()=>{if(AC)document.hidden?AC.suspend():AC.resume()});
/* ---------- графика ---------- */
const IMG={},PF={};
async function pic(b){const m=new Image();m.src='data:image/png;base64,'+b;await m.decode();return m}
function canvas(w,h){const c=document.createElement('canvas');c.width=w;c.height=h;return c}
async function art(){
 for(const BS of window.BBSS||(window.BBS?[window.BBS]:[])){const m=await pic(BS[0]),c=canvas(m.width,m.height),g=c.getContext('2d',{willReadFrequently:true});g.drawImage(m,0,0);for(const n in BS[1]){const[x,y,w,h]=BS[1][n],D=g.getImageData(x,y,w,h).data,d=new Uint8Array(w*h);for(let i=0;i<w*h;i++)d[i]=D[i*4];BB[n]={w,h,d}}}
 for(const[A,S]of window.ATLASES||[])await atlas(A,S);
 await atlas(ATLAS,SPR);await ports(PORT,128);if(window.PICS)await ports(window.PICS,128)}
async function atlas(ATLAS,SPR){
 const m=await pic(ATLAS),c=canvas(m.width,m.height),g=c.getContext('2d',{willReadFrequently:true});g.drawImage(m,0,0);
 for(const n in SPR){const[x,y,w,h,ax,ay]=SPR[n],d=g.getImageData(x,y,w,h),D=d.data;for(let i=0;i<w*h;i++){const v=D[i*4],j=i*4;let a=255,q=40;if(v>200){a=((i%w)+(i/w|0))&1?255:0}else if(v>120)a=0;else if(v>60)q=250;D[j]=q;D[j+1]=q==40?38:250;D[j+2]=q==40?35:250;D[j+3]=a}
  const o=canvas(w,h);o.getContext('2d').putImageData(d,0,0);IMG[n]={c:o,ax,ay,w,h}}
}
async function ports(PORT){
 for(const n in PORT){const[k,b]=PORT[n],m=await pic(b);PF[n]=[];for(let f=0;f<k;f++){const c=canvas(128,128),g=c.getContext('2d',{willReadFrequently:true});g.drawImage(m,0,-128*f);const d=g.getImageData(0,0,128,128),D=d.data;for(let i=0;i<65536;i+=4){const r=D[i]>90&&D[i]<160,p=D[i]>160;D[i]=r?214:p?250:40;D[i+1]=r?36:p?250:38;D[i+2]=r?40:p?250:35}g.putImageData(d,0,0);PF[n].push(c)}}
}
const spr=(g,n,x,y)=>{const s=IMG[n];if(s)g.drawImage(s.c,Math.round(x)-s.ax,Math.round(y)-s.ay)};
/* ---------- места ---------- */
let gnd={},fogC=null,fogS=-1;
const inv=(g,n,x,y)=>{const s=IMG[n],c=canvas(s.w,s.h),q=c.getContext('2d');q.drawImage(s.c,0,0);const d=q.getImageData(0,0,s.w,s.h),D=d.data;for(let i=0;i<D.length;i+=4){const p=D[i]<100;D[i]=p?250:40;D[i+1]=p?250:38;D[i+2]=p?250:35}q.putImageData(d,0,0);g.drawImage(c,x-s.ax,y-s.ay)};
function ground(k){if(!gnd[k]){const m=2*(PL[k].m||0),c=canvas(PL[k].w+m,PL[k].h+m);PL[k].ground(c.getContext('2d'));gnd[k]=c}return gnd[k]}
function fogs(){const s=(window.NORTH()?1:0)+(window.EAST?.()?2:0);if(fogC&&fogS==s)return fogC;fogS=s;fogC=[0,1].map(q=>{const W=660,H=580,M=60,c=canvas(W+2*M,H+2*M),g=c.getContext('2d'),d=g.createImageData(W+2*M,H+2*M),D=d.data;for(let y=0;y<H+2*M;y++)for(let x=0;x<W+2*M;x++){const wx=x-M,wy=y-M,out=wx<0||wy<0||wx>=W||wy>=H,v=out?1:fogAt(wx,wy);if(v>0&&(h2(x*3+q*7,y*5+q)<v*1.02||ditherDot(x,y,v))){const j=(y*(W+2*M)+x)*4,p=h2(x+q*31,y*2+q*17)>.52;D[j]=p?250:40;D[j+1]=p?250:38;D[j+2]=p?250:35;D[j+3]=255}}g.putImageData(d,0,0);return c});return fogC}
/* ---------- мир ---------- */
const wc=$('world'),wg=wc.getContext('2d');let vw=156,vh=200,px=2,clock=0,busy=true,near=null,camx=0,camy=0,DX=0,DY=0,padR=1;
function size(){const d=devicePixelRatio||1,W=innerWidth,H=innerHeight,por=W<H*.8,b=document.body;b.className=por?'P':'';
 const w=W*d,h=H*d;px=Math.max(1,Math.floor(Math.min(w/146,h/(por?150:170))));vw=w/px;vh=h/px;wc.width=Math.ceil(w);wc.height=Math.ceil(h);wc.style.width=wc.width/d+'px';wc.style.height=wc.height/d+'px';wg.imageSmoothingEnabled=false;b.style.setProperty('--u',Math.max(1,Math.round(px*.6))/d+'px');
 const q0=Math.max(1,Math.floor(116*d/44))*44/d;padR=q0/2;$('pad').style.width=$('pad').style.height=q0+'px';padDraw();rope();
 const s=W>=H*.8?Math.min(H*.86,W*.46):Math.min(W,Math.max(H*.34,H-372)),q=Math.max(1,Math.floor(s*d/128))*128/d+'px';{const s2=W>=H*.8?s:Math.min(W,H-230);PCS=[q,Math.max(1,Math.floor(s2*d/128))*128/d+'px'];PTOP=PCS.map(z=>por?Math.max(0,Math.round((H-parseFloat(z)-350)*.55)):0)}for(const i of['pc','pcv'])$(i).style.width=$(i).style.height=q;if($('dlg').className=='cut')$('pc').style.width=$('pc').style.height=PCS[1];cellSize()}
{const c=canvas(12,11),g=c.getContext('2d');for(let y=0;y<11;y++)for(let x=0;x<12;x++){const q=Math.abs(x-6)+Math.abs(y-5),e=Math.min(x,12-x)+Math.abs(y-5);g.fillStyle=y==0||y==10||q==4||q<=1||e<=1&&q>4?PAP:INK;g.fillRect(x,y,1,1)}document.documentElement.style.setProperty('--orn',`url(${c.toDataURL()})`)}
function padDraw(){const g=$('pad').getContext('2d'),a=joy.dx*11,b=joy.dy*11;g.clearRect(0,0,44,44);for(let y=0;y<44;y++)for(let x=0;x<44;x++){const u=x-21.5,v=y-21.5,r=Math.hypot(u,v),k=Math.hypot(u-a,v-b);let c=null;if(r<21.8)c=r>19.8?PAP:INK;if(r<17.6&&r>13&&(Math.abs(u)<17.6-r+.4||Math.abs(v)<17.6-r+.4)&&k>10)c=PAP;if(k<9.8)c=k>7.8?INK:PAP;if(k<7.8&&k>5.4&&u-a+v-b>4&&(x+y)&1)c=INK;if(c){g.fillStyle=c;g.fillRect(x,y,1,1)}}}
function rope(){const g=$('rope').getContext('2d'),n=5,n0=Math.ceil(KC()/KT*5);g.clearRect(0,0,46,9);const ink=getComputedStyle($('knots')).color;g.fillStyle=ink;for(let x=0;x<46;x++)g.fillRect(x,4+Math.round(Math.sin(x*.42)*.7),1,1);for(let i=0;i<n;i++){const x=2+i*(41/Math.max(1,n-1))|0;if(i<n0){g.fillRect(x-1,2,3,5);g.fillRect(x-2,3,5,3)}}}
const P=()=>PL[place];
function hits(x,y){const p=P();for(const[,a,b,c,f]of p.props)if(c&&(!f||f())&&x+4>a+c[0]&&x-4<a+c[0]+c[2]&&y+1>b+c[1]&&y-3<b+c[1]+c[3])return true;
 for(const[n,a,b]of npcs())if(!(n=='dog'&&F.dog)&&Math.abs(x-a)<9&&Math.abs(y-b)<6)return true;
 return p.hit(x,y)}
// если рыцарь оказался внутри препятствия, ставим его на ближайшее свободное место
function unstick(){if(!hits(me.x,me.y))return;for(let r=2;r<90;r+=2)for(let i=0;i<24;i++){const a=i*Math.PI/12,x=me.x+Math.cos(a)*r,y=me.y+Math.sin(a)*r;if(!hits(x,y)){me.x=x;me.y=y;return}}}
const npcs=()=>{const n=P().npc;return typeof n=='function'?n():n};
const key={},joy={on:0,dx:0,dy:0,m:0};let stepT=0,vx=0,vy=0;
function update(dt){
 clock+=dt;let dx=(key.ArrowRight||key.KeyD?1:0)-(key.ArrowLeft||key.KeyA?1:0)+joy.dx,dy=(key.ArrowDown||key.KeyS?1:0)-(key.ArrowUp||key.KeyW?1:0)+joy.dy,l=Math.hypot(dx,dy);me.mv=0;
 if(busy||l<.22)dx=dy=l=0;else if(l>1){dx/=l;dy/=l;l=1}
 // плавный разгон, чтобы шаг не дёргался при смене направления
 const k=1-Math.exp(-dt*18);vx+=(dx-vx)*k;vy+=(dy-vy)*k;if(!l&&Math.hypot(vx,vy)<.05||busy)vx=vy=0;
 if(vx||vy){unstick();const v=64*(P().spd||1)*dt,ox=me.x,oy=me.y;let a=vx*v,b=vy*v*.86,fx=!hits(ox+a,oy),fy=!hits(ox,oy+b);if(fx)me.x+=a;if(fy&&!hits(me.x,oy+b))me.y+=b;
  // мягко обходим углы
  if(!fx&&Math.abs(dx)>.7&&Math.abs(dy)<.35)for(const q of[-1,1])if(!hits(ox+Math.sign(dx)*2,oy+q*7)&&!hits(ox,oy+q*v)){me.y+=q*v*.8;break}
  if(!fy&&Math.abs(dy)>.7&&Math.abs(dx)<.35)for(const q of[-1,1])if(!hits(ox+q*7,oy+Math.sign(dy)*2)&&!hits(ox+q*v,oy)){me.x+=q*v*.8;break}
  // взгляд держится за прежнюю ось, пока другая явно не сильнее
  if(l){const hor=me.d>1,A=Math.abs(dx),B=Math.abs(dy);me.d=(hor?A>B*.62:A>B*1.6)?(dx<0?2:3):(dy<0?1:0)}
  me.mv=Math.hypot(me.x-ox,me.y-oy)>v*.15?1:0;if(me.mv){me.t+=dt*7.5*Math.max(.55,Math.hypot(vx,vy));stepT+=dt;if(stepT>.30){stepT=0;sfx('step',P().st||.2)}}}
 if(!me.mv)me.t=0;
 if(F.dog&&P().pet){const a=me.x-pet.x,b=me.y-pet.y,l=Math.hypot(a,b);if(l>120){pet.x=me.x+14;pet.y=me.y+3}if(l>(pet.m?20:28)){const v=Math.min(70,l*2.2)*dt;pet.x+=a/l*v;pet.y+=b/l*v;pet.d=(pet.d>1?Math.abs(a)>Math.abs(b)*.6:Math.abs(a)>Math.abs(b)*1.6)?(a<0?2:3):b<0?1:0;pet.t+=dt*9;pet.m=1}else pet.m=0}
 near=null;if(!busy){let m=1e9;for(let u of P().use){if(u[5]&&!u[5]())continue;if(!u[1]){const n=npcs().find(n=>n[0]==u[0]);if(!n)continue;u=[u[0],n[1],n[2]+4,u[3],u[4]]}const q=Math.hypot(me.x-u[1],(me.y-u[2])*1.25);if(q<u[3]+4&&q<m){m=q;near=u}}if(F.dog&&P().pet&&m>1e8&&Math.hypot(me.x-pet.x,me.y-pet.y)<24&&!me.mv)near=['dog',pet.x,pet.y,0,'Погладить'];
  P().tick?.(dt);const e=P().exit();if(e)run(e)}
 btnAct();
}
let aL=null;function btnAct(){const t=near&&!busy?tr(window.HIDEO?.()??near[4]):'';if(t===aL)return;aL=t;$('act').className=t?'':'off';$('act').textContent=t||tr('Действие')}
function mover(g,n,X,Y){const s=IMG[n];if(!s)return;g.setTransform(px,0,0,px,X-s.ax*px,Y-s.ay*px);g.drawImage(s.c,0,0)}
function render(){
 const p=P(),g=wg,W=wc.width,H=wc.height,M=p.m||0;g.setTransform(1,0,0,1,0,0);g.fillStyle=p.bg||INK;g.fillRect(0,0,W,H);
 // камера считается в экранных пикселях от рыцаря: он стоит, мир едет ровно
 const mx=Math.round(me.x*px),my=Math.round(me.y*px),lim=(c,size,v,pad)=>{const a=-pad*px,b=(size+pad)*px-v;return b<a?Math.round((a+b)/2):Math.round(cl(c,a,b))};
 DX=lim(mx-Math.round(W/2),p.w,W,(p.pad||[0,0])[0]);DY=lim(my-Math.round(H/2)-10*px,p.h,H,(p.pad||[0,0])[1]);camx=DX/px;camy=DY/px;
 const world=()=>g.setTransform(px,0,0,px,-DX,-DY);world();g.drawImage(ground(place),-M,-M);p.under?.(g);
 const L=[];for(const[n,x,y,,f]of p.props)if(!f||f())L.push([y+(p.flat?.includes(n)||n=='hatch'||n=='bowl'?-30:n=='wings'?6:0),n=='wings'?'wings_'+Math.floor((T.wstop?.()?2:clock*(still?0:7))%8):n=='ogon'?'ogon_'+(still?0:Math.floor(clock*7)%3):n,x*px,y*px]);
 for(const[n,x,y,d0]of npcs()){if(n=='dog'){if(!F.dog)L.push([y,'dogsit_'+(Math.sin(clock*5)>0?1:0),x*px,y*px]);continue}const a=me.x-x,b=me.y-y,c=Math.hypot(a,b)<46,d=!c?d0||0:Math.abs(a)>Math.abs(b)*1.2?(a<0?2:3):b<-4?1:0;let X=x,Y=y;L.push([Y,n+'_'+d+'_0',X*px,(Y-(Math.sin(clock*2+x)>.55&&!still?1:0))*px])}
 if(F.dog&&p.pet)L.push([pet.y,pet.m?`dog_${pet.d}_${Math.floor(pet.t)%4}`:'dogsit_'+(Math.sin(clock*6)>0?1:0),Math.round(pet.x*px),Math.round(pet.y*px)]);
 L.push([me.y+.1,`knight_${me.d}_${me.mv?Math.floor(me.t)%4+1:0}`,mx,my]);if(p.carry)L.push([me.y+.2,`mirkr_${me.d}_0`,mx,my-(me.mv&&Math.floor(me.t)%2?18:17)*px]);L.sort((a,b)=>a[0]-b[0]);
 for(const[,n,x,y]of L){if(!p.nosh&&/^(knight|sych|marta|tim|hob|iva|lut|roman|monk|yan|drov|dama|fonar|strazh|gosp|sonya)_/.test(n)){g.setTransform(px,0,0,px,x-DX,y-DY);g.fillStyle=INK;for(let i=-7;i<8;i++)for(let j=-1;j<3;j++)if((i+j)&1&&Math.hypot(i/7.5,(j-.5)/2.2)<1)g.fillRect(i+2,j,1,1)}mover(g,n,x-DX,y-DY)}
 world();
 p.fx?.(g);
 if(near&&!busy&&near[0]!='cvetok'){const y=(near[2]||0)-(/tim|dog|bowl|stone|hatch|bucket|chest|table|letters|chute|grave|sack|bed|slab/.test(near[0])?26:38);mark(g,near[1],Math.round(y+Math.sin(clock*5)*1.5),Math.PI/2,4)}
 const q=T.goal();if(q&&!busy){let[x,y]=[q[2],q[3]];if(q[1]!=place){[x,y]=P().way?.(q[1])||[0,0]}if(x){const sx=x-camx,sy=y-camy-38,m=12,b=Math.round(Math.sin(clock*4)*2);const on=sx>m&&sx<vw-m&&sy>m&&sy<vh-m;const X=Math.round(cl(sx,m,vw-m)+camx),Y=Math.round(cl(sy,m,vh-m)+camy);if((Math.hypot(me.x-x,me.y-y)>30||!on)&&!(near&&Math.hypot(near[1]-x,near[2]-y)<20)){const a=on?Math.PI/2:Math.atan2(sy-vh/2,sx-vw/2);mark(g,X,Y+(on?b:0),a)}}}
}
function mark(g,x,y,a,z=5){for(const[c,r]of[[INK,z+2],[PAP,z]]){g.fillStyle=c;const ca=Math.cos(a),sa=Math.sin(a);for(let j=-8;j<9;j++)for(let i=-8;i<9;i++){const u=i*ca+j*sa,v=-i*sa+j*ca;if(u>-r*.6&&Math.abs(v)<(r-u)*.62&&u<r)g.fillRect(Math.round(x)+i,Math.round(y)+j,1,1)}}}
function smoke(g,x0,y0,h,c=INK){g.fillStyle=c;for(let i=0;i<h;i++){const q=i/h,x=x0+Math.sin(i*.17-clock*1.2+x0)*(1+q*4)+q*q*12;for(let k=-3;k<4;k++)if(Math.abs(k)<=1+q*3&&h2((i-Math.floor(clock*8))*5+k*3,x0)>.52+q*.42)g.fillRect(Math.round(x+k),y0-i,1,1)}}
function ash(g,c=INK){g.fillStyle=c;const R=P().m&&place=='hut';for(let i=0;i<34;i++){const x=((h2(i,5)*vw+clock*(4+h2(i,6)*7)-camx)%vw+vw)%vw+camx,y=((h2(i,7)*vh+clock*(6+h2(i,8)*7)-camy)%vh+vh)%vh+camy;if(R&&x>-6&&x<152&&y>6&&y<224)continue;g.fillRect(Math.round(x),Math.round(y),1,1)}}
/* ---------- диалоги ---------- */
const NAMES={znam:'Знаменщик',dama:'Дама в шляпе',fonar:'Фонарщик',strazh:'Стражник',gosp:'Господин с усами',sonya:'Мальва',edrik:'Твоя память',mirk:'Рдян',yan:'Шафран',drov:'Лесоруб',monk:'Брат Молчан',krasil:'Красильщик',ilva:'Марена',girl:'Девочка',roman:'Мельник',sych:'Дед Сыч',knight:'Рыцарь',marta:'Охра',tim:'Азур',hob:'Кобальт',iva:'Сиена',lut:'Бакан'},PITCH={znam:115,dama:250,fonar:125,strazh:100,gosp:140,sonya:430,edrik:95,mirk:400,yan:150,drov:90,monk:100,krasil:130,ilva:300,girl:420,roman:105,sych:120,knight:95,marta:260,tim:380,hob:80,iva:220,lut:140};
const KT=Object.keys(KN).length,KC=()=>K.filter(k=>k in KN).length;let PCS=['256px','256px'],PTOP=[0,0],pWho=null,pT=0,dl=null;
// экран чёрный, а картинки нет: показываем рыцаря в пути
const WAY=()=>['put','put','put','put','les','les','gorod'].map(n=>PF[n]?n:'put')[CH];
function show(who,text,opts,pc){return new Promise(res=>{const d=$('dlg');if(!pc&&!who&&$('fade').className)pc=WAY();d.style.setProperty('--pt',(opts?.length>3?0:PTOP[pc?1:0])+'px');d.hidden=false;d.style.zIndex=$('fade').className?2:'';d.className=who||pc?(pc?'cut':''):'note';if(pc&&pWho!=pc)pT=0;$('pc').style.width=$('pc').style.height=PCS[pc?1:0];pWho=pc||who||null;text=tr(text);$('who').textContent=window.HIDE?.(who)??tr(NAMES[who]||'');$('who').hidden=!$('who').textContent;$('opts').replaceChildren();const L=text.length;if(opts)opts=opts.map(o=>window.EAT?EAT(tr(o)):tr(o));dl={text,n:0,L,who,res,opts,done:false,t:performance.now()};if(still)fin()})}
function fin(){if(!dl||dl.done)return;dl.done=true;$('txt').textContent=dl.text;const d=dl;$('opts').replaceChildren(...(d.opts||['Дальше']).map((t,i)=>{const b=document.createElement('button');b.textContent=tr(t);if(!d.opts)b.className='main';b.onclick=e=>{e.stopPropagation();if(dl!==d)return;dl=null;d.res(d.opts?i:0)};return b}))}
function talk(now){if(!dl||dl.done)return;const n=Math.floor((now-dl.t)/1000*48);if(n!=dl.n){if(n%4==0&&dl.who)blip(PITCH[dl.who]);dl.n=n;$('txt').textContent=dl.text.slice(0,n);if(n>=dl.L)fin()}}
$('dlg').onclick=()=>{if(dl&&!dl.done)fin();else if(dl&&!dl.opts)$('opts').firstChild?.click()};
async function cut(p,l){const L=[].concat(l);for(const t of L)await show('',t,null,p)}
const say=(w,t)=>show(w,t),ask=(w,t,o)=>show(w,t,o),note=t=>show('',t);
const hideD=()=>{$('dlg').hidden=true;pWho=null};
let tq=Promise.resolve();function knot(k){if(K.includes(k))return;K.push(k);sfx('chime',.35);tq=tq.then(async()=>{while(busy&&!(ce&&!ce.lock&&!PZ))await wait(200);$('toast').textContent=tr('Узелок: ')+tr(KALL[k]);$('toast').className='on';await wait(3800);$('toast').className='';await wait(500)});hud()}
function touch(k){if(!F['t_'+k])F.touch=(F.touch||0)+1;F['t_'+k]=(F['t_'+k]||0)+1}
function hud(){const g=T.goal();$('goal').textContent=g?tr(g[0]):'';$('kn').textContent=KC()+'/'+KT;$('mn').setAttribute('aria-label',tr('Меню'));$('knots').setAttribute('aria-label',tr('Узелки')+' '+KC());aL=null;rope()}
async function run(f){if(busy)return;busy=true;joyEnd();hud();btnAct();try{await f()}catch(e){setTimeout(()=>{throw e})}/* ошибка в сцене не должна запирать игрока */hideD();hud();save();await wait(120);busy=false}
async function go(p,x,y,d){window.LEAVE?.();$('fade').className='on';hideD();await wait(380);place=p;me.x=x;me.y=y;me.d=d??PL[p].d0??0;vx=vy=0;pet.x=x+14;pet.y=y+4;ground(p);if(!PL[p].quiet)sfx('creak',.25);music(PL[p].mus);amb(PL[p].wind);save();$('fade').className='';await wait(300)}
const act=()=>{if(busy||!near)return;const k=near[0];run(()=>T[k]())};
/* ---------- вид от первого лица ---------- */
let ce=null;const cc=$('cc'),cg=cc.getContext('2d'),BB={};let cn=128;
function cellSize(){const d=devicePixelRatio||1,s=innerWidth<innerHeight*.8?Math.min(innerWidth,innerHeight-Math.min(262,innerHeight*.40)):Math.min(innerWidth*.6,innerHeight-20),q=Math.max(1,Math.floor(s*d/136));cn=Math.min(190,Math.floor(s*d/q));cc.width=cc.height=cn;cc.style.width=cc.style.height=cn*q/d+'px'}
function cdraw(){const n=cn,I=cg.createImageData(n,n),D=I.data,W0=ce.D,CM=W0.map,wood=W0.tex=='plank',a=ce.a,fx=Math.sin(a),fy=-Math.cos(a),qx=-fy*.72,qy=fx*.72,ox=ce.x+.5-fx*.36,oy=ce.y+.5-fy*.36,W=n*.86,mid=n*.47+Math.sin(ce.b||0)*2+(ce.shake?Math.sin(clock*40)*ce.shake:0),G=new Float32Array(n*n),Z=new Float32Array(n),lum=(W0.lum||1.05)+Math.sin(clock*9)*.05+Math.sin(clock*23)*.04,fall=d=>Math.max(0,lum*1.15/(1+d*d*(W0.fall||.42))-.03),sol=(x,y)=>(CM[y]?.[x]??'#')=='#';
 for(let i=0;i<n;i++){const k=2*(i+.5)/n-1,rx=fx+qx*k,ry=fy+qy*k;let X=Math.floor(ox),Y=Math.floor(oy),dx=Math.abs(1/rx),dy=Math.abs(1/ry),tx=(rx<0?ox-X:X+1-ox)*dx,ty=(ry<0?oy-Y:Y+1-oy)*dy,s=0,c=0;do{if(tx<ty){tx+=dx;X+=rx<0?-1:1;s=0}else{ty+=dy;Y+=ry<0?-1:1;s=1}}while(!sol(X,Y)&&++c<20);const d=Math.max(.05,s?ty-dy:tx-dx);Z[i]=d;let u=s?ox+d*rx:oy+d*ry;u-=Math.floor(u);const h=W/d,t=mid-h/2,f=fall(d)*(s?1:.62);
  for(let y=0;y<n;y++){let v;if(y>=t&&y<t+h){const w=(y-t)/h;
    if(W0.tex=='zal'){const e=Math.min(u,1-u);v=(e<.10?(Math.abs(e-.085)<.012?.03:.95):w<.08||w>.93?.92:Math.abs(w-.70)<.012||Math.abs(e-.17)<.010&&w>.16&&w<.64||(Math.abs(w-.16)<.010||Math.abs(w-.64)<.010)&&e>.17?.75:.05)*f}
    else if(wood){const b=Math.floor(u*4),q=u*4-b,g=h2(b+X*7,Y*5+3);v=(q<.09?.02:.34+.5*g)*f;if(q>.09&&Math.abs(Math.sin(w*26+g*30+Math.sin(q*3+g*9)*1.6))<.10)v*=.45;if(w<.09||w>.93)v=.75*f;if(Math.abs(w-.09)<.012||Math.abs(w-.93)<.012)v=0;if(q>.44&&q<.56&&(Math.abs(w-.16)<.012||Math.abs(w-.86)<.012))v=0;if(u<.10||u>.90)v=(u<.02||u>.98||Math.abs(u-.10)<.015||Math.abs(u-.90)<.015)?0:.85*f}
    else{const r=Math.floor(w*6),uu=u*3+(r&1)*.5+h2(r,X+Y)*.3,b=Math.floor(uu),q=uu-b,z=w*6-r;v=q<.08||z<.14?.04:(.48+.5*h2(b*3+r*17+X*5,Y*11)-(z>.8?.25:0))*f}}
   else{const q=W/2/Math.max(1,Math.abs(y-mid)),wx=ox+rx*q,wy=oy+ry*q;
    if(W0.tex=='zal')v=y>mid?(q>4.5?.05:((Math.floor(wx*2)+Math.floor(wy*2))&1?.95:.03)*fall(q)):(wy-Math.floor(wy)<.14&&q<4.5?.55:.04)*fall(q);
    else if(wood)v=y>mid?((wx*4-Math.floor(wx*4))<.08?.05:.42+.35*h2(Math.floor(wx*4),Math.floor(wy*1.2+Math.floor(wx*4)*.37))+(W0.flour?.5*(h2(Math.floor(wx*22),Math.floor(wy*22))>.55):0))*fall(q):(((wy*1.5-Math.floor(wy*1.5))<.26)?.62:.10)*fall(q);
    else v=y>mid?(.25+.5*h2(Math.floor(wx*5),Math.floor(wy*5)))*fall(q):((wx*3-Math.floor(wx*3))<.3?.5:.12)*fall(q)}G[y*n+i]=v}}
 const L=W0.things();
 L.map(([x,y,s,h,l=0])=>{const rx=x-ox,ry=y-oy;return{s,h,l,z:rx*fx+ry*fy,k:(rx*qx+ry*qy)/.5184}}).filter(o=>o.z>.35).sort((a,b)=>b.z-a.z).forEach(({s,h,l,z,k})=>{const B=BB[s],sc=W/z,H=sc*h,w=B?H*B.w/B.h:H*.78,x0=n/2+k/z*n/2-w/2,y0=mid+sc/2-H-l*sc,yt=mid-sc/2,f=s[0]=='f'?1.5:fall(z)*(B?1.35:1.25);for(let x=Math.max(0,Math.ceil(x0));x<Math.min(n,x0+w);x++)if(z<Z[x]+.25)for(let y=Math.max(0,Math.ceil(l?Math.max(y0,yt):y0));y<Math.min(n,y0+H);y++){const u=(x-x0)/w*2-1,v=(y-y0)/H;let g=-1;
  if(B){const q=B.d[Math.min(B.h-1,v*B.h|0)*B.w+Math.min(B.w-1,(x-x0)/w*B.w|0)];if(q)g=(q-1)/254}
  else if(s=='barrel'){const r=.80+.20*Math.sin(v*3.14),top=(v-.09)/.09;if(v<.18&&Math.hypot(u/.80,top)<1)g=Math.hypot(u/.66,top/.72)<1?.0:.9;else if(v>=.09&&Math.abs(u)<r&&(v<.93||Math.hypot(u/r,(v-.93)/.07)<1)){const e=u/r;g=(.95-.75*ss(-.3,1,e))*(Math.abs(Math.sin(Math.asin(cl(e,-1,1))*5))<.16?.25:1);if(Math.abs(v-.32)<.035||Math.abs(v-.74)<.035)g=.03}if(Math.abs(u)>=r-.05&&g>=0)g=.0}
  else{if(v>.25&&Math.abs(u)<.75)g=v<.45?.95:.05;if(v>.25&&Math.abs(u)>.62&&Math.abs(u)<.75)g=1;if(v<=.25&&Math.abs(u)<.6)g=(Math.abs(u)>.1&&v<.18)?1:.4;if(v>.93&&g>=0)g=1}
  if(g>=0)G[y*n+x]=g*f}});
 // мука в воздухе
 if(W0.flour&&!still)for(let i=0;i<46;i++){const x=(h2(i,3)*n+Math.sin(clock*.5+i)*9+n)%n|0,y=(h2(i,4)*n+clock*(5+h2(i,5)*9))%n|0;G[y*n+x]=1}
 for(let y=0;y<n;y++)for(let x=0;x<n;x++){const p=ditherDot(x,y,ss(.05,.66,G[y*n+x])*1.02),j=(y*n+x)*4;D[j]=p?250:40;D[j+1]=p?250:38;D[j+2]=p?250:35;D[j+3]=255}cg.putImageData(I,0,0)}
function tween(ms,f){return new Promise(r=>{const t0=performance.now(),k=n=>{const p=still?1:Math.min(1,(n-t0)/ms);f(p<.5?2*p*p:1-2*(1-p)*(1-p));p<1?requestAnimationFrame(k):r()};requestAnimationFrame(k)})}
// D: map, solid (знаки, в которые нельзя войти), things(), step(клетка), look(знак, клетка) -> [подпись, действие]
const front=()=>[ce.x+[0,1,0,-1][ce.d],ce.y+[-1,0,1,0][ce.d]];
function ceBtn(){const b=$('ca');if(!ce)return;const[x,y]=front(),l=ce.D.look?.(ce.D.map[y]?.[x]??'#',x+','+y);ce.l=l;b.hidden=!l;$('ceg').textContent=tr(ce.D.goal?.()||'');if(l)b.textContent=tr(window.HIDEO?.()??l[0])}
async function dungeon(D,x,y,d){$('fade').className='on';hideD();await wait(400);cellSize();ce={x,y,d,a:d*Math.PI/2,seen:{},lock:0,D};$('cel').hidden=false;$('goal').hidden=true;music(D.mus||'cellar');ceBtn();cdraw();$('fade').className='';
 const res=await new Promise(done=>{ce.done=done;const q=async f=>{if(!ce||ce.lock)return;ce.lock=1;ceBtn();try{await f()}catch(e){setTimeout(()=>{throw e})}hideD();if(ce){ce.lock=0;ceBtn();save()}};ce.q=q;
  const spin=async k=>{const a=ce.a;ce.d=(ce.d+k+4)%4;await tween(210*Math.abs(k),p=>ce.a=a+k*Math.PI/2*p);ce.a=ce.d*Math.PI/2};ce.spin=spin;
  const turn=k=>q(()=>spin(k)),step=()=>q(async()=>{const[nx,ny]=front(),c=D.map[ny]?.[nx]??'#';if(c=='#'||D.solid?.includes(c)){sfx('step',.15);return}const ox=ce.x,oy=ce.y;sfx('step',.4);await tween(300,p=>{ce.x=ox+(nx-ox)*p;ce.y=oy+(ny-oy)*p;ce.b=p*Math.PI});ce.x=nx;ce.y=ny;ce.b=0;await D.step?.(nx+','+ny,c)});
  $('cl').onclick=()=>turn(-1);$('cr').onclick=()=>turn(1);$('cu').onclick=step;$('ca').onclick=()=>{const l=ce?.l;if(l)q(l[1])};ce.turn=turn;ce.step=step;if(D.start)q(D.start)});
 $('fade').className='on';hideD();await wait(420);$('cel').hidden=true;$('goal').hidden=false;ce=null;$('fade').className='';return res}
/* ---------- конец главы ---------- */
/* ---------- ввод ---------- */
function joyMove(x,y,R){const l=Math.hypot(x,y);joy.m=Math.max(joy.m,l);if(l>R*.18){const k=Math.min(1,l/(R*.8))/l;joy.dx=x*k;joy.dy=y*k}else joy.dx=joy.dy=0;padDraw()}
function joyEnd(){joy.on=0;if(joy.dx||joy.dy){joy.dx=joy.dy=0}$('pad').className='';padDraw()}
// Ходьба: круг появляется там, где палец коснулся карты. Короткое касание рядом с предметом это действие.
const padAt=(x,y,c)=>{const p=$('pad');p.className=c;p.style.left=x-padR+'px';p.style.top=y-padR+'px'};
const padHint=()=>{let n=0;try{n=localStorage.getItem('krasny-pad')}catch{}if(!n&&matchMedia('(pointer:coarse)').matches)padAt(padR+22,innerHeight-padR-34,'hint')};
wc.onpointerdown=e=>{if(busy||joy.on)return;wc.setPointerCapture(e.pointerId);joy.on=1;joy.id=e.pointerId;joy.m=0;joy.t=performance.now();joy.px=e.clientX;joy.py=e.clientY};
wc.onpointermove=e=>{if(joy.on!=1||joy.id!=e.pointerId||busy)return;let x=e.clientX-joy.px,y=e.clientY-joy.py,l=Math.hypot(x,y);if(l>padR){const k=(l-padR)/l;joy.px+=x*k;joy.py+=y*k;x-=x*k;y-=y*k}joyMove(x,y,padR);if(joy.m>7){padAt(cl(joy.px,padR+4,innerWidth-padR-4),cl(joy.py,padR+4,innerHeight-padR-4),'on');if(joy.m>padR*.6)try{localStorage.setItem('krasny-pad',1)}catch{}}};
wc.onpointerup=wc.onpointercancel=e=>{if(joy.on!=1||joy.id!=e.pointerId)return;const t=joy.m<8&&performance.now()-joy.t<350&&near;joyEnd();if(t)act()};
$('act').onpointerdown=e=>{e.preventDefault();act()};$('act').onclick=e=>{if(e.detail==0)act()};
addEventListener('contextmenu',e=>{if(e.target.tagName!='TEXTAREA')e.preventDefault()});
addEventListener('keydown',e=>{if(e.ctrlKey||e.metaKey)return;key[e.code]=1;const go=['Space','Enter','KeyE'].includes(e.code);if(/^Arrow|Space/.test(e.code)&&e.target.tagName!='TEXTAREA'&&$('card').hidden&&$('menu').hidden)e.preventDefault();
 if(!$('menu').hidden){if(e.code=='Escape')$('mx').click();return}if(!$('card').hidden)return;if(!$('jr').hidden){if(['Escape','KeyJ'].includes(e.code))$('jx').click();return}
 if(dl){if(/^Digit[1-4]$/.test(e.code)&&dl.done&&dl.opts)$('opts').children[e.code.slice(5)-1]?.click();else if(go&&!e.repeat){if(!dl.done)fin();else if(!dl.opts)$('opts').firstChild.click();else if(document.activeElement?.parentNode==$('opts'))document.activeElement.click()}else if(dl.done&&dl.opts&&/Arrow(Up|Down)/.test(e.code)){const c=[...$('opts').children],i=c.indexOf(document.activeElement);c[(i+(e.code=='ArrowDown'?1:-1)+c.length)%c.length].focus()}return}
 if(PZ){PZ.key?.(e);return}
 if(ce&&!ce.lock){if(e.code=='ArrowLeft'||e.code=='KeyA')ce.turn(-1);if(e.code=='ArrowRight'||e.code=='KeyD')ce.turn(1);if(e.code=='ArrowUp'||e.code=='KeyW')ce.step();if(go&&!e.repeat&&!$('ca').hidden)$('ca').click();return}
 if(!busy&&go&&!e.repeat&&document.activeElement?.tagName!='BUTTON')act();if(!busy&&e.code=='KeyJ')$('knots').click();if(!busy&&e.code=='Escape')$('mn').click()});
addEventListener('keyup',e=>key[e.code]=0);addEventListener('blur',()=>{for(const k in key)key[k]=0});
// Экран узелков: верёвка, на которой каждый узелок завязан по-своему. Коснись узелка, и он расскажет, что помнит.
const KNOT=[t=>[Math.sin(t)+2*Math.sin(2*t),Math.cos(t)-2*Math.cos(2*t),3.5],t=>[Math.sin(2*t)*.75,Math.sin(t),11],t=>[Math.sin(2*t+.6),Math.sin(3*t),9.5],t=>[Math.cos(t)*.9+Math.cos(3*t),Math.sin(t)*.9-Math.sin(3*t),5.8],t=>[Math.sin(t)*1.15,Math.sin(2*t)*.72,10],t=>[Math.cos(t*2.5)*(1.1-t*.14),Math.sin(t*2.5)*(1.1-t*.14),10],t=>[Math.cos(2*t)+.8*Math.cos(3*t),Math.sin(2*t)-.8*Math.sin(3*t),5.8],t=>[Math.sin(t)*1.05,Math.sin(3*t)*.85,10]];
function knotDraw(g,i,x,y,fg,bg,z=1){const f=KNOT[i%8],n=260,m=i>7?-1:1,pt=k=>{const[a,b,r]=f(k/n*6.2832);return[x+a*r*m*z,y+b*r*z]};
 for(let k=0;k<n+9;k++){const o=pt(Math.min(k,n));if(k<=n)disc(g,bg,...o,2.6*z,1);if(k>8)disc(g,fg,...pt(k-9),1.3*z,1)}}
function ropeBox(ch){const U=UZLY[ch],N=Object.keys(U),W=156,Q=39,rows=Math.ceil(N.length/4),H=rows*37+6,c=canvas(W,H),g=c.getContext('2d'),d=document.createElement('div'),p=document.createElement('p'),dpr=devicePixelRatio||1,s=Math.max(1,Math.floor(Math.min(innerWidth-36,520)*dpr/W))/dpr;d.className='kb';c.style.width=W*s+'px';c.style.height=H*s+'px';p.className='kt';c.setAttribute('role','img');
 const at=i=>{const r=i/4|0,q=i%4;return[Q*((r&1?3-q:q)+.5),20+r*37]};let sel=-1;N.forEach((k,i)=>{if(K.includes(k))sel=i});for(let j=K.length;j--;){const i=N.indexOf(K[j]);if(i>=0){sel=i;break}}
 const draw=()=>{g.fillStyle=INK;g.fillRect(0,0,W,H);for(let r=0;r<rows;r++){const y=20+r*37,last=r==rows-1;for(let x=(r?8:0);x<(last?W:W-8);x++){const v=y+Math.sin(x*.16+r)*1.6;px1(g,PAP,x,v,1,2);if((x+r)%4==0)px1(g,INK,x,v,1,1)}if(!last){const X=r&1?8:W-9;for(let k=0;k<=37;k++){const v=X+(r&1?-1:1)*Math.sin(k/37*3.14)*6;px1(g,PAP,v,y+k,2,1);if(k%4==0)px1(g,INK,v,y+k,1,1)}}}
  N.forEach((k,i)=>{const[x,y]=at(i);if(K.includes(k))knotDraw(g,i,x,y,PAP,INK);else{disc(g,INK,x,y,8);for(let a=0;a<16;a++)if(a%2)px1(g,PAP,x+Math.cos(a*.3927)*7,y+Math.sin(a*.3927)*7,1,1)}if(i==sel)for(const u of[-1,1])for(const v of[-1,1]){px1(g,PAP,x+u*16-(u>0?3:0),y+v*16,4,1);px1(g,PAP,x+u*16,y+v*16-(v>0?3:0),1,4)}});
  p.textContent=sel<0?tr('Пока ни одного узелка.'):K.includes(N[sel])?tr(U[N[sel]]):tr('Этот узелок ещё не завязан.')};
 c.onclick=e=>{const b=c.getBoundingClientRect(),x=(e.clientX-b.left)/b.width*W,y=(e.clientY-b.top)/b.height*H;let m=22,j=-1;N.forEach((k,i)=>{const[a,o]=at(i),q=Math.hypot(a-x,o-y);if(q<m){m=q;j=i}});if(j>=0&&j!=sel){sel=j;sfx('step',.2);draw()}};draw();d.append(c,p);return d}
{const ic=t=>{const c=canvas(26,26),g=c.getContext('2d');if(t)knotDraw(g,1,13,13,PAP,INK,.95);else for(let x=1;x<25;x++)px1(g,PAP,x,13+Math.sin(x*.5)*5,2,2);return`url(${c.toDataURL()})`};window.kIcons=()=>{for(const i of[0,1])document.documentElement.style.setProperty('--k'+i,ic(i))}}
$('knots').onclick=()=>{if(busy)return;busy=true;$('toast').className='';window.kIcons?.();window.kIcons=null;const g=T.goal(),li=(b,t,ok)=>{const l=document.createElement('li');if(ok)l.className='ok';const s=document.createElement('b');s.textContent=b;l.append(s,t);return l},H=(n,t)=>{const h=document.createElement(n);h.textContent=t;return h};
 const Q=T.quests(),old=[];for(let n=CH-1;n>0;n--)if(Object.keys(UZLY[n]).some(k=>K.includes(k)))old.push(H('h2',tr('Глава '+n)),ropeBox(n));
 $('jw').replaceChildren(ropeBox(CH));$('jq').replaceChildren(...(g?[li(tr('Главное'),tr(g[0]))]:[]),...Q.filter(q=>!q[2]).map(q=>li(tr(q[0]),q[1])),...Q.filter(q=>q[2]).map(q=>li(tr(q[0]),q[1],1)));$('jk').replaceChildren(...old);$('jr').hidden=false;$('jr').scrollTop=0;$('jx').focus({preventScroll:true})};
$('jx').onclick=()=>{$('jr').hidden=true;$('jx').blur();busy=false};
/* ---------- запуск ---------- */
const chrome=v=>{$('goal').hidden=$('deck').hidden=!v},btn=l=>$('cb').replaceChildren(...l.map(([t,f,sure],i)=>{const b=document.createElement('button');b.textContent=tr(t);if(!i)b.className='main';b.onclick=()=>{audio();if(sure&&!b.s){b.s=1;b.textContent=tr('Точно?');return}b.blur();f()};return b}));
let cardF=null;function title(h,p,l){cardF=()=>{$('c1').textContent=tr(h[0]);$('c2').textContent=tr(h[1]);$('c3').textContent=p();btn(l)};cardF();$('card').hidden=false}
const nextChapter=n=>{if(n==7)return location.replace('final.html');const f={...F};delete f.end;f.step=0;put(KEY,{v:3,ch:n,F:f,K,place:'start',x:0,y:0,ts:Date.now()});location.replace('glava'+n+'.html#c')};
const langs=(e)=>e.replaceChildren(...LANGS.map((l,i)=>{const b=document.createElement('button');b.textContent=['Русский','Polski','English'][i];b.lang=l;b.setAttribute('aria-pressed',l==LANG);b.onclick=()=>{setLang(l)};return b}));
addEventListener('lang',()=>{langs($('lg'));langs($('cl2'));$('cl').ariaLabel=tr('Повернуть налево');$('cr').ariaLabel=tr('Повернуть направо');$('cu').ariaLabel=tr('Шаг вперёд');if(IMG.hut){hud();btnAct();if(!$('card').hidden)cardF?.();if(!$('menu').hidden)slots()}});
async function begin(s){if(s&&s.ch!=CH){put(KEY,s);location.replace('glava'+s.ch+'.html#c');return}if(s){F=s.F;K=s.K;if(s.place=='start')window.ENTER();else{place=s.place;me.x=s.x;me.y=s.y;me.d=0}}else window.FRESH();busy=true;vx=vy=0;pet.x=me.x+14;pet.y=me.y+4;$('fade').className='on';await wait(380);hideD();dl=null;$('card').hidden=$('menu').hidden=true;chrome(true);music(PL[place].mus);amb(PL[place].wind);hud();save();$('fade').className='';busy=false;unstick();padHint();if(F.step==0)run(async()=>{if(s?.place=='start'&&CH>1){$('fade').className='on';$('txt').className='ttl';await cut(WAY(),tr(window.TITLE[0])+'. '+tr(window.TITLE[1]));$('txt').className='';hideD();$('fade').className='';await wait(250)}await T.intro()})}
// после конца главы следующую можно начать с заставки и из меню
const NEXT=[,,'Глава 2. Мельница','Глава 3. Красильня','Глава 4. Белый лес','Глава 5. Столица','Глава 6. Снежное поле','Смотреть финал'][CH+1];
const start=()=>{const s=load(),mine=s&&s.ch==CH;title(window.TITLE,()=>tr('Ходить: веди пальцем по карте или жми стрелки. Действие: кнопка справа или пробел.'),[...(mine&&s.F.end&&NEXT?[[NEXT,()=>{const s=load();F=s.F;K=s.K;nextChapter(CH+1)}]]:[]),...(s?[['Продолжить',()=>begin(load())],['Сохранения',()=>openMenu()]]:[]),[s?'Новая игра':'Начать',()=>begin(null),s],...(s?[]:[['Сохранения',()=>openMenu()]])])};
/* меню и ячейки */
let mb=false;function openMenu(){$('nx')?.remove();if(F?.end&&NEXT&&$('card').hidden){const b=document.createElement('button');b.id='nx';b.className='main';b.style.cssText='width:calc(100% - 6px);margin-bottom:10px;text-align:center';b.textContent=tr(NEXT);b.onclick=()=>nextChapter(CH+1);$('so').parentNode.before(b)}mb=busy;busy=true;joyEnd();$('cer').textContent='';$('code').value='';$('code').placeholder=tr('Вставь код сюда');$('ng').textContent=tr('Начать главу заново');$('ng').s=0;sound0();slots();$('menu').hidden=false;$('menu').scrollTop=0}
const inGame=()=>$('card').hidden||!!F.end;
$('mn').onclick=()=>{if(!busy)openMenu()};$('mx').onclick=()=>{$('menu').hidden=true;busy=mb;if(!$('card').hidden)cardF?.()};
function sound0(){$('so').textContent=tr('Звук')+': '+tr(mute?'Выключен':'Включён').toLowerCase()}
$('so').onclick=()=>{mute=!mute;try{localStorage.setItem('krasny-mute',mute?1:0)}catch{}audio();if(master)master.gain.value=mute?0:1;sound0()};
$('ng').onclick=()=>{const b=$('ng');if(!b.s){b.s=1;b.textContent=tr('Точно?');return}begin(CH>1?{v:3,ch:CH,F:(window.KEEP||keep)(F),K:K.filter(k=>Object.keys(UZLY).some(n=>n<CH&&k in UZLY[n])),place:'start',x:0,y:0}:null)};
function desc(s){const o=F;F=s.F;let g='';if(s.ch==CH)try{g=T.goal()?.[0]||''}catch{}F=o;const N=Object.keys(UZLY[s.ch]);const d=s.ts?new Date(s.ts).toLocaleString(LANG,{day:'numeric',month:'short',hour:'2-digit',minute:'2-digit'}):'';return`${[tr('Глава '+s.ch),PL[s.place]?.name&&s.ch==CH?tr(PL[s.place].name):'',`${tr('Узелки').toLowerCase()} ${s.K.filter(k=>N.includes(k)).length}/${N.length}`,d].filter(Boolean).join(', ')}. ${g?tr(g):''}`}
function slots(){const row=(t,k,own)=>{const s=take(k),e=document.createElement('div');e.className='sl';const b=document.createElement('b');b.textContent=t;const m=document.createElement('small');m.textContent=s?desc(s):tr('Пусто');const r=document.createElement('div');r.className='row';
  const B=(t,f,sure)=>{const q=document.createElement('button');q.textContent=tr(t);q.onclick=()=>{if(sure&&!q.s){q.s=1;q.textContent=tr('Точно?');return}f(q)};r.append(q)};
  if(own&&inGame())B(s?'Заменить':'Сохранить',()=>{put(k,pack());slots()},!!s);if(s)B('Загрузить',()=>{audio();begin(take(k))});if(own&&s)B('Удалить',()=>{try{localStorage.removeItem(k)}catch{}slots()},true);e.append(b,m,r);return e};
 $('sls').replaceChildren(row(tr('Автосохранение'),KEY,false),...[1,2,3].map(i=>row(tr('Ячейка')+' '+i,'krasny-s'+i,true)));$('cpy').disabled=!inGame()&&!load();$('cpy').hidden=$('cpy').disabled}
$('cpy').onclick=async()=>{const o=inGame()?pack():load(),t='KR'+btoa(unescape(encodeURIComponent(JSON.stringify(o)))),c=$('code');c.value=t;try{await navigator.clipboard.writeText(t);$('cer').textContent=tr('Скопировано')}catch{c.focus();c.select();$('cer').textContent=''}};
$('cgo').onclick=()=>{let s=null;try{s=clean(JSON.parse(decodeURIComponent(escape(atob($('code').value.trim().replace(/\s+/g,'').replace(/^KR/,''))))))}catch{}if(!s){$('cer').textContent=tr('Код не подходит. Проверь, что он вставлен целиком.');return}audio();begin(s)};
addEventListener('pointerdown',()=>{if(AC?.state=='suspended')AC.resume();else if(!AC&&$('card').hidden){audio();mus.k='';if(IMG.hut)music(PL[place].mus)}},true);
addEventListener('resize',()=>{size();if(IMG.hut)hud()});
let last=0,pf=0;function loop(n){requestAnimationFrame(loop);const dt=Math.min(.05,(n-last)/1000);last=n;if(document.hidden||!IMG.hut)return;talk(n);if(PZ){clock+=dt;PZ.draw?.(dt)}else if(ce){clock+=dt;if(!$('cel').hidden&&($('dlg').hidden||$('dlg').className!='cut'))cdraw()}else if($('card').hidden&&$('menu').hidden){update(dt);if($('dlg').hidden||!pWho)render()}
 if(pWho){pT+=dt;const f=Math.floor(pT*7)%PF[pWho].length;$('pc').getContext('2d').drawImage(PF[pWho][still?0:window.ONCE?.[pWho]?Math.min(PF[pWho].length-1,Math.floor(pT*window.ONCE[pWho])):f],0,0)}}
