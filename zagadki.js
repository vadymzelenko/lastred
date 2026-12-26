// ===== ЗАГАДКИ =====
// puzzle('имя') открывает загадку и возвращает true, если она решена или пропущена.
// t: название, p: что делать, h: две подсказки, w,h2: размер поля, hi: рисовать мелко (для букв).
let PZ=null;
const zLoad=()=>{try{return JSON.parse(localStorage.getItem('krasny-z'))||{}}catch{return{}}},zSave=(k,v)=>{try{const o=zLoad();if(v)o[k]=v;else delete o[k];localStorage.setItem('krasny-z',JSON.stringify(o))}catch{}};
const px1=(g,c,x,y,w=1,h=1)=>{g.fillStyle=c;g.fillRect(Math.round(x),Math.round(y),w,h)};
const disc=(g,c,x,y,r,v=1)=>{g.fillStyle=c;const R=Math.ceil(r);x=Math.round(x);y=Math.round(y);for(let j=-R;j<=R;j++)for(let i=-R;i<=R;i++)if(i*i+j*j<=r*r+.5&&(v>=1||ditherDot(x+i,y+j,v)))g.fillRect(x+i,y+j,1,1)};
const line=(g,c,x0,y0,x1,y1,w=1)=>{g.fillStyle=c;const n=Math.ceil(Math.max(Math.abs(x1-x0),Math.abs(y1-y0),1)),o=w>>1;for(let i=0;i<=n;i++)g.fillRect(Math.round(x0+(x1-x0)*i/n)-o,Math.round(y0+(y1-y0)*i/n)-o,w,w)};
const frame=(g,x,y,w,h,c=PAP)=>{px1(g,c,x,y,w,1);px1(g,c,x,y+h-1,w,1);px1(g,c,x,y,1,h);px1(g,c,x+w-1,y,1,h)};
const dith=(g,c,x,y,w,h,f)=>{g.fillStyle=c;for(let j=y;j<y+h;j++)for(let i=x;i<x+w;i++)if(ditherDot(i,j,typeof f=='function'?f(i-x,j-y):f))g.fillRect(i,j,1,1)};
async function puzzle(id){
 const Z=ZG[id],c=$('pzc'),g=c.getContext('2d'),W=Z.w,H=Z.h2;hideD();
 let S=zLoad()[id];try{if(!S||Z.ok&&!Z.ok(S))S=Z.init()}catch{S=Z.init()}
 let nh=0,win,over=false;const t0=performance.now();
 const msg=t=>$('pzp').textContent=tr(t),B=(t,f,m)=>{const b=document.createElement('button');b.textContent=tr(t);if(m)b.className='main';b.onclick=()=>f(b);return b};
 const api={S,g,msg,W,H,t:0,save(){zSave(id,S)},redraw(){dirty=1},win(){if(over)return;over=true;zSave(id,null);sfx('chime',.4);dirty=1;setTimeout(()=>win(true),Z.pause||900)}};let dirty=1;
 const res=await new Promise(r=>{win=r;
  const fit=()=>{const d=devicePixelRatio||1,P=innerWidth<innerHeight*.8,aw=P?innerWidth-14:innerWidth*.62-30,ah=P?innerHeight-280:innerHeight-28,s=Math.min(aw/W,ah/H);if(Z.hi){const k=s*d;c.width=Math.round(W*k);c.height=Math.round(H*k);c.style.width=c.width/d+'px';c.style.height=c.height/d+'px';api.k=k}else{const q=Math.max(1,Math.floor(s*d));c.width=W;c.height=H;c.style.width=W*q/d+'px';c.style.height=H*q/d+'px';api.k=1}dirty=1};
  const skip=B('Пропустить',b=>{if(!b.s){b.s=1;b.textContent=tr('Точно?');return}zSave(id,null);r(true)});skip.hidden=true;
  $('pzt').textContent=tr(Z.t);msg(Z.p);$('pzb').replaceChildren(B('Отойти',()=>{api.save();r(false)}),...(Z.btn?.(api)||[]).map(([t,f])=>B(t,f)),B('Подсказка',()=>{msg(Z.h[Math.min(nh,1)]);if(++nh>1)skip.hidden=false}),skip);
  const at=e=>{const b=c.getBoundingClientRect();return[(e.clientX-b.left)/b.width*W,(e.clientY-b.top)/b.height*H]};
  c.onpointerdown=e=>{if(over)return;e.preventDefault();c.setPointerCapture(e.pointerId);audio();Z.down?.(api,...at(e));dirty=1};c.onpointermove=e=>{if(!over&&c.hasPointerCapture(e.pointerId)){Z.move?.(api,...at(e));dirty=1}};c.onpointerup=c.onpointercancel=e=>{if(over)return;Z.up?.(api,...at(e));api.save();dirty=1};
  $('toast').className='';$('pz').hidden=false;fit();addEventListener('resize',fit);api.off=()=>removeEventListener('resize',fit);
  PZ={id,api,fit,key(e){if(e.code=='Escape'){api.save();r(false)}else if(!over){Z.key?.(api,e.code);dirty=1}},draw(dt){api.t+=dt;if(performance.now()-t0>180000)skip.hidden=false;if(!dirty&&!Z.live)return;dirty=0;g.setTransform(api.k,0,0,api.k,0,0);g.fillStyle=INK;g.fillRect(0,0,W,H);Z.draw(api,g,dt)}};
 });
 api.off();PZ=null;$('pz').hidden=true;c.onpointerdown=c.onpointermove=c.onpointerup=null;return res}
