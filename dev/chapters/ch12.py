# 第12章「かこまれた町」（戦いなし。作業：にげる兵を、どう止める？）
import sys;sys.path.insert(0,'chapters')
import lib;from lib import *
kn(""" guy0:{c:'#8a3a4a',m:'#b8a060',md:'#8a7440',lam:1,hl:'bare',w:'bare',be:1,hr:'#c89a5a',hs:'bowl',cp:'#2f4a8a',sk:'#eac0a0'},          /* 弟ギー（皇帝に仕える） */
 keb0:{c:'#2a2a4a',m:'#d0a848',md:'#9a7430',lam:1,hl:'turk',w:'bare',be:2,hr:'#1c1410',cp:'#8a2a2a',sk:'#cf9a6c'},
 keb:{c:'#2a2a4a',m:'#d0a848',md:'#9a7430',lam:1,hl:'turk',w:'sword',be:2,hr:'#1c1410',cp:'#8a2a2a',sk:'#cf9a6c'}                      /* ケルボガ */""")
ht("pet:{c:'#8a7a5a',h:'#5a4a3a',hr:'#7a5a3a',be:1}")
scene(r"""/* かこまれたアンティオキア。base=城壁の上から見る大軍 hara=飢えた通り nawa=夜、縄で下りる兵 mon=門をしめる（作業） phil=皇帝の陣 moe=燃える家 kyo=教会の床をほる ker=ケルボガの天幕 */
function scKako(){seed=1121;const g=new THREE.Group();const sD=sky('#6aa0d8','#f4e8c8','#a0a070'),sN=sky('#0a1024','#28305a','#0c0e18'),sE=sky('#7a6a90','#f0b080','#7a6850');g.add(sD,sN,sE);const sun=dayL(g);const gd=new THREE.Group();flatGround(gd,'#a4a060');g.add(gd);
 const P=PH(g,['base','hara','nawa','mon','phil','moe','kyo','ker']);const W=[],K=[];const p=(k,...a)=>{const q=put(P[k],...a);W.push(q);return q;};const hi=(k,x,z,s=.9,y=0)=>{const q=kagari(s);place(q,x,y,z);P[k].add(q);K.push(q.userData.f);};const yuka=(k,c,w=30)=>{const m=mesh(new THREE.PlaneGeometry(w,40).rotateX(-Math.PI/2),M(c),0,.012,-12,false);m.receiveShadow=true;P[k].add(m);};const ie=(k,n=5)=>{for(let i=0;i<n;i++)for(const s of [-1,1])P[k].add(place(ishi((i*2+(s>0))%4),s*2.85,0,-.6-i*2.5,-s*Math.PI/2+rr(-.05,.05),2.1));};
 {const q=P.base;bx(q,14,.14,3.6,'#c8b890',0,-.02,.4);for(let i=0;i<7;i++)q.add(place(jouB(2,1.0),-6+i*2,0,-1.2));for(const x of [-3.0,3.0])q.add(place(touB(3.4,1.5),x,0,-1.3));const gg=mesh(new THREE.PlaneGeometry(90,60).rotateX(-Math.PI/2),M('#a4a060'),0,-1.2,-32,false);q.add(gg);const w=water(80,2.6,'#5a94b0');w.position.set(0,-1.15,-6.6);q.add(w);for(let i=0;i<54;i++){const x=rr(-13,13),z=rr(-27,-9.5);q.add(place(tento(['#e8dcc0','#d8c8a8'][i%2],['#1f6a62','#2a2a5a','#8a2a2a','#d8a83a'][i%4]),x,-1.2,z,rr(-.3,.3),.85));if(i%6===0)q.add(place(hata(['se','#2a2a5a','#8a2a2a'][i/6%3|0]),x+.8,-1.2,z,0,1.6));}for(let i=0;i<9;i++)q.add(place(mountain(rr(7,11),rr(3,5),false,'#a09a80'),-30+i*7.5,-1.2,rr(-56,-44)));p('base','boj',-.5,.5,HL-.6,1.62);p('base','tanj',.5,.5,HR+.6,1.5);p('base','ps',1.4,-.3,HR+.3);p('base','gen',-1.45,-.3,HL-.2);}
 yuka('hara','#8a7e68');ie('hara');P.hara.add(place(dokyo(),0,0,-14.5,0,2.0));hi('hara',0,-.4,.75);{const n=new THREE.Group();for(const x of [-.4,.4])bx(n,.04,.8,.04,'#5a4030',x,.4,0);bx(n,.9,.04,.04,'#5a4030',0,.8,0);cy(n,.2,.15,.24,'#4a4a4e',0,.52,0,0,0,0,10);cy(n,.18,.18,.02,'#8a7a5a',0,.645,0,0,0,0,10);place(n,0,0,-.4,0,1.15);P.hara.add(n);}p('hara','ps',-.7,.35,HL-.7);p('hara','w1',.75,.3,HR+.7,1.44);{const c=put(P.hara,'kod',.2,.75,HR+1.2,1.0);W.push(c);}p('hara','arw2',-1.3,-1.1,HL-.2,1.44);p('hara','kis',1.35,-1.2,HR+.2);
 {const q=P.nawa;for(let i=0;i<9;i++)q.add(place(jouB(2,3.8),-8+i*2,0,-3.4));for(const x of [-3.6,3.4])q.add(place(touB(5.0,1.5),x,0,-3.4));for(const [x,l,y,k] of [[-.95,3.4,1.75,'kis'],[.75,3.2,2.55,'ps'],[1.75,3.3,.95,'pb']]){cy(q,.022,.022,l,'#d8c08a',x,3.8-l/2,-2.98,0,0,0,5);const s=put(q,k,x,-2.82,0,1.25);s.position.y=y-.75;}for(const [x,z,r] of [[-.4,.2,-.4],[.7,-.3,.35]])p('nawa','kis',x,z,Math.PI+r,1.45);q.add(stars(),moonM(-13,21,-70,2.2));glowL(q,0,3.2,2.4,.7,10,'#c8d4ff');}
 yuka('mon','#9a8c70');const mo=[];{const q=P.mon;for(let i=0;i<4;i++)for(const s of [-1,1])q.add(place(jouB(2,3.2),s*(2.35+i*2),0,-3.2));for(const s of [-1,1])q.add(place(touB(4.2,1.3),s*2.0,0,-3.1));bx(q,2.9,.9,.7,'#cbb894',0,3.1,-3.2);bx(q,2.7,2.7,.02,'#e8dcb8',0,1.35,-3.55);for(const s of [-1,1]){const pv=new THREE.Group();bx(pv,1.3,2.6,.12,'#6a4428',-s*.65,1.3,0);for(const y of [.4,1.3,2.2])bx(pv,1.3,.1,.15,'#3a3a3e',-s*.65,y,0);place(pv,s*1.32,0,-3.0);q.add(pv);mo.push([pv,s]);}const kn_=new THREE.Group();bx(kn_,2.9,.24,.2,'#8a5a34',0,0,0);for(const x of [-.9,0,.9])bx(kn_,.12,.28,.23,'#3a3a3e',x,0,0);place(kn_,0,1.5,-2.8);q.add(kn_);q.userData.kan=kn_;const jo=new THREE.Group();bx(jo,.34,.32,.14,'#e8c04a',0,0,0);const rg=mesh(new THREE.TorusGeometry(.12,.03,6,12),M('#c8a03a'),0,.2,0);jo.add(rg);bx(jo,.05,.12,.02,'#3a2a14',0,-.02,.08);place(jo,0,1.42,-2.6,0,1.1);q.add(jo);q.userData.jo=jo;p('mon','bi',-.78,.35,HL-.7,1.5);p('mon','boj',.8,.4,HR+.7,1.62);p('mon','ps',-1.7,-1.3,HL-.3);p('mon','kis',1.75,-1.3,HR+.3);}
 {const q=P.phil;q.add(place(tento('#d8c8d8','#7a2468'),0,0,-3.8,0,2.3),place(hata('bz'),-1.6,0,-1.7,.1,1.9),place(hata('bz'),1.75,0,-2.0,.1,1.9));for(let i=0;i<9;i++)q.add(place(mountain(rr(7,11),rr(3,6),false,'#b8a080'),-30+i*7.5,-.2,rr(-56,-42)));for(let i=0;i<9;i++)q.add(place(tento('#e0d8d0',i%2?'#7a2468':'#8a7a5a'),(i%2?1:-1)*rr(4,9),0,rr(-14,-5),0,1.3));p('phil','alx0',0,-.35,Math.PI,1.5);p('phil','eti',-.68,.6,HL+.25,1.52);p('phil','guy0',.72,.6,HR-.25,1.55);p('phil','pal0',-.75,-1.2,Math.PI-.3,1.46);p('phil','by',.9,-1.4,Math.PI+.3);}
 yuka('moe','#5a5040');ie('moe');for(const [x,y,z,s] of [[-1.95,1.6,-1.2,1.9],[-1.9,1.2,-3.6,2.2],[1.95,1.5,-3.2,2.0],[1.9,1.9,-5.8,2.4],[-1.8,1.8,-6.4,2.2]]){const f=fire(s);f.position.set(x,y,z);P.moe.add(f);K.push(f);}smoke(P.moe,-2.0,2.6,-3,9,1.5);smoke(P.moe,2.2,2.8,-5,9,1.6);p('moe','boj',0,.4,Math.PI-.2,1.62);p('moe','ps',-.85,-1.4,Math.PI+.2);p('moe','kis',.8,-1.9,Math.PI-.2);p('moe','ps',.1,-3.2,Math.PI);glowL(P.moe,0,2.6,-1.5,1.7,12,'#ff9040');P.moe.add(stars());
 {const q=P.kyo;yuka('kyo','#a89878');for(let i=0;i<8;i++)for(let j=0;j<8;j++)q.add(mesh(box(.98,.02,.98),M((i+j)%2?'#c8b898':'#b8a688'),-3.5+i,.014,1.6-j,false));q.add(mesh(box(12,6,.3),M('#d8c8a4'),0,3,-6.4));for(const s of [-1,1])for(let j=0;j<4;j++){q.add(mesh(cyl(.2,.23,4.4,10),M('#b89a80'),s*2.5,2.2,.6-j*1.9),mesh(box(.6,.26,.6),M('#e0d0b0'),s*2.5,4.4,.6-j*1.9));}{const a=mesh(cyl(1.1,1.1,.06,20),M('#3a5a8a'),0,3.9,-6.2);a.rotation.x=Math.PI/2;q.add(a);bx(q,.12,1.4,.05,'#e8c46a',0,3.9,-6.14);bx(q,.9,.12,.05,'#e8c46a',0,4.1,-6.14);}bx(q,1.8,.8,.7,'#c8b48c',0,.4,-5.4);bx(q,1.9,.06,.8,'#f4ecd8',0,.83,-5.4);const h=mesh(cyl(.85,.75,.03,14),M('#2a2018'),0,.03,-.55,false);q.add(h);for(let i=0;i<11;i++){const a=i/11*Math.PI*2;q.add(place(mesh(new THREE.DodecahedronGeometry(rr(.1,.2)),M(i%2?'#7a6448':'#8a7456')),Math.cos(a)*1.0,.08,-.55+Math.sin(a)*.85));}const pe=p('kyo','pet',0,-.5,Math.PI,1.46);pe.position.y=-.34;{const s=new THREE.Group();cy(s,.012,.018,.2,'#8a5a3a',0,0,0,0,0,0,5);const t=mesh(cone(.035,.16,5),M('#a89888'),0,.17,0);s.add(t);place(s,.24,.95,-.2,0,1.3);s.rotation.z=-.5;q.add(s);}p('kyo','ray',.92,.55,HR+.2,1.48);p('kyo','bi',-.92,.55,HL-.2,1.5);p('kyo','ps',1.35,-1.7,Math.PI+.4);p('kyo','pb',-1.3,-1.8,Math.PI-.4);for(const s of [-1,1]){const t=torch();place(t,s*2.28,2.0,-1.2,0,1.3);q.add(t);K.push(t.userData.f);}glowL(q,0,2.6,.6,.6,10,'#ffd090');}
 {const q=P.ker;q.add(place(tento('#e8dcc0','#2a2a5a'),0,0,-4.0,0,2.5),place(hata('#2a2a5a'),-1.6,0,-1.8,.1,1.9),place(hata('se'),1.7,0,-2.0,.1,1.9));for(let i=0;i<12;i++)q.add(place(tento('#d8c8a8',['#1f6a62','#8a2a2a','#d8a83a'][i%3]),(i%2?1:-1)*rr(3.6,9),0,rr(-14,-4),0,1.3));{const r=mesh(box(2.4,.02,1.8),M('#8a2a2a'),.2,.014,.1,false);q.add(r);}p('ker','keb0',.6,.45,HR+.45,1.56);p('ker','ert',-.6,.5,HL-.4,1.42);p('ker','kis0',-1.35,-.3,HL-.3,1.48);p('ker','soq',1.45,-.5,HR+.4,1.5);p('ker','rid0',.15,-1.4,Math.PI+.2,1.48);}
 const api={reset(){mo.forEach(([m,s])=>m.rotation.y=s*1.5);P.mon.userData.kan.visible=false;P.mon.userData.jo.visible=false;},async sime(i,ok){if(!ok)return;if(i===0)await tween(.9,k=>mo.forEach(([m,s])=>m.rotation.y=s*1.5*(1-ease(k))));else{const o=i===1?P.mon.userData.kan:P.mon.userData.jo;o.visible=true;const y=i===1?1.5:1.42;await tween(.5,k=>{o.position.y=y+.9*(1-ease(k));});o.position.y=y;}}};api.reset();
 const cams={base:[0,1.0,-.8,.3,1.25,6.2],hara:[0,.95,-1.0,-.3,1.05,6.2],nawa:[0,1.75,-1.8,.3,.7,7.5],mon:[0,1.35,-1.4,.3,.8,6.9],phil:[0,1.0,-.9,.3,1.0,6.2],moe:[0,1.2,-1.8,-.3,1.0,6.9],kyo:[0,1.05,-1.2,.3,1.4,6.5],ker:[0,.95,-.8,-.3,1.0,6.0]};return scRet({g,api,fog:['#e8dfc0',18,80],cams,on(v){const k=P[v]?v:'base';for(const q in P)vis(P[q],q===k);vis(gd,k!=='base');const n=k==='nawa'||k==='moe'||k==='kyo',e=k==='hara'||k==='ker';vis(sN,n);vis(sE,e);vis(sD,!n&&!e);sun.intensity=k==='kyo'?.4:n?.28:e?.6:.88;sun.color.set(k==='kyo'?'#ffe0b0':n?'#9ab0f0':e?'#ffc8a0':'#fff2d6');const f=k==='moe'?'#3a2018':n?'#182038':e?'#dca888':'#e8dfc0';this.fog=[f,n?10:18,n?44:80];if(scene.fog&&cur===this)scene.fog.color.set(f);if(k==='mon')api.reset();},update(t){step(W,t,1.5,.006);K.forEach((f,i)=>f.scale.y=(f.userData.s0||(f.userData.s0=f.scale.y))*(1+.2*Math.sin(t*11+i)));smokeTick(P.moe,t);}});}""","kako:scKako")
