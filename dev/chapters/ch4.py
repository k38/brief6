# 第4章「皇帝との誓い」（戦いなし。作業：皇帝の食事が出た。どうする？）
import sys;sys.path.insert(0,'chapters')
import lib;from lib import *
kn(""" god:{c:'#c8a03a',hl:'bare',hr:'#d8b06a',hs:'bob',be:2,w:'bare',cp:'#8a6a2a',sk:'#eec8a4',ju:1},                         /* ゴドフロワ */
 ray:{c:'#7a2030',m:'#8a8e94',hl:'bare',hr:'#a8a29a',hs:'bowl',be:2,w:'bare',cp:'#5a1624',sk:'#dcb088',ju:1}                 /* レーモン */""")
on("anna:{c:'#8a4a9a',c2:'#6a3478',hr:'#4a2c1c',zu:'#f0d890'},iren:{c:'#6a2458',c2:'#50183f',hr:'#3a2418',zu:'#f0c84a'}")
scene(r"""/* 都への道。base=街道を進む軍 usi=家畜を返す */
function scMiti(){seed=951;const g=new THREE.Group();g.add(sky('#7aa4d0','#eee4d0','#98a078'));dayL(g,{sc:'#fff0d8'});flatGround(g,'#8f9458');g.add(ground('#8f9458',90,.16,40));g.add(mesh(box(2.6,.02,40),M('#c4b48c'),0,.004,-14,false));for(let i=0;i<40;i++){const s=mesh(box(rr(.3,.6),.03,rr(.25,.5)),M(i%2?'#b4a680':'#d0c29c'),rr(-1.1,1.1),.008,2-i*.5,false);g.add(s);}for(let i=0;i<9;i++)g.add(place(mountain(rr(7,11),rr(5,9),i%2===0,'#84908a'),-27+i*7,-.2,rr(-50,-36)));for(let i=0;i<24;i++)g.add(place(rnd()<.4?pine(rr(1.3,2.1)):zoki(rr(1.2,2)),(i%2?1:-1)*rr(3.2,12),0,rr(-22,-1)));
 const P=PH(g,['base','usi']);const W=[],R=[];const p=(k,...a)=>{const q=put(P[k],...a);W.push(q);return q;},rd=(k,sk,c,x,z,r,s,o)=>{const q=rider(sk,c,o);place(q,x,0,z,r,s);q.userData.b=rnd()*6;P[k].add(q);R.push(q);};
 rd('base','boj','white',-.25,.45,Math.PI-.3,1.58,{deco:1});rd('base','tanj','chest',.75,.0,Math.PI-.3,1.44);rd('base','pk','bay',-1.0,-1.2,Math.PI-.3,1.38,{flag:'bo'});rd('base','pk','black',.35,-1.7,Math.PI-.3,1.38);for(let i=0;i<14;i++)p('base',['ps','pb','ps','h2','pb','w1','ps'][i%7],-1.1+(i%4)*.7,-3.0-Math.floor(i/4)*.95,Math.PI-.2,1.4);{const c=niguruma();place(c,.9,0,-7.4,Math.PI,1.3);P.base.add(c);}
 p('usi','boj',-.5,.8,HL-.4,1.62);p('usi','tanj',.4,.75,HR+.5,1.5);p('usi','h4',1.35,-.3,HR+.8);p('usi','w2',1.75,-1.0,HR+.6);p('usi','ps',-1.5,-.4,HL-.5);for(const [x,z,r,c] of [[.0,-1.3,-1.2,'#8a5a34'],[-.95,-1.9,-1.5,'#6a4a34'],[.75,-2.2,-1.1,'#c8a878']]){P.usi.add(place(usi(c),x,0,z,r,1.4));}for(let i=0;i<3;i++)P.usi.add(place(ishi(i),2.6+i*.5,0,-5-i*2.2,-.5,1.7));
 const cams={base:[0,1.0,-1.0,-.45,1.0,6.2],usi:[0,.95,-.7,.35,.9,5.8]};return scRet({g,fog:['#e4dcc8',16,75],cams,on(v){const k=P[v]?v:'base';for(const q in P)vis(P[q],q===k);},update(t){step(W,t,P.base.visible?5:1.8,.01);R.forEach(r=>gallop(r.userData.h,t*3.2+r.userData.b,.28));}});}
/* 都の宿。base=ごちそうの夜 niku=肉を焼く（作業） asa=つぎの朝 kura=金貨と絹の部屋 */
function scKos(){seed=961;const g=new THREE.Group();g.add(sky('#1c1614','#30221c','#120e0c'));lights(g,{hs:'#f0dcc4',hg:'#4a3428',hi:.6,sc:'#ffdca8',si:.6,sp:[-4,6,5],sr:6});flatGround(g,'#7a5a48',30);for(let i=0;i<7;i++)for(let j=0;j<8;j++)g.add(mesh(box(.98,.02,.98),M((i+j)%2?'#b88a68':'#a87858'),-3+i,.004,2.4-j,false));g.add(mesh(box(11,4.6,.3),M('#d8b48a'),0,2.3,-4.6));g.add(mesh(box(11,.9,.04),M('#8a3a3a'),0,.45,-4.43,false),mesh(box(11,.08,.05),M('#e8c46a'),0,.94,-4.42,false),mesh(box(11,.14,.05),M('#8a3a3a'),0,3.7,-4.42,false));for(const x of [-1.8,1.8]){const a=mesh(cyl(.5,.5,.05,18),M('#6a2a2a'),x,2.9,-4.44);a.rotation.x=Math.PI/2;g.add(a);g.add(mesh(box(1.0,1.7,.05),M('#6a2a2a'),x,2.05,-4.44));const nb_=mesh(box(.86,1.6,.02),M('#1c2444',{emissive:'#101830'}),x,2.05,-4.4,false);g.add(nb_);}for(const s of [-1,1]){g.add(mesh(cyl(.14,.16,3.6,10),M('#8a4a4a'),s*2.7,1.8,-1.6),mesh(box(.42,.2,.42),M('#e8c46a'),s*2.7,3.6,-1.6));}const F=[];for(const s of [-1,1]){const t=torch();place(t,s*.0+s*1.05,2.0,-4.3,0,1.3);g.add(t);F.push(t.userData.f);}
 const P=PH(g,['base','niku','asa','kura']);const mk=(k,full)=>{const t=new THREE.Group();bx(t,2.1,.08,.85,'#7a4a30',0,.62,0);bx(t,2.14,.03,.89,'#f0e6d0',0,.665,0);for(const [a,b] of [[-.92,-.34],[.92,-.34],[-.92,.34],[.92,.34]])bx(t,.08,.62,.08,'#5a3420',a,.31,b);if(full){const D=(x,z,c,r=.16)=>{cy(t,r,r*.75,.03,'#e8c46a',x,.7,z,0,0,0,12);sp(t,r*.72,c,x,.74,z,1,.6,1);};D(-.8,.05,'#b8743a');D(-.42,-.18,'#c8a040');D(-.4,.2,'#8a3a2a',.13);for(let i=0;i<7;i++)sp(t,.05,i%2?'#c83a30':'#7a9a3a',-.05+(i%3)*.09,.73+(i>3?.06:0),-.18+(i%2)*.1);cy(t,.05,.035,.16,'#f0c84a',.12,.76,.2);cy(t,.05,.035,.16,'#f0c84a',-.62,.76,.28);cy(t,.24,.24,.025,'#8a5a34',.66,.695,.0,0,0,0,14);for(const [x,z,s] of [[.56,.04,1],[.74,-.08,.9],[.72,.12,.8]]){sp(t,.09*s,'#c8484a',x,.75,z,1.3,.7,1);bx(t,.12*s,.03,.03,'#f0e8d8',x+.12*s,.75,z);}}place(t,0,0,-.55,0,1.15);P[k].add(t);return t;};
 mk('base',1);put(P.base,'boj',-.1,.65,Math.PI-.2,1.62);put(P.base,'d2',1.15,.1,HR+.5,1.46);put(P.base,'d3',1.6,-1.3,HR+.4);put(P.base,'pb',-1.35,.1,HL-.4);put(P.base,'ps',-1.4,-1.6,Math.PI+.4);
 const br=new THREE.Group();for(const [a,b] of [[-.42,-.24],[.42,-.24],[-.42,.24],[.42,.24]])bx(br,.05,.42,.05,'#3a3a3e',a,.21,b);bx(br,.98,.16,.62,'#4a4a50',0,.44,0);bx(br,.86,.04,.5,'#ff7a2a',0,.52,0);for(let i=0;i<9;i++)sp(br,.05,i%2?'#ffb040':'#c8381a',-.36+i*.09,.54,(i%3-1)*.14);for(let i=0;i<7;i++)bx(br,.02,.02,.6,'#2a2a2e',-.36+i*.12,.62,0);place(br,0,0,-.1,0,1.25);P.niku.add(br);const mt=[];for(let i=0;i<4;i++){const q=new THREE.Group();const m0=new THREE.MeshPhongMaterial({color:'#c8484a',flatShading:true,shininess:20});const s=new THREE.Mesh(sph(.12,8,6),m0);s.scale.set(1.25,.55,.95);q.add(s);bx(q,.14,.035,.035,'#f0e8d8',.17,0,0);q.position.set(-.33+i*.22,.7,(i%2?.09:-.09));q.userData.m=m0;br.add(q);mt.push(q);}glowL(P.niku,0,1.2,.4,1.3,6);smoke(P.niku,0,1.3,-2.2,6,.3);put(P.niku,'h4',-.42,-1.0,Math.PI,1.52);put(P.niku,'boj',.5,-1.05,Math.PI+.25,1.7);put(P.niku,'ps',-1.25,-1.5,Math.PI-.5);
 mk('asa',0);put(P.asa,'boj',-.5,.8,HL-.4,1.62);put(P.asa,'pb',.45,.8,HR+.5);put(P.asa,'ps',1.15,.35,HR+.4);put(P.asa,'pb',1.5,-.5,HR+.3);put(P.asa,'ps',-1.5,-.1,HL-.4);{const l=new THREE.PointLight('#fff0d0',.5,12);l.position.set(-2,3,4);P.asa.add(l);}
 {const q=P.kura;const gc=['#f0c84a','#e0b030','#ffdc6a'];for(let i=0;i<150;i++){const x=rr(-2.4,2.4),z=rr(-4.0,-.9),h=Math.max(.02,.55-Math.abs(x)*.05-(z+4)*.13)*rnd();cy(q,.09,.09,.022,gc[i%3],x,h,z,rr(-.5,.5),0,rr(-.5,.5),9);}for(const [x,z,s] of [[-1.5,-3.2,1.1],[.2,-3.4,1.4],[1.6,-3.0,1.1],[-.7,-2.4,.7],[1.0,-2.1,.6]]){const m=mesh(cone(.62*s,.6*s,12),M('#e8bc3a'),x,.28*s,z);q.add(m);}for(const [x,z,r] of [[-1.45,-1.5,.3],[1.55,-1.4,-.4]]){const b=new THREE.Group();bx(b,.7,.36,.42,'#7a4a2a',0,.18,0);bx(b,.72,.05,.44,'#c8a040',0,.1,0);bx(b,.72,.05,.44,'#c8a040',0,.3,0);const l=mesh(box(.7,.05,.42),M('#7a4a2a'),0,.5,-.24);l.rotation.x=-.9;b.add(l);for(let i=0;i<9;i++)sp(b,.07,gc[i%3],-.26+(i%5)*.13,.38,(i%2?.08:-.08));place(b,x,0,z,r,1.2);q.add(b);}for(const [x,z,c] of [[-.55,-1.7,'#8a2a7a'],[-.15,-1.75,'#2a6a9a'],[.3,-1.7,'#b8342a']])for(let i=0;i<3;i++)bx(q,.34,.1,.5,i%2?c:'#e8dcc0',x,.06+i*.1,z,0,rr(-.1,.1));put(q,'boj',-.3,.75,Math.PI-.35,1.62);put(q,'d2',.95,.35,HR+.6,1.46);glowL(q,0,2.2,-1.2,.9,7,'#ffd880');}
 const S={k:0};const api={reset(){S.k=0;mt.forEach(q=>{q.userData.m.color.set('#c8484a');q.rotation.x=0;q.position.y=.7;});},async turn(i,ok){if(!ok){await tween(.4,k=>{mt.forEach((q,j)=>{q.position.x+=Math.sin(k*30+j)*.002;});});return;}const a=new THREE.Color(['#c8484a','#9a5034','#7a4426'][i]),b=new THREE.Color(['#9a5034','#7a4426','#5e3018'][i]);await tween(.8,k=>{mt.forEach(q=>{q.position.y=.7+Math.sin(k*Math.PI)*.22;q.rotation.x=Math.PI*(i+ease(k));q.userData.m.color.copy(a).lerp(b,k);});});}};
 const cams={base:[0,.95,-.6,-.35,1.05,5.7],niku:[0,.95,-.2,.3,1.4,5.2],asa:[0,.95,-.5,.3,.8,5.6],kura:[0,.9,-1.0,-.35,1.15,5.9]};return scRet({g,api,fog:['#3a2a22',11,30],cams,on(v){const k=P[v]?v:'base';for(const q in P)vis(P[q],q===k);if(k==='niku')api.reset();},update(t){F.forEach((f,i)=>f.scale.y=1+.22*Math.sin(t*11+i*2));smokeTick(P.niku,t);}});}""","miti:scMiti,kos:scKos")
