# 第3章「あとつぎになれない長男」（戦いなし。作業：兵をどう集める？）
import sys;sys.path.insert(0,'chapters')
import lib;from lib import *
rep(" if(o.cp){bx(g,.2,.3,.018,o.cp"," if(o.ju){bx(g,.022,.085,.01,'#c8241e',.05,.365,-.076);bx(g,.07,.022,.01,'#c8241e',.05,.375,-.077);if(!o.cp){bx(g,.03,.13,.01,'#c8241e',0,.36,.076);bx(g,.1,.03,.01,'#c8241e',0,.375,.077);}}/* 十字のしるし */\n if(o.cp){bx(g,.2,.3,.018,o.cp")
kn(""" boj:{c:'#b03028',hl:'bare',hr:'#dcb46c',hs:'bowl',ey:'#3a6a9a',w:'bare',sk:'#f0ccaa',ju:1},                                 /* 十字をつけたボエモン */
 rgb:{c:'#c8963a',m:'#9aa0a6',hl:'bare',hr:'#4a3020',hs:'bob',w:'bare',cp:'#2f5a9a',sk:'#e8c09a'},                             /* 弟ロジェール・ボルサ */
 tan:{c:'#3a7a5a',hl:'bare',hr:'#7a4a26',hs:'bowl',w:'bare',cp:'#2a5a44',sk:'#ecc6a0'},tanj:{c:'#3a7a5a',hl:'bare',hr:'#7a4a26',hs:'bowl',w:'bare',sk:'#ecc6a0',ju:1}, /* タンクレード */
 pk:{c:'#8a7a5a',w:'lanceup',sh:'kite',sc:'#e8dcc0',s2:'#c8241e',sp:'c',ju:1},ps:{c:'#7a5a4a',w:'spear',ju:1},pb:{c:'#5a6a7a',hl:'bare',hr:'#8a5a30',hs:'bowl',w:'bare',be:1,ju:1} /* 十字軍の騎士・兵 */""")
