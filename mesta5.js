// ===== МЕСТА ГЛАВЫ 5: село, ворота, улица, площадь, дворец =====
{const V=PLACES.village,np=V.npc;
PLACES.village={...V,npc:()=>np().filter(n=>n[0]!='iva'&&(n[0]!='sych'||F.step<1)),
 use:V.use.filter(u=>u[0]!='iva').map(u=>u[0]=='sych'?['sych',176,194,20,'Дед Сыч',()=>F.step<1]:u)}}
// брусчатка: редкие стыки камней и немного снега у стен
const kamni=(g,w,h,y0,sd)=>{g.fillStyle=PAP;g.fillRect(0,0,w,h);g.fillStyle=INK;for(let r=0;r*13<h;r++){const y=y0+r*13;for(let c=0;c*22<w+22;c++){const x=c*22+(r&1)*11-6+(h2(c,r+sd)*5|0);if(h2(c+sd,r)>.52){const n=9+h2(c,r)*10|0;g.fillRect(x,y,n,1)}if(h2(c,r+sd*2)>.68)g.fillRect(x,y,1,6+h2(r,c)*6|0)}}for(let i=0;i<w*h/5200;i++){const x=h2(i,sd+5)*w|0,y=y0+h2(i,sd+6)*(h-y0)|0;g.fillStyle=PAP;g.fillRect(x-1,y-4,12,7);g.fillStyle=INK;for(let j=0;j<11;j++)g.fillRect(x+j,Math.round(y-Math.sin(j/10*3.14)*3),1,1)}};
const SP=[[482,252],[302,287],[455,243]]; // где прячется Мальва
Object.assign(PLACES,{
vorota:{w:380,h:330,mus:'gorod',wind:1,bg:'#fafafa',name:'Городские ворота',quiet:1,in0:[60,276],d0:3,pad:[30,34],way:p=>p=='village'?[14,276]:[266,132],
 hit:(x,y)=>x<4||x>366||y<130||y>318,
 ground(g){snow(g,380,330,310);g.fillStyle=INK;const P=[[0,276,120,262,10],[120,262,190,200,10],[190,200,190,128,13],[190,190,266,150,8],[266,150,266,128,8]];for(let y=120;y<330;y++)for(let x=0;x<380;x++){const e=seg(x+4*Math.sin(y*.09),y+4*Math.sin(x*.07),P);if(e<0){g.fillStyle=PAP;g.fillRect(x,y,1,1);g.fillStyle=INK}else if(e<1.1&&h2(x,y)>.3)g.fillRect(x,y,1,1)}for(let i=0;i<14;i++)sled(g,150+i*8,250-i*6.4,-.7)},
 get props(){return this._p??=[['sten',44,128,[-36,-10,72,12]],['sten',113,128,[-36,-10,72,12]],['vort',190,130,[-46,-22,92,24]],['kalit',266,128,[-22,-10,44,10]],['sten',323,128,[-36,-10,72,12]],['sten',392,128,[-36,-10,72,12]],['br2',40,230,[-4,-3,8,5]],['br1',330,240,[-4,-3,8,5]],['br3',300,300,[-4,-3,8,5]],['br2',92,312,[-4,-3,8,5]],['sugrob',240,250,[-13,-6,26,9]],['rocks',150,170,[-9,-4,20,7]]]},
 npc:[],use:[['vorota',190,142,24,'Ворота'],['kalit',266,136,20,'Калитка']],
 fx(g){if(!still)ash(g)},exit(){if(me.x<10)return()=>T.toSelo()}},
ulica:{w:620,h:330,mus:'gorod',wind:1,bg:'#fafafa',name:'Улица',quiet:1,in0:[40,236],d0:3,pad:[24,34],way:p=>p=='ploshad'?[556,158]:[14,236],
 hit:(x,y)=>x<6||x>606||y<154&&!(Math.abs(x-556)<20&&F.step>2)||y>312||y<132,
 ground(g){kamni(g,620,330,150,410)},
 get props(){const L=[['dom1',56,150],['dom3',138,150],['dom2',216,150],['dom1',320,150],['dom3',402,150],['dom2',478,150],['resh',556,152,0,()=>F.step<3],['resh1',556,152,0,()=>F.step>2],['stl',236,236,[-34,-16,68,26]],['fnr',30,186,[-3,-3,6,5]],['fnr',272,186,[-3,-3,6,5]],['fnr',514,186,[-3,-3,6,5]],['lavk',412,214,[-18,-9,36,13]],['yash',470,262,[-11,-8,22,11]],['yash',150,290,[-11,-8,22,11]],['barrel',350,296,[-6,-4,12,6]],['barrel',361,302,[-6,-4,12,6]],['bench',84,270,[-15,-4,30,6]],['dom2',30,392],['dom1',110,398],['dom3',206,396],['dom1',300,400],['dom2',376,394],['dom3',466,398],['dom1',566,396]];return this._p??=L.map(p=>[p[0],p[1],p[2],p[3]||0,p[4]])},
 npc:()=>[['dama',122,208],...(F.step>2&&!(F.c_pr&&!(F.c_p1&&F.c_p2&&F.c_p3))?[['sonya',342,192]]:[]),...(F.c_pr&&!F.c_p1?[['sonya',...SP[0],2]]:[]),...(F.step>2?[['gosp',300,178]]:[])],
 use:[['dama',122,212,20,'Дама в шляпе'],['pr1',472,272,22,'За ящиком торчит бант',()=>F.c_pr&&!F.c_p1],['semya',320,160,20,'Дом со светом',()=>F.step<3],['gospv',300,182,18,'Господин с усами',()=>F.step>2],['sonya',342,196,18,'Мальва',()=>F.step>2&&(!F.c_pr||F.c_p1&&F.c_p2&&F.c_p3)],['lavka',412,224,20,'Прилавок'],['stolu',236,246,30,'Накрытый стол'],['resh',556,160,22,'Решётка',()=>F.step<3],['domd',56,158,16,'Дверь'],['domd',478,158,16,'Дверь'],['domd',138,158,16,'Дверь']],
 under(g){if(F.c_vyv)for(const x of[56,138,216,402,478]){g.fillStyle=INK}},
 fx(g){if(!still)ash(g);
  // свет в окне у семьи
  g.fillStyle=PAP;for(const[a,b]of[[298,124],[332,124]])g.fillRect(a,b,8,7);if(F.step>2){g.fillStyle=PAP;for(const[a,b]of[[298,102],[315,102],[332,102]])g.fillRect(a,b,7,6)}
  if(F.c_vyv)for(const[x,k]of[[72,0],[166,1],[232,2],[336,3],[430,4],[494,5]]){g.fillStyle=INK;g.fillRect(x-1,117,15,11);g.fillRect(x+6,113,1,4);g.fillStyle=PAP;g.fillRect(x,118,13,9);vyv(g,k,x+6,122,INK)}},
 exit(){if(me.x<12)return()=>go('vorota',266,146,0);if(me.y<146&&F.step>2)return()=>go('ploshad',280,428,1)}},
ploshad:{w:560,h:460,mus:'gorod',wind:1,bg:'#fafafa',name:'Площадь',quiet:1,in0:[280,428],d0:1,pad:[24,34],way:p=>p=='dvorets'?[280,166]:[280,452],
 hit:(x,y)=>x<8||x>552||y<158||y>440&&Math.abs(x-280)>22||y>456,
 ground(g){kamni(g,560,460,140,520);g.fillStyle=INK;for(const r of[64,66])for(let k=0;k<700;k++){const a=k/700*6.283;if((k>>3)%4)g.fillRect(Math.round(280+Math.cos(a)*r),Math.round(296+Math.sin(a)*r*.6),1,1)}},
 get props(){return this._p??=[['dvor',280,150,[-94,-40,188,41]],['bash',90,172,[-22,-22,44,24]],['dom1',28,150],['dom3',430,150],['dom2',508,150],['font',280,300,[-22,-15,45,23]],['stat',442,252,[-12,-9,24,13]],['fnr',186,206,[-3,-3,6,5]],['fnr',374,206,[-3,-3,6,5]],['fnr',140,360,[-3,-3,6,5]],['fnr',420,360,[-3,-3,6,5]],['bench',200,336,[-15,-4,30,6]],['bench',360,336,[-15,-4,30,6]],['stl',90,300,[-34,-16,68,26]],['yash',520,300,[-11,-8,22,11]],['resh1',280,454,0],['dom2',40,516],['dom3',130,520],['dom1',208,524],['dom2',356,520],['dom3',440,522],['dom1',528,518]].map(p=>[p[0],p[1],p[2],p[3]||0,p[4]])},
 npc:()=>[['strazh',330,192],['fonar',166,268],...(F.c_pr&&!F.c_p2?[['sonya',...SP[1],3]]:[]),...(F.c_pr&&!F.c_p3?[['sonya',...SP[2],3]]:[])],
 use:[['strazh',330,196,20,'Стражник'],['fonar',166,272,20,'Фонарщик'],['bash',90,182,24,'Часовая башня'],['toDvor',280,162,20,'Дворец'],['pr2',292,312,22,'За фонтаном торчит бант',()=>F.c_pr&&!F.c_p2],['pr3',446,262,20,'За статуей торчит бант',()=>F.c_pr&&!F.c_p3],['font',280,314,24,'Фонтан'],['stat',442,262,20,'Статуя'],['stolu',90,310,30,'Накрытый стол']],
 fx(g){if(!still)ash(g);
  if(F.step>3){ // часы идут, фонари горят
   const t=clock*.02;g.fillStyle=PAP;for(let j=-9;j<10;j++)for(let i=-9;i<10;i++)if(i*i+j*j<82)g.fillRect(90+i,96+j,1,1);const a=t-1.5708,b=t/12+2.27-1.5708;line(g,INK,90,96,90+Math.cos(a)*8,96+Math.sin(a)*8);line(g,INK,90,96,90+Math.cos(b)*5,96+Math.sin(b)*5,2);
   if(F.step>5){g.fillStyle=INK;for(const[x,y]of[[186,206],[374,206],[140,360],[420,360]])for(let k=0;k<12;k++){const q=k/12*6.283+clock*.4,r=8+2*Math.sin(clock*5+k);g.fillRect(Math.round(x+Math.cos(q)*r),Math.round(y-42+Math.sin(q)*r),1,1)}}}},
 exit(){if(me.y>450)return()=>go('ulica',556,166,0)}}
});
/* ---- дворец. P портрет, W и N окна, L фонарь, G гобелен, Z зеркала, D дверь, V тронный зал, O выход ---- */
const FL5={map:['#########','####V####','####D####','####.####','###...###','####Z####','###...###','####G####','#P.....W#','####.####','#L.....N#','####.####','####O####','#########'],tex:'zal',mus:'dvorets',lum:1.05,fall:.16,
 get solid(){return'PWNLOV'+(F.c_ten?'':'G')+(F.c_zer?'':'Z')+(F.c_dv?'':'D')},
 goal:()=>F.c_dv?'Войти в тронный зал':F.c_lico?'Открыть дверь тронного зала':F.c_ten?'Пройти зеркала':'Найти, как пройти за гобелен',
 things(){const L=[],o=F.c_dv;this.map.forEach((r,y)=>[...r].forEach((c,x)=>{const q=(n,h,dy=.5,dx=.5,l)=>L.push([x+dx,y+dy,n,h,l]);if(c=='G')q(F.c_ten?'gob1':'gob',.99);if(c=='Z'&&!F.c_zer)q('zerk',.97);if(c=='D')q('tdv',1,.5,.5,ce.lift||(o?1:0));if(c=='P')q('port',.86,.5,.14);if(c=='W'||c=='N')q('okno',.86,.5,.86);if(c=='L')q('fonb',.86,.5,.30);if(c=='O')q('door',.95,.7)}));
  if(F.c_ten&&!F.c_lico)L.push(ce.y<8?[4.5,8.6,'fig1',.82]:[4.5,10.5,'fig1',.82]);if(F.c_zer&&!F.c_lico)L.push([4.5,5.5,'fig1',.86]);return L},
 look(c){return({V:['Войти',()=>T.tron()],D:F.c_dv?['Войти',()=>{setTimeout(()=>ce?.step())}]:['Дверь с замками',()=>T.tdver()],Z:F.c_zer?F.c_lico?null:['Рыцарь из зеркала',()=>T.vstrecha()]:['Зеркала',()=>T.zerk()],G:F.c_ten?null:['Гобелен',()=>T.gob()],P:['Портрет',()=>T.portret()],W:['Окно',()=>T.okno()],N:['Окно',()=>T.okno2()],L:['Фонарь',()=>T.fonb()],O:['Выйти на площадь',async()=>{ce.done('out')}]})[c]}};