/* ---- общие картинки ---- */
const X=(a,b,c,d)=>{const o=(p,q,r)=>Math.sign((q[0]-p[0])*(r[1]-p[1])-(q[1]-p[1])*(r[0]-p[0]));return o(a,b,c)!=o(a,b,d)&&o(c,d,a)!=o(c,d,b)};
const KE=[[0,1],[1,2],[2,3],[3,0],[4,5],[5,6],[6,7],[7,4],[0,4],[1,5],[2,6],[3,7]];
const JAR={luk(g,x,y,c){disc(g,c,x,y+1,3);px1(g,c,x,y-4,1,3);px1(g,c,x-1,y-5);px1(g,c,x+1,y-5)},vaida(g,x,y,c){for(let i=0;i<7;i++){px1(g,c,x-3+i,y+3-i);px1(g,c,x-3+i,y+2-i,2,2)}px1(g,c,x-4,y+4)},marena(g,x,y,c){line(g,c,x,y-5,x,y+2);line(g,c,x,y,x-3,y+4);line(g,c,x,y,x+3,y+4);line(g,c,x,y+2,x,y+5)}};
const SM=['Пахнет луковой шелухой и солнцем.','Пахнет рекой, в которой ещё купались.','Пахнет скошенной травой.','Пахнет спелой сливой.','Пахнет дымом осенних костров.','Пахнет глиной и тёплым кирпичом.'];
const GR={S:9,M:13,L:18},GP=[[48,71],[76,85],[91,63],[56,83],[87,76.5]],GD=[26,96,20],GG=[112,60,12];
const cog=(g,x,y,r,a,o={})=>{const n=Math.round(r*.85),R=Math.ceil(r+2);for(let j=-R;j<=R;j++)for(let i=-R;i<=R;i++){const l=Math.hypot(i,j),t=Math.atan2(j,i)-a,k=Math.cos(t*n),rr=r-1+(k>0?2:-.6);let c=null;if(l<rr){c=PAP;if(l<rr-2&&l>r*.45&&!(Math.abs(Math.sin(t*2))<.28))c=INK;if(l<2)c=INK;if(l<r*.45&&l>=2&&i+j>r*.2&&(i+j)&1)c=INK}else if(l<rr+1)c=INK;if(c)px1(g,c,Math.round(x)+i,Math.round(y)+j)}if(o.t)disc(g,INK,x,y,1)};
const SK=['      E',' # ##  ','     # ','#$ $$$#',' ##   #','   # $ ','@#  $  '];
const RY=['сапог','ложка','пуговица'];
window.ZG={
/* ---------- глава 1 ---------- */
uzly:{t:'Узлы',p:'Двигай узлы, пока верёвки не перестанут пересекаться',h:['Начни с узла, у которого все верёвки перекручены. Уведи его на край.','Четыре узла поставь квадратом снаружи, остальные четыре внутри.'],w:140,h2:140,
 init:()=>{const o=[0,5,2,7,1,4,3,6],s=[];o.forEach((n,i)=>s[n]=[70+54*Math.cos(i*.785+.4),70+54*Math.sin(i*.785+.4)]);return{n:s}},ok:s=>s.n?.length==8,
 bad:s=>{const b=new Set;KE.forEach((a,i)=>KE.forEach((c,j)=>{if(j>i&&!a.some(q=>c.includes(q))&&X(s.n[a[0]],s.n[a[1]],s.n[c[0]],s.n[c[1]])){b.add(i);b.add(j)}}));return b},
 down(A,x,y){let m=15;A.h=-1;A.S.n.forEach((p,i)=>{const d=Math.hypot(p[0]-x,p[1]-y);if(d<m){m=d;A.h=i}})},move(A,x,y){if(A.h>=0)A.S.n[A.h]=[cl(x,7,133),cl(y,7,133)]},up(A){if(A.h>=0)sfx('step',.15);A.h=-1;const n=this.bad(A.S).size;if(!n)A.win();else A.msg(n<5?'Почти. Остался последний перекрут.':'Светлые верёвки уже свободны')},
 draw(A,g){frame(g,0,0,140,140);const b=this.bad(A.S);KE.forEach((e,i)=>{const[p,q]=[A.S.n[e[0]],A.S.n[e[1]]],n=Math.ceil(Math.hypot(p[0]-q[0],p[1]-q[1]));for(let k=0;k<=n;k++){const x=p[0]+(q[0]-p[0])*k/n,y=p[1]+(q[1]-p[1])*k/n;px1(g,INK,x-2,y-2,5,5)}for(let k=0;k<=n;k++){const x=Math.round(p[0]+(q[0]-p[0])*k/n),y=Math.round(p[1]+(q[1]-p[1])*k/n);if(b.has(i)){if(k%4<2)px1(g,PAP,x,y,1,1)}else{px1(g,PAP,x-1,y-1,3,3);if(k%5==0)px1(g,INK,x-1,y,2,1)}}});
  A.S.n.forEach((p,i)=>{disc(g,INK,p[0],p[1],A.h==i?9:7);disc(g,PAP,p[0],p[1],A.h==i?7:5);line(g,INK,p[0]-3,p[1]+1,p[0]+2,p[1]-3);line(g,INK,p[0]-1,p[1]+3,p[0]+3,p[1]-1)})}},
zapahi:{t:'Запахи',p:'Коснись бочки, чтобы понюхать. Поставь каждую банку на её бочку.',h:['Лук помнят по шелухе, вайда растёт у реки, а марена это корень, она лежит в земле.','Лук на первую бочку, вайду на вторую, марену на последнюю.'],w:150,h2:150,
 bx:i=>[27+(i%3)*48,34+(i/3|0)*46],home:i=>[36+i*39,133],
 init:()=>({p:[-1,-1,-1]}),ok:s=>s.p?.length==3,
 jar(A,x,y){return[0,1,2].findIndex(i=>{const q=A.S.p[i]<0?this.home(i):[this.bx(A.S.p[i])[0],this.bx(A.S.p[i])[1]-20];return Math.abs(q[0]-x)<11&&Math.abs(q[1]-y)<12})},
 down(A,x,y){const j=this.jar(A,x,y);A.x=x;A.y=y;A.mv=0;if(j>=0){A.d=j;A.sel=j;A.msg(['Лук. Из шелухи варят отвар.','Вайда. Трава с горьким листом.','Марена. Сухой корень.'][j])}else A.d=-1},
 move(A,x,y){if(Math.hypot(x-A.x,y-A.y)>5)A.mv=1;if(A.d>=0&&A.mv){A.mx=x;A.my=y}},
 up(A,x,y){const b=[0,1,2,3,4,5].find(i=>{const q=this.bx(i);return Math.abs(q[0]-x)<21&&y>q[1]-30&&y<q[1]+22}),drag=A.d>=0&&A.mv;A.mx=null;
  if(drag||b!=null&&A.d<0&&A.sel>=0&&A.S.p[A.sel]!=b){const j=A.sel;if(b==null)A.S.p[j]=-1;else{const o=A.S.p.indexOf(b);if(o>=0)A.S.p[o]=A.S.p[j];A.S.p[j]=b;sfx('drop',.2);A.msg(SM[b])}A.sel=-1}
  else if(b!=null&&A.d<0)A.msg(SM[b]);A.d=-1;
  if(A.S.p+''=='0,1,5')A.win();else if(A.S.p.every(v=>v>=0))A.msg('Доска не двигается. Какая-то банка не у себя дома.')},
 live:1,draw(A,g){for(let i=0;i<6;i++){const[x,y]=this.bx(i);for(let j=-16;j<=16;j++){const r=16+3*Math.cos(j/16*1.4);for(let k=-r;k<=r;k++){const e=k/r;let c=ditherDot(x+k|0,y+j,.85-.75*ss(-.2,1,e))?PAP:INK;if(Math.abs(Math.sin(Math.asin(cl(e,-1,1))*5))<.18)c=INK;if(Math.abs(j-9)<2||Math.abs(j+9)<1.5)c=INK;if(Math.abs(e)>.95)c=PAP;px1(g,c,x+k,y+j)}}for(let j=-5;j<=5;j++)for(let k=-17;k<=17;k++){const q=Math.hypot(k/17,j/5);if(q<=1)px1(g,q>.78?PAP:INK,x+k,y-17+j)}
   if(!still)for(let k=0;k<7;k++){const h=((A.t*7+k*4+i*3)%24);if(A.S.p.indexOf(i)<0)px1(g,h%2<1?PAP:INK,x+Math.sin(h*.3+i+k)*6,y-20-h*.5)}}
  px1(g,PAP,8,143,134,2);px1(g,PAP,14,145,2,5);px1(g,PAP,134,145,2,5);
  [0,1,2].forEach(i=>{let q=A.S.p[i]<0?this.home(i):[this.bx(A.S.p[i])[0],this.bx(A.S.p[i])[1]-20];if(A.d==i&&A.mx!=null)q=[A.mx,A.my-6];const[x,y]=q.map(Math.round);px1(g,INK,x-9,y-10,19,21);px1(g,PAP,x-7,y-8,15,17);px1(g,INK,x-6,y-4,13,1);if(A.sel==i)frame(g,x-10,y-11,21,23);Object.values(JAR)[i](g,x,y+3,INK)})}},
ryba:{t:'Рыбалка',p:'Коснись, чтобы забросить. Тяни, когда поплавок нырнёт.',h:['Не спеши. Сначала поплавок дрожит, а потом уходит вниз.','Жди всплеска пыли и сразу касайся экрана.'],w:150,h2:130,live:1,
 init:()=>({n:0}),ok:s=>s.n>=0&&s.n<3,
 down(A){if(!A.st){A.st='w';A.q=A.t+1.6+Math.random()*2.6;A.msg('Ждём. Рыба тоже ждёт.');sfx('drop',.2)}else if(A.st=='b'){A.st='c';A.q=A.t+1.5;A.S.n++;sfx('chime',.25);A.msg(['Сапог. Левый. Хозяин, видно, ушёл на правом.','Ложка. С зазубриной, чтобы не путали.','Пуговица с гербом. Герб почти стёрся.'][A.S.n-1])}else if(A.st=='w'){A.st=null;A.msg('Рано. Пыль осела, и всё.')}},
 key(A,c){if(c=='Space'||c=='Enter')this.down(A)},
 draw(A,g){if(A.st=='w'&&A.t>A.q){A.st='b';A.q=A.t+1.5;sfx('step',.5)}else if(A.st=='b'&&A.t>A.q){A.st=null;A.msg('Сорвалось. Забрось ещё раз.')}else if(A.st=='c'&&A.t>A.q){A.st=null;if(A.S.n>2)return A.win()}
  dith(g,PAP,0,0,150,46,(x,y)=>.9-.5*ss(20,46,y));for(let x=0;x<150;x+=1){const h=6*Math.abs(Math.sin(x*.09))+3*h2(x>>2,1);px1(g,INK,x,46-h,1,h)}
  px1(g,PAP,0,46,150,84);for(let k=0;k<400;k++){const a=k/400*6.283,r=1+.04*Math.sin(a*7)+.02*Math.sin(a*13);px1(g,INK,Math.round(82+Math.cos(a)*62*r),Math.round(88+Math.sin(a)*31*r),2,2)}for(let i=0;i<22;i++){const a=h2(i,1)*6.283,q=Math.sqrt(h2(i,2))*.84,x=82+Math.cos(a)*58*q,y=88+Math.sin(a)*27*q;line(g,INK,x,y,x+6*(h2(i,3)-.3),y+5*h2(i,4));line(g,INK,x,y,x-5,y+2)}
  const b=A.st=='b',dy=A.st=='w'?Math.sin(A.t*3)*1+(A.t>A.q-.7?Math.sin(A.t*30):0):b?9:0,fx=84,fy=78;
  line(g,INK,0,122,40,30,3);line(g,PAP,0,122,40,30);
  if(A.st=='c'){const k=ss(1.5,.8,A.q-A.t),x=fx-30*k,y=fy-34*k;line(g,INK,40,30,x,y-8);this.item(g,A.S.n-1,x,y)}
  else if(A.st){for(let i=0;i<=20;i++){const t=i/20;px1(g,INK,40+(fx-40)*t,30+(fy+dy-7-30)*t+18*t*(1-t),1,2)}disc(g,INK,fx,fy+dy,5);disc(g,PAP,fx,fy+dy,3.5);px1(g,INK,fx-3,fy+dy,8,2);px1(g,INK,fx,fy+dy-8,1,4);if(b)for(let i=0;i<16;i++){const a=i*.4,r=8+(A.t*30+i*5)%12;px1(g,INK,fx+Math.cos(a)*r,fy+4-Math.abs(Math.sin(a))*r*.7,2,2)}
   px1(g,INK,fx-7,fy+6,15,1);if(b)px1(g,INK,fx-10,fy+9,21,1)}
  for(let i=0;i<A.S.n-(A.st=='c'?1:0);i++)this.item(g,i,20+i*26,112)},
 item(g,i,x,y){x=Math.round(x);y=Math.round(y);const P=[['#######.....','#11111#.....','#11111#.....','#11111#.....','#11111####..','#1111111111#','#1111111111#','############'],['.####.......','#1111#......','#1111#......','#1111#......','.####.......','..##........','...##.......','....###.....','.....####...','.......###..'],['..######..','.#111111#.','#11#11#11#','#1#1111#1#','#11#11#11#','.#111111#.','..######..']][i];P.forEach((r,j)=>[...r].forEach((c,k)=>{if(c!='.')px1(g,c=='1'?PAP:INK,x-6+k,y-4+j)}))}},
/* ---------- глава 2 ---------- */
shest:{t:'Шестерёнки',p:'Поставь три шестерёнки на колышки и пусти ход',h:['Соседние шестерёнки крутятся в разные стороны. От их числа зависит, куда поедет решётка.','Нужны все три. Средняя встаёт первой у большого колеса, маленькая последней, у решётки.'],w:140,h2:140,live:1,pause:1700,
 init:()=>({p:{S:-1,M:-1,L:-1}}),ok:s=>['S','M','L'].every(k=>s.p?.[k]>=-1),home:{S:[22,18],M:[52,18],L:[90,20]},
 pos(A,k){return A.S.p[k]<0?this.home[k]:GP[A.S.p[k]]},
 sim(A){const C=[[GD[0],GD[1],GD[2],'D'],...['L','M','S'].filter(k=>A.S.p[k]>=0).map(k=>[...GP[A.S.p[k]],GR[k],k]),[...GG,'G']],dir={D:1};let jam=false;const q=[C[0]];while(q.length){const a=q.pop();for(const b of C){if(a==b)continue;const d=Math.hypot(a[0]-b[0],a[1]-b[1]),t=a[2]+b[2];if(d<t-2.6)jam=true;else if(d<=t+2){if(dir[b[3]]==null){dir[b[3]]=-dir[a[3]];q.push(b)}else if(dir[b[3]]==dir[a[3]])jam=true}}}return{dir,jam}},
 down(A,x,y){A.h=['S','M','L'].find(k=>{const p=this.pos(A,k);return Math.hypot(p[0]-x,p[1]-y)<Math.max(10,GR[k]+1)});A.x=x;A.y=y},move(A,x,y){A.x=x;A.y=y},
 up(A,x,y){if(!A.h)return;const k=A.h;A.h=null;let m=15,b=-1;GP.forEach((p,i)=>{const d=Math.hypot(p[0]-x,p[1]-y);if(d<m&&!Object.entries(A.S.p).some(([q,v])=>q!=k&&v==i)){m=d;b=i}});A.S.p[k]=b;sfx(b<0?'step':'gear',.4);const s=this.sim(A);A.msg(s.jam?'Заклинило. Каким-то двум тесно.':s.dir.G==1?'Решётка пошла вверх':s.dir.G?'Решётка едет вниз. Ход есть, только не в ту сторону.':'Пока до решётки ход не доходит');if(!s.jam&&s.dir.G==1)A.win()},
 draw(A,g,dt){const s=this.sim(A);A.a=(A.a||0)+(s.jam?0:dt*1.1);A.y0=cl((A.y0??.5)+(s.jam||!s.dir.G?0:s.dir.G*dt*.4),0,1);frame(g,0,0,140,140);px1(g,PAP,6,38,128,1);
  // решётка
  const gy=74+Math.round((1-A.y0)*22);px1(g,PAP,110,72,1,50);px1(g,PAP,136,60,1,62);for(let i=0;i<4;i++)px1(g,PAP,114+i*6,gy,2,34);for(let i=0;i<4;i++)px1(g,PAP,112,gy+4+i*9,24,2);px1(g,INK,108,122,30,20);px1(g,PAP,106,122,32,2);dith(g,PAP,106,124,32,14,.25);
  GP.forEach((p,i)=>{disc(g,PAP,...p,3);disc(g,INK,...p,1)});
  const D=[['D',GD]].concat(['L','M','S'].map(k=>[k,[...(A.h==k?[A.x,A.y-4]:this.pos(A,k)),GR[k]]]),[['G',GG]]);for(const[k,[x,y,r]]of D){const on=A.h!=k&&s.dir[k];cog(g,x,y,r,(on?s.dir[k]:0)*A.a*20/r+(k=='M'?.1:0))}}},
pyat:{t:'Письмо',p:'Сдвигай куски, пока письмо не сложится',h:['Сначала собери верхний ряд, потом не трогай его.','Пустое место в целом письме справа внизу. Собирай так, чтобы оно туда пришло.'],w:300,h2:300,hi:1,pause:2600,
 init:()=>{const a=[0,1,2,3,4,5,6,7,8];let z=8,l=-1,q=7;for(let i=0;i<46;i++){const x=z%3,y=z/3|0,m=[];if(x)m.push(z-1);if(x<2)m.push(z+1);if(y)m.push(z-3);if(y<2)m.push(z+3);const o=m.filter(v=>v!=l);q=(q*31+17)%101;const n=o[q%o.length];a[z]=a[n];a[n]=8;l=z;z=n}return{a}},ok:s=>s.a?.length==9,
 go(A,i){const z=A.S.a.indexOf(8);if(i<0||i>8||Math.abs(i%3-z%3)+Math.abs((i/3|0)-(z/3|0))!=1)return;A.S.a[z]=A.S.a[i];A.S.a[i]=8;A.an={i:z,f:i,t:A.t};sfx('paper',.35);if(A.S.a.every((v,k)=>v==k)){A.done=1;A.win()}},
 down(A,x,y){this.go(A,(y/100|0)*3+(x/100|0))},key(A,c){const z=A.S.a.indexOf(8),m={ArrowLeft:z%3<2?z+1:-1,ArrowRight:z%3?z-1:-1,ArrowUp:z+3,ArrowDown:z-3}[c];if(m!=null)this.go(A,m)},live:1,
 sheet(A){if(A.sh&&A.shk==A.k+LANG)return A.sh;const c=canvas(Math.round(300*A.k),Math.round(300*A.k)),g=c.getContext('2d');g.scale(A.k,A.k);g.fillStyle=PAP;g.fillRect(0,0,300,300);g.fillStyle='#e6e4df';g.fillStyle=INK;for(let i=0;i<40;i++)g.fillRect(h2(i,1)*300|0,h2(i,2)*300|0,2,2);
  let s=36;const t=tr('…ман, тесто подошло, а тебя всё нет. Дверь я крашу каждый день, чтобы ты её узнал. Возвращайся быстро. М.'),wrap=()=>{g.font=`500 ${s}px Alegreya,serif`;const L=[''];for(const w of t.split(' ')){const n=(L.at(-1)+' '+w).trim();if(g.measureText(n).width>256)L.push(w);else L[L.length-1]=n}return L};let L=wrap();while(L.length*s*1.22>270){s--;L=wrap()}L.forEach((l,i)=>g.fillText(l,22+(i?0:14),44+i*s*1.22));
  g.fillStyle=INK;for(let y=0;y<34;y+=4)g.fillRect(0,y,Math.max(0,38-y*1.1+6*h2(y,3)),4);A.sh=c;A.shk=A.k+LANG;return c},
 draw(A,g){const s=this.sheet(A),k=A.k,z=A.S.a.indexOf(8);if(A.done){g.drawImage(s,0,0,300,300);return}g.fillStyle=INK;g.fillRect(0,0,300,300);g.strokeStyle='#6a6660';g.lineWidth=2;g.strokeRect(1,1,298,298);A.S.a.forEach((v,i)=>{if(v==8)return;let x=i%3*100,y=(i/3|0)*100;if(A.an?.i==i){const p=cl((A.t-A.an.t)/.14,0,1);x+=(A.an.f%3-i%3)*100*(1-p);y+=((A.an.f/3|0)-(i/3|0))*100*(1-p)}g.drawImage(s,v%3*100*k,(v/3|0)*100*k,100*k,100*k,x+2,y+2,96,96);g.fillStyle=INK;for(let q=0;q<96;q+=6){g.fillRect(x+2+q,y+2,6,h2(q,v)*4);g.fillRect(x+2+q,y+98-h2(q,v+9)*4,6,5);g.fillRect(x+2,y+2+q,h2(q,v+18)*4,6);g.fillRect(x+98-h2(q,v+27)*4,y+2+q,5,6)}})}},
imya:{t:'Имя',p:'Сложи имя из двух обрывков',h:['Письмо Марты начинается не с начала. На кружке стоит первая буква.','На кружке «Р», в письме «…ман».'],w:300,h2:260,hi:1,
 parts:()=>LANG=='ru'?['НОР','МАН','МА','РО']:['NOR','MAN','MA','RO'],
 init:()=>({s:[-1,-1]}),ok:s=>s.s?.length==2,home:i=>[20+(i%2)*140,130+(i/2|0)*66],slot:i=>[20+i*132,28],
 btn:A=>[['Забрать имя',()=>{const v=A.S.s.join();if(v=='3,1'){F.name=1;A.win()}else if(v=='0,2'){F.name=2;A.win()}else A.msg(A.S.s.includes(-1)?'Имя ещё не полное.':'Так людей не зовут. Хотя кто теперь проверит.')}]],
 down(A,x,y){for(let i=0;i<2;i++){const[a,b]=this.slot(i);if(A.S.s[i]>=0&&x>a&&x<a+128&&y>b&&y<b+64){A.S.s[i]=-1;sfx('paper',.3);return}}for(let i=0;i<4;i++){const[a,b]=this.home(i);if(!A.S.s.includes(i)&&x>a&&x<a+128&&y>b&&y<b+58){const k=A.S.s.indexOf(-1);if(k>=0){A.S.s[k]=i;sfx('paper',.3)}const w=A.S.s.map(q=>this.parts()[q]||'…').join('');A.msg(w[0]+w.slice(1).toLowerCase());return}}},
 tag(g,x,y,t){g.fillStyle=PAP;g.fillRect(x,y,124,54);g.fillStyle=INK;for(let q=0;q<124;q+=6){g.fillRect(x+q,y,6,h2(q,t.length)*6);g.fillRect(x+q,y+54-h2(q,7)*6,6,7)}g.font='400 36px "Ruslan Display",Alegreya,serif';g.textAlign='center';g.fillText(t,x+62,y+40);g.textAlign='left'},
 draw(A,g){g.strokeStyle=PAP;g.lineWidth=3;for(let i=0;i<2;i++){const[a,b]=this.slot(i);if(A.S.s[i]<0){g.setLineDash([8,8]);g.strokeRect(a+2,b+2,120,50);g.setLineDash([])}else this.tag(g,a,b,this.parts()[A.S.s[i]])}g.fillStyle=PAP;g.fillRect(16,104,268,3);for(let i=0;i<4;i++)if(!A.S.s.includes(i))this.tag(g,...this.home(i),this.parts()[i])}},
meshki:{t:'Мешки',p:'Дойди до стойла. Мешки можно толкать, а тянуть нельзя.',h:['Иди понизу вправо и сдвинь нижний мешок к стене.','Потом поднимись и толкни вверх левый из трёх мешков в среднем ряду.'],w:147,h2:147,live:1,
 init:()=>{const b=[];let p;SK.forEach((r,y)=>[...r].forEach((c,x)=>{if(c=='$')b.push([x,y]);if(c=='@')p=[x,y]}));return{p,b,u:[]}},ok:s=>s.b?.length==6&&s.p?.length==2&&Array.isArray(s.u),
 btn:A=>[['Шаг назад',()=>{const o=A.S.u.pop();if(o){A.S.p=o[0];A.S.b=o[1]}A.redraw()}]],
 go(A,dx,dy){const[x,y]=A.S.p,a=x+dx,b=y+dy,w=(x,y)=>x<0||y<0||x>6||y>6||SK[y][x]=='#';if(w(a,b))return;const i=A.S.b.findIndex(q=>q[0]==a&&q[1]==b),o=[A.S.p,A.S.b.map(q=>[...q])];if(i>=0){const c=a+dx,d=b+dy;if(w(c,d)||SK[d][c]=='E'||A.S.b.some(q=>q[0]==c&&q[1]==d)){A.msg('Мешок упёрся');return}A.S.b[i]=[c,d];sfx('sack',.4)}else sfx('step',.25);A.S.u.push(o);if(A.S.u.length>60)A.S.u.shift();A.dir=dx<0?2:dx>0?3:dy<0?1:0;A.S.p=[a,b];A.save();if(SK[b][a]=='E')A.win()},
 down(A,x,y){A.x=x;A.y=y},up(A,x,y){let dx=x-A.x,dy=y-A.y;if(Math.hypot(dx,dy)<9){dx=x-(A.S.p[0]*21+10);dy=y-(A.S.p[1]*21+10)}if(Math.hypot(dx,dy)<8)return;Math.abs(dx)>Math.abs(dy)?this.go(A,Math.sign(dx),0):this.go(A,0,Math.sign(dy))},
 key(A,c){const m={ArrowLeft:[-1,0],ArrowRight:[1,0],ArrowUp:[0,-1],ArrowDown:[0,1]}[c];if(m)this.go(A,...m)},
 draw(A,g){g.fillStyle=PAP;g.fillRect(0,0,147,147);for(let y=0;y<7;y++)for(let x=0;x<7;x++){const X=x*21,Y=y*21,c=SK[y][x];if((x+y)&1)dith(g,INK,X,Y,21,21,.07);if(c=='#'){px1(g,INK,X,Y,21,21);dith(g,PAP,X+1,Y+1,19,14,(i,j)=>(j%7==0||(i+(j/7|0)*5)%10==0)?0:.75);dith(g,PAP,X+1,Y+15,19,5,.2)}if(c=='E'){px1(g,INK,X+2,Y,17,21);frame(g,X+4,Y+2,13,19);px1(g,PAP,X+4,Y+9,13,2);const k=Math.sin(A.t*4)>0?1:0;disc(g,PAP,X+10,Y+15-k,2)}}
  for(const[x,y]of A.S.b){const X=x*21+10,Y=y*21+11;disc(g,INK,X,Y,9.5);disc(g,PAP,X,Y,8);dith(g,INK,X-1,Y-2,9,10,(i,j)=>Math.hypot(i-1,j-2)<8.5?.35*ss(0,9,i+j*.4):0);px1(g,INK,X-4,Y-9,9,3);px1(g,PAP,X-3,Y-11,7,2);px1(g,INK,X-3,Y-3,6,1)}
  spr(g,'knight_'+(A.dir??3)+'_0',A.S.p[0]*21+10,A.S.p[1]*21+19)}},
sito:{t:'Сито',p:'Води пальцем по ситу: мука уйдёт, буквы останутся',h:['Буквы тяжелее муки. Просей всё сито до краёв.','Закрашивай широкими движениями слева направо.'],w:150,h2:120,live:1,pause:2600,
 init:()=>({c:[]}),ok:s=>Array.isArray(s.c),
 mask(){const c=canvas(150,120),g=c.getContext('2d',{willReadFrequently:true}),w=tr('Отец, я иду домой').split(' ');g.fillStyle='#fff';let s=30,L;do{g.font=`400 ${s}px "Ruslan Display",Alegreya,serif`;L=[''];for(const q of w){const n=(L.at(-1)+' '+q).trim();if(g.measureText(n).width>118)L.push(q);else L[L.length-1]=n}s--}while(L.length*s*1.1>72||L.some(l=>g.measureText(l).width>120));g.textAlign='center';L.forEach((l,i)=>g.fillText(l,75,62+(i-(L.length-1)/2)*(s+2)*1.1+s*.3));const D=g.getImageData(0,0,150,120).data;return Uint8Array.from({length:18000},(_,i)=>D[i*4+3]>110?1:0)},
 at(A,x,y){const k=(Math.round(x)>>2)+(Math.round(y)>>2)*38;for(let j=-2;j<3;j++)for(let i=-2;i<3;i++){const q=k+i+j*38;if(Math.hypot(i,j)<2.6&&q>=0&&q<1140)A.cl.add(q)}A.S.c=[...A.cl]},
 down(A,x,y){A.x=x;A.y=y;this.move(A,x,y)},move(A,x,y){A.cl??=new Set(A.S.c);const n=Math.ceil(Math.hypot(x-A.x,y-A.y)/4)+1;for(let i=0;i<=n;i++)this.at(A,A.x+(x-A.x)*i/n,A.y+(y-A.y)*i/n);A.x=x;A.y=y;if(!A.sn||A.t-A.sn>.25){A.sn=A.t;sfx('sift',.25)}let t=0,d=0;for(let j=5;j<26;j++)for(let i=4;i<34;i++)if(Math.hypot((i-18.7)/15,(j-15)/10.4)<1){t++;if(A.cl.has(i+j*38))d++}if(d>t*.93&&!A.fin){A.fin=1;A.win()}},
 draw(A,g){A.cl??=new Set(A.S.c);if(A.ml!=LANG){A.m=this.mask();A.ml=LANG}for(let y=0;y<120;y++)for(let x=0;x<150;x++){const e=Math.hypot((x-75)/70,(y-60)/52);if(e>1.02)continue;let c;if(e>.93)c=e>.99||e<.95?PAP:INK;else if(A.m[y*150+x])c=INK==0?0:A.fin||A.cl.has((x>>2)+(y>>2)*38)?PAP:null;if(c===undefined||c===null){const o=A.fin||A.cl.has((x>>2)+(y>>2)*38);c=o?INK:PAP}if(c==PAP)px1(g,PAP,x,y)}
  if(A.x!=null&&!A.fin)for(let i=0;i<14;i++){const t=(A.t*2+i*.37)%1;px1(g,PAP,cl(A.x+(h2(i,2)-.5)*22,2,148),104+t*16)}}}
};
