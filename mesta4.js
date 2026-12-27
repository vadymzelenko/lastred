// ===== МЕСТА ГЛАВЫ 4: село, опушка, круги, чаща, река, костёр, дорога =====
{const V=window.V1,fx=V.fx,gr=V.ground,EP=[[515,256,570,290,10],[570,290,680,289,12]];
PLACES.village={...V,in0:[158,206],way:()=>[640,288],
 ground(g){gr(g);g.fillStyle=PAP;for(let y=236;y<320;y++)for(let x=512;x<660;x++)if(seg(x,y,EP)<1)g.fillRect(x,y,1,1);g.fillStyle=INK;for(let y=236;y<320;y++)for(let x=512;x<660;x++){const e=seg(x+6*Math.sin(y*.09)+3*Math.sin(x*.21),y+5*Math.sin(x*.07),EP);if(e<0){if(ditherDot(x,y,.09+.14*ss(-5,0,e)))g.fillRect(x,y,1,1)}else if(e<1.2&&seg(x,y,PATHS)>2&&h2(x,y)>.35)g.fillRect(x,y,1,1)}},
 props:[...V.props,['barrow',300,352,[-10,-5,24,8]]],
 npc:()=>[['sych',176,190],...V.npc().filter(n=>n[0]!='dog'||!F.dog),['roman',306,346],...(F.c_yan==2?[['yan',556,250]]:[]),...(F.c_drov==2?[['drov',254,374]]:[])],
 use:[['sych',176,194,20,'Дед Сыч'],['home',147,180,18,'Изба'],['barrow',300,356,13,'Тачка',()=>!F.hobl&&F.c_yan!=2],['roman',306,350,18,'Мельник'],['yan',556,254,18,'Шафран',()=>F.c_yan==2],['drov',254,378,18,'Лесоруб',()=>F.c_drov==2],...V.use],
 fx(g){fx.call(this,g)},
 exit(){if(Math.abs(me.x-147)<8&&me.y<175.5&&me.y>168&&me.d==1)return()=>{me.y=182;return T.home()};
  if(me.x>642&&Math.abs(me.y-289)<34)return()=>T.toLes();
  if(fogAt(me.x,me.y)>.985)return()=>T.fog()}}}
/* ---- белый лес: чистый снег, ни точек, ни теней ---- */
const snow=(g,w,h,sd=0,ink=INK,pap=PAP)=>{g.fillStyle=pap;g.fillRect(0,0,w,h);g.fillStyle=ink;for(let i=0;i<w*h/2600;i++){const x=h2(i,sd+1)*w|0,y=h2(i,sd+2)*h|0,k=h2(i,sd+3);if(k<.35){g.fillRect(x,y,1,2);g.fillRect(x+2,y-1,1,3);g.fillRect(x+4,y,1,2)}else if(k<.7){const n=7+k*12|0;for(let j=0;j<n;j++)g.fillRect(x+j,Math.round(y-Math.sin(j/n*3.14)*2),1,1)}else g.fillRect(x,y,2,1)}};
// ряд деревьев по краю. gaps: проходы [x,y,радиус]
const BR=['br1','br2','br3','br2','fir','br1','br3'];
const rim=(w,h,sd,gaps=[],deep=2)=>{const L=[],put=(x,y,i)=>{x+=(h2(i,sd)-.5)*12;y+=(h2(i,sd+5)-.5)*10;if(gaps.some(([a,b,r])=>Math.hypot(a-x,b-y)<r))return;L.push([BR[h2(i,sd+9)*7|0],Math.round(x),Math.round(y),[-4,-3,8,5]])};let i=0;
 for(let k=0;k<deep;k++){for(let x=6+k*13;x<w;x+=27)put(x,46-k*22,i++);for(let y=70;y<h+10;y+=30){put(8-k*20,y+k*12,i++);put(w-8+k*20,y+k*12,i++)}}for(let x=20;x<w;x+=34)put(x,h+16,i++);return L};
