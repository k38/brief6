# 第7章「ドリュラエウム」（戦い：7ターン、陣を守りぬく）
import sys;sys.path.insert(0,'chapters')
import lib;from lib import *
kn(""" nor0:{c:'#b8963a',m:'#8a8e94',hl:'bare',hr:'#7a4a26',hs:'bowl',be:2,w:'bare',cp:'#8a2430',sk:'#e4b08c',ju:1},                     /* ノルマンディー公 */
 nor2:{c:'#b8963a',hl:'nas',hr:'#7a4a26',be:2,w:'sword',sh:'kite',sc:'#8a2430',s2:'#e8c458',sp:'c',cp:'#8a2430',sk:'#e4b08c',ju:1},
 bohf:{c:'#b8242a',hl:'nas',hr:'#dcb46c',w:'sword',sh:'kite',sc:'#b8242a',s2:'#e8dcc4',sp:'c',cp:'#b8242a',sk:'#ecc09c',ju:1},      /* 馬をおりたボエモン */
 tanf:{c:'#2a7a4a',hl:'nas',hr:'#7a4426',w:'sword',sh:'kite',sc:'#2a7a4a',s2:'#e8dcc4',sp:'c',cp:'#2a7a4a',sk:'#e8bc98',ju:1},
 kis:{c:'#6a7a90',hl:'nas',hr:'#8a6a44',w:'sword',sh:'kite',sc:'#e8dcc4',s2:'#b8242a',sp:'c',sk:'#e4b490',ju:1}""")
