// ===== ЗАГАДКИ ГЛАВЫ 5 =====
// Устроены так же, как в zagadki.js.
/* рисунки вывесок: хлеб, сапог, рыба, ключ, ножницы, дом */
const vyv=(g,k,x,y,c,s=1)=>{const L=(a,b,d,e,w=1)=>line(g,c,x+a*s,y+b*s,x+d*s,y+e*s,Math.max(1,w*s|0));
 if(k==0){for(let j=-3;j<4;j++){const w=(j<-1?4:5)*s;px1(g,c,x-w,y+j*s*.8,w*2,Math.ceil(s*.8))}}
 if(k==1){L(-2,-4,-2,3,2);L(-1,-4,-1,3,2);L(-2,3,4,3,2)}
 if(k==2){for(let i=-5;i<3;i++){const h=Math.sqrt(Math.max(0,1-((i+1)/4.2)**2))*3*s;px1(g,c,x+i*s,y-h,Math.ceil(s),h*2+1)}L(2,0,5,-3);L(2,0,5,3);L(5,-3,5,3)}
 if(k==3){ring(g,c,x-3*s,y,2.4*s,Math.max(1,s|0));L(-1,0,5,0);L(3,0,3,3);L(5,0,5,3)}
 if(k==4){L(-4,-3,4,3);L(-4,3,4,-3);ring(g,c,x-4*s,y-3*s,1.4*s);ring(g,c,x-4*s,y+3*s,1.4*s)}
 if(k==5){L(-5,0,0,-4);L(0,-4,5,0);L(-3,0,-3,4);L(3,0,3,4);L(-3,4,3,4)}};
/* семья: кто где сидит. места: 0 во главе, 1 и 2 сверху, 3 и 4 снизу */
const ST5={who:['gosp','iva','dama','sonya','tim'],seat:[[17,72],[56,40],[95,40],[56,116],[95,116]],home:i=>[17+i*29,166],
 say:['Мужчина с усами: «После ужина я люблю почитать всем вслух».','Старушка: «Без дела сидеть не могу. Даже за столом что-нибудь штопаю».','Женщина: «Кто-то должен резать хлеб и следить, чтобы младший не пролил суп. Я сажусь рядом с ним».','Девочка: «Я сижу напротив брата, чтобы строить ему рожи».','Мальчик: «Из большой кружки я проливаю. У меня своя».'],
 it:['Очки и раскрытая книга.','Напёрсток и клубок ниток.','Лента для волос.','Хлебный нож.','Маленькая кружка с отбитой ручкой.']};
