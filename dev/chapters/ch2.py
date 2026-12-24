# 第2章「ラリッサ」（アレクシオスの側）
import sys;sys.path.insert(0,'chapters')
import lib;from lib import *
kn(""" mel:{c:'#7a2a6a',m:'#c8a048',md:'#92702a',lam:1,hl:'byz',pl:'#f0e8d8',w:'sword',sh:'kite',sc:'#7a2a6a',s2:'#f0d070',sp:'c',be:1,hr:'#4a3424',cp:'#6a1e5a',sk:'#dcae88'}, /* メリセノス（皇帝の身なり） */
 kep:{c:'#4a6a4a',m:'#a8a06a',md:'#7a7442',lam:1,hl:'bare',w:'bare',be:2,hr:'#6a6058',hs:'bowl',cp:'#4a6a4a',sk:'#d0a07a'},  /* ケファラス */
 kam:{c:'#a84a2a',m:'#7a6a50',md:'#5a4c38',lam:1,hl:'turk',w:'bare',be:2,hr:'#1c1410',cp:'#1f6a62',sk:'#cf9a6c'},             /* カミュレス */
 bri:{c:'#c89a30',w:'lance',sh:'kite',sc:'#e0b040',s2:'#2f5a8a',sp:'h',be:1,hr:'#6a4424'}                                       /* ブリエンヌ伯 */""")