on("mz1:{c:'#a8784a',ap:1,zu:'#f0e8d8'},mz2:{c:'#5a7a8a',ap:1,zu:'#e8d8b8'}")
scene(r"""/* らくだ */
function rakuda(){return baked('rakuda',()=>{const g=new THREE.Group(),c='#c8a068',d='#a88048';bx(g,.26,.26,.62,c,0,.72,0);sp(g,.15,c,0,.9,.02,.8,1.1,1);for(const x of [-.09,.09])for(const z of [-.22,.22]){bx(g,.07,.62,.07,d,x,.31,z);bx(g,.09,.05,.1,d,x,.025,z-.01);}bx(g,.1,.42,.12,c,0,.92,-.38,-.45);bx(g,.1,.12,.12,c,0,1.12,-.5);bx(g,.12,.12,.26,c,0,1.2,-.6);bx(g,.1,.07,.1,d,0,1.16,-.74);for(const s of [-1,1]){bx(g,.03,.07,.03,d,s*.05,1.29,-.5);bx(g,.02,.03,.03,'#1c1410',s*.062,1.23,-.62);}bx(g,.03,.3,.03,d,0,.66,.33,.2);bx(g,.36,.06,.4,'#a8342a',0,.87,.02);return g;});}
/* ドリュラエウムの野。base=川べりの夕方 sul=丘の上のスルタン asa=朝、丘にならぶ騎馬 en=まるくならんだ盾 mizu=水をはこぶ人たち kita=本隊がかけつける ato=のこされた陣 yoru=戦いのあとの夜 oka=去っていくスルタン */
function scDori(){seed=1071;const g=new THREE.Group();const sD=sky('#4a94dc','#f4e8c4','#a8a068'),sN=sky('#0a1024','#28305a','#0c0e18'),sE=sky('#6a78b0','#f8c088','#8a7858');g.add(sD,sN,sE);const sun=dayL(g);flatGround(g,'#a8a455');g.add(ground('#a8a455',90,.14,40));for(let i=0;i<9;i++)g.add(place(mountain(rr(7,11),rr(3,6),false,'#a09878'),-30+i*7.5,-.2,rr(-56,-42)));kusa(g,46,['#c4bc5c','#a8a850']);
 const P=PH(g,['base','sul','asa','en','mizu','kita','ato','yoru','oka']);const W=[],R=[],K=[];const p=(k,...a)=>{const q=put(P[k],...a);W.push(q);return q;};const rd=(k,sk,c,x,z,r,s,o,y=0)=>{const q=rider(sk,c,o);place(q,x,y,z,r,s);q.userData.b=rnd()*6;q.userData.k=k;P[k].add(q);R.push(q);return q;};
 const ten=(k,L)=>{for(const [x,z,c,s] of L)P[k].add(place(tento('#e0d4b8',c),x,0,z,-x*.1,s||1.5));},hi=(k,x,z,s=.9)=>{const q=kagari(s);place(q,x,0,z);P[k].add(q);K.push(q.userData.f);};
 {const w=water(40,2.6,'#5a98b8');w.position.set(0,.02,-3.6);P.base.add(w);for(let i=0;i<16;i++){const m=mesh(cone(.05,rr(.4,.7),4),M('#7a9048'),rr(-4,4),.25,-2.2+rr(-.2,.2));P.base.add(m);}hillAt(P.base,-6,-20,11,4.2,'#98985a',.6);hillAt(P.base,9,-22,12,4.6,'#98985a',.6);for(const [x,y,z] of [[3.0,3.55,-17.5],[4.4,3.95,-17.9],[-3.6,3.55,-17.0]])rd('base','tk','bay',x,y>3.8?z:z,x>0?.9:-.9,1.2,{},y-.25);p('base','boj',-.5,.6,HL-.6,1.62);p('base','tanj',.45,.6,HR+.6,1.5);p('base','nor0',1.35,-.2,HR+.5,1.5);p('base','ps',-1.5,-.4,HL-.2);}
 p('sul','kil0',-.5,.6,HL-.5,1.5);p('sul','dan',.5,.6,HR+.5,1.54);p('sul','emr0',-1.4,-.4,HL-.3,1.5);for(let i=0;i<9;i++)rd('sul','tk',HC[i%5],-2.4+i*.72,-2.1-(i%3)*.8,Math.PI+rr(-.3,.3),1.3,{flag:i===4?'se':null});
 hillAt(P.asa,-5,-17,12,4.4,'#98985a',.5);hillAt(P.asa,7,-18,13,4.8,'#98985a',.5);for(let i=0;i<34;i++){const x=-7+(i%17)*.88,a=Math.sin((x+5)*.42);rd('asa','tk',HC[i%5],x,i<17?-11.6:-13.2,rr(-.25,.25)+Math.PI,1.25,{flag:i%9===4?'se':null},i<17?.9+rr(0,.2):2.2+rr(0,.2));}p('asa','boj',-.5,.6,HL-.7,1.62);p('asa','tanj',.5,.55,HR+.6,1.5);p('asa','pb',-1.45,-.7,-.2);p('asa','ps',1.45,-.7,.2);p('asa','ps',.1,-1.4,0);
 {for(let i=0;i<9;i++){const a=-.95+i*.2375,x=Math.sin(a)*3.0,z=-3.4+Math.cos(a)*2.6;p('en',['kis','ps','pb'][i%3],x,z,Math.PI+a*.9,1.44);}p('en','bohf',-.1,-1.5,Math.PI,1.62);ten('en',[[-1.7,-4.4,'#b03028'],[1.8,-4.6,'#2f5a9a'],[0,-6.2,'#c8a03a']]);for(const [k,x,z] of [['w1',-.8,-3.1],['h3',.9,-3.2],['w2',.3,-3.9]])p('en',k,x,z,Math.PI);for(let i=0;i<9;i++)rd('en','tk',HC[i%5],-7+i*1.7,-14-(i%2),rr(1.2,1.7)*(i%2?1:-1),1.3);P.en.userData.ya=yaTaba(P.en,16,[0,1.6,-13],[0,.2,-1.5],5,3,3);}
 {const oke=(q,s=1)=>{for(const x of [-.17,.17]){cy(q,.07,.055,.13,'#8a5a34',x*s,.17,-.12,0,0,0,8);cy(q,.062,.062,.01,'#6ab0d8',x*s,.235,-.12,0,0,0,8);}};for(const [k,x,z,r] of [['mz1',-.55,.6,HL-.5],['mz2',.95,-.5,Math.PI-.5],['w3',-1.35,-1.1,Math.PI+.4]]){const q=p('mizu',k,x,z,r,1.46);oke(q);}{const q=p('mizu','kis',.45,.6,HR+.5,1.5);}for(let i=0;i<6;i++)p('mizu',['ps','kis','pb'][i%3],-2.2+i*.88,-2.9+(i%2)*.2,rr(-.2,.2),1.44);ten('mizu',[[-3.4,-1.8,'#b03028',1.4],[3.3,-1.6,'#2f5a9a',1.4]]);for(let i=0;i<7;i++)rd('mizu','tk',HC[i%5],-6+i*2,-13,rr(1.2,1.7),1.25);P.mizu.userData.ya=yaTaba(P.mizu,14,[0,1.6,-12],[0,.2,-2.2],5,2.6,3);}
 for(let i=0;i<17;i++)rd('kita',i?(i===1?'ray2':i===2?'god2':'pk'):'pk',i?HC[i%5]:'white',i?-2.6+((i-1)%5)*1.3:-.1,i?-1.6-Math.floor((i-1)/5)*1.7:.4,Math.PI-.25,1.42,{deco:i<3,flag:i%6===3?'ro':null});{const q=soldier('bi');place(q,1.35,0,1.0,Math.PI+.5,1.5);P.kita.add(q);W.push(q);q.visible=false;}
 ten('ato',[[-1.9,-3.0,'#1f6a62',1.7],[1.9,-3.4,'#a8342a',1.7],[0,-5.6,'#d8a83a',1.8]]);P.ato.add(place(rakuda(),-.6,0,-1.5,-1.5,1.25),place(rakuda(),1.15,0,-1.9,2.5,1.25));p('ato','boj',.5,.7,HR+.5,1.62);p('ato','tanj',1.5,-.2,HR+.5,1.5);p('ato','pb',-.5,.75,HL-.5);{for(const [x,z] of [[-1.5,-.3],[-2.0,-.9]]){const b=new THREE.Group();bx(b,.5,.28,.32,'#7a4a2a',0,.14,0);for(let i=0;i<8;i++)sp(b,.055,i%2?'#f0c84a':'#e0b030',-.17+(i%4)*.11,.3,i%2?.05:-.05);place(b,x,0,z,rr(-.4,.4),1.2);P.ato.add(b);}}
 p('yoru','tanj',-.2,.65,Math.PI-.2,1.5);p('yoru','bi',.75,.1,HR+.4,1.5);p('yoru','ps',-1.35,-.4,HL-.5);p('yoru','w1',1.5,-.9,HR+.5);{for(let i=0;i<9;i++){const c=new THREE.Group();bx(c,.05,.5,.05,'#7a5a3a',0,.25,0);bx(c,.26,.05,.05,'#7a5a3a',0,.36,0);place(c,-2.4+(i%5)*1.2+(i>4?.6:0),0,-2.6-(i>4?1.4:0),rr(-.1,.1),1.3);P.yoru.add(c);}}hi('yoru',-.75,-.9,.8);glowL(P.yoru,-.4,1.6,.6,1.1,8);P.yoru.add(stars(),moonM(14,22,-70,2.4));
 for(let i=0;i<11;i++){const q=rd('oka',i?(i===1?'emr':'tk'):'kil',i?HC[i%5]:'white',i?-1.9+((i-1)%4)*1.25:-.1,i?-1.5-Math.floor((i-1)/4)*1.6:.4,Math.PI+.4,i?1.36:1.52,{deco:!i,flag:i===4?'se':null});}smoke(P.oka,2.6,.4,-17,9,2.4);smoke(P.oka,-5,.4,-22,9,2.6);
 const cams={base:[0,1.1,-2.2,-.3,1.2,6.9],sul:[0,1.0,-.8,.3,1.0,6.1],asa:[-.25,1.2,-2.4,.3,1.15,7.0],en:[0,1.0,-2.8,-.4,2.0,7.6],mizu:[0,1.0,-1.6,.3,1.35,6.6],kita:[0,1.05,-1.4,.5,1.2,6.6],ato:[0,.95,-.9,-.3,1.0,6.0],yoru:[0,.95,-.7,.3,1.05,5.9],oka:[0,1.05,-1.2,-.4,1.1,6.4]};return scRet({g,fog:['#ece2bc',22,90],cams,on(v){const k=P[v]?v:'base';for(const q in P)vis(P[q],q===k);const n=k==='yoru',e=k==='base'||k==='oka'||k==='ato'||k==='sul';vis(sN,n);vis(sE,e);vis(sD,!n&&!e);sun.intensity=n?.28:.88;sun.color.set(n?'#9ab0f0':e?'#ffd0a0':'#fff2d6');const f=n?'#182038':e?'#ecc498':'#ece2bc';this.fog=[f,n?10:22,n?46:90];if(scene.fog&&cur===this)scene.fog.color.set(f);},update(t){step(W,t,1.8,.007);R.forEach(r=>{if(!P[r.userData.k].visible)return;const m=r.userData.k;gallop(r.userData.h,t*(m==='kita'?9:m==='en'||m==='mizu'?8:m==='oka'?3:1.5)+r.userData.b,m==='kita'?.9:m==='en'||m==='mizu'?.7:m==='oka'?.28:.05);});for(const k of ['en','mizu'])if(P[k].visible)P[k].userData.ya((t*.45)%1.15);K.forEach((f,i)=>f.scale.y=1+.2*Math.sin(t*11+i));smokeTick(P.oka,t);}});}""","dori:scDori")
