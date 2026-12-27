// ===== ЗАГАДКИ ГЛАВЫ 4 =====
// Устроены так же, как в zagadki.js.
/* ритмы: время каждого удара в долях */
const RT4=[[0,2,4],[0,1,2,4],[0,2,3,4,6],[0,1,2,4,5,6]],BU=330;
/* следы: кривые от нижнего края к деревьям */
const SL4={run:(P)=>{const L=[];for(let i=0;i<P.length-1;i++){const a=P[Math.max(0,i-1)],b=P[i],c=P[i+1],d=P[Math.min(P.length-1,i+2)];for(let k=0;k<24;k++){const t=k/24,q=n=>.5*(2*b[n]+(c[n]-a[n])*t+(2*a[n]-5*b[n]+4*c[n]-d[n])*t*t+(3*b[n]-a[n]-3*c[n]+d[n])*t*t*t);L.push([q(0),q(1)])}}return L}};
const TRL=[[1,[[84,176],[96,150],[70,128],[44,112],[50,86],[88,74],[112,56],[105,34]]],[0,[[30,176],[36,146],[66,132],[104,118],[124,92],[96,66],[62,56],[45,34]]],[2,[[128,176],[118,148],[92,136],[60,120],[26,92],[34,62],[18,34]]],[3,[[6,120],[34,132],[80,104],[78,78],[66,62],[75,34]]]].map(([k,P])=>[k,SL4.run(P)]);
const TRE=[15,45,75,105,135],TTR=3;
/* звери: многоугольники */
const AN=[
 {n:'Сова.',p:[[24,20],[27,15],[30,18],[36,18],[39,15],[42,20],[43,28],[41,37],[36,42],[30,42],[25,37],[23,28]],e:[[29,24],[37,24]]},
 {n:'Заяц.',p:[[112,132],[109,120],[111,111],[114,120],[117,112],[120,121],[125,126],[134,127],[141,133],[142,141],[136,144],[116,144],[111,140]],e:[[115,128]]},
 {n:'Лиса.',p:[[8,120],[13,110],[17,117],[23,117],[28,111],[30,121],[39,124],[48,122],[58,112],[63,116],[60,126],[50,134],[49,143],[44,143],[42,135],[29,135],[27,143],[22,143],[21,132],[14,128]],e:[[16,121],[24,121]]},
 {n:'Волк.',p:[[96,60],[99,46],[105,54],[115,54],[121,46],[124,60],[122,71],[116,79],[110,86],[104,79],[98,71]],e:[[104,64],[116,64]]},
 {n:'Лошадь. У неё на шее бирка.',p:[[50,58],[56,52],[60,47],[64,53],[70,62],[75,76],[88,78],[100,79],[106,86],[108,100],[106,118],[101,118],[101,102],[96,98],[82,98],[81,118],[76,118],[75,99],[68,90],[63,74],[56,70],[50,67]],e:[[58,58]]}
];
const inP=(P,x,y)=>{let r=false;for(let i=0,j=P.length-1;i<P.length;j=i++){const[a,b]=P[i],[c,d]=P[j];if((b>y)!=(d>y)&&x<(c-a)*(y-b)/(d-b)+a)r=!r}return r};
/* лёд */
const ICR=['2,9','5,8','7,8','4,5','1,0','6,9','3,5','6,0','0,5','5,4','3,3'],ICX=5,ICD=[[0,-1],[1,0],[0,1],[-1,0]];
Object.assign(window.ZG,{
baraban:{t:'Барабан',p:'Послушай ритм и повтори его. Касайся дерева, когда огонёк доходит до точки.',h:['Точки на верёвке показывают удары. Близкие точки это быстрые удары, далёкие это пауза.','Смотри на огонёк, а не на дерево. Он начинает бежать после твоего первого удара.'],w:150,h2:160,live:1,pause:1400,
 init:()=>({r:0}),ok:s=>s.r>=0&&s.r<RT4.length,
 play(A){A.m='слушай';A.t0=A.t+.6;A.n=0},
 btn:A=>[['Послушать ещё раз',()=>{ZG.baraban.play(A);A.msg('Слушай.')}]],
 down(A){if(A.fin)return;const RT=this.RT||RT4,R=RT[A.S.r];if(A.m=='слушай')return A.msg('Сначала дослушай.');A.hit=A.t;sfx('drum',.55);
  if(A.m=='ждём'){A.m='мы';A.t0=A.t;A.n=1;A.ok=[1];return}
  const now=(A.t-A.t0)*1000,q=R.findIndex((b,i)=>!A.ok[i]&&Math.abs(b*BU-now)<BU*.49);if(q<0)return this.bad(A,'Лишний удар.');A.ok[q]=1;if(R.every((b,i)=>A.ok[i])){A.S.r++;if(A.S.r>=RT.length){A.S.r=RT.length-1;A.fin=1;A.msg('Лес отвечает.');A.win()}else{A.msg('Верно. Он стучит дальше.');A.m='пауза';A.t0=A.t+.9}}},
 bad(A,t){sfx('step',.4);A.m='пауза';A.t0=A.t+1.1;A.msg(t+'')},
 key(A,c){if(c=='Space'||c=='Enter')this.down(A)},
 draw(A,g){const RT=this.RT||RT4,R=RT[A.S.r];if(!A.m)this.play(A);const el=(A.t-A.t0)*1000;
  if(A.m=='пауза'&&el>0){this.play(A);A.msg('Слушай.')}
  if(A.m=='слушай'){while(A.n<R.length&&el>=R[A.n]*BU){sfx('drum',.5);A.him=A.t;A.n++}if(el>R.at(-1)*BU+500){A.m='ждём';A.msg('Теперь ты.')}}
  if(A.m=='мы'){const i=R.findIndex((b,i)=>!A.ok[i]);if(i>=0&&el>R[i]*BU+BU*.52)this.bad(A,'Пропущен удар.')}
  // мальчик за берёзами
  px1(g,PAP,0,0,150,62);for(const[x,w]of[[14,9],[40,7],[108,7],[132,10]]){px1(g,INK,x-1,0,1,62);px1(g,INK,x+w,0,1,62);for(let k=0;k<6;k++)px1(g,INK,x+(h2(x,k)*w*.5|0),5+k*10+h2(k,x)*5,w*.45,2)}
  spr(g,'mirk_0_0',75,56);const hm=A.him!=null?A.t-A.him:9;if(hm<.6)for(const k of[0,.12])if(hm>k)ring(g,INK,75,42,12+(hm-k)*60);
  // верёвка с точками
  const X=b=>14+b*(122/Math.max(6,R.at(-1)));for(let x=8;x<143;x++)px1(g,PAP,x,76+Math.round(Math.sin(x*.4)*.6),1,1);R.forEach((b,i)=>{const on=A.m=='мы'?A.ok[i]:A.m=='слушай'?i<A.n:0;disc(g,INK,X(b),76,6);disc(g,PAP,X(b),76,5);if(!on)disc(g,INK,X(b),76,3)});
  if((A.m=='мы'||A.m=='слушай')&&el>=0){const x=X(Math.min(el/BU,R.at(-1)+.4));px1(g,PAP,x-1,66,3,4);px1(g,PAP,x,64,1,2)}
  for(let i=0;i<RT.length;i++){frame(g,57+i*10,86,7,7);if(i<A.S.r||A.fin)px1(g,PAP,59+i*10,88,3,3)}
  // дупло: сюда стучим
  const q=A.hit!=null?A.t-A.hit:9,z=q<.12?2:0;for(let y=98;y<160;y++){const w=38+((y-98)/62)**2*16+Math.sin(y*.3)*1;px1(g,PAP,75-w,y,w*2,1)}for(let i=0;i<16;i++){const x=42+h2(i,3)*66,y=100+h2(i,4)*56;if(Math.hypot(x-75,(y-128)*.8)>25)px1(g,INK,x,y,5+h2(i,5)*7,2)}
  for(let y=-24;y<25;y++){const w=Math.sqrt(1-(y/24.5)**2)*(17+z);px1(g,INK,75-w,128+y,w*2,1)}if(q<.5)for(const k of[0,.1])if(q>k)ring(g,PAP,75,128,3+(q-k)*34);if(A.m=='ждём'&&(A.t*2|0)&1)ring(g,PAP,75,128,9)}},
sledy:{t:'Следы',p:'Води тенью от плаща по снегу. Найди следы сапог и коснись дерева, к которому они ведут.',h:['Сапоги оставляют две длинные отметины рядом. Заяц оставляет три точки, птица крестики, волк круглые лапы.','Сапоги начинаются внизу посередине, уходят влево и только потом поворачивают направо, к четвёртому дереву.'],w:150,h2:180,pause:1500,live:1,
 init:()=>({x:75,y:150}),ok:s=>s.x>=0&&s.y>=0,
 down(A,x,y){A.x0=x;A.y0=y;A.mv=0;A.dx=A.S.x-x;A.dy=A.S.y-y;if(Math.hypot(A.dx,A.dy)>30)A.far=1;else A.far=0},
 move(A,x,y){if(Math.hypot(x-A.x0,y-A.y0)>5)A.mv=1;if(!A.mv)return;if(A.far)A.dx=A.dy=0;A.S.x=cl(x+A.dx,8,142);A.S.y=cl(y+A.dy,30,172)},
 key(A,c){const m={ArrowLeft:[-6,0],ArrowRight:[6,0],ArrowUp:[0,-6],ArrowDown:[0,6]}[c];if(m){A.S.x=cl(A.S.x+m[0],8,142);A.S.y=cl(A.S.y+m[1],30,172)}if(c=='Enter'||c=='Space')this.up(A,A.S.x,20)},
 up(A,x,y){if(A.mv){A.mv=0;return}if(y>36){A.S.x=cl(x,8,142);A.S.y=cl(y,30,172);return}const i=TRE.reduce((b,t,k)=>Math.abs(t-x)<Math.abs(TRE[b]-x)?k:b,0);if(i==TTR){A.fin=1;sfx('chime',.3);A.msg('Сапоги. Он прошёл здесь.');A.win()}else{sfx('step',.3);A.msg(['Сюда вышел волк. Мальчика здесь не было.','К этому дереву прискакал заяц.','Здесь топталась птица и улетела.','','Возле этого дерева снег чистый.'][i])}},
 foot(g,k,x,y,a,i,c){const s=i&1?1:-1,ca=Math.cos(a),sa=Math.sin(a);if(k==1){const u=x-sa*2.6*s,v=y+ca*2.6*s;line(g,c,u-ca*2.2,v-sa*2.2,u+ca*2,v+sa*2,2);px1(g,INK,u-ca*.8,v-sa*.8)}
  if(k==0){px1(g,c,x-sa*2,y+ca*2);px1(g,c,x+sa*2,y-ca*2);px1(g,c,x+ca*4,y+sa*4,2,1)}if(k==2){disc(g,c,x-sa*2*s,y+ca*2*s,1.4);px1(g,c,x-sa*2*s+ca*3,y+ca*2*s+sa*3)}if(k==3){line(g,c,x-2,y,x+2,y);line(g,c,x,y-2,x,y+2)}},
 draw(A,g){px1(g,PAP,0,0,150,180);const{x,y}=A.S,R=23;for(let j=-R;j<=R;j++){const w=Math.sqrt(R*R-j*j)+Math.sin(j*.5+A.t*2)*1.2;px1(g,INK,x-w,y+j,w*2,1)}
  for(const[k,L]of TRL)for(let i=0,n=0;i<L.length-1;i+=k==1?6:k==0?9:7,n++){const[u,v]=L[i];const inn=Math.hypot(u-x,v-y)<R-3;if(!inn&&!(A.fin&&k==1))continue;const a=Math.atan2(L[i+1][1]-v,L[i+1][0]-u);this.foot(g,k,u,v,a,n,inn?PAP:INK)}
  TRE.forEach((t,i)=>{px1(g,INK,t-5,0,1,32);px1(g,INK,t+5,0,1,32);px1(g,PAP,t-4,0,9,33);px1(g,INK,t-4,32,9,1);for(let k=0;k<4;k++)px1(g,INK,t-4+(h2(i,k)*5|0),3+k*7+h2(k,i)*3,4,2)});
  for(let i=0;i<8;i++){const u=h2(i,41)*140,v=44+h2(i,42)*130;if(Math.hypot(u-x,v-y)>R+4){px1(g,INK,u,v,1,2);px1(g,INK,u+2,v-1,1,3);px1(g,INK,u+4,v,1,2)}}}},
tropa:{t:'Тропа',p:'Закрой глаза, и тропа появится. Запомни её и пройди. Когда смотришь прямо, её не видно.',h:['Видно только кусок до следующего камня. Запоминай повороты, а не клетки: вверх, вправо, вверх.','Глаза можно закрывать сколько угодно раз. После двух ошибок подряд следующий шаг загорится сам.'],w:150,h2:176,live:1,pause:1200,
 init:()=>{const W=6;let x=RNG(1,4);const P=[[x,6]];let y=6;while(y>0){const d=Math.random()<.5?-1:1,n=RNG(1,3);for(let k=0;k<n;k++){if(x+d<0||x+d>=W)break;x+=d;P.push([x,y])}y--;P.push([x,y]);if(Math.random()<.35&&y>0){y--;P.push([x,y])}}return{p:P.map(q=>q[1]*6+q[0]),i:0}},
 ok:s=>Array.isArray(s.p)&&s.p.length>6&&s.p.length<40&&s.p.every(v=>v>=0&&v<42)&&s.i>=0&&s.i<s.p.length,
 seg:s=>{const n=Math.max(1,Math.round(s.p.length/6)),z=Math.ceil(s.p.length/n);return[z,Math.min(s.p.length-1,(Math.floor(s.i/z)+1)*z)]},
 btn:A=>[['Закрыть глаза',()=>{A.sh=A.t+2.6;A.er=0;A.msg('Темно. И в темноте видно тропу.')}]],
 down(A,x,y){if(A.fin)return;if(A.sh>A.t){A.sh=0;return}const c=Math.floor((x-6)/23),r=Math.floor((y-8)/23);if(c<0||c>5||r<0||r>6)return;const S=A.S,q=r*6+c,a=S.p[S.i],n=S.p[S.i+1];if(q==a)return;
  if(q==n){S.i++;A.er=0;sfx('step',.4);if(S.i==S.p.length-1){A.fin=1;A.msg('Тропа ведёт дальше сама.');A.win()}else if(S.i%this.seg(S)[0]==0){sfx('chime',.2);A.msg('Камень. Закрой глаза ещё раз.')}else A.msg('Тропа под ногами.');return}
  const d=Math.abs((a%6)-c)+Math.abs((a/6|0)-r);if(d!=1)return A.msg('Иди по одному шагу.');sfx('sack',.4);A.er=(A.er||0)+1;A.bad=[q,A.t];A.msg('Здесь глубокий снег. Тропа не тут.')},
 key(A,c){const m={ArrowLeft:[-1,0],ArrowRight:[1,0],ArrowUp:[0,-1],ArrowDown:[0,1]}[c];if(m){const a=A.S.p[A.S.i];this.down(A,6+23*(a%6+m[0])+11,8+23*((a/6|0)+m[1])+11)}if(c=='Space')this.btn(A)[0][1]()},
 draw(A,g){A.er??=0;if(A.sh==null){A.sh=A.t+3.2}const S=A.S,dark=A.sh>A.t&&!A.fin,[z,to]=this.seg(S),pos=q=>[6+23*(q%6),8+23*(q/6|0)];px1(g,dark?INK:PAP,0,0,150,176);
  for(let r=0;r<7;r++)for(let c=0;c<6;c++){const q=r*6+c,[x,y]=pos(q),k=S.p.indexOf(q),fg=dark?PAP:INK;
   if(dark){if(k>=S.i&&k<=to){px1(g,PAP,x+1,y+1,21,21);if(k==to){disc(g,INK,x+11,y+11,6);disc(g,PAP,x+11,y+11,4)}}else px1(g,PAP,x+11,y+11,1,1)}
   else{px1(g,fg,x+11,y+11,1,1);if(k>=0&&k<=S.i&&k<S.i){sled(g,x+11,y+14,-1.57)}if(k>0&&k%z==0||k==S.p.length-1){disc(g,INK,x+11,y+11,6);disc(g,PAP,x+11,y+11,4.4);px1(g,INK,x+9,y+11,5,1)}
    if(A.er>1&&k==S.i+1&&(A.t*3|0)&1)frame(g,x+2,y+2,19,19,INK);if(A.bad&&A.bad[0]==q&&A.t-A.bad[1]<.7){line(g,INK,x+6,y+6,x+16,y+16,2);line(g,INK,x+16,y+6,x+6,y+16,2)}}}
  const[x,y]=pos(S.p[S.i]);if(dark){disc(g,INK,x+11,y+11,5);disc(g,PAP,x+11,y+11,3)}else spr(g,'knight_1_0',x+11,y+21)}},
led:{t:'Лёд',p:'Проведи пальцем в сторону, куда оттолкнуться. Доберись до прохода на другом берегу.',h:['Проход наверху, над шестой колонкой. Чтобы попасть в него, нужно ехать вверх именно по ней.','Начало пути: вверх, влево, вниз, вправо, вверх. Потом снова влево, вниз, вправо.'],w:150,h2:172,live:1,pause:1100,
 init:()=>({x:4,y:9}),ok:s=>s.x>=0&&s.x<9&&s.y>=0&&s.y<10&&!ICR.includes(s.x+','+s.y),
 btn:A=>[['На берег',()=>{if(A.an)return;A.S.x=4;A.S.y=9;A.redraw()}]],
 go(A,d){if(A.an||A.fin)return;const S=A.S;let x=S.x,y=S.y;for(;;){const a=x+ICD[d][0],b=y+ICD[d][1];if(b==-1&&a==ICX&&d==0){y=-1.4;break}if(a<0||b<0||a>8||b>9||ICR.includes(a+','+b))break;x=a;y=b}A.d=[1,3,0,2][d];const n=Math.abs(x-S.x)+Math.abs(y-S.y);if(!n){sfx('step',.3);return A.msg('Здесь упираешься сразу.')}A.an=[S.x,S.y,x,y,A.t,n*.055+.08];sfx('sift',.35);A.tr=(A.tr||[]).slice(-14);A.tr.push([S.x,S.y,x,y])},
 down(A,x,y){A.x0=x;A.y0=y},up(A,x,y){let u=x-A.x0,v=y-A.y0;if(Math.hypot(u,v)<8){const S=A.S;u=x-(3+S.x*16+8);v=y-(10+S.y*16+8)}if(Math.hypot(u,v)<6)return;this.go(A,Math.abs(u)>Math.abs(v)?u>0?1:3:v>0?2:0)},
 key(A,c){const d=['ArrowUp','ArrowRight','ArrowDown','ArrowLeft'].indexOf(c);if(d>=0)this.go(A,d)},
 draw(A,g){const S=A.S,X=x=>3+x*16+8,Y=y=>10+y*16+8;px1(g,PAP,0,0,150,172);px1(g,INK,3,10,144,160);px1(g,INK,X(ICX)-8,0,16,10);
  for(let i=0;i<9;i++){let x=8+h2(i,71)*130,y=16+h2(i,72)*146,a=h2(i,73)*6;for(let k=0;k<12;k++){x+=Math.cos(a);y+=Math.sin(a);if(x>5&&x<145&&y>12&&y<168)px1(g,PAP,x,y)}}
  for(const[a,b,c,d]of A.tr||[])line(g,PAP,X(a),Y(b)+4,X(c),Math.max(2,Y(d)+4));
  for(const r of ICR){const[a,b]=r.split(',').map(Number),x=X(a),y=Y(b);disc(g,PAP,x,y+1,7);disc(g,INK,x,y+1,5.6);disc(g,PAP,x-1,y-1,4.4);px1(g,INK,x+1,y+1,3,1)}
  let x=S.x,y=S.y;if(A.an){const[a,b,c,d,t,L]=A.an,p=Math.min(1,(A.t-t)/L);x=a+(c-a)*p;y=b+(d-b)*p;if(p>=1){A.an=null;S.x=c;S.y=d;sfx('step',.4);if(d<0){S.x=4;S.y=9;A.fin=[c,d];A.msg('Берег!');A.win()}else A.msg('Стоп.')}}if(A.fin)[x,y]=A.fin;
  const n='knight_'+(A.d??1)+'_0',s=IMG[n];disc(g,PAP,X(x),Y(y)-3,10);spr(g,n,X(x),Y(y)+6)}},
zveri:{t:'Белые звери',p:'В белом лесу спрятались пять зверей. Найди и коснись каждого.',h:['Ищи глаза. Две точки рядом почти всегда чьи-то.','Сова наверху слева, волк справа между стволами, лиса внизу слева, заяц внизу справа. Самый большой зверь стоит посередине.'],w:150,h2:150,live:1,pause:2000,
 init:()=>({f:[0,0,0,0,0]}),ok:s=>s.f?.length==5,
 down(A,x,y){let i=AN.findIndex((a,k)=>k<4&&inP(a.p,x,y));if(i<0&&inP(AN[4].p,x,y))i=4;if(i<0){sfx('step',.2);return A.msg('Просто снег и ветки.')}if(A.S.f[i])return A.msg(AN[i].n);A.S.f[i]=1;A.hi=[i,A.t];sfx('chime',.25);const n=A.S.f.reduce((a,b)=>a+b);A.msg(AN[i].n);if(n==5)A.win()},
 bg(){const c=canvas(150,150),g=c.getContext('2d');px1(g,PAP,0,0,150,150);const T=(x,w,sd)=>{px1(g,INK,x-1,0,1,150);px1(g,INK,x+w,0,1,150);px1(g,PAP,x,0,w,150);for(let k=0;k<15;k++)px1(g,INK,x+(h2(sd,k)>.5?0:w*.5|0),2+k*10+h2(k,sd)*6,w*.5,2)};
  const br=(x,y,a,l,w)=>{const X2=x+Math.cos(a)*l,Y2=y+Math.sin(a)*l;line(g,INK,x,y,X2,Y2,w);if(l>9){br(x+Math.cos(a)*l*.5,y+Math.sin(a)*l*.5,a-.6,l*.5,1);br(x+Math.cos(a)*l*.7,y+Math.sin(a)*l*.7,a+.6,l*.4,1)}};
  for(const[x,y,a,l]of[[8,40,-1,26],[20,60,-.7,30],[56,30,-2.3,24],[60,44,-.8,20],[90,40,-2.2,26],[92,28,-.9,20],[132,40,-2.3,24],[134,66,-2.5,18],[128,96,-.7,16],[44,96,-2.4,16],[60,18,-.5,22],[86,60,-.6,14],[4,90,-.7,20],[146,110,-2.4,20]])br(x,y,a,l,1);
  T(6,8,1);T(52,7,2);T(88,8,3);T(128,9,4);for(let i=0;i<9;i++){const x=h2(i,21)*130,y=100+h2(i,22)*46;for(let k=0;k<16;k++)px1(g,INK,x+k,y-Math.sin(k/16*3.14)*3)}for(let i=0;i<16;i++){const x=h2(i,31)*146,y=94+h2(i,32)*54;px1(g,INK,x,y,1,3);px1(g,INK,x+2,y-1,1,4);px1(g,INK,x+4,y,1,3)}
  AN.forEach((a,i)=>{this.fill(g,PAP,a);a.p.forEach((p,k)=>{const q=a.p[(k+1)%a.p.length];const L=Math.hypot(q[0]-p[0],q[1]-p[1]);for(let t=0;t<L;t++)if(h2(k*7+i,t/3|0)>.22)px1(g,INK,p[0]+(q[0]-p[0])*t/L,p[1]+(q[1]-p[1])*t/L)})});
  // стволы поверх зверей, чтобы прятали
  T(66,5,7);px1(g,INK,117,118,1,32);AN.forEach((a,i)=>{for(const[x,y]of a.e)px1(g,INK,x,y,2,2)});return c},
 fill(g,c,a){for(let y=0;y<150;y++)for(let x=0;x<150;x++)if(inP(a.p,x+.5,y+.5))px1(g,c,x,y)},
 draw(A,g){A.bg??=this.bg();g.drawImage(A.bg,0,0);A.fl??=[];AN.forEach((a,i)=>{if(!A.S.f[i])return;if(!A.fl[i]){const c=canvas(150,150);this.fill(c.getContext('2d'),INK,a);A.fl[i]=c}g.drawImage(A.fl[i],0,0);for(const[x,y]of a.e)px1(g,PAP,x,y,2,2);if(i==4){line(g,PAP,61,72,72,66);px1(g,PAP,63,75,5,6);px1(g,INK,65,77,1,2)}});
  for(let i=0;i<5;i++){px1(g,PAP,103+i*9,2,8,8);frame(g,103+i*9,2,8,8,INK);if(A.S.f[i])px1(g,INK,105+i*9,4,4,4)}}},
ugli:{t:'Угли',p:'Коснись угля, чтобы подуть. Он и его соседи меняются: тёмные разгораются, яркие гаснут. Зажги все семь.',h:['Каждый уголь нужен не больше одного раза. Подуть дважды на один и тот же всё равно что не дуть.','Подсказка появилась: подуй на угли, вокруг которых мигает кольцо.'],w:150,h2:150,live:1,pause:1600,
 nb:i=>i==6?[0,1,2,3,4,5,6]:[i,(i+1)%6,(i+5)%6,6],
 init(){let c,k=0;do{c=[1,1,1,1,1,1,1];const s=[0,1,2,3,4,5,6].sort(()=>Math.random()-.5).slice(0,3);for(const i of s)for(const j of this.nb(i))c[j]^=1}while(c.reduce((a,b)=>a+b)>4&&k++<40);return{c}},ok:s=>s.c?.length==7,
 sol(c){for(let n=0;n<8;n++)for(let m=0;m<128;m++){const s=[0,1,2,3,4,5,6].filter(i=>m>>i&1);if(s.length!=n)continue;const q=[...c];for(const i of s)for(const j of this.nb(i))q[j]^=1;if(q.every(v=>v))return s}return[]},
 btn:A=>[['Начать сначала',()=>{A.S.c=ZG.ugli.init().c;A.redraw()}]],
 pos:i=>i==6?[75,78]:[75+Math.cos(i*1.0472-1.5708)*42,78+Math.sin(i*1.0472-1.5708)*40],
 down(A,x,y){const i=[0,1,2,3,4,5,6].find(i=>{const p=this.pos(i);return Math.hypot(p[0]-x,p[1]-y)<20});if(i==null)return A.msg('Дуй на уголь, а не мимо.');for(const j of this.nb(i))A.S.c[j]^=1;A.b=[i,A.t];sfx('sift',.3);const n=A.S.c.reduce((a,b)=>a+b);if(n==7){A.fin=A.t;sfx('fire',.4);A.msg('Огонь поднялся.');A.win()}else A.msg(tr('Горят: ')+n+'/7')},
 draw(A,g){const c=A.S.c;for(let i=0;i<14;i++){const a=i/14*6.283;disc(g,PAP,75+Math.cos(a)*67,78+Math.sin(a)*64,8);disc(g,INK,75+Math.cos(a)*67,78+Math.sin(a)*64,6.6);px1(g,PAP,72+Math.cos(a)*67,74+Math.sin(a)*64,4,1)}
  const hint=$('pzp').textContent==tr(this.h[1])||A.sh;if(hint)A.sh=1;const S=A.sh?this.sol(c):[];
  for(let i=0;i<7;i++){const[x,y]=this.pos(i);const R=17,on=c[i];for(let j=-R;j<=R;j++)for(let u=-R;u<=R;u++){const a=Math.atan2(j,u),r=Math.hypot(u,j),q=14.5+2*Math.sin(a*3+i*2)+1.2*Math.sin(a*5+i);if(r<q){let v=r>q-1.4?1:0;if(on)v=r>q-3?1:Math.abs(Math.sin(u*.42+i)+Math.sin(j*.5+i*2))<.20?0:1;else if(Math.abs(Math.sin(u*.42+i)+Math.sin(j*.5+i*2))<.12)v=1;px1(g,v?PAP:INK,x+u,y+j)}}
   if(on&&!still)for(let k=0;k<4;k++){const t=(A.t*.9+k*.25+i*.13)%1;px1(g,PAP,x+Math.sin(k*5+A.t*3)*6,y-14-t*12,2,2)}if(S.includes(i)&&(A.t*3|0)&1&&!A.fin)ring(g,PAP,x,y,19,2)}
  if(A.b&&A.t-A.b[1]<.45){const[x,y]=this.pos(A.b[0]),t=(A.t-A.b[1])/.45;for(let k=0;k<3;k++)ring(g,PAP,x,y,6+t*26+k*3)}}}
});