nb("ert:{c:'#6a5238',f:'#5a4630',hr:'#8a8478',hat:'none',hs:'bob',be:2}")
scene(r"""/* クレルモン。base=野外でよびかける教皇 pet=隠者ピエールと民衆の列 rain=人のいなくなった町（夕方） */
function scCler(){seed=931;const g=new THREE.Group();const sD=sky('#7a98b8','#e8e0cc','#8a8c70'),sE=sky('#3a3a58','#c08868','#4a4038');g.add(sD,sE);const sun=dayL(g,{sc:'#fff0d8'});flatGround(g,'#8c8a5c');g.add(ground('#8c8a5c',90,.14,40));for(let i=0;i<8;i++)g.add(place(mountain(rr(6,9),rr(3,5),false,'#8a9484'),-26+i*7,-.2,rr(-52,-42)));
 const P=PH(g,['base','pet','rain']);const W=[],K=[];const p=(k,...a)=>{const q=put(P[k],...a);W.push(q);return q;};
 {const q=P.base;q.add(place(kyokai(1),3.4,0,-10.5,-.25,1.7));for(let i=0;i<7;i++)q.add(place(ie(i%3),-7+i*1.5,0,-9.5-(i%2),rr(-.2,.2),1.5));bx(q,2.5,.62,1.5,'#8a6640',0,.31,-2.9);for(let i=0;i<6;i++)bx(q,.05,.62,.02,'#5a3e26',-1.1+i*.44,.31,-2.14);bx(q,.5,.2,.4,'#7a5836',1.5,.1,-2.5);
  p('base','pa',0,-2.6,Math.PI,1.52,.62);p('base','bi',-.72,-3.0,Math.PI-.2,1.44,.62);p('base','bi',.75,-3.05,Math.PI+.2,1.44,.62);q.add(place(hata('po'),1.25,.6,-3.2,0,1.8));const ks=['n1','h2','p2','w1','ns','h4','n3','p1','h1','n2','h3','w2','nk3','d1'];for(let i=0;i<26;i++){const r=Math.floor(i/7);p('base',ks[i%14],-2.0+(i%7)*.66+(r%2)*.3,-.55+r*.72,rr(-.25,.25),1.4);}}
 {const q=P.pet;const h=horse('grey');place(h,-.05,0,.35,Math.PI-.45,1.05);q.add(h);const e=soldier('ert:ride');place(e,-.05,.4,.37,Math.PI-.45,1.4);q.add(e);const ks=['h2','w1','h4','p2','w2','h1','ro','h3','w3','h2'];for(let i=0;i<20;i++){const z=-.8-Math.floor(i/4)*1.0;const s=p('pet',ks[i%10],-1.35+(i%4)*.85+rr(-.2,.2),z,Math.PI-.3,1.4);}p('pet','bo',.95,.45,Math.PI-.4,1.05);p('pet','w1',1.3,.0,Math.PI-.3);const c=niguruma();place(c,1.9,0,-2.6,Math.PI-.35,1.2);q.add(c);for(let i=0;i<3;i++){const w=new THREE.Group();bx(w,.035,1.5,.035,'#7a5a38',0,.75,0);bx(w,.26,.035,.035,'#7a5a38',0,1.3,0);place(w,-1.0+i*.95,0,-1.3-i*.9,.2,1.15);q.add(w);}}
 {const q=P.rain;for(const x of [-1,1])for(let i=0;i<6;i++)q.add(place(mati((i+(x>0?2:0))%4),x*2.25,0,.6-i*1.7,-x*Math.PI/2,1.45));q.add(place(kyokai(1),.3,0,-12.5,0,1.6));const d=mesh(box(.5,.9,.05),M('#5a3a24'));d.position.set(-1.05,.04,-.9);d.rotation.set(-Math.PI/2,0,.5);q.add(d);for(const [x,z,c] of [[.45,-.4,'#c8b88a'],[.62,-.2,'#a89868'],[-.2,-2.0,'#8a5a3a']]){const b=mesh(box(.24,.05,.3),M(c),x,.03,z);b.rotation.y=rr(-.8,.8);q.add(b);}const b=mesh(cyl(.14,.11,.22,9),M('#8a6640'),.95,.12,-1.3);b.rotation.z=1.5;q.add(b);}
 const cams={base:[0,1.05,-2.2,-.5,1.6,6.6],pet:[0,.95,-1.0,-.5,1.1,6.1],rain:[0,.95,-2.6,.2,.9,7.0]};return scRet({g,fog:['#dcd8c4',16,70],cams,on(v){const k=P[v]?v:'base';for(const q in P)vis(P[q],q===k);const e=k==='rain';vis(sE,e);vis(sD,!e);sun.intensity=e?.35:.85;sun.color.set(e?'#ff9a70':'#fff0d8');const f=e?'#7a6058':'#dcd8c4';this.fog=[f,e?9:16,e?36:70];if(scene.fog&&cur===this)scene.fog.color.set(f);},update(t){step(W,t,cur&&P.pet.visible?5:2,.01);}});}
/* アマルフィ。base=弟とならんで町をかこむ retsu=十字をつけた人びとの列 manto=マントと布（作業） ato=十字をつけた騎士たち nokori=のこされた弟 */
function scAmal(){seed=941;const g=new THREE.Group();g.add(sky('#4f9ae0','#f4ecd4','#b8b090'));dayL(g);flatGround(g,'#b0a070');g.add(ground('#b0a070',90,.12,40));const sea=water(60,60,'#3a84b8');sea.position.set(-34.5,.03,-30);g.add(sea);
 for(let i=0;i<6;i++)hillAt(g,3+i*3.0,-17-i*1.5,5.5,6+i*1.2,i%2?'#8a9068':'#969a74',.8);hillAt(g,-1.5,-20,5,4.2,'#8e9470',.7);for(let i=0;i<16;i++)g.add(place(ishi(i%4),-3.6+(i%6)*1.15,.15+Math.floor(i/6)*.95,-11.5-Math.floor(i/6)*1.5,rr(-.15,.15),1.25));for(let i=0;i<5;i++)g.add(place(jouB(2,1.4),-4+i*2,0,-10));for(let i=0;i<4;i++)g.add(place(touB(2.0,.9),-5+i*3,0,-9.9));g.add(place(dokyo(),1.3,1.5,-14.6,0,1.2));for(let i=0;i<10;i++)g.add(place(zoki(rr(1.1,1.8)),rr(3.6,10),0,rr(-9,-1)));for(const [x,z,s] of [[-7,-9,0],[-9.5,-13,1]])g.add(place(norF(s,0),x,0,z,.6,1.3));
 const P=PH(g,['base','retsu','manto','ato','nokori']);const W=[],R=[];const p=(k,...a)=>{const q=put(P[k],...a);W.push(q);return q;};const tn=(k,x,z,c,s=1.5)=>P[k].add(place(tento('#d8ccb0',c),x,0,z,-x*.12,s));
 tn('base',-2.1,-3.0,'#2f5a9a');tn('base',2.1,-3.3,'#b03028');p('base','boh0',.48,.8,HR+.5,1.62);p('base','rgb',-.48,.8,HL-.5,1.46);p('base','n1',-1.4,-.3,HL-.4);p('base','nk2',1.45,-.3,HR+.4);P.base.add(place(hata('ro'),-1.0,0,-1.2,.1,1.8),place(hata('bo'),1.0,0,-1.2,.1,1.8));
 for(let i=0;i<16;i++){const s=p('retsu',['ps','pb','ns','h2','ps','p2','pb','w1'][i%8],-1.7+(i%4)*.62,-1.2-Math.floor(i/4)*1.0,Math.PI-.25,1.4);}for(const [k,c,x,z] of [['pk','bay',-1.5,.1],['pk','black',-.55,-.1]]){const r=rider(k,c);place(r,x,0,z,Math.PI-.25,1.4);r.userData.b=rnd()*6;P.retsu.add(r);R.push(r);}for(let i=0;i<2;i++){const w=new THREE.Group();bx(w,.035,1.5,.035,'#7a5a38',0,.75,0);bx(w,.26,.035,.035,'#7a5a38',0,1.3,0);place(w,-1.3+i*1.3,0,-1.9-i*1.4,0,1.2);P.retsu.add(w);}p('retsu','boh0',.62,.85,HL+.35,1.62);p('retsu','tan',1.3,.35,HL+.3,1.5);
 tn('manto',-1.9,-3.2,'#b03028',1.7);const tb=new THREE.Group();bx(tb,1.5,.07,.75,'#8a6640',0,.6,0);for(const [a,b] of [[-.68,-.3],[.68,-.3],[-.68,.3],[.68,.3]])bx(tb,.07,.6,.07,'#6a4628',a,.3,b);const cl=[];for(let i=0;i<4;i++){const c=mesh(box(.3,.02,.56),M(i%2?'#a81e24':'#b8242a'),-.46+i*.305,.648,0);tb.add(c);cl.push(c);}const tr2=mesh(box(1.24,.024,.04),M('#f0c84a'),0,.65,.27);tb.add(tr2);const xs=[];for(let i=0;i<9;i++){const q=new THREE.Group();bx(q,.045,.018,.18,'#c8241e',0,0,0);bx(q,.15,.018,.045,'#c8241e',0,0,-.02);q.position.set(-.55+(i%5)*.27,.66+(i>4?.012:0),i>4?.14:-.12);q.rotation.y=rr(-.2,.2);tb.add(q);xs.push(q);}place(tb,0,0,-.1,0,1.2);P.manto.add(tb);const mb=p('manto','boh0',-.1,-.75,Math.PI,1.62);p('manto','tan',.85,-.55,Math.PI+.5,1.5);p('manto','nk3',-1.15,-.55,Math.PI-.5);p('manto','n1',1.55,.3,HR+.4);p('manto','ns',-1.7,.3,HL-.4);
 p('ato','boj',-.1,.75,Math.PI-.25,1.62);p('ato','tanj',.75,.35,Math.PI+.3,1.5);const at=['pk','ps','pb','ps','pb','pk','ps','pb'];for(let i=0;i<14;i++)p('ato',at[i%8]==='pk'?'ps':at[i%8],-1.9+(i%6)*.75,-.9-Math.floor(i/6)*.9,Math.PI+rr(-.25,.25),1.42);P.ato.add(place(hata('bo'),-.95,0,-.4,.1,1.9));
 tn('nokori',-1.8,-2.8,'#2f5a9a',1.7);tn('nokori',1.9,-4.0,'#a89a7a',1.4);p('nokori','rgb',0,.75,Math.PI-.2,1.48);p('nokori','n1',1.1,-.5,HR+.5);P.nokori.add(place(hata('ro'),-.75,0,-.8,.1,1.8));const kg=kagari(.7);place(kg,.7,0,-1.6);P.nokori.add(kg);
 const S={n:0};const api={reset(){S.n=0;cl.forEach(c=>c.visible=true);tr2.visible=true;xs.forEach(x=>x.visible=false);},async cut(i,ok){if(!ok){await tween(.35,k=>{tb.rotation.z=Math.sin(k*20)*.01;});tb.rotation.z=0;return;}tr2.visible=i<1;cl[3-i].visible=false;if(i===2)cl[0].visible=false;for(let j=i*3;j<i*3+3;j++){const x=xs[j];x.visible=true;const y=x.position.y;await tween(.18,k=>{x.position.y=y+.25*(1-k);});x.position.y=y;}}};
 const cams={base:[0,.95,-.6,-.35,.85,5.9],retsu:[0,.95,-.8,.4,.95,6.2],manto:[0,.8,-.3,.2,2.0,5.0],ato:[0,.95,-.6,-.35,.9,5.9],nokori:[0,.95,-.6,.3,.85,5.8]};return scRet({g,api,fog:['#ece6d0',18,75],cams,on(v){const k=P[v]?v:'base';for(const q in P)vis(P[q],q===k);if(k==='manto')api.reset();},update(t){step(W,t,2,.008);R.forEach(r=>gallop(r.userData.h,t*3+r.userData.b,.25));kg.userData.f.scale.y=1+.2*Math.sin(t*11);}});}""","cler:scCler,amal:scAmal")