ht("ro:{c:'#8a8468',h:'#5a5444',hr:'#d8d4cc',be:1}")
scene(r"""/* ラリッサ。base=城壁の中のケファラス mati=うえた町 suku=助かった町 */
function scLar(){seed=911;const g=new THREE.Group();const sD=sky('#6a90c0','#f0e0c0','#a09870'),sE=sky('#7a8088','#d0c4a8','#8a8468');g.add(sD,sE);const sun=dayL(g);flatGround(g,'#a89a70');for(let i=0;i<9;i++)g.add(place(jouB(2,2.1),-8+i*2,0,-8.4,Math.PI));for(let i=0;i<5;i++)g.add(place(touB(2.8,1.1),-8+i*4,0,-8.5,Math.PI));for(const x of [-1,1])for(let i=0;i<5;i++)g.add(place(ishi((i*2+(x>0))%4),x*rr(3.5,4.1),0,-.4-i*1.8,-x*Math.PI/2,1.75));g.add(place(dokyo(),1.6,0,-6.2,-.2,1.3));
 {const w=new THREE.Group();cy(w,.42,.46,.5,'#b8a888',0,.25,0,0,0,0,12);cy(w,.34,.34,.02,'#2a2420',0,.51,0,0,0,0,12);for(const s of [-1,1])bx(w,.06,1.2,.06,'#6a4628',s*.42,.6,0);bx(w,.96,.07,.07,'#6a4628',0,1.2,0);place(w,-1.35,0,-2.6);g.add(w);}
 const P=PH(g,['base','mati','suku']);const W=[];const p=(k,...a)=>{const q=put(P[k],...a);W.push(q);return q;};
 p('base','kep',-.15,.85,Math.PI-.25,1.5);p('base','by',1.0,.2,HR+.5);p('base','ba',-1.3,-.1,HL-.5);{const t=new THREE.Group();bx(t,.8,.05,.5,'#8a6640',0,.5,0);for(const [a,b] of [[-.35,-.2],[.35,-.2],[-.35,.2],[.35,.2]])bx(t,.05,.5,.05,'#6a4628',a,.25,b);bx(t,.3,.012,.22,'#f0e6d0',0,.535,.05);place(t,.55,0,-.55,.2,1.2);P.base.add(t);}
 {const s=p('mati','w1',-.7,.45,HL-.7);const b=put(P.mati,'bo',-.12,.65,HL-.4,1.0);W.push(b);}p('mati','h2',.85,.35,HR+.5);p('mati','ro',.35,-1.0,Math.PI+.2);p('mati','kep',-.1,-2.2,Math.PI,1.5);{for(const [x,z] of [[.7,.95],[1.1,.8]]){const b=mesh(cyl(.13,.1,.2,8),M('#a07848'),x,.1,z);b.rotation.z=1.4;P.mati.add(b);}}
 p('suku','kep',-.42,.75,HL-.6,1.5);p('suku','alx0',.42,.75,HR+.6,1.5);p('suku','w1',-1.25,-.4,HL-.8);p('suku','h2',1.25,-.4,HR+.8);p('suku','w3',.6,-1.4,Math.PI);p('suku','by',-.8,-1.7,Math.PI);{const c=niguruma();place(c,-.2,0,-2.6,.6,1.3);P.suku.add(c);for(let i=0;i<5;i++)sp(P.suku,.2,'#d8b878',-.45+(i%3)*.26,.82+(i>2?.25:0),-2.6-(i%2)*.25);}
 const cams={base:[0,.95,-.5,-.3,.85,5.7],mati:[0,.9,-.7,.3,1.0,5.9],suku:[0,.95,-.6,.3,.85,5.8]};return scRet({g,fog:['#ece0c4',16,60],cams,on(v){const k=P[v]?v:'base';for(const q in P)vis(P[q],q===k);const y=k!=='suku';vis(sE,y);vis(sD,!y);sun.intensity=y?.6:.9;},update(t){step(W,t,1.6,.006);}});}
/* テッサリアの野。base=槍をつき出した車 tani=くぼ地にかくれる夜 otori=おとりの旗（作業） toru=からっぽの陣 sima=川の中州のボエモン uma=せまい谷で馬をねらう */
function scTes(){seed=921;const g=new THREE.Group();const sD=sky('#5a9ce0','#f4e8c8','#a0a068'),sN=sky('#0a1024','#28345a','#0c0e18');g.add(sD,sN);const sun=dayL(g);flatGround(g,'#9c9850');g.add(ground('#9c9850',90,.14,40));for(let i=0;i<8;i++)g.add(place(mountain(rr(6,10),rr(4,7),i===3,'#8a9480'),-26+i*7,-.2,rr(-50,-38)));for(let i=0;i<16;i++)g.add(place(zoki(rr(1.2,2)),(i%2?1:-1)*rr(4.5,13),0,rr(-22,-3)));kusa(g,40,['#bcb458','#a0a04a']);
 const P=PH(g,['base','tani','otori','toru','sima','uma']);const W=[],R=[],K=[];const p=(k,...a)=>{const q=put(P[k],...a);W.push(q);return q;};const rd=(k,sk,c,x,z,r,s,o)=>{const q=rider(sk,c,o);place(q,x,0,z,r,s);q.userData.b=rnd()*6;q.userData.z=z;P[k].add(q);R.push(q);return q;};
 for(let i=0;i<4;i++){const c=niguruma();place(c,-1.75+i*1.15,0,-.7-(i%2)*.25,Math.PI/2,1.35);P.base.add(c);for(let j=0;j<4;j++){const q=new THREE.Group();poleM(q,0,0,0,'lance',-1.25);place(q,-2.05+i*1.15+j*.2,.55,-1.0-(i%2)*.25,0,1.3);P.base.add(q);}}for(let i=0;i<5;i++)p('base',i%2?'by':'by2',-1.6+i*.8,.55+(i%2)*.3,0);for(let i=0;i<9;i++)rd('base',['nk','nk2','nk3'][i%3],HC[i%5],-3.2+(i%5)*1.5+(i>4?.5:0),-7.4-(i>4?1.5:0),Math.PI+(i%5<2?-.5:i%5>2?.5:0),1.35,{flag:i===2?'bo':null});
 p('tani','alx0',-.4,.85,HL-.4,1.5);p('tani','ro',.45,.75,HR+.5);for(const [c,x,z,r] of [['white',-1.3,-.4,2.6],['bay',1.35,-.6,3.7],['black',-.2,-1.8,2.9],['chest',1.1,-2.4,3.3],['dun',-1.5,-2.6,2.7]]){P.tani.add(place(horse(c,c==='white'),x,0,z,r,1.42));}for(const [k,x,z] of [['byc',-.75,-1.0],['by',.75,-1.2],['byc',-.9,-3.0]]){const s=p('tani',k==='byc'?'pal0':'by2',x,z,Math.PI,1.42);}hillAt(P.tani,-6.4,-5,6,2.2,'#6a7044',.8);hillAt(P.tani,6.6,-5.5,6,2.4,'#6a7044',.8);P.tani.add(stars(),moonM(13,22,-70,2.4));glowL(P.tani,0,2.6,4.2,.55,11,'#c8d4ff');
 {const t=new THREE.Group();bx(t,1.3,.06,.7,'#8a6640',0,.62,0);for(const [a,b] of [[-.58,-.28],[.58,-.28],[-.58,.28],[.58,.28]])bx(t,.06,.62,.06,'#6a4628',a,.31,b);bx(t,.9,.012,.5,'#e8d8b0',0,.656,0);bx(t,.5,.014,.05,'#5a8ab0',-.1,.662,.05,0,.4);for(const [a,b,c] of [[-.25,-.12,'#b03028'],[.2,.1,'#7a2468'],[.32,-.1,'#7a2468']])cy(t,.03,.03,.06,c,a,.69,b);place(t,0,0,-.15,0,1.15);P.otori.add(t);}p('otori','alx0',-.72,.25,HL-.5,1.5);p('otori','mel',.78,.2,HR+.5,1.5);p('otori','kam',.1,-1.0,Math.PI,1.5);P.otori.add(place(hata('bz'),-1.35,0,-.9,.1,1.9),place(tento('#d8c8d8','#7a2468'),-.4,0,-3.4,0,1.9),place(horse('white',1),1.9,0,-1.3,2.4,1.4));
 for(const [x,z,c] of [[-1.9,-2.6,'#2f5a9a'],[1.9,-2.9,'#b03028'],[.1,-4.6,'#a89a7a'],[-3.6,-5,'#a89a7a'],[3.5,-5.2,'#2f5a9a']])P.toru.add(place(tento('#d8ccb0',c),x,0,z,-x*.12,1.6));{const h=hata('bo');place(h,.55,.05,-.9,.3,1.8);h.rotation.z=1.45;P.toru.add(h);for(const [x,z] of [[-1.0,-.7],[1.35,-1.2],[1.15,-.9]]){P.toru.add(place(mesh(box(.42,.3,.3),M('#8a5a34')),x,.15,z,rr(-.3,.3)));}}rd('toru','alx','white',-.2,.45,Math.PI-.4,1.55,{deco:1});rd('toru','byc','bay',-1.35,-.3,Math.PI-.5,1.4,{flag:'bz'});rd('toru','tk','dun',1.3,.1,Math.PI+.4,1.4);K.push(...[[-1.1,-1.8]].map(([x,z])=>{const q=kagari(.8);place(q,x,0,z);P.toru.add(q);return q;}));
 {const w=water(60,9,'#4a90b4');w.position.set(0,.03,-2.2);P.sima.add(w);const isl=mesh(cyl(2.3,2.6,.24,18),M('#b0a262'),0,.06,-.2);isl.scale.z=.62;P.sima.add(isl);for(const [x,z] of [[-1.75,-.9],[1.8,-.7],[.3,-1.35]])P.sima.add(place(zoki(1.0),x,.15,z));p('sima','boh0',-.1,.6,Math.PI-.3,1.62,.17);p('sima','n1',-1.05,.2,HL-.5,1.42,.17);p('sima','bri',1.05,.15,HR+.5,1.42,.17);const b=new THREE.Group();cy(b,.24,.17,.14,'#a07848',0,.09,0,0,0,0,10);for(let i=0;i<16;i++)sp(b,.05,i%4?'#5a2a6a':'#7a3a86',rr(-.16,.16),.17+rr(0,.07),rr(-.12,.12));place(b,.42,.18,.72,0,1.3);P.sima.add(b);const c=new THREE.Group();for(let i=0;i<8;i++)sp(c,.03,'#5a2a6a',(i%3-1)*.035,-Math.floor(i/3)*.045,0);place(c,.16,.76,.78,0,1.3);P.sima.add(c);}
 hillAt(P.uma,-5.4,-3.6,4.6,3.6,'#8a8a50',1.3);hillAt(P.uma,5.6,-3.8,4.6,3.8,'#8a8a50',1.3);for(let i=0;i<8;i++)p('uma',i%2?'ba':'bb',(i<4?-1:1)*(.75+(i%4)*.42),.5-(i%4)*.75,(i<4?-.35:.35),1.42,.0);for(let i=0;i<4;i++)rd('uma',['nk','nk2','nk3','bri'][i],HC[i],-.75+i*.5,-5.2-(i%2)*1.1,Math.PI,1.35,{flag:i===1?'bo':null});for(const [c,x,z,r] of [['bay',-.35,-3.2,1.2],['grey',.7,-3.7,-1.4]]){const h=horse(c);place(h,x,.16,z,r,1.35);h.rotation.z=1.35;P.uma.add(h);}for(const [k,x,z] of [['nk2',.15,-3.3],['nk3',-.9,-3.7]])p('uma',k==='nk2'?'ns':'ns2',x,z,Math.PI);const ya=yaTaba(P.uma,14,[0,1.2,.2],[0,.3,-4.4],2.2,.8,1.4);
 const cams={base:[0,.95,-2.6,.9,1.9,6.8],tani:[0,.95,-.6,-.3,.85,5.8],otori:[0,.95,-.4,.3,1.0,5.7],toru:[0,1.05,-.9,.5,1.0,6.3],sima:[0,.95,-.6,-.4,1.0,5.8],uma:[0,.9,-2.2,.2,1.7,6.8]};return scRet({g,fog:['#ece2c0',18,85],cams,on(v){const k=P[v]?v:'base';for(const q in P)vis(P[q],q===k);const n=k==='tani';vis(sN,n);vis(sD,!n);sun.intensity=n?.3:.85;sun.color.set(n?'#9ab0f0':'#fff2d6');const f=n?'#1c2744':'#ece2c0';this.fog=[f,n?10:18,n?48:85];if(scene.fog&&cur===this)scene.fog.color.set(f);},update(t){step(W,t,1.8,.007);R.forEach(r=>gallop(r.userData.h,t*2+r.userData.b,.14));ya((t*.45)%1.15);K.forEach(k=>{k.userData.f.scale.y=1+.2*Math.sin(t*11);});}});}""","lar:scLar,tes:scTes")