/* стены зеркального зала */
const ZA=['1,2','0,1','2,4','0,2','2,2','3,3'],ZB=['0,5','2,2','3,1','0,4','1,4','3,5'],ZGA=[0,0],ZGB=[2,1],ZD=[[0,-1],[1,0],[0,1],[-1,0]];
/* проволока: линии на плоскости и глубина каждой точки */
const WIR={korona:[[[-30,16],[-30,-12],[-15,4],[0,-22],[15,4],[30,-12],[30,16],[-30,16]],[[-30,8],[30,8]]],baraban:[[[-26,-12],[26,-12],[26,18],[-26,18],[-26,-12]],[[-26,18],[-13,-12],[0,18],[13,-12],[26,18]],[[-30,-28],[8,-14]],[[30,-28],[-8,-14]]]},WZ=[-26,22,-14,30,-30,16,-20,26,12];
const tenZ=(sh,h,win)=>({t:'Тень',p:'Води пальцем по железке, чтобы её повернуть. Смотри на тень, а не на проволоку.',h,w:150,h2:174,live:1,pause:1600,
 init:()=>({a:1.95,b:-.8}),ok:s=>Number.isFinite(s.a)&&Number.isFinite(s.b),
 rot(a,b,[x,y,z]){const X=x*Math.cos(a)+z*Math.sin(a),Z=-x*Math.sin(a)+z*Math.cos(a);return[X,y*Math.cos(b)-Z*Math.sin(b),y*Math.sin(b)+Z*Math.cos(b)]},
 near(s){const m=(v)=>Math.abs(Math.atan2(Math.sin(v),Math.cos(v)));return Math.max(Math.min(m(s.a),m(s.a-Math.PI)),m(s.b))},
 down(A,x,y){A.x=x;A.y=y},move(A,x,y){A.S.a+=(x-A.x)*.022;A.S.b=cl(A.S.b+(y-A.y)*.018,-1.5,1.5);A.x=x;A.y=y;if(A.t-(A.st||0)>.25){A.st=A.t;tone(210-this.near(A.S)*70,.12,.02)}},
 up(A){const n=this.near(A.S);if(n<.15){A.S.a=Math.cos(A.S.a)>0?0:Math.PI;A.S.b=0;A.fin=1;A.msg(win);A.win()}else A.msg(n<.4?'Почти. Ещё чуть-чуть.':'Пока это просто клубок проволоки.')},
 key(A,c){const m={ArrowLeft:[-.08,0],ArrowRight:[.08,0],ArrowUp:[0,-.08],ArrowDown:[0,.08]}[c];if(m){A.S.a+=m[0];A.S.b=cl(A.S.b+m[1],-1.5,1.5);this.up(A)}},
 draw(A,g){const W=WIR[sh],{a,b}=A.S;
  // стена со светом и тенью
  for(let y=0;y<112;y++){const w=Math.sqrt(Math.max(0,1-((y-54)/60)**2))*73+Math.sin(y*.4)*1;px1(g,PAP,75-w,y,w*2,1)}
  let k=0;W.forEach(L=>{const P=L.map(([x,y])=>this.rot(a,b,[x,y,WZ[k++%WZ.length]]));for(let i=0;i<P.length-1;i++)line(g,INK,75+P[i][0]*1.45,54+P[i][1]*1.45,75+P[i+1][0]*1.45,54+P[i+1][1]*1.45,4)});
  // сама железка и фонарь: вид сбоку
  k=0;W.forEach(L=>{const P=L.map(([x,y])=>this.rot(.9,.35,this.rot(a,b,[x,y,WZ[k++%WZ.length]])));for(let i=0;i<P.length-1;i++)line(g,PAP,92+P[i][0]*.62,142+P[i][1]*.62,92+P[i+1][0]*.62,142+P[i+1][1]*.62,1)});
  px1(g,PAP,18,160,26,2);px1(g,PAP,30,150,2,10);frame(g,22,128,18,22);px1(g,PAP,20,125,22,3);disc(g,PAP,31,140,4+(Math.sin(A.t*7)>0));for(let i=0;i<4;i++)px1(g,PAP,46+i*6,139+(i&1),3,1)}});
