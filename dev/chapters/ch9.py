# 第9章「長い城壁」（戦いなし。作業：とりでをどこに築く？）
import sys;sys.path.insert(0,'chapters')
import lib;from lib import *
nb("yag:{c:'#5a3a6a',f:'#e8c458',hr:'#eae6dc',hat:'turb',hc:'#e8dcc0',be:2,sk:'#cf9a6c'},yags:{c:'#2a5a6a',f:'#e8c458',hr:'#1c1410',hat:'turb',hc:'#f4efe2',be:1,sk:'#cf9a6c'}")
ht("sho:{c:'#8a6a3a',h:'#5a4a3a',hat:1,hr:'#1c1410',be:1}")
scene(r"""/* アンティオキアの町（オロンテス川・橋・城壁・坂の家なみ・山の上の城）。o.kawa=false で川なし。正面（川の側）は +z。城壁は z=-13 */
function antMachi(o={}){const g=new THREE.Group();const zw=-13;if(o.kawa!==false){const w=water(80,4.4,'#5a94b0');w.position.set(0,.03,-8.6);g.add(w);const b=new THREE.Group();bx(b,1.5,.16,6.0,'#cbb894',0,.72,0);for(const s of [-1,1])bx(b,.1,.26,6.0,'#b8a480',s*.72,.9,0);for(let i=0;i<3;i++)bx(b,1.4,.7,.5,'#b8a480',0,.35,-1.9+i*1.9);place(b,-1.6,0,-8.7);g.add(b);}
 for(let i=0;i<17;i++){if(i===8)continue;g.add(place(jouB(2,2.1),-17.6+i*2,0,zw));}g.add(place(monB2(2),-1.6,0,zw,0,1.15));for(let i=0;i<9;i++)if(i!==4)g.add(place(touB(3.1,1.1),-17.6+i*4,0,zw+.1));
 const c=new THREE.Group();const gp=mesh(new THREE.PlaneGeometry(36,20).rotateX(-Math.PI/2),M('#a89c6c'),0,0,-10,false);c.add(gp);const s0=seed;seed=4242;for(let r=0;r<5;r++)for(let i=0;i<13;i++){if(rnd()<.2)continue;c.add(place(ishi((i+r*2)%4),-14.5+i*2.4+rr(-.3,.3),0,-2.2-r*2.9+rr(-.3,.3),rr(-.25,.25),1.35));}for(let i=0;i<18;i++)c.add(place(zoki(rr(.9,1.4)),rr(-16,16),0,rr(-19,-2)));seed=s0;c.add(place(dokyo(),3.2,0,-6.2,0,1.9));c.position.set(0,0,zw-.4);c.rotation.x=.3;g.add(c);
 const mt=['#8a8a5c','#7e8056','#949064'];for(const [x,h,r,z,i] of [[-13,9,11,-34,0],[-4,11.5,12,-36,1],[6,13.5,13,-37,2],[16,10,11,-35,0]]){const m=mesh(cone(r,h,9),M(mt[i]),x,h/2-.4,z);m.rotation.y=i;g.add(m);}
 for(const s of [-1,1])for(let i=0;i<9;i++){const k=i/8;const w=jouB(2.4,1.5);place(w,s*(17.6-k*k*7),k*8.6,zw-1.2-i*2.35,Math.PI/2+s*.12*k*3);g.add(w);if(i%2)g.add(place(touB(2.7,1),s*(17.6-k*k*7),k*8.6,zw-1.2-i*2.35));}
 const yh=(x,z)=>Math.max(0,...[[-13,9,11,-34],[-4,11.5,12,-36],[6,13.5,13,-37],[16,10,11,-35]].map(([a,h,r,c])=>h-.4-Math.hypot(x-a,z-c)*h/r*1.06));
 for(let i=0;i<15;i++){const x=-11.2+i*1.6;g.add(place(jouB(1.7,2.6),x,yh(x,-34)-1.5,-33.6));if(i%4===1)g.add(place(touB(3.8,1.1),x,yh(x,-34)-1.6,-33.4));}{const q=new THREE.Group();for(const [x,z] of [[-1.6,0],[1.6,0],[0,-.9]])q.add(place(touB(4.4,1.3),x,0,z));q.add(place(jouB(3.2,3.4),0,0,.1));q.add(place(hata('se'),0,4.2,-.9,0,2.2));place(q,6,yh(6,-34.5)-1.7,-33.4,0,1.15);g.add(q);}
 return g;}
function ameM(n=260){const v=[];for(let i=0;i<n;i++){const x=rr(-9,9),y=rr(0,14),z=rr(-14,4);v.push(x,y,z,x-.05,y+.42,z);}const q=new THREE.BufferGeometry();q.setAttribute('position',new THREE.Float32BufferAttribute(v,3));const l=new THREE.LineSegments(q,new THREE.LineBasicMaterial({color:'#c8d8e8',transparent:true,opacity:.5}));l.frustumCulled=false;const g=new THREE.Group();g.add(l,l.clone());g.children[1].position.y=14;g.userData.up=t=>{g.position.y=-((t*11)%14);};return g;}
/* アンティオキアの外と中。base=着いた日 yagi=城壁の上のヤギ・シヤン otoko=町に入れない男たち aki=ゆたかな秋の陣 fuyu=雨の冬の陣 iti=高い食べ物 tori=とりでを築く（作業） sora=赤い空 pier=つれもどされた二人 tati=去っていくタティキオス */
function scAnt(){seed=1091;const g=new THREE.Group();const sD=sky('#5a9cdc','#f4e8c8','#a0a068'),sR=sky('#6a7480','#a8aca8','#6a6c60'),sN=sky('#0a1024','#28305a','#0c0e18'),sK=sky('#1a0c1c','#a8303a','#2a1418');g.add(sD,sR,sN,sK);const sun=dayL(g);const gD=new THREE.Group(),gM=new THREE.Group();flatGround(gD,'#a4a85c');flatGround(gM,'#7a7454');g.add(gD,gM);const mc=antMachi();g.add(mc);
 const P=PH(g,['base','yagi','otoko','aki','fuyu','iti','tori','sora','pier','tati']);const W=[],K=[];const p=(k,...a)=>{const q=put(P[k],...a);W.push(q);return q;};const hi=(k,x,z,s=.9)=>{const q=kagari(s);place(q,x,0,z);P[k].add(q);K.push(q.userData.f);};const ten=(k,L)=>{for(const [x,z,c,s] of L)P[k].add(place(tento(k==='fuyu'||k==='iti'||k==='pier'?'#a89c84':'#e4d8bc',c),x,0,z,-x*.1,s||1.6));};
 p('base','boj',-.5,.5,HL-.8,1.62);p('base','tanj',.5,.45,HR+.8,1.5);p('base','ray',1.45,-.4,HR+.4,1.48);p('base','ps',-1.5,-.5,-.2);P.base.add(place(hata('bo'),-1.9,0,-1.2,.1,1.8));
 {const q=P.yagi;bx(q,14,.14,3.6,'#c8b890',0,-.02,.4);for(let i=0;i<7;i++)q.add(place(jouB(2,1.0),-6+i*2,0,-1.2));for(const x of [-2.8,2.9])q.add(place(touB(3.4,1.5),x,0,-1.3));q.add(place(hata('se'),-1.7,0,-.9,.1,1.9));for(let i=0;i<34;i++){const x=rr(-11,11),z=rr(-24,-12);q.add(place(tento(['#e0d4b8','#d8c8a8'][i%2],['#b03028','#2f5a9a','#c8a03a','#a89a7a'][i%4]),x,-1.2,z,rr(-.3,.3),.85));}const gg=mesh(new THREE.PlaneGeometry(90,60).rotateX(-Math.PI/2),M('#a4a85c'),0,-1.2,-32,false);q.add(gg);const w=water(80,3,'#5a94b0');w.position.set(0,-1.15,-8);q.add(w);for(let i=0;i<9;i++)q.add(place(mountain(rr(7,11),rr(3,5),false,'#a09a80'),-30+i*7.5,-1.2,rr(-56,-44)));p('yagi','yag',-.5,.5,HL-.5,1.52);p('yagi','yags',.5,.5,HR+.5,1.5);p('yagi','tk0',1.4,-.2,HR+.3);p('yagi','tk',-1.45,-.3,HL-.2);}
 {const q=P.otoko;for(let i=0;i<9;i++)q.add(place(jouB(2,2.4),-8+i*2,0,-5));q.add(place(monB2(2.2),0,0,-4.85,0,1.0));for(const x of [-3.6,3.6])q.add(place(touB(3.6,1.3),x,0,-4.9));for(const x of [-1.6,0,1.5]){const s=put(q,'tk',x,-5,Math.PI,1.15);s.position.y=2.4;}for(const [x,w] of [[-3.4,3.8],[3.4,3.8]]){const m=mesh(box(w,.03,1.0),M('#5a4a34'),x,.012,-2.6,false);q.add(m);for(let i=0;i<6;i++)q.add(place(mesh(new THREE.DodecahedronGeometry(.24),M('#8a7450')),x-w/2+.3+i*.62,.1,-1.95));}p('otoko','ar2',-.45,.5,.25,1.46);p('otoko','ar1',.55,.3,-.2,1.46);p('otoko','h2',-1.3,-.3,.3);p('otoko','m1',1.4,-.4,-.3);p('otoko','ro',.1,-.9,0);for(const [x,z,r] of [[1.0,.75,.7],[-.95,.8,-.5]]){const s=new THREE.Group();cy(s,.02,.02,.9,'#7a5a34',0,.03,0,Math.PI/2,0,0,6);bx(s,.16,.03,.2,'#6a6a6e',0,.03,-.5);place(s,x,0,z,r,1.2);q.add(s);}}
 ten('aki',[[-2.2,-2.8,'#b03028'],[2.2,-3.0,'#2f5a9a'],[-.2,-4.8,'#c8a03a']]);hi('aki',0,-.6,1.0);{const s=new THREE.Group();for(const x of [-.55,.55])bx(s,.05,.8,.05,'#6a4628',x,.4,0);bx(s,1.3,.05,.05,'#6a4628',0,.8,0);sp(s,.16,'#9a5030',-.1,.8,0,1.9,.9,.9);place(s,0,0,-.6,0,1.15);P.aki.add(s);}p('aki','ps',-.75,.45,HL-.8);p('aki','kis',.8,.4,HR+.8);p('aki','boj',1.5,-.5,HR+.5,1.62);p('aki','pb',-1.5,-.7,HL-.4);p('aki','w1',.35,-1.6,Math.PI);P.aki.add(place(usi('#a8784a'),-2.8,0,-1.0,1.2,1.35),place(usi('#6a4a34'),3.0,0,-1.2,-1.0,1.3));
 ten('fuyu',[[-1.9,-2.6,'#7a4a44'],[2.0,-3.0,'#4a5a70'],[0,-4.9,'#8a7a50']]);for(let i=0;i<9;i++){const m=mesh(cyl(rr(.3,.7),rr(.3,.7),.012,10),M('#8a98a0',{shininess:80}),rr(-3,3),.012,rr(-3,1.4),false);m.scale.x=1.5;P.fuyu.add(m);}p('fuyu','w1',-.7,.35,HL-.6,1.44);{const c=put(P.fuyu,'bo',-.2,.55,HL-.3,1.0);W.push(c);}p('fuyu','ps',.65,.3,HR+.6);p('fuyu','h3',1.4,-.6,HR+.4);p('fuyu','kis',-1.5,-.8,HL-.3);
 ten('iti',[[-2.3,-3.0,'#8a7a50'],[2.4,-3.2,'#7a4a44']]);p('iti','sho',-.5,.55,HL-.5,1.48);p('iti','tanj',.5,.6,HR+.5,1.5);p('iti','w2',1.35,-.2,HR+.5);p('iti','ps',-1.5,-1.0,HL-.2);{const h=horse('dun');place(h,-1.25,0,-.55,-2.3,1.1);for(const s of [-1,1])sp(h,.15,'#d8b878',s*.16,.42,.05,.8,1.1,1.1);P.iti.add(h);const b=new THREE.Group();for(let i=0;i<3;i++)sp(b,.17,'#d8b878',(i-1)*.27,.15,0,1,.9,.9);place(b,.05,0,-.15,0,1.2);P.iti.add(b);}
 {const q=P.tori;const oka=mesh(cyl(2.2,3.2,.7,20),M('#98a058'),0,.33,-2.0);q.add(oka);const T1=new THREE.Group(),T2=new THREE.Group(),T3=new THREE.Group();for(let i=0;i<20;i++){const a=i/20*Math.PI*2;cy(T1,.075,.085,.85,'#7a5836',Math.sin(a)*1.45,.42,Math.cos(a)*1.45,0,0,0,6);mesh(cone(.075,.14,6),M('#8a6640'),Math.sin(a)*1.45,.9,Math.cos(a)*1.45).parent;}bx(T2,1.0,1.0,1.0,'#8a6640',0,.5,0);for(const y of [.2,.5,.8])bx(T2,1.04,.05,1.04,'#5a3e26',0,y,0);bx(T2,.3,.5,.04,'#3a281a',0,.27,.51);bx(T3,.95,.9,.95,'#9a7448',0,1.45,0);bx(T3,1.25,.07,1.25,'#5a3e26',0,1.94,0);for(let i=0;i<4;i++)for(const s of [-1,1]){bx(T3,.2,.24,.05,'#8a6640',-.45+i*.3,2.08,s*.58);bx(T3,.05,.24,.2,'#8a6640',s*.58,2.08,-.45+i*.3);}T3.add(place(hata('bo'),0,1.95,0,0,1.0));for(const t of [T1,T2,T3]){place(t,0,.68,-2.0);q.add(t);}q.userData.T=[T1,T2,T3];p('tori','ps',-1.35,-.1,-.7);p('tori','pb',1.35,-.15,.7);p('tori','boj',.05,.65,.25,1.62);for(let i=0;i<4;i++){const l=mesh(cyl(.08,.08,1.6,7),M('#8a6238'),-2.3+i*.07,.1+(i>1?.14:0),.2-(i%2)*.2);l.rotation.z=Math.PI/2;q.add(l);}}
 ten('sora',[[-2.2,-2.8,'#7a4a44'],[2.3,-3.0,'#4a5a70']]);p("sora","bi",-.1,.5,.2,1.5);p('sora','ps',-1.15,-.1,-.2);p('sora','w1',1.1,0,.2,1.44);p('sora','kis',.55,-1.0,-.1);p('sora','h3',-.7,-1.1,.1);
 ten('pier',[[0,-3.0,'#b03028',2.1]]);p('pier','boj',.65,.5,HR+.5,1.62);{const e=p('pier','ert',-.5,.55,HL-.3,1.42);}p('pier','kis0',-1.2,.0,HL-.4,1.5);p('pier','tanj',1.5,-.6,HR+.3,1.5);p('pier','ps',-1.75,-1.1,HL-.2);
 ten('tati',[[-2.0,-2.9,'#7a2468',1.9]]);P.tati.add(place(hata('bz'),-1.3,0,-1.5,.1,1.8));hi('tati',.1,-1.2,.8);glowL(P.tati,0,1.8,1.0,1.0,8);P.tati.add(moonM(-14,24,-70,2.2));p('tati','tat',-.5,.55,HL-.4,1.5);p('tati','boj',.5,.6,HR+.5,1.62);p('tati','by',-1.5,-.3,HL-.3);P.tati.add(place(horse('bay'),1.6,0,-1.4,2.6,1.4));
 const ame=ameM();g.add(ame);const rest=k=>{const T=P.tori.userData.T;T.forEach(t=>t.visible=!k);};const api={reset(){rest(1);},async tatu(i,ok){const t=P.tori.userData.T[i];if(!ok)return;t.visible=true;const y=t.position.y;await tween(.8,k=>{t.position.y=y-1.1*(1-ease(k));});t.position.y=y;}};
 P.base.position.z=-3.6;P.sora.position.z=-3.2;
 const cams={base:[0,2.5,-4,-.25,-.1,10.2],yagi:[0,1.0,-.8,.3,1.15,6.2],otoko:[0,1.1,-1.4,-.3,1.1,6.4],aki:[0,1.0,-1.2,.3,1.1,6.4],fuyu:[0,1.0,-1.2,-.3,1.1,6.4],iti:[0,.95,-.9,.3,1.0,5.9],tori:[0,1.35,-1.8,.35,1.3,6.6],sora:[0,2.7,-4,.2,-.4,10],pier:[0,.95,-.8,-.3,1.0,5.9],tati:[0,.95,-.7,.3,1.0,5.8]};return scRet({g,api,fog:['#e8e2c4',24,95],cams,on(v){const k=P[v]?v:'base';for(const q in P)vis(P[q],q===k);const r=k==='fuyu'||k==='iti'||k==='pier',n=k==='tati',a=k==='sora';vis(mc,k!=='yagi'&&k!=='otoko');vis(gD,!r&&!a&&k!=='yagi');vis(gM,r||a);vis(ame,k==='fuyu'||k==='pier');vis(sR,r);vis(sN,n);vis(sK,a);vis(sD,!r&&!n&&!a);sun.intensity=n?.28:a?.4:r?.5:.9;sun.color.set(n?'#9ab0f0':a?'#ff9080':r?'#d0dae4':'#fff2d6');const f=n?'#182038':a?'#5a2028':r?'#9ca09c':'#e8e2c4';this.fog=[f,n||a?12:r?14:24,n||a?60:r?62:95];if(scene.fog&&cur===this)scene.fog.color.set(f);rest(0);},update(t){step(W,t,1.6,.006);ame.userData.up(t);K.forEach((q,i)=>q.scale.y=1+.2*Math.sin(t*11+i));}});}""","ant:scAnt")