# 宮殿：会見・見つめるアンナ・玉座の騎士・誓い
rep("const P=PH(g,['base','iru','takara']);const W=[];for(const k of ['base','iru','takara'])","const P=PH(g,['base','iru','takara','boe','anna','isu','chika']);const W=[];for(const k of ['base','iru','takara','boe','anna','isu','chika'])")
rep(" const cams={takara:[0,.95,-.5,.3,.85,5.6],",""" put(P.boe,'bas:sit',0,-3.98,Math.PI,1.55,.58);put(P.boe,'boj',-.35,-.9,.12,1.64);put(P.boe,'d1',-1.45,-1.6,HL-.2);put(P.boe,'d2',1.35,-1.5,HR+.2);put(P.boe,'pal0',1.05,-2.7,HR+.6,1.46);
 put(P.anna,'anna',-.25,.85,HR+1.0,1.26);put(P.anna,'iren',-.95,.45,HR+1.2,1.44);put(P.anna,'d3',-1.5,-.4,HR+1.0);put(P.anna,'boj',.85,-1.5,HL+.6,1.64);put(P.anna,'d2',1.6,-2.2,HR+.2);
 {const s=put(P.isu,'nk3',0,-3.92,Math.PI,1.42,.34);s.rotation.x=0;}put(P.isu,'alx0',-.6,-1.3,.5,1.5);put(P.isu,'god',.75,-1.2,-.4,1.5);put(P.isu,'d1',-1.5,-1.9,HL-.4);put(P.isu,'d2',1.5,-2.2,HR+.5);
 {const s=put(P.chika,'boj',-.25,.35,HL-.35,1.62);s.position.y=-.16;}put(P.chika,'alx0',.55,.4,HR+.4,1.5);put(P.chika,'gr',.15,-.55,Math.PI,1.46);{const b=new THREE.Group();bx(b,.3,.04,.24,'#c8a040',0,0,0);bx(b,.26,.045,.2,'#8a2a3a',0,.004,0);bx(b,.04,.05,.14,'#f0d070',0,.01,0);bx(b,.12,.05,.035,'#f0d070',0,.01,-.02);place(b,.15,.72,-.28,0,1.1);P.chika.add(b);}put(P.chika,'god',-.72,-1.7,HL-.7,1.48);put(P.chika,'ray',1.02,-1.6,HR+.7,1.48);put(P.chika,'d1',-1.6,-1.7,HL-.3);
 const cams={boe:[0,1.05,-2.0,-.45,1.15,6.9],anna:[0,.85,-.4,-.35,.8,5.5],isu:[0,1.05,-2.3,.4,1.1,6.6],chika:[0,.85,-.4,.3,.9,5.5],takara:[0,.95,-.5,.3,.85,5.6],""")
