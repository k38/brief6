# 第5章「帰ってきたスルタン」（クルチ・アルスラーンの側。戦い：門の前まで進み、引きあげる）
import sys;sys.path.insert(0,'chapters')
import lib;from lib import *
kn(""" kil:{c:'#1f6a62',m:'#d0a848',md:'#9a7430',lam:1,hl:'turk',w:'sword',hr:'#1c1410',cp:'#a8342a',sk:'#d8a67a'},          /* クルチ・アルスラーン */
 kil0:{c:'#1f6a62',m:'#d0a848',md:'#9a7430',lam:1,hl:'turk',w:'bare',hr:'#1c1410',cp:'#a8342a',sk:'#d8a67a'},
 emr:{c:'#3a4a8a',m:'#8a7a58',md:'#66583c',lam:1,hl:'turk',w:'sword',be:2,hr:'#3a3028',cp:'#3a4a8a',sk:'#c89468'},          /* スルタンの将軍 */
 emr0:{c:'#3a4a8a',m:'#8a7a58',md:'#66583c',lam:1,hl:'turk',w:'bare',be:2,hr:'#3a3028',cp:'#3a4a8a',sk:'#c89468'},
 ray2:{c:'#7a2030',m:'#8a8e94',hl:'nas',hr:'#a8a29a',be:2,w:'sword',sh:'kite',sc:'#7a2030',s2:'#e8c458',sp:'c',cp:'#5a1624',sk:'#dcb088',ju:1},
 god2:{c:'#c8a03a',hl:'nas',hr:'#d8b06a',be:2,w:'sword',sh:'kite',sc:'#c8a03a',s2:'#8a2a2a',sp:'c',cp:'#8a6a2a',sk:'#eec8a4',ju:1}""")