# 浜：父の死
rep("const B=[],P=PH(g,['base','hero']);","const B=[],P=PH(g,['base','hero','otou','tatsu']);")
rep(" const cams={base:[0,1.0,-.9,-.4,1.0,6.1],hero:"," for(const [x,z,r,i] of [[-2.4,-5.0,2.8,1],[2.0,-5.6,3.4,2],[-.2,-9,3.1,1]])add('otou',x,z,r,1.5,i,0);P.otou.add(place(tento('#c8bca0','#2f5a9a'),-1.5,0,-2.0,.2,1.9));{const h=hata('ro');place(h,-.35,0,-1.5,.1,1.7);P.otou.add(h);}W.push(put(P.otou,'sikd',.15,.45,Math.PI-.3,1.46),put(P.otou,'rgb',.95,.3,Math.PI+.35,1.46),put(P.otou,'n1',-1.25,.1,HL-.9),put(P.otou,'p2',1.6,-.8,HR+.9));\n for(const [x,z,r,i] of [[-2.3,-4.8,2.7,0],[2.3,-5.2,3.5,1],[.2,-9.0,3.1,2],[-5,-10,2.9,0]])add('tatsu',x,z,r,1.5,i,1);W.push(put(P.tatsu,'boj',-.42,.75,HL-.6,1.62),put(P.tatsu,'tanj',.45,.75,HR+.6,1.5),put(P.tatsu,'pb',-1.45,-.3,HL-.6),put(P.tatsu,'ps',1.4,-.4,HR+.6),put(P.tatsu,'ps',.2,-1.5,Math.PI));P.tatsu.add(place(hata('bo'),-.95,0,-.8,.1,1.8));\n const cams={otou:[0,.95,-.8,.35,.95,5.9],tatsu:[0,.95,-.7,-.35,.9,5.9],base:[0,1.0,-.9,-.4,1.0,6.1],hero:")
rep("on(v){const h=v==='hero';vis(P.base,!h);vis(P.hero,h);","on(v){const h=v==='hero'||v==='otou';{const k=P[v]?v:'base';for(const q in P)vis(P[q],q===k);}")
# やかた：兄と弟
rep("const P=PH(g,['base','ko','tan','kou']);","const P=PH(g,['base','ko','tan','kou','ani']);put(P.ani,'boh0',-.5,.85,HL-.55,1.62);put(P.ani,'rgb',.5,.75,HR+.55,1.46);put(P.ani,'sikd',1.05,-.2,HR+.7,1.46);put(P.ani,'n3',-1.45,-.3,HL-.5);put(P.ani,'n1',.1,-1.5,Math.PI);")
rep("kou:[0,.95,-.6,.35,.85,5.7]};","kou:[0,.95,-.6,.35,.85,5.7],ani:[0,.95,-.5,-.3,.8,5.6]};")
mapv(R=""" R.kef=grp(route([[18.6,40.1],[19.2,39.8],[19.8,39.4],[20.3,38.6]],red,.09));R.kef.add(hring(20.55,38.2,'#ffd25a',1.0));R.kef.children[1].userData.at=1;
 R.tar=grp(flagM(17.2,40.2,'bo',1.7),flagM(15.0,40.45,'ro',1.7));R.tar.add(hring(17.24,40.47,'#ffd25a',.9));
 R.piac=grp(route([[28.6,41.0],[24.0,41.0],[20.0,41.6],[17.0,43.2],[13.0,44.6],[10.0,45.05]],pur(),.15));R.piac.add(hring(9.7,45.05,'#ffd25a',1.8));R.piac.children[1].userData.at=1;
 R.cler=grp(pinM(12.5,41.9,'#f4f0e6'));R.cler.add(hring(3.09,45.78,'#ffd25a',1.8));
 R.jeru=grp(route([[4.0,46.2],[9.5,48.0],[16.5,47.8],[20.5,44.7],[25.0,42.2],[28.6,41.1]],ym,.17),route([[29.2,40.6],[32.0,38.6],[35.0,37.0],[36.2,35.8],[35.6,33.6],[35.3,32.0]],ym,.17));R.jeru.add(hring(35.23,31.78,'#ffd25a',2.0));R.jeru.children[2].userData.at=2;
 R.min=grp(route([[6.9,50.9],[8.3,49.6],[12.2,48.8],[16.6,47.9],[19.2,46.8],[20.6,44.8],[23.4,42.7],[26.6,41.7],[28.7,41.1]],ym,.17),route([[29.1,40.95],[29.4,40.7]],ym,.12));R.min.add(hring(29.45,40.6,'#6af0d8',1.4));R.min.children[2].userData.at=2;
 R.ama=grp(route([[16.9,40.6],[15.9,40.7],[14.9,40.66]],red,.08));R.ama.add(hring(14.6,40.63,'#ffd25a',.8));""",
labels="L('ケファロニア島',20.3,37.75,'big',.3,'kef'),L('イタリア',17.6,40.6,'pv',.3,'kef'),L('ビザンツ帝国',20.9,40.2,'hl',.4,'kef'),L('ターラント',17.0,40.95,'big',.3,'tar|ama'),L('弟の公国',14.9,41.35,'hl',.4,'tar'),L('コンスタンティノープル',26.8,41.9,'hl',.5,'piac'),L('ピアチェンツァ',10.4,45.7,'big',.5,'piac'),L('クレルモン',3.3,46.5,'big',.5,'cler'),L('ローマ',12.4,42.6,'hl',.4,'cler'),L('エルサレム',34.6,30.9,'big',.5,'jeru'),L('コンスタンティノープル',28.2,42.0,'hl',.5,'jeru|min'),L('クレルモン',4.6,45.2,'',.4,'jeru'),L('ライン川',7.6,48.3,'pv',.4,'min'),L('小アジア',31.6,39.6,'hl',.5,'min'),L('アマルフィ',14.3,40.25,'big',.3,'ama')",
cam="kef:cm(19.6,38.9,14,6.5),tar:cm(16.2,40.2,15,6.5),piac:cm(19,42.6,50,20),cler:cm(5.4,44.4,34,14),jeru:cm(20,40,62,24),min:cm(18,42.6,50,20),ama:cm(15.7,40.3,15,6.5)",
pan="piac:[cm(26.2,41.0,30,12),cm(12.6,44.0,30,12)],jeru:[cm(8.5,46.0,40,16),cm(31.8,36.4,44,18)],min:[cm(10.0,46.2,32,13),cm(27.2,41.0,30,12)]",
tex="kef:'aft',tar:'aft',piac:'aft',cler:'nor',jeru:'aft',min:'aft',ama:'aft'")
por(r""" borsa:svgP(kamiU('#4a3020','bob')+kao('#e8c09a',22,29)+humei('#c8963a','#f0e6d0')+kamiS('#4a3020','bob')+mayu(0,2.6,'#3a2416')+me(76,1.05)+hana()+kuti(1)+`<path d="M92 142 q10 -8 20 0 q8 20 -10 22 q-18 -2 -10 -22z" fill="#8a5a30" stroke="#5a3a1e" stroke-width="1.6"/><path d="M92 142 h20" stroke="#e8c04a" stroke-width="3"/>`),
 tancred:svgP(kao('#ecc6a0',23.5,29)+kusS('#3a7a5a','#2a5a44')+kamiS('#7a4a26','bowl')+mayu(3,3,'#5a3418')+me2('#5a7a4a',75,1.15)+hana()+kuti(3)),
 boemon_j:svgP(kao('#f2cdaa',23,31)+kusS('#b03028')+`<path d="M84 128 h7 v10 h9 v7 h-9 v16 h-7 v-16 h-9 v-7 h9z" fill="#c8241e" stroke="#7a1410" stroke-width="1"/>`+kamiS('#dcb46c','bowl')+mayu(2,3,'#a8803e')+me2('#3a78b8',75,1.05)+hana()+kuti(1)),
 urban:svgP(kao('#e8c09c',24,31)+`<path d="M12 170 C18 130 44 114 70 112 C96 114 122 130 128 170Z" fill="#f4efe2"/><path d="M52 114 L62 170 M88 114 L78 170" stroke="#c8302a" stroke-width="9"/>`+mayu(2,3,'#6a5a4a')+me(75,1)+hana()+siwa+kuti(-1)+hige('#8a7a68',2)+`<path d="M46 58 C46 36 60 14 70 6 C80 14 94 36 94 58Z" fill="#f8f4ea"/><path d="M45 52 Q70 44 95 52 V61 Q70 53 45 61Z" fill="#e8c04a"/>`),
 pierre:svgP(kamiU('#8a8478','bob')+kao('#d8ac84',22,31)+humei('#6a5238','#5a4630')+kamiS('#8a8478','bob')+mayu(3,3,'#6a645a')+me(75,1.15)+hana()+siwa+kuti(-1)+hige('#8a8478',3)),
 junrei:svgP(kao('#e2b48c',23,30)+kusS('#8a7a5a')+`<path d="M84 128 h7 v10 h9 v7 h-9 v16 h-7 v-16 h-9 v-7 h9z" fill="#c8241e"/>`+mayu(1,3,'#6a4424')+me(76,1.1)+kuti(3)+kabuN())""",
"borsa:'ロジェール',tancred:'タンクレード',boemon_j:'ボエモン',urban:'ウルバヌス2世',pierre:'ピエール',junrei:'十字をつけた騎士'")
yomi("聖地:せいち 巡礼:じゅんれい 罪:つみ 信仰:しんこう 宗教:しゅうきょう 演説:えんぜつ 民衆:みんしゅう 隠者:いんじゃ 十字軍:じゅうじぐん 財布:さいふ 甥:おい 司教:しきょう 犠牲:ぎせい 熱病:ねつびょう 夕方:ゆうがた 会議:かいぎ")
people(""" borsa:{n:'ロジェール・ボルサ',y:'Roger Borsa',k:'ボエモンの弟。父の公国をついだ',t:'シケルガイタの息子。「ボルサ」は財布という意味で、お金を何度も数えるくせがあったからだという。',ch:3,col:RD},
 tancred:{n:'タンクレード',y:'Tancred',k:'ボエモンのおい',t:'20歳くらいの若い騎士。ボエモンの姉か妹の息子とされる（いとこだったという説もある）。おじとともに東へ向かう。',ch:3,col:RD},
 urban:{n:'ウルバヌス2世',y:'Urbanus',k:'ローマ教皇',t:'フランスの貴族の生まれ。クレルモンの会議で、東のキリスト教徒を助け、エルサレムへ行くようによびかけた。',ch:3,col:GD},
 pierre:{n:'隠者ピエール',y:'Peter the Hermit',k:'民衆に東への旅をよびかけた人',t:'そまつな服で、ろばに乗って町や村を回った。騎士ではない、ふつうの人びとが大勢ついていった。',ch:3,col:GD},
 minshu:{n:'民衆十字軍',y:'みんしゅう じゅうじぐん',k:'騎士たちより先に出発した人びと',t:'農民や町の人、女の人や子どももいた。準備が足りず、小アジアでほとんどの人が命を落とした。',ch:3,grp:1}""")