# 海：夜の海峡をわたるタンクレード
rep("const P=PH(g,['base','yoru']);const B=[];","const P=PH(g,['base','yoru','tan']);const B=[];")
rep(" const st=stars();P.yoru.add(st);"," {const b=add('tan',norF(1,0),-.2,-1.2,1.15,1.7);for(const [k,x,z,r] of [['tanj',.0,.25,-1.5],['ps',.02,.8,-1.3],['pb',.0,-.5,-1.4],['h2',.02,-1.0,-1.2]]){b.add(place(soldier(k),x,.36,z,r,k==='tanj'?.95:.88));}add('tan',norF(2,0),2.8,-5.0,1.1,1.4);const q=new THREE.Group();for(let i=0;i<14;i++)q.add(place(jouB(2,1.5),-13+i*2,0,0));for(let i=0;i<10;i++)q.add(place(touB(2.3,1),-13+i*2.9,0,.2));q.add(place(hagia(),3,1.0,-6,0,1.4));place(q,0,.1,-19);P.tan.add(q,stars(),moonM(-14,22,-70,2.4));const l=new THREE.PointLight('#8fa8e0',.8,16);l.position.set(-2,4,5);P.tan.add(l);}\n const st=stars();P.yoru.add(st);")
rep("on(v){night=v==='yoru';vis(P.base,!night);vis(P.yoru,night);","on(v){night=v==='yoru'||v==='tan';{const k=P[v]?v:'base';for(const q in P)vis(P[q],q===k);}")
rep("if((u.k==='yoru')!==night)return;","if(!P[u.k].visible)return;")
rep("const cams={base:[0,.9,-1.6,.5,1.6,7.0]","const cams={tan:[0,.95,-1.9,.45,1.9,6.9],base:[0,.9,-1.6,.5,1.6,7.0]") if lib.s.count("const cams={base:[0,.9,-1.6,.5,1.6,7.0]")==1 else rep("const cams={base:[0,1.1,-2.4,.6,2.3,7.4]","const cams={tan:[0,.95,-1.9,.45,1.9,6.9],base:[0,1.1,-2.4,.6,2.3,7.4]")
mapv(R=""" R.egn=grp(route([[18.3,40.2],[18.9,40.35],[19.4,40.4]],red,.1),route([[19.6,40.35],[20.3,40.2],[21.2,40.5],[22.6,40.65]],red,.1),route([[22.9,40.65],[24.4,40.95],[26.0,40.9],[27.4,41.0],[28.7,41.02]],red,.1));R.egn.add(hring(21.27,40.52,'#ffffff',.8),hring(...CP,'#ffd25a',1.3));R.egn.children[3].userData.at=2;R.egn.children[4].userData.at=3;
 R.syu=grp(route([[13.0,48.2],[19.0,45.6],[23.4,42.7],[26.8,41.6],[28.4,41.2]],ym,.16),route([[7.5,44.6],[13.0,45.7],[17.0,43.4],[19.8,41.4],[24.0,40.9],[28.2,40.95]],tea(),.16),route([[17.4,40.6],[19.6,40.3],[23.6,40.4],[28.2,40.8]],red,.16));R.syu.add(hring(...CP,'#ffd25a',2.0));
 R.nik=grp(route([[29.05,40.95],[29.5,40.78],[29.9,40.72],[29.75,40.52]],red,.05));R.nik.add(hring(29.72,40.43,'#ffd25a',.6));""",
labels="L('カストリア',21.2,40.95,'',.2,'egn'),L('テッサロニケ',23.2,40.15,'',.3,'egn'),L('コンスタンティノープル',27.9,41.75,'big',.4,'egn'),L('アウロン',19.8,39.75,'',.2,'egn'),L('ゴドフロワ',17.0,47.4,'hl',.4,'syu'),L('レーモン',13.6,46.4,'hl',.4,'syu'),L('ボエモン',20.4,39.4,'hl',.4,'syu'),L('コンスタンティノープル',26.6,42.3,'big',.4,'syu'),L('コンスタンティノープル',29.1,41.35,'hl',.15,'nik'),L('ニカイア',29.95,40.2,'big',.15,'nik'),L('海峡',29.4,41.02,'sea',.05,'nik')",
cam="egn:cm(23.8,40.4,30,12),syu:cm(18,43.4,52,20),nik:cm(29.45,40.65,7.5,3.5)",pan="egn:[cm(20.3,40.3,17,8),cm(27.2,40.7,17,8)],syu:[cm(13.5,44.6,38,15),cm(24.8,41.9,38,15)]",tex="egn:'aft',syu:'aft',nik:'aft'")
por(r""" anna:svgP(kamiU('#4a2c1c','long')+kao('#ecc8a4',20,26)+kinu('#8a4a9a','#f0c84a')+kamiS('#4a2c1c')+mayu(1,2,'#3a2014')+me2('#5a4a2a',77,1.25)+hana(79)+kuti(1)+`<path d="M45 48 Q70 34 95 48 L93 57 Q70 45 47 57Z" fill="#f0c84a"/>${[54,62,70,78,86].map((x,i)=>`<circle cx="${x}" cy="${48-Math.abs(i-2)*-1.6-1}" r="2.2" fill="${i%2?'#d83a34':'#f8f2e0'}"/>`).join('')}`),
 godefroy:svgP(kamiU('#d8b06a','bob')+kao('#eec8a4',24,31)+kusS('#c8a03a','#8a6a2a')+kamiS('#d8b06a','bob')+mayu(1,3,'#a07c3c')+me2('#4a7a9a',75,1)+hana()+kuti(0)+hige('#d8b06a',3)),
 raymond:svgP(kao('#dcb088',24,31)+kusS('#7a2030','#5a1624')+kamiS('#a8a29a','bowl')+mayu(4,3.6,'#7a746c')+me(75,.9)+hana()+siwa+kuti(-1)+hige('#a8a29a',3))""",
"anna:'アンナ',godefroy:'ゴドフロワ',raymond:'レーモン'")
yomi("諸侯:しょこう 皇女:こうじょ 玉座:ぎょくざ 贈り物:おくりもの 料理人:りょうりにん 料理:りょうり 毒:どく 誓い:ちかい 総司令官:そうしれいかん 家畜:かちく 海峡:かいきょう 宿:やど 友:とも 家来:けらい 絹:きぬ 金貨:きんか")
people(""" anna:{n:'アンナ・コムネナ',y:'Anna Komnene',k:'アレクシオスの娘。『アレクシアス』を書いた人',t:'このとき13歳。のちに歴史の本『アレクシアス』を書いた。皇帝の側から見た話なので、ボエモンには、きびしい言葉が多い。それでも、ボエモンの見た目を、だれよりもくわしく書きのこした。',ch:4,col:BL},
 godefroy:{n:'ゴドフロワ・ド・ブイヨン',y:'Godefroy de Bouillon',k:'いまのベルギーのあたりの公',t:'大きな軍をひきいて、1096年の冬に都へ着いた。皇帝への誓いを何か月もことわり、小さな戦いになったあと、ようやく誓った。',ch:4,col:GD},
 raymond:{n:'レーモン',y:'Raymond',k:'南フランス、トゥールーズの伯',t:'諸侯の中で、いちばん年上で、お金持ちだったといわれる。皇帝の家来になる誓いはことわり、皇帝の命と名誉をきずつけない、とだけ約束した。このあと、ボエモンと対立していく。',ch:4,col:GD}""")