mapv(R=""" R.dor=grp(route([[29.78,40.36],[29.95,40.1],[30.2,39.95],[30.42,39.82]],red,.07),route([[29.74,40.3],[29.85,40.05],[30.02,39.85]],ym,.07));R.dor.add(hring(30.5,39.78,'#ffd25a',.7));
 R.higa=grp(route([[30.6,39.7],[31.2,39.2],[31.6,38.6],[32.4,37.95]],tea(),.1));R.higa.add(hring(30.52,39.78,'#ffd25a',.7),hring(32.5,37.87,'#6af0d8',.8));""",
labels="L('ニカイア',29.9,40.75,'big',.15,'dor'),L('ドリュラエウム',30.5,39.45,'big',.2,'dor'),L('ボエモンの隊',30.65,40.4,'hl',.15,'dor'),L('本隊',29.5,39.75,'hl',.15,'dor'),L('ドリュラエウム',30.4,40.25,'hl',.2,'higa'),L('イコニウム',32.6,37.35,'big',.2,'higa')",
cam="dor:cm(30.2,40.1,9,4),higa:cm(31.4,38.8,17,7)",tex="dor:'aft',higa:'aft'")
por(r""" normand:svgP(kao('#e4b08c',25,30)+kusS('#b8963a','#8a2430')+kamiS('#7a4a26','bowl')+mayu(1,3,'#5a3418')+me2('#5a6a4a',76,1.05)+hana()+kuti(1)+hige('#7a4a26',2)),
 ademar:svgP(kao('#e4b898',23,31)+`<path d="M12 170 C18 130 44 114 70 112 C96 114 122 130 128 170Z" fill="#f0e8d8"/><path d="M52 114 L62 170 M88 114 L78 170" stroke="#c8a23a" stroke-width="8"/>`+mayu(1,3,'#7a7068')+me(76,1)+hana()+siwa+kuti(0)+hige('#a09890',2)+`<path d="M46 58 C46 36 60 14 70 6 C80 14 94 36 94 58Z" fill="#f4ecd8"/><path d="M45 52 Q70 44 95 52 V61 Q70 53 45 61Z" fill="#c8a23a"/><path d="M67 14 h6 v34 h-6z" fill="#c8a23a"/>`)""",
"normand:'ノルマンディー公',ademar:'アデマール'")
yomi("本隊:ほんたい 援軍:えんぐん 司教:しきょう 井戸:いど 忠告:ちゅうこく 盾:たて 丘:おか 野:の")
people(""" normand:{n:'ノルマンディー公ロベール',y:'Robert Curthose',k:'フランス北部、ノルマンディーの公',t:'1066年にイングランドを征服したウィリアム1世の長男。弟に領地をあずけて借りたお金で、東への旅に出た。ドリュラエウムでは、にげだしそうな兵をはげましたという。ボエモンの父と同じ名前だが、べつの人。',ch:7,col:GD},
 ademar:{n:'アデマール',y:'Adhémar du Puy',k:'ル・ピュイの司教。教皇の代理',t:'クレルモンで、いちばんはじめに十字をうけたとされる。諸侯がけんかをしないように、まとめる役目もした。ドリュラエウムでは、山をまわって敵のうしろに出た。',ch:7,col:GD}""")