rep("suley:mon_(","minshu:mon_(`<path d=\"M66 40 h9 v22 h20 v9 h-20 v46 h-9 v-46 h-20 v-9 h20z\" fill=\"#c8b088\"/><path d=\"M40 122 Q70 108 100 122\" stroke=\"#a89068\" stroke-width=\"5\" fill=\"none\"/>`,'#5a4a34','#c8b088'),\n suley:mon_(")
chart(""" {h:950,nodes:{robert:[180,65],sikel:[300,220],borsa:[300,440],boemon:[70,300],tancred:[60,520],alexios:[75,700],urban:[285,700],pierre:[75,860],minshu:[285,860]},rels:[
  {a:'robert',b:'boemon',l:'とつぜんの死',ev:'shi',t:'父は、もう一度ビザンツ帝国を攻めているときに、熱病でなくなった。'},
  {a:'sikel',b:'borsa',l:'あとつぎに',ev:'ani',t:'シケルガイタは、自分の息子があとをつげるように、家来たちに早くから約束させていた。'},
  {a:'boemon',b:'borsa',l:'兄弟の争い',ev:'ani',t:'ボエモンは兵をあげて、ターラントなどの町を手に入れた。それでも、公の位は弟のものだった。'},
  {a:'boemon',b:'tancred',l:'おじとおい',ev:'manto',t:'タンクレードは、ボエモンの軍にくわわり、いちばんの片うでになっていく。'},
  {a:'alexios',b:'urban',l:'兵を貸して',ev:'cler',t:'アレクシオスがほしかったのは、いっしょに戦ってくれる傭兵だった。何万人もの軍が来るとは、思っていなかったとされる。'},
  {a:'pierre',b:'minshu',l:'よびかける',ev:'min',t:'ピエールの話に心を動かされた人びとが、家や畑を売って旅に出た。'}]}""")
