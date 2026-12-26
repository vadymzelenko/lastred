// ===== МЕСТА ГЛАВЫ 2: село, дорога, двор мельницы =====
const ROAD=[[150,836],[150,750],[98,672],[72,596],[128,526],[214,474],[236,404],[180,334],[92,292],[76,214],[140,142],[190,82],[160,-20]],POSTS=[[128,752],[50,592],[258,408],[54,216]];
const rseg=(x,y)=>seg(x+5*Math.sin(y*.08),y,ROAD.slice(1).map((b,i)=>[...ROAD[i],...b,9]));
// где мы на дороге: ближайшая точка и то, что впереди
function roadAt(x,y,ahead){let best=1e9,S=0,at=0;const L=[];ROAD.slice(1).forEach((b,i)=>{const a=ROAD[i],vx=b[0]-a[0],vy=b[1]-a[1],l=Math.hypot(vx,vy),t=cl(((x-a[0])*vx+(y-a[1])*vy)/(l*l),0,1),d=Math.hypot(x-a[0]-vx*t,y-a[1]-vy*t);L.push([a,vx,vy,l,S]);if(d<best){best=d;at=S+t*l}S+=l});const s=Math.min(S-1,at+ahead);for(const[a,vx,vy,l,o]of L)if(s<=o+l){const t=(s-o)/l;return{d:best,x:a[0]+vx*t,y:a[1]+vy*t,s:at}}}
const RN=Uint8Array.from({length:8192},(_,i)=>h2x(i&63,i>>6)*255);
function h2x(x,y){let n=Math.imul(x,374761393)+Math.imul(y,668265263)|0;n=Math.imul(n^n>>>13,1274126177);return((n^n>>>16)&65535)/65535}
let vc=null,vI=null,beat=-9,bx=0,by=0,ptt=0,marks=[],tail=[];
// серое над дорогой: видно рядом с собой и там, куда зовёт барабан
function veil(g){const w=Math.ceil(vw)+2,h=Math.ceil(vh)+2,X0=Math.floor(camx),Y0=Math.floor(camy);if(!vc||vc.width!=w||vc.height!=h){vc=canvas(w,h);vI=vc.getContext('2d').createImageData(w,h)}const D=vI.data,k=clock-beat,op=k<2.3?ss(0,.25,k)*(1-ss(1.5,2.3,k)):0,R0=F.stop?95:35,f=still?0:Math.floor(clock*6)%7,rr=k*62,mx=me.x,my=me.y-9,mdx=(mx+bx)/2,mdy=(my+by)/2;
 for(let y=0,j=0;y<h;y++)for(let x=0;x<w;x++,j+=4){const wx=x+X0,wy=y+Y0,a=Math.hypot(wx-mx,wy-my);let v=ss(R0-8,R0+16,a);if(op>.02){const b=Math.min(Math.hypot(wx-bx,wy-by),Math.hypot(wx-mdx,wy-mdy));v=Math.min(v,1-op*(1-ss(17,33,b)))}if(wy<26)v*=ss(-6,26,wy);
  let on=0,p=0;if(v>0){const n=RN[((wy+f*11)&127)*64+((wx+f*23)&63)]/255;on=n<v*1.02;p=RN[((wy*3+f*7)&127)*64+((wx*5+f*13)&63)]>130}
  if(op>.05&&v>.4){const q=Math.abs(Math.hypot(wx-bx,wy-by)-rr);if(q<1.3||Math.abs(q-9)<.8){on=1;p=0}else if(q<4){on=1;p=1}}
  D[j+3]=on?255:0;if(on){D[j]=p?250:40;D[j+1]=p?250:38;D[j+2]=p?250:35}}
 vc.getContext('2d').putImageData(vI,0,0);g.drawImage(vc,X0,Y0)}