nb("kild:{c:'#1f6a62',f:'#e8c458',hr:'#1c1410',hat:'turb',hc:'#f4efe2',sk:'#d8a67a'},dan:{c:'#8a3a2a',f:'#d8b860',hr:'#4a4038',hat:'turb',hc:'#e8d8b0',be:2,sk:'#c89468'},wak:{c:'#4a6a9a',f:'#e8dcc4',hr:'#1c1410',hat:'turb',hc:'#f4efe2',sk:'#d8a67a'}")
on("tum:{c:'#2a7a6a',c2:'#1f5a50',hr:'#1c1410',zu:'#f0e4c8'},tum2:{c:'#a8603a',c2:'#8a4a2a',hr:'#1c1410',zu:'#e0d4b8'}")
ht("kod:{c:'#d08a3a',h:'#5a4a6a',hr:'#1c1410'}")
scene(r"""/* ルーム・セルジューク朝の宮殿。base=町にむかえられたあと hito=人質の少年 wakare=妻と子との別れ */
function scRoum(){seed=1011;const g=new THREE.Group();g.add(sky('#24303a','#34444a','#182024'));lights(g,{hs:'#f0e4cc',hg:'#4a4438',hi:.65,sc:'#ffe8c4',si:.65,sp:[-4,7,5],sr:6});flatGround(g,'#8a7a60',30);for(let i=0;i<7;i++)for(let j=0;j<8;j++)g.add(mesh(box(.98,.02,.98),M((i+j)%2?'#d8c8a4':'#c8b48c'),-3+i,.004,2.4-j,false));g.add(mesh(box(11,5,.3),M('#e0ccA0'),0,2.5,-4.8));for(let i=0;i<22;i++)for(let j=0;j<3;j++){const m=mesh(box(.32,.32,.03),M(['#2a8a90','#1f6a8a','#e8dcc0'][(i+j)%3]),-3.4+i*.33,.4+j*.33,-4.63,false);m.rotation.z=Math.PI/4*((i+j)%2);g.add(m);}g.add(mesh(box(11,.08,.06),M('#e8c46a'),0,1.4,-4.62,false));for(const x of [-1.5,1.5]){g.add(mesh(box(1.0,1.5,.05),M('#1f5a6a'),x,2.6,-4.63));const a=mesh(cone(.71,.62,4),M('#1f5a6a'),x,3.65,-4.62);a.scale.z=.06;a.rotation.y=Math.PI/4;a.scale.x=1;g.add(a);g.add(mesh(box(.78,1.4,.03),M('#8ac0e0',{emissive:'#30586a'}),x,2.6,-4.59,false));}for(const s of [-1,1])for(const z of [.4,-2.4]){g.add(mesh(cyl(.13,.16,3.4,8),M('#2a7a80'),s*2.4,1.7,z),mesh(box(.44,.2,.44),M('#e8c46a'),s*2.4,3.4,z));}for(const [x,z,w,d,c,c2] of [[0,-.4,2.6,3.6,'#a8342a','#e8c46a']]){g.add(mesh(box(w,.02,d),M(c2),x,.012,z,false),mesh(box(w-.2,.024,d-.2),M(c),x,.014,z,false),mesh(box(w-.7,.028,d-.7),M('#1f4a6a'),x,.016,z,false),mesh(box(w-.9,.032,d-.9),M(c),x,.018,z,false));for(let i=0;i<3;i++){const q=mesh(box(.42,.036,.42),M(c2),x,.02,z-1+i,false);q.rotation.y=Math.PI/4;g.add(q);}}
 const P=PH(g,['base','hito','wakare']);const W=[];const p=(k,...a)=>{const q=put(P[k],...a);W.push(q);return q;};const dai=k=>{bx(P[k],2.2,.3,1.0,'#8a5a34',0,.15,-3.4);bx(P[k],2.1,.14,.9,'#1f6a62',0,.36,-3.4);for(const s of [-1,1])cy(P[k],.17,.17,.7,'#c8783a',s*.75,.5,-3.6,0,0,Math.PI/2,10);};dai('base');dai('wakare');
 p('base','kild',-.3,.75,HL-.5,1.5);p('base','emr0',.5,.65,HR+.5,1.52);p('base','m1',-1.3,-.6,HL-.3);p('base','tk0',1.45,-.8,HR+.3);p('base','m2',1.1,-2.0,Math.PI+.4);p('base','tk0',-1.5,-2.0,HL-.2);
 p('hito','kod',0,.7,Math.PI-.15,1.36);p('hito','tk0',-1.05,-.4,HL-.9);p('hito','tk0',1.05,-.4,HR+.9);p('hito','vz',.15,-2.4,Math.PI,1.5);p('hito','m2',-1.5,-2.5,Math.PI-.3);
 p('wakare','kil0',-.55,.7,HL-.35,1.5);p('wakare','tum',.42,.62,HR+.35,1.46);{const c=put(P.wakare,'kod',.02,1.0,HR+.6,1.0);W.push(c);}p('wakare','tum2',1.35,-.4,HR+.3);p('wakare','emr0',-1.45,-.7,HL-.5,1.5);
 const cams={base:[0,.95,-.6,-.3,.95,5.8],hito:[0,.95,-.5,.25,.85,5.7],wakare:[0,.9,-.4,.3,.9,5.5]};return scRet({g,fog:['#3a4a4a',12,32],cams,on(v){const k=P[v]?v:'base';for(const q in P)vis(P[q],q===k);},update(t){step(W,t,1.5,.006);}});}
/* 東の陣。base=マラティヤの前の陣 tukai=夜の知らせ dan=ダニシュメンドとの話し合い hasi=西へかける */
function scMal(){seed=1021;const g=new THREE.Group();const sD=sky('#5a9ad8','#f4e6c4','#b0a070'),sN=sky('#0c1228','#2c3458','#10101c');g.add(sD,sN);const sun=dayL(g);flatGround(g,'#b4a26a');g.add(ground('#b4a26a',90,.16,40));for(let i=0;i<9;i++)g.add(place(mountain(rr(7,11),rr(4,8),i%2===0,'#a08c78'),-28+i*7,-.2,rr(-50,-36)));kusa(g,34,['#c8b468','#a89850']);
 const P=PH(g,['base','tukai','dan','hasi']);const W=[],R=[];const p=(k,...a)=>{const q=put(P[k],...a);W.push(q);return q;};const ten=k=>{for(const [x,z,c] of [[-1.5,-2.8,'#1f6a62'],[1.8,-3.2,'#a8342a'],[-3.4,-5.4,'#a8342a'],[3.9,-5.8,'#1f6a62'],[.2,-6.4,'#d8a83a']])P[k].add(place(tento('#e8dcc0',c),x,0,z,-x*.1,1.7));P[k].add(place(hata('se'),.5,0,-2.3,.1,1.9));};ten('base');ten('tukai');
 for(let i=0;i<7;i++)P.base.add(place(jouB(2,1.8),-7+i*2,0,-15));for(let i=0;i<4;i++)P.base.add(place(touB(2.6,1),-7+i*4,0,-15));
 p('base','kil0',-.4,.75,HL-.5,1.52);p('base','emr0',.5,.7,HR+.5,1.52);p('base','tk0',-1.4,-.4,HL-.3);p('base','tk',1.5,-.6,HR+.3);P.base.add(place(horse('white',1),1.4,0,-1.9,2.5,1.42));
 p('tukai','kil0',-.5,.7,HL-.4,1.52);{const s=p('tukai','h2',.45,.75,HR+.45,1.44);}p('tukai','emr0',-1.35,-.5,HL-.3,1.5);p('tukai','tk0',1.45,-.5,HR+.4);P.tukai.add(place(horse('dun'),1.0,0,-1.5,-1.0,1.4));{const k=kagari(1);place(k,-.45,0,-1.1);P.tukai.add(k);P.tukai.userData.k=k;glowL(P.tukai,-.2,1.4,.6,1.4,8);}P.tukai.add(stars(),moonM(14,22,-70,2.4));
 p('dan','kil0',-.55,.7,HL-.4,1.5);p('dan','dan',.5,.7,HR+.4,1.54);p('dan','emr0',-1.4,-.4,HL-.3);p('dan','tk0',1.45,-.5,HR+.3);P.dan.add(place(hata('se'),-1.0,0,-1.7,.1,1.8),place(hata('#8a3a2a'),1.0,0,-1.7,.1,1.8));P.dan.add(place(tento('#f0e4c8','#d8a83a'),0,0,-3.6,0,2.0));for(const [c,x,z,r] of [['bay',-2.0,-2.6,3.6],['grey',2.1,-2.6,2.7]])P.dan.add(place(horse(c),x,0,z,r,1.4));
 for(let i=0;i<13;i++){const r=rider(i?(i===1?'emr':'tk'):'kil',i?HC[i%5]:'white',{deco:!i,flag:i===3?'se':null});place(r,i?-1.5+((i-1)%4)*1.0+(i%3)*.12:-.1,0,i?-1.0-Math.floor((i-1)/4)*1.6:.5,Math.PI-.35,i?1.38:1.52);r.userData.b=rnd()*6;P.hasi.add(r);R.push(r);}
 const cams={base:[0,.95,-.6,-.3,.85,5.8],tukai:[0,.95,-.5,.3,.85,5.7],dan:[0,.95,-.5,-.3,.9,5.7],hasi:[0,1.0,-1.2,.4,1.1,6.4]};return scRet({g,fog:['#ecdcb8',18,85],cams,on(v){const k=P[v]?v:'base';for(const q in P)vis(P[q],q===k);const n=k==='tukai';vis(sN,n);vis(sD,!n);sun.intensity=n?.28:.9;sun.color.set(n?'#9ab0f0':'#fff2d6');const f=n?'#1c2440':'#ecdcb8';this.fog=[f,n?10:18,n?46:85];if(scene.fog&&cur===this)scene.fog.color.set(f);},update(t){step(W,t,1.7,.007);R.forEach(r=>gallop(r.userData.h,t*9+r.userData.b,.9));P.tukai.userData.k.userData.f.scale.y=1+.2*Math.sin(t*11);}});}
/* ニカイアを見おろす山。base=昼、かこまれた町 yoru=戦いのあとの夜 kabe=城壁の上の妻 juji=十字軍の側、湖 */
function scNik(){seed=1031;const g=new THREE.Group();const sD=sky('#5a9cdc','#f0e6c8','#98a068'),sN=sky('#0a1024','#28305a','#0c0e18');g.add(sD,sN);const sun=dayL(g);const far=new THREE.Group();flatGround(g,'#8a9a50');
 const lk=water(26,30,'#4a90b8');lk.position.set(-17,.05,-27);far.add(lk);for(let i=0;i<9;i++)far.add(place(mountain(rr(7,11),rr(4,7),false,'#7a9080'),-30+i*7.5,-.2,rr(-56,-44)));
 {const gp=mesh(new THREE.PlaneGeometry(120,44).rotateX(-Math.PI/2),M('#8a9a50'),0,.01,-34,false);far.add(gp);const cx=2.2,cz=-19,w=5,d=3.6;for(let i=0;i<5;i++)far.add(place(jouB(2,1.5),cx-4+i*2,0,cz+d),place(jouB(2,1.5),cx-4+i*2,0,cz-d));for(let i=0;i<4;i++){far.add(place(jouB(1.8,1.5),cx-w,0,cz-2.7+i*1.8,Math.PI/2),place(jouB(1.8,1.5),cx+w,0,cz-2.7+i*1.8,Math.PI/2));}for(let i=0;i<4;i++)for(const s of [-1,1])far.add(place(touB(2.2,.9),cx-w+i*w*2/3,0,cz+s*d));for(let i=0;i<13;i++)far.add(place(ishi(i%4),cx-3.6+(i%5)*1.8,0,cz-2.0+Math.floor(i/5)*1.7,rr(-.3,.3),1.0));far.add(place(dokyo(),cx+.4,0,cz-.3,0,1.35));}
 const P=PH(g,['base','yoru','kabe','juji']);const W=[];const p=(k,...a)=>{const q=put(P[k],...a);W.push(q);return q;};g.add(far);
 const tn=new THREE.Group();for(let i=0;i<30;i++){const a=i/30*Math.PI*1.5-.9,r=rr(7.6,10.4),x=2.2+Math.cos(a)*r,z=-19+Math.sin(a)*r*.72;if(z>-11.0)continue;tn.add(place(tento(['#e0d4b8','#d8c8a8','#ece4d0'][i%3],['#b03028','#2f5a9a','#c8a03a'][i%3]),x,0,z,rr(-.4,.4),.75));}for(const [x,z] of [[9.2,-14.5],[8.6,-22],[3.2,-27],[-4,-26]])tn.add(place(hata('#c8302a'),x,0,z,0,1.6));far.add(tn);{const a=.26,z0=-12;far.rotation.x=a;far.position.set(0,z0*Math.sin(a),z0-z0*Math.cos(a));}
 const oka=k=>{const m=mesh(cyl(4.2,5.2,.9,22),M('#93a058'),0,-.45,-.5);P[k].add(m);};
 p('base','kil0',-.45,.55,HL-.9,1.52);p('base','emr0',.55,.5,HR+.9,1.52);p('base','tk',-1.45,-.3,-.2);p('base','tk0',1.5,-.4,.15);P.base.add(place(horse('white',1),-1.9,0,-1.3,.7,1.35),place(horse('bay'),2.0,0,-1.5,-.6,1.35));for(const [x,z] of [[-3.2,-3],[3.6,-3.6],[-4.6,-5]])P.base.add(place(pine(rr(1.6,2.2)),x,0,z));
 p('yoru','kil0',-.42,.65,HL-.4,1.52);p('yoru','emr0',.5,.65,HR+.45,1.52);{const s=p('yoru','tk0',1.4,-.35,HR+.4);}p('yoru','tk',-1.4,-.4,HL-.2);P.yoru.add(place(horse('white',1),-1.7,0,-1.6,2.4,1.35));P.yoru.add(stars(),moonM(15,22,-70,2.2));glowL(P.yoru,0,2.0,2.6,.7,9,'#ffc890');for(let i=0;i<22;i++){const a=i/22*Math.PI*1.5-.9,r=rr(7.4,10.2),z=-19+Math.sin(a)*r*.72;if(z>-10.5)continue;const f=mesh(sph(.13,6,5),new THREE.MeshBasicMaterial({color:'#ffb050'}),2.2+Math.cos(a)*r,.35,z,false);P.yoru.add(f);}
 {const q=P.kabe;for(let i=0;i<5;i++)q.add(place(jouB(2,1.0),-4+i*2,0,-1.1));bx(q,10,.12,3.4,'#c8b890',0,-.02,.4);q.add(place(touB(3.4,1.5),-2.7,0,-1.2),place(touB(3.4,1.5),2.8,0,-1.2));p('kabe','tum',-.12,.35,HR+1.2,1.46);{const c=put(q,'kod',.42,.6,HR+1.0,1.0);W.push(c);}p('kabe','tk0',-1.05,.1,HL-.5);p('kabe','tum2',1.2,.1,HR+.6);q.add(stars(),moonM(-14,21,-70,2.2));glowL(q,0,2.0,2.6,.75,9,'#ffc890');for(let i=0;i<9;i++){const f=mesh(sph(.09,6,5),new THREE.MeshBasicMaterial({color:'#ffb050'}),-3+i*.75,.9+i*.06+rr(-.05,.05),-26-i*1.2,false);q.add(f);}}
 p('juji','boj',-.5,.6,HL-.9,1.62);p('juji','ray',.55,.55,HR+.9,1.5);p('juji','ps',-1.5,-.4,-.1);p('juji','pb',1.5,-.4,.1);P.juji.add(place(hata('bo'),-1.0,0,-1.2,.1,1.8));
 for(const k of ['base','yoru','juji'])P[k].position.z=-2.6;
 const cams={base:[0,1.5,-3.2,-.25,1.5,8.2],yoru:[0,1.4,-2.6,.3,1.4,7.8],kabe:[0,.95,-.6,.3,.9,5.8],juji:[-.1,1.5,-3.2,.2,1.5,8.2]};return scRet({g,fog:['#dfe2c8',22,90],cams,on(v){const k=P[v]?v:'base';for(const q in P)vis(P[q],q===k);const n=k==='yoru'||k==='kabe';vis(far,k!=='kabe');vis(tn,k!=='kabe');vis(sN,n);vis(sD,!n);sun.intensity=n?.3:.9;sun.color.set(n?'#9ab0f0':'#fff2d6');const f=n?'#182038':'#dfe2c8';this.fog=[f,n?12:22,n?60:90];if(scene.fog&&cur===this)scene.fog.color.set(f);},update(t){step(W,t,1.7,.007);}});}""","roum:scRoum,mal:scMal,nik:scNik")