kn(" kis0:{c:'#8a6a4a',hl:'bare',hr:'#6a4426',hs:'bowl',be:2,w:'bare',sk:'#e0b08c'}")
mapv(R=""" R.ant=grp();R.ant.add(hring(36.16,36.2,'#ffd25a',.8));
 R.sima9=grp(route([[34.6,35.9],[35.4,36.05],[35.93,36.12]],ym,.06),route([[35.98,36.14],[36.12,36.18]],red,.05));R.sima9.add(hring(36.16,36.2,'#ffd25a',.6));
 R.kyu9=grp(route([[36.35,33.7],[36.6,34.6],[36.5,35.4]],tea(),.09),route([[37.1,36.2],[36.75,36.22],[36.4,36.23]],tea(),.09),route([[42.9,36.35],[40.6,36.7],[38.6,36.5]],tea(),.09));R.kyu9.add(hring(36.16,36.2,'#ffd25a',.9));""",
labels="L('アンティオキア',36.3,35.75,'big',.2,'ant|sima9|kyu9'),L('オロンテス川',37.1,35.15,'sea',.1,'ant'),L('エデッサ',38.6,36.75,'',.2,'ant'),L('海',35.0,35.4,'sea',.05,'ant|sima9'),L('聖シメオンの港',35.45,36.45,'hl',.15,'sima9'),L('ダマスカス',36.5,33.1,'hl',.2,'kyu9'),L('アレッポ',37.5,36.6,'hl',.2,'kyu9'),L('モスル',42.6,35.9,'hl',.2,'kyu9')",
cam="ant:cm(36.6,36.1,10,4.5),sima9:cm(36.0,36.1,6,2.8),kyu9:cm(38.0,35.2,24,9)",pan="kyu9:[cm(37.0,35.0,18,8),cm(40.2,35.8,18,8)]",tex="ant:'aft',sima9:'aft',kyu9:'aft'")
por(r""" yagis:svgP(kao('#cf9a6c',25,32)+taka('#5a3a6a','#e8c458')+mayu(3,4,'#d8d4c8')+me(76,.95)+hana()+siwa+kuti(-1)+`<path d="M42 92 C44 118 52 150 70 158 C88 150 96 118 98 92 C92 104 84 99 70 99 C56 99 48 104 42 92Z" fill="#eae6dc"/><path d="M52 98 Q70 88 88 98 Q70 104 52 98Z" fill="#f4f0e6"/>`+turb('#e8dcc0')),
 shonin:svgP(kao('#cf9a6c',24,30)+humei('#8a6a3a','#d8b860')+mayu(1,3,'#1c1410')+me(77,.9)+hana()+kuti(1)+hige('#1c1410',2)+`<path d="M34 54 Q70 34 106 54 Q70 46 34 54Z" fill="#c8a868"/><path d="M50 46 C50 26 90 26 90 46 Q70 40 50 46Z" fill="#d8b878"/>`)""",
"yagis:'ヤギ・シヤン',shonin:'シリアの商人'")
yomi("城壁:じょうへき 総督:そうとく 見張る:みはる 飢え:うえ 断食:だんじき 地震:じしん 商人:しょうにん 小麦:こむぎ 大工:だいく 杭:くい")
people(""" yagis:{n:'ヤギ・シヤン',y:'Yağısıyan',k:'アンティオキアの総督',t:'セルジューク朝のスルタンから町をまかされた、年をとった将軍。長く白いひげだったという。まわりの町の領主たちとは仲が悪かったが、十字軍が来ると、頭を下げて助けをたのんだ。町のキリスト教徒の家族を、包囲のあいだ守ったと、イスラム教徒の歴史家が書いている。',ch:9,col:'#3fc0a8'}""")
chart(""" {h:800,nodes:{yagis:[180,60],armenia:[60,240],boemon:[180,400],pierre:[60,560],tatik:[300,400],tancred:[250,730],alexios:[300,200]},rels:[
  {a:'yagis',b:'armenia',l:'町の外へ出す',m:.55,ev:'horu',t:'アンティオキアの町の人の多くは、アルメニア、ギリシア、シリアのキリスト教徒だった。ヤギ・シヤンは、男たちが十字軍と手をむすぶのをおそれた。'},
  {a:'yagis',b:'boemon',l:'かこまれる・かこむ',m:.42,ev:'tuku9',t:'包囲は、8か月近くも続くことになる。'},
  {a:'tatik',b:'alexios',l:'報告に帰る',m:.5,ev:'saru',t:'タティキオスは、皇帝に助けをたのみに行くと言って、船で去った。'},
  {a:'boemon',b:'tatik',l:'おどした？',m:.5,ev:'saru',t:'「あなたを殺そうという話がある」とボエモンが耳うちした、とアンナの本は書いている。'},
  {a:'tancred',b:'pierre',l:'つれもどす',m:.5,ev:'nigeru',t:'タンクレードは、にげた二人を追いかけて、つれて帰った。'},
  {a:'boemon',b:'tancred',l:'ともに戦う',ev:'toride9',t:'ふたたびいっしょになった二人は、町の北と西の門をおさえた。'}]}""")
