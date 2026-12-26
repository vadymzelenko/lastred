// ===== МЕСТА ГЛАВЫ 3: село, монастырь, красильня =====
{const V=window.V1,fx=V.fx;let dk=null;const late=()=>F.step>=7;
PLACES.village={...V,in0:[158,206],way:()=>[330,16],
 props:[...V.props,['barrow',300,352,[-10,-5,24,8]]],
 npc:()=>[...(late()?[]:[['sych',176,190]]),...V.npc().filter(n=>n[0]!='dog'||!F.dog),['roman',306,346]],
 use:[['sych',176,194,20,'Дед Сыч',()=>!late()],['home',147,180,18,'Войти в избу',late],['barrow',300,356,13,'Тачка',()=>!F.hobl],['roman',306,350,18,'Мельник'],...V.use],
 fx(g){fx.call(this,g);if(late()){if(!dk){dk=canvas(8,8);const q=dk.getContext('2d');q.fillStyle=INK;for(let y=0;y<8;y++)for(let x=0;x<8;x++)if(ditherDot(x,y,.20))q.fillRect(x,y,1,1)}g.fillStyle=g.createPattern(dk,'repeat');g.fillRect(-60,-60,780,700)}},
 exit(){if(Math.abs(me.x-147)<8&&me.y<175.5&&me.y>168&&me.d==1)return()=>{me.y=182;return T.home()};
  if(me.y<18&&Math.abs(me.x-330)<34)return()=>{if(F.step<2||late()){me.y=44;return T.nogo()}return T.toAbbey()};
  if(fogAt(me.x,me.y)>.985)return()=>T.fog()}}}
