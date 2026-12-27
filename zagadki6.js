// ===== ЗАГАДКИ ГЛАВЫ 6 =====
// Устроены так же, как в zagadki.js.
/* знамя: рисунок 96 на 96, порезан на 16 квадратов */
const ZNM=(()=>{const a=new Uint8Array(9216),s=(x,y,v=1)=>{if(x>=0&&y>=0&&x<96&&y<96)a[y*96+x]=v};for(let y=0;y<96;y++)for(let x=0;x<96;x++){const e=Math.min(x,y,95-x,95-y),u=x-47.5,v=y-40,r=Math.hypot(u,v),t=Math.atan2(v,u);if(e<3||e==6)s(x,y);if(r<24+6*Math.cos(4*t)&&r>5&&Math.abs(Math.sin(2*t+.78))*r>2.2)s(x,y);if(r<3.4)s(x,y);if(Math.abs(u-2*Math.sin(y*.12))<1.6&&v>26&&y<89)s(x,y);if(((u-10)*.75+(y-78)*.65)**2/90+((u-10)*-.65+(y-78)*.75)**2/14<1)s(x,y);if(((u+11)*-.75+(y-74)*.65)**2/90+((u+11)*.65+(y-74)*.75)**2/14<1)s(x,y);if(x>9&&x<20&&y>9&&y<20&&((x+y)%5<2))s(x,y);if(x>75&&x<87&&y>9&&y<20&&((x-y+99)%5<2))s(x,y)}return a})();
const znP=(o,r,x,y)=>{for(let k=0;k<(4-r)%4;k++)[x,y]=[23-y,x];return ZNM[((o>>2)*24+y)*96+(o&3)*24+x]};
/* шов: точки и отрезки */
const SV={n:[[20,104],[120,104],[120,48],[20,48],[70,14],[70,76],[70,136],[142,76]],e:[[0,1],[1,2],[2,3],[3,0],[3,4],[4,2],[0,5],[5,2],[1,5],[5,3],[0,6],[6,1],[1,7],[7,2]]};
/* луч: зеркала, их начальное положение, места, через которые должен пройти свет */
const LU={m:[[5,5],[5,0],[1,2],[4,5],[4,4],[1,0],[4,2],[2,5],[2,4],[0,0]],s:[1,0,0,1,0,1,1,1,1,0],t:[[4,1],[0,5],[3,2],[3,4]],
 go(S){const P=[[-1,5]];let x=-1,y=5,d=[1,0];for(let n=0;n<60;n++){x+=d[0];y+=d[1];P.push([x,y]);if(x<0||y<0||x>5||y>5)return{P,e:x==4&&y==-1};const i=this.m.findIndex(q=>q[0]==x&&q[1]==y);if(i>=0)d=S[i]?[d[1],d[0]]:[-d[1],-d[0]]}return{P,e:false}}};