events(""" {id:'tuku9',ch:9,y:'1097年 10月21日',n:'アンティオキア',img:'ant',t:'ローマ帝国の時代から栄えた、大きな町。城壁は12キロほどもあって、山の上までのび、塔は400もあったといわれる。中には畑も水もあり、十字軍の兵では、ぜんぶの門をふさぐことができなかった。'},
 {id:'horu',ch:9,y:'1097年 秋',n:'ほりをほった男たち',img:'ant:otoko',t:'ヤギ・シヤンは、キリスト教徒の男たちに、町の外のほりをほらせた。夕方、男たちが帰ると、門は開かなかった。「家族は、わたしが守る」と言ったと、歴史家イブン・アルアシールは書いている。'},
 {id:'toride9',ch:9,y:'1097年 11月ごろ',n:'とりで「マルルガール」',img:'ant:tori',t:'町から出てくる敵にそなえて、ボエモンの陣の近くの丘に、木と土のとりでを築いた。名前は「いやな見はり」というような意味だったといわれる。このあとも、門の前に一つずつとりでをふやしていく。'},
 {id:'genoa',ch:9,y:'1097年 11月17日',n:'ジェノヴァの船',img:'map:sima9',t:'イタリアの港町ジェノヴァから13そうの船が、近くの港に着いた。兵と職人と道具をはこんできたが、港から陣までの道は、町のすぐそばを通るので、とても危険だった。'},
 {id:'ue',ch:9,y:'1097年 12月',n:'冬の飢え',img:'ant:fuyu',t:'冬は寒く、雨がふりつづいた。食べ物はなくなり、7人に1人がうえて死んだと書く本もある。馬も、およそ700頭しかのこらなかった。'},
 {id:'esa',ch:9,y:'1097年 12月28日〜31日',n:'食べ物さがし',img:'ant:iti',t:'ボエモンとフランドル伯は、大軍をつれて食べ物をさがしに出た。とちゅうで、アンティオキアを助けに来たダマスカスの軍とぶつかり、追い返したが、食べ物は少ししか手に入らなかった。'},
 {id:'sora9',ch:9,y:'1097年 12月30日',n:'地震と赤い空',img:'ant:sora',t:'大きな地震があり、夜空が赤く光った。オーロラだったと考えられている。人びとは神のしるしだと思い、司教アデマールは、3日間の断食といのりをすすめた。'},
 {id:'nigeru',ch:9,y:'1098年 1月',n:'にげた二人',img:'ant:pier',t:'隠者ピエールと、「大工」とよばれた力持ちの騎士ギヨームが、夜明け前ににげ出した。タンクレードがつれもどし、ギヨームはボエモンの天幕で、ひと晩じゅう立たされた。'},
 {id:'saru',ch:9,y:'1098年 2月の初めごろ',n:'タティキオスが去る',img:'ant:tati',t:'アンナの本では、ボエモンにおどされて去ったことになっている。十字軍の側の本では、おそれてにげた、とある。どちらにしても、町を取っても、それをうけとる皇帝の役人が、いなくなった。'}""")