rep("const P=PH(g,['base','va','nor','kaeru']);const K=[];const kb=","const P=PH(g,['base','va','nor','kaeru','kam','kyu']);const K=[];const kb=")
rep(" const cams={base:[0,.9,-.5,-.35,.8,5.6],va:"," kb('kam',-.95,-.5,1.0);put(P.kam,'alx0',-.42,.8,HL-.5,1.5);put(P.kam,'kam',.45,.8,HR+.5,1.5);put(P.kam,'tk0',1.4,-.2,HR+.4);put(P.kam,'tk',1.75,-1.3,HR+.2);put(P.kam,'by',-1.6,.0,HL-.4);P.kam.add(place(hata('se'),.95,0,-1.3,.1,1.8),place(hata('bz'),-.3,0,-1.5,.1,1.8));for(const [c,x,z,r] of [['dun',.2,-2.4,2.7],['bay',2.2,-2.4,3.5]])P.kam.add(place(horse(c),x,0,z,r,1.4));\n kb('kyu',.95,-.5,1.0);put(P.kyu,'boh0',-.5,.8,HL-.4,1.62);put(P.kyu,'nk3',.45,.7,HR+.5);put(P.kyu,'n1',1.25,.15,HR+.5);put(P.kyu,'bri',-1.5,-.5,HL-.4);put(P.kyu,'ns',.1,-1.3,Math.PI);P.kyu.add(place(tento('#a89a7a','#b03028'),-.5,0,-3.2,0,1.9),place(hata('bo'),1.7,0,-1.6,.1,1.8));\n const cams={kam:[0,.95,-.5,.3,.8,5.7],kyu:[0,.95,-.5,-.3,.8,5.7],base:[0,.9,-.5,-.35,.8,5.6],va:")
mapv(R=""" R.lar=grp(route([[21.6,39.55],[22.2,39.62]],red,.06));R.lar.add(hring(22.42,39.64,'#ffd25a',.7));
 R.turk=grp(route([[29.6,40.35],[29.0,40.8]],tea(),.09),route([[28.7,41.02],[27.2,41.0],[25.2,40.95],[23.3,40.65]],pur(),.1),route([[23.0,40.55],[22.6,40.1],[22.45,39.8]],pur(),.1));R.turk.add(hring(29.72,40.43,'#6af0d8',1.0),hring(22.42,39.64,'#ffd25a',1.0));
 R.kae=grp(route([[22.2,39.6],[21.5,40.3],[21.2,40.5]],red,.07),route([[21.0,40.55],[20.2,40.6],[19.5,40.45]],red,.07),route([[19.2,40.35],[18.8,40.2],[18.55,40.14]],red,.07));R.kae.add(hring(18.45,40.12,'#ffd25a',.8));""",
labels="L('ラリッサ',22.7,39.95,'big',.3,'lar|kae'),L('テッサリア',22.0,39.2,'pv',.2,'lar'),L('ヨアニナ',20.8,39.35,'',.2,'lar'),L('ニカイア',30.2,40.05,'big',.3,'turk'),L('コンスタンティノープル',28.0,41.75,'hl',.4,'turk'),L('ラリッサ',22.9,39.25,'big',.3,'turk'),L('カストリア',21.2,40.95,'',.2,'kae'),L('アウロン',19.6,40.8,'hl',.2,'kae'),L('イタリア',18.0,40.5,'pv',.2,'kae')",
cam="lar:cm(21.9,39.6,12,5.5),turk:cm(26.0,40.4,30,12),kae:cm(20.2,40.1,20,9)",pan="turk:[cm(29.3,40.4,18,8),cm(23.6,40.0,17,8)]",tex="lar:'aft',turk:'aft',kae:'aft'")
por(r""" kefalas:svgP(kao('#d0a07a',24,30)+kusS('#4a6a4a','#4a6a4a',1)+kamiS('#6a6058','bowl')+mayu(2,3.4,'#4a4440')+me(76,.9)+hana()+siwa+kuti(-1)+hige('#6a6058',3)),
 melis:svgP(kao('#dcae88',24,30)+kusS('#7a2a6a','#6a1e5a',1)+mayu(1,3.2,'#3a281a')+me(76,1.05)+hana()+kuti(1)+hige('#4a3424',2)+kabuN('byz','#d8b858')),
 kamyres:svgP(kao('#cf9a6c',24,31)+kusS('#a84a2a','#1f6a62')+mayu(3,3.6,'#1c1410')+me(75,.95)+hana()+kuti(1)+hige('#1c1410',3)+`<path d="M44 52 C46 34 60 18 70 4 C80 18 94 34 96 52Z" fill="#aab2ba"/><path d="M38 60 Q70 44 102 60 L100 50 Q70 34 40 50Z" fill="#6a4c34"/>`),
 roujin:svgP(kamiU('#d8d4cc','')+kao('#d8a880',23,30)+humei('#8a8468','#d8ccb0')+kamiS('#d8d4cc','bowl')+mayu(0,3,'#c8c4bc')+me(77,.8)+hana()+siwa+kuti(1)+hige('#d8d4cc',3))""",
"kefalas:'ケファラス',melis:'メリセノス',kamyres:'カミュレス',roujin:'土地の老人'")
yomi("総督:そうとく 義理:ぎり 義:ぎ 給料:きゅうりょう 財宝:ざいほう 手紙:てがみ 商売:しょうばい 税:ぜい 半年:はんとし 作戦:さくせん")
people(""" kefalas:{n:'レオン・ケファラス',y:'Leo Kephalas',k:'ラリッサを守る将軍',t:'食べ物がなくなっても、半年のあいだ町を守りぬいた。皇帝に、早く助けに来てほしいと、はげしい調子の手紙を書いている。',ch:2,col:BL},
 melis:{n:'メリセノス',y:'Melissenos',k:'アレクシオスの姉か妹の夫',t:'同じころに皇帝を名のったこともあるが、アレクシオスと話し合って、高い位をもらった。ラリッサでは、皇帝の旗を持って、おとりになった。皇帝の弟アドリアノスだったと書く本もある。',ch:2,col:BL},
 kamyres:{n:'カミュレス',y:'Kamyres',k:'セルジューク朝の将軍',t:'スルタンのスライマーンが、アレクシオスを助けるために送った、およそ7000人の兵をひきいた。',ch:2,col:'#3fc0a8'},
 suley:{n:'スライマーン',y:'Suleiman',k:'小アジアのセルジューク朝の君主',t:'ニカイアを都にした。アレクシオスとは、争いながらも約束をむすび、兵を貸した。このあと、息子のクルチ・アルスラーンがあとをつぐ。',ch:2,grp:1}""")