mapv(R=""" R.fil=grp(route([[29.2,40.9],[30.0,39.8],[31.2,38.5]],pur(),.12),route([[36.0,36.3],[34.4,37.3],[32.2,38.1]],ym,.1));R.fil.add(hring(31.42,38.35,'#ffd25a',.9),hring(36.16,36.2,'#ff7a5a',.9));""",
labels="L('コンスタンティノープル',28.7,41.6,'hl',.3,'fil'),L('フィロメリウム',31.4,37.7,'big',.2,'fil'),L('アンティオキア',36.0,35.5,'big',.2,'fil')",
cam="fil:cm(32.8,38.4,21,8)",pan="fil:[cm(30.8,39.2,17,7),cm(34.2,37.4,17,7)]",tex="fil:'aft'")
por(r""" guy:svgP(kao('#eac0a0',23,30)+kusS('#8a3a4a','#2f4a8a')+kamiS('#c89a5a','bowl')+mayu(4,3,'#9a7438')+me2('#4a7a9a',76,1.1)+hana()+kuti(-1)+hige('#c89a5a',1)),
 petrus:svgP(kamiU('#7a5a3a','bob')+kao('#dcb08c',22,29)+humei('#8a7a5a','#c8b890')+kamiS('#7a5a3a','bob')+mayu(4,2.8,'#5a4028')+me2('#6a5a3a',77,1.2)+hana()+kuti(0)+hige('#7a5a3a',1))""",
"guy:'ギー',petrus:'ペトルス'")
yomi("門番:もんばん 鍵:かぎ 奇跡:きせき 夢:ゆめ 床:ゆか 遺物:いぶつ 義理の弟:ぎりのおとうと 皇帝軍:こうていぐん")
people(""" guy:{n:'ギー',y:'Guy',k:'ボエモンの腹ちがいの弟。皇帝に仕えていた',t:'父ロベールの死後、昔の敵アレクシオスに仕え、信頼されていた。フィロメリウムで、兄を助けに行くよう皇帝にうったえ、引き返すと決まると、なげき悲しんだと伝えられる。',ch:12,col:NRC},
 petrus:{n:'ペトルス・バルトロメオ',y:'Pierre Barthélemy',k:'南フランスから来た、まずしい巡礼',t:'聖アンデレが夢にあらわれ、キリストにささった槍が教会の床下にある、と告げたと語った。のちに、疑う人たちに身のあかしを立てようとして、火の中を歩き、その傷がもとで死んだ。',ch:12,col:GD}""".replace('NRC',"'#e0584a'"))