chart(""" {h:900,nodes:{anna:[180,60],alexios:[180,230],boemon:[180,620],godefroy:[92,460],raymond:[290,460],tancred:[180,800]},rels:[
  {a:'anna',b:'alexios',l:'父と娘',ev:'anna',t:'アンナは、父アレクシオスの一生を、歴史の本に書きのこした。'},
  {a:'alexios',b:'godefroy',l:'もめたすえの誓い',m:.6,ev:'gode',t:'ゴドフロワは、もうドイツの王に仕えていたので、別の皇帝に誓うのをためらった。'},
  {a:'alexios',b:'raymond',l:'べつの約束',m:.6,ev:'ray',t:'レーモンは家来になることはことわったが、皇帝に害をあたえないと約束した。皮肉なことに、この約束を、いちばんよく守ることになる。'},
  {a:'alexios',b:'boemon',l:'誓い',m:.55,ev:'chikai',t:'むかし帝国のものだった町や土地を取りもどしたら、皇帝にわたすと誓った。アンティオキアも、その中に入っていた。'},
  {a:'boemon',b:'tancred',l:'おじの誓いに不満',ev:'ray',t:'タンクレードは、皇帝に誓うのをいやがり、先に海峡をわたってしまった。'}]}""")
events(""" {id:'miti',ch:4,y:'1096年 秋〜1097年 春',n:'都への道',img:'miti',t:'ボエモンの軍は、ギリシアの北を通って都へ向かった。土地の人びとは、15年前におそってきたノルマン人をおぼえていて、食べ物を売ろうとしなかった。ボエモンは略奪を止めたが、すべてを守らせることはできなかった。教えのちがう人びとの町を一つ、焼きはらったことも伝わっている。'},
 {id:'gode',ch:4,y:'1096年 12月〜1097年 4月',n:'ゴドフロワと皇帝',img:'cp',t:'ゴドフロワは都の外に陣をはり、誓いをことわりつづけた。皇帝が食べ物を売るのを止めると、兵どうしの戦いになった。4月の復活祭のころ、ゴドフロワはようやく誓い、海峡をわたった。'},
 {id:'kaiken',ch:4,y:'1097年 4月',n:'敵どうしの会見',img:'kyuden:boe',t:'ボエモンは、軍をタンクレードにまかせ、少ない人数で先に都へ入った。皇帝は笑顔でむかえ、むかしの戦いの話をしたという。'},
 {id:'anna',ch:4,y:'1097年 4月',n:'アンナが見たボエモン',img:'kyuden:anna',t:'アンナは、ボエモンが、いちばん背の高い人よりもさらに高かったこと、明るい色の髪を耳のあたりで短く切っていたこと、目が青かったこと、笑い声さえ、まわりの人にはおどしのように聞こえたことを書いている。'},
 {id:'niku',ch:4,y:'1097年 4月',n:'生の肉',img:'kos',t:'皇帝は、ボエモンが毒をうたがうだろうと考え、できあがった料理といっしょに、生の肉もとどけさせた。ボエモンは料理を食べず、仲間に分けたという。『アレクシアス』の話。'},
 {id:'chikai',ch:4,y:'1097年 4月',n:'誓い',img:'kyuden:chika',t:'ボエモンは、ためらわずに誓った。帝国の東の軍の総司令官になりたいとたのんだが、皇帝は、はっきり返事をしなかった。誓いの中身は、書いた人の立場によって、少しずつちがう。'},
 {id:'ray',ch:4,y:'1097年 4月〜5月',n:'誓わない人たち',img:'umi:tan',t:'レーモンは、家来になる誓いをことわった。タンクレードは、兵にまじって先に海峡をわたり、誓いをさけた。のちに、まわりに言われて、しかたなく誓ったとされる。'}""")
