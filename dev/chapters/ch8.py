# 第8章「夏の道」（戦いなし。作業：水と荷物をどうする？）
import sys;sys.path.insert(0,'chapters')
import lib;from lib import *
kn(""" bau:{c:'#3a4a7a',m:'#8a8e94',hl:'bare',hr:'#2a1c14',hs:'bob',be:2,w:'bare',cp:'#2a3a6a',sk:'#e8c4a4',ju:1}                       /* ボードゥアン */""")
nb("aro:{c:'#6a3a2a',f:'#d8b860',hr:'#4a4038',be:2,sk:'#d8a880'}")
on("arw:{c:'#a83a3a',c2:'#7a2a2a',hr:'#241812',zu:'#f0e8d8'},arw2:{c:'#3a7a6a',c2:'#2a5a50',ap:1,hr:'#241812',zu:'#e8c46a'}")
ht("ar1:{c:'#7a4a3a',h:'#4a3a2e',hr:'#241812',be:1},ar2:{c:'#5a7a5a',h:'#4a3a2e',hr:'#d8d4cc',be:1}")
scene(r"""/* 羊・犬・水の袋 */
function hituji(c='#ece4d4'){return baked('hituji'+c,()=>{const g=new THREE.Group();sp(g,.17,c,0,.33,.02,.85,.85,1.35);for(const x of [-.07,.07])for(const z of [-.13,.13])bx(g,.04,.2,.04,'#5a4a3a',x,.1,z);bx(g,.1,.12,.14,'#5a4a3a',0,.4,-.27);for(const s of [-1,1])bx(g,.05,.02,.04,'#5a4a3a',s*.075,.43,-.24);return g;});}
function inu(){return baked('inu',()=>{const g=new THREE.Group(),c='#8a6a4a';bx(g,.13,.14,.4,c,0,.3,0);for(const x of [-.045,.045])for(const z of [-.15,.15])bx(g,.035,.24,.035,c,x,.12,z);bx(g,.11,.11,.12,c,0,.42,-.24);bx(g,.06,.05,.1,'#6a4a30',0,.4,-.33);for(const s of [-1,1])bx(g,.03,.06,.03,'#5a3a24',s*.045,.5,-.22);bx(g,.03,.16,.03,c,0,.4,.22,.7);return g;});}
function fukuro(f=1){return baked('fuku'+f,()=>{const g=new THREE.Group(),c='#9a6a3e';sp(g,.13,c,0,.14*f,0,1,f,.8);cy(g,.035,.045,.08,'#6a4426',0,.27*f+.02,0,0,0,0,7);return g;});}
/* 夏の道。base=かわいた高原を歩く列 usi=牛に乗る騎士 mizu=水をくむ（作業） ike=イコニウムの川べり tar=タルソスの城壁と旗 yoru=城壁の外の夜 yama=けわしい山道 arm=アルメニアの町 aki=山をこえて、平野 */
function scNatu(){seed=1081;const g=new THREE.Group();const sD=sky('#6aa8dc','#f8ecc8','#c8b080'),sN=sky('#0a1024','#28305a','#0c0e18'),sR=sky('#7a8a98','#c8ccc8','#7a7a70');g.add(sD,sN,sR);const sun=dayL(g);const far=new THREE.Group();flatGround(g,'#c4ac74');for(let i=0;i<9;i++)far.add(place(mountain(rr(7,11),rr(3,6),false,'#b8a080'),-30+i*7.5,-.2,rr(-56,-42)));g.add(far);
 const P=PH(g,['base','usi','mizu','ike','tar','yoru','yama','arm','aki']);const W=[],R=[],K=[];const p=(k,...a)=>{const q=put(P[k],...a);W.push(q);return q;};const hi=(k,x,z,s=.9)=>{const q=kagari(s);place(q,x,0,z);P[k].add(q);K.push(q.userData.f);};const gr=(k,c)=>{const m=mesh(new THREE.PlaneGeometry(90,60).rotateX(-Math.PI/2),M(c),0,.012,-20,false);m.receiveShadow=true;P[k].add(m);};
 const noru=(sk,c,x,z,r,s)=>{const q=new THREE.Group();q.add(place(usi(c),0,0,0,0,1.0));const m=soldier(sk+':ride');place(m,0,.52,.04,0,.95);q.add(m);place(q,x,0,z,r,s);return q;};
 for(const k of ['base','usi'])for(let i=0;i<12;i++){const q=mesh(new THREE.DodecahedronGeometry(rr(.12,.34)),M(i%2?'#b09870':'#a08a64'),(i%2?1:-1)*rr(1.6,7),.08,rr(-14,1));P[k].add(q);}
 p('base','boj',-.5,.5,Math.PI-.35,1.62);p('base','kis',.55,-.1,Math.PI-.3,1.48);P.base.add(place(horse('bay'),1.25,0,-.5,Math.PI-.3,1.35));for(let i=0;i<15;i++)p('base',['ps','h2','pb','w1','ps','h3','kis'][i%7],-1.3+(i%4)*.78,-1.9-Math.floor(i/4)*1.05,Math.PI-.25,1.42);{const h=horse('grey');place(h,-1.75,.16,.1,1.9,1.35);h.rotation.z=1.4;P.base.add(h);}{const s=mesh(sph(1.4,16,12),new THREE.MeshBasicMaterial({color:'#fff8d8'}),7,17,-60,false);P.base.add(s);}
 P.usi.add(noru('pk','#8a5a34',-.75,.1,Math.PI-.5,1.4),noru('pk','#c8a878',1.6,-1.8,Math.PI-.35,1.45));p('usi','tanj',1.0,.55,HR+.5,1.5);{const c=niguruma();place(c,.45,0,-2.3,Math.PI-.25,1.05);P.usi.add(c);for(const [m,x,z] of [[hituji(),.15,-1.05],[hituji('#d8ccb8'),.5,-1.1],[inu(),.1,-.35],[inu(),.42,-.4]])P.usi.add(place(m,x,0,z,Math.PI-.25,1.25));}for(let i=0;i<8;i++)p('usi',['ps','w2','pb','h4'][i%4],-1.7+(i%4)*1.1,-3.6-Math.floor(i/4)*1.1,Math.PI-.2,1.42);
 const kawa=(k,z,w=2.8)=>{const q=water(60,w,'#58a0c4');q.position.set(0,.03,z);P[k].add(q);for(let i=0;i<18;i++)P[k].add(mesh(cone(.05,rr(.35,.7),4),M('#6a9a48'),rr(-5,5),.24,z+w/2+rr(-.1,.25)));};
 for(const k of ['ike','mizu']){gr(k,'#a4a860');for(let i=0;i<11;i++)P[k].add(place(zoki(rr(1.3,2)),-10+i*2,0,rr(-10,-7.5)));}kawa('ike',-3.6);for(const [x,z,i] of [[-5,-13,0],[-2.6,-12.6,1],[.2,-13.4,2],[2.8,-12.4,3],[5.2,-13.2,0]])P.ike.add(place(ishi(i),x,0,z,rr(-.2,.2),1.8));P.ike.add(place(dokyo(),-1.0,0,-15,0,1.6));p('ike','boj',-.55,.6,HL-.5,1.62);p('ike','ar2',.5,.6,HR+.45,1.48);p('ike','arw2',1.3,-.1,HR+.6,1.44);p('ike','ps',-1.5,-1.4,.1);p('ike','kis',.2,-1.7,-.1);P.ike.add(place(horse('dun'),1.7,0,-1.6,.3,1.35));
 kawa('mizu',-1.9,2.6);const fk=[];for(let i=0;i<3;i++){const q=new THREE.Group();q.add(place(fukuro(.45),0,0,0));const f=place(fukuro(1.05),0,0,0);f.visible=false;q.add(f);place(q,-.55+i*.55,0,.25,0,1.7);q.userData.f=f;q.userData.e=q.children[0];P.mizu.add(q);fk.push(q);}p('mizu','ar2',-1.15,-.1,HL-.6,1.48);p('mizu','tanj',1.2,-.05,HR+.6,1.5);p('mizu','w1',.1,-.55,Math.PI,1.44);P.mizu.add(place(rakuda(),-2.6,0,-4.6,-1.4,1.3),place(usi('#a8784a'),2.7,0,-4.6,1.3,1.4));
 const shiro=(k,z)=>{for(let i=0;i<9;i++)P[k].add(place(jouB(2,2.3),-8+i*2,0,z));for(let i=0;i<5;i++)P[k].add(place(touB(3.4,1.15),-8+i*4,0,z));};gr('tar','#b4a868');shiro('tar',-6.2);P.tar.add(place(monB2(2.1),2,0,-5.95,0,.85));for(const [c,x,z,r] of [['ro',2.55,-5.7,.05],['ro',-1.6,-5.7,.05]])P.tar.add(place(hata(c),x,1.7,z,r,1.6));{const h=hata('#2a7a4a');place(h,-.35,.06,-1.5,.5,1.7);h.rotation.z=1.42;P.tar.add(h);}p('tar','tanj',-.55,.6,HL-.4,1.5);p('tar','bau',.5,.6,HR+.45,1.58);p('tar','pk',1.45,-.5,HR+.3);p('tar','ps',-1.45,-.4,HL-.3);for(let i=0;i<8;i++)p('tar','ps',.6+(i%4)*.7,-2.6-Math.floor(i/4)*.9,.1,1.42);
 gr('yoru','#7a7448');shiro('yoru',-7.2);P.yoru.add(stars(),moonM(14,22,-70,2.4));hi('yoru',-.2,-1.0,.6);for(const [x,z,r] of [[-1.3,-.7,.4],[.9,-.8,-.3],[-.9,-2.0,1.2],[.6,-2.2,-1.1]]){const b=new THREE.Group();bx(b,.42,.1,1.0,'#7a6a52',0,.05,0);sp(b,.1,'#c8a078',0,.14,-.58);place(b,x,0,z,r,1.1);P.yoru.add(b);}for(const [x,z] of [[-1.9,-1.8],[1.9,-1.6]])P.yoru.add(place(hata('bo'),x,0,z,.1,1.7));
 {const m=mesh(box(3.0,.5,40),M('#9a8a72'),-.5,-.22,-14);P.yama.add(m);for(let i=0;i<14;i++){const c=mesh(new THREE.DodecahedronGeometry(rr(1.6,2.8)),M(['#8a7c68','#7c705e','#94866f'][i%3]),-3.8-rr(0,.6),rr(.6,2.8),2-i*1.9);c.scale.y=rr(1.2,1.9);P.yama.add(c);}for(let i=0;i<9;i++)P.yama.add(place(mountain(rr(6,10),rr(7,12),i%2===0,'#7e8480'),4+i*4.2,-9,rr(-46,-24)));const v=mesh(new THREE.PlaneGeometry(40,60).rotateX(-Math.PI/2),M('#5a6450'),21,-8.8,-24,false);P.yama.add(v);p('yama','boj',-.5,.5,Math.PI-.4,1.62);p('yama','kis',.4,-.2,Math.PI-.3,1.48);for(let i=0;i<9;i++)p('yama',['ps','h2','pb','w1','ps'][i%5],-1.4+(i%2)*.95,-1.7-i*.95,Math.PI-.15,1.42);P.yama.add(place(horse('black'),.75,0,-2.2,Math.PI-.25,1.3));for(const [x,z] of [[.35,.5],[.15,.72]]){const q=mesh(box(.42,.3,.3),M('#8a5a34'),x+.6,.14,z-.1);q.rotation.y=.4;P.yama.add(q);}}
 gr('arm','#a4a462');for(const [x,z,i,r] of [[-2.9,-3.4,1,.4],[2.9,-3.6,3,-.4],[-4.2,-6.8,2,.3],[4.2,-7,0,-.3]])P.arm.add(place(ishi(i),x,0,z,r,1.9));P.arm.add(place(dokyo(),0,0,-8.4,0,1.9));p('arm','arw',-.5,.6,HL-.4,1.45);p('arm','boj',.55,.65,HR+.5,1.62);p('arm','aro',-1.4,-.4,HL-.4,1.5);p('arm','ar1',1.5,-.7,HR+.4);p('arm','ps',.3,-1.6,Math.PI+.4);p('arm','arw2',-.45,-1.7,Math.PI-.4,1.44);{const t=new THREE.Group();bx(t,1.3,.06,.55,'#8a6640',0,.5,0);for(const [a,b] of [[-.58,-.2],[.58,-.2],[-.58,.2],[.58,.2]])bx(t,.06,.5,.06,'#6a4628',a,.25,b);for(let i=0;i<6;i++)sp(t,.09,['#d8a860','#c8884a','#e0b870'][i%3],-.5+i*.2,.58,(i%2-.5)*.2,1.2,.7,1);place(t,-.1,0,-.55,0,1.15);P.arm.add(t);}
 gr('aki','#9aa45a');{const w=water(3,50,'#5a98b8');w.position.set(3.2,.03,-22);w.rotation.y=.18;P.aki.add(w);for(let i=0;i<11;i++)P.aki.add(place(jouB(2,1.6),-9+i*2,.0,-27));for(let i=0;i<8;i++)P.aki.add(place(touB(2.8,1),-9+i*3,0,-26.8));for(let i=0;i<5;i++)P.aki.add(place(mountain(rr(5,8),rr(5,8),false,'#8a8a78'),-10+i*5,-.2,-37));}p('aki','boj',-.5,-.6,HL-.8,1.62);p('aki','tanj',.5,-.65,HR+.8,1.5);p('aki','tat',1.4,-.3,HR+.4,1.48);p('aki','ps',-1.5,-.4,-.2);
 const api={reset(){fk.forEach(q=>{q.userData.f.visible=false;q.userData.e.visible=true;q.position.set(q.userData.x0,0,.25);q.rotation.x=0;});},async kumu(i,ok){const q=fk[i];if(!ok){await tween(.4,k=>{q.rotation.z=Math.sin(k*Math.PI*4)*.12;});q.rotation.z=0;return;}const z0=q.position.z;await tween(.6,k=>{q.position.z=z0-ease(k)*1.35;q.position.y=Math.sin(k*Math.PI)*.3;});q.userData.f.visible=true;q.userData.e.visible=false;await tween(.6,k=>{q.position.z=z0-1.35+ease(k)*1.35;q.position.y=Math.sin(k*Math.PI)*.35;});q.position.y=0;}};fk.forEach(q=>q.userData.x0=q.position.x);
 const cams={base:[-.1,1.0,-1.6,.4,1.2,6.7],usi:[0,.95,-1.0,-.3,1.15,6.3],mizu:[0,.75,-.8,.25,1.35,5.6],ike:[0,1.0,-1.6,-.3,1.1,6.5],tar:[-.2,1.15,-1.8,.3,1.05,6.8],yoru:[0,.9,-1.8,.3,1.4,6.4],yama:[-.3,1.0,-1.4,1.3,1.5,6.3],arm:[0,.95,-.8,.3,1.0,6.0],aki:[0,1.0,-3,-.2,1.5,7.6]};return scRet({g,api,fog:['#f0e2bc',20,80],cams,on(v){const k=P[v]?v:'base';for(const q in P)vis(P[q],q===k);const n=k==='yoru',r=k==='yama';vis(far,k!=='yama'&&k!=='aki');vis(sN,n);vis(sR,r);vis(sD,!n&&!r);sun.intensity=n?.28:r?.6:1.0;sun.color.set(n?'#9ab0f0':r?'#dce4ec':'#fff2d6');const f=n?'#182038':r?'#b8bcb8':'#f0e2bc';this.fog=[f,n?10:20,n?46:80];if(scene.fog&&cur===this)scene.fog.color.set(f);if(k==='mizu')api.reset();},update(t){step(W,t,1.6,.007);K.forEach((f,i)=>f.scale.y=1+.2*Math.sin(t*11+i));}});}""","natu:scNatu")