chart(""" {h:900,nodes:{kerboga:[180,60],boemon:[180,300],pierre:[60,180],guy:[300,470],alexios:[180,640],etienne:[60,470],petrus:[60,820],raymond:[180,820],ademar:[300,820]},rels:[
  {a:'kerboga',b:'boemon',l:'町をかこむ',m:.55,ev:'kako12',t:'十字軍がかこんでいた町を、こんどはケルボガがかこんだ。'},
  {a:'pierre',b:'kerboga',l:'使いに行く',m:.45,ev:'tukai12',t:'隠者ピエールが使いにえらばれたが、話はまとまらなかった。'},
  {a:'etienne',b:'alexios',l:'「もうだめです」',m:.45,ev:'fil12',t:'エティエンヌは、十字軍が全滅すると信じこんでいた。'},
  {a:'guy',b:'alexios',l:'助けをたのむ',m:.45,ev:'fil12',t:'ギーは、兄を助けに行ってほしいと、皇帝にうったえた。'},
  {a:'boemon',b:'guy',l:'兄と弟',m:.5,ev:'fil12',t:'母はちがうが、同じロベール・ギスカールの息子である。'},
  {a:'petrus',b:'raymond',l:'槍の話を信じる',m:.5,ev:'yari',t:'レーモンは、さいごまで槍を大切にした。'},
  {a:'ademar',b:'raymond',l:'うたがう',m:.5,ev:'yari',t:'アデマールは、都の教会で「聖なる槍」を見ていたので、うたがったという。'}]}""")