/* куча древков: отрезки снизу вверх */
const PK=[[46,62,100,92],[50,96,102,60],[122,15,117,120],[142,17,95,86],[70,42,132,114],[96,35,74,116],[106,40,11,86],[15,22,62,122],[99,9,17,54],[53,17,67,99],[73,74,13,135]];
/* сани: фигуры из клеток, доска 5 на 4 */
const SN=[[[0,0],[1,0],[2,0],[0,1]],[[1,0],[2,0],[0,1],[1,1]],[[1,0],[0,1],[1,1],[0,2]],[[1,0],[0,1],[1,1],[1,2]],[[1,0],[0,1],[1,1],[2,1]]],SNH=[[6,92],[54,92],[108,92],[14,134],[70,140]],SNN=['Котёл с ручкой. Он всегда гремел.','Два одеяла и подушка.','Ящик с шестью кружками.','Складной стул. Садились по очереди.','Гармонь. Без неё Томаш никуда не ходил.'];
/* верёвка памяти */
const VR=['Мирк просит взять его с собой. Я клянусь королеве, что верну его домой.','Войско выходит в метель. Флаги идут впереди.','Мирк устал. Я несу его на плечах.','Впереди крик. Я ставлю его на снег и говорю: «Постой здесь».','Он ждёт меня и лепит снежного рыцаря.','Он идёт меня искать и стучит, чтобы я нашёл дорогу.','Стука больше нет. На снегу лежит барабан.'];
const VI=[g=>{const L=(a,b,c,d,w=1)=>line(g,INK,a,b,c,d,w);px1(g,INK,7,19,16,2);L(7,18,7,9);L(22,18,22,9);L(7,9,11,14);L(11,14,15,7);L(15,7,18,14);L(18,14,22,9);disc(g,INK,15,5,1)},
 g=>{for(const x of[6,14,22]){px1(g,INK,x,6,1,18);px1(g,INK,x+1,6,6,5)}for(let i=0;i<24;i+=4)px1(g,INK,3+i,24,2,1)},
 g=>{disc(g,INK,15,7,3);px1(g,INK,12,2,7,3);px1(g,INK,12,10,7,5);disc(g,INK,15,17,3);px1(g,INK,10,20,11,6)},
 g=>{px1(g,INK,14,4,3,12);px1(g,INK,14,18,3,3);for(const s of[-1,1]){line(g,INK,15+s*6,8,15+s*10,5);line(g,INK,15+s*6,12,15+s*11,12);line(g,INK,15+s*6,16,15+s*10,19)}for(let i=0;i<4;i++)px1(g,INK,7+i*5,24+(i&1),3,2)},
 g=>{ring(g,INK,15,20,6);ring(g,INK,15,11,4);px1(g,INK,11,3,9,5);px1(g,INK,10,8,11,1);line(g,INK,20,12,25,8);line(g,INK,10,12,5,15)},
 g=>{line(g,INK,6,5,16,15,2);line(g,INK,24,5,14,15,2);disc(g,INK,6,5,2);disc(g,INK,24,5,2);for(let r=0;r<2;r++)for(let i=-6;i<7;i++)px1(g,INK,15+i,Math.round(20+r*4-Math.sin((i+6)/12*3.14)*3),1,1)},
 g=>{px1(g,INK,5,12,20,2);px1(g,INK,5,23,20,2);px1(g,INK,5,12,1,12);px1(g,INK,24,12,1,12);for(let i=0;i<4;i++)line(g,INK,6+i*5,13+(i&1)*10,11+i*5,23-(i&1)*10);line(g,PAP,12,12,17,13,2);line(g,INK,4,6,12,8,2)}];