events(""" {id:'shi',ch:3,y:'1085年 7月17日',n:'ロベールの死',img:'hama:otou',t:'ロベール・ギスカールは、70歳くらいで、ふたたびビザンツ帝国へ攻めこんだ。ギリシアのケファロニア島で、熱病のためになくなった。'},
 {id:'ani',ch:3,y:'1085年〜1089年ごろ',n:'兄と弟の争い',img:'yakata:ani',t:'公国は弟のロジェールがついだ。ボエモンは兵をあげ、オーリア、オトラント、ターラントなどを手に入れた。のちに「ターラントのボエモン」とよばれる。'},
 {id:'cler',ch:3,y:'1095年 11月27日',n:'クレルモンのよびかけ',img:'cler',t:'教皇ウルバヌス2世が、東のキリスト教徒を助けに行くようよびかけた。演説の文は、何人もの人があとから書いたもので、内容が少しずつちがう。「十字軍」というよび名は、のちの時代についた。本人たちは、武器を持った巡礼だと考えていた。'},
 {id:'min',ch:3,y:'1096年',n:'民衆十字軍',img:'cler:pet',t:'騎士たちより先に、大勢のふつうの人びとが東へ向かった。小アジアへわたったあと、10月にセルジューク朝の軍とぶつかり、ほとんどの人が命を落とした。'},
 {id:'rhein',ch:3,y:'1096年 春〜夏',n:'ライン川の町のユダヤ教徒',img:'cler:rain',t:'シュパイアー、ヴォルムス、マインツ、ケルンなどの町で、東へ向かう人びとの一部が、ユダヤ教徒をおそった。教皇のよびかけにはない行いだった。守ろうとした司教もいたが、大勢の人が命を落とした。'},
 {id:'manto',ch:3,y:'1096年',n:'十字になったマント',img:'amal:ato',t:'『フランク人の事績』という本に出てくる話。ボエモンは、いま初めて聞いたように書かれているが、じっさいは、もっと前から東への旅のことを知っていただろうと考えられている。'}""")
