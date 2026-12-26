// ===== ЗАГАДКИ ГЛАВЫ 3 =====
// Устроены так же, как в zagadki.js.
const RNG=(a,b)=>a+Math.floor(Math.random()*(b-a+1));
const tone=(f,d=.5,v=.12)=>{if(!AC||mute)return;const o=AC.createOscillator(),g=AC.createGain(),t=AC.currentTime;o.type='sine';o.frequency.value=f;g.gain.setValueAtTime(v,t);g.gain.exponentialRampToValueAtTime(.001,t+d);o.connect(g).connect(master);o.start();o.stop(t+d+.05)};
const ring=(g,c,x,y,r,w=1)=>{g.fillStyle=c;const n=Math.ceil(r*7);for(let i=0;i<n;i++){const a=i/n*6.2832;g.fillRect(Math.round(x+Math.cos(a)*r),Math.round(y+Math.sin(a)*r),w,w)}};
/* знаки шести чанов: тепло, запах, мера, эхо, рисунок, бумага */
const SG=['тепло','запах','мера','эхо','рисунок','бумага'];
const sign6=(g,i,x,y,c)=>{x=Math.round(x);y=Math.round(y);
 if(i==0){disc(g,c,x,y,3.4);for(let k=0;k<8;k++){const a=k*.7854;line(g,c,x+Math.cos(a)*5.5,y+Math.sin(a)*5.5,x+Math.cos(a)*7.5,y+Math.sin(a)*7.5)}}
 if(i==1){for(let q=-1;q<2;q++)for(let k=0;k<14;k++)px1(g,c,x+q*4+Math.sin(k*.75+q)*1.6,y+7-k)}
 if(i==2){for(let k=0;k<7;k++)px1(g,c,x-6+(k>4?1:0),y+k-1,10-(k>4?2:0),1);line(g,c,x+3,y,x+7,y-7,2)}
 if(i==3){disc(g,c,x,y,1);ring(g,c,x,y,4);ring(g,c,x,y,7)}
 if(i==4){for(const s of[-1,1]){disc(g,c,x+s*4,y-5,1.6);px1(g,c,x+s*4-1,y-3,2,6);px1(g,c,x+s*4-2,y+3,1,4);px1(g,c,x+s*4+1,y+3,1,4)}px1(g,c,x-7,y-1,14,1)}
 if(i==5){frame(g,x-5,y-7,11,14,c);for(let k=0;k<4;k++)px1(g,c,x-3,y-4+k*3,k==3?4:7,1)}};
/* колокол */
const bellAt=(g,cx,cy,th,cl2,s=1)=>{const C=Math.cos(th),Q=Math.sin(th),R=64;for(let j=-20;j<R;j++)for(let i=-R;i<R;i++){const u=(i*C+j*Q)/s,v=(-i*Q+j*C)/s;let c=null;if(v>4&&v<48){const w=v<12?8+(v-4)*.7:v<36?14+(v-12)*.28:20.7+(v-36)*.75,e=u/w;if(Math.abs(e)<1){c=ditherDot(i+cx|0,j+cy|0,.95-.8*ss(-.3,.9,e))?PAP:INK;if(Math.abs(v-40)<1||Math.abs(v-16)<.8)c=INK;if(Math.abs(e)>.93||v>46.4||v<5.4)c=PAP}else if(Math.abs(u)<w+1.3)c=INK}else if(v>=0&&v<=4&&Math.abs(u)<4)c=PAP;if(c)px1(g,c,cx+i,cy+j)}
 const a=cl2-th;const lx=cx-Math.sin(cl2)*47*s,ly=cy+Math.cos(cl2)*47*s;line(g,PAP,cx-Math.sin(cl2)*42*s,cy+Math.cos(cl2)*42*s,lx,ly,2);disc(g,INK,lx,ly,6*s);disc(g,PAP,lx,ly,4.4*s)};