chart(""" {h:900,nodes:{kilij:[95,60],danis:[270,60],boemon:[180,280],tancred:[60,440],normand:[300,440],godefroy:[180,600],raymond:[65,780],ademar:[295,780]},rels:[
  {a:'kilij',b:'danis',l:'手を組む',ev:'oka7',t:'マラティヤを争っていた二人が、十字軍に対して力を合わせた。'},
  {a:'kilij',b:'boemon',l:'待ちぶせ',m:.5,ev:'dori',t:'先を行くボエモンの隊だけを、本隊が来る前にやぶろうとした。'},
  {a:'boemon',b:'tancred',l:'ともに守る',m:.55,ev:'dori',t:'タンクレードは、この戦いで弟のギヨームを失った。'},
  {a:'boemon',b:'normand',l:'ともに守る',m:.55,ev:'dori',t:'北フランスと南イタリアのノルマン人が、ならんで戦った。'},
  {a:'boemon',b:'godefroy',l:'助けをよぶ',m:.45,ev:'enkun',t:'使いを受けたゴドフロワは、わずか50騎ほどで、まっ先にかけつけたという。'},
  {a:'godefroy',b:'raymond',l:'本隊の諸侯',m:.55,ev:'enkun',t:'レーモンの騎士たちが、横から敵に突撃した。'},
  {a:'godefroy',b:'ademar',l:'本隊の諸侯',m:.55,ev:'enkun',t:'アデマールは、山をまわって敵のうしろに出た。'}]}""")