story(r"""const CH3=[
 {bg:'map:kef',tag:['1085年 夏','ギリシアの島'],t:'ラリッサの戦いから2年。父ロベールは、70歳くらいになっても、あきらめていなかった。ふたたび船を集めて、ビザンツ帝国へ攻めこんだ。'},
 {bg:'hama:otou',tag:['1085年 7月17日','ケファロニア島'],ev:'shi',bgm:'senate',t:'しかし、陣に熱病が広まった。南イタリアに国をつくった「ずるがしこい男」は、島の浜べで、しずかに息を引き取った。'},
 {bg:'yakata:ani',tag:['1085年','南イタリア'],pp:['borsa'],ev:'ani',t:'公国をついだのは、長男のボエモンではなかった。シケルガイタの息子、弟のロジェールである。'},
 {bg:'yakata:ani',sp:'borsa',right:1,t:'兄上、これは父上も、家来たちも、とうにみとめていたことです。……それに、軍を動かすには、お金の計算もできませんとね。'},
 {bg:'yakata:ani',sp:'boemon',t:'父上のとなりで戦ってきたのは、わたしだ。……みとめられるものか！'},
 {bg:'map:tar',tag:['1085年〜1089年ごろ','南イタリアのかかと'],t:'ボエモンは兵をあげ、ターラントなど、海べの町を手に入れた。けれども、それは父の公国の、ほんの一部だった。'},
 {bg:'map:piac',tag:['1095年 3月','都から西へ'],t:'10年がすぎた。そのころ、コンスタンティノープルから、教皇のもとへ使いが送られた。'},
 {bg:'kyuden',tag:['1095年','コンスタンティノープル'],sp:'alexios',t:'小アジアを取りもどすには、兵が足りない。……西の国から、戦いなれた騎士を、少しばかり貸していただけまいか。'},
 {bg:'cler',tag:['1095年 11月27日','フランス　クレルモン'],pp:['urban'],ev:'cler',t:'教皇ウルバヌス2世は、クレルモンの町に、司教や騎士を集めた。人が多すぎて、よびかけは野外でおこなわれたと伝えられる。'},
 {bg:'cler',sp:'urban',t:'東のキリスト教徒が、助けをもとめている！ 仲間どうしで争うのは、もうやめよ。その力で、エルサレムへの道を開くのだ！'},
 {bg:'cler',t:'「神が、それをのぞんでおられる！」人びとは口ぐちにさけび、服に十字のしるしをつけた。この旅に出れば、罪がゆるされると信じたのである。'},
 {bg:'map:jeru',tag:['1095年〜','エルサレムへの道'],note:'聖地：その宗教で、とくに大切にされる場所',t:'エルサレムは、キリスト教だけの聖地ではない。ユダヤ教にも、イスラム教にも、大切な町である。'},
 {bg:'cler:pet',tag:['1096年 春','フランスとドイツ'],pp:['pierre','minshu'],ev:'min',t:'騎士たちが準備をしているあいだに、待ちきれない人びとが歩きだした。先頭には、ろばに乗った隠者ピエール。農民も、女の人も、子どももいた。'},
 {bg:'cler:rain',tag:['1096年 春','ライン川の町'],ev:'rhein',bgm:'senate',t:'その年、ライン川ぞいの町では、東へ向かう人びとの一部が、同じ町にくらすユダヤ教徒をおそい、大勢の命をうばった。守ろうとした司教もいたが、止められなかった。'},
 {bg:'map:min',tag:['1096年 秋','小アジアの入り口'],t:'ピエールについていった人びとは、海をわたったところで、セルジューク朝の軍にやぶれた。もどってきた人は、わずかだった。'},
 {bg:'map:ama',tag:['1096年 夏','アマルフィ'],t:'そのころ、ボエモンは、弟のロジェールの軍とともに、そむいた港町アマルフィをかこんでいた。'},
 {bg:'amal',tag:['1096年 夏','アマルフィをかこむ陣'],sp:'boemon',right:1,t:'（また、弟のための戦いか。……わたしはもう、40をこえた。このまま、だれかの手つだいで終わるのか。）'},
 {bg:'amal:retsu',tag:['1096年 夏','陣のそばの道'],pp:['tancred'],t:'ある日、見なれない人びとの列が、陣のそばを通った。だれもが、服に赤い十字をつけている。'},
 {bg:'amal:retsu',sp:'boemon',t:'おまえたちは、どこへ行く。何の武器を持っている。その十字は、何のしるしだ？'},
 {bg:'amal:retsu',sp:'junrei',right:1,t:'エルサレムへ！ フランスでは、大きな領主たちも、みんな行くのです。十字は、神さまとの約束のしるしです。'},
 {bg:'amal:retsu',sp:'tancred',t:'おじ上……。東ですよ。あのアレクシオスの国の、もっと先です。'},
 {bg:'amal:manto',sp:'boemon',t:'東へ行こう。……だが、ここにいる騎士の多くは、弟の家来だ。どうすれば、わたしについてきてくれるだろう。'},
 {work:'manto'},
 {bg:'amal:ato',tag:['1096年 夏','アマルフィをかこむ陣'],ev:'manto',sp:'boemon_j',t:'わたしは、この十字をつけて、エルサレムへ行く。……いっしょに来る者は、いるか！'},
 {bg:'amal:ato',t:'騎士たちは、われ先に手をのばした。アマルフィの陣から、兵がどんどんいなくなっていった。'},
 {bg:'amal:nokori',sp:'borsa',t:'わたしの軍が……。これでは、町を攻められないではないか。兄上、どこまで、わたしをこまらせるのです。'},
 {bg:'hama:tatsu',tag:['1096年 秋','南イタリアの港'],sp:'tancred',right:1,t:'15年前も、おじ上はここから海をわたったのですね。……こんども、皇帝と戦うのですか？'},
 {bg:'hama:tatsu',sp:'boemon_j',t:'いや。こんどは、味方だ。……むこうが、そう思ってくれればな。'},
 {bg:'hama:tatsu',t:'神を信じる心からか。それとも、自分の国がほしかったのか。ボエモンの本心は、いまもわからない。おそらく、その両方だったのだろう。'}
];""")
works(r"""/* 第3章の作業：兵を集める */
WORKS.manto=async function(){
 const A=SC.amal.api;A.reset();const W=$('#wk');W.classList.add('on');const D=t=>`<div class="wkday">アマルフィの陣${t?'　'+t:''}</div>`,H=(x,y,c,s=1)=>`<g transform="translate(${x} ${y}) scale(${s})"><path d="M-6 14 q0 -14 6 -14 q6 0 6 14z" fill="${c}"/><circle cy="-4" r="4" fill="#e8c09a"/><path d="M-4.4 -4 a4.4 4.6 0 0 1 8.8 0z" fill="#aab2ba"/></g>`,X=(x,y,s=1)=>`<path transform="translate(${x} ${y}) scale(${s})" d="M-1.6 -7 h3.2 v4 h4 v3.2 h-4 v8 h-3.2 v-8 h-4 v-3.2 h4z" fill="#c8241e"/>`;
 await wkAsk(D(),'騎士たちに、どうよびかける？','ボエモンには、大きな領地も、たくさんのお金もない。持っているのは、戦いでの名声と、着ている上等な赤いマントくらいだ。',[
  {k:'kane',n:'給料を2倍はらうと約束する',svg:NO2D(H(24,36,'#b03028',1.3)+[0,1,2,3,4].map(i=>`<circle cx="${48+(i%3)*7}" cy="${46-Math.floor(i/3)*5}" r="4.4" fill="#f0c84a" stroke="#a87820"/>`).join('')+H(80,38,'#5a6a7a'))},
  {k:'ok',n:'自分のマントを切って十字を作り、先につける',svg:NO2D('<path d="M14 22 h34 l4 34 h-42z" fill="#b8242a"/><path d="M14 22 h34" stroke="#f0c84a" stroke-width="3"/><path d="M42 58 L56 30 M50 58 L40 32" stroke="#e8ecf0" stroke-width="2.4"/>'+X(70,26)+X(84,40)+X(70,54))},
  {k:'mei',n:'「ついて来い」と、大将として命令する',svg:NO2D(H(24,36,'#b03028',1.3)+'<path d="M38 28 L56 22 M38 34 H58 M38 40 L56 46" stroke="#fff" stroke-width="2.4"/>'+H(72,32,'#2f5a9a')+H(84,42,'#2f5a9a'))}],
  {kane:'はらえない約束をすれば、ギリシアのときと同じになる。給料をもらえなかった兵は、みんな帰ってしまった。',mei:'ここにいる騎士の多くは、弟のロジェールの家来だ。ボエモンの命令を聞くわけがない。'});
 await wkOk(D(),'これだ！','いちばん大切な物を、みんなの前で切ってみせる。それを、ひとりひとりに手わたす。言葉だけの約束より、ずっと心にとどく。','マントを切る');
 const PL=['ひと切れ','ふた切れ','さいごのひと切れ'];for(let i=0;i<3;i++){let ok=false;while(!ok){ok=await wkGauge(D(PL[i]),['上等な赤いマントに、はさみを入れる。印が緑の所に来たら、おそう。','まわりの騎士たちが、だまって見つめている。','最初の十字は、自分の肩に。のこりは、行きたい者の手に。'][i],2.2+i*.4,'切れ！',[['ジョキッ','ジョキジョキ','ジョキンッ！'][i],'ゆがんだ…']);await A.cut(i,ok);
   if(!ok){wkSet(`${D(PL[i])}<p class="ng">手がふるえた。もう一度。</p>`);await wait(800);}else await wait(300);}}
 wkSet(`${D()}<b class="t">マントが、たくさんの十字になった！</b><p>金のかざりのついたマントは、もうない。かわりに、肩に十字をつけた仲間ができる。</p><button class="wkgo" data-v="1">つぎへ</button>`);await wkWait('button');W.classList.remove('on');
};""")
chapter("next:'つぎの章：あとつぎになれない長男","{short:'第3章',sub:'第3章',name:'あとつぎになれない長男',year:'1085年〜1096年',from:'map:kae',pre:CH3,battle:null,\n  did:'父の死後、公国は弟のものになった。ボエモンはマントを切って十字を作り、東へ向かう仲間を集めた。',\n  learn:'皇帝は少しの兵を貸してほしいだけだった。ところが、教皇のよびかけは大勢の人を動かし、だれにも止められない流れになった。信じる心、罪のゆるし、土地や名声へのあこがれ。東へ向かう理由は、人によってちがっていた。そして、その流れは、関係のない人びとの命もうばった。',\n  next:'つぎの章：皇帝との誓い（準備中）'}")
lib.save()