rep("seljuk:mon_(","suley:mon_(`<circle cx=\"70\" cy=\"78\" r=\"30\" fill=\"none\" stroke=\"#e8c458\" stroke-width=\"4\"/><path d=\"M52 66 L88 90 M88 66 L52 90 M70 54 V102\" stroke=\"#f4efe2\" stroke-width=\"4\"/>`,'#1a5a54','#e8c458'),\n seljuk:mon_(")
chart(""" {h:900,nodes:{alexios:[180,240],boemon:[180,600],robert:[65,760],kefalas:[60,400],melis:[60,80],kamyres:[300,200],suley:[295,50],venezia:[300,400]},rels:[
  {a:'suley',b:'kamyres',l:'兵を送る',ev:'turk',t:'スライマーンは、およそ7000人の兵を貸した。'},
  {a:'alexios',b:'kamyres',l:'手を組む',m:.5,ev:'turk',t:'小アジアでは土地を争う相手だったが、ノルマン人と戦うために助けをたのんだ。'},
  {a:'alexios',b:'melis',l:'旗をあずける',ev:'laris',t:'皇帝のしるしを持ったおとりを見て、ボエモンは、そこに皇帝がいると思いこんだ。'},
  {a:'alexios',b:'kefalas',l:'助けに行く',m:.45,ev:'siege',t:'ケファラスは半年のあいだ、皇帝が来るのを信じて町を守った。'},
  {a:'boemon',b:'kefalas',l:'町をかこむ',m:.55,ev:'siege',t:'ボエモンは攻める道具も使ったが、町は落ちなかった。'},
  {a:'alexios',b:'boemon',l:'3度めの対決',m:.5,ev:'laris',t:'2度つづけて負けたアレクシオスが、はじめてボエモンに勝った。'},
  {a:'alexios',b:'venezia',l:'商売の特別な約束',m:.6,ev:'kane',t:'ヴェネツィアの商人は、帝国の中で税をはらわずに商売ができるようになった。かわりに、海から皇帝を助けた。'},
  {a:'boemon',b:'robert',l:'お金をたのみに',m:.5,ev:'kane',t:'兵の給料をはらうため、ボエモンは父のいるイタリアへもどった。'}]}""")