mapv(R=""" R.rum=grp();R.rum.add(hring(29.72,40.43,'#6af0d8',1.2));
 R.mou=grp(route([[29.9,40.35],[32.6,39.9],[35.6,39.3],[37.9,38.5]],tea(),.13));R.mou.add(hring(38.31,38.35,'#ffd25a',1.0));
 R.kaer=grp(route([[37.9,38.55],[35.6,39.5],[32.6,40.15],[30.2,40.45]],tea(),.16));R.kaer.add(hring(29.72,40.43,'#ffd25a',1.1));
 R.hiku=grp(route([[29.75,40.3],[30.1,39.95],[30.6,39.75]],tea(),.06));R.hiku.add(hring(29.72,40.43,'#ffd25a',.6));""",
labels="L('ニカイア',29.6,39.6,'big',.3,'rum'),L('コンスタンティノープル',30.3,41.75,'hl',.3,'rum'),L('ルーム・セルジューク朝',31.6,38.5,'pv',.3,'rum'),L('ニカイア',30.0,41.1,'hl',.3,'mou|kaer'),L('マラティヤ',37.8,37.6,'big',.3,'mou|kaer'),L('ダニシュメンド朝',36.4,40.4,'pv',.3,'mou'),L('ニカイア',29.7,40.72,'big',.15,'hiku'),L('東の山へ',30.7,39.55,'hl',.15,'hiku')",
cam="rum:cm(31,39.6,22,9),mou:cm(34,39.3,30,11),kaer:cm(34,39.3,30,11),hiku:cm(30.0,40.15,9,4)",pan="mou:[cm(31.2,39.6,20,8),cm(36.6,38.9,20,8)],kaer:[cm(36.6,38.9,20,8),cm(31.2,39.8,20,8)]",tex="rum:'aft',mou:'aft',kaer:'aft',hiku:'aft'")
por(r""" kilij:svgP(kao('#d8a67a',23,29)+taka('#1f6a62')+mayu(2,3.2,'#1c1410')+me2('#5a3a20',76,1.15)+hana()+kuti(0)+`<path d="M56 101 q14 5 28 0" stroke="#1c1410" stroke-width="0" fill="none"/>`+turb('#f4efe2')),
 kilij_k:svgP(kao('#d8a67a',23,29)+kusS('#1f6a62','#a8342a')+mayu(3,3.2,'#1c1410')+me2('#5a3a20',76,1.1)+hana()+kuti(0)+`<path d="M44 52 C46 34 60 18 70 4 C80 18 94 34 96 52Z" fill="#d8b458"/><path d="M38 60 Q70 44 102 60 L100 50 Q70 34 40 50Z" fill="#6a4c34"/>`),
 tuma:svgP(`<path d="M34 60 C30 26 54 18 70 18 C86 18 110 26 106 60 C112 92 112 112 114 132 L26 132 C28 112 28 92 34 60Z" fill="#f0e4c8"/>`+kao('#e0b48c',21,27)+kinu('#2a7a6a','#e8c46a')+kamiS('#1c1410')+mayu(1,2.2,'#1c1410')+me2('#4a3020',77,1.2)+hana(79)+kuti(0)+`<path d="M40 62 C38 34 56 26 70 26 C84 26 102 34 100 62 C96 46 84 40 70 40 C56 40 44 46 40 62Z" fill="#f0e4c8"/><path d="M45 50 Q70 32 95 50" stroke="#e8c46a" stroke-width="3" fill="none"/>`),
 emir:svgP(kao('#c89468',24,31)+kusS('#3a4a8a','#3a4a8a')+mayu(3,3.6,'#3a3028')+me(75,.95)+hana()+siwa+kuti(-1)+hige('#3a3028',3)+`<path d="M44 52 C46 34 60 18 70 4 C80 18 94 34 96 52Z" fill="#8a929a"/><path d="M38 60 Q70 44 102 60 L100 50 Q70 34 40 50Z" fill="#4a3a2c"/>`),
 danis:svgP(kao('#c89468',24,31)+taka('#8a3a2a','#d8b860')+mayu(1,3.6,'#4a4038')+me(76,.95)+hana()+siwa+kuti(1)+hige('#5a5048',3)+turb('#e8d8b0')),
 tukai:svgP(kao('#cf9a6c',23,30)+humei('#a8845a','#7a4a3a')+kamiS('#241812','bowl')+mayu(4,3,'#241812')+me(77,1.1)+hana()+kuti(-1)+hige('#241812',1))""",
"kilij:'クルチ・アルスラーン',kilij_k:'クルチ・アルスラーン',tuma:'スルタンの妻',emir:'スルタンの将軍',danis:'ダニシュメンド',tukai:'使いの者'")
yomi("人質:ひとじち 君主:くんしゅ 降伏:こうふく 大軍:たいぐん 縄:なわ 南の門:みなみのもん 見くびって:みくびって 仲直り:なかなおり 湖:みずうみ")
people(""" kilij:{n:'クルチ・アルスラーン1世',y:'Kılıç Arslan',k:'ニカイアを都とするルーム・セルジューク朝のスルタン',t:'名前は「剣のライオン」という意味。父のスライマーンが戦死したあと、人質として東の都ですごし、もどって父の国をついだ。生まれた年ははっきりしないが、このとき、まだ20歳になっていなかったとみられる。',ch:5,col:'#3fc0a8'},
 tuma:{n:'スルタンの妻',y:'つま',k:'クルチ・アルスラーンの妻',t:'エーゲ海で船の軍をひきいた、チャカという人の娘。子どもたちとニカイアにのこっていた。のちの時代にはアイシェという名で伝えられるが、当時の本に名前は出てこない。',ch:5,col:'#3fc0a8'},
 danis:{n:'ダニシュメンド',y:'Danişmend',k:'小アジアの東に国をたてたトルコ系の君主',t:'クルチ・アルスラーンと、マラティヤの町をめぐって争っていた。十字軍が来ると、いっしょに戦うことになる。このあとの章で、ボエモンとも深くかかわる一族である。',ch:5,col:'#3fc0a8'}""")