story(r"""const CH4=[
 {bg:'map:egn',tag:['1096年 秋〜','イタリアから都へ'],t:'ボエモンの軍は、アドリア海をわたった。めざすはコンスタンティノープル。15年前、父と攻めのぼろうとした道である。'},
 {bg:'miti:usi',tag:['1096年 冬','ギリシアの北の村'],ev:'miti',t:'土地の人びとは、わすれていなかった。「また、あのノルマン人が来た」と門をとじ、食べ物も売ってくれない。'},
 {bg:'miti:usi',sp:'tancred',right:1,t:'おじ上、むこうの町には、食べ物があふれています。力ずくで取れば、すぐですよ！'},
 {bg:'miti:usi',sp:'boemon_j',t:'だめだ。うばった牛も、すぐに返してこい。こんどは、戦いに来たのではない。……皇帝に、そう信じてもらわねばならないのだ。'},
 {bg:'map:syu',tag:['1096年〜1097年','都をめざす諸侯'],note:'諸侯：広い領地を持つ、力のある貴族たち',t:'東へ向かう軍は、ボエモンだけではない。フランスやドイツの諸侯も、それぞれの道を通って、都に集まってきた。'},
 {bg:'cp',tag:['1097年 春','コンスタンティノープル'],pp:['godefroy'],ev:'gode',t:'先に着いたゴドフロワは、皇帝への誓いをことわった。食べ物をめぐるもめごとは、とうとう小さな戦いになってしまった。'},
 {bg:'kyuden',tag:['1097年 4月','コンスタンティノープルの宮殿'],sp:'alexios',t:'わたしがたのんだのは、傭兵だ。それなのに、何万もの人が、都の外に集まってくる。……助けなのか、わざわいなのか。'},
 {bg:'kyuden',sp:'paleo',right:1,t:'陛下。しかも、つぎに来るのは……あの、ボエモンです。'},
 {bg:'kyuden:boe',tag:['1097年 4月','玉座の間'],ev:'kaiken',t:'ラリッサの戦いから14年。剣を持たずに向かい合うのは、これがはじめてだった。'},
 {bg:'kyuden:boe',sp:'alexios',t:'デュッラキウムでも、ラリッサでも、ずいぶん苦労をさせられたぞ、ボエモン。'},
 {bg:'kyuden:boe',sp:'boemon_j',right:1,t:'あのときは、たしかに敵でした。ですが今日は、陛下の友として、自分の足でまいりました。'},
 {bg:'kyuden:anna',tag:['1097年 4月','コンスタンティノープルの宮殿'],pp:['anna'],t:'都に来たボエモンのすがたを、皇帝の娘アンナが見ていた。まだ13歳の皇女だった。'},
 {bg:'kyuden:anna',sp:'anna',ev:'anna',t:'（なんて、背の高い人。髪は短くて、目は明るい青。……笑っているのに、どうして、こわいと思うのかしら。）'},
 {bg:'kyuden:anna',t:'アンナは大人になって、歴史の本『アレクシアス』を書く。ボエモンがどんなすがたの人だったのか、いまわかるのは、敵だった皇帝の娘のおかげである。'},
 {bg:'kos',tag:['1097年 4月','都の外の宿'],t:'その日の夕方。皇帝が用意した宿には、ごちそうがならんでいた。どういうわけか、皿の横には、生の肉も置かれている。'},
 {bg:'kos',sp:'boemon_j',t:'（どれも、うまそうだ。……だが、これを作ったのは、皇帝の料理人か。）'},
 {work:'niku'},
 {bg:'kos:asa',tag:['つぎの朝','都の外の宿'],ev:'niku',sp:'boemon_j',t:'みんな、きのうの料理はどうだった。……おなかは、痛くないか？'},
 {bg:'kos:asa',sp:'junrei',right:1,t:'はい、とてもおいしかったです！ ……あれ、ボエモンさまは、めし上がらなかったのですか？'},
 {bg:'kos:asa',sp:'boemon_j',t:'正直に言おう。むかし、あれほど戦った相手だ。毒が入っているかもしれないと、うたがったのだ。'},
 {bg:'kos:kura',tag:['1097年 4月','宮殿の一室'],t:'皇帝は、つぎの手も用意していた。案内された部屋は、金貨と絹で、足のふみ場もないほどだった。'},
 {bg:'kos:kura',sp:'boemon_j',t:'……これだけの宝があれば、わたしは、とっくに、いくつもの国のあるじになっていたものを。'},
 {bg:'kos:kura',t:'「きょう、すべてあなたに」と言われたボエモンは、一度はことわり、けっきょく受けとったと伝えられる。'},
 {bg:'kyuden:isu',tag:['1097年 春','玉座の間'],t:'諸侯との話し合いは、かんたんではなかった。皇帝が立っているすきに、玉座にどっかりすわってしまった騎士までいたという。'},
 {bg:'kyuden:chika',tag:['1097年 4月','誓いの日'],ev:'chikai',t:'ボエモンは、あっさりと誓った。むかし帝国のものだった町を取りもどしたら、かならず皇帝にわたす、と。'},
 {bg:'kyuden:chika',sp:'boemon_j',t:'ところで、陛下。わたしを、東の軍の総司令官にしていただけませんか。'},
 {bg:'kyuden:chika',sp:'alexios',right:1,t:'……その時は、まだ来ていない。だが、そなたの働きと、まごころしだいでは、いつか。'},
 {bg:'kyuden:chika',tag:['1097年 4月の終わり','宮殿'],pp:['raymond'],sp:'raymond',right:1,t:'わたしは、神に仕えるために来た。ほかの主人を持つ気はない。'},
 {bg:'umi:tan',tag:['1097年 4月','夜の海峡'],ev:'ray',sp:'tancred',t:'皇帝の家来になるために、国を出てきたんじゃない。……兵にまじって、先にわたってしまおう。'},
 {bg:'map:nik',tag:['1097年 5月','小アジアへ'],t:'諸侯の軍は、つぎつぎに海峡をわたった。最初の目標は、湖のほとりの都、ニカイア。そのあるじは、このとき、遠い東へ出かけていた。'}
];""")
works(r"""/* 第4章の作業：皇帝の食事 */
WORKS.niku=async function(){
 const A=SC.kos.api;A.reset();const W=$('#wk');W.classList.add('on');const D=t=>`<div class="wkday">都の外の宿${t?'　'+t:''}</div>`,SARA=(x,y,c)=>`<ellipse cx="${x}" cy="${y}" rx="13" ry="5" fill="#e8c46a"/><path d="M${x-9} ${y-1} q9 -14 18 0z" fill="${c}"/>`,HI=(x,y)=>`<path d="M${x} ${y} q-7 -8 0 -16 q2 5 5 6 q5 5 -1 10z" fill="#ff8a30"/><path d="M${x+1} ${y} q-3 -4 1 -8 q4 4 1 8z" fill="#ffd860"/>`,NIKU=(x,y,c)=>`<ellipse cx="${x}" cy="${y}" rx="11" ry="6.5" fill="${c}"/><rect x="${x+9}" y="${y-1.6}" width="9" height="3.4" rx="1.6" fill="#f0e8d8"/>`;
 await wkAsk(D(),'皇帝の食事が出た。どうする？','皇帝は、すごく気をくばってくれている。とはいえ、14年前までは、命をねらい合った相手だ。',[
  {k:'taberu',n:'お礼を言って、すぐに食べる',svg:NO2D(SARA(30,48,'#b8743a')+SARA(62,54,'#c8a040')+'<path d="M50 18 v16 l-6 -6 M50 34 l6 -6" stroke="#fff" stroke-width="2.6" fill="none"/>')},
  {k:'suteru',n:'「毒だろう！」とおこって、皿をひっくり返す',svg:NO2D('<g transform="rotate(38 46 40)">'+SARA(46,40,'#b8743a')+'</g><path d="M66 20 l6 -8 M72 28 l10 -3 M70 36 l9 4" stroke="#c8241e" stroke-width="2.8"/>')},
  {k:'ok',n:'生の肉を、自分の料理人に焼いてもらう',svg:NO2D('<path d="M24 52 h50" stroke="#3a3a3e" stroke-width="3"/>'+HI(36,50)+HI(50,50)+HI(62,50)+NIKU(46,28,'#a84a34'))}],
  {taberu:'もし何か入っていたら、東への旅は、ここで終わってしまう。ほかの方法はないだろうか。',suteru:'皇帝の親切を、みんなの前ではずかしめることになる。船も食べ物も、皇帝が貸してくれなければ、先へ進めない。'});
 await wkOk(D(),'これだ！','皇帝が生の肉をそえさせたのは、ボエモンがうたがうと、わかっていたからだ。料理は仲間に分け、自分は、いつものやり方で焼いた肉を食べる。これなら、だれもはじをかかない。','肉を焼く');
 show('kos','niku');A.reset();
 const PL=['表','うら','しあげ'];for(let i=0;i<3;i++){let ok=false;while(!ok){ok=await wkGauge(D(PL[i]),['炭の上に、肉をのせる。印が緑の所に来たら、返そう。','いいにおいがしてきた。こがさないように。','塩をふって、もう一度だけ返す。'][i],2.2+i*.4,'返せ！',[['ジュウッ','ジュワア','こんがり！'][i],'まだ早い…']);await A.turn(i,ok);
   if(!ok){wkSet(`${D(PL[i])}<p class="ng">あわてずに、もう一度。</p>`);await wait(800);}else await wait(300);}}
 wkSet(`${D()}<b class="t">肉が焼けた！</b><p>ボエモンは焼いた肉を食べ、皇帝の料理には、ひと口も手をつけなかった。</p><button class="wkgo" data-v="1">つぎへ</button>`);await wkWait('button');W.classList.remove('on');
};""")
chapter("next:'つぎの章：皇帝との誓い","{short:'第4章',sub:'第4章',name:'皇帝との誓い',year:'1096年〜1097年',from:'hama',pre:CH4,battle:null,\n  did:'ボエモンは、むかしの敵アレクシオスに会い、帝国の町を取りもどしたら皇帝に返すと誓った。',\n  learn:'同じキリスト教徒でも、皇帝と諸侯の目的はちがっていた。皇帝は、うばわれた土地を取りもどしたい。諸侯は、エルサレムへ行きたい。たがいをうたがいながら、手を組んだのである。このときの誓いが、あとで大きな争いのもとになる。',\n  next:'つぎの章：帰ってきたスルタン（準備中）'}")
lib.save()