/* изразцы */
const IZ=['.##..##.','.##..##.','..#..#..','########','..#..#..','.##..##.','#.#..#.#','#.#..#.#'],IR=(l)=>{const r=[];let n=0;for(const c of[...l,0])if(c){n++}else if(n){r.push(n);n=0}return r.length?r:[0]};
const IZR=IZ.map(r=>IR([...r].map(c=>c=='#'))),IZC=[0,1,2,3,4,5,6,7].map(x=>IR(IZ.map(r=>r[x]=='#')));
/* ключи: голова и три зуба */
const KEYS=[[0,3,1,2],[1,2,3,1],[2,1,2,3],[0,1,3,2],[2,3,2,1],[1,2,1,3],[2,3,3,1],[0,2,2,3],[1,3,1,3]],KTRUE=3;
const keyPic=(g,c,k,x,y,wax)=>{const[h,...t]=KEYS[k];if(!wax){if(h==0){ring(g,c,x-11,y,4,2)}else if(h==1){for(let i=0;i<=5;i++){px1(g,c,x-11-i,y-5+i,2,2);px1(g,c,x-11+i,y-5+i,2,2);px1(g,c,x-11-i,y+5-i,2,2);px1(g,c,x-11+i,y+5-i,2,2)}}else{frame(g,x-16,y-5,11,11,c);frame(g,x-15,y-4,9,9,c)}}px1(g,c,x-6,y-1,22,3);t.forEach((n,i)=>px1(g,c,x+2+i*5,y+2,3,n*3))};
/* нити: четыре кривые сверху вниз */
const NT=[[[16,14],[20,40],[62,58],[96,70],[118,96],[70,112],[30,128],[24,158]],[[54,14],[50,34],[16,62],[40,88],[92,92],[112,118],[84,138],[62,158]],[[94,14],[104,42],[58,44],[30,74],[66,102],[36,112],[96,132],[132,158]],[[134,14],[128,38],[100,52],[124,74],[52,78],[84,116],[130,124],[96,158]]].map(P=>{const L=[];for(let i=0;i<P.length-1;i++){const a=P[Math.max(0,i-1)],b=P[i],c=P[i+1],d=P[Math.min(P.length-1,i+2)];for(let k=0;k<30;k++){const t=k/30,q=(n)=>.5*(2*b[n]+(c[n]-a[n])*t+(2*a[n]-5*b[n]+4*c[n]-d[n])*t*t+(3*b[n]-a[n]-3*c[n]+d[n])*t*t*t);L.push([q(0),q(1)])}}L.push(P.at(-1));return L}),NG=2;
Object.assign(window.ZG,{
kolokol:{t:'Колокол',p:'Тяни верёвку, когда колокол идёт к монаху',h:['Смотри на край колокола. Как только он пошёл вправо, касайся экрана.','Не дёргай, пока он идёт влево: он сбивается. Нужно пять-шесть точных рывков подряд.'],w:150,h2:150,live:1,pause:1800,
 init:()=>({a:0}),ok:s=>s.a===0,
 down(A){if(A.fin)return;A.th??=.05;A.v??=0;if(A.rd===0&&A.v>=-.02)return A.msg('Подожди, пока он вернётся.');if(A.v>=-.02){A.rd=0;const am=Math.acos(cl(Math.cos(A.th)-A.v*A.v/10.4,-1,1))+.21;A.v=Math.sqrt(Math.max(0,10.4*(Math.cos(A.th)-Math.cos(am))));A.am=am;A.pull=A.t;sfx('creak',.12);A.n=(A.n||0)+1;A.msg(am>.62?'Ещё немного!':'Хорошо. Ещё раз, когда он вернётся.')}else{A.v*=.55;A.pull=A.t;A.msg('Рано. Он шёл в другую сторону.')}},
 key(A,c){if(c=='Space'||c=='Enter')this.down(A)},
 draw(A,g,dt){A.th??=.05;A.v??=0;A.c??=0;A.cv??=0;dt=Math.min(dt,.05);const st=4;for(let i=0;i<st;i++){const d=dt/st;A.v+=-5.2*Math.sin(A.th)*d;A.v*=1-.10*d;A.th+=A.v*d;if(A.v<-.02)A.rd=1;A.cv+=(-7.5*Math.sin(A.c)+3*(A.th-A.c)*.3)*d;A.cv*=1-.3*d;A.c+=A.cv*d}
  if(Math.abs(A.th)>.80&&!A.fin){A.fin=1;sfx('bell',.8);A.msg('Он ударил!');A.win()}if(A.fin&&A.t-(A.fb||0)>1.1){A.fb=A.t}
  dith(g,PAP,0,122,150,28,(x,y)=>.85-.5*ss(0,28,y));for(let i=0;i<40;i++)px1(g,PAP,h2(i,1)*150,h2(i,2)*110);line(g,PAP,14,24,136,24,6);line(g,INK,16,25,134,25,1);for(const x of[20,130]){line(g,INK,x,26,x+(x<75?-8:8),132,7);line(g,PAP,x,26,x+(x<75?-8:8),132,4)}
  bellAt(g,72,30,-A.th,-A.c*1.25,1.45);
  const q=A.pull!=null&&A.t-A.pull<.3?5:0,bx=72+Math.sin(A.th)*10+16;line(g,INK,bx,34,122,84+q,3);line(g,PAP,bx,34,122,84+q);spr(g,'monk_2_0',124,118+(q?1:0));
  if(A.fin)for(let i=0;i<3;i++)ring(g,PAP,72,88,14+((A.t*50+i*26)%78));
  px1(g,INK,41,136,71,15);for(let i=0;i<7;i++){const on=Math.max(Math.abs(A.th),Math.abs(A.v)/2.28)>(i+1)*.114;frame(g,45+i*9,140,7,7);if(on)px1(g,PAP,46+i*9,141,5,5)}}},
teplo:{t:'Тёплые кирпичи',p:'Води рукой по стене. Чем гуще точки, тем теплее. Коснись трёх тёплых кирпичей.',h:['Веди медленно. Когда точек под рукой больше всего, отпусти и коснись этого кирпича.','Тёплые кирпичи далеко друг от друга: ищи по одному в каждой трети стены.'],w:150,h2:154,live:1,
 init:()=>({w:[[RNG(0,4),RNG(0,1)],[RNG(0,4),RNG(3,4)],[RNG(0,4),RNG(6,7)]],f:[0,0,0]}),ok:s=>s.w?.length==3&&s.f?.length==3,
 bx:(c,r)=>[c*28+(r&1?14:0)-4,r*19+1],heat(A,x,y){let m=0;A.S.w.forEach(([c,r],i)=>{if(A.S.f[i])return;const[a,b]=this.bx(c,r);m=Math.max(m,Math.exp(-(((x-a-14)/30)**2+((y-b-9)/24)**2)))});return m},
 down(A,x,y){A.x=A.sx=x;A.y=A.sy=y;A.on=1;A.mv=0},move(A,x,y){if(Math.hypot(x-A.sx,y-A.sy)>6)A.mv=1;A.x=x;A.y=y;if(A.t-(A.st||0)>.16){A.st=A.t;const h=this.heat(A,x,y);if(h>.25)tone(150+h*140,.18,.03+.05*h)}},
 up(A,x,y){A.on=0;if(A.mv)return;const r=Math.floor((y-1)/19),c=Math.floor((x+4-(r&1?14:0))/28),i=A.S.w.findIndex(q=>q[0]==c&&q[1]==r);if(i>=0&&!A.S.f[i]){A.S.f[i]=1;sfx('chime',.25);const n=A.S.f.reduce((a,b)=>a+b);if(n==3)A.win();else A.msg(n==1?'Тёплый. Осталось два.':'Тёплый. Остался один.')}else if(i<0){sfx('step',.3);A.msg(this.heat(A,x,y)>.55?'Прохладный. Но тепло совсем рядом.':'Холодный.')}},
 draw(A,g){for(let r=0;r<8;r++)for(let c=-1;c<6;c++){const[a,b]=this.bx(c,r),i=A.S.w.findIndex((q,k)=>q[0]==c&&q[1]==r&&A.S.f[k]),v=.16+.14*h2(c+9,r);dith(g,PAP,a+1,b+1,26,17,(x,y)=>i>=0?1:0);frame(g,a+1,b+1,26,17);if(i<0&&v>.27)px1(g,PAP,a+6,b+5,5,1);if(i>=0){frame(g,a+1,b+1,26,17);for(let k=0;k<5;k++)px1(g,INK,a+6+k*4,b+12-((A.t*9+k*5)%9),1,3)}}
  if(A.on){const h=this.heat(A,A.x,A.y);disc(g,INK,A.x,A.y,19);for(let j=-19;j<20;j++)for(let i=-19;i<20;i++){const l=Math.hypot(i,j);if(l<18&&h2(i*3+Math.floor(A.t*9)*7,j*5)<h*h*1.05*(1-l/30))px1(g,PAP,A.x+i,A.y+j)}ring(g,PAP,A.x,A.y,19);
   for(let k=0;k<5;k++)line(g,PAP,A.x-8+k*4,A.y+2,A.x-9+k*4.6,A.y-6-(k==2?4:k==1||k==3?3:0));}}},
zapah3:{t:'Нити',p:'Коснись крючков и понюхай нити. Потом веди пальцем по той, что пахнет травой.',h:['Травой пахнет третья нить. Веди медленно и смотри, какая нить на пересечении сверху.','Нить сначала уходит влево, потом возвращается к середине и заканчивается справа внизу.'],w:150,h2:172,live:1,
 init:()=>({p:0}),ok:s=>s.p>=0&&s.p<211,
 SMT:['Пахнет дымом.','Пахнет тёплым хлебом.','Пахнет скошенной травой. Это она.','Пахнет мокрой шерстью.'],
 down(A,x,y){A.on=0;const i=NT.findIndex(L=>Math.hypot(L[0][0]-x,L[0][1]-y)<13);if(i>=0&&!(i==NG&&A.S.p>5)){A.msg(this.SMT[i]);A.sn=i;A.st=A.t;sfx('sift',.2)}const q=NT[NG][A.S.p];if(Math.hypot(q[0]-x,q[1]-y)<15){A.on=1;A.ck=A.S.p}else if(i<0)A.msg('Начни с крючка или с того места, где остановилась рука.')},
 move(A,x,y){if(!A.on)return;const L=NT[NG];let b=A.S.p,m=9.5;for(let k=Math.max(0,A.S.p-4);k<=Math.min(210,A.S.p+16);k++){const d=Math.hypot(L[k][0]-x,L[k][1]-y);if(d<m){m=d;b=k}}if(m<9.5)A.S.p=Math.max(b,A.S.p);const q=L[A.S.p];if(Math.hypot(q[0]-x,q[1]-y)>17){A.on=0;A.S.p=Math.max(0,Math.floor(A.S.p/30)*30-6);sfx('step',.3);A.msg('Рука ушла на чужую нить. Вернись немного назад.');return}if(A.S.p>206){A.S.p=210;A.on=0;A.win()}},
 up(A){A.on=0;A.S.p=Math.min(A.S.p,210)},
 draw(A,g){px1(g,PAP,0,5,150,4);dith(g,INK,0,5,150,4,.3);const seg2=(L,a,b,o,c,w)=>{for(let k=a;k<=b;k++)px1(g,o,L[k][0]-(w+2>>1),L[k][1]-(w+2>>1),w+2,w+2);for(let k=a;k<=b;k++)px1(g,c,L[k][0]-(w>>1),L[k][1]-(w>>1),w,w)};
  // слои меняются по очереди: где-то нить сверху, где-то снизу
  for(let z=0;z<7;z++)for(const n of[[0,1,2,3],[2,3,0,1],[1,2,3,0],[3,0,2,1],[2,1,0,3],[0,3,1,2],[1,0,3,2]][z]){const a=z*30,b=Math.min(210,a+30),L=NT[n];seg2(L,a,b,INK,PAP,3);for(let k=a;k<b;k+=4+n)if(!(n==NG&&k<=A.S.p))px1(g,INK,L[k][0]-1,L[k][1]-1,2+(n&1),1+(n>1))}
  {const L=NT[NG];for(let k=0;k<A.S.p;k+=1)px1(g,PAP,L[k][0]-2,L[k][1]-2,5,5);if(A.S.p||A.on){const q=L[A.S.p];disc(g,INK,q[0],q[1],7);ring(g,PAP,q[0],q[1],6);disc(g,PAP,q[0],q[1],2+(Math.sin(A.t*6)>0))}}
  NT.forEach((L,i)=>{disc(g,INK,L[0][0],L[0][1],6);ring(g,PAP,L[0][0],L[0][1],4,2);const e=L.at(-1);disc(g,INK,e[0],e[1]+4,8);disc(g,PAP,e[0],e[1]+4,6);disc(g,INK,e[0],e[1]+3,2)});
  if(A.sn!=null&&A.t-A.st<1.6)for(let k=0;k<12;k++){const L=NT[A.sn][0],h=(A.t*16+k*3)%20;px1(g,PAP,L[0]+8+Math.sin(h*.5+k)*4,L[1]+12-h*.4,2,1)}}},
mera:{t:'Черпаки',p:'В чан нужно вылить ровно четыре меры. Коснись, откуда лить, потом куда.',h:['Черпак на пять мер можно отлить в черпак на три, и в большом останется две.','Наполни большой, отлей в малый, малый вылей. Перелей две меры в малый, снова наполни большой и долей малый доверху.'],w:150,h2:150,live:1,
 init:()=>({a:0,b:0}),ok:s=>s.a>=0&&s.a<=5&&s.b>=0&&s.b<=3,
 Zn:[['w',4,60,40,60],['a',50,36,42,84],['b',98,60,32,60],['d',108,126,40,22],['v',4,126,98,22]],
 btn:A=>[['Вылить всё',()=>{A.S.a=A.S.b=0;A.sel=null;sfx('water',.4);A.msg('Черпаки пусты.');A.redraw()}]],
 down(A,x,y){const z=this.Zn.find(q=>x>=q[1]-2&&x<q[1]+q[3]+2&&y>=q[2]-2&&y<q[2]+q[4]+2)?.[0];if(!z)return;const S=A.S,V={a:5,b:3};
  if(!A.sel){if(z=='d'||z=='v')return A.msg('Сначала выбери, откуда лить.');if(z!='w'&&!S[z])return A.msg('Этот черпак пуст. Сначала набери воды из бочки.');A.sel=z;return A.msg(z=='w'?'Из бочки. Куда?':z=='a'?'Из большого черпака. Куда?':'Из малого черпака. Куда?')}
  const s=A.sel;A.sel=null;if(s==z||z=='w')return A.msg('Коснись, откуда лить.');
  if(z=='d'){if(s=='w')return A.msg('Воду из бочки лучше не лить на пол.');S[s]=0;sfx('water',.45);return A.msg('Вылито.')}
  if(z=='v'){if(S[s]==4&&s!='w'){sfx('water',.6);A.fin=A.t;S[s]=0;return A.win()}return A.msg('Чан не принимает. Ему нужно ровно четыре.')}
  if(s=='w'){S[z]=V[z];sfx('water',.45)}else{const n=Math.min(S[s],V[z]-S[z]);S[s]-=n;S[z]+=n;sfx(n?'water':'step',.45)}A.msg(S.a==4?'Ровно четыре. Теперь в чан.':'Коснись, откуда лить.')},
 draw(A,g){const L=(x,y,w,h,f)=>{const t=Math.round(h*(1-f));if(f>0){dith(g,PAP,x,y+t,w,h-t,.55);for(let i=0;i<w;i++)px1(g,PAP,x+i,y+t+Math.round(Math.sin(i*.5+A.t*3)*.8))}},cup=(z,x,y,w,n,v)=>{px1(g,PAP,x-2,y,2,n*16+2);px1(g,PAP,x+w,y,2,n*16+2);px1(g,PAP,x-2,y+n*16,w+4,2);L(x,y,w,n*16,v/n);for(let i=1;i<n;i++){px1(g,INK,x,y+i*16-1,6,3);px1(g,PAP,x,y+i*16,5,1)}line(g,PAP,x+w+1,y+3,x+w+8,y-10,2);if(A.sel==z)frame(g,x-5,y-5,w+10,n*16+11)};
  // бочка
  for(let j=0;j<56;j++){const r=17+3*Math.sin(j/55*3.14);for(let i=-r;i<=r;i++){const e=i/r;let c=ditherDot(24+i|0,64+j,.9-.75*ss(-.2,1,e))?PAP:INK;if(Math.abs(Math.sin(Math.asin(cl(e,-1,1))*5))<.18||Math.abs(j-12)<1.5||Math.abs(j-42)<1.5)c=INK;if(Math.abs(e)>.94)c=PAP;px1(g,c,24+i,64+j)}}dith(g,PAP,9,62,31,5,.5);frame(g,8,61,33,6);if(A.sel=='w')frame(g,1,57,46,66);
  cup('a',54,38,30,5,A.S.a);cup('b',101,70,24,3,A.S.b);
  // чан и сток
  px1(g,PAP,4,128,98,2);px1(g,PAP,4,128,2,20);px1(g,PAP,100,128,2,20);px1(g,PAP,4,146,98,2);if(A.fin!=null)L(6,130,94,16,Math.min(1,(A.t-A.fin)*1.4));else sign6(g,2,52,138,PAP);
  frame(g,108,128,38,18);for(let i=0;i<5;i++)px1(g,PAP,113+i*7,132,2,11)}},
eho:{t:'Эхо',p:'Коснись трубы, чтобы постучать. Сделай так, чтобы все три отвечали одинаково. Внизу три крана.',h:['Каждый кран забирает из своей трубы две меры воды и отдаёт по одной двум другим. Чем меньше воды, тем больше кругов.','Начни сначала. Левый кран, ещё раз левый, потом средний.'],w:150,h2:160,live:1,
 init:()=>({d:[1,4,7],e:[0,0,0]}),ok:s=>s.d?.length==3&&s.e?.length==3,
 btn:A=>[['Начать сначала',()=>{A.S.d=[1,4,7];A.S.e=[0,0,0];sfx('water',.4);A.redraw()}]],
 down(A,x,y){const i=cl(x/50|0,0,2);if(y>128){const d=A.S.d;if(d.some((v,k)=>k!=i&&v<2)||d[i]>7)return A.msg('Кран не поворачивается. Кому-то уже некуда лить.');d.forEach((v,k)=>d[k]+=k==i?2:-1);A.S.e=[0,0,0];A.tw=[i,A.t];sfx('gear',.35);sfx('water',.4);A.msg('Вода ушла по трубам. Постучи и послушай.')}
  else{A.S.e[i]=A.S.d[i];A.hit=[i,A.t];for(let k=0;k<A.S.d[i];k++)setTimeout(()=>tone(520-A.S.d[i]*42,.6,.13/(1+k*.45)),k*170);const e=A.S.e;A.msg(A.S.d[i]<3?'Эхо близкое.':A.S.d[i]>5?'Эхо далёкое.':'Эхо среднее.');if(e.every(v=>v==4)){A.win()}}},
 draw(A,g){for(let i=0;i<3;i++){const x=25+i*50;for(let y=52;y<126;y++)for(let k=-13;k<=13;k++){const e=k/13;px1(g,Math.abs(k)>11?PAP:ditherDot(x+k,y,.75-.7*ss(-.6,.7,e))?PAP:INK,x+k,y)}for(const y of[52,84,120]){px1(g,INK,x-16,y-1,33,7);px1(g,PAP,x-15,y,31,5);dith(g,INK,x,y,16,5,.4)}
   const n=A.S.e[i],h=A.hit?.[0]==i?(A.t-A.hit[1])/.17:99;for(let k=0;k<Math.min(n,h);k++){const r=4+k*5.6;for(let a=0;a<60;a++){const t=3.1416+a/59*3.1416;px1(g,PAP,x+Math.cos(t)*Math.min(r,23),50+Math.sin(t)*r,1,1)}}
   const tw=A.tw?.[0]==i?Math.min(1,(A.t-A.tw[1])*3):0,a0=tw*1.57;disc(g,PAP,x,145,11);disc(g,INK,x,145,8.4);for(const s of[0,1]){const a=a0+s*1.5708;line(g,PAP,x-Math.cos(a)*8,145-Math.sin(a)*8,x+Math.cos(a)*8,145+Math.sin(a)*8,2)}disc(g,PAP,x,145,2.5);px1(g,PAP,x-1,126,3,9)}}},
izraz:{t:'Изразцы',p:'Закрась плитки. Числа говорят, сколько тёмных плиток стоит подряд.',h:['Начни со строки, где стоит восьмёрка: там тёмные все плитки.','На рисунке двое держатся за руки. Левая половина повторяет правую, как в зеркале.'],w:300,h2:300,hi:1,pause:2000,
 init:()=>({c:Array(64).fill(0)}),ok:s=>s.c?.length==64,
 btn:A=>[['Стереть',()=>{A.S.c.fill(0);A.redraw()}]],
 cell:(x,y)=>{const i=Math.floor((x-76)/27.5),j=Math.floor((y-76)/27.5);return i>=0&&j>=0&&i<8&&j<8?j*8+i:-1},
 down(A,x,y){const k=this.cell(x,y);A.b=k<0?null:(A.S.c[k]+1)%3;this.set(A,k)},move(A,x,y){this.set(A,this.cell(x,y))},
 set(A,k){if(k<0||A.b==null||A.S.c[k]==A.b)return;A.S.c[k]=A.b;sfx('step',.15);const s=A.S.c;if(IZ.every((r,j)=>[...r].every((c,i)=>(c=='#')==(s[j*8+i]==1)))){A.done=1;A.msg('Двое держатся за руки.');A.win()}},
 draw(A,g){A.fo??=document.fonts?.load('700 23px Alegreya').then(()=>A.redraw());const q=27.5,O=76,s=A.S.c;g.textAlign='center';g.textBaseline='middle';const num=(L,ok,f)=>L.forEach((n,i)=>f(n,L.length-i,ok));g.fillStyle=PAP;g.font='700 23px Alegreya,serif';
  for(let j=0;j<8;j++)num(IZR[j],IR([0,1,2,3,4,5,6,7].map(i=>s[j*8+i]==1))+''==IZR[j]+'',(n,b,ok)=>{g.fillText(n,O-4-b*18+6,O+j*q+q/2+1);if(ok)g.fillRect(O-6-b*18,O+j*q+q/2-1,16,2.5)});for(let i=0;i<8;i++)num(IZC[i],IR([0,1,2,3,4,5,6,7].map(j=>s[j*8+i]==1))+''==IZC[i]+'',(n,b,ok)=>{g.fillText(n,O+i*q+q/2,O-b*19+7);if(ok)g.fillRect(O+i*q+q/2-8,O-b*19+5,16,2.5)});
  for(let j=0;j<8;j++)for(let i=0;i<8;i++){const x=O+i*q,y=O+j*q,v=s[j*8+i];g.fillStyle=PAP;g.fillRect(x+1,y+1,q-2,q-2);g.fillStyle=INK;if(v==1)g.fillRect(x+3,y+3,q-6,q-6);if(v==2)g.fillRect(x+q/2-2.5,y+q/2-2.5,5,5)}g.fillStyle=PAP;g.fillRect(O+4*q-1.5,O-6,3,8*q+8);g.fillRect(O-6,O+4*q-1.5,8*q+8,3);g.textAlign='left';g.textBaseline='alphabetic'}},
chern:{t:'Чернила и бумага',p:'На белой стене что-то есть. Двигай чёрное полотно и найди ключ, который подходит к слепку внизу.',h:['Смотри только на зубцы. На слепке самый длинный зубец посередине.','Нужный ключ висит в среднем ряду слева.'],w:150,h2:178,
 pos:i=>[27+(i%3)*47,22+(i/3|0)*42],init:()=>({x:92,y:100}),ok:s=>s.x>=0&&s.y>=0,
 btn:A=>[['Взять ключ',()=>{let b=-1,m=17;for(let i=0;i<9;i++){const[x,y]=ZG.chern.pos(i),d=Math.hypot(x-A.S.x,y-A.S.y);if(d<m){m=d;b=i}}if(b<0)return A.msg('Рука гладит пустую стену. Наведи полотно на ключ.');if(b==KTRUE){A.done=1;sfx('chime',.3);A.win()}else{sfx('step',.3);A.msg('Зубцы не совпадают со слепком.')}A.redraw()}]],
 down(A,x,y){A.dx=A.S.x-x;A.dy=A.S.y-y;if(Math.abs(A.dx)>26||Math.abs(A.dy)>26)A.dx=A.dy=0;this.move(A,x,y)},move(A,x,y){A.S.x=cl(Math.round(x+A.dx),20,130);A.S.y=cl(Math.round(y+A.dy),20,112)},
 key(A,c){const m={ArrowLeft:[-6,0],ArrowRight:[6,0],ArrowUp:[0,-6],ArrowDown:[0,6]}[c];if(m){A.S.x=cl(A.S.x+m[0],20,130);A.S.y=cl(A.S.y+m[1],20,112)}},
 draw(A,g){px1(g,PAP,0,0,150,134);const{x,y}=A.S,R=25;for(let j=-R;j<R;j++){const w=R+Math.round(Math.sin(j*.35)*1);px1(g,INK,x-w,y+j,w*2,1)}g.save();g.beginPath();g.rect(x-R,y-R,2*R,2*R);g.clip();for(let i=0;i<9;i++)keyPic(g,PAP,i,...this.pos(i));g.restore();for(let i=-R+2;i<R;i+=4)px1(g,PAP,x+i,y-R+2,2,1);
  px1(g,INK,0,134,150,44);px1(g,PAP,38,140,74,32);dith(g,INK,38,140,74,32,(i,j)=>i<3||j<3||i>70||j>28?.5:.06);g.save();g.translate(61,150);g.scale(1.6,1.6);keyPic(g,INK,KTRUE,0,0,1);g.restore()}},
horovod:{t:'Хоровод',p:'Поставь шесть знаков по кругу. Коснись одного, потом другого, и они поменяются.',h:['Начни от пустого места наверху: рядом с ним стоят рисунок и мера.','По кругу от пустого места: рисунок, тепло, запах, бумага, эхо, мера.'],w:150,h2:150,live:1,pause:1800,
 CL:['Рядом с пустым местом стоят рисунок и мера.','Тепло стоит между рисунком и запахом.','Бумага стоит рядом с запахом.','Эхо стоит рядом с мерой.'],
 init:()=>({o:[3,0,2,5,1,4]}),ok:s=>s.o?.length==6&&new Set(s.o).size==6,
 btn:A=>[['Надписи из комнат',()=>{A.ci=((A.ci??-1)+1)%4;A.msg(ZG.horovod.CL[A.ci])}]],
 pos:i=>{const a=-1.5708+(i+1)*.8976;return[75+Math.cos(a)*51,77+Math.sin(a)*51]},
 at(x,y){return[0,1,2,3,4,5].find(i=>{const p=this.pos(i);return Math.hypot(p[0]-x,p[1]-y)<19})},
 down(A,x,y){const i=this.at(x,y);A.dr=i;A.x0=x;A.y0=y;A.mx=null},move(A,x,y){if(A.dr!=null&&Math.hypot(x-A.x0,y-A.y0)>7){A.mx=x;A.my=y}},
 up(A,x,y){const i=this.at(x,y);if(A.mx!=null){if(i!=null&&i!=A.dr)this.sw(A,i,A.dr);A.sel=null}else if(i!=null){if(A.sel==null||A.sel==i){A.sel=A.sel==i?null:i;A.msg(tr('Знак: ')+tr(SG[A.S.o[i]]))}else{this.sw(A,i,A.sel);A.sel=null}}A.dr=null;A.mx=null},
 sw(A,i,j){const o=A.S.o;[o[i],o[j]]=[o[j],o[i]];sfx('gear',.3);const s=o+'';if(s=='4,0,1,5,3,2'||s=='2,3,5,1,0,4'){A.done=1;A.sel=null;A.msg('Все держатся за руки.');A.win()}},
 draw(A,g){ring(g,PAP,75,77,72);ring(g,PAP,75,77,70);for(let i=0;i<5;i++){const a=this.pos(i),b=this.pos(i+1);if(A.done)line(g,PAP,...a,...b,3);else for(let k=0;k<20;k++)if(k%4<2)px1(g,PAP,a[0]+(b[0]-a[0])*k/20,a[1]+(b[1]-a[1])*k/20)}
  for(let k=0;k<26;k++)if((k+(A.t*3|0))%3){const a=k/26*6.283;px1(g,PAP,75+Math.cos(a)*14,26+Math.sin(a)*14)}
  const D=i=>{let[x,y]=A.dr==i&&A.mx!=null?[A.mx,A.my]:this.pos(i);disc(g,INK,x,y,17);disc(g,PAP,x,y,15);if(A.sel==i)ring(g,PAP,x,y,18,2);sign6(g,A.S.o[i],x,y,INK)};for(let i=0;i<6;i++)if(i!=A.dr)D(i);if(A.dr!=null)D(A.dr)}}
});