mapv(R=""" R.kou=grp(route([[30.6,39.7],[31.2,38.7],[32.4,37.95]],red,.12),route([[32.6,37.8],[33.4,37.6],[34.0,37.52]],red,.12));R.kou.add(hring(32.49,37.87,'#ffd25a',.8),hring(34.05,37.51,'#ffd25a',.8));
 R.waka=grp(route([[34.1,37.6],[34.9,38.4],[35.4,38.7]],red,.1),route([[35.6,38.65],[36.3,38.1],[36.8,37.65]],red,.1),route([[34.0,37.35],[34.6,37.1],[34.85,36.95]],pur(),.08));R.waka.add(hring(34.89,36.92,'#ffd25a',.7),hring(36.92,37.58,'#ffd25a',.7));
 R.ede=grp(route([[37.0,37.55],[37.9,37.25],[38.6,37.17]],pur(),.09),route([[36.85,37.4],[36.5,36.9],[36.25,36.4]],red,.1));R.ede.add(hring(38.79,37.16,'#ffd25a',.7),hring(36.16,36.2,'#ffd25a',1.0));""",
labels="L('ドリュラエウム',30.5,40.2,'hl',.2,'kou'),L('イコニウム',32.2,37.3,'big',.2,'kou'),L('ヘラクレア',34.3,38.0,'',.2,'kou|waka'),L('タルソス',34.7,36.45,'big',.2,'waka'),L('カイサリア',35.4,39.15,'',.2,'waka'),L('マラシュ',37.3,37.95,'',.2,'waka|ede'),L('エデッサ',38.6,36.75,'big',.2,'ede'),L('アンティオキア',36.2,35.75,'big',.2,'ede')",
cam="kou:cm(32.3,38.5,17,7),waka:cm(35.5,37.7,16,7),ede:cm(37.2,36.9,14,6)",tex="kou:'aft',waka:'aft',ede:'aft'")
por(r""" baudou:svgP(kamiU('#2a1c14','bob')+kao('#e8c4a4',24,31)+kusS('#3a4a7a','#2a3a6a')+kamiS('#2a1c14','bob')+mayu(3,3.2,'#1c120c')+me2('#4a5a7a',75,1)+hana()+kuti(0)+hige('#2a1c14',3)),
 armenia:svgP(kamiU('#d8d4cc','')+kao('#d8a880',23,30)+humei('#5a7a5a','#d8b860')+kamiS('#d8d4cc','bowl')+mayu(1,3,'#a8a49c')+me(77,1)+hana()+siwa+kuti(1)+hige('#d8d4cc',3)),
 armeniaw:svgP(`<path d="M34 60 C30 26 54 18 70 18 C86 18 110 26 106 60 C112 92 112 108 114 126 L26 126 C28 108 28 92 34 60Z" fill="#f0e8d8"/>`+kao('#e4b48c',21,27)+humei('#a83a3a','#e8c46a')+kamiS('#241812')+mayu(1,2.2,'#241812')+me2('#4a3020',77,1.15)+hana(79)+kuti(1)+`<path d="M40 62 C38 34 56 26 70 26 C84 26 102 34 100 62 C96 46 84 40 70 40 C56 40 44 46 40 62Z" fill="#f0e8d8"/>`)""",
"baudou:'ボードゥアン',armenia:'アルメニア人の老人',armeniaw:'アルメニア人の女の人'")
yomi("高原:こうげん 革:かわ 袋:ふくろ 羊:ひつじ 旗:はた 鎧:よろい 山脈:さんみゃく 平野:へいや 領主:りょうしゅ 養子:ようし 犬:いぬ")
people(""" baudou:{n:'ボードゥアン',y:'Baudouin de Boulogne',k:'ゴドフロワの弟',t:'三男で、もらえる領地がなかった。タルソスをめぐって、タンクレードと争う。このあと、エルサレムへは向かわず、アルメニア人の町エデッサのあるじになり、十字軍で最初の国をたてた。のちに、エルサレムの王にもなる。',ch:8,col:GD},
 armenia:{n:'アルメニアの人びと',y:'Armenians',k:'キリスト教を信じる、古い民族',t:'4世紀の初めごろ、世界で早くにキリスト教を国の教えにした。トルコ系の人びとが広がってくると、多くがタウルス山脈のまわりに移り、小さな国をいくつもつくっていた。十字軍に、食べ物や道の知恵をあたえた。',ch:8,col:'#c86a4a'}""")