events(""" {id:'takara',ch:2,y:'1082年',n:'教会の宝をとかす',img:'kyuden:takara',t:'国の金ぐらが、からになっていたので、アレクシオスは教会の金や銀の器を集め、兵をやとうお金にした。教会からは、強い反対が出た。'},
 {id:'ioa',ch:2,y:'1082年',n:'車と鉄のびし',img:'tes',b:1,t:'アレクシオスは、槍をつき出した車や、馬の足をさす鉄のびしで、騎士の突撃を止めようとした。ボエモンは、横からまわりこんで、2度ともやぶった。戦いの順番は、本によってちがう。'},
 {id:'siege',ch:2,y:'1082年 11月〜1083年',n:'ラリッサをかこむ',img:'lar',b:1,t:'ボエモンはラリッサの町を半年のあいだかこんだ。将軍ケファラスは、食べ物がなくなっても町をわたさなかった。'},
 {id:'turk',ch:2,y:'1083年 春',n:'スルタンの助け',img:'jin:kam',t:'小アジアのセルジューク朝の君主スライマーンが、およそ7000人の兵を送った。宗教がちがっても、国の都合で手を組むことは、めずらしくなかった。'},
 {id:'laris',ch:2,y:'1083年',n:'ラリッサの戦い',img:'tes:toru',b:1,t:'皇帝の旗を持ったおとりがにげるふりをし、ボエモンを遠くへさそい出した。そのすきに、皇帝がノルマン軍の陣をうばった。戦いの月は、春とも夏ともいわれる。'},
 {id:'uma',ch:2,y:'1083年',n:'馬を射よ',img:'tes:uma',b:1,t:'アレクシオスは、よろいの騎士ではなく、馬をねらうように弓兵へ命じた。馬をおりた騎士は、重いよろいで思うように動けなかった。'},
 {id:'kane',ch:2,y:'1083年',n:'はらえない給料',img:'jin:kyu',t:'アレクシオスは、ノルマン軍の貴族たちに、給料をもとめるようすすめたと伝えられる。ボエモンははらうことができず、軍はばらばらになった。デュッラキウムも、ヴェネツィアの助けで帝国が取りもどした。'}""")