story(r"""const CH9=[
 {bg:'map:ant',tag:['1097年 10月','アンティオキア'],t:'アンティオキア。東の国ぐにと地中海をむすぶ道の上にあり、千年以上も栄えてきた。ここを通らなければ、エルサレムへは行けない。'},
 {bg:'ant',tag:['1097年 10月21日','オロンテス川の岸'],ev:'tuku9',sp:'tancred',right:1,t:'城壁が……山のてっぺんまで、のぼっていますよ。はしからはしまで歩いたら、何時間かかるんだろう。'},
 {bg:'ant',sp:'boemon_j',t:'10年あまり前まで、ここは帝国の町だった。力ずくで落ちたことは、ほとんどない。……さて、どこから手をつけるか。'},
 {bg:'ant:yagi',tag:['1097年 10月','アンティオキアの城壁の上'],pp:['yagis'],sp:'yagis',t:'なんという数だ……。いそいで、使いを出せ。ダマスカス、アレッポ、モスル。頭を下げてでも、助けをたのむのだ。'},
 {bg:'ant:yagi',sp:'yagis',t:'町の者の多くは、キリスト教徒だ。よい隣人たちだが……外の軍に門を開かれたら、この町は終わる。'},
 {bg:'ant:otoko',tag:['1097年 秋','アンティオキアの門の外'],ev:'horu',t:'ヤギ・シヤンは、キリスト教徒の男たちに、町の外のほりをほらせた。日がくれて、男たちが帰ってくると、門はしまっていた。'},
 {bg:'ant:otoko',sp:'armenia',t:'開けてくだされ！ 妻も、子も、中におるんじゃ！'},
 {bg:'ant:yagi',tag:['1097年 秋','城壁の上'],sp:'yagis',t:'……すまぬ。家族には、だれにも手を出させない。約束しよう。だが、そなたたちを、入れるわけにはいかぬのだ。'},
 {bg:'ant:aki',tag:['1097年 11月','十字軍の陣'],sp:'kishi_n',t:'いやあ、ここは天国ですね！ ぶどうも、麦も、牛もとりほうだい。わたしなんか、いちばんうまい所しか食べませんよ。'},
 {bg:'ant:aki',sp:'boemon_j',right:1,t:'のんきなことを。……兵は大勢いるのに、ふさげた門は、半分ほどだ。のこりの門から、敵が毎日のように出てきているのだぞ。'},
 {work:'toride9'},
 {bg:'ant:tori',tag:['1097年 11月','ボエモンの陣の近く'],ev:'toride9',t:'とりでのおかげで、不意をつかれることは少なくなった。だが、これで見はれるのは、たった一つの門だけである。'},
 {bg:'map:sima9',tag:['1097年 11月17日','聖シメオンの港'],ev:'genoa',t:'うれしい知らせもあった。イタリアの港町ジェノヴァから、13そうの船が着いたのだ。だが、港から陣までの道は、町から出てくる敵に、何度もおそわれた。'},
 {bg:'ant:fuyu',tag:['1097年 12月','雨の陣'],ev:'ue',bgm:'off',t:'冬が来た。来る日も来る日も、つめたい雨。天幕はくさり、食べ物は、もうどこにもない。朝になっても、起きてこない人が、ふえていった。'},
 {bg:'ant:iti',tag:['1097年 12月','十字軍の陣'],pp:['shonin'],sp:'shonin',t:'小麦ですかい。ろば1頭分で、金貨8枚になりますな。……山道をはこんでくるのも、命がけなんでさあ。'},
 {bg:'ant:iti',ev:'esa',sp:'tancred',right:1,t:'このあいだまで、その10分の1もしなかったぞ！ ……おじ上の隊も、大軍で食べ物をさがしに行って、ほとんど手ぶらで帰ってきたし。'},
 {bg:'ant:sora',tag:['1097年 12月30日 夜','十字軍の陣'],ev:'sora9',t:'その夜、大地が大きくゆれ、北の空が、血のように赤く光った。'},
 {bg:'ant:sora',sp:'ademar',t:'これは、神からのよびかけです。みなで、いのりましょう。……そして、のこった食べ物を、いちばん弱い者から配りましょう。'},
 {bg:'ant:pier',tag:['1098年 1月','ボエモンの天幕'],ev:'nigeru',t:'にげ出す者も出はじめた。タンクレードが、二人をつかまえてきた。力じまんの騎士と……もう一人は、民衆をここまでみちびいた、隠者ピエールだった。'},
 {bg:'ant:pier',sp:'pierre',t:'……おなかが、すいて……。気がついたら、歩いておりました。'},
 {bg:'ant:pier',sp:'boemon_j',right:1,t:'あなたの言葉を信じて、家をすてた者が、いまも外で雨にぬれている。……もう、二度と、にげないでくれ。'},
 {bg:'ant:tati',tag:['1098年 2月の初めごろ','帝国の将軍の天幕'],sp:'boemon_j',right:1,t:'ここだけの話だ、タティキオスどの。諸侯の中に、あなたを殺そうという者がいる。皇帝が、敵と手をむすんだ、とうたがっているのだ。'},
 {bg:'ant:tati',ev:'saru',sp:'tatik',t:'……ならば、わたしは、食べ物と船をたのみに、陛下のもとへ行こう。すぐにもどる。天幕は、ここに置いていく。'},
 {bg:'ant:tati',t:'タティキオスは、二度ともどらなかった。ボエモンが、わざとおどしたのか。ほんとうに心配したのか。書きのこした人によって、話はちがっている。'},
 {bg:'map:kyu9',tag:['1098年 2月','アンティオキアへ'],t:'そして、ヤギ・シヤンの願いが、とうとうとどいた。東のアレッポから、大きな援軍が近づいていた。十字軍にのこった馬は、およそ700頭だけである。'}
];""")
works(r"""/* 第9章の作業：とりでを築く */
WORKS.toride9=async function(){
 const W=$('#wk');W.classList.add('on');const D=t=>`<div class="wkday">アンティオキアの前${t?'　'+t:''}</div>`,TI=/* 上が北、右が東 */'<path d="M0 0 h100 v70 h-100z" fill="#a3aa72"/><path d="M0 70 V66 Q30 62 52 66 T100 58 V70z" fill="#8a8a62"/><path d="M0 26 Q26 32 50 23 T100 20" stroke="#5a94b0" stroke-width="6.5" fill="none"/><path d="M-3 33 h43 v31 h-43z" fill="#d8c8a8" stroke="#8a7a5a" stroke-width="3"/><path d="M6 40 h8 v6 h-8z M19 44 h8 v6 h-8z M8 52 h8 v6 h-8z M27 54 h7 v5 h-7z" fill="#a5674c"/><path d="M36.5 43 h7 v9 h-7z" fill="#5a3a22"/><circle cx="10" cy="10" r="8" fill="#1c2444" opacity=".8"/><path d="M10 3 l2.6 4.4 h-5.2z" fill="#ffd25a"/><text x="10" y="15.4" font-size="7.6" font-weight="700" text-anchor="middle" fill="#fff">北</text>',TE=(x,y)=>`<path d="M${x-6} ${y+5} l6 -10 l6 10z" fill="#b03028" stroke="#e8dcc0" stroke-width="1"/>`,TR=(x,y)=>`<g transform="translate(${x} ${y})"><path d="M-10 9 Q0 -3 10 9z" fill="#7f9a4c"/><path d="M-4 2 v-11 h8 v11z" fill="#7a5030"/><path d="M-6 -9 h3 v-3 h2 v3 h2 v-3 h2 v3 h3 v2 h-12z" fill="#5a3a22"/></g>`;
 await wkAsk(D(),'とりでを、どこに築く？','敵は、東側の門から出てきては、ボエモンの陣に矢を射て、すぐ町へにげこむ。とりでがあれば、早く気づいて、道をふさげる。赤いのが、ボエモンの陣だ。（図は、上が北、右が東）',[
  {k:'mae',n:'門の、すぐ目の前',svg:NO2D(TI+TE(74,38)+TE(85,44)+TR(53,48))},
  {k:'kawa',n:'川のむこうの、安全な所',svg:NO2D(TI+TE(74,38)+TE(85,44)+TR(36,13))},
  {k:'ok',n:'陣と門のあいだを見わたせる、小さな丘',svg:NO2D(TI+TE(74,38)+TE(85,44)+TR(62,60))}],
  {mae:'城壁の上から矢と石がふってくる。築く前に、作っている人がやられてしまう。',kawa:'たしかに安全だが、敵が出てきても、川のむこうからでは間に合わない。'});
 await wkOk(D(),'これだ！','丘の上なら、門が開くのが、すぐに見える。矢はとどきにくく、いざとなれば、陣から助けにも行ける。','とりでを築く');
 show('ant','tori');const A=SC.ant.api;A.reset();
 const PL=['杭','土台','やぐら'];for(let i=0;i<3;i++){let ok=false;while(!ok){ok=await wkGauge(D(PL[i]),['まず、とがった杭をぐるりと打つ。印が緑の所に来たら、打とう。','丸太を組んで、土台にする。すきまがないように。','いちばん上に、見はりの台。町の門まで、よく見える。'][i],2.2+i*.4,'打て！',[['ドスッ','コンッコンッ','ドーン！'][i],'ずれた…']);if(ok)await A.tatu(i,ok);
   if(!ok){wkSet(`${D(PL[i])}<p class="ng">まがってしまった。もう一度。</p>`);await wait(800);}else await wait(300);}}
 wkSet(`${D()}<b class="t">とりでができた！</b><p>兵たちは、このとりでに「マルルガール」という名前をつけた。「いやな見はり」というような意味だ。</p><button class="wkgo" data-v="1">つぎへ</button>`);await wkWait('button');W.classList.remove('on');
};""")
chapter("next:'つぎの章：長い城壁","{short:'第9章',sub:'第9章',name:'長い城壁',year:'1097年 10月〜1098年 2月',from:'map:ede',pre:CH9,battle:null,\n  did:'十字軍はアンティオキアをかこんだが、町は大きすぎた。冬の雨と飢えで、多くの人と馬を失い、帝国の将軍も去った。',\n  learn:'かこまれた側にも、かこんだ側にも、それぞれの苦しみがあった。ヤギ・シヤンは町を守るために、隣人だった男たちを外に出した。ボエモンたちは、食べ物のことを後まわしにして、冬に苦しんだ。強い軍も、食べ物がなければ戦えない。',\n  next:'つぎの章：湖のほとり（準備中）'}")
lib.save()