events(""" {id:'oka7',ch:7,y:'1097年 6月30日',n:'つけてくる影',img:'dori',t:'十字軍は二つの隊に分かれて進んでいた。ボエモンの隊は、何日も前から、丘の上の騎馬に見はられていることに気づいていた。スルタンは、ダニシュメンド朝などの兵を集めて待っていた。'},
 {id:'dori',ch:7,y:'1097年 7月1日',n:'ドリュラエウムの戦い',img:'dori:en',b:1,t:'朝、騎馬の弓兵が、丘からいっせいにおそいかかった。ボエモンは騎士を馬からおろし、歩兵とならべて、荷物と戦えない人びとをかこんで守らせた。戦いは6時間から7時間も続いた。戦場がどこだったかは、いまもはっきりしない。'},
 {id:'mizu7',ch:7,y:'1097年 7月1日',n:'水をはこぶ女の人たち',img:'dori:mizu',t:'その場にいた人が書いた『フランク人の事績』には、女の人たちが戦う兵に飲み水をはこび、声をかけてはげましつづけたことが書かれている。夏の暑さの中、重いよろいを着た兵には、水が命だった。'},
 {id:'enkun',ch:7,y:'1097年 7月1日 午後',n:'かけつけた本隊',img:'dori:kita',t:'昼すぎにゴドフロワが、つづいてレーモンの騎士たちが着いた。アデマールの隊が山をまわって敵の陣のうしろに出ると、スルタンの軍はくずれた。'},
 {id:'home7',ch:7,y:'1097年 7月',n:'敵をほめた言葉',img:'dori:ato',t:'『フランク人の事績』を書いた兵は、トルコ系の戦士の強さと勇ましさ、戦いのうまさを、とても高くほめている。たがいに相手をよく知らないまま戦い、はじめて、その力をみとめたのである。'},
 {id:'yakeno',ch:7,y:'1097年 7月',n:'何もない道',img:'dori:oka',t:'スルタンは、もう大きな戦いをいどまなかった。かわりに、十字軍の通る道から、食べ物と水をなくしていった。'}""")