rep("const P=PH(g,['base','iru']);const W=[];for(const k of ['base','iru'])","const P=PH(g,['base','iru','takara']);const W=[];for(const k of ['base','iru','takara'])")
rep(" const cams={base:[0,.95,-.6,-.3,.8,5.8],iru:"," put(P.takara,'alx0',-.62,.6,HL-.6,1.5);put(P.takara,'gr',.68,.6,HR+.6,1.46);put(P.takara,'d1',-1.3,-.5,HL-.4);put(P.takara,'gr',1.4,-.3,HR+.5);{const t=new THREE.Group();bx(t,1.1,.06,.6,'#7a4a30',0,.55,0);for(const [a,b] of [[-.48,-.22],[.48,-.22],[-.48,.22],[.48,.22]])bx(t,.06,.55,.06,'#5a3420',a,.27,b);for(const [x,z,r,h] of [[-.35,.05,.09,.2],[-.1,-.08,.07,.26],[.12,.08,.1,.12],[.36,-.04,.08,.22]]){cy(t,r,r*.5,h*.55,'#f0c84a',x,.58+h*.75,z);cy(t,.02,.02,h*.4,'#d8a83a',x,.58+h*.3,z);cy(t,r*.7,r*.8,.03,'#f0c84a',x,.6,z);}place(t,.03,0,-.25,0,1.15);P.takara.add(t);}\n const cams={takara:[0,.95,-.5,.3,.85,5.6],base:[0,.95,-.6,-.3,.8,5.8],iru:")
rep("on(v){const k=v==='iru'?v:'base';for(const q in P)vis(P[q],q===k);},update(t){step(W,t,1.6,.006);}});}\n/* 南イタリアの山","on(v){const k=P[v]?v:'base';for(const q in P)vis(P[q],q===k);},update(t){step(W,t,1.6,.006);}});}\n/* 南イタリアの山")
story(r"""const CH2=[
 {bg:'tes',tag:['1082年 春','ギリシアの北西'],ev:'ioa',t:'アレクシオスは、考えつづけていた。あの騎士の突撃さえ止めれば、勝てるはずだ。――そこで、槍をつき出した車を、軍の前にならべてみた。'},
 {bg:'tes',sp:'boemon_k',t:'車か。おもしろい。……ならば、正面から行かなければいい。左右からまわりこめ！'},
 {bg:'tes',note:'鉄のびし：とがった先が、かならず上を向く道具',t:'つぎの戦いでは、馬の足をさす鉄のびしを、地面にばらまいた。けれども、それもボエモンに見ぬかれてしまった。'},
 {bg:'jin',tag:['1082年','皇帝の陣'],sp:'alexios',t:'ギスカールの息子め。ただの力じまんではない。……わたしの考えを、先に読んでいる。'},
 {bg:'kyuden:takara',tag:['1082年','コンスタンティノープル'],ev:'takara',t:'新しい兵をやとう金も、もうない。アレクシオスは、教会にある金や銀の器を集めて、とかすことにした。'},
 {bg:'kyuden:takara',sp:'alexios',t:'神の家の宝に手をつけるのは、つらい。だが、国がほろびれば、その家ものこらないのだ。'},
 {bg:'map:lar',tag:['1082年 11月','テッサリア'],t:'そのあいだに、ボエモンはギリシアのゆたかな平野、テッサリアへ進み、ラリッサの町をかこんだ。'},
 {bg:'lar:mati',tag:['1083年 春','ラリッサ'],ev:'siege',t:'冬がすぎ、かこまれて半年。町の食べ物は、底をついていた。'},
 {bg:'lar',tag:['1083年 春','ラリッサの城壁の中'],pp:['kefalas'],sp:'kefalas',t:'陛下。食べてよい物は、もうありません。食べてはならないとされる物まで、食べました。どうか、いそいでください！'},
 {bg:'map:turk',tag:['1083年 春','小アジアからテッサリアへ'],pp:['suley'],t:'手紙を読んだアレクシオスは、思いがけない相手に助けをたのんだ。小アジアのセルジューク朝の君主、スライマーンである。'},
 {bg:'jin:kam',tag:['1083年 春','皇帝の陣'],pp:['kamyres'],ev:'turk',sp:'kamyres',right:1,t:'スルタンの命令で、7000の兵をつれてまいりました。われらの弓を、お役に立てましょう。'},
 {bg:'jin:kam',t:'きのうまで、土地を争っていた相手である。けれどもアレクシオスは、国を守るためなら、だれとでも話をした。'},
 {bg:'tes:tani',tag:['1083年','ラリッサの近く 夜'],sp:'roujin',right:1,t:'このあたりの土地なら、目をつぶっても歩けます。……川のむこうに、深いくぼ地がありましてな。大勢でいても、外からは見えませぬ。'},
 {bg:'tes:tani',sp:'alexios',t:'くぼ地か。……正面からぶつかれば、また負ける。どうすれば、あの騎士たちを、陣からはなれさせることができるだろう。'},
 {work:'otori'},
 {bg:'tes:otori',tag:['1083年','皇帝の陣'],pp:['melis'],sp:'melis',right:1,t:'わたしが、陛下のかわりに、この旗をかかげるのですな。……ボエモンが、本気で追ってきますぞ。'},
 {bg:'tes:tani',tag:['1083年','くぼ地 夜'],t:'その夜。アレクシオスは、えりぬきの兵とともに、くぼ地にかくれた。だれもが、ひざをつき、馬のたづなをにぎったまま、朝を待ったと伝えられる。'}
];
const B2=[
 {t:'夜が明けた。野のむこうに、紫の布をかけた馬と、皇帝の旗がひるがえっている。'},
 {sp:'boemon_k',t:'あそこに皇帝がいるぞ！ 全軍、旗をめざせ。きょうこそ、とらえてやる！'},
 {sp:'alexios_k',right:1,t:'……まだだ。まだ動くな。ボエモンが、陣からはなれるまで待つのだ。'}
];
const FE2=[{sp:'melis',t:'よし、にげろ、にげろ！ 旗を高くかかげたままだ！'},{sp:'boemon_k',right:1,t:'皇帝がにげるぞ！ 追え！'}];
const TA2=[{t:'騎士たちは、陣からどんどんはなれていく。そのとき、くぼ地から、いっせいに声が上がった。'},{sp:'alexios_k',t:'いまだ！ ノルマン軍の陣へ、進め！'}];
const T2A=[{sp:'boemon_k',t:'待っていられるか。こちらから行くぞ、つっこめ！'}];
const T2B=[{sp:'boemon_k',t:'おかしい……。にげているのに、軍がくずれない。まさか、あの旗は――'},{t:'ノルマン軍の陣から、2つの隊が、皇帝の軍へ向かってきた。'}];
const CAP2=[{t:'皇帝の軍が、ノルマン軍の陣にとびこんだ。天幕がたおれ、赤い旗が引きおろされる。'},{sp:'alexios_k',t:'やったぞ。食べ物も、武器も、のこらずもらっていく！'}];
const DU2=[{sp:'boemon_k',t:'おまえは……皇帝ではないな！'},{sp:'melis',right:1,t:'いまごろ気がついたか。ほんものは、べつの所にいる！'}];
const DU3=[{sp:'boemon_k',t:'こんな所にいたのか、アレクシオス！'},{sp:'alexios_k',right:1,t:'3度つづけて、同じ手で負けると思うな！'}];
const POST2=[
 {bg:'tes:toru',tag:['1083年','うばわれたノルマン軍の陣'],ev:'laris',t:'おとりを追いかけていた騎士たちは、自分たちの陣がうばわれたことに、まだ気づいていなかった。'},
 {bg:'tes:sima',tag:['1083年','川の中の島'],t:'そのころボエモンは、勝ったつもりで、川の中の小さな島で休んでいた。仲間とぶどうを食べていたと伝えられる。'},
 {bg:'tes:sima',sp:'boemon',note:'オオカミの口：皇帝の軍がにげていった谷の名前',t:'はっはっは。アレクシオスのやつ、オオカミの口に、にげこんでいったわ！'},
 {bg:'tes:sima',sp:'kishi_n',right:1,t:'たいへんです！ 陣が、皇帝にうばわれました！'},
 {bg:'tes:uma',tag:['つぎの日','せまい谷'],ev:'uma',sp:'alexios',t:'人ではなく、馬を射よ。馬をおりた騎士は、重いよろいで、歩くだけでせいいっぱいだ。'},
 {bg:'tes:uma',t:'ボエモンは兵を集めて、ふみとどまろうとした。だが、旗を持つ兵がたおれると、列はくずれ、ノルマン軍は西へ引きあげていった。'},
 {bg:'lar:suku',tag:['1083年','ラリッサ'],sp:'kefalas',t:'陛下！ 信じて、お待ちしておりました。……町の者に、パンをいただけますか。'},
 {bg:'kyuden',tag:['1083年','コンスタンティノープルの宮殿'],sp:'alexios',t:'つぎは、槍ではなく、手紙で戦う。ノルマン軍の貴族たちに、こう書いておくれ。――ボエモンどのから、給料はもらっているか、と。'},
 {bg:'jin:kyu',tag:['1083年','ノルマン軍の陣'],ev:'kane',bgm:'senate',sp:'kishi_n',right:1,t:'もう2年半も、給料をいただいていません！ はらっていただけないなら、皇帝のところへ行きます！'},
 {bg:'jin:kyu',bgm:'senate',sp:'boemon',t:'……わかった。イタリアへもどって、父上に金をたのんでくる。それまで、ここを守っていてくれ。'},
 {bg:'map:kae',tag:['1083年','テッサリアから'],t:'けれども、大将がいなくなると、兵たちはつぎつぎに国へ帰っていった。父とボエモンが2年かけて取った土地は、ほとんど帝国にもどった。'},
 {bg:'hama:hero',tag:['1083年の終わり','イタリアの海べ'],sp:'boemon',t:'戦いでは、2度も勝ったのだ。それなのに……。アレクシオス・コムネノス。わすれないぞ、その名を。'}
];""")
works(r"""/* 第2章の作業：おとりの旗 */
WORKS.otori=async function(){
 const W=$('#wk');W.classList.add('on');const D=`<div class="wkday">ラリッサの近く</div>`,JINA='<path d="M66 12 l8 -8 l8 8z" fill="#b03028"/><rect x="67" y="12" width="14" height="7" fill="#d8ccb0"/>',HA=(x,y,c)=>`<path d="M${x} ${y} v-17" stroke="#5a3a22" stroke-width="1.6"/><path d="M${x} ${y-17} h10 v8 h-10z" fill="${c}"/>`,BZ=(x,y)=>`<g transform="translate(${x} ${y})"><path d="M-3 -1 l1 -9 h5 l1 9z" fill="#7a2a6a"/><circle cx=".6" cy="-12" r="2.7" fill="#dcac84"/><path d="M-2.8 -13 q3.4 -7 6.8 0z" fill="#e8c458"/></g>`;
 await wkAsk(D,'騎士たちを、どうやって陣からはなす？','ボエモンの陣には、食べ物も武器も、かえの馬もある。そこを守っているのは、とても強い騎士たちだ。',[
  {k:'yoru',n:'夜の間に、全軍で陣へ攻めこむ',svg:NO2D(JINA+[0,1,2,3].map(i=>BZ(26+i*13,50-(i%2)*8)).join('')+'<path d="M50 34 V24" stroke="#fff" stroke-width="2"/><rect width="100" height="70" fill="#0a1430" opacity=".35"/>')},
  {k:'ok',n:'皇帝の旗をほかの将軍に持たせて、にげるふりをする',svg:NO2D(JINA+HA(22,56,'#8a1e4a')+BZ(18,58)+KB2D(52,36,0)+'<path d="M46 46 Q38 50 32 52" stroke="#fff" stroke-width="2" fill="none" stroke-dasharray="4 3"/>')},
  {k:'matu',n:'ラリッサの町に入って、いっしょに守る',svg:NO2D('<path d="M30 58 V30 h5 v4 h5 v-4 h5 v4 h5 v-4 h5 v4 h5 v-4 h5 v28z" fill="#d8c8a8"/>'+BZ(47,54)+KB2D(16,30)+KB2D(86,30))}],
  {yoru:'陣には見はりがいる。明かりがついて、騎士たちがとび出してきたら、また正面からの戦いになってしまう。',matu:'町には、もう食べ物がない。味方がふえた分だけ、早くうえてしまう。'});
 await wkOk(D,'これだ！','ボエモンがいちばんほしいのは、皇帝をとらえる手がら。旗と、皇帝の馬につける紫の布を見れば、かならず追ってくる。ほんものの皇帝は、そのあいだにくぼ地で待つ。','つぎへ');W.classList.remove('on');
};""")
battle(r"""/* ---------- 第2章 ラリッサ：おとりで騎士をさそい出し、くぼ地から陣へ ---------- */
const MAPLA=['PPPPPIIF','PPPPPIIF','PPPPPPPd','PPPPPPdd','PPPPPPdd','PPPPPPdd','PPPPPFdd','oPPPPPFF','ooPPPPPF','FoPPPPPP'];
function mkUnitsLA(){
 const R=o=>bu(Object.assign({side:'r',ban:'bz'},o)),E=o=>bu(Object.assign({side:'e'},o)),K=(id,sk,col,x,y)=>E({id,name:'ノルマンの騎士',sk,cav:1,lan:1,chase:1,col,x,y,mhp:26,atk:9,def:5,mov:4,mode:'wait'});
 const a=[R({id:'hero',ld:1,cav:1,name:'アレクシオス',sk:'alx',col:'white',deco:1,x:7,y:5,mhp:30,atk:8,def:5,mov:4}),R({id:'c1',name:'帝国の騎兵',sk:'byc',cav:1,col:'bay',x:6,y:5,mhp:24,atk:8,def:4,mov:4}),R({id:'c2',name:'帝国の騎兵',sk:'byc',cav:1,col:'black',x:7,y:6,mhp:24,atk:8,def:4,mov:4}),R({id:'tk1',name:'騎馬の弓兵',sk:'tk',ban:'se',cav:1,col:'dun',x:6,y:4,mhp:20,atk:6,def:3,mov:4,pila:4,sling:true,um:1}),
  R({id:'mel',ld:1,cav:1,name:'メリセノス',sk:'mel',col:'white',deco:1,big:1,x:2,y:5,mhp:30,atk:7,def:6,mov:4,otori:1}),R({id:'i1',name:'帝国の歩兵',sk:'by',ban:null,x:1,y:5,mhp:26,atk:8,def:5,mov:3,otori:1}),R({id:'i2',name:'帝国の歩兵',sk:'by2',ban:null,x:3,y:5,mhp:26,atk:8,def:5,mov:3,otori:1}),R({id:'a1',name:'帝国の弓兵',sk:'ba',ban:null,x:2,y:6,mhp:20,atk:6,def:3,mov:4,pila:5,sling:true,um:1,otori:1}),R({id:'tk2',name:'騎馬の弓兵',sk:'tk',ban:'se',cav:1,col:'bay',x:3,y:6,mhp:20,atk:6,def:3,mov:4,pila:4,sling:true,um:1,otori:1}),
  E({id:'bo',name:'ボエモン',sk:'boh',cav:1,lan:1,chase:1,ld:1,big:1,deco:1,col:'white',ban:'bo',x:2,y:2,mhp:42,atk:10,def:6,mov:4,mode:'wait'}),E({id:'br',name:'ブリエンヌ伯',sk:'bri',cav:1,lan:1,chase:1,big:1,col:'grey',ban:'ro',x:3,y:2,mhp:30,atk:9,def:5,mov:4,mode:'wait'}),K('k1','nk','bay',1,2),K('k2','nk2','black',4,2),K('k3','nk3','chest',2,1),K('k4','nk','dun',3,1),
  E({id:'s1',name:'陣を守る歩兵',sk:'ns',x:5,y:2,mhp:20,atk:7,def:4,mov:3,mode:'hold',shield:true}),E({id:'s2',name:'陣を守る歩兵',sk:'ns2',x:6,y:1,mhp:20,atk:7,def:4,mov:3,mode:'hold',shield:true}),E({id:'x1',name:'陣を守る弩の兵',sk:'gen',x:5,y:0,mhp:18,atk:7,def:3,mov:3,mode:'hold'})];
 a.forEach(u=>{u.hp=u.mhp;u.done=false;u.gone=false;});return a;
}
async function turnLA(){const t=F.turn;S.busy=true;
 if(t===4&&!F.feinted){F.feinted=F.turned=true;await talk(T2A);U.forEach(e=>{if(e.side==='e'&&!e.gone&&e.mode==='wait')e.mode='atk';});}
 if(t===6){await talk(T2B);for(const [id,sk,x] of [['z1','ns',4],['z2','ns2',5]])spawnU({id,name:'もどってきた歩兵',sk,side:'e',x,y:0,mhp:22,atk:8,def:5,mov:3,pila:0,mode:'atk'},[[3,0],[4,1],[2,0],[6,0]]);for(const u of U.filter(u=>u.chase&&!u.gone))u.mov=5;}
 S.busy=false;render();}
function decorLA(g){const np=o=>o.traverse(q=>q.userData.noPick=1),ad=(o,x,y,z,r=0,s=1)=>{place(o,x,y,z,r,s);np(o);g.add(o);return o;};
 for(let i=0;i<44;i++){const s=i%2?1:-1;ad(rnd()<.2?pine(rr(1.2,1.8)):zoki(rr(1.2,1.9)),s*rr(W/2+.7,W/2+8),0,rr(-H/2-7,H/2+3));}
 for(let y=0;y<H;y++)for(let x=0;x<W;x++){const c=MAP[y][x],p=wp(x,y);if(c==='d'&&rnd()<.8)for(let k=0;k<5;k++){const m=mesh(cone(.022,.26,4),M('#7a8a44'),p.x+rr(-.42,.42),.11,p.z+rr(-.42,.42),false);np(m);g.add(m);}if(c==='o')for(let k=0;k<4;k++){const m=mesh(cone(.02,.24,4),M('#8a9a4a'),p.x+rr(-.4,.4),.1,p.z+rr(-.4,.4),false);np(m);g.add(m);}}
 for(const [x,z,c] of [[1.4,-.9,'#b03028'],[2.7,-1.3,'#2f5a9a'],[.2,-1.4,'#a89a7a'],[4.0,-.8,'#a89a7a']])ad(tento('#d8ccb0',c),x,0,-H/2+z,0,1.1);for(const x of [.8,2.1,3.3])ad(hata('bo'),x,0,-H/2-.55,0,1.4);
 for(let i=0;i<7;i++){ad(jouB(2,1.7),-6+i*2,0,-H/2-7.5);ad(touB(2.3,.9),-7+i*2,0,-H/2-7.5);}ad(dokyo(),-2,0,-H/2-9.6,0,1.4);for(const [x,z,r,h] of [[-13,-30,8,5],[0,-34,10,6],[12,-31,8,5]])hillAt(g,x,z,r*1.5,h*.7,'#8e9a80',.5);}""",
r""" larissa:{id:'larissa',pside:'皇帝の軍',name:'ラリッサの戦い',era:'1083年',par:6,map:MAPLA,pre:B2,units:mkUnitsLA,decor:decorLA,onTurn:turnLA,strip:true,gcol:'#a09a54',minR:.3,eauraT:'大将のはげまし',feint:true,feintBy:'mel',feintW:u=>u.otori,feintTalk:FE2,turnTalk:TA2,capt:'I',captN:2,captPop:'陣にとびこんだ',captT:CAP2,duel:[['bo','mel',DU2],['bo','hero',DU3]],
  tn:{P:'野',o:'しめった草地',F:'林',d:'くぼ地',I:'ノルマン軍の陣'},tx:{I:'ここに味方の2部隊が入ると勝ち',d:'外から見えにくい'},top:{P:['#a8a058','#a49c54'],o:['#7a8a52','#768650'],F:['#6a8242','#6e8646'],I:['#c89a88','#c29482'],d:['#7e8a4a','#7a8646']},
  note:'ノルマン軍の陣（赤いマス）に、<b>2部隊が入れば勝ち</b>。ただし、陣の前には強い騎士たちがいる。左の<b>メリセノス</b>は皇帝の旗を持つおとり。メリセノスを選ぶと、1回だけ「<b>退くふりをする</b>」が使える。騎士たちが追いかけていったら、右のくぼ地にいるアレクシオスたちで陣をめざそう。弓兵は馬をねらうので、<b>矢が当たった騎士は、動きがおそくなり、突撃もできなくなる</b>。',
  goal:['ノルマン軍の陣に、2部隊が入る','アレクシオスかメリセノス（金の輪）が退く'],
  fail:{unrest:{hist:'アレクシオスは、2年つづけて兵を失っていた。そのたびに、新しい兵をやとうお金を集めなければならなかった。',lines:[{bg:'jin',tag:['','皇帝の陣'],sp:'kerai',t:'陛下、兵がほとんどのこっていません……。'}]},senate:{title:'町に間に合わなかった',msg:'戦いが長引くあいだに、ラリッサの食べ物がなくなり、町は門を開いてしまった。',hist:'ラリッサは半年もかこまれていて、あと少しで食べ物がつきるところだった。',lines:[{bg:'lar',tag:['','ラリッサ'],sp:'kefalas',t:'陛下……。もう、これ以上は、持ちこたえられません。'}]}}}""",
"larissa:'はじめのターンで、メリセノスの「退くふりをする」を使おう。騎士たちが左の下へ追ってきたら、右のくぼ地の4部隊を、まっすぐ上の陣へ進める。おとりの隊は、さがりながら守れば十分。'")
chapter("next:'つぎの章：ラリッサ","{short:'第2章',sub:'第2章',name:'ラリッサ',year:'1082年〜1083年',from:'map:gre',pre:CH2,battle:'larissa',post:POST2,\n  did:'アレクシオスは、皇帝の旗をおとりにしてボエモンをさそい出し、からになった陣をうばって、ラリッサの町を助けた。',\n  learn:'正面から勝てない相手にも、勝つ方法はある。アレクシオスは、相手がいちばんほしがるものを見せて動かし、強い騎士ではなく馬をねらった。そして最後は、手紙とお金で、相手の軍をばらばらにした。',\n  next:'つぎの章：あとつぎになれない長男（準備中）'}")
lib.save()