const sled=(g,x,y,a,c=INK)=>{g.fillStyle=c;for(const s of[-1,1]){const u=x+Math.cos(a+1.57)*2.4*s+Math.cos(a)*2*s,v=y+Math.sin(a+1.57)*2.4*s+Math.sin(a)*2*s;g.fillRect(Math.round(u)-1,Math.round(v)-1,2,3)}};
// круги от барабана: видно и слышно, откуда стучат
let drT=0;
const drumTick=(dt,x,y,v=.4)=>{const a=drT;drT+=dt;const q=t=>Math.floor((a-t)/2.4)!=Math.floor((drT-t)/2.4);if(!busy&&(q(0)||q(.42)))sfx('drum',v*(q(0)?1:.7),cl((x-me.x)/120,-.8,.8))};
const drumFx=(g,x,y,R=70)=>{for(const o of[0,.42]){const t=(drT-o)%2.4;if(t<0||t>1.5)continue;const r=6+t*R*.75;g.fillStyle=INK;const n=Math.ceil(r*5);for(let i=0;i<n;i++){const a=i/n*6.2832;if(t>.9&&(i>>2)&1)continue;g.fillRect(Math.round(x+Math.cos(a)*r),Math.round(y+Math.sin(a)*r*.8),o?1:2,o?1:2)}}};
const KR=[1,0,3,0,1]; // куда идти в кругах: 0 север, 1 восток, 2 юг, 3 запад
let yA=0;const yP=()=>[152+Math.cos(yA)*34,322+Math.sin(yA)*24];
Object.assign(PLACES,{
les:{w:480,h:420,mus:'les',wind:1,bg:'#fafafa',nosh:1,name:'Опушка',quiet:1,in0:[34,232],d0:3,pad:[30,34],way:p=>p=='village'?[10,232]:[472,196],flat:[],
 hit:(x,y)=>x<4||x>476||y<62||y>410||x>456&&Math.abs(y-196)>26||x<18&&Math.abs(y-232)>24,
 ground(g){snow(g,480,420);for(let i=0;i<26;i++){const a=i/26*6.283;sled(g,152+Math.cos(a)*34,322+Math.sin(a)*24,a+1.57)}for(let i=0;i<16;i++)sled(g,6+i*15,236+Math.sin(i*.8)*3,0)},
 get props(){return this._p??=[...rim(480,420,3,[[2,232,34],[478,196,34]]),['br1',52,206,[-4,-3,8,5]],['br1',152,322,[-5,-3,10,6]],['dupl',318,186,[-17,-10,34,14]],['brn',392,322,[-5,-3,10,6]],['pen',368,340,[-7,-5,14,8]],['br2',200,150,[-4,-3,8,5]],['br3',250,250,[-4,-3,8,5]],['br1',96,150,[-4,-3,8,5]],['br2',246,376,[-4,-3,8,5]],['br3',412,140,[-4,-3,8,5]],['sugrob',300,320,[-13,-6,26,9]],['brevno',210,214,[-17,-6,34,9]],['fir',142,96,[-10,-5,20,8]],['fir',166,104,[-10,-5,20,8]],['fir',118,102,[-10,-5,20,8]],
  ...[[462,166],[470,182],[461,198],[471,212],[462,226]].map(([x,y],i)=>[BR[i%4],x,y,[-9,-6,18,12],()=>F.step<3])]},
 npc:()=>[...(F.c_yan==2?[]:[['yan',...yP(),[0,2,1,3][Math.floor((yA+.785)/1.5708)&3]]]),...(F.c_drov==2?[]:[['drov',368,346]])],
 use:[['uzel',52,210,16,'Верёвка'],['yan',0,0,20,'Человек'],['drov',368,350,20,'Лесоруб'],['brn',392,326,13,'Зарубки'],['dupl',318,196,24,'Дупло'],['zveri',142,104,26,'Белые кусты']],
 tick(dt){if(!(F.c_yan==2)&&!(near?.[0]=='yan'))yA=(yA+dt*.62)%6.2832;if(F.step==2)drumTick(dt,318,170,.45);if(F.step==3)drumTick(dt,470,196,.3)},
 fx(g){if(!still)ash(g);if(F.step>1&&(F.c_rope||F.c_yan==2)){g.fillStyle=INK;g.fillRect(48,190,9,1);g.fillRect(48,192,9,1);g.fillRect(48,194,9,1);for(let i=0;i<48;i++)g.fillRect(48-i,Math.round(194+Math.sin(i/48*3.14)*9+i*.45),1,1)}if(F.step==2)drumFx(g,320,160);if(F.step==3)drumFx(g,474,190)},
 exit(){if(me.x<9)return()=>T.lesBack();if(me.x>450&&F.step<3)return()=>T.stena();if(me.x>470)return()=>T.dalshe()}},
krug:{w:300,h:280,mus:'les',wind:1,bg:'#fafafa',nosh:1,name:'Белый лес',quiet:1,in0:[150,150],pad:[30,34],way:()=>[0,0],
 hit:(x,y)=>{const gx=Math.abs(x-150)<22,gy=Math.abs(y-140)<22;return x<4||x>296||y<34||y>276||x<20&&!gy||x>280&&!gy||y<62&&!gx||y>262&&!gx},
 ground(g){snow(g,300,280,40+(F.c_k|0)*7)},
 get props(){const k=F.c_k|0,s=11+k*13;if(this.pk!==k){this.pk=k;this.pl=[...rim(300,280,s,[[150,30,30],[150,296,30],[2,140,30],[298,140,30],[150,10,28]]),...[[84,110],[214,116],[92,204],[210,212]].filter((q,i)=>(i+k)%4!=0).map(([x,y],i)=>[BR[(i*3+k)%7],x+(h2(i,s)-.5)*26|0,y+(h2(i,s+1)-.5)*20|0,[-4,-3,8,5]]),...(k==1?[['brn',186,160,[-5,-3,10,6]]]:k==2?[['sugrob',120,166,[-13,-6,26,9]]]:k==3?[['brevno',166,176,[-17,-6,34,9]]]:k==4?[['pen',130,170,[-7,-5,14,8]]]:[])]}return this.pl},
 npc:[],use:[['brn',186,164,14,'Зарубки',()=>F.c_k==1]],
 src:()=>[[150,20],[290,140],[150,266],[10,140]][KR[F.c_k|0]??0],
 tick(dt){drumTick(dt,...this.src(),.35+.09*(F.c_k|0))},
 fx(g){if(!still)ash(g);drumFx(g,...this.src(),62)},
 exit(){const d=me.y<44?0:me.x>288?1:me.y>268?2:me.x<12?3:-1;if(d>=0)return()=>T.krug(d)}},
chasha:{w:420,h:380,mus:'les',wind:1,bg:'#fafafa',nosh:1,name:'Чаща',quiet:1,in0:[40,206],d0:3,pad:[30,34],way:()=>[336,110],
 hit:(x,y)=>x<4||x>404||y<64||y>370||x<18&&Math.abs(y-206)>22,
 ground(g){snow(g,420,380,90);if(F.c_sled)for(let i=0;i<14;i++)sled(g,118+i*10,212+Math.sin(i*.5)*8+i*3,.3)},
 get props(){return this._p??=[...rim(420,380,31,[[2,206,32],[336,70,30]]),['kam',336,112,[-15,-7,30,11]],['ogon0',256,250,[-13,-8,26,12]],['pen',286,262,[-7,-5,14,8]],['br2',190,130,[-4,-3,8,5]],['br1',92,130,[-4,-3,8,5]],['br3',150,300,[-4,-3,8,5]],['br1',330,316,[-4,-3,8,5]],['fir',370,220,[-10,-5,20,8]],['fir',210,330,[-10,-5,20,8]],['brevno',96,290,[-17,-6,34,9]],['sugrob',270,170,[-13,-6,26,9]]]},
 npc:[],use:[['sledy',112,206,26,'Снег'],['pepel',256,258,22,'Кострище'],['kam',336,118,24,'Камень']],
 fx(g){if(!still)ash(g)},
 exit(){if(me.x<10)return()=>T.nazad()}},
reka:{w:420,h:410,mus:'les',wind:1,bg:'#fafafa',nosh:1,name:'Река',quiet:1,in0:[210,388],d0:1,pad:[30,34],way:p=>p=='koster'?[210,30]:[210,400],
 hit:(x,y)=>x<16||x>404||y<34||y>402||y<62&&Math.abs(x-210)>22||y>390&&Math.abs(x-210)>24||y>150&&y<284,
 ground(g){snow(g,420,410,130);const a=x=>156+5*Math.sin(x*.05)+3*Math.sin(x*.13),b=x=>276+5*Math.sin(x*.045+1)+3*Math.sin(x*.11);g.fillStyle=INK;for(let x=0;x<420;x++)g.fillRect(x,Math.round(a(x)),1,Math.round(b(x)-a(x)));g.fillStyle=PAP;for(let i=0;i<9;i++){let x=h2(i,151)*400,y=170+h2(i,152)*90,d=h2(i,153)*6.28;for(let j=0;j<34;j++){x+=Math.cos(d);y+=Math.sin(d)*.6;if(j%9==8)d+=(h2(i,j)-.5)*2;if(y>a(x)+4&&y<b(x)-4)g.fillRect(x|0,y|0,1,1)}}for(let i=0;i<10;i++){const x=h2(i,161)*400|0,y=172+h2(i,162)*84|0,n=10+h2(i,163)*22|0;g.fillRect(x,y,n,1)}for(let x=0;x<420;x++){g.fillRect(x,Math.round(a(x))+3,1,1);if(x%3)g.fillRect(x,Math.round(b(x))-4,1,1)}
  // светлое место у проруби
  g.fillStyle=PAP;for(let k=0;k<200;k++){const t=k/200*6.283;g.fillRect(Math.round(326+Math.cos(t)*17),Math.round(262+Math.sin(t)*8),1,1)}},
 get props(){return this._p??=[...rim(420,410,57,[[210,30,30],[210,426,30],[210,8,28]]),['lodka',92,300,[-22,-8,44,12]],['br2',150,340,[-4,-3,8,5]],['br1',280,350,[-4,-3,8,5]],['br3',330,110,[-4,-3,8,5]],['br1',110,112,[-4,-3,8,5]],['fir',60,356,[-10,-5,20,8]],['sugrob',356,330,[-13,-6,26,9]],['sugrob',160,96,[-13,-6,26,9]]]},
 npc:[],use:[['lodka',92,306,24,'Лодка'],['prorub',326,288,20,'Лёд светится'],['led',210,290,24,'Выйти на лёд',()=>F.step==5],['led2',210,150,20,'Лёд',()=>F.step>5]],
 fx(g){if(!still)ash(g)},
 exit(){if(me.y<42)return()=>T.toKoster();if(me.y>398)return()=>T.nazad()}},
koster:{w:360,h:310,mus:'mirk',wind:1,nosh:1,name:'Костёр',quiet:1,in0:[180,280],d0:1,pad:[30,34],way:()=>[180,20],
 hit:(x,y)=>x<18||x>342||y<66||y>300||y>286&&Math.abs(x-180)>24,
 ground(g){snow(g,360,310,170,PAP,INK)},
 under(g){const b=F.c_ug?92:52,t=still?0:Math.floor(clock*5);g.fillStyle=PAP;for(let y=-72;y<73;y++){const q=1-(y/(b*.72))**2;if(q>0){const w=Math.round(Math.sqrt(q)*b+Math.sin(y*.22+t)*2+Math.sin(y*.09)*3);g.fillRect(180-w,176+y,w*2,1)}}g.fillStyle=INK;for(let i=0;i<14;i++){const x=180+(h2(i,181)-.5)*b*1.4|0,y=176+(h2(i,182)-.5)*b*.9|0;g.fillRect(x,y,3,1)}},
 get props(){return this._p??=[...rim(360,310,71,[[180,330,34]]),['ogon',180,176,[-13,-8,26,12],()=>F.c_ug],['ogon0',180,176,[-13,-8,26,12],()=>!F.c_ug],['brevno',134,180,[-17,-6,34,9]],['brevno',230,182,[-17,-6,34,9]],['br1',92,122,[-4,-3,8,5]],['br3',272,118,[-4,-3,8,5]],['br2',280,246,[-4,-3,8,5]],['br2',84,248,[-4,-3,8,5]]]},
 npc:()=>F.step<7?[['mirk',146,170,3]]:[],use:[['mirk',146,182,28,'Мальчик',()=>F.step<7],['ogon',180,186,20,'Огонь']],
 fx(g){if(!still){ash(g,PAP);g.fillStyle=INK;if(F.c_ug)for(let i=0;i<8;i++){const t=(clock*.5+i/8)%1;g.fillRect(Math.round(180+Math.sin(i*3+clock*2)*6*(1+t)),Math.round(158-t*40),1,1)}}},
 exit(){if(me.y>296)return()=>T.nazad()}},
doroga:{w:300,h:900,mus:'mirk',wind:1,nosh:1,carry:1,bg:'#fafafa',spd:.72,name:'Дорога через лес',quiet:1,in0:[150,868],d0:1,pad:[30,34],way:()=>[150,20],
 hit:(x,y)=>Math.abs(x-150-28*Math.sin(y*.011))>46||y>880||y<8,
 ground(g){snow(g,300,900,210);for(let i=0;i<15;i++){const y=286-i*17,x=150+28*Math.sin(y*.011)+Math.sin(i*.9)*13;g.fillStyle=RED;for(const[a,b,w]of[[1,-2,4],[0,-1,6],[0,0,6],[1,1,4],[2,2,2]])g.fillRect(Math.round(x)+(i&1?a:a-1)+(b>0?(i&1?1:-1):0),Math.round(y)+b,w,1)}},
 get props(){return this._p??=(()=>{const L=[];let i=0;for(let y=-10;y<930;y+=26)for(const s of[-1,1])for(let k=0;k<2;k++){const x=150+28*Math.sin(y*.011)+s*(66+k*34+h2(i,9)*14);L.push([BR[h2(i,3)*7|0],Math.round(x),Math.round(y+h2(i,4)*14),0]);i++}return L})()},
 npc:[],use:[],
 tick(dt){const sl=F.c_d3?0:F.c_d2?.5:1;drW+=dt;const e=F.c_d2?1.15:.62;if(!busy&&sl&&me.mv&&drW>e){drW=0;sfx('drum',.32*sl+.05,.15)}},
 fx(g){if(!still)ash(g)},
 exit(){const y=me.y;if(y<640&&!F.c_d1)return()=>T.d1();if(y<450&&!F.c_d2)return()=>T.d2();if(y<296&&!F.c_d3)return()=>T.d3();if(y<26)return()=>T.kray()}}
});
let drW=0;