story(r"""const CH7=[
 {bg:'map:dor',tag:['1097年 6月の終わり','ニカイアから南東へ'],t:'二つに分かれた十字軍。先を行くのは、ボエモンとタンクレード、そしてノルマンディー公の隊。ゴドフロワたちの本隊は、少しはなれた道を進んでいた。'},
 {bg:'dori',tag:['1097年 6月30日 夕方','ドリュラエウムの近く'],pp:['normand'],ev:'oka7',sp:'tancred',right:1,t:'おじ上、あの丘の上。……また、いますよ。きのうも、おとといも、ずっと、こっちを見ています。'},
 {bg:'dori',sp:'normand',right:1,t:'見はりの兵だろう。数が、だんだんふえているような気もするがね。'},
 {bg:'dori',sp:'boemon_j',t:'今夜は、この川と沼を背にして陣をはろう。馬の鞍は、はずすな。……いやな予感がする。'},
 {bg:'dori:sul',tag:['1097年 6月30日 夕方','丘のむこう'],sp:'kilij',t:'都も、家族も、うばわれた。だが、ここは広い野だ。こんどは、こちらのやり方で戦える。'},
 {bg:'dori:sul',sp:'danis',right:1,t:'槍のとどかぬ所から射る。追ってきたら、にげる。つかれたら、またもどる。……それをくり返せば、どんな鉄のよろいも、ただの重しよ。'},
 {bg:'dori:asa',tag:['1097年 7月1日 朝','ドリュラエウムの近く'],ev:'dori',t:'夜明け。丘が、動いた。――そう見えたのは、丘をうめつくした騎馬の兵だった。聞いたことのないさけび声が、野にひびきわたる。'},
 {bg:'dori:asa',sp:'boemon_j',t:'天幕をはれ！ 荷物と、戦えない者は、まん中へ！ ……本隊へ馬を走らせろ。「戦いたいなら、すぐに来い」と伝えるのだ！'},
 {bg:'dori:asa',sp:'tancred',right:1,t:'おれが突撃します！ あんなやつら、けちらしてやる！'},
 {bg:'dori:asa',sp:'boemon_j',t:'だめだ。皇帝の言葉をわすれたか。追えば、とりかこまれる。……騎士も、馬をおりろ。歩兵とならんで、盾のかべになるんだ。'},
 {bg:'dori:en',t:'盾をならべた輪の中に、女の人も、子どもも、年よりもいる。にげる場所は、どこにもない。'}
];
const B7=[
 {sp:'normand',right:1,t:'なに、ノルマン人は、しぶといのがとりえだ。日がくれるまででも、立っていてやろうじゃないか！'},
 {sp:'boemon_j',t:'みんな、はなれるな！ となりの者と、盾を合わせろ。本隊が来るまで、ここを一歩も動くな！'}
];
const T7C=[{t:'まっ青な夏の空に、日が高くのぼる。よろいの中は、かまどのように熱い。そのとき――。'},{sp:'junrei',t:'水だ！ 女の人たちが、矢の中を、水をはこんでくれているぞ！'}];
const T7D=[{t:'昼すぎ。敵の列をつきやぶって、小さな騎士の隊がとびこんできた。'},{sp:'godefroy',t:'待たせたな、ボエモン！ まずは50騎だ。のこりも、すぐに来る！'}];
const T7E=[{sp:'kilij_k',right:1,t:'本隊が着く前に、決着をつける。わたしに続け！'}];
const DU7=[{sp:'boemon_j',t:'おまえが、クルチ・アルスラーンか。'},{sp:'kilij_k',right:1,t:'わたしの国から、出ていけ！'}];
const HOLD7=[{t:'丘のむこうに、旗が見えた。1本、2本……数えきれない旗が、こちらへ向かってくる。'},{sp:'raymond',t:'全軍、つっこめ！ 横からたたくのだ！'},{sp:'boemon_j',right:1,t:'来た……。よくぞ、持ちこたえてくれた。さあ、馬に乗れ。こんどは、こちらの番だ！'}];
const POST7=[
 {bg:'dori:kita',tag:['1097年 7月1日 午後','ドリュラエウムの近く'],pp:['ademar'],ev:'enkun',t:'本隊の騎士たちが、スルタンの軍の横に突撃した。さらに、司教アデマールの隊が、山をまわって、うしろからあらわれた。'},
 {bg:'dori:mizu',ev:'mizu7',t:'およそ7時間。盾の輪は、とうとう、やぶれなかった。たおれずにすんだのは、水をはこびつづけた人たちのおかげでもあった。'},
 {bg:'dori:ato',tag:['1097年 7月1日 夕方','スルタンの陣のあと'],sp:'junrei',t:'金も、食べ物も、置いたままだ！ ……あの、この馬、せなかにこぶがあるんですけど、病気でしょうか。'},
 {bg:'dori:ato',sp:'boemon_j',right:1,t:'はっはっは、それは、らくだというのだ。砂漠でも、水なしで何日も歩けるらしい。……つれていこう。きっと役に立つ。'},
 {bg:'dori:yoru',tag:['1097年 7月1日 夜','ドリュラエウムの野'],bgm:'off',t:'この日、両方の軍で、何千人もの命が失われた。タンクレードの弟ギヨームも、その中にいた。'},
 {bg:'dori:yoru',bgm:'off',sp:'tancred',t:'……あいつ、はじめての旅だって、あんなに喜んでいたのに。'},
 {bg:'dori:ato',tag:['1097年 7月','ドリュラエウムの近く'],ev:'home7',t:'ある兵は、日記のような記録に、こう書きのこした。敵は、強く、勇ましく、戦いがとてもうまかった、と。'},
 {bg:'dori:oka',tag:['1097年 7月','東の野'],ev:'yakeno',sp:'kilij_k',t:'剣でも、弓でも、止められないのか。……ならば、井戸をうめ、麦をはこび出せ。この土地そのものに、戦ってもらう。'},
 {bg:'map:higa',tag:['1097年 7月','小アジアの高原'],t:'道は、ここから、木もほとんどない高原に入る。真夏の太陽の下、十字軍を待っていたのは、敵の姿ではなかった。'}
];""")
battle(r"""/* ---------- 第7章 ドリュラエウム：7ターン、陣を守りぬく ---------- */
const MAPDL=['PPPPPPPP','HPPPPPPH','PPPPPPPP','PPPPPPPP','PPPPPPPP','PPPPPPPP','oPIIIIPo','ooIBBIoo','RRKKKKRR','RRRRRRRR'];
function mkUnitsDL(){
 const R=o=>bu(Object.assign({side:'r',ban:null},o)),E=o=>bu(Object.assign({side:'e',ban:null},o)),K=(id,col,x,y)=>E({id,name:'騎馬の弓兵',sk:'tk',cav:1,col,x,y,mhp:14,atk:6,def:2,mov:5,mode:'kite'}),A=(id,col,x,y)=>E({id,name:'騎馬の槍兵',sk:'tk0',cav:1,col,x,y,mhp:18,atk:8,def:3,mov:4,mode:'atk'});
 const a=[R({id:'hero',ld:1,big:1,name:'ボエモン',sk:'bohf',ban:'bo',x:3,y:5,mhp:38,atk:10,def:6,mov:3}),R({id:'ta',big:1,name:'タンクレード',sk:'tanf',x:2,y:5,mhp:30,atk:9,def:5,mov:4}),R({id:'no',big:1,name:'ノルマンディー公',sk:'nor2',ban:'ro',x:5,y:5,mhp:30,atk:9,def:6,mov:3}),
  R({id:'k1',name:'馬をおりた騎士',sk:'kis',x:4,y:5,mhp:26,atk:9,def:6,mov:3}),R({id:'k2',name:'馬をおりた騎士',sk:'kis',x:1,y:6,mhp:26,atk:9,def:6,mov:3}),R({id:'p1',name:'十字軍の歩兵',sk:'ps',x:6,y:6,mhp:24,atk:8,def:5,mov:3}),R({id:'x1',name:'弩の兵',sk:'gen',x:3,y:6,mhp:20,atk:7,def:3,mov:3,pila:6,sling:true}),R({id:'x2',name:'弩の兵',sk:'gen',x:4,y:6,mhp:20,atk:7,def:3,mov:3,pila:6,sling:true}),
  K('b1','bay',1,2),K('b2','dun',4,2),K('b3','chest',6,2),A('a1','black',2,1),A('a2','bay',5,1)];
 a.forEach(u=>{u.hp=u.mhp;u.done=false;u.gone=false;});return a;
}
async function turnDL(){const t=F.turn;S.busy=true;
 const E=o=>Object.assign({side:'e',ban:null,pila:0,shield:false,cav:1},o),K=(id,x,y=0)=>spawnU(E({id,name:'騎馬の弓兵',sk:'tk',col:HC[(x+t)%5],x,y,mhp:14,atk:6,def:2,mov:5,mode:'kite'}),[[x+1,y],[x-1,y],[x,y+1]]),A=(id,x,y=0,go)=>spawnU(E(Object.assign({id,name:'騎馬の槍兵',sk:'tk0',col:HC[(x+t+2)%5],x,y,mhp:18,atk:8,def:3,mov:4,mode:'atk'},go?{mode:'goal',goal:[x<4?3:4,7]}:{})),[[x+1,y],[x-1,y],[x,y+1],[x,y+2]]);
 if(t===2){A('c1',0,3,1);K('d1',7);}
 if(t===3){await talk(T7C);A('c2',7,3,1);A('c3',3);K('d2',2);}
 if(t===4){A('c4',5);A('c5',0,4,1);}
 if(t===5){await talk(T7D);const G=o=>Object.assign({side:'r',cav:1,lan:1,ban:null,pila:0},o);spawnU(G({id:'go',name:'ゴドフロワ',sk:'god2',big:1,deco:1,col:'white',ban:'ro',x:7,y:5,mhp:32,atk:9,def:5,mov:4}),[[7,4],[6,5],[7,6]]);spawnU(G({id:'g1',name:'ゴドフロワの騎士',sk:'pk',col:'bay',x:7,y:4,mhp:26,atk:9,def:5,mov:4}),[[7,3],[6,4],[6,5]]);A('c6',1);K('d3',4);}
 if(t===6){await talk(T7E);spawnU(E({id:'ki',name:'クルチ・アルスラーン',sk:'kil',big:1,ld:1,deco:1,ban:'se',col:'white',x:3,y:0,mhp:30,atk:9,def:5,mov:5,mode:'atk'}),[[4,0],[2,0],[3,1]]);A('c7',5);A('c8',0,3,1);}
 if(t===7){A('c9',2);A('c0',7,3,1);K('d4',5);}
 for(const u of U)if(u.side==='r'&&!u.gone&&MAP[u.y][u.x]==='I'&&u.hp<u.mhp){const h=Math.min(t>=3?6:4,u.mhp-u.hp);u.hp+=h;paint(u);pop(u,'水 +'+h,'s');}
 S.busy=false;render();}
function decorDL(g){const np=o=>o.traverse(q=>q.userData.noPick=1),ad=(o,x,y,z,r=0,s=1)=>{place(o,x,y,z,r,s);np(o);g.add(o);return o;};
 for(let i=0;i<16;i++){const s=i%2?1:-1;ad(zoki(rr(1.0,1.6)),s*rr(W/2+1.2,W/2+9),0,rr(-H/2-2,H/2+2));}{const w=water(40,5,'#5a98b8');w.position.set(0,-.05,H/2-.2+1.3);np(w);g.add(w);}
 hillAt(g,-7,-9,6,3.4,'#a09c58',.7);hillAt(g,6.5,-10,7,3.8,'#a09c58',.7);hillAt(g,0,-13,8,3.2,'#a8a460',.6);
 for(const [x,c] of [[2,'#c8a03a'],[3,'#b03028'],[4,'#2f5a9a'],[5,'#c8a03a']]){const p=wp(x,8);ad(tento('#e0d4b8',c),p.x,0,p.z+.12,0,.62);}
 for(const [k,x,y,dx,dz] of [['mz1',2,6,.3,.33],['w2',5,6,-.3,.33],['mz2',2,7,-.1,.2],['h3',5,7,.1,.2]]){const p=wp(x,y);ad(soldier(k),p.x+dx,0,p.z+dz,Math.PI*(x<4?.9:1.1),.62);}
 for(let y=0;y<H;y++)for(let x=0;x<W;x++){const c=MAP[y][x],p=wp(x,y);if(c==='o')for(let k=0;k<5;k++){const m=mesh(cone(.02,.28,4),M('#6a8a44'),p.x+rr(-.4,.4),.12,p.z+rr(-.4,.4),false);np(m);g.add(m);}}}""",
r""" dorylaion:{id:'dorylaion',pside:'ボエモンの隊',name:'ドリュラエウムの戦い',era:'1097年7月1日',par:7,map:MAPDL,pre:B7,units:mkUnitsDL,decor:decorDL,onTurn:turnDL,holdT:7,holdTalk:HOLD7,needCapt:true,minR:.2,winH:'守りぬいた',gcol:'#a8a455',arrow:3,eauraT:'大将のはげまし',duel:[['ki','hero',DU7]],
  bLose:'陣のまん中に、敵が入った',bHist:'<b>この時代</b>軍には、兵だけでなく、家族や巡礼の人びとも大勢いっしょに歩いていた。陣がくずれれば、武器を持たない人たちから先に命を落とすことになる。',
  tn:{P:'野',H:'丘',o:'沼地',I:'水のある所',B:'陣のまん中',R:'川',K:'天幕'},tx:{I:'ターンのはじめに、水で体力がもどる',B:'ここに敵が入ると負け'},top:{P:['#b0aa5c','#aaa456'],H:['#a8a460','#a29e5a'],o:['#7a8a52','#768650'],K:['#b0aa5c','#aaa456'],I:['#7ab8d0','#72b0c8'],B:['#e8c878','#e2c272'],R:['#5a98b8','#5694b4']},
  note:'本隊が来るまで、<b>7ターン</b>のあいだ、「陣のまん中」（黄色いマス）を守りぬく。騎馬の弓兵は、射ては下がり、<b>ひとりだけはなれた部隊</b>をねらってくる。追いかけずに、となりどうしでくっついていよう。水色のマスは、水をはこぶ人たちがいる所。きずついた部隊がここに入ると、<b>つぎのターンに体力がもどる</b>。',
  goal:['7ターンのあいだ、陣のまん中を守りぬく','ボエモン（金の輪）が退く／「陣のまん中」に敵が入る'],
  fail:{unrest:{title:'兵を失いすぎた',msg:'本隊は間に合ったが、ボエモンの隊の兵は、わずかしかのこっていなかった。',hist:'じっさいの戦いでも、両方の軍で何千人もの命が失われたとされる。',lines:[{bg:'dori:yoru',bgm:'off',tag:['','ドリュラエウムの野'],sp:'normand',t:'……守りきったとは、とても言えんな。'}]},senate:{msg:'戦いが長引き、陣は守りきれなくなった。',hist:'戦いは6時間から7時間も続いたといわれる。',lines:[{bg:'dori:asa',tag:['',''],sp:'junrei',t:'もう、立っていられません……。'}]}}}""",
"dorylaion:'黄色い2マスには、いつも味方を立たせておこう。敵を追って前へ出ると、とりかこまれる。きずついた部隊は水色のマスにもどし、元気な部隊と入れかわろう。'")
chapter("next:'つぎの章：ドリュラエウム","{short:'第7章',sub:'第7章',name:'ドリュラエウム',year:'1097年 7月',from:'map:tatu',pre:CH7,battle:'dorylaion',post:POST7,\n  did:'かこまれたボエモンの隊は、騎士も馬をおりて盾をならべ、本隊が来るまで陣を守りぬいた。',\n  learn:'騎士の強みは、馬に乗った突撃である。ボエモンは、この日、それをがまんした。相手の得意なやり方につきあわず、守れる形を作って、仲間を信じて待ったのである。水をはこんだ人たちも、りっぱにいっしょに戦っていた。',\n  next:'つぎの章：夏の道（準備中）'}")
lib.save()
