// ===== МЕСТА ГЛАВЫ 6: край поля, метель, дорога, тихое место =====
// из старых мест к полю ведёт дворец
{const N=['kray','metel','tropa','tiho'];for(const[k,to]of[['village','vorota'],['vorota','ulica'],['ulica','ploshad'],['ploshad',null]]){const w=PLACES[k].way;PLACES[k].way=p=>N.includes(p)?to?w.call(PLACES[k],to):[280,166]:w.call(PLACES[k],p)}}
// три места того дня и пять шлемов
const MS={1:[170,236],2:[770,530],3:[700,140]},SH6=[[96,560],[312,628],[628,652],[838,300],[566,60]];
// флажок: полотно показывает, куда идти
const flazh=(g,x,y,a,k=0)=>{g.fillStyle=INK;g.fillRect(x,y-21,2,22);g.fillRect(x-3,y,8,1);const c=Math.cos(a),s=Math.sin(a)*.7;for(let i=0;i<14;i++){const h=Math.max(1,Math.round((14-i)*.55)),w=still?0:Math.sin(clock*7-i*.55+x+k)*i*.16,X=Math.round(x+1+c*i),Y=Math.round(y-17+s*i+w);g.fillRect(X,Y-h/2|0,1,h);if(Math.abs(c)<.5)g.fillRect(X+1,Y-h/2|0,1,h)}};
const ryad=(...P)=>P.slice(0,-1).map(([x,y],i)=>[x,y,Math.atan2(P[i+1][1]-y,P[i+1][0]-x)]);
const FL6=[...ryad([436,700],[466,640],[438,580],[462,520],[438,462],[450,392]),...ryad([396,372],[340,346],[288,314],[232,276],[170,236]),...ryad([506,402],[566,424],[626,454],[684,486],[726,512],[770,530]),...ryad([496,336],[546,292],[596,246],[644,196],[700,140])],
 FL7=ryad([434,330],[468,268],[436,206],[464,144],[438,84],[450,10]);
/* белая мгла: за кругом r вокруг рыцаря ничего не видно */
const mgla=(g,r)=>{const cx=me.x,cy=me.y-12,q=Math.floor(clock*9);g.fillStyle=PAP;const X0=Math.floor(camx)-2,X1=Math.ceil(camx+vw)+2;for(let y=Math.floor(camy)-1;y<camy+vh+2;y++){const d=(y-cy)/.86;let w=Math.abs(d)<r?Math.sqrt(r*r-d*d):0;if(w){w+=h2(y,q)*7-3.5;const a=Math.round(cx-w),b=Math.round(cx+w);if(a>X0)g.fillRect(X0,y,a-X0,1);if(b<X1)g.fillRect(b,y,X1-b,1)}else g.fillRect(X0,y,X1-X0,1)}
 // снег летит вбок
 g.fillStyle=INK;for(let i=0;i<46;i++){const s=70+h2(i,3)*70,x=((h2(i,1)*vw+clock*s-camx*.98)%vw+vw)%vw+camx,y=((h2(i,2)*vh+clock*12-camy)%vh+vh)%vh+camy;g.fillRect(Math.round(x),Math.round(y),4+(i&3),1)}};