chart(""" {h:960,nodes:{suley:[255,60],kilij:[210,300],tuma:[65,480],danis:[295,480],alexios:[65,110],raymond:[180,700],boemon:[180,870]},rels:[
  {a:'suley',b:'kilij',l:'父と息子',ev:'hito',t:'第2章でアレクシオスに兵を貸したスライマーンの息子が、クルチ・アルスラーンである。'},
  {a:'kilij',b:'tuma',l:'夫婦',m:.55,ev:'rusu',t:'スルタンが東へ出かけたとき、妻と子どもたちと宝は、ニカイアにのこっていた。'},
  {a:'kilij',b:'danis',l:'争いから協力へ',m:.55,ev:'sirase',t:'同じトルコ系で、同じイスラム教を信じる国どうしでも、土地をめぐって争っていた。'},
  {a:'alexios',b:'kilij',l:'となりの国',m:.55,ev:'tori',t:'争うこともあれば、約束をむすぶこともあった。ニカイアは、コンスタンティノープルから100キロほどしかはなれていない。'},
  {a:'kilij',b:'raymond',l:'南の門の戦い',m:.5,ev:'minami',t:'レーモンの軍が着いたばかりのところへ、スルタンの軍が攻めかかった。'},
  {a:'raymond',b:'boemon',l:'ともに町をかこむ',ev:'minami',t:'ボエモンは町の北側に陣をはっていた。'}]}""")