events(""" {id:'kako12',ch:12,y:'1098年 6月4日〜7日',n:'かこまれた十字軍',img:'kako',t:'町を取った次の日には、ケルボガの先頭の兵があらわれ、数日で町はかこまれた。山の上の城は、まだ敵のもの。外と内から攻められることになった。8か月もかこんだあとの町には、食べ物がほとんどなかった。'},
 {id:'nawa12',ch:12,y:'1098年 6月',n:'縄で下りる人びと',img:'kako:nawa',t:'夜になると、城壁から縄で下りて、海のほうへにげる人が続いた。のこった人びとは、「こっそり綱わたりをした者たち」とよんで、ばかにした。ボエモンの義理の弟も、その中にいた。'},
 {id:'kagi12',ch:12,y:'1098年 6月',n:'誓いと、しめられた門',img:'kako:mon',t:'諸侯は、死ぬまでこの戦いからはなれないと誓い合った。司教アデマールは、兵がにげないように、町の門に鍵をかけさせたという。'},
 {id:'fil12',ch:12,y:'1098年 6月の中ごろ',n:'引き返した皇帝',img:'kako:phil',t:'アレクシオスは軍をひきいて、アンティオキアへ向かっていた。だがフィロメリウムで、エティエンヌから「十字軍は全滅したも同じだ」と聞き、べつのトルコ系の軍が来るという知らせもあって、引き返した。この決定が、「皇帝は誓いをやぶった」とボエモンが言うもとになる。'},
 {id:'moe12',ch:12,y:'1098年 6月',n:'火をつけたボエモン',img:'kako:moe',t:'つかれきった兵が家にかくれて出てこないので、ボエモンは、その家なみに火をつけさせた。風で火は広がり、たくさんの家や教会が焼けてしまったという。'},
 {id:'yari',ch:12,y:'1098年 6月14日',n:'聖なる槍',img:'kako:kyo',t:'ペトルスの話を聞いて、13人が聖ペテロ教会の床を、朝から夕方までほった。ペトルスが、さいごに自分で穴に入り、槍の先を見つけたと語った。信じて泣いた人も、うたがった人もいた。戦いまでは、まだ2週間あった。'},
 {id:'tukai12',ch:12,y:'1098年 6月27日',n:'ケルボガへの使い',img:'kako:ker',t:'隠者ピエールと、言葉のわかる騎士が、ケルボガの陣へ行った。戦いをさける話し合いだったとみられるが、くわしい中身はわからない。敵のようすをさぐる目的もあったのかもしれない。'}""")