const dyh=()=>{if(F.step>12)return 999;if(F.step>9)return 118;const t=clock%8.5;return 46+88*ss(5,6.4,t)*(1-ss(7.7,8.5,t))};
/* следы рыцаря на снегу */
let FT=[],ftd=0,ftp=null;
const sledy6=()=>{if(!ftp||Math.hypot(me.x-ftp[0],me.y-ftp[1])>60){ftp=[me.x,me.y];FT=[]}const d=Math.hypot(me.x-ftp[0],me.y-ftp[1]);if(d>8){const a=Math.atan2(me.y-ftp[1],me.x-ftp[0]),s=(ftd^=1)?1:-1;FT.push([me.x+Math.cos(a+1.57)*2.6*s,me.y+1+Math.sin(a+1.57)*2*s,clock]);ftp=[me.x,me.y];if(FT.length>90)FT.shift()}};
const sledyFx=g=>{g.fillStyle=INK;for(const[x,y,t]of FT){const a=clock-t;if(a<26)g.fillRect(Math.round(x)-1,Math.round(y)-1,2,a<16?3:1)}};
const LOST={t:0,n:0};
/* шаги за спиной */
const TR={gap:70,stop:0,wait:0,next:5,gr:1,bk:0,st:0,P:[],reset(){Object.assign(this,{gap:70,stop:0,wait:0,next:3.5+Math.random()*2.5,gr:1,bk:0,st:0});this.P.length=0},
 tick(dt){this.gr-=dt;if(me.mv&&me.d==0&&this.gr<0){if((this.bk+=dt)>.3){this.bk=0;return run(T.oglyad)}}else this.bk=0;
  if(this.stop){if(me.mv){this.gap+=40*dt;this.wait=0}else if((this.wait+=dt)>1.7){this.stop=0;this.next=3.5+Math.random()*3}if(this.gap>124)return run(T.otstala)}
  else{if(this.gap>70)this.gap=Math.max(70,this.gap-26*dt);if(me.mv&&(this.next-=dt)<0&&me.y<900&&me.y>90){this.stop=1;this.wait=0}
   if(me.mv||this.gap>71){this.st+=dt;if(this.st>.46){this.st=0;sfx('step',.34,(this.P.length&1)?.25:-.25);this.P.push([me.x+(this.P.length&1?5:-5),me.y+50,clock]);if(this.P.length>8)this.P.shift()}}}},
 fx(g){g.fillStyle=INK;if(this.stop){const n=1+Math.floor(this.wait*2.2)%4;for(let i=0;i<3;i++)g.fillRect(Math.round(me.x)-9+i*8,Math.round(me.y)+30,3,3);return}
  for(const[x,y,t]of this.P){const a=clock-t;if(a>.9)continue;const r=4+a*15,m=Math.ceil(r*4);for(let i=0;i<m;i++){const q=Math.PI+i/m*Math.PI;if(a>.5&&(i>>1)&1)continue;g.fillRect(Math.round(x+Math.cos(q)*r),Math.round(Math.min(y,me.y+36)+Math.sin(q)*r*.6),2,1)}}}};