events(""" {id:'hito',ch:5,y:'1086年〜1092年',n:'人質の少年',img:'roum:hito',t:'父スライマーンが戦死すると、息子のクルチ・アルスラーンは、大きなセルジューク朝の都イスファハーン（いまのイラン）へ送られた。1092年にそのスルタンがなくなると、もどって、ニカイアで父の国をついだ。'},
 {id:'tori',ch:5,y:'1096年 10月',n:'民衆の軍をやぶる',img:'roum',t:'第3章の、隠者ピエールについてきた民衆の軍を、ニカイアの近くで待ちぶせてやぶった。勝ち方があまりに楽だったので、つぎに来る軍も同じだろうと考えてしまったといわれる。'},
 {id:'rusu',ch:5,y:'1097年 春',n:'るすの都',img:'roum:wakare',t:'スルタンは、東のマラティヤの町をめぐって、ダニシュメンド朝と争っていた。妻と子と宝をニカイアにのこしていたことは、敵をあまりおそれていなかったことをしめしている。'},
 {id:'sirase',ch:5,y:'1097年 5月',n:'ニカイアへせまる大軍',img:'mal:tukai',t:'十字軍は5月の初めから町に集まり、14日ごろに包囲をはじめた。スルタンは、ダニシュメンド朝との争いをやめて、いそいで引き返した。'},
 {id:'minami',ch:5,y:'1097年 5月',n:'南の門の戦い',img:'nik',b:1,t:'スルタンは、まだ敵の少ない南の門をねらった。ところが、ちょうどその朝にレーモンの軍が着き、ゴドフロワたちもかけつけた。戦いは夜まで続いた。日づけは、16日とも21日ともいわれる。スルタンの兵は、とらえた敵をしばる縄を持ってきていたという。'},
 {id:'makase',ch:5,y:'1097年 5月',n:'町へのことづけ',img:'nik:yoru',t:'スルタンは町の人びとに「これからは、いちばんよいと思うようにせよ」と伝えて去ったと、アンナの本に書かれている。皇帝に降伏してもよい、という意味にもとれる。'}""")