Object.assign(window.ZG,{
stol:{t:'Накрытый стол',p:'Коснись человека, чтобы его послушать, потом места за столом. Рассади всех пятерых.',h:['Начни с вещей: у кого очки, у кого нитки, у кого маленькая кружка. Коснись места, чтобы рассмотреть.','Папа с книгой слева, бабушка с нитками сверху. Мальчик и мама внизу рядом, Мальва напротив брата.'],w:150,h2:180,pause:1500,
 init:()=>({p:[-1,-1,-1,-1,-1]}),ok:s=>s.p?.length==5,
 btn:A=>[['Встать всем',()=>{A.S.p.fill(-1);A.sel=null;A.redraw()}]],
 pos(A,i){return A.S.p[i]<0?ST5.home(i):ST5.seat[A.S.p[i]]},
 down(A,x,y){const S=A.S,who=[0,1,2,3,4].find(i=>{const p=this.pos(A,i);return Math.abs(p[0]-x)<13&&y>p[1]-26&&y<p[1]+7}),st=ST5.seat.findIndex(p=>Math.abs(p[0]-x)<18&&Math.abs(p[1]-10-y)<21);
  if(who!=null&&(A.sel==null||A.sel==who||S.p[who]<0)){A.sel=A.sel==who?null:who;if(A.sel!=null){A.msg(ST5.say[who]);sfx('step',.15)}return}
  if(st>=0){if(A.sel!=null){const o=S.p.indexOf(st);if(o>=0)S.p[o]=S.p[A.sel];S.p[A.sel]=st;A.sel=null;sfx('sack',.3);if(S.p.every(v=>v>=0)){const G=[0,1,3,2,4];if(S.p.every((v,i)=>v==G[i])){A.msg('Все на своих местах.');A.win()}else A.msg('Кто-то сидит не на своём месте. Им неловко.')}else A.msg(ST5.it[st])}else A.msg(ST5.it[st])}else A.sel=null},
 draw(A,g){px1(g,PAP,32,46,88,44);px1(g,PAP,32,90,88,6);px1(g,INK,32,90,88,1);for(let i=0;i<9;i++)px1(g,INK,36+i*10,91,1,4);frame(g,34,48,84,40,INK);
  const T2=(x,y)=>{disc(g,INK,x,y,7);disc(g,PAP,x,y,5.6)};disc(g,INK,76,68,9);disc(g,PAP,76,68,7.6);px1(g,INK,72,66,8,4);
  // вещи у мест
  ring(g,INK,41,64,3);ring(g,INK,48,64,3);px1(g,INK,44,64,2,1);frame(g,40,71,13,9,INK);px1(g,INK,46,71,1,9);
  disc(g,INK,58,56,4);line(g,PAP,55,55,60,58);line(g,PAP,56,58,61,54);line(g,INK,62,57,67,60);
  for(const s of[-1,1]){disc(g,INK,95+s*4,56,3);disc(g,PAP,95+s*4,56,1.4)}px1(g,INK,94,55,3,3);line(g,INK,95,57,92,62);line(g,INK,96,57,99,62);
  line(g,INK,48,80,60,80,2);line(g,INK,60,80,67,80,3);px1(g,INK,59,78,1,6);
  px1(g,INK,92,75,8,9);px1(g,PAP,93,76,6,6);px1(g,INK,100,77,2,1);
  ST5.seat.forEach(([x,y],i)=>{if(!A.S.p.includes(i)){for(let k=0;k<20;k++)if(k%4<2){const a=k/20*6.283;px1(g,PAP,x+Math.cos(a)*11,y-10+Math.sin(a)*14)}}});
  px1(g,PAP,0,136,150,44);ST5.who.forEach((n,i)=>{const[x,y]=this.pos(A,i);if(A.S.p[i]>=0)disc(g,PAP,x,y-11,15);if(A.sel==i)ring(g,INK,x,y-11,13,2);spr(g,n+'_0_0',x,y)})}},
chasy:{t:'Часы без цифр',p:'Крути большую стрелку, маленькая пойдёт за ней. Поставь время, на котором всё остановилось.',h:['Булочник вынул хлеб в четыре, фонари зажигают в пять. Значит, шёл пятый час.','Четверть это пятнадцать минут, а триста секунд это ещё пять. Двадцать минут пятого.'],w:150,h2:150,pause:1500,live:1,
 init:()=>({m:635}),ok:s=>s.m>=0&&s.m<720,
 btn:A=>[['Рассказы',()=>{const L=[F.c_t1&&'Дама в шляпе: хлеб вынули ровно в четыре, она успела его купить.',F.c_t2&&'Фонарщик: фонари зажигают в пять, но в тот день он не успел.',F.c_t3&&'Стражник: часы пробили четверть, потом он досчитал до трёхсот.'].filter(Boolean);if(!L.length)return A.msg('Ты ещё никого не расспросил.');A.i=((A.i??-1)+1)%L.length;A.msg(L[A.i])}],['Пустить часы',()=>{if(A.S.m==260){A.fin=A.t;A.msg('Часы пошли.');A.win()}else{sfx('gear',.4);A.sh=A.t;A.msg('Часы дёргаются и останавливаются. Время не то.')}}]],
 down(A,x,y){A.d=1;A.a=Math.atan2(y-75,x-75);A.f=A.S.m},
 move(A,x,y){if(!A.d||Math.hypot(x-75,y-75)<9)return;const a=Math.atan2(y-75,x-75);let q=a-A.a;q=Math.atan2(Math.sin(q),Math.cos(q));A.a=a;A.f=(A.f+q/6.2832*60+720)%720;const n=Math.round(A.f/5)*5%720;if(n!=A.S.m){A.S.m=n;sfx('step',.1)}},up(A){A.d=0},
 key(A,c){const d={ArrowLeft:-5,ArrowRight:5,ArrowDown:-60,ArrowUp:60}[c];if(d)A.S.m=(A.S.m+d+720)%720},
 draw(A,g){const s=A.sh&&A.t-A.sh<.5?Math.sin(A.t*60)*2:0,m=A.S.m+(A.fin?(A.t-A.fin)*3:0)+s;disc(g,PAP,75,75,72);disc(g,INK,75,75,69);disc(g,PAP,75,75,66);for(let i=0;i<60;i++){const a=i/60*6.2832-1.5708,b=i%5==0;const r=61;if(b)disc(g,INK,75+Math.cos(a)*(r-4),75+Math.sin(a)*(r-4),i==0?0:2.6);else px1(g,INK,75+Math.cos(a)*r,75+Math.sin(a)*r)}
  for(const[a,b]of[[-5,0],[-3,-4],[0,-1],[3,-4],[5,0]])line(g,INK,75+a,17+b,75+a,21,2);px1(g,INK,70,20,11,2);
  const H=(a,r,w)=>{a-=1.5708;line(g,INK,75-Math.cos(a)*9,75-Math.sin(a)*9,75+Math.cos(a)*r,75+Math.sin(a)*r,w);const x=75+Math.cos(a)*r,y=75+Math.sin(a)*r;disc(g,INK,x,y,w)};H(m/720*6.2832,33,4);H(m%60/60*6.2832,51,2);disc(g,INK,75,75,5);disc(g,PAP,75,75,2)}},
vyveski:{t:'Вывески',p:'Приставь половинки к вывескам так, чтобы сошлись и рисунок, и край.',h:['Смотри на край: зубец одной половинки должен войти в выемку другой.','Хлеб круглый, у рыбы хвост справа, у ключа справа зубцы, у сапога справа носок.'],w:150,h2:168,pause:1500,
 sl:i=>[26+(i%3)*49,20+(i/3|0)*36],tr:i=>[21+i*27,i&1?146:116],jag:(k,y)=>[2*Math.sin(y*.55),y%8<4?2:-2,y<0?3:-3,Math.abs(y)<4?4:-1,-2*Math.cos(y*.7),(y+12)*.3-3][k],
 init:()=>({p:[-1,-1,-1,-1,-1],o:[3,0,4,2,1]}),ok:s=>s.p?.length==5&&s.o?.length==5,
 half(g,k,x,y,side){for(let j=-13;j<14;j++){const e=Math.round(this.jag(k,j)),a=side?e:-19,b=side?19:e;px1(g,PAP,x+a,y+j,b-a,1)}g.save();g.beginPath();for(let j=-13;j<14;j++){const e=Math.round(this.jag(k,j));g.rect(Math.round(x)+(side?e:-19),Math.round(y)+j,side?19-e:e+19,1)}g.clip();vyv(g,k,x,y,INK,2.2);frame(g,x-18,y-12,37,25,INK);g.restore()},
 at(A,x,y){return[0,1,2,3,4].find(i=>{const q=A.S.p[i]<0?this.tr(A.S.o.indexOf(i)):this.sl(A.S.p[i]);return Math.abs(q[0]+(A.S.p[i]<0?0:9)-x)<13&&Math.abs(q[1]-y)<14})},
 down(A,x,y){A.x0=x;A.y0=y;A.d=this.at(A,x,y);A.mx=x;A.my=y;A.mv=0},move(A,x,y){if(A.d!=null&&Math.hypot(x-A.x0,y-A.y0)>4)A.mv=1;A.mx=x;A.my=y},
 up(A,x,y){const S=A.S,s=[0,1,2,3,4,5].find(i=>{const q=this.sl(i);return Math.abs(q[0]-x)<24&&Math.abs(q[1]-y)<17});let j=A.mv?A.d:null;if(!A.mv){if(A.d!=null&&(A.sel==null||S.p[A.d]<0)){A.sel=A.d;A.d=null;return A.msg('Теперь коснись дома.')}j=A.sel;A.sel=null}A.d=null;if(j==null)return;if(s==null){S.p[j]=-1;return}const o=S.p.indexOf(s);if(o>=0)S.p[o]=-1;S.p[j]=s;sfx('sack',.3);if(s!=j)A.msg('Края не сходятся.');else{sfx('chime',.15);if(S.p.every((v,i)=>v==i)){A.msg('Пять из шести. Шестой половинки здесь нет.');A.win()}else A.msg('Сошлось.')}},
 draw(A,g){for(let i=0;i<6;i++){const[x,y]=this.sl(i);line(g,PAP,x-12,y-19,x-12,y-14);line(g,PAP,x+12,y-19,x+12,y-14);px1(g,PAP,x-20,y-20,41,2);this.half(g,i,x-0,y,0)}px1(g,PAP,0,94,150,1);A.S.p.forEach((s,i)=>{if(A.mv&&A.d==i)return;const q=s<0?this.tr(A.S.o.indexOf(i)):this.sl(s);if(s<0){if(A.sel==i)frame(g,q[0]-14,q[1]-16,29,33);this.half(g,i,q[0]-9,q[1],1)}else this.half(g,i,q[0]+(s==i?0:3),q[1],1)});if(A.mv&&A.d!=null)this.half(g,A.d,A.mx-9,A.my,1)}},
ten:tenZ('korona',['Веди вбок, пока тень не станет широкой и ровной. Потом поправь наклон вверх или вниз.','У короны три зубца, средний самый высокий, а низ прямой. Когда низ станет одной линией, отпускай.'],'Корона.'),
zam2:tenZ('baraban',['Сначала сделай тень широкой, потом выровняй верх и низ.','Это барабан с двумя палочками. Верхний и нижний края должны стать прямыми.'],'Барабан.'),
zerkalo:{t:'Зеркала',p:'Рыцарь в зеркале идёт вбок наоборот. Сделай так, чтобы вы оба встали на свои плиты одновременно.',h:['Если один упирается в колонну, другой всё равно делает шаг. Так можно менять расстояние между вами.','Начни так: вверх, вправо, вправо, вверх, вверх, вверх. Потом вправо, вверх, вверх и до конца влево.'],w:150,h2:122,live:1,pause:1500,
 init:()=>({a:[2,5],b:[2,5]}),ok:s=>s.a?.length==2&&s.b?.length==2&&!ZA.includes(s.a+'')&&!ZB.includes(s.b+''),
 btn:A=>[['Начать сначала',()=>{A.S.a=[2,5];A.S.b=[2,5];A.n=0;A.redraw()}]],
 go(A,d){if(A.fin||A.an&&A.t-A.an<.16)return;const mv=(X,c,dx,dy)=>{const x=c[0]+dx,y=c[1]+dy;return x<0||y<0||x>4||y>5||X.includes(x+','+y)?c:[x,y]},S=A.S,[dx,dy]=ZD[d];A.pa=S.a;A.pb=S.b;S.a=mv(ZA,S.a,dx,dy);S.b=mv(ZB,S.b,-dx,dy);A.d=d;A.an=A.t;sfx('step',.3);const p=S.a+''==ZGA+'',q=S.b+''==ZGB+'';if(p&&q){A.fin=1;A.msg('Вы стоите напротив друг друга.');A.win()}else A.msg(p?'Ты на плите. Он ещё нет.':q?'Он на плите. Ты ещё нет.':'Он идёт вместе с тобой.')},
 down(A,x,y){A.x0=x;A.y0=y},up(A,x,y){let u=x-A.x0,v=y-A.y0;if(Math.hypot(u,v)<8){u=x-(3+A.S.a[0]*14+7);v=y-(20+A.S.a[1]*16+8)}if(Math.hypot(u,v)<6)return;this.go(A,Math.abs(u)>Math.abs(v)?u>0?1:3:v>0?2:0)},
 key(A,c){const d=['ArrowUp','ArrowRight','ArrowDown','ArrowLeft'].indexOf(c);if(d>=0)this.go(A,d)},
 draw(A,g){const R=(ox,X,G,c,pc,inv,dir)=>{px1(g,inv?INK:PAP,ox,20,70,97);if(inv)frame(g,ox,20,70,96);for(let r=0;r<6;r++)for(let k=0;k<5;k++){const x=ox+k*14,y=20+r*16;if((r+k)&1){px1(g,inv?PAP:INK,x+6,y+7,2,2)}if(X.includes(k+','+r)){disc(g,inv?PAP:INK,x+7,y+8,6);disc(g,inv?INK:PAP,x+7,y+8,4.6);disc(g,inv?PAP:INK,x+6,y+7,2)}if(k==G[0]&&r==G[1]){frame(g,x+1,y+1,12,14,inv?PAP:INK);frame(g,x+3,y+3,8,10,inv?PAP:INK)}}
   const t=A.an?Math.min(1,(A.t-A.an)/.15):1,p=pc||c,x=ox+(p[0]+(c[0]-p[0])*t)*14+7,y=20+(p[1]+(c[1]-p[1])*t)*16+14;const c1=inv?PAP:INK,c2=inv?INK:PAP;disc(g,c1,x,y-6,6);px1(g,c1,x-5,y-6,11,7);const e=dir==2?-2:dir==3?2:0;if(dir!=1)px1(g,c2,x-3+e,y-7,7,2);if(dir!=1)px1(g,c2,x+e,y-7,1,7);else px1(g,c2,x,y-11,1,10)};
  const d=A.d??0;R(2,ZA,ZGA,A.S.a,A.pa,0,[1,3,0,2][d]);R(78,ZB,ZGB,A.S.b,A.pb,1,[1,2,0,3][d]);for(let y=16;y<120;y+=4)px1(g,PAP,74,y,2,2)}},
zam1:{t:'Белый замок',p:'На белом нацарапаны четыре стрелки. Найди их чёрной перчаткой и нажми внизу по порядку.',h:['Рядом с каждой стрелкой есть точки: одна, две, три или четыре. Это порядок.','Стрелки лежат по углам и чуть ближе к середине. Веди перчаткой медленно.'],w:150,h2:170,pause:1200,
 P:[[30,28],[112,40],[46,92],[118,98]],
 init(){const o=[0,1,2,3].sort(()=>Math.random()-.5);return{x:75,y:62,d:[0,1,2,3].map(()=>RNG(0,3)),o,n:0}},ok:s=>s.d?.length==4&&s.o?.length==4&&s.n>=0&&s.n<4,
 arr(g,c,x,y,d,s=6){const[a,b]=ZD[d];line(g,c,x-a*s,y-b*s,x+a*s,y+b*s,2);line(g,c,x+a*s,y+b*s,x+a*s-(a?a*4:4),y+b*s-(b?b*4:4),2);line(g,c,x+a*s,y+b*s,x+a*s-(a?a*4:-4),y+b*s-(b?b*4:-4),2)},
 press(A,d){const S=A.S,want=S.d[S.o.indexOf(S.n)];if(d==want){S.n++;sfx('gear',.3);if(S.n==4){S.n=3;A.fin=1;A.msg('Открыто.');A.win()}else A.msg(tr('Верно: ')+S.n+'/4')}else{S.n=0;sfx('step',.4);A.msg('Замок сбросился. Начни с первой стрелки.')}},
 down(A,x,y){if(y>128){this.press(A,cl((x-9)/33|0,0,3));A.g=0}else{A.g=1;A.S.x=cl(x,14,136);A.S.y=cl(y,14,112)}},move(A,x,y){if(A.g){A.S.x=cl(x,14,136);A.S.y=cl(y,14,112)}},
 key(A,c){const d=['ArrowUp','ArrowRight','ArrowDown','ArrowLeft'].indexOf(c);if(d>=0)this.press(A,d)},
 draw(A,g){const S=A.S;px1(g,PAP,0,0,150,124);frame(g,3,3,144,118,INK);const R=19;g.save();g.beginPath();for(let j=-R;j<=R;j++){const w=Math.sqrt(R*R-j*j);g.rect(Math.round(S.x-w),Math.round(S.y+j),Math.round(w*2),1)}g.clip();px1(g,INK,0,0,150,124);this.P.forEach(([x,y],i)=>{this.arr(g,PAP,x,y,S.d[i]);for(let k=0;k<=S.o[i];k++)px1(g,PAP,x-7+k*4,y+11,2,2)});g.restore();for(let i=0;i<4;i++)px1(g,INK,S.x-9+i*5,S.y-R-3-(i%3?3:0),4,5);
  for(let d=0;d<4;d++){px1(g,PAP,10+d*33,132,30,32);px1(g,INK,12+d*33,134,26,28);this.arr(g,PAP,25+d*33,148,d,7)}}},
zam3:{...ZG.uzly,t:'Замок на верёвке',init:()=>{const o=[3,6,1,4,7,2,5,0],s=[];o.forEach((n,i)=>s[n]=[70+54*Math.cos(i*.785+.4),70+54*Math.sin(i*.785+.4)]);return{n:s}}},
zam4:{...ZG.baraban,p:'Кто-то стучит изнутри. Послушай и повтори. Касайся, когда огонёк доходит до точки.',RT:[[0,1,2,4,6,7],[0,2,3,4,6,7,8]],ok:s=>s.r>=0&&s.r<2}
});