story(r"""const CH12=[
 {bg:'kako',tag:['1098年 6月7日ごろ','アンティオキアの城壁の上'],ev:'kako12',t:'きのうまで、十字軍の天幕がならんでいた野に、こんどは、ケルボガの大軍の天幕がならんだ。見わたすかぎり、はしが見えない。'},
 {bg:'kako',sp:'tancred',right:1,t:'ついこのあいだまで、おれたちが、あそこから、ここを見上げていたのに……。'},
 {bg:'kako:hara',tag:['1098年 6月','アンティオキアの町'],sp:'junrei',t:'町に入れば、食べ物があると思っていました。……でも、8か月もかこまれていた町です。何も、のこっているはずがないんですよね。'},
 {bg:'kako:hara',t:'馬の皮をにて食べ、木の葉やあざみの草をゆでた。生きのこっていた町の人びとも、いっしょに飢えていった。'},
 {bg:'kako:nawa',tag:['1098年 6月 夜','アンティオキアの城壁の外'],ev:'nawa12',t:'夜になると、城壁から縄をたらして、兵がにげだした。手のひらの皮がむけても、だまって下りていく。'},
 {bg:'kako',tag:['1098年 6月','城壁の上'],sp:'tancred',right:1,t:'けさ、また30人へっていました。……おじ上の、義理の弟も、です。'},
 {bg:'kako',sp:'boemon_j',t:'……そうか。みんな、「つぎは、大将たちがにげる番だ」と思っているのだな。だから、先ににげる。'},
 {work:'nigeru12'},
 {bg:'kako:mon',tag:['1098年 6月','アンティオキアの門の前'],ev:'kagi12',sp:'ademar',t:'鍵は、わたしがあずかります。……これは、だれかを閉じこめる鍵ではありません。みなで、いっしょにいるための鍵です。'},
 {bg:'map:fil',tag:['1098年 6月','小アジア'],pp:['guy'],t:'そのころ、遠くはなれた小アジアを、もう一つの大軍が進んでいた。誓いを守るため、皇帝アレクシオスが、みずから助けに向かっていたのである。'},
 {bg:'kako:phil',tag:['1098年 6月','フィロメリウム 皇帝の陣'],sp:'etienne',t:'陛下、もうおそいのです。わたしは、山の上から見ました。野をうめつくす敵を。……みんな、もう、生きてはいないでしょう。'},
 {bg:'kako:phil',sp:'guy',right:1,t:'うそだ！ 兄は……ボエモンは、そんなにかんたんに死ぬ男ではありません。陛下、どうか、いそいでください！'},
 {bg:'kako:phil',ev:'fil12',sp:'alexios',t:'……東から、べつの敵の軍も近づいている。いま、わたしがこの軍を失えば、都まで、国を守る者がいなくなる。……引き返す。'},
 {bg:'kako:phil',t:'皇帝は、自分の国の人びとを守ることをえらんだ。だが、アンティオキアの人びとから見れば、それは、約束をすてたことだった。'},
 {bg:'kako:moe',tag:['1098年 6月 夜','アンティオキアの町'],ev:'moe12',sp:'boemon_j',t:'見はりに出ろと言っているのに、だれも家から出てこない。……火をつけろ。いやでも、とび出してくる。'},
 {bg:'kako:moe',t:'兵はとび出してきた。けれども、風にあおられた火は、夜どおし燃え広がり、たくさんの家と教会が灰になった。'},
 {bg:'kako:kyo',tag:['1098年 6月14日','聖ペテロ教会'],pp:['petrus'],ev:'yari',sp:'petrus',t:'夢で、聖アンデレさまが教えてくださったのです。この床の下に、キリストの体をさした槍が、うまっていると……。あ、ありました！ ここに！'},
 {bg:'kako:kyo',sp:'raymond',right:1,t:'おお……神は、わしらを、お見すてではなかった！'},
 {bg:'kako:kyo',sp:'ademar',t:'（……聖なる槍なら、わたしは、コンスタンティノープルの教会で見た。だが、いま、この人たちの涙を止めることが、できるだろうか。）'},
 {bg:'kako:hara',tag:['1098年 6月','アンティオキアの町'],t:'うわさは、その日のうちに町じゅうに広まった。本物だと信じる者も、うたがう者もいた。ただ、うつむいていた人びとが、また空を見上げるようになった。'},
 {bg:'kako:ker',tag:['1098年 6月27日','ケルボガの天幕'],ev:'tukai12',sp:'pierre',t:'こ、この町は、むかしから、キリスト教徒の町です。どうか、おひきとりください。……さもなければ、えらばれた者どうしで、決着をつけましょう。'},
 {bg:'kako:ker',sp:'kerboga',right:1,t:'かこまれて、草を食べている者が、わたしに「帰れ」と言うのか。帰って伝えよ。生きのびたければ、武器をすてて出てこい、とな。'},
 {bg:'mizube',tag:['1098年 6月27日 夜','諸侯の会議'],sp:'ademar',t:'食べ物は、もうありません。待っていれば、みな飢えて死にます。……ボエモンどの。全軍のさしずを、あなたにまかせます。'},
 {bg:'mizube',sp:'boemon_j',t:'のこった馬は、200頭ほど。ほとんどの騎士が、歩いて戦うことになる。……それでも、行こう。あすの朝、門を開く。こんどは、わたしたちのほうからだ。'}
];""")
works(r"""/* 第12章の作業：にげる兵を、どう止める？ */
WORKS.nigeru12=async function(){
 const W=$('#wk');W.classList.add('on');const D=t=>`<div class="wkday">アンティオキアの町${t?'　'+t:''}</div>`,H=(x,y,c,s=1)=>`<g transform="translate(${x} ${y}) scale(${s})"><path d="M-7 14 q0 -14 7 -14 q7 0 7 14z" fill="${c}"/><circle cy="-5" r="4.6" fill="#e8c09a"/></g>`,TE=(x,y)=>`<path d="M${x} ${y} v-15" stroke="#e8c09a" stroke-width="3.4"/>`;
 await wkAsk(D(),'にげる兵を、どう止める？','兵たちは、飢えと敵だけでなく、「自分たちだけが、置いていかれる」ことをおそれている。',[
  {k:'odosu',n:'にげた者をつかまえて、みんなの前で罰する',svg:NO2D(H(30,40,'#b03028',1.2)+'<path d="M44 30 L62 18 M58 14 l8 3 l-5 7z" stroke="#d4d9e0" stroke-width="2.6" fill="#d4d9e0"/>'+H(74,48,'#8a7a6a')+'<path d="M66 60 h16" stroke="#3a2a1a" stroke-width="2"/>')},
  {k:'uso',n:'「あした、食べ物がとどく」と言って元気づける',svg:NO2D(H(24,42,'#b03028',1.2)+'<path d="M38 10 h40 v20 h-24 l-7 8 v-8 h-9z" fill="#fff"/><ellipse cx="58" cy="20" rx="12" ry="6" fill="#d8a860"/>'+H(76,52,'#8a7a6a')+H(90,54,'#6a7a8a'))},
  {k:'ok',n:'諸侯が、みんなの前で「ここにのこる」と誓い、門に鍵をかける',svg:NO2D(H(16,42,'#b03028')+TE(24,42)+H(34,42,'#7a2030')+TE(42,42)+H(52,42,'#c8a03a')+TE(60,42)+'<path d="M72 60 V28 q12 -14 24 0 v32z" fill="#6a4428"/><path d="M79 42 h10 v10 h-10z M81 42 v-4 q3 -5 6 0 v4" fill="#e8c04a" stroke="#8a6a20" stroke-width="1.6"/>')}],
  {odosu:'罰をこわがって、もっとじょうずに、にげるようになるだけだ。それに、いま兵をへらしてどうする。',uso:'あしたになれば、うそだとわかる。そのとき、だれも、大将の言葉を信じなくなる。'});
 await wkOk(D(),'これだ！','まず、いちばん上の者が、にげないと約束する。レーモンも、ゴドフロワも、タンクレードも、一人ずつ手をあげて誓った。それから、門をとじる。大将も、兵も、もう同じ船の上だ。','門をしめる');
 show('kako','mon');const A=SC.kako.api;A.reset();
 const PL=['とびら','かんぬき','鍵'];for(let i=0;i<3;i++){let ok=false;while(!ok){ok=await wkGauge(D(PL[i]),['重いとびらを、二人がかりでおす。印が緑の所に来たら、力を合わせよう。','太い丸太のかんぬきを、落としこむ。','さいごに、大きな錠前。鍵は、司教アデマールがあずかる。'][i],2.2+i*.4,'しめろ！',[['ギギギギ……','ドスンッ','ガチャン！'][i],'力が入らない…']);await A.sime(i,ok);
   if(!ok){wkSet(`${D(PL[i])}<p class="ng">おなかがすいて、力が出ない。もう一度。</p>`);await wait(800);}else await wait(300);}}
 wkSet(`${D()}<b class="t">門がしまった！</b><p>それでも縄で下りる者は、少しはいた。だが、多くの兵が、城壁の持ち場にもどっていった。</p><button class="wkgo" data-v="1">つぎへ</button>`);await wkWait('button');W.classList.remove('on');
};""")
chapter("next:'つぎの章：かこまれた町","{short:'第12章',sub:'第12章',name:'かこまれた町',year:'1098年 6月',from:'map:ker',pre:CH12,battle:null,\n  did:'十字軍は、取ったばかりの町でケルボガの大軍にかこまれた。飢えの中で門をとじ、さいごに、打って出ることを決めた。',\n  learn:'皇帝アレクシオスは、まちがった知らせをもとに引き返した。エティエンヌも、うそをついたのではなく、ほんとうにそう思っていた。遠くのできごとを、すぐにたしかめる方法がなかった時代、一つの思いこみが、国と国の関係まで変えてしまったのである。',\n  next:'つぎの章：アンティオキアの戦い（準備中）'}")
lib.save()