story(r"""const CH5=[
 {bg:'map:rum',tag:['1097年 春','小アジア'],note:'ルーム：「ローマ」の意味',t:'ボエモンたちが向かうニカイアは、トルコ系の人びとの国、ルーム・セルジューク朝の都である。この章は、そのあるじの側から見ていこう。'},
 {bg:'roum:hito',tag:['1086年','イスファハーン（いまのイラン）'],pp:['kilij'],ev:'hito',sp:'kilij',note:'人質：約束のしるしにあずけられる人',t:'父スライマーンが戦いでなくなると、子どもだったわたしは、遠い東の都へ、人質として送られた。'},
 {bg:'roum:hito',sp:'kilij',t:'6年たって、わたしをとらえていた大スルタンがなくなった。わたしは馬にとびのり、西をめざした。父のたてた都へ、帰るために。'},
 {bg:'roum',tag:['1096年 秋','ニカイアの宮殿'],ev:'tori',sp:'emir',right:1,t:'陛下。西から来た民衆の軍は、もう、どこにもおりません。剣の持ち方も知らない者ばかりでした。'},
 {bg:'roum',sp:'kilij',t:'国をついで4年。東のことで手いっぱいなのに、西からも客が来るとはな。……まあ、あの程度なら、心配はいるまい。'},
 {bg:'roum:wakare',tag:['1097年 春','ニカイアの宮殿'],pp:['tuma'],ev:'rusu',sp:'tuma',right:1,t:'また、東へ行かれるのですね。海のむこうに、べつの軍が集まっているといううわさですが……。'},
 {bg:'roum:wakare',sp:'kilij',t:'去年の者たちと同じだろう。この町には、高い城壁と、大きな湖がある。あなたと子どもたちには、ここが、いちばん安全だ。'},
 {bg:'map:mou',tag:['1097年 春','ニカイアからマラティヤへ'],pp:['danis'],t:'スルタンがめざしたのは、東の町マラティヤ。同じトルコ系の国、ダニシュメンド朝と、この町をめぐって争っていた。'},
 {bg:'mal',tag:['1097年 春','マラティヤの前の陣'],sp:'emir',right:1,t:'あとひとおしで、町は門を開きますぞ。ダニシュメンドの軍も、すぐそこまで来ておりますが。'},
 {bg:'mal:tukai',tag:['1097年 5月の初め','マラティヤの前の陣 夜'],ev:'sirase',sp:'tukai',right:1,t:'陛下！ ニカイアが……ニカイアに、大軍がせまっています！'},
 {bg:'mal:tukai',sp:'tukai',right:1,t:'去年とは、まるでちがいます。鉄のよろいを着た騎士が、数えきれないほど……！ 町では、お妃さまも、お子さまも、お帰りを待っておられます！'},
 {bg:'mal:tukai',sp:'kilij_k',t:'……見くびっていたのは、わたしだ。馬を集めろ。夜が明ける前に、立つぞ！'},
 {bg:'mal:dan',tag:['1097年 5月','マラティヤの近く'],sp:'danis',right:1,t:'町の取り合いは、いつでもできる。帰る所がなくなっては、争いもできまい。……早く行ってやれ、若いの。'},
 {bg:'mal:hasi',tag:['1097年 5月','西へ'],t:'二人は争いをやめ、スルタンは西へとって返した。都までは、まっすぐでもおよそ800キロ。東京から広島よりも遠い。'},
 {bg:'nik',tag:['1097年 5月','ニカイアの南の山'],sp:'emir',right:1,t:'なんという数だ……。北も、東も、天幕でうまっております。'},
 {bg:'nik',sp:'kilij_k',t:'だが、南の門の前だけは、まだあいている。あそこから町へ入り、中の兵と力を合わせるのだ。……待っていてくれ。いま行く。'}
];
const B5=[
 {t:'夜が明けた。山をかけおりたスルタンの目に、見なれない旗がうつった。南の門の前に、新しい軍が着いたばかりだったのだ。'},
 {sp:'raymond',right:1,t:'荷物はあとだ！ 山から敵が来るぞ。武器を取れ！'},
 {sp:'kilij_k',t:'まだ陣はできていない。いまなら、つきぬけられる。門へ向かえ！'}
];
const VIP5=[
 {sp:'kilij_k',t:'わたしだ！ 帰ってきたぞ！'},
 {sp:'tuma',right:1,t:'陛下！ あの旗は、陛下です！ ……ああ、でも、いま門を開けたら、敵もいっしょに入ってきてしまう！'},
 {t:'そのとき、東のほうから、角笛の音がひびいた。ゴドフロワたちの軍が、助けにかけつけたのだ。'},
 {sp:'emir',t:'陛下、これ以上は、とりかこまれます！ 陛下がたおれたら、町どころか、国がなくなりますぞ！'},
 {sp:'kilij_k',right:1,t:'門は、すぐそこなのだぞ！ ……くっ……。'},
 {t:'ここからは、引きあげる戦い。クルチ・アルスラーン（金の輪）を、右下の「山への道」まで進めよう。'}
];
const OSO5=[{t:'東のほうから、角笛の音がひびいた。ゴドフロワたちの軍が、助けにかけつけてくる。'},{sp:'emir',t:'敵がふえていきます。門へ行くなら、もう待てませんぞ！'}];
const DU5=[{sp:'raymond',t:'おまえが、この町のあるじか。ずいぶん若いな。'},{sp:'kilij_k',right:1,t:'そこをどけ！ わたしの家族が、中にいるのだ！'}];
const EXIT5=[{sp:'kilij_k',t:'……ゆるせ。かならず、もう一度……。'},{t:'スルタンの軍は、日がくれるころ、山の中へ引きあげていった。'}];
const POST5=[
 {bg:'nik:yoru',tag:['1097年 5月','ニカイアの南の山 夜'],ev:'minami',bgm:'off',t:'戦いは、夜まで続いた。スルタンの軍も、十字軍も、多くの兵を失った。'},
 {bg:'nik:yoru',bgm:'off',sp:'emir',right:1,t:'兵たちは、とらえた敵をしばる縄まで持ってきていたのです。それほど、かんたんに勝てると思っておりました……。'},
 {bg:'nik:yoru',ev:'makase',bgm:'off',sp:'kilij',t:'町の者に、ことづけを。……これからは、いちばんよいと思うようにせよ、と。わたしを待って、うえることはない。'},
 {bg:'nik:kabe',tag:['その夜','ニカイアの城壁の上'],bgm:'off',sp:'tuma',t:'……火が、遠くなっていく。泣かないのよ。父上は、わたしたちを見すてたのではないの。'},
 {bg:'map:hiku',tag:['1097年 5月','東へ'],t:'のこされた家族は、町とともに、十字軍にかこまれたままになった。スルタンは東へもどり、新しい軍を集めはじめる。'},
 {bg:'mal:dan',tag:['1097年 6月','小アジアの東'],sp:'kilij',t:'あの騎士たちに、正面から当たってはならない。広い野で、馬と弓で戦うのだ。……どうか、力を貸してほしい。'},
 {bg:'mal:dan',sp:'danis',right:1,t:'よかろう。西から来た者たちは、わしらの土地も通るのだろうからな。'},
 {bg:'nik:juji',tag:['1097年 6月','ニカイアをかこむ陣'],sp:'boemon_j',t:'おかしいと思わないか。これだけかこんでいるのに、町の者は、少しもうえていない。……あの湖だ。'}
];""")
battle(r"""/* ---------- 第5章 ニカイア：門の前まで進み、そのあと山へ引きあげる ---------- */
const MAPNK=['QQQGGQQQ','RPzzzzPP','RPPPPPPP','RRPPPPPP','RPPoPPFP','PPPPPPPP','FPPPPPPP','FPPPPPFP','PPPPPPPu','FFPPPPPu'];
function mkUnitsNK(){
 const R=o=>bu(Object.assign({side:'r',ban:'se',cav:1},o)),E=o=>bu(Object.assign({side:'e'},o)),T=(id,col,x,y)=>R({id,name:'騎馬の弓兵',sk:'tk',col,x,y,mhp:22,atk:7,def:4,mov:5,pila:4,sling:true,um:1}),I=(id,sk,x,y)=>E({id,name:'十字軍の歩兵',sk,x,y,mhp:16,atk:6,def:3,mov:3,shield:false,mode:'wait'});
 const a=[R({id:'hero',ld:1,big:1,name:'クルチ・アルスラーン',sk:'kil',col:'white',deco:1,x:4,y:8,mhp:34,atk:9,def:6,mov:5}),R({id:'em',name:'スルタンの将軍',sk:'emr',col:'black',deco:1,x:3,y:7,mhp:28,atk:9,def:5,mov:5}),
  T('t1','bay',1,7),T('t2','dun',2,8),T('t3','chest',5,7),T('t4','grey',3,9),R({id:'s1',name:'騎馬の槍兵',sk:'tk0',col:'bay',x:2,y:6,mhp:24,atk:8,def:4,mov:5}),R({id:'s2',name:'騎馬の槍兵',sk:'tk0',col:'black',x:4,y:6,mhp:24,atk:8,def:4,mov:5}),
  E({id:'ra',name:'レーモン',sk:'ray2',cav:1,lan:1,ld:1,big:1,deco:1,col:'grey',ban:'ro',x:4,y:2,mhp:32,atk:8,def:5,mov:4,mode:'wait'}),I('i1','ps',2,3),I('i2','pb',3,3),I('i3','ps',5,3),I('i4','pb',6,3),
  E({id:'k1',name:'十字軍の騎士',sk:'pk',cav:1,lan:1,col:'bay',x:1,y:2,mhp:20,atk:8,def:4,mov:4,mode:'wait'}),E({id:'k2',name:'十字軍の騎士',sk:'pk',cav:1,lan:1,col:'dun',x:6,y:2,mhp:20,atk:8,def:4,mov:4,mode:'wait'}),E({id:'x1',name:'弩の兵',sk:'gen',x:5,y:2,mhp:14,atk:6,def:3,mov:3,mode:'hold'})];
 a.forEach(u=>{u.hp=u.mhp;u.done=false;u.gone=false;});return a;
}
async function onVip5(){
 S.busy=true;await talk(VIP5);const h=U.find(u=>u.id==='hero');h.vip=1;F.band=[7,7,8,9,'#ffd25a'];
 if(!F.kyuen)kyuenNK();
 U.forEach(e=>{if(e.side==='e'&&!e.gone&&e.mode==='wait')e.mode='atk';});S.busy=false;render();drawHL();
}
function kyuenNK(){F.kyuen=1;
 const E=o=>Object.assign({side:'e',pila:0,mode:'atk',shield:false},o);
 spawnU(E({id:'go',name:'ゴドフロワ',sk:'god2',ban:'ro',cav:1,lan:1,big:1,deco:1,col:'white',x:7,y:2,mhp:34,atk:8,def:5,mov:4}),[[7,1],[7,3],[6,1]]);
 spawnU(E({id:'g1',name:'新手の騎士',sk:'pk',cav:1,lan:1,col:'black',x:7,y:3,mhp:24,atk:8,def:5,mov:4}),[[7,1],[7,2],[6,1]]);spawnU(E({id:'g2',name:'新手の歩兵',sk:'ps',x:7,y:5,mhp:20,atk:7,def:4,mov:3}),[[7,4],[7,6],[6,5]]);
}
async function turnNK(){const t=F.turn;if(t===9&&!F.kyuen){S.busy=true;await talk(OSO5);kyuenNK();S.busy=false;}if(t===9)U.forEach(u=>{if(u.side==='e'&&!u.gone&&u.mode!=='atk')u.mode='atk';});
 if(t>=11&&t%2===1&&t<=21){const E=(id,sk,cv,x,y)=>({id,name:cv?'新手の騎士':'新手の歩兵',sk,cav:cv,lan:cv,col:'bay',side:'e',pila:0,mode:'atk',shield:false,x,y,mhp:26,atk:9,def:5,mov:4});spawnU(E('n'+t,'pk',1,7,2),[[7,1],[7,3],[6,1]]);spawnU(E('m'+t,'ps',0,7,4),[[7,5],[6,4]]);}
 if(t===3)for(const u of U.filter(u=>['k1','k2'].includes(u.id)&&!u.gone&&u.mode==='wait')){u.mode='atk';pop(u,'進め！','r');}if(t===6)for(const u of U.filter(u=>u.side==='e'&&!u.gone&&u.mode==='wait')){u.mode='atk';pop(u,'進め！','r');}render();}
function decorNK(g){const np=o=>o.traverse(q=>q.userData.noPick=1),ad=(o,x,y,z,r=0,s=1)=>{place(o,x,y,z,r,s);np(o);g.add(o);return o;};
 for(let i=0;i<36;i++){const s=i%2?1:-1,z=rr(s<0?0:-H/2,H/2+3);ad(rnd()<.35?pine(rr(1.2,1.8)):zoki(rr(1.2,1.9)),s*rr(W/2+.8,W/2+8),0,z);}
 {const w=water(16,26,'#4a90b8');w.position.set(-W/2-7.45,.03,-H/2-4);np(w);g.add(w);}
 const z0=-H/2+.5;for(let i=-3;i<=11;i++){if(i===3||i===4)continue;ad(jouB(1,1.7),i-3.5,0,z0);}ad(monB2(2),0,0,z0);for(const x of [-7,-3.9,-1.6,1.6,3.9,7])ad(touB(2.5,.95),x,0,z0-.1);
 for(let i=0;i<17;i++)ad(ishi(i%4),-6+(i%6)*2.4+rr(-.3,.3),0,z0-1.9-Math.floor(i/6)*2.0,rr(-.3,.3),1.15);ad(dokyo(),1.4,0,z0-4.6,0,1.5);ad(hata('se'),-1.0,1.6,z0-.6,0,1.1);ad(hata('se'),1.0,1.6,z0-.6,0,1.1);
 for(const [x,z,c] of [[5.4,-3.2,'#b03028'],[6.3,-1.9,'#2f5a9a'],[7.4,-3.6,'#c8a03a'],[5.8,-4.3,'#a89a7a']])ad(tento('#e0d4b8',c),x,0,z,0,1.0);
 for(let y=0;y<H;y++)for(let x=0;x<W;x++){const c=MAP[y][x],p=wp(x,y);if(c==='o')for(let k=0;k<3;k++){const b=mesh(box(.2,.14,.16),M('#8a6238'),p.x+rr(-.28,.28),.1,p.z+rr(-.28,.28));b.rotation.y=rnd()*3;np(b);g.add(b);}}
 hillAt(g,9,7.5,5,3.2,'#94a05a',1);hillAt(g,5,10.5,5,2.6,'#94a05a',.7);}""",
r""" nikaia:{id:'nikaia',pside:'スルタンの軍',name:'ニカイア　南の門',era:'1097年5月',par:8,map:MAPNK,pre:B5,units:mkUnitsNK,decor:decorNK,onTurn:turnNK,strip:true,gcol:'#93a058',needCapt:true,flee:true,minR:.15,winH:'引きあげた',eauraT:'大将のはげまし',
  vipAt:'u',vipWho:'hero',onVip:onVip5,vipLose:'クルチ・アルスラーンが退いた',fallT:EXIT5,duel:[['ra','hero',DU5]],
  tn:{P:'野',z:'南の門の前',Q:'城壁',G:'南の門（とじている）',u:'山への道',R:'湖',o:'おろしたばかりの荷物',F:'林',H:'丘'},tx:{z:'クルチ・アルスラーンが、ここまで進む',u:'門の前に着いたあと、ここへのがれる'},top:{P:['#a0a65e','#9ba159'],z:['#e8c878','#e2c272'],F:['#6a8242','#6e8646'],o:['#b0a070','#aa9a6a'],H:['#a8a860','#a2a25a'],Q:['#c8b890','#c2b28a'],G:['#a8906a','#a38b65'],R:['#4a90b8','#468ab2']},
  note:'まず、<b>クルチ・アルスラーン</b>（金の輪）が、門の前（黄色いマス）まで進む。すると敵の助けが来るので、こんどは右下の「<b>山への道</b>」まで引きあげる。騎馬の弓兵は、2マス先から矢を射て、敵の騎馬の足をおそくできる。敵の騎士は、<b>3マス以上走ってくると強い</b>ので、近くで足を止めよう。',
  goal:['クルチ・アルスラーンが門の前に着いたあと、「山への道」までのがれる','クルチ・アルスラーン（金の輪）が退く'],
  fail:{unrest:{msg:'山へはのがれたものの、のこった兵はわずかだった。これでは、つぎの戦いができない。',hist:'スルタンの軍は多くの兵を失ったが、それでも大部分は山へのがれ、つぎの戦いにそなえることができた。',lines:[{bg:'nik:yoru',tag:['','ニカイアの南の山'],sp:'emir',t:'陛下、兵がほとんどのこっておりません……。'}]},senate:{title:'まわりをかこまれた',msg:'戦いが長引くあいだに、十字軍のほかの軍も集まり、山への道をふさがれてしまった。',hist:'町のまわりには、つぎつぎに新しい軍が着いていた。南の門があいていたのは、ほんのわずかな間だった。',lines:[{bg:'nik',tag:['','ニカイアの南の山'],sp:'emir',t:'道が、ふさがれました……。もっと早く、引きあげるべきでした。'}]}}}""",
"nikaia:'弓兵は、敵のとなりに行かず、2マスはなれて矢を射よう。門の前へ行くのは、まわりの敵をへらしてから。着いたあとは、ほかの部隊が追っ手の前に立ち、クルチ・アルスラーンを先に山へ行かせる。'")
chapter("next:'つぎの章：帰ってきたスルタン","{short:'第5章',sub:'第5章',name:'帰ってきたスルタン',year:'1097年 5月',from:'map:nik',pre:CH5,battle:'nikaia',post:POST5,\n  did:'クルチ・アルスラーンは、かこまれた都と家族を助けに帰ってきたが、門の前でおし返され、山へ引きあげた。',\n  learn:'十字軍が来たとき、小アジアや西アジアの国ぐには、たがいに争っていて、力を合わせることができなかった。一度かんたんに勝ったことが、つぎの相手を見くびる原因にもなった。スルタンはこの負けから学び、戦い方を変えていく。',\n  next:'つぎの章：湖の町ニカイア（準備中）'}")
lib.save()