// красный цветок из девяти пятнышек
const cvet6=(g,x,y,k=1)=>{const s=still?0:Math.sin(clock*1.3)*.8;g.fillStyle=INK;for(let i=0;i<13*k;i++)g.fillRect(Math.round(x+s*(1-i/13)),y+4+i,1,1);g.fillRect(x-4,y+12*k|0,3,1);g.fillRect(x-2,(y+13*k)|0,2,1);g.fillRect(x+2,y+10*k|0,3,1);const X=Math.round(x+s);g.fillStyle=RED;for(const[a,b]of[[0,-4],[4,0],[0,4],[-4,0]])for(let j=-3;j<4;j++)for(let i=-3;i<4;i++)if(i*i+j*j<10)g.fillRect(X+a+i,y+b+j,1,1);g.fillStyle=INK;g.fillRect(X-1,y-1,3,3)};
Object.assign(PLACES,{
kray:{w:460,h:370,mus:'polem',wind:1,bg:'#fafafa',nosh:1,name:'Край поля',quiet:1,in0:[70,250],d0:3,pad:[30,34],way:p=>['metel','tropa','tiho'].includes(p)?[250,26]:[12,250],
 hit:(x,y)=>x<4||x>444||y>352||y<40&&Math.abs(x-250)>30,
 ground(g){snow(g,460,370,610);for(let i=0;i<15;i++)sled(g,20+i*15,250-i*4-Math.sin(i*.6)*4,-.25);for(let i=0;i<12;i++)sled(g,234+Math.sin(i*.8)*5+i*1.4,184-i*13,-1.4)},
 get props(){return this._p??=[['palat',104,176,[-28,-14,56,18]],['znam0',232,196,[-5,-4,10,6],()=>F.step<8],['znam1',232,196,[-5,-4,10,6],()=>F.step>7],['vysh',372,196,[-17,-16,34,20]],['ogon',150,236,[-13,-8,26,12]],['kotel',150,239,0],['sani',300,276,[-20,-8,44,12]],['yash',56,190,[-11,-8,22,11]],['br2',36,120,[-4,-3,8,5]],['br1',420,120,[-4,-3,8,5]],['br3',330,116,[-4,-3,8,5]],['br2',424,300,[-4,-3,8,5]],['br1',86,330,[-4,-3,8,5]],['sugrob',210,320,[-13,-6,26,9]],['sugrob',130,92,[-13,-6,26,9]],['rocks',392,338,[-9,-4,20,7]]].map(p=>[p[0],p[1],p[2],p[3]||0,p[4]])},
 npc:[['znam',196,190]],use:[['znam',196,194,22,'Знаменщик'],['palat',104,186,24,'Палатка'],['kotel',150,246,18,'Котёл'],['vyshka',372,206,24,'Вышка'],['znstoit',232,204,16,'Знамя'],['sani',300,284,24,'Сани']],
 fx(g){if(!still)ash(g);if(F.g_sh==3){g.fillStyle=INK;for(let i=0;i<5;i++){g.fillStyle=INK;g.fillRect(283+i*7,255,6,5);g.fillStyle=PAP;g.fillRect(284+i*7,256,4,2)}}
  if(F.step>8&&F.step<13){ // свет с вышки
   g.fillStyle=INK;for(let i=0;i<7;i++){const t=(clock*.5+i/7)%1;for(let k=-1;k<2;k++){const x=366-t*116,y=126-t*130;g.fillRect(Math.round(x+k*(4+t*12)),Math.round(y+k*(2+t*3)),3,1)}}}},
 exit(){if(me.x<9)return()=>T.vGorod();if(me.y<32)return()=>T.vMetel()}},
metel:{w:900,h:760,mus:'polem',wind:1,bg:'#fafafa',nosh:1,name:'Метель',quiet:1,in0:[450,726],d0:1,pad:[30,34],way:p=>['tropa','tiho'].includes(p)?[450,12]:[450,752],
 hit:(x,y)=>x<20||x>880||y>750&&Math.abs(x-450)>30||y<26&&!(F.step>9&&Math.abs(x-450)<26),
 ground(g){snow(g,900,760,640);for(let i=0;i<13;i++)sled(g,770-i*3+Math.sin(i)*3,510-i*13,-1.8)},
 get props(){return this._p??=[['stolb',450,384,[-6,-4,12,7]],['snegr',770,520,[-10,-6,20,10]],
  ...[[142,214],[158,206],[182,204],[202,214]].map(([x,y])=>['pole6',x,y,[-3,-2,6,4]]),['sugrob',170,206,[-13,-6,26,9]],
  ['brevno',694,132,[-17,-6,34,9],()=>1],['brevno',712,126,[-17,-6,34,9],()=>!F.g_m3],['sugrob',676,122,[-13,-6,26,9]],
  ...SH6.map(([x,y],i)=>['kol',x,y,[-4,-3,8,5],()=>!F['g_h'+(i+1)]]),
  ...[[60,90],[240,120],[380,80],[840,90],[820,420],[640,320],[540,560],[220,480],[60,420],[390,240],[720,660],[180,700],[860,620],[330,440],[520,190]].map(([x,y],i)=>[['br1','sugrob','br2','rocks','br3'][i%5],x,y,i%5==1?[-13,-6,26,9]:i%5==3?[-9,-4,20,7]:[-4,-3,8,5]])]},
 npc:[],use:[['stolb',450,392,22,'Столб с верёвкой'],['m1',170,222,34,'Древки'],['m2',770,530,24,'Снежный рыцарь'],['m3',700,140,28,'Куча древков'],...SH6.map(([x,y],i)=>['h'+(i+1),x,y+6,18,'Шлем',()=>!F['g_h'+(i+1)]])],
 tick(dt){sledy6();const n=mest();if(LOST.n!=n){LOST.n=n;LOST.t=0}LOST.t+=dt},
 under(g){sledyFx(g);for(const[x,y,a]of FL6)flazh(g,x,y,a);if(F.step>9)for(const[x,y,a]of FL7)flazh(g,x,y,a);
  for(const[x,y]of[[142,214],[158,206],[182,204],[202,214]]){g.fillStyle=INK;g.fillRect(x,y-26,2,27);const l=x<170?1:-1;for(let i=0;i<9;i++)g.fillRect(x+(l>0?1:0)+i*l,Math.round(y-25+(still?0:Math.sin(clock*6+i*.6+x))*i*.12),1,8-(i>>2))}
  if(F.g_fl==1){g.fillStyle=INK;g.fillRect(170,190,2,36);for(let i=0;i<16;i++){const y=Math.round(191+(still?0:Math.sin(clock*5+i*.5))*i*.1);g.fillRect(172+i,y,1,1);g.fillRect(172+i,y+12,1,1);if(i==15)g.fillRect(187,y,1,13)}g.fillRect(177,195,5,5);g.fillStyle=PAP;g.fillRect(179,197,1,1)}},
 fx(g){const r=dyh();if(r<900)mgla(g,r);else if(!still)ash(g)},
 exit(){if(me.y>747)return()=>T.iz();if(me.y<14)return()=>T.vTropu()}},
tropa:{w:300,h:1000,mus:'polem',wind:1,bg:'#fafafa',nosh:1,spd:.62,name:'Дорога на север',quiet:1,in0:[150,960],d0:1,pad:[30,34],way:()=>[150,20],
 hit:(x,y)=>Math.abs(x-150-26*Math.sin(y*.013))>46||y>985||y<8,
 ground(g){snow(g,300,1000,660)},
 get props(){return this._p??=(()=>{const L=[];for(let i=0,y=20;y<1000;y+=46,i++)for(const s of[-1,1])L.push([['sugrob','rocks','br2','sugrob','br3'][(i*2+(s>0))%5],Math.round(150+26*Math.sin(y*.013)+s*(52+h2(i,s+3)*22)),y+(h2(i,s+7)*18|0),0]);return L})()},
 npc:[],use:[],
 tick(dt){sledy6();TR.tick(dt)},
 under(g){sledyFx(g);for(let y=930;y>40;y-=112){const x=150+26*Math.sin(y*.013);flazh(g,Math.round(x+(y%224?30:-32)),y,-1.57)}},
 fx(g){mgla(g,58);TR.fx(g)},
 exit(){const y=me.y,n=F.g_tz|0;for(const[i,q]of[[1,800],[2,610],[3,420],[4,230]])if(n<i&&y<q)return()=>T.razg(i);if(y<30)return()=>T.vTiho()}},
tiho:{w:340,h:320,mus:'tishina',wind:0,bg:'#fafafa',nosh:1,name:'Тихое место',quiet:1,in0:[170,262],d0:1,pad:[30,34],way:()=>[170,300],
 hit:(x,y)=>Math.hypot(x-170,(y-166)*1.15)>132&&!(y>200&&Math.abs(x-170)<22)||y>306,
 ground(g){snow(g,340,320,690);g.fillStyle=INK;for(let i=0;i<9;i++)sled(g,60+i*7,196-i*3,-.3)},
 get props(){return this._p??=[['barab',170,166,[-11,-6,22,10]]]},
 npc:()=>[...(!F.g_pep||F.g_fin==2?[['sych',122,166]]:[]),...(F.step>10&&F.g_fin!=2?[['ilva',218,176]]:[])],
 use:[['sych',122,170,22,'Дед Сыч',()=>!F.g_pep||F.g_fin==2],['ilvap',218,180,22,'Марена',()=>F.g_fin!=2],['stupka',124,172,18,'Ступка',()=>F.g_pep&&F.g_fin!=2],['cvetok',170,174,24,'Цветок']],
 under(g){if(still)return;g.fillStyle=INK;for(let i=0;i<120;i++){const a=h2(i,701)*6.283+clock*(F.step>12?.05:.28)*(1+h2(i,702)*.4),r=142+h2(i,703)*62;g.fillRect(Math.round(170+Math.cos(a)*r),Math.round(162+Math.sin(a)*r*.86),F.step>12?1:3+(i&3),1)}},
 fx(g){if(F.g_pep&&F.g_fin!=2){const S=(c,x,y,w,h)=>{g.fillStyle=c;g.fillRect(x,y,w,h)};S(INK,117,164,13,2);S(INK,118,166,11,6);S(INK,120,172,7,2);S(PAP,119,165,9,1);S(INK,125,158,2,7);for(let i=0;i<9;i++)S(INK,134+i*2,176-i,2,1);for(let i=0;i<26;i++)S(INK,Math.round(112+h2(i,31)*30),Math.round(172+h2(i,32)*10),1,1)}if(!F.g_fin||F.g_fin==3)cvet6(g,170,134);if(F.g_fin==1)cvet6(g,226,150,.4)},
 exit(){if(me.y>300)return()=>T.izTiho()}}
});