let fg2=null;function yardFog(){if(fg2)return fg2;const W=420,H=430,M=60;fg2=[0,1].map(q=>{const c=canvas(W+2*M,H+2*M),g=c.getContext('2d'),I=g.createImageData(c.width,c.height),D=I.data;for(let y=0;y<c.height;y++)for(let x=0;x<c.width;x++){const wx=x-M,wy=y-M,n=6*Math.sin(wx*.05)+6*Math.sin(wy*.07+wx*.02),d0=Math.min(wx,W-wx,wy,H-wy)+n,d=wy>330?Math.max(d0,70*ss(48,20,Math.abs(wx-210+n*.5))*ss(434,408,wy)):d0,v=1-ss(8,58,d);if(v>0&&(h2(x*3+q*7,y*5+q)<v*1.02||ditherDot(x,y,v))){const j=(y*c.width+x)*4,p=h2(x+q*31,y*2+q*17)>.52;D[j]=p?250:40;D[j+1]=p?250:38;D[j+2]=p?250:35;D[j+3]=255}}g.putImageData(I,0,0);return c});return fg2}
const tuft=(g,x,y,k)=>{if(k<.55){g.fillRect(x,y,1,2);g.fillRect(x+2,y-1,1,3);g.fillRect(x+4,y,1,2)}else if(k<.8)g.fillRect(x,y,2,1);else{g.fillRect(x,y,3,1);g.fillRect(x+1,y-1,1,1);g.fillRect(x+5,y+2,2,1)}};
let dusk=null;
{const V=window.V1=PLACES.village,fx=V.fx;
PLACES.village={...V,in0:[158,200],way:()=>[330,16],
 props:[...V.props,['sack',122,186,[-5,-4,10,5],()=>F.step<8],['barrow',300,352,[-10,-5,24,8],()=>F.step>=8]],
 npc:()=>[['sych',176,190],...V.npc().filter(n=>n[0]!='dog'||!F.dog),...(F.step>=9?[['roman',306,346]]:F.step==8?[['roman',me.x>330?300:316,358]]:[])],
 use:[['sych',176,194,20,'Дед Сыч'],['sack1',122,190,14,'Мешок',()=>F.step<8],['window',128,176,12,'Окно Сыча',()=>F.step>=9],['door',319,340,12,'Дверь пекарни'],['marta',342,354,19,'Марта'],['roman',306,350,17,'Мельник',()=>F.step>=9],['tim',358,230,18,'Тим'],['hob',498,250,18,'Хоб'],['iva',F2iva,0,18,'Ива'],['lut',392,488,19,'Лют'],['oak',150,416,19,'Старый дуб'],['well',322,226,17,'Колодец'],['post',362,268,13,'Указатель'],['stones',424,104,17,'Камни'],['stone',450,130,13,'Маленький камень'],['hay',248,332,20,'Стог'],...V.use.filter(u=>['dog','bowl','anvil','cart','cottage'].includes(u[0]))],
 fx(g){fx.call(this,g);if(F.step>=8){if(!dusk){dusk=canvas(8,8);const q=dusk.getContext('2d');q.fillStyle=INK;for(let y=0;y<8;y++)for(let x=0;x<8;x++)if(ditherDot(x,y,.16))q.fillRect(x,y,1,1)}g.fillStyle=g.createPattern(dusk,'repeat');g.fillRect(-60,-60,780,700)}},
 exit(){if(Math.abs(me.x-147)<8&&me.y<175.5&&me.y>168&&me.d==1)return()=>{me.y=182;return T.hut()};
  if(me.y<18&&Math.abs(me.x-330)<34)return F.step<1?null:F.step>=8?()=>{me.y=44;return T.norest()}:async()=>{await go('road',150,802,1);if(F.step<2){F.step=2;await note('За последним камнем дороги нет. Есть стук. На каждый удар серое вздрагивает и расступается.')}};
  if(fogAt(me.x,me.y)>.985)return()=>T.fog()}};
PLACES.village.use=PLACES.village.use.map(u=>u[0]=='iva'?['iva',0,0,18,'Ива']:u)}
function F2iva(){}
Object.assign(PLACES,{
road:{w:300,h:820,mus:'road',wind:1,name:'Дорога',quiet:1,in0:[150,802],d0:1,pad:[20,0],way:t=>t=='village'?[150,812]:null,flat:[],
 hit:(x,y)=>x<4||x>296||y>818,
 ground(g){g.fillStyle=PAP;g.fillRect(0,0,300,820);g.fillStyle=INK;
  for(let y=0;y<820;y++)for(let x=0;x<300;x++){const e=rseg(x,y);if(e<0){if(ditherDot(x,y,.10+.16*ss(-5,0,e)+.10*(h2(x>>3,y>>2)>.72)-(y<440?.12*(h2(x>>1,y)>.4&&Math.abs(e+5)<3):0)))g.fillRect(x,y,1,1)}else if(e<1.2&&h2(x,y)>.35)g.fillRect(x,y,1,1)}
  for(let i=0;i<460;i++){const x=h2(i,1)*300|0,y=h2(i,2)*820|0;if(rseg(x,y)>4)tuft(g,x,y,h2(i,3))}
  // мука: сперва струйка, потом россыпь
  g.fillStyle=PAP;for(let i=0;i<900;i++){const t=h2(i,11),y=30+t*390,q=roadAt(76+(y<300?20:120),y,0);for(const s of[0]){const w=y<260?14:3,x=ptx(y)+(h2(i,12)-.5)*w*2;g.fillRect(x|0,y|0,2,1)}}
  for(let y=100;y<262;y++)for(let x=20;x<230;x++){const e=rseg(x,y);if(e<9&&!ditherDot(x,y,.04+.10*ss(0,9,e)+.4*ss(236,262,y)))g.fillRect(x,y,1,1)}},
 props:[...POSTS.slice(1).map(([x,y])=>['pole',x,y,[-4,-3,8,5]]),['post',POSTS[0][0]-14,POSTS[0][1],[-3,-2,6,4]],...[[40,700],[220,700],[190,610],[24,520],[270,540],[150,440],[290,330],[110,370],[20,260],[200,240],[250,160],[60,110],[120,60],[250,40]].map(([x,y],i)=>[i%2?'tree':'tree2',x,y,[-3,-3,7,5]]),['rocks',170,680,[-9,-4,20,7]],['rocks',140,250,[-9,-4,20,7]]],
 npc:()=>[],use:[['rpost',POSTS[0][0]-14,POSTS[0][1]+4,15,'Указатель'],['pole2',POSTS[2][0],POSTS[2][1]+4,14,'Столб']],
 under(g){g.fillStyle=INK;for(const[x,y,d]of marks){const o=d>1?[0,2]:[2,0];g.fillRect(x-o[0]-1,y-o[1],d>1?3:2,d>1?1:2);g.fillRect(x+o[0]-1,y+o[1]-1,d>1?3:2,d>1?1:2)}},
 fx(g){if(!still)ash(g);veil(g)},
 tick(dt){POSTS.forEach((p,i)=>{if(i>(F.post||0)&&Math.hypot(me.x-p[0],me.y-p[1])<40)F.post=i});
  if(!F.stop&&clock-beat>2.7){const q=roadAt(me.x,me.y,62);beat=clock;bx=q.x;by=q.y;sfx('drum',.55,cl((q.x-me.x)/45,-1,1))}
  if(me.y<256&&me.y>96){const l=marks.at(-1);if(!l||Math.hypot(l[0]-me.x,l[1]-me.y)>9){marks.push([Math.round(me.x),Math.round(me.y),me.d]);if(marks.length>5){const o=marks[marks.length-6],v=me.d>1?[0,11]:[11,0];if(!o.g)marks.splice(marks.length-6,0,Object.assign([o[0]+v[0],o[1]+v[1],o[2]],{g:1}));o.g=1}if(marks.length>90)marks.shift()}}},
 exit(){if(me.y<8)return async()=>{await go('yard',210,392,1);if(F.step<3)await T.yard1()};if(me.y>814)return()=>go('village',330,42,0);
  if(!F.stop&&roadAt(me.x,me.y,0).d>46)return()=>T.lost();
  if(!F.prints&&me.y<176&&me.y>100)return()=>T.prints()}},
yard:{w:420,h:430,mus:'yard',wind:1,name:'Двор мельницы',quiet:1,in0:[210,380],d0:1,pad:[40,40],way:()=>[210,418],flat:['horse'],
 hit:(x,y)=>x<2||x>418||y<70||y>428,
 ground(g){g.fillStyle=PAP;g.fillRect(0,0,420,430);g.fillStyle=INK;const Y=[[210,450,210,250,13],[210,262,213,190,20],[213,205,276,196,9],[180,250,100,196,8],[190,280,140,322,7],[230,290,340,330,7]];
  for(let y=0;y<430;y++)for(let x=0;x<420;x++){const e=seg(x+5*Math.sin(y*.09),y+4*Math.sin(x*.07),Y);if(e<0){if(ditherDot(x,y,.09+.14*ss(-5,0,e)+.10*(h2(x>>3,y>>2)>.72)-(Math.hypot(x-240,y-205)<60?.10:0)))g.fillRect(x,y,1,1)}else if(e<1.2&&h2(x,y)>.35)g.fillRect(x,y,1,1)}
  for(let i=0;i<420;i++){const x=h2(i,21)*420|0,y=h2(i,22)*430|0;if(seg(x,y,Y)>5)tuft(g,x,y,h2(i,23))}
  // круг, вытоптанный лошадью
  for(let y=100;y<235;y++)for(let x=135;x<300;x++){const r=Math.hypot(x-215,(y-160)*1.5);if(Math.abs(r-66)<5&&ditherDot(x,y,.20))g.fillRect(x,y,1,1)}},
 under(g){},
 props:[['mill',215,170,[-38,-34,76,34]],['wings',215,170,0],['chute',274,184,[-8,-5,24,8]],['sacks',312,196,[-12,-6,24,9]],['stall',88,176,[-22,-28,44,29]],['signs',112,252,[-20,-14,40,18]],['graves',66,318,[-13,-8,26,11]],['letters',142,330,[-15,-7,30,10]],['apple',350,322,[-4,-3,8,5]],['horse',374,336,0,()=>F.norma>1],['barrow',300,262,[-10,-5,24,8],()=>!F.stop||F.step==7],['pole',188,404,[-4,-3,8,5]],['rocks',330,140,[-9,-4,20,7]],['rocks',60,400,[-9,-4,20,7]],...[[40,110],[370,120],[392,230],[28,230],[300,400],[120,410],[130,110]].map(([x,y],i)=>[i%2?'tree':'tree2',x,y,[-3,-3,7,5]])],
 npc:()=>F.step==7?[['roman',282,230]]:[],
 use:[['mdoor',210,176,15,'Дверь'],['chute',278,190,16,'Жёлоб'],['signs',112,256,22,'Вывески'],['graves',66,322,17,'Камни'],['letters',142,336,18,'Письма'],['stall',88,182,20,'Стойло'],['apple',350,328,17,'Яблоня'],['barrow',300,268,17,'Тачка',()=>!F.stop],['ysacks',312,200,17,'Мешки'],['roman',282,234,19,'Мельник',()=>F.step==7]],
 fx(g){if(!F.stop&&!still)for(let i=0;i<26;i++){const t=(clock*.35+h2(i,4))%1,x=240+t*90*h2(i,5)+Math.sin(clock+i)*4,y=150-t*30+h2(i,6)*60;px1(g,(i&1)?PAP:INK,x,y)}if(!still)ash(g);g.drawImage(yardFog()[Math.floor(clock*5)%2],-60,-60)},
 exit(){if(me.y>420)return F.step==7?()=>{me.y=400;return T.home()}:()=>go('road',160,20,0);
  if(Math.abs(me.x-210)<10&&me.y<175&&me.d==1&&F.step>=4&&F.step<7)return()=>{me.y=186;return T.mdoor()};
  if(me.x<16||me.x>404||me.y<84||me.y>404&&Math.abs(me.x-210)>26)return()=>T.yfog()}}
});
const ptx=y=>{let m=0;for(let i=1;i<ROAD.length;i++){const a=ROAD[i-1],b=ROAD[i];if(y<=a[1]&&y>=b[1])m=a[0]+(b[0]-a[0])*(a[1]-y)/(a[1]-b[1])}return m-5*Math.sin(y*.08)};
/* ---- внутри мельницы. # стена, остальное вещи ---- */
const FL1={map:['###########','#####U#####','###M#G#S###','#A.......B#','#####.#####','#S....#...#','###.#.#.#.#','#.......#S#','#.###.###.#','O....S....#','###########'],tex:'plank',mus:'mill',flour:1,lum:1.25,fall:.30,goal:()=>F.lever?'Подняться по лестнице':F.gears?'Открыть решётку двумя рычагами':'Запустить механизм решётки',
 get solid(){return F.lever?'SABMUO':'SABMGUO'},
 things(){const L=[],P={S:['bsacks',.82],A:[F.lever||ce.hold=='A'?'lever2':'lever1',.62],B:[F.lever||ce.hold=='B'?'lever2':'lever1',.62],M:['mech',.86],G:['grate',1],U:['stairs',.98],O:['door',.98]};this.map.forEach((r,y)=>[...r].forEach((c,x)=>{const p=P[c];if(p&&!(c=='G'&&F.lever))L.push([x+.5+(c=='O'?.42:0),y+.5+(c=='M'?.3:c=='G'?.2:0),p[0],p[1],c=='G'?ce.lift||0:0])}));if(!F.fig)L.push([5.5,3.3,'fig1',.80]);return L},
 async step(k){if(k=='5,7'&&!F.fig&&!ce.seen.f){ce.seen.f=1;await T.fig()}if(k=='5,4'&&!F.fig){F.fig=1;sfx('step',.5,.6);await T.figgone()}},
 look(c){return({M:['Механизм',()=>T.mech()],A:['Рычаг',()=>T.hold('A')],B:['Рычаг',()=>T.hold('B')],G:['Решётка',()=>T.grate()],U:F.lever?['Наверх',()=>T.up()]:null,S:['Мешки',()=>T.bags()],O:['Во двор',async()=>{ce.done('out')}]})[c]}};
const FL2={map:['#########','###D#####','#T.....W#','#.......#','#X.....S#','####O####'],tex:'plank',mus:'mill',flour:1,lum:1.45,fall:.22,goal:()=>F.gave?'Войти к мельнику':F.name?'Открыть дверь весами':F.letter?'Сложить имя мельника из обрывков':'Сложить письмо на столе',solid:'TDWXSO',
 things(){const L=[],P={S:['bsacks',.82],T:['table',.60],D:['door',.98],W:['peg',.86],X:['scales',.86],O:['stairs',.9]};this.map.forEach((r,y)=>[...r].forEach((c,x)=>{const p=P[c];if(p)L.push([x+.5+(c=='W'?.2:0),y+.5+(c=='D'?.4:c=='O'?-.3:0),p[0],p[1]])}));return L},
 look(c){return({T:['Стол',()=>T.table()],W:['Полка',()=>T.peg()],X:['Весы',()=>T.scales()],D:['Дверь',()=>T.idoor()],S:['Мешки',()=>T.bags()],O:['Вниз',async()=>{ce.done('down')}]})[c]}};