chart(""" {h:760,nodes:{godefroy:[92,80],baudou:[180,260],tancred:[300,80],boemon:[300,440],armenia:[60,440],tatik:[180,620]},rels:[
  {a:'godefroy',b:'baudou',l:'兄と弟',ev:'edessa',t:'ゴドフロワは、弟とタンクレードの争いを聞いて、弟をしかったという。'},
  {a:'baudou',b:'tancred',l:'町を取り合う',ev:'tarsos',t:'タルソスでは旗を取りかえられ、つぎの町では、味方どうしで戦いになってしまった。'},
  {a:'tancred',b:'boemon',l:'おいとおじ',ev:'tarsos',t:'ボエモンが送った300人の兵は、町に入れてもらえなかった。'},
  {a:'baudou',b:'armenia',l:'エデッサへ',ev:'edessa',t:'エデッサの領主は、年をとって子どもがいなかったので、ボードゥアンを養子にむかえた。'},
  {a:'armenia',b:'boemon',l:'水と食べ物',m:.5,ev:'mizu8',t:'アルメニアの町は、つかれきった十字軍をむかえ入れた。'},
  {a:'tatik',b:'boemon',l:'道の案内',ev:'yama8',t:'タティキオスは、むかしの帝国の道を知っていた。'}]}""")
