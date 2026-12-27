// ===== МЕСТА ГЛАВЫ 1: изба и село =====
// ground рисует землю, props: предметы [картинка, x, y, где нельзя пройти], use: с чем можно поговорить.
const seg=(x,y,L)=>{let m=1e9;for(const[a,b,c,d,w]of L){const vx=c-a,vy=d-b,t=cl(((x-a)*vx+(y-b)*vy)/(vx*vx+vy*vy||1),0,1);m=Math.min(m,Math.hypot(x-a-vx*t,(y-b-vy*t)*1.25)-w)}return m};
const PATHS=[[330,-20,330,250,13],[330,215,330,250,30],[147,176,150,232,10],[150,232,330,240,11],[330,240,319,345,12],[330,240,520,255,11],[500,256,519,452,10],[319,350,430,470,9],[430,470,519,456,9],[210,238,160,395,7],[380,120,440,118,7],[330,130,440,125,8]];
window.PLACES={
 hut:{w:146,h:232,m:150,mus:'hut',name:'Изба',st:.12,d0:1,in0:[73,184],pad:[0,14],way:()=>[73,206],
  hit:(x,y)=>x<12||x>134||y<89||y>(Math.abs(x-73)<8?212:193),
  fx(g){const f=Math.floor(clock*8)%3;g.fillStyle=PAP;g.fillRect(109+f*2,106,3,3+f);smoke(g,122,-20,34,PAP);if(!still)ash(g,PAP)},
  ground(g){const R=(c,x,y,w,h)=>{g.fillStyle=c;g.fillRect(x,y,w,h)},M=150,W=146,H=232;R(INK,0,0,W+2*M,H+2*M);
   // ночь вокруг дома: трава, тропинка, деревья
   g.fillStyle=PAP;for(let i=0;i<620;i++){const x=h2(i,41)*(W+2*M)|0,y=h2(i,42)*(H+2*M)|0,k=h2(i,43);if(Math.abs(x-M-73)<20&&y>M+215)continue;if(k<.5){g.fillRect(x,y,1,2);g.fillRect(x+2,y-1,1,3);g.fillRect(x+4,y,1,2)}else if(k<.8)g.fillRect(x,y,2,1);else{g.fillRect(x,y,3,1);g.fillRect(x+1,y-1,1,1)}}
   g.save();g.translate(M,M);
   for(let y=218;y<H+M;y++)for(let x=20;x<126;x++){const w=13+(y-218)*.16,d=Math.abs(x-73-4*Math.sin(y*.05))/w;if(d<1){const v=(1-ss(218,330,y))*.85*(1-ss(.55,1,d))+.12*(1-ss(.8,1,d));R(ditherDot(x,y,v)?PAP:INK,x,y,1,1)}}
   for(const[n,x,y]of[['tree',-26,70],['tree2',172,96],['tree2',-34,190],['tree',178,206],['tree',-92,130],['tree2',236,150],['tree',18,300],['tree2',132,296],['tree2',30,-30],['tree',128,-44],['tree',-70,-20],['tree2',210,-10]])inv(g,n,x,y);
   // труба и скат крыши
   R(PAP,114,-16,16,34);R(INK,116,-10,12,28);for(let y=-10;y<18;y++)for(let x=116;x<128;x++)if(ditherDot(x,y,.85-.55*ss(118,127,x))&&(y+10)%6)R(PAP,x,y,1,1);R(PAP,112,-18,20,4);
   for(let y=8;y<48;y++){const e=Math.round((48-y)*.34),row=(y-8)>>3,f=(y-8)&7;for(let x=-4+e;x<150-e;x++){const u=x+(row&1)*5,b=Math.floor(u/10),k=h2(b+40,row+3),v=f==7?0:((u%10)+10)%10==0?.06:k>.82?.16:.30+.5*k+.12*(f<2);R(x<-2+e||x>=148-e||y<10?PAP:ditherDot(x,y,v)?PAP:INK,x,y,1,1)}}
   R(PAP,-6,47,158,2);R(INK,-4,49,154,1);
   // стены и пол
   R(PAP,0,50,W,152);R(INK,5,50,136,146);R(PAP,7,50,132,146);g.fillStyle=INK;for(let y=56;y<84;y+=7)g.fillRect(7,y,132,1);g.fillRect(7,82,132,3);
   for(let y=50;y<200;y+=8)for(const x of[0,141]){R(INK,x,y+7,5,1);R(INK,x+2,y+3,1,1)}
   g.fillStyle=INK;for(let y=93;y<196;y+=9){g.fillRect(7,y,132,1);for(let x=(y*37)%44;x<132;x+=44)g.fillRect(7+x,y-9,1,9)}
   for(let y=85;y<196;y++)for(let x=7;x<139;x++){const v=.08*(h2(x>>2,y)>.6)+.24*ss(118,139,x)+.22*ss(97,85,y)+.12*ss(180,196,y);if(ditherDot(x,y,v))g.fillRect(x,y,1,1)}
   // окно в задней стене
   // порог и крыльцо
   R(PAP,0,196,W,8);R(INK,0,199,W,1);R(INK,0,203,W,1);for(let x=6;x<W;x+=17)R(INK,x,196,1,3);R(PAP,62,194,22,10);R(INK,60,194,2,10);R(INK,84,194,2,10);
   for(let i=0;i<3;i++){const y=204+i*6,w=30+i*8;R(INK,73-w/2-1,y,w+2,6);R(PAP,73-w/2,y,w,5);for(let x=0;x<w;x+=1)if(ditherDot(x,i,.10+.10*i))R(INK,73-w/2+x,y+3,1,1)}
   for(const x of[48,98]){R(INK,x-3,184+12,7,28);R(PAP,x-2,197,5,26);R(INK,x-2,203,5,1);R(INK,x+1,204,1,18)}
   // половик
   for(let y=136;y<162;y++)for(let x=42;x<104;x++){const q=Math.hypot((x-73)/30,(y-149)/12);if(q<1){const u=x-73,v=y-149;R(q>.93||q>.70&&q<.78||q<.62&&((Math.abs(u)+Math.abs(v)*2)%10<2)?INK:PAP,x,y,1,1)}}
   g.restore()},
  props:[['shelf',32,88,[-17,-6,34,8]],['mirror',66,88,[-9,-5,18,7],()=>!F.mirror],['mirror2',66,88,[-9,-5,18,7],()=>F.mirror],['stove',115,112,[-18,-26,37,26]],['bed',21,146,[-12,-36,25,36]],['chest',22,170,[-11,-8,22,8]],['table',119,152,[-16,-13,33,13]],['stool',97,150,[-5,-4,10,5]],['hatch',38,192,0],['bucket',114,180,[-4,-3,9,5]],['bucket',128,182,[-4,-3,9,5]]],
  npc:[['sych',86,112]],
  use:[['sych',86,114,20,'Дед Сыч'],['bed',32,140,20,'Кровать'],['shelf',32,94,17,'Полка'],['mirror',66,94,15,'Зеркало'],['stove',115,118,20,'Печь'],['table',117,156,17,'Стол'],['chest',26,172,17,'Сундук'],['hatch',38,188,15,'Люк'],['buckets',120,182,17,'Вёдра']],
  exit(){if(me.y>203)return F.step<2?(me.y=194,()=>say('sych','Куда? Сначала ведро. На улице вёдра тяжелее.')):()=>go('village',147,184)}},
 village:{w:660,h:580,mus:'village',wind:1,name:'Село',pet:1,in0:[147,186],pad:[50,44],way:()=>[147,170],
  hit:(x,y)=>Math.hypot((x-420)/53,(y-505)/27)<1||x<2||y<-6||x>658||y>578,
  fx(g){smoke(g,175,108,40);smoke(g,302,268,46);smoke(g,492,398,30);if(!still)ash(g);g.drawImage(fogs()[Math.floor(clock*5)%2],-60,-60)},
  ground(g){g.fillStyle=PAP;g.fillRect(0,0,660,580);g.fillStyle=INK;
   for(let y=0;y<580;y++)for(let x=0;x<660;x++){const e=seg(x+6*Math.sin(y*.09)+3*Math.sin(x*.21),y+5*Math.sin(x*.07),PATHS);if(e<0){if(ditherDot(x,y,.09+.14*ss(-5,0,e)+.10*(h2(x>>3,y>>2)>.72)))g.fillRect(x,y,1,1)}else if(e<1.2&&h2(x,y)>.35)g.fillRect(x,y,1,1)}
   for(let i=0;i<900;i++){const x=h2(i,1)*660|0,y=h2(i,2)*580|0;if(seg(x,y,PATHS)<5||Math.hypot((x-420)/52,(y-505)/26)<1)continue;const k=h2(i,3);if(k<.55){g.fillRect(x,y,1,2);g.fillRect(x+2,y-1,1,3);g.fillRect(x+4,y,1,2)}else if(k<.8){g.fillRect(x,y,2,1)}else{g.fillRect(x,y,3,1);g.fillRect(x+1,y-1,1,1);g.fillRect(x+5,y+2,2,1)}}
   for(let y=475;y<535;y++)for(let x=360;x<480;x++){const r=Math.hypot((x-420)/50,(y-505)/24)+.05*Math.sin(Math.atan2(y-505,x-420)*7);if(r<1){let v=r>.94?1:r>.80?(y<505?.75:.35):.06;const q=Math.min(Math.abs(Math.sin(x*.13+Math.sin(y*.3)*1.4)),Math.abs(Math.sin(y*.24+Math.sin(x*.17)*1.3)));if(r<.80&&q<.10)v=1;if(ditherDot(x,y,v))g.fillRect(x,y,1,1);else{g.fillStyle=PAP;g.fillRect(x,y,1,1);g.fillStyle=INK}}}},
  props:[['hut',150,170,[-40,-24,80,24]],['bakery',330,335,[-44,-25,88,25]],['cottage',510,445,[-33,-21,66,21]],['forge',520,230,[-34,-26,68,24]],['well',330,215,[-13,-7,26,11]],['oak',150,410,[-9,-6,18,9]],
   ['bench',376,486,[-15,-4,30,6]],['kennel',578,262,[-8,-10,16,12]],['bowl',472,428,0],['grave',410,100,[-6,-3,12,5]],['grave',436,96,[-6,-3,12,5]],['grave',462,100,[-6,-3,12,5]],['grave',424,122,[-6,-3,12,5]],['grave0',450,126,[-4,-2,8,4]],
   ['post',362,264,[-3,-2,6,4]],['cart',430,300,[-15,-8,32,10]],['hay',235,320,[-14,-8,28,11]],['hay',262,336,[-14,-8,28,11]],['barrel',378,332,[-6,-4,12,6]],['barrel',388,338,[-6,-4,12,6]],['bucket',200,176,[-4,-3,9,4]],['rocks',90,300,[-9,-4,20,7]],['rocks',560,350,[-9,-4,20,7]],['rocks',280,470,[-9,-4,20,7]],
   ...[[70,120],[240,100],[270,160],[90,230],[60,380],[90,480],[210,500],[330,520],[540,130],[600,190],[590,420],[560,520],[480,60],[230,410],[620,310],[250,60],[110,70],[380,400],[60,300]].map(([x,y],i)=>[i%2?'tree':'tree2',x,y,[-3,-3,7,5]]),
   ...[0,1,2,3].map(i=>['fence',212+i*20,190,[-10,-2,20,4]]),...[0,1,2].map(i=>['fence',96+i*-20+0,190,[-10,-2,20,4]]),...[0,1,2,3,4].map(i=>['fence',396+i*20,142,[-10,-2,20,4]]),...[0,1,2].map(i=>['fence',562+i*20,452,[-10,-2,20,4]])],
  npc:()=>[['marta',342,350],['tim',358,226],['hob',498,244],['iva',...(F.two==1&&(F.step>=10||CH>1)?[366,482]:[538,458])],['lut',392,482],['dog',586,274]],
  use:[['door',319,340,13,'Дверь пекарни'],['marta',342,354,17,'Охра'],['tim',358,230,18,'Азур'],['hob',498,250,18,'Кобальт'],['anvil',530,238,14,'Наковальня'],['iva',538,462,18,'Сиена'],['lut',392,488,19,'Бакан'],['oak',150,416,19,'Старый дуб'],['dog',586,276,18,'Пёс',()=>!F.dog],['bowl',472,430,14,'Миска'],['stones',424,104,17,'Камни'],['stone',450,130,13,'Маленький камень'],['well',322,226,17,'Колодец'],['post',362,268,13,'Указатель'],['cart',430,304,18,'Телега'],['hay',248,332,20,'Стог'],['cottage',519,450,13,'Окно Сиены']],
  exit(){if(Math.abs(me.x-147)<8&&me.y<175.5&&me.y>168&&me.d==1)return()=>go('hut',73,190);
   if(window.NORTH()&&me.y<34&&Math.abs(me.x-330)<34)return T.north;
   if(fogAt(me.x,me.y)>.985)return()=>T.fog()}}
};
const fogAt=(x,y)=>{const n=7*Math.sin(x*.05)+6*Math.sin(y*.06+x*.02);let d=Math.min(x,660-x,y+8,580-y)+n;if(window.NORTH()&&y<120)d=Math.max(d,70*ss(46,18,Math.abs(x-330)));if(window.EAST?.()&&x>520)d=Math.max(d,70*ss(58,14,Math.abs(y-289))*ss(520,570,x)*ss(664,630,x));return 1-ss(12,72,d)};