const vP=i=>i<4?[7+i*35,16]:[24+(i-4)*35,56],vH=i=>i<4?[7+i*35,104]:[24+(i-4)*35,138];
Object.assign(window.ZG,{
znamya:{t:'Знамя',p:'Коснись куска, чтобы повернуть его. Потяни кусок на другой, чтобы поменять их местами.',h:['Начни с углов и каймы: двойная линия всегда идёт по самому краю.','В середине цветок с четырьмя лепестками, под ним стебель и два листа. Полосатые углы наверху.'],w:112,h2:112,pause:1500,
 init(){const o=[...Array(16).keys()],r=o.map(()=>0);for(const[a,b]of[[0,15],[5,10],[2,13],[6,9],[3,4],[7,8]])[o[a],o[b]]=[o[b],o[a]];return{o,r:r.map((v,i)=>[1,2,3,1,0,3,2,1,2,1,3,0,1,2,3,2][i])}},ok:s=>s.o?.length==16&&s.r?.length==16&&new Set(s.o).size==16,
 good(s,i){for(let y=0;y<24;y+=1)for(let x=0;x<24;x+=1)if(znP(s.o[i],s.r[i],x,y)!=znP(i,0,x,y))return 0;return 1},
 at:(x,y)=>x<8||y<8||x>103||y>103?-1:((y-8)/24|0)*4+((x-8)/24|0),
 down(A,x,y){A.i=this.at(x,y);A.x=A.x0=x;A.y=A.y0=y},move(A,x,y){A.x=x;A.y=y},
 up(A,x,y){const i=A.i,j=this.at(x,y),S=A.S;A.i=-1;if(i==null||i<0)return;if(j<0)return;if(i==j){S.r[i]=(S.r[i]+1)%4;sfx('step',.25)}else{[S.o[i],S.o[j]]=[S.o[j],S.o[i]];[S.r[i],S.r[j]]=[S.r[j],S.r[i]];sfx('paper',.3)}let n=0;for(let k=0;k<16;k++)n+=this.good(S,k);if(n==16){A.fin=1;A.msg('На знамени цветок.');A.win()}else A.msg(tr('На своих местах: ')+n+'/16')},
 draw(A,g){const S=A.S,dg=A.i>=0&&Math.hypot(A.x-A.x0,A.y-A.y0)>5?A.i:-1,D=(k,X,Y)=>{px1(g,PAP,X,Y,24,24);g.fillStyle=INK;for(let y=0;y<24;y++)for(let x=0;x<24;x++)if(znP(S.o[k],S.r[k],x,y))g.fillRect(X+x,Y+y,1,1);if(!A.fin)frame(g,X,Y,24,24,INK)};
  for(let k=0;k<16;k++)if(k!=dg)D(k,8+(k&3)*24,8+(k>>2)*24);if(dg>=0){const X=Math.round(A.x)-12,Y=Math.round(A.y)-12;frame(g,8+(dg&3)*24,8+(dg>>2)*24,24,24);D(dg,X,Y);frame(g,X-1,Y-1,26,26)}}},
shov:{t:'Одна нитка',p:'Сшей все куски одной ниткой. Веди от точки к точке. По каждой линии можно пройти только один раз.',h:['Из большинства точек выходит чётное число линий. Начни с одной из двух, где оно нечётное.','Начни с правой нижней точки большого квадрата, закончи в правой верхней.'],w:156,h2:150,pause:1400,
 init:()=>({p:[]}),ok:s=>Array.isArray(s.p)&&s.p.every(v=>v>=0&&v<8),
 ed:(a,b)=>SV.e.findIndex(([x,y])=>x==a&&y==b||x==b&&y==a),
 us(s){const u=new Set;for(let i=1;i<s.p.length;i++)u.add(this.ed(s.p[i-1],s.p[i]));return u},
 btn:A=>[['Шаг назад',()=>{A.S.p.pop();A.redraw()}],['Начать сначала',()=>{A.S.p=[];A.redraw()}]],
 hit(A,x,y,R=15){const S=A.S;let b=-1,m=R;SV.n.forEach(([a,c],i)=>{const d=Math.hypot(a-x,c-y);if(d<m){m=d;b=i}});if(b<0)return;const l=S.p.at(-1);if(l==null){S.p.push(b);tone(330,.3,.08);return}if(l==b)return;const e=this.ed(l,b);if(e<0||this.us(S).has(e))return;S.p.push(b);tone(330+S.p.length*22,.3,.08);
  const u=this.us(S);if(u.size==SV.e.length){A.fin=1;A.msg('Сшито. Нитки хватило ровно до конца.');A.win()}else if(!SV.e.some(([p,q],i)=>!u.has(i)&&(p==b||q==b)))A.msg(tr('Тупик. Не сшито линий: ')+(SV.e.length-u.size));else A.msg(tr('Сшито: ')+u.size+'/'+SV.e.length)},
 down(A,x,y){this.hit(A,x,y,20)},move(A,x,y){this.hit(A,x,y,10)},
 draw(A,g){const u=this.us(A.S);px1(g,PAP,0,0,156,150);SV.e.forEach(([a,b],i)=>{const[x,y]=SV.n[a],[p,q]=SV.n[b],n=Math.hypot(p-x,q-y);if(u.has(i)){line(g,INK,x,y,p,q,2);const dx=(p-x)/n,dy=(q-y)/n;for(let k=9;k<n-6;k+=7){const X=x+dx*k,Y=y+dy*k;line(g,INK,X-dy*3,Y+dx*3,X+dy*3,Y-dx*3,1)}}else for(let k=0;k<n;k+=5)px1(g,INK,x+(p-x)*k/n,y+(q-y)*k/n,2,1)});
  SV.n.forEach(([x,y],i)=>{disc(g,INK,x,y,5);disc(g,PAP,x,y,A.S.p.at(-1)==i?0:3);if(A.S.p.at(-1)==i&&!A.fin)ring(g,INK,x,y,8,1)})}},
luch:{t:'Луч',p:'Коснись зеркала, чтобы повернуть его. Луч должен пройти через все четыре стекла и выйти наверх, в метель.',h:['Иди от конца: луч выходит наверху, в пятом столбце. Откуда он может туда прийти?','Свет идёт вверх, вправо, вниз, вправо, потом вверх по правому краю, влево по верхнему, вниз, вправо и наружу.'],w:150,h2:160,live:1,pause:1700,
 init:()=>({s:LU.s.slice()}),ok:s=>s.s?.length==10,
 down(A,x,y){const X=(x-9)/22|0,Y=(y-16)/22|0,i=LU.m.findIndex(q=>q[0]==X&&q[1]==Y);if(i<0)return;A.S.s[i]^=1;sfx('gear',.25);const r=LU.go(A.S.s),n=LU.t.filter(t=>r.P.some(p=>p+''==t+'')).length;if(r.e&&n==4){A.fin=1;A.msg('Луч ушёл в метель.');A.win()}else A.msg(r.e?tr('Луч выходит наверх, но стёкол на пути: ')+n+'/4':tr('Стёкол светится: ')+n+'/4')},
 draw(A,g){const C=(x,y)=>[9+x*22+11,16+y*22+11],r=LU.go(A.S.s);for(let y=0;y<6;y++)for(let x=0;x<6;x++)px1(g,PAP,C(x,y)[0],C(x,y)[1],1,1);frame(g,7,14,136,136);px1(g,INK,9+4*22+4,14,14,1);px1(g,INK,7,16+5*22+4,1,14);
  for(let i=1;i<r.P.length;i++){const a=C(...r.P[i-1]),b=C(...r.P[i]);line(g,PAP,a[0],a[1],b[0],b[1],3)}
  for(let i=0;i<5;i++){const n=r.P.length-1,k=((A.t*7+i*n/5)%n),j=k|0,f=k-j,a=C(...r.P[j]),b=C(...r.P[j+1]);px1(g,INK,a[0]+(b[0]-a[0])*f,a[1]+(b[1]-a[1])*f,1,1)}
  LU.t.forEach(t=>{const[x,y]=C(...t),on=r.P.some(p=>p+''==t+'');disc(g,on?PAP:INK,x,y,7);ring(g,PAP,x,y,7,1);if(on){ring(g,INK,x,y,4,1);px1(g,INK,x,y,1,1)}});
  LU.m.forEach(([a,b],i)=>{const[x,y]=C(a,b);px1(g,INK,x-9,y-9,19,19);frame(g,x-9,y-9,19,19);A.S.s[i]?line(g,PAP,x-6,y-6,x+6,y+6,3):line(g,PAP,x-6,y+6,x+6,y-6,3)});
  px1(g,PAP,0,16+5*22+3,6,16);for(let i=0;i<4;i++){const y=(A.t*9+i*4)%14;px1(g,PAP,9+4*22+5+i*3,12-y,1,2)}}},
palochki:{t:'Древки',p:'Снимай древки по одному, только те, что лежат сверху. Под ними есть что-то маленькое.',h:['Смотри на пересечения: верхнее древко идёт сплошной полосой, у нижнего видны разрывы.','Начни с древка, которое уходит из середины влево вниз. Ошибка возвращает последнее снятое.'],w:150,h2:150,live:1,pause:1700,
 init:()=>({n:[]}),ok:s=>Array.isArray(s.n)&&s.n.every(v=>v>1&&v<PK.length),
 top(s,i){for(let j=i+1;j<PK.length;j++)if(!s.n.includes(j)&&X([PK[i][0],PK[i][1]],[PK[i][2],PK[i][3]],[PK[j][0],PK[j][1]],[PK[j][2],PK[j][3]]))return j;return-1},
 down(A,x,y){const S=A.S;let b=-1,m=9;for(let i=2;i<PK.length;i++){if(S.n.includes(i))continue;const[a,c,d,e]=PK[i],vx=d-a,vy=e-c,t=cl(((x-a)*vx+(y-c)*vy)/(vx*vx+vy*vy),0,1),q=Math.hypot(x-a-vx*t,y-c-vy*t);if(q<m-(b>=0?0:0)&&q<=m){m=q;b=i}}if(b<0)return;const j=this.top(S,b);
  if(j<0){S.n.push(b);A.fl=[b,A.t];sfx('step',.4);if(S.n.length==PK.length-2){A.fin=1;A.msg('Барабанные палочки.');A.win()}else A.msg(tr('Снято: ')+S.n.length+'/'+(PK.length-2))}
  else{A.sh=[j,A.t];sfx('hit',.25);if(S.n.length){S.n.pop();A.msg('Сверху лежит другое. Одно древко упало обратно.')}else A.msg('Сверху лежит другое.')}},
 st(g,L,w,c1,c2,o=[0,0]){const[a,b,c,d]=L;line(g,c2,a+o[0],b+o[1],c+o[0],d+o[1],w+4);line(g,c1,a+o[0],b+o[1],c+o[0],d+o[1],w)},
 draw(A,g){const S=A.S;for(let i=0;i<2;i++){this.st(g,PK[i],3,PAP,INK);disc(g,PAP,PK[i][0],PK[i][1],5);disc(g,INK,PK[i][0],PK[i][1],2)}
  for(let i=2;i<PK.length;i++){if(S.n.includes(i))continue;const q=A.sh&&A.sh[0]==i&&A.t-A.sh[1]<.5?Math.sin(A.t*50)*1.6:0;this.st(g,PK[i],5,PAP,INK,[q,0]);const[a,b,c,d]=PK[i],n=Math.hypot(c-a,d-b);if(A.sh&&A.sh[0]==i&&A.t-A.sh[1]<.8)line(g,INK,a,b,c,d,1);else for(let k=8;k<n;k+=17)px1(g,INK,a+(c-a)*k/n,b+(d-b)*k/n,2,1)}
  if(A.fl&&A.t-A.fl[1]<.35){const t=(A.t-A.fl[1])/.35;this.st(g,PK[A.fl[0]],5,PAP,INK,[0,-t*150])}}},
verevka:{t:'Верёвка памяти',p:'Разложи узелки так, как шёл тот день. Коснись узелка, чтобы вспомнить, потом места на верёвке.',h:['Сначала клятва в тронном зале, в конце тишина и барабан на снегу.','Клятва, флаги, мальчик на плечах, крик, снежный рыцарь, палочки, барабан.'],w:150,h2:172,pause:1700,
 init:()=>({p:Array(7).fill(null),o:[4,1,6,3,0,5,2]}),ok:s=>s.p?.length==7&&s.o?.length==7,
 btn:A=>[['Проверить',()=>{const S=A.S;if(S.p.includes(null))return A.msg('Не все узелки на верёвке.');const n=S.p.filter((v,i)=>v==i).length;if(n==7){A.fin=1;A.msg('Весь день, от клятвы до тишины.');A.win();A.redraw()}else{sfx('step',.4);A.msg(tr('На своём месте: ')+n+'/7')}}]],
 down(A,x,y){const S=A.S,In=([a,b])=>x>=a-1&&x<a+32&&y>=b-1&&y<b+32;for(let i=0;i<7;i++)if(In(vP(i))){if(A.sel!=null){const old=S.p.indexOf(A.sel),was=S.p[i];if(old>=0)S.p[old]=was;S.p[i]=A.sel;A.sel=null;sfx('step',.3)}else if(S.p[i]!=null){A.sel=S.p[i];A.msg(VR[A.sel])}return}
  for(let i=0;i<7;i++)if(In(vH(i))){const k=S.o[i];if(S.p.includes(k)){if(A.sel!=null&&A.sel==k)return;if(A.sel!=null&&S.p.includes(A.sel)){S.p[S.p.indexOf(A.sel)]=null;A.sel=null}return}A.sel=k;A.msg(VR[k]);sfx('paper',.2);return}},
 draw(A,g){const S=A.S,K=(k,[x,y])=>{px1(g,PAP,x,y,31,29);g.save();g.translate(x,y);VI[k](g);g.restore();if(A.sel==k){frame(g,x-2,y-2,35,33);frame(g,x-3,y-3,37,35)}};
  for(let x=0;x<150;x++){px1(g,PAP,x,10+Math.round(Math.sin(x*.12)*1.5),1,2);if(x>8&&x<142)px1(g,PAP,x,50+Math.round(Math.sin(x*.12+1)*1.5),1,2)}
  for(let i=0;i<7;i++){const[x,y]=vP(i);disc(g,PAP,x+15,y-5,3);if(S.p[i]==null){for(let k=0;k<31;k+=4){px1(g,PAP,x+k,y,2,1);px1(g,PAP,x+k,y+28,2,1)}for(let k=0;k<29;k+=4){px1(g,PAP,x,y+k,1,2);px1(g,PAP,x+30,y+k,1,2)}px1(g,PAP,x+15,y+14,1,1)}else K(S.p[i],[x,y])}
  px1(g,PAP,0,94,150,1);S.o.forEach((k,i)=>{if(!S.p.includes(k))K(k,vH(i))})}},
sani:{t:'Сани',p:'Сложи вещи так, чтобы на санях не осталось пустого места. Тяни их пальцем.',h:['Котёл с ручкой ставь в левый верхний угол.','Одеяла сразу справа от котла, ящик под котлом слева, стул у правого края.'],w:150,h2:176,pause:1500,
 init:()=>({p:Array(5).fill(null)}),ok:s=>s.p?.length==5&&s.p.every(v=>v==null||v.length==2),
 pos(A,i){if(A.i==i)return[A.x-A.dx,A.y-A.dy];const p=A.S.p[i];return p?[30+p[0]*18,8+p[1]*18]:SNH[i]},
 down(A,x,y){for(let i=4;i>=0;i--){const[a,b]=this.pos(A,i),s=A.S.p[i]?18:12;if(SN[i].some(([u,v])=>x>=a+u*s-3&&x<a+u*s+s+3&&y>=b+v*s-3&&y<b+v*s+s+3)){A.i=i;const k=18/s;A.dx=(x-a)*k;A.dy=(y-b)*k+10;A.x=x;A.y=y;A.S.p[i]=null;A.msg(SNN[i]);return}}},
 move(A,x,y){A.x=x;A.y=y},
 up(A){const i=A.i;if(i==null||i<0)return;const[a,b]=this.pos(A,i);A.i=-1;const X=Math.round((a-30)/18),Y=Math.round((b-8)/18),oc=new Set;A.S.p.forEach((p,j)=>{if(p)SN[j].forEach(([u,v])=>oc.add((p[0]+u)+','+(p[1]+v)))});if(SN[i].every(([u,v])=>{const p=X+u,q=Y+v;return p>=0&&q>=0&&p<5&&q<4&&!oc.has(p+','+q)})){A.S.p[i]=[X,Y];sfx('step',.4);if(A.S.p.every(Boolean)){A.fin=1;A.msg('Влезло всё.');A.win()}}},
 draw(A,g){frame(g,28,6,94,76);for(let y=0;y<4;y++)for(let x=0;x<5;x++)px1(g,PAP,30+x*18+8,8+y*18+8,2,2);line(g,PAP,18,86,128,86,2);line(g,PAP,128,86,138,74,2);
  const D=i=>{const[a,b]=this.pos(A,i),s=A.S.p[i]||A.i==i?18:12,H=(u,v)=>SN[i].some(q=>q[0]==u&&q[1]==v);SN[i].forEach(([u,v])=>{const x=Math.round(a+u*s),y=Math.round(b+v*s);px1(g,PAP,x,y,s,s);g.fillStyle=INK;if(!H(u-1,v))px1(g,INK,x,y,1,s);if(!H(u+1,v))px1(g,INK,x+s-1,y,1,s);if(!H(u,v-1))px1(g,INK,x,y,s,1);if(!H(u,v+1))px1(g,INK,x,y+s-1,s,1);const c=s>>1;
    if(i==0)px1(g,INK,x+3,y+3,s-6,s-6);if(i==1)for(let k=3;k<s-2;k+=4)px1(g,INK,x+2,y+k,s-4,1);if(i==2){line(g,INK,x+3,y+3,x+s-4,y+s-4);line(g,INK,x+s-4,y+3,x+3,y+s-4)}if(i==3)ring(g,INK,x+c,y+c,s/2-4,1);if(i==4)for(let k=3;k<s-2;k+=3)px1(g,INK,x+k,y+3,1,s-6)})};for(let i=0;i<5;i++)if(i!=A.i)D(i);if(A.i>=0)D(A.i)}}
});