events(""" {id:'kawaki',ch:8,y:'1097年 7月〜8月',n:'かわきの道',img:'natu',t:'スルタンが食べ物と水をなくしていった高原を、十字軍は真夏に歩いた。よろいを着た兵がたおれ、馬のほとんどが死んだ。騎士の多くは、歩くか、牛に乗るしかなくなった。'},
 {id:'hituji',ch:8,y:'1097年 夏',n:'羊や犬の荷車',img:'natu:usi',t:'荷物をはこぶ馬やろばがいなくなると、やぎや羊、犬にまで荷物を引かせた。いっしょに歩いた司祭フーシェが、「笑ってしまうが、かわいそうで泣けてもくる」という気持ちで書きのこしている。'},
 {id:'mizu8',ch:8,y:'1097年 8月',n:'水の袋',img:'natu:ike',t:'イコニウム（いまのコンヤ）で、町に近いところの人びとが、この先は丸一日、水がないから、袋につめていくようにと教えてくれた。8月の終わりにはヘラクレアの町に着いた。'},
 {id:'tarsos',ch:8,y:'1097年 9月',n:'タルソスの旗',img:'natu:tar',t:'先に着いたタンクレードの旗が、町にあがった。あとから大軍で着いたボードゥアンは、町をわたすようせまり、旗を自分のものにかえさせた。'},
 {id:'sanbyaku',ch:8,y:'1097年 9月',n:'城壁の外の300人',img:'natu:yoru',t:'ボエモンが送った300人の兵が着いたが、ボードゥアンは町に入れなかった。その夜、町から去る守りの兵におそわれ、眠っていた300人が命を落としたと伝えられる。ボードゥアンは、自分の兵からも責められた。'},
 {id:'yama8',ch:8,y:'1097年 10月',n:'死の山道',img:'natu:yama',t:'秋の雨でぬかるんだ山道から、馬や荷物が谷へ落ちた。騎士たちは、重いよろいやかぶとを、わずかなお金で売ったり、捨てたりしたと『フランク人の事績』に書かれている。'},
 {id:'edessa',ch:8,y:'1097年 10月〜1098年 3月',n:'エデッサへ',img:'natu:arm',t:'ボードゥアンの妻ゴデヒルデは、この旅のとちゅう、マラシュでなくなった。ボードゥアンは本隊をはなれて東へ行き、エデッサの領主の養子になった。まもなく領主は町の人びとに殺され、ボードゥアンが町のあるじになった。'}""")