Object.assign(PLACES,{
abbey:{w:420,h:430,mus:'abbey',wind:1,name:'Монастырь',quiet:1,in0:[210,380],d0:1,pad:[40,40],way:()=>[210,418],flat:['church','slab','slab2'],
 hit:(x,y)=>x<2||x>418||y<152||y>428,
 ground(g){g.fillStyle=PAP;g.fillRect(0,0,420,430);g.fillStyle=INK;const Y=[[210,450,212,205,13],[212,300,110,268,8],[212,280,300,262,8],[330,215,330,330,16],[214,215,214,165,30]];
  for(let y=0;y<430;y++)for(let x=0;x<420;x++){const e=seg(x+5*Math.sin(y*.09),y+4*Math.sin(x*.07),Y);if(e<0){if(ditherDot(x,y,.08+.14*ss(-5,0,e)+.10*(h2(x>>3,y>>2)>.72)))g.fillRect(x,y,1,1)}else if(e<1.2&&h2(x,y)>.35)g.fillRect(x,y,1,1)}
  // плиты пола в церкви
  g.fillStyle=PAP;g.fillRect(166,158,98,46);g.fillStyle=INK;for(let r=0;r<5;r++){g.fillRect(166,158+r*11,98,1);for(let c=0;c<6;c++){const x=166+c*20+(r&1)*10;if(x<264)g.fillRect(x,158+r*11,1,11);if(h2(c,r+5)>.62)for(let j=1;j<11;j++)for(let i=1;i<20;i++)if(x+i<264&&ditherDot(x+i,158+r*11+j,.22))g.fillRect(x+i,158+r*11+j,1,1)}}
  for(let i=0;i<420;i++){const x=h2(i,31)*420|0,y=h2(i,32)*430|0;if(seg(x,y,Y)>5&&!(Math.abs(x-215)<62&&y>100&&y<210))tuft(g,x,y,h2(i,33))}
  // пепел и битый камень
  for(let i=0;i<70;i++){const x=120+h2(i,41)*200|0,y=150+h2(i,42)*90|0;g.fillStyle=INK;g.fillRect(x,y,2,1);if(i%5==0){g.fillRect(x-1,y-1,4,3);g.fillStyle=PAP;g.fillRect(x,y-1,2,1)}}},
 props:[['church',215,185,[-60,-34,120,18]],['cwall',0,0,0,()=>false],['slab',215,190,0,()=>F.step<4],['slab2',215,190,[-14,-5,28,9],()=>F.step>=4],['wl',154,186,[-1,-20,14,36],()=>1],['wr',264,186,[-1,-20,14,36],()=>1],['wc',181,196,[-5,-6,10,8],()=>1],['wd',249,200,[-5,-6,10,8],()=>1],
  ['bell',95,262,[-20,-6,40,9]],['bed1',332,212,[-23,-9,46,15]],['bed2',332,256,[-23,-9,46,15]],['bed3',332,300,[-23,-9,46,15]],
  ['saint',60,335,[-8,-6,16,10]],['saint',378,352,[-8,-6,16,10]],['saint',150,372,[-8,-6,16,10]],['cross',118,318,[-5,-3,10,5]],['cross',142,322,[-5,-3,10,5]],['cross',128,340,[-5,-3,10,5]],
  ['cwall',86,186,[-26,-4,52,7]],['cwall',352,176,[-26,-4,52,7]],['cwall',270,392,[-26,-4,52,7]],['bench',284,262,[-15,-4,30,6]],
  ...[[40,220],[30,290],[392,250],[386,300],[60,400],[110,410],[330,400]].map(([x,y],i)=>[i%2?'tree':'tree2',x,y,[-3,-3,7,5]]),['rocks',290,212,[-9,-4,20,7]],['rocks',190,240,0]],
 npc:()=>[['monk',284,258]],
 use:[['slab',215,192,17,'Плита в полу',()=>F.step<4],['down',215,192,19,'Вниз, в красильню',()=>F.step>=4],['bellu',95,268,22,'Колокол'],['bed1',332,216,24,'Грядка'],['bed2',332,260,24,'Грядка'],['bed3',332,304,24,'Грядка'],['monk',284,262,20,'Монах'],['st1',60,339,16,'Статуя'],['st2',378,356,16,'Статуя'],['st3',150,376,16,'Статуя'],['crosses',130,330,18,'Кресты']],
 fx(g){if(!still)ash(g);g.drawImage(yardFog()[Math.floor(clock*5)%2],-60,-60)},
 exit(){if(me.y>420)return()=>F.step==6?T.evening():go('village',330,42,0);
  if(me.x<16||me.x>404||me.y>404&&Math.abs(me.x-210)>26)return()=>T.yfog3()}}
});
/* ---- красильня. Цифры это чаны, V последний чан, D дверь с хороводом, F фреска, P полка, O лестница ---- */
const VN=['teplo','zapah3','mera','eho','izraz','chern'],vats=()=>VN.reduce((a,k)=>a+(F['c_'+k]?1:0),0);
const VNM=['Чан со знаком солнца','Чан со знаком дыма','Чан со знаком черпака','Чан со знаком волн','Чан со знаком двоих','Чан со знаком листа'];
const FL3={map:['###########','####...####','####.V.####','#####D#####','#1.......4#','###.#F#.###','#2.......5#','###.#P#.###','#3.......6#','#####O#####','###########'],tex:'stone',mus:'dye',lum:.98,fall:.34,
 get solid(){return F.c_door?'123456VFPO':'123456VFPOD'},goal:()=>F.step>=6?'Подняться наверх':F.c_door?'Заглянуть в последний чан':vats()>5?'Открыть дверь с хороводом':tr('Разгадать чаны: ')+vats()+'/6',
 things(){const L=[];this.map.forEach((r,y)=>[...r].forEach((c,x)=>{const n=+c;if(n)L.push([x+.5,y+.5,F['c_'+VN[n-1]]?'vat1':'vat',.72]);if(c=='V')L.push([x+.5,y+.5,'bigvat',.62]);if(c=='D')L.push([x+.5,y+.4,'hdoor',.98,ce.lift||(F.c_door?1:0)]);if(c=='F')L.push([x+.5,y+.86,F.c_fres?'fresco1':'fresco',.92],[x+.5,y+.12,F.c_fres?'fresco1':'fresco',.92]);if(c=='P')L.push([x+.5,y+.86,'shelf',.92],[x+.5,y+.12,'shelf',.92]);if(c=='O')L.push([x+.5,y+.3,'stairs',.95])}));if(vats()>3&&!F.c_fig)L.push([5.5,8.35,'fig1',.80]);return L},
 async step(k){const[x,y]=k.split(',').map(Number);if(vats()>3&&!F.c_fig&&y==8&&Math.abs(x-5)<3){await T.figure()}},
 look(c,k){const n=+c;if(n)return[VNM[n-1],()=>T.vat(n-1)];return({V:['Последний чан',()=>T.last()],D:F.c_door?null:['Дверь',()=>T.ringdoor()],F:['Фреска',()=>T.fresco()],P:['Полка',()=>T.shelf3()],O:['Наверх',async()=>{ce.done('up')}]})[c]}};