story(r"""const CH8=[
 {bg:'map:kou',tag:['1097年 7月','小アジアの高原'],t:'ドリュラエウムから、つぎの大きな町イコニウムまで、およそ300キロ。村には人がいない。井戸はうめられ、畑は焼けていた。'},
 {bg:'natu',tag:['1097年 7月','木のない高原'],ev:'kawaki',t:'日かげは、どこにもない。馬がたおれるたびに、また一人、騎士が歩きになった。'},
 {bg:'natu',sp:'junrei',t:'のどが、かわいて……声が、出ません……。あの草をかんだら、少しは、しめるかな……。'},
 {bg:'natu:usi',tag:['1097年 8月','高原の道'],sp:'tancred',right:1,t:'おい、おまえ、その馬、ずいぶん角がりっぱだな！'},
 {bg:'natu:usi',sp:'kishi_n',t:'……牛ですよ。わたしの馬は、おととい、たおれました。これでも、歩くよりは、ずっとましです。'},
 {bg:'natu:usi',ev:'hituji',t:'荷車を引いているのは、羊と犬だった。見た者は笑い、それから、だまりこんだ。'},
 {bg:'natu:ike',tag:['1097年 8月','イコニウムの川べり'],pp:['armenia'],t:'8月のなかば、ようやくイコニウムに着いた。町はからっぽだったが、まわりには川が流れ、くだものの木がしげっている。だれもが、水にとびこんだ。'},
 {bg:'natu:ike',sp:'armenia',right:1,t:'わしらは、このあたりに古くから住む、アルメニアの者じゃ。……あんたがた、この先へ行くのかね。つぎの川までは、丸一日、水がないぞ。'},
 {bg:'natu:ike',sp:'boemon_j',t:'まる一日……。もう、馬も人も、これ以上は失えない。'},
 {work:'mizubukuro'},
 {bg:'map:waka',tag:['1097年 9月','ヘラクレアから'],ev:'mizu8',t:'ヘラクレアで、軍はまた分かれた。本隊は北へまわる道を、タンクレードとボードゥアンは、それぞれ兵をつれて、海に近い町タルソスをめざした。'},
 {bg:'natu:tar',tag:['1097年 9月','タルソスの城壁の前'],pp:['baudou'],ev:'tarsos',t:'先に着いたのは、タンクレード。町の人びとはむかえてくれて、塔には、タンクレードの旗があがった。……ところが、つぎの朝。'},
 {bg:'natu:tar',sp:'tancred',t:'おれの旗が、地面に落ちてる！ ……ボードゥアンどの、これは、どういうことだ！'},
 {bg:'natu:tar',sp:'baudou',right:1,t:'わたしの兵は、おまえの5倍だ。町の人びとも、強いほうに守ってもらいたいそうだよ。'},
 {bg:'natu:yoru',tag:['その数日後の夜','タルソスの城壁の外'],ev:'sanbyaku',bgm:'off',t:'ボエモンが送った300人の兵が、おくれて着いた。ボードゥアンは、門を開けなかった。その夜、眠っていた300人は、町を去る敵におそわれ、朝をむかえられなかった。'},
 {bg:'natu:tar',tag:['1097年 10月','つぎの町で'],sp:'tancred',t:'……門さえ開けてくれていたら。敵は、いったい、だれなんだ！'},
 {bg:'natu:tar',t:'二人の兵は、つぎの町で、とうとう味方どうしで戦ってしまう。頭が冷えると、二人とも後悔して、仲直りをした。'},
 {bg:'natu:yama',tag:['1097年 10月','タウルス山脈'],ev:'yama8',t:'そのころ本隊は、雨の山道にいた。馬が足をすべらせ、つながれた荷物ごと、谷へ消えていく。'},
 {bg:'natu:yama',sp:'junrei',t:'もう、よろいが重くて……。だれか、買ってくれませんか。銅貨3枚でも、いいんです。'},
 {bg:'natu:arm',tag:['1097年 10月','アルメニア人の町 マラシュ'],pp:['armenia'],sp:'armeniaw',t:'まあ、こんなにやせて……。さあ、パンをどうぞ。教会で、いのっておりましたよ。'},
 {bg:'natu:arm',sp:'boemon_j',right:1,t:'ありがたい。……ニカイアから、ここまで4か月。人の家で食べるパンが、こんなにうまいとはな。'},
 {bg:'map:ede',tag:['1097年 10月','マラシュから'],ev:'edessa',t:'タルソスのことで気まずくなったボードゥアンは、本隊をはなれ、東のアルメニア人の町エデッサへ向かった。十字軍は、少しずつ、ばらばらになりはじめていた。'},
 {bg:'natu:aki',tag:['1097年 10月20日ごろ','山をこえて'],sp:'tancred',right:1,t:'おじ上、見えましたよ！ ……うわっ、なんだ、あの城壁。どこまで続いているんだ？'},
 {bg:'natu:aki',sp:'boemon_j',t:'アンティオキア。……世界で、もっとも大きな町の一つだ。（この町さえ、手に入れば。）'}
];""")
works(r"""/* 第8章の作業：水の袋 */
WORKS.mizubukuro=async function(){
 const W=$('#wk');W.classList.add('on');const D=t=>`<div class="wkday">イコニウムの川べり${t?'　'+t:''}</div>`,TA='<circle cx="82" cy="14" r="8" fill="#ffd860"/><path d="M0 52 h100 v18 h-100z" fill="#c4ac74"/>',UM=(x,y,c='#7a4a2a')=>`<g transform="translate(${x} ${y})"><path d="M-12 -6 h20 l5 -8 5 3 -4 6 -2 8 h-24z" fill="${c}"/><path d="M-10 3 v9 M-4 3 v9 M5 3 v9 M9 3 v9" stroke="${c}" stroke-width="2.6"/></g>`,FK=(x,y,s=1)=>`<g transform="translate(${x} ${y}) scale(${s})"><path d="M-3 -10 h6 l1 4 q9 5 5 14 q-9 7 -18 0 q-4 -9 5 -14z" fill="#9a6a3e"/><path d="M-6 3 q6 4 12 0" stroke="#8ad0f0" stroke-width="2.4" fill="none"/></g>`;
 await wkAsk(D(),'水と荷物を、どうする？','この先は、丸一日、水がない。のこった馬は少なく、人も、つかれきっている。',[
  {k:'isogu',n:'何も持たずに、昼も夜も走りぬける',svg:NO2D(TA+UM(36,42)+'<path d="M56 34 h16 M58 41 h12 M56 48 h16" stroke="#fff" stroke-width="2.4"/>')},
  {k:'ido',n:'荷物はいつもどおり。水は、着いた所で井戸をほる',svg:NO2D(TA+'<ellipse cx="36" cy="54" rx="14" ry="5" fill="#5a4630"/><path d="M58 56 L72 32 M68 30 l10 6" stroke="#8a6238" stroke-width="3"/>')},
  {k:'ok',n:'町の人に教わって、革の袋に水をつめていく',svg:NO2D(TA+FK(28,38,1.25)+FK(50,40,1.25)+FK(72,40,1.25))}],
  {isogu:'真夏の太陽の下で走れば、いちばん先に、のこりの馬がたおれてしまう。',ido:'かわいた土地では、ほっても水が出るとはかぎらない。出なければ、そこで終わりだ。'});
 await wkOk(D(),'これだ！','この土地に長く住む人は、旅のしかたを知っている。袋につめた水を、人にも、馬にも、牛や羊にも持たせる。よけいな荷物は、置いていこう。','水をくむ');
 show('natu','mizu');const A=SC.natu.api;A.reset();
 const PL=['馬の分','人の分','つぎの日の分'];for(let i=0;i<3;i++){let ok=false;while(!ok){ok=await wkGauge(D(PL[i]),['やぎの革をぬい合わせた袋だ。印が緑の所に来たら、川にしずめよう。','口をしっかり、しばっておく。一しずくも、こぼさないように。','さいごの袋。これが、だれかの命を助けるかもしれない。'][i],2.2+i*.4,'くむ！',[['ザブッ','トプトプ','ザブーン！'][i],'こぼれた…']);await A.kumu(i,ok);
   if(!ok){wkSet(`${D(PL[i])}<p class="ng">口が水の上に出てしまった。もう一度。</p>`);await wait(800);}else await wait(300);}}
 wkSet(`${D()}<b class="t">水の用意ができた！</b><p>つぎの川に着いたとき、たおれた者は、これまでより、ずっと少なかった。</p><button class="wkgo" data-v="1">つぎへ</button>`);await wkWait('button');W.classList.remove('on');
};""")
chapter("next:'つぎの章：夏の道","{short:'第8章',sub:'第8章',name:'夏の道',year:'1097年 7月〜10月',from:'map:higa',pre:CH8,battle:null,\n  did:'十字軍は、水のない高原と、けわしい山をこえて、4か月かけてアンティオキアの前に着いた。',\n  learn:'この道で十字軍を苦しめたのは、敵の兵よりも、暑さとかわき、そして仲間どうしの争いだった。助けてくれたのは、その土地に住むアルメニアの人びとである。土地のことは、そこにくらす人が、いちばんよく知っている。',\n  next:'つぎの章：長い城壁（準備中）'}")
lib.save()
