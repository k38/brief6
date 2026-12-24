# 第15章「エルサレム」（タンクレードが主役。作業：攻城塔を、どうやって城壁へ寄せる？＋戦い：塔を守って城壁へ。「勝利」は出さない）
import sys;sys.path.insert(0,'chapters')
import lib;from lib import *
kn(""" egs:{c:'#e8e0cc',m:'#7a8a9a',md:'#5e6c7a',lam:1,hl:'turk',w:'spear',sh:'round',sc:'#2a4a8a',s2:'#e8c458',be:1,hr:'#1c1410',sk:'#b8845a'},                 /* ファーティマ朝の兵 */
 egs2:{c:'#2a4a8a',m:'#7a8a9a',md:'#5e6c7a',lam:1,hl:'turk',w:'sword',sh:'round',sc:'#e8e0cc',s2:'#2a4a8a',be:1,hr:'#1c1410',sk:'#8a5a3c'}""")
nb("""ift:{c:'#f0ece0',f:'#2a4a8a',hr:'#8a8078',hat:'turb',hc:'#f4efe2',be:2,sk:'#c08a5c'}""")
ht("""gen0:{c:'#b8503a',h:'#e8dcc0',hr:'#6a4a2e',be:2}""")
scene(r"""/* 攻城塔。jouE=エルサレムの石の城壁 haE=平らな屋根の家 iwaD=岩のドーム */
function koutou(mt){return baked('koutou',()=>{const g=new THREE.Group();for(const x of [-.5,.5])for(const z of [-.5,.5])bx(g,.11,3.0,.11,'#6a4a2c',x,1.6,z);for(const y of [.35,1.2,2.05,2.9])bx(g,1.2,.08,1.2,'#8a6240',0,y,0);for(let j=0;j<3;j++){bx(g,1.16,.74,.05,['#a8845a','#8a5a3a','#a07a50'][j],0,.8+j*.85,-.55);for(const s of [-1,1]){bx(g,.05,.74,1.0,['#9a7650','#8a5a3a','#947048'][j],s*.56,.8+j*.85,0);}}for(let i=0;i<4;i++)bx(g,.22,.3,.06,'#9a7650',-.42+i*.28,3.1,-.55);bx(g,.95,1.0,.07,'#b08a5a',0,3.35,-.62,.18);for(const x of [-.62,.62])for(const z of [-.4,.4]){const w=mesh(cyl(.25,.25,.1,12),M('#4a3422'),x,.25,z);w.rotation.z=Math.PI/2;g.add(w);}for(let i=0;i<9;i++)bx(g,.5,.04,.04,'#6a4a2c',0,.4+i*.28,.58);return g;},mt);}
function jouE(l=2,h=1.8){return baked(`je${l},${h}`,()=>{const g=new THREE.Group(),c='#e2d2a8';bx(g,l,h,.4,c,0,h/2,0);for(let y=.28,j=0;y<h-.05;y+=.3,j++)for(let i=0;i<l/.5;i++)bx(g,.46,.03,.41,'#c8b688',-l/2+.25+i*.5+(j%2?.1:-.05),y,0);const n=Math.round(l/.4);for(let i=0;i<n;i++)bx(g,l/n*.58,.22,.16,c,-l/2+l*(i+.5)/n,h+.11,.12);return g;});}
function touE(h=2.8,w=1){return baked(`te${h},${w}`,()=>{const g=new THREE.Group(),c='#dccba0';bx(g,w,h,w,c,0,h/2,0);for(let y=.3;y<h-.1;y+=.34)bx(g,w+.012,.03,w+.012,'#c0ae80',0,y,0);bx(g,w+.12,.07,w+.12,'#cbb98c',0,h,0);for(const [x,z] of [[-.38,.44],[0,.44],[.38,.44],[-.38,-.44],[.38,-.44],[.44,0],[-.44,0]])bx(g,w*.24,.2,w*.2,c,x*w,h+.13,z*w);bx(g,.1,.26,.03,'#3a3228',0,h*.7,w/2+.01);return g;});}
function haE(v=0){return baked('hae'+v,()=>{const g=new THREE.Group(),c=['#ece0c0','#e2d2ac','#f0e6ca','#d8c8a0'][v%4],h=[.8,1.2,.95,.7][v%4];bx(g,1,h,.9,c,0,h/2,0);bx(g,1.05,.1,.95,'#cdbc92',0,h,0);if(v%2===0){const d=mesh(geo('hed',()=>new THREE.SphereGeometry(.34,12,6,0,Math.PI*2,0,Math.PI/2)),M('#efe4c6'),0,h+.04,0);g.add(d);}else bx(g,.4,.34,.4,c,.22,h+.2,-.15);bx(g,.22,.44,.03,'#5a4632',-.2,.22,.455);bx(g,.16,.2,.03,'#3a3228',.24,h*.62,.455);return g;});}
function iwaD(){return baked('iwad',()=>{const g=new THREE.Group();cy(g,1.5,1.5,.9,'#8ab0a8',0,.45,0,0,0,0,8);cy(g,1.54,1.54,.1,'#e8dcb8',0,.92,0,0,0,0,8);cy(g,.78,.78,.5,'#7aa49c',0,1.2,0,0,0,0,16);const d=mesh(geo('iwd',()=>new THREE.SphereGeometry(.84,18,9,0,Math.PI*2,0,Math.PI/2)),M('#e8b838'),0,1.42,0);d.scale.y=1.05;g.add(d);cy(g,.02,.02,.3,'#e8b838',0,2.4,0,0,0,0,5);return g;});}
function erMachi(){const g=new THREE.Group();const t=new THREE.Mesh(new THREE.PlaneGeometry(26,14).rotateX(-Math.PI/2),M('#cdbd90'));t.position.set(0,.9,-19);t.rotation.x=.28;g.add(t);for(let i=0;i<10;i++)g.add(place(jouE(2.6,2.0),-11.7+i*2.6,0,-12));for(const x of [-9.1,-3.9,1.3,6.5,11.7])g.add(place(touE(2.9,1.2),x,0,-11.9));for(let i=0;i<46;i++){const r=Math.floor(i/12),z=-13.8-r*2.0;g.add(place(haE(i%4),-10.6+(i%12)*1.95+rr(-.3,.3),.42+r*.62,z,rr(-.2,.2),rr(1.0,1.4)));}g.add(place(iwaD(),-3.0,1.5,-16.6,.2,1.3));{const c=new THREE.Group();bx(c,2.2,1.1,1.6,'#e2d2ac',0,.55,0);dome(c,0,1.1,0,.6,'#b8b0a0');bx(c,.6,2.0,.6,'#dccba0',-1.3,1.0,.4);place(c,4.6,1.3,-17.6);g.add(c);}return g;}
/* エルサレム。base=丘から見る聖なる町 kabe=城壁の上の総督 mizu=水のない陣 hora=ほら穴の材木 fune=船をほどく kumi=塔を組む（作業） gyo=はだしの行列 machi=だれもいない通り yane=屋根の上の旗 daud=町を出る総督 inori=聖墳墓教会 oka=夕方の丘 */
function scEru(){seed=1151;const g=new THREE.Group();const sD=sky('#6aaade','#f4ead0','#c8b888'),sN=sky('#0a1024','#28305a','#141210'),sE=sky('#6a6a98','#f4b880','#9a8460');g.add(sD,sN,sE);const sun=dayL(g);const gd=new THREE.Group();flatGround(gd,'#b4a272');g.add(gd);
 const P=PH(g,['base','kabe','mizu','hora','fune','kumi','gyo','machi','yane','daud','inori','oka']);const W=[],K=[];const p=(k,...a)=>{const q=put(P[k],...a);W.push(q);return q;};const hi=(k,x,z,s=.9)=>{const q=kagari(s);place(q,x,0,z);P[k].add(q);K.push(q.userData.f);};const oli=(k,x,z,s=1)=>{const q=new THREE.Group();cy(q,.05,.08,.6,'#7a6648',0,.3,0,0,0,.1,6);for(const [a,b,c] of [[0,.85,0],[-.25,.72,.08],[.25,.74,-.06]])sp(q,.3,'#8a9a68',a,b,c,1,.75,1);place(q,x,0,z,rr(0,3),s);P[k].add(q);};
 for(const k of ['base','oka']){const m=erMachi();m.position.set(1.6,-2.6,1.2);P[k].add(m);for(let i=0;i<7;i++)P[k].add(place(mountain(rr(7,11),rr(2,4),false,'#c0b088'),-26+i*9,-1.6,rr(-50,-40)));const f=mesh(new THREE.PlaneGeometry(90,60).rotateX(-Math.PI/2),M('#b4a272'),0,-2.6,-31,false);P[k].add(f);const h=mesh(cyl(6.4,9.6,2.6,20),M('#ac9a6a'),0,-1.3,3.2);P[k].add(h);}
 p('base','tanj',-.62,.4,Math.PI+.35-Math.PI,1.52);p('base','gr',.62,.5,-.2,1.46);for(const [k,x,z] of [['w1',-.1,-.7],['ps',.95,-.6],['pb',-1.35,-.5],['w2',1.5,-.1]]){const q=p('base',k,x,z,rr(-.1,.1),1.4);q.rotation.x=0;}
 {const q=P.kabe;bx(q,14,.14,5.4,'#b8a882',0,-.02,1.4);for(let i=0;i<7;i++)q.add(place(jouE(2,1.0),-6+i*2,0,-1.2,Math.PI));for(const x of [-3.1,3.1])q.add(place(touE(3.0,1.5),x,0,-1.3));const f=mesh(new THREE.PlaneGeometry(90,60).rotateX(-Math.PI/2),M('#b4a272'),0,-1.4,-32,false);q.add(f);for(let i=0;i<26;i++){q.add(place(tento('#e8dcc0',['#c8a03a','#2f5a4a','#b03028'][i%3]),rr(-11,11),-1.4,rr(-26,-11),0,.85));}for(let i=0;i<8;i++)q.add(place(mountain(rr(7,11),rr(2,4),false,'#c0b088'),-28+i*8,-1.4,rr(-54,-44)));p('kabe','ift',-.55,.5,HL-.5,1.5);p('kabe','egs2',.6,.5,HR+.5,1.48);p('kabe','egs',1.45,-.35,.1);p('kabe','egs',-1.45,-.4,-.1);}
 {const q=P.mizu;for(const [x,z,c] of [[-2.3,-2.8,'#2a7a4a'],[2.3,-3.0,'#c8a03a'],[0,-5.2,'#7a2030']])q.add(place(tento('#e8dcc0',c),x,0,z,0,1.7));for(let i=0;i<9;i++)q.add(place(jouE(2.6,2),-10.4+i*2.6,0,-17));{const w=new THREE.Group();for(let i=0;i<10;i++){const a=i/10*Math.PI*2;bx(w,.36,.4,.2,i%2?'#cbb98c':'#bcaa7c',Math.sin(a)*.6,.2,Math.cos(a)*.6,0,a,0);}cy(w,.5,.5,.02,'#2a2218',0,.05,0,0,0,0,14);for(let i=0;i<7;i++)w.add(place(mesh(new THREE.DodecahedronGeometry(.16),M('#a89a74')),rr(-.3,.3),.3+rr(0,.2),rr(-.3,.3)));place(w,0,0,-.7);q.add(w);}p('mizu','tanj',-.62,.5,HL-.5,1.52);const c=p('mizu','ps',.62,.5,HR+.5,1.44);p('mizu','w1',1.3,-.7,HR+.2,1.42);p('mizu','kod',-1.2,-.6,HL-.3,1.0);p('mizu','pb',-.7,-1.7,HL-.2);q.add(place(mesh(sph(.11,8,6),M('#8a5a34')),.3,.11,.5));}
 {const q=P.hora;for(let i=0;i<13;i++){const a=-1.35+i/12*2.7;const r=mesh(new THREE.DodecahedronGeometry(rr(.9,1.3)),M(i%2?'#b8a478':'#a8946a'));q.add(place(r,Math.sin(a)*2.7,Math.cos(a)*2.4+.3,-2.6));}const b=mesh(new THREE.PlaneGeometry(6,5),M('#2a2218'),0,1.8,-4.2,false);q.add(b);for(let i=0;i<9;i++)bx(q,.17,.17,2.0,i%2?'#a07a50':'#8a6240',-.75+(i%5)*.36,.1+Math.floor(i/5)*.19,-2.1);for(let i=0;i<8;i++){const s=i%2?1:-1;q.add(place(mesh(new THREE.DodecahedronGeometry(rr(.3,.6)),M('#b0a074')),s*rr(1.6,3.2),.15,rr(-1.6,.6)));}p('hora','tanj',-.3,.35,.2,1.52);p('hora','pb',.85,.2,.4,1.44);}
 {const q=P.fune;const w=water(80,26,'#3f8ac0');w.position.set(0,.03,-17.5);q.add(w);const s=mesh(new THREE.PlaneGeometry(40,9).rotateX(-Math.PI/2),M('#c4ae7a'),0,.014,-.5,false);q.add(s);const h=new THREE.Group();for(let i=0;i<9;i++){const z=-1.8+i*.45,k=1-Math.pow(Math.abs(i-4)/5,2);for(const e of [-1,1]){const r=mesh(box(.07,.95*k+.25,.07),M('#7a5636'),e*(.75*k+.08),.45,z);r.rotation.z=-e*.35;h.add(r);}}bx(h,.12,.14,4.2,'#5a3e26',0,.1,0);for(let j=0;j<3;j++)for(const e of [-1,1])bx(h,.05,.2,[2.6,1.7,1.0][j],'#a07a50',e*(.86+j*.12),.24+j*.26,[0,.4,.8][j]);place(h,.2,0,-3.4,1.15,1.35);q.add(h);for(let i=0;i<8;i++)bx(q,.14,.1,1.7,i%2?'#a07a50':'#8a6240',-1.75+(i%4)*.17,.07+Math.floor(i/4)*.11,-1.1);for(let i=0;i<3;i++){const c=mesh(new THREE.TorusGeometry(.2,.05,6,14).rotateX(Math.PI/2),M('#d8c08a'),1.55,.06+i*.09,-.7);q.add(c);}p('fune','tanj',-.6,.5,HL-.5,1.52);p('fune','gen0',.62,.5,HR+.5,1.48);p('fune','h2',1.4,-1.7,HR+.3);p('fune','pb',-.9,-2.2,HL);}
 const bu3=[];{const q=P.kumi;for(let i=0;i<9;i++)q.add(place(jouE(2.6,2),-10.4+i*2.6,0,-15));for(const x of [-6.5,0,6.5])q.add(place(touE(2.9,1.2),x,0,-14.9));for(let i=0;i<7;i++)bx(q,.15,.12,1.9,i%2?'#a07a50':'#8a6240',-2.0+(i%4)*.18,.08+Math.floor(i/4)*.13,-1.6);
  const A=new THREE.Group(),B=new THREE.Group(),C=new THREE.Group();for(const x of [-.62,.62])for(const z of [-.4,.4]){const w=mesh(cyl(.25,.25,.1,12),M('#4a3422'),x,.25,z);w.rotation.z=Math.PI/2;A.add(w);}bx(A,1.2,.1,1.2,'#8a6240',0,.35,0);for(const x of [-.5,.5])for(const z of [-.5,.5])bx(B,.11,2.6,.11,'#6a4a2c',x,1.7,z);for(const y of [1.2,2.05,2.9])bx(B,1.2,.08,1.2,'#8a6240',0,y,0);C.add(koutou());for(const o of [A,B,C]){place(o,.05,0,-2.4,.35,1.12);q.add(o);bu3.push(o);}
  p('kumi','tanj',-.68,.55,HL-.5,1.52);p('kumi','god',.68,.5,HR+.5,1.52);p('kumi','gen0',1.35,-1.4,HR+.3,1.46);p('kumi','pb',-1.4,-.9,HL-.3);}
 {const q=P.gyo;for(let i=0;i<10;i++)q.add(place(jouE(2.6,2.2),-11.7+i*2.6,0,-6.4));for(const x of [-5.2,0,5.2])q.add(place(touE(3.2,1.3),x,0,-6.3));for(const x of [-1.9,-.9,1.1,2.1])q.add(place((()=>{const s=soldier('egs');return s;})(),x,1.95,-6.5,Math.PI,1.25));const L=['bi2','gr','w1','rayh','pb','w2','h2','ps','w1','pb'];for(let i=0;i<10;i++)p('gyo',L[i]==='bi2'?'gr':L[i],-2.1+i*.62,-1.1-(i%2)*.75,HL+.12,1.42);{const c=new THREE.Group();bx(c,.05,1.9,.05,'#8a6240',0,.95,0);bx(c,.5,.06,.05,'#8a6240',0,1.6,0);place(c,1.35,0,-1.1);q.add(c);}p('gyo','ray',-.62,.6,HL-.5,1.48);p('gyo','tanj',.62,.6,HR+.5,1.52);}
 {const q=P.machi;const m=mesh(new THREE.PlaneGeometry(30,40).rotateX(-Math.PI/2),M('#b8a880'),0,.012,-12,false);q.add(m);for(let i=0;i<6;i++)for(const s of [-1,1])q.add(place(haE((i*2+(s>0))%4),s*2.6,0,-.2-i*2.2,-s*Math.PI/2,2.0));q.add(place(iwaD(),0,.6,-19,0,1.8));{const d=new THREE.Group();bx(d,.7,1.2,.06,'#5a4632',0,.6,0);place(d,1.15,0,-3.4,-.8);d.rotation.z=-.1;q.add(d);const b=mesh(cyl(.24,.2,.2,12),M('#c8a868'),-.55,.1,-2.2);q.add(b);for(let i=0;i<8;i++)sp(q,.05,i%2?'#d8a03a':'#8a9a48',-.5+rr(-.5,.5),.05,-1.95+rr(-.4,.5));const n=mesh(box(.7,.03,.45),M('#8a4a5a'),.45,.03,-2.8);n.rotation.y=.6;q.add(n);const s=new THREE.Group();bx(s,.11,.05,.24,'#7a4a2c',0,.03,0);place(s,.3,0,-1.4,-.6);q.add(s);}}
 {const q=P.yane;bx(q,9,1.6,3,'#e2d2ac',0,.8,-7.6);bx(q,9.2,.12,3.2,'#cdbc92',0,1.62,-7.6);for(let i=0;i<7;i++){const a=mesh(cyl(.42,.42,.06,16),M('#5a4a34'),-3.6+i*1.2,.75,-6.07);a.rotation.x=Math.PI/2;q.add(a);bx(q,.84,.75,.06,'#5a4a34',-3.6+i*1.2,.38,-6.07);}const d=mesh(geo('aqd',()=>new THREE.SphereGeometry(1.0,18,8,0,Math.PI*2,0,Math.PI/2)),M('#a8acb0'),0,1.7,-7.9);q.add(d);q.add(place(hata('#2a7a4a'),1.5,1.65,-6.6,0,1.7));const m=mesh(new THREE.PlaneGeometry(30,16).rotateX(-Math.PI/2),M('#dccfa6'),0,.012,-3,false);q.add(m);for(const s of [-1,1])for(let i=0;i<3;i++)oli('yane',s*(2.6+i*.9),-2.2-i*1.5,1.3);p('yane','tanj',0,.3,.1,1.52);}
 {const q=P.daud;for(let i=0;i<5;i++)q.add(place(jouE(2.6,2.4),-5.2+i*2.6,0,-7));q.add(place(touE(5.0,2.4),-1.7,0,-6.6));q.add(place(touE(3.4,1.4),2.6,0,-6.8));p('daud','ift',-.6,.45,HL-.5,1.52);p('daud','ray',.64,.45,HR+.5,1.48);for(const [k,x,z] of [['egs',-1.4,-1.0],['egy2',-.75,-1.8],['egs2',-.05,-2.3],['egs',-1.6,-2.6]])p('daud',k,x,z,HL-.4);p('daud','kis',1.5,-1.0,HR+.3);p('daud','ps',1.3,-2.1,HR+.3);}
 {const q=P.inori;const m=mesh(new THREE.PlaneGeometry(30,40).rotateX(-Math.PI/2),M('#a89878'),0,.012,-12,false);q.add(m);const wl=mesh(cyl(6,6,6,24,1,true),M('#c8b48c'),0,3,-3);wl.material=wl.material.clone();wl.material.side=THREE.BackSide;q.add(wl);for(let i=0;i<9;i++){const a=Math.PI*.62+i/8*Math.PI*.76;q.add(mesh(cyl(.2,.23,3.4,10),M('#b8a080'),Math.sin(a)*3.6,1.7,-3+Math.cos(a)*3.6,false));}bx(q,1.5,1.5,1.5,'#e2d2ac',0,.75,-3.4);bx(q,1.65,.14,1.65,'#cdbc92',0,1.55,-3.4);dome(q,0,1.6,-3.4,.5,'#b8b0a0');bx(q,.5,.95,.04,'#1a140e',0,.48,-2.63);for(const s of [-1,1])for(const z of [-2.4,-1.8]){cy(q,.03,.03,.5,'#f0e6d0',s*1.05,.25,z,0,0,0,6);const f=fire(.24);f.position.set(s*1.05,.52,z);q.add(f);K.push(f);}for(const [k,x,z] of [['ps',-.65,.2],['w1',.1,-.3],['gr',.75,.25],['kis',-1.25,-.7],['pb',1.3,-.7]])p('inori',k,x,z,rr(-.12,.12),1.42);glowL(q,0,1.8,-1.4,.75,9,'#ffcf90');}
 p('oka','tanj',-.35,.45,.2,1.52);P.oka.add(place(horse('bay'),1.05,0,-.4,.5,1.4));
 const api={reset(){bu3.forEach(o=>o.visible=false);},async kumu(i,ok){if(!ok)return;const o=bu3[i];o.visible=true;await tween(.6,k=>{o.position.y=.9*(1-ease(k));});o.position.y=0;}};api.reset();
 const cams={base:[0,1.0,-2.6,-.05,1.7,8.6],kabe:[0,1.0,-.8,.3,1.25,6.2],mizu:[0,1.0,-1.0,-.25,1.2,6.4],hora:[0,1.2,-1.2,.2,1.0,6.8],fune:[0,1.05,-1.2,.25,1.25,6.7],kumi:[0,1.5,-1.6,.2,1.0,7.6],gyo:[0,1.3,-1.8,.05,1.1,7.0],machi:[0,1.1,-3,0,.8,7.4],yane:[0,1.4,-2.6,.05,.9,8.0],daud:[0,1.5,-1.8,.2,1.0,7.4],inori:[0,1.2,-1.5,0,1.2,7.2],oka:[0,1.0,-2.6,-.05,1.6,8.4]};return scRet({g,api,fog:['#efe2bc',22,85],cams,on(v){const k=P[v]?v:'base';for(const q in P)vis(P[q],q===k);vis(gd,!['base','oka','kabe'].includes(k));const n=k==='inori',e=k==='oka'||k==='yane'||k==='machi';vis(sN,n);vis(sE,e);vis(sD,!n&&!e);sun.intensity=n?.3:e?.6:.74;sun.color.set(n?'#ffe4bc':e?'#ffc8a0':'#fff2d6');const f=n?'#6a5a44':e?'#e4b890':'#efe2bc';this.fog=[f,n?12:22,n?40:85];if(scene.fog&&cur===this)scene.fog.color.set(f);if(k==='kumi')api.reset();},update(t){step(W,t,1.5,.006);K.forEach((f,i)=>f.scale.y=(f.userData.s0||(f.userData.s0=f.scale.y))*(1+.2*Math.sin(t*11+i)));}});}""","eru:scEru")
por(r""" iftikhar:svgP(kao('#c08a5c',24,31)+taka('#f0ece0','#2a4a8a')+mayu(1,3,'#8a8078')+me(76,1)+hana()+siwa+kuti(0)+hige('#9a9088',3)+turb('#f4efe2')),
 guglielmo:svgP(kao('#dca888',24,31)+humei('#b8503a','#e8dcc0')+kamiS('#6a4a2e','bowl')+mayu(0,3.2,'#4a3422')+me2('#4a6a7a',76,1.1)+hana()+kuti(1)+hige('#6a4a2e',3))""",
"iftikhar:'総督イフティハール',guglielmo:'グリエルモ'")
yomi("材木:ざいもく 攻城塔:こうじょうとう 聖墳墓教会:せいふんぼきょうかい 行列:ぎょうれつ 井戸:いど 総督:そうとく 岩のドーム:いわのドーム 避難:ひなん")
people(""" iftikhar:{n:'イフティハール',y:'Iftikhar ad-Dawla',k:'エルサレムを守った、エジプトの総督',t:'ファーティマ朝に仕えた総督。包囲にそなえて、町の外の井戸を使えなくし、キリスト教徒の住民を町の外に出した。さいごはダビデの塔に立てこもり、レーモンに塔をわたすかわりに、兵とともに町を出ることをゆるされた。',ch:15,col:'#3fc0a8'},
 guglielmo:{n:'グリエルモ・エンブリアコ',y:'Guglielmo Embriaco',k:'ジェノヴァの船乗り',t:'1099年6月、船でヤッファの港に着いた。船の材木や縄や道具、船大工の腕が、木のないエルサレムで攻城塔を作る大きな助けになった。',ch:15,col:'#e8c04a'}""")
chart(""" {h:900,nodes:{iftikhar:[180,60],raymond:[60,250],sokman:[300,250],tancred:[180,420],godefroy:[272,600],guglielmo:[88,600],boemon:[180,800]},rels:[
  {a:'iftikhar',b:'sokman',l:'町をうばった国',m:.5,ev:'mamori15',t:'ファーティマ朝は、1年ほど前に、ソクマンの一族からエルサレムを取ったばかりだった。'},
  {a:'iftikhar',b:'raymond',l:'塔をわたす',m:.5,ev:'daud15',t:'命を守るという約束は、ここでは守られた。'},
  {a:'iftikhar',b:'tancred',l:'城壁の内と外',m:.5,ev:'tuku15',t:'総督は、エジプトからの援軍が来るまで、町を守りぬくつもりだった。'},
  {a:'raymond',b:'tancred',l:'仲なおり',m:.5,ev:'gyo15',t:'二人はお金や手がらのことで争っていたが、行列のあと、みんなの前で仲なおりしたという。'},
  {a:'tancred',b:'godefroy',l:'北の壁を攻める',m:.5,ev:'tou15',t:'ゴドフロワは塔の上に立ち、タンクレードは下で戦ったとされる。'},
  {a:'tancred',b:'guglielmo',l:'材木がとどく',m:.5,ev:'fune15',t:'船をほどいた材木が、攻城塔になった。'},
  {a:'tancred',b:'boemon',l:'おじの分まで',m:.74,ev:'oka15',t:'ボエモンは、この戦いのとき、アンティオキアにいた。'}]}""")
events(""" {id:'tuku15',ch:15,y:'1099年 6月7日',n:'エルサレムに着く',img:'eru',t:'十字軍が、エルサレムの見える所に着いた。出発してから3年近く。はじめの大軍は、ずっと少なくなっていた。ユダヤ教、キリスト教、イスラム教の、どれにとっても大切な町である。'},
 {id:'mamori15',ch:15,y:'1099年 6月',n:'町の守り',img:'eru:kabe',t:'総督イフティハールは、町の外の井戸をうめたり、毒を入れたりし、木も切らせた。アンティオキアのような裏切りをおそれて、キリスト教徒の住民を外に出した。町には、イスラム教徒とユダヤ教徒がのこり、いっしょに守った。'},
 {id:'mizu15',ch:15,y:'1099年 6月13日',n:'水と木のない包囲',img:'eru:mizu',t:'真夏の岩だらけの土地で、水は遠くまでくみに行くしかなかった。6月13日、はしごもろくにないまま攻めたが、失敗した。'},
 {id:'hora15',ch:15,y:'1099年 6月',n:'ほら穴の材木',img:'eru:hora',t:'おなかをこわしたタンクレードが、人目をさけて入ったほら穴で、前の戦いのときに使われた材木を見つけた、と伝えられている。'},
 {id:'fune15',ch:15,y:'1099年 6月17日',n:'ヤッファの船',img:'eru:fune',t:'ジェノヴァなどの船が、近くの港ヤッファに着いた。エジプトの艦隊に港をふさがれたので、船乗りたちは船をほどき、材木と縄と道具をエルサレムへ運んだという。遠くの森からも木が運ばれ、二つの大きな攻城塔が作られた。'},
 {id:'gyo15',ch:15,y:'1099年 7月8日',n:'はだしの行列',img:'eru:gyo',t:'なくなった司教アデマールが夢にあらわれた、という司祭の話を聞いて、人びとは断食し、はだしで城壁のまわりを歩いた。城壁の上の兵は、それを見てからかった。さいごにオリーブ山で、争っていた諸侯が仲なおりした。'},
 {id:'tou15',ch:15,y:'1099年 7月13日〜15日',n:'動いた塔',img:'eru:kumi',b:1,t:'ゴドフロワの塔は、夜のうちにばらして、守りのうすい北東の城壁の前へ運ばれた。7月15日の昼ごろ、塔からわたした橋で、兵が城壁にわたった。トゥルネの兄弟が、さいしょだったという。'},
 {id:'asa15',ch:15,y:'1099年 7月15日〜16日',n:'エルサレムの人びと',img:'eru:machi',t:'町に入った兵たちは、たくさんの人を殺した。兵士だけでなく、武器を持たない人も、イスラム教徒もユダヤ教徒もいた。アル・アクサーの屋根に避難した人びとは、タンクレードたちの旗をもらっていたが、つぎの朝に殺された。なくなった人の数は、本によって大きくちがう。のがれた人びとは遠くバグダードまで行き、このできごとをうったえたと、イブン・アルアシールは書いている。'},
 {id:'daud15',ch:15,y:'1099年 7月',n:'ダビデの塔',img:'eru:daud',t:'総督はダビデの塔に立てこもり、レーモンに塔をわたすかわりに、兵たちと町を出る約束をした。約束は守られ、一行は海べのアスカロンへ向かった。'},
 {id:'god15',ch:15,y:'1099年 7月22日',n:'王にならなかった王',img:'eru:inori',t:'諸侯はゴドフロワを、エルサレムをおさめる人にえらんだ。ゴドフロワは「王」とよばれることをことわり、「聖墳墓の守護者」と名のったと伝えられる。'},
 {id:'oka15',ch:15,y:'1099年 夏',n:'のこった人、帰る人',img:'eru:oka',t:'約束を果たしたほとんどの人は、ヨーロッパへ帰っていった。のこったのは、わずかな騎士と兵だけ。タンクレードは北のガリラヤをおさめることになった。取った土地を守るには、兵がまるで足りなかった。'}""")
story(r"""const CH15=[
 {bg:'map:maa',tag:['1099年 春','地中海ぞいの道'],sp:'tancred',t:'おじ上のボエモンは、アンティオキアにのこった。だから、ここからは、おれ……タンクレードが見たことを話す。'},
 {bg:'eru',tag:['1099年 6月7日','エルサレムの見える丘'],ev:'tuku15',t:'丘の上で、人びとの足が止まった。白い城壁と、金色のドーム。だれかが泣きだし、一人、また一人と、地面にひざをついた。'},
 {bg:'eru',sp:'tancred',t:'……これが、エルサレム。何十万歩、歩いてきたんだろうな。'},
 {bg:'eru:kabe',tag:['1099年 6月','エルサレムの城壁の上'],pp:['iftikhar'],ev:'mamori15',sp:'iftikhar',t:'去年、この町をセルジューク朝の者から取りもどしたばかりだというのに、こんどは西から来たか。……井戸はうめた。木も切った。あの者たちは、のどのかわきと戦うことになる。'},
 {bg:'eru:kabe',sp:'egyshi',nm:'守りの隊長',right:1,t:'町のイスラム教徒も、ユダヤ教徒も、石を運んで城壁を直しております。みな、自分の家と家族を守りたいのです。'},
 {bg:'eru:mizu',tag:['1099年 6月13日','十字軍の陣'],ev:'mizu15',sp:'tancred',t:'ついた日のいきおいで攻めたが、だめだった。木がないから、はしごが、まるで足りないんだ。……それに、この暑さ。水は、10キロも先だぞ。'},
 {bg:'eru:hora',tag:['1099年 6月','町の近くのほら穴'],ev:'hora15',sp:'tancred',t:'うう、はらが痛い……。だれも見ていない所はないか……。ん？ な、なんだ、これは。……材木だ！ おーい、みんな、来てくれ！　……いや、少し待ってから来てくれ！'},
 {bg:'eru:fune',tag:['1099年 6月17日','ヤッファの港'],pp:['guglielmo'],ev:'fune15',sp:'guglielmo',right:1,t:'ジェノヴァから来たぞ。だが、エジプトの艦隊に港をふさがれちまった。もう、海へは出られん。……なら、この船をほどいて、材木にしようじゃないか。'},
 {bg:'eru:gyo',tag:['1099年 7月8日','エルサレムの城壁のまわり'],ev:'gyo15',t:'人びとは断食し、はだしで城壁のまわりを歩いた。城壁の上から、わらい声がふってくる。それでも、行列は止まらなかった。'},
 {bg:'eru:gyo',sp:'raymond',t:'タンクレード。わしらは、金のことで、つまらんけんかをしたな。……アデマールが生きておったら、しかられておるところだ。'},
 {bg:'eru:gyo',sp:'tancred',right:1,t:'……おれも、意地をはりました。塔ができたら、おれたちは北から攻めます。レーモンどのは、南から。'},
 {work:'tou15'}
];
const B15=[
 {bgm:'',t:'1099年7月14日。夜が明けると、塔は、きのうとはちがう所に立っていた。城壁の上が、さわがしくなった。'},
 {sp:'godefroy',right:1,t:'わたしは塔の上に立つ。タンクレードどの、下はたのむ！ 空ぼりを石でうめないと、塔は通れない。'}
];
const T15A=[{t:'城壁から、燃える玉が飛んできた。油と松やにをしみこませた、消えにくい火だ。'},{sp:'tancred',t:'塔のそばをはなれるな！ 酢をかけろ。水では消えないぞ！'}];
const T15B=[{t:'小さな門が開き、町の兵が打って出てきた。塔を止めるために。'}];
const FALL15=[{t:'塔のはね橋が、音をたてて、城壁の上に落ちた。さいしょに二人の兄弟が、つづいて、ゴドフロワがわたった。……城壁の守りが、くずれた。'}];
const POST15=[
 {bg:'eru:machi',tag:['1099年 7月15日','エルサレムの町'],ev:'asa15',bgm:'off',t:'兵たちは町へなだれこみ、人びとを殺した。イスラム教徒も、ユダヤ教徒も。武器を持たない人も、子どもも。きのうまで、ここで水をくみ、パンを焼いていた人たちだった。'},
 {bg:'eru:yane',tag:['1099年 7月16日 朝','アル・アクサーの前'],bgm:'off',t:'屋根ににげた人びとに、タンクレードは自分の旗をわたし、命を守ると約束した。つぎの朝、その人たちも、殺されていた。'},
 {bg:'eru:yane',bgm:'off',sp:'tancred',t:'……おれは、約束したんだ。旗が、見えなかったはずはない。……約束したんだ。'},
 {bg:'eru:daud',tag:['1099年 7月','ダビデの塔'],bgm:'off',ev:'daud15',sp:'iftikhar',t:'塔はわたす。かわりに、のこった者の命を。……わたしは、この町を守れなかった。だが、いま生きている者だけは、つれて出る。'},
 {bg:'eru:daud',bgm:'off',sp:'raymond',right:1,t:'……約束しよう。行くがいい。わしの兵には、手を出させぬ。'},
 {bg:'eru:inori',tag:['1099年 7月','聖墳墓教会'],bgm:'off',t:'教会では、人びとが泣きながらいのっていた。長い旅が、やっと終わったのだ、と。その外の通りは、とても静かだった。'},
 {bg:'eru:inori',tag:['1099年 7月22日','聖墳墓教会'],ev:'god15',sp:'godefroy',t:'わたしは、王にはなりません。イエスがいばらの冠をかぶった町で、金の冠をかぶることは、できない。'},
 {bg:'eru:oka',tag:['1099年 夏','エルサレムの見える丘'],ev:'oka15',sp:'tancred',t:'おじ上の分まで見てくる、と言った。……見たよ。ぜんぶ、見た。だけど、どう話せばいいのか、わからないんだ。'},
 {bg:'ant',tag:['1099年 夏','アンティオキア'],t:'そのころ、北のアンティオキアでは、ボエモンが新しい国を守ろうとしていた。まわりは、敵と、怒っている皇帝だけ。味方の兵は、あまりに少なかった。'}
];""")
works(r"""/* 第15章の作業：攻城塔を、どうやって城壁へ寄せる？ */
WORKS.tou15=async function(){
 const W=$('#wk');W.classList.add('on');const D=(t,b)=>`<div class="wkday">${b||'北の壁の前'}${t?'　'+t:''}</div>`,KA='<path d="M4 30 V10 h6 v4 h6 v-4 h6 v4 h6 v-4 h6 v4 h6 v-4 h6 v4 h6 v-4 h6 v4 h6 v-4 h6 v4 h6 v-4 h6 v4 h6 v-4 h6 v20z" fill="#e2d2a8" stroke="#a89868" stroke-width="1.4"/>',HE=(x)=>`<circle cx="${x}" cy="9" r="3.4" fill="#2a4a8a"/>`,TO=(x,y,o='')=>`<g transform="translate(${x} ${y})"${o}><path d="M0 0 h14 v24 h-14z" fill="#a07a50" stroke="#5a3e26" stroke-width="1.8"/><path d="M0 8 h14 M0 16 h14" stroke="#5a3e26" stroke-width="1.6"/><circle cx="3" cy="26" r="3" fill="#4a3422"/><circle cx="11" cy="26" r="3" fill="#4a3422"/></g>`;
 await wkAsk(D(),'攻城塔を、どうやって城壁へ寄せる？','塔は、家の3階より高い。城壁の兵は、塔が見えた所に、石と火をあつめて待つつもりだ。壁の強い所と弱い所もある。',[
  {k:'maru',n:'できた塔を、明るいうちに、まっすぐ押していく',svg:NO2D(KA+HE(38)+HE(48)+HE(58)+TO(42,38)+'<circle cx="86" cy="42" r="7" fill="#ffd25a"/><path d="M49 36 v-5" stroke="#c02a24" stroke-width="3"/>')},
  {k:'ok',n:'夜のうちにばらして、守りのうすい所へ運び、組み直す',svg:NO2D('<path d="M0 0 h100 v70 h-100z" fill="#1c2444"/>'+KA+HE(14)+HE(24)+TO(76,38)+'<path d="M12 40 h14 v24 h-14z" fill="none" stroke="#c8a878" stroke-width="1.6" stroke-dasharray="3 3"/><path d="M32 52 h34 M58 46 l8 6 l-8 6" stroke="#ffd25a" stroke-width="3" fill="none"/><path d="M90 6 a7 7 0 1 0 5 12 a9 9 0 0 1 -5 -12z" fill="#f0e6c0"/>')},
  {k:'matu',n:'敵の矢と石がなくなるまで、遠くで待つ',svg:NO2D(KA+HE(38)+HE(48)+TO(12,40)+'<path d="M62 42 h18 l-7 10 l7 10 h-18 l7 -10z" fill="#e8dcc0" stroke="#8a6a3a" stroke-width="2"/>')}],
  {maru:'敵は、塔が来る所に石と兵をあつめて、壁を高くしてしまう。着く前に、こわされるか燃やされる。',matu:'エジプトの援軍が、こちらへ向かっている。水も足りない。先になくなるのは、こちらの力だ。'});
 await wkOk(D(),'これだ！','敵は、塔が見えていた所の守りをかためている。そこから1キロほど東の、低くてうすい壁の前へ、夜のうちに動かす。船大工たちが、ばらして運べるように作ってくれていた。','組み立てる');
 show('eru','kumi');const A=SC.eru.api;A.reset();
 const PL=['車輪','柱','皮とはね橋'];for(let i=0;i<3;i++){let ok=false;while(!ok){ok=await wkGauge(D(PL[i],'塔を組む'),['重い塔をのせる車輪。軸がまっすぐ入る所で、力を合わせよう。印が緑の所に来たら打つ。','船の帆柱だった、長い柱を立てる。','燃えにくいように、なまの皮をはる。いちばん上には、城壁へわたす橋。'][i],2.2+i*.4,'打て！',[['ゴンッ','ズシンッ','バンッ'][i],'ずれた…']);await A.kumu(i,ok);
   if(!ok){wkSet(`${D(PL[i],'塔を組む')}<p class="ng">まがってしまった。もう一度。</p>`);await wait(800);}else await wait(300);}}
 wkSet(`${D('','塔を組む')}<b class="t">塔ができた</b><p>東の空が、白くなりはじめた。城壁の上の兵が、目をこすって、こちらを見ている。</p><button class="wkgo" data-v="1">つぎへ</button>`);await wkWait('button');W.classList.remove('on');
};""")
battle(r"""/* ---------- 第15章 エルサレム：攻城塔を守って、城壁へ寄せる ---------- */
const MAPER=['jjjjjjjj','PPuuuuPP','PPPPPPPP','PXXXXXXP','PPPPPPPP','QQPPPPQQ','PPPPPPPP','PPPPPPPP','PPPPPPPP','PPPPPPPP'];
const towER=()=>U.find(u=>u.kind==='tower');const osuN=t=>U.filter(o=>o.side==='r'&&!o.gone&&o!==t&&md(o,t)===1).length;
function mkUnitsER(){
 const R=o=>bu(Object.assign({side:'r',ban:null},o)),E=(id,name,sk,x,y,o={})=>bu(Object.assign({side:'e',ban:null,id,name,sk,x,y,mhp:18,atk:8,def:4,mov:3,mode:'atk'},o)),S1=(id,x)=>E(id,'城壁の弓兵','egs',x,0,{mhp:20,def:4,atk:7,mode:'snipe',rng:3,bow:5,bowT:'矢！',mov:0});
 const a=[R({id:'hero',name:'タンクレード',sk:'tanf',ld:1,big:1,ban:'#2a7a4a',x:3,y:6,mhp:36,atk:11,def:6,mov:4}),R({id:'fl',name:'フランドル伯',sk:'fla2',big:1,ban:'#c8a23a',x:4,y:7,mhp:30,atk:9,def:5,mov:4}),R({id:'no',name:'ノルマンディー公',sk:'nor2',big:1,ban:'#8a2430',x:2,y:7,mhp:30,atk:9,def:5,mov:4}),
  R({id:'k1',name:'馬をおりた騎士',sk:'kis',x:5,y:6,mhp:26,atk:9,def:5,mov:4}),R({id:'k2',name:'十字軍の歩兵',sk:'ps',x:2,y:6,mhp:24,atk:8,def:4,mov:4}),R({id:'x1',name:'弩の兵',sk:'gen',x:4,y:8,mhp:20,atk:7,def:3,mov:4,pila:6,sling:true}),
  R({id:'tw',name:'ゴドフロワの塔',sk:'god2',kind:'tower',vip:1,noatk:1,x:3,y:8,mhp:60,atk:0,def:3,mov:1}),
  S1('w1',1),S1('w2',4),S1('w3',6),E('a1','前の壁の兵','egs',2,4),E('a2','前の壁の兵','egs2',4,4,{atk:9}),E('a3','前の壁の兵','egs',5,4)];
 a.forEach(u=>{u.hp=u.mhp;u.done=false;u.gone=false;});const t=a.find(u=>u.kind==='tower');Object.defineProperty(t,'mov',{get(){return osuN(t)>=2?2:1;},enumerable:true});return a;
}
async function turnER(){const t=F.turn,w=towER();S.busy=true;
 if(t===2)await talk(T15A);if(t===3)await talk(T15B);
 if(t>=2&&w&&!w.gone&&w.y<=6){const n=osuN(w),d=n>=2?1:n===1?3:7;pop(w,n?'火！ 酢で消した':'燃えている！','r');await hit(w,d);await wait(350);if(w.hp<=0)await rout(w);}
 if(t>=3&&t%2===1&&t<=15)for(const [i,x] of [[0,0],[1,7]])spawnU({id:'z'+t+i,name:'打って出た守りの兵',sk:i?'egs2':'egs',side:'e',x,y:2,pila:0,shield:false,mhp:18,atk:8,def:4,mov:4,mode:'atk'},[[x,1],[x,4]]);
 S.busy=false;render();}
const umeT=u=>{if(!BD||!BD.ume||u.kind==='tower')return null;const l=[[0,-1],[1,0],[-1,0],[0,1]].map(([a,b])=>[u.x+a,u.y+b]).filter(([x,y])=>MAP[y]&&MAP[y][x]==='X');if(!l.length)return null;const w=towER();return l.sort((a,b)=>Math.abs(a[0]-(w?w.x:3))-Math.abs(b[0]-(w?w.x:3)))[0];};
async function doUme(u){const t=umeT(u);if(!t)return;S.busy=true;u.done=true;S.mode='busy';render();setTile(t[0],t[1],'e');pop(u,'石でうめた','s');await wait(450);reset();S.busy=false;render();await after();}
function decorER(g){const np=o=>o.traverse(q=>q.userData.noPick=1),ad=(o,x,y,z,r=0,s=1)=>{place(o,x,y,z,r,s);np(o);g.add(o);return o;};
 const z0=wp(0,0).z;for(let i=-3;i<=10;i++)ad(jouE(1,1.0),i-3.5,-.72,z0+.42);for(const x of [-7,-5.2,5.2,7])ad(touE(2.5,1.1),x,0,z0-.2);
 for(let i=0;i<30;i++){const r=Math.floor(i/10);ad(haE(i%4),-7.4+(i%10)*1.65+rr(-.2,.2),r*.3,z0-1.7-r*1.7,rr(-.2,.2),rr(.95,1.25));}ad(iwaD(),2.6,.3,z0-4.2,.2,1.0);
 for(const x of [-3,-2,-1,0,1,6,7,8,9,10])ad(jouE(1,.55),x-3.5,0,wp(0,5).z);
 for(const [x,z] of [[-5.8,3.2],[5.9,2.6],[-6.4,.4],[6.6,-.6]])ad(tento('#e8dcc0','#c8a03a'),x,0,z+1.6,0,1.0);for(let i=0;i<10;i++)ad(mesh(new THREE.DodecahedronGeometry(rr(.12,.26)),M('#b8a678')),(i%2?1:-1)*rr(W/2+.4,W/2+4),.08,rr(-3,4));}""",
r""" jerusalem:{id:'jerusalem',pside:'タンクレードの隊',name:'エルサレム　北の壁',era:'1099年7月15日',par:7,map:MAPER,pre:B15,units:mkUnitsER,decor:decorER,onTurn:turnER,ume:true,vipAt:'u',vipWho:'tw',vipLose:'塔が燃え落ちた',fallT:FALL15,flee:true,needCapt:true,quiet:true,minR:.2,winH:'塔が城壁にとどいた',gcol:'#a8966a',arrow:3,eauraT:'大将のはげまし',
  tn:{P:'岩だらけの土地',X:'空ぼり',e:'石でうめた所',Q:'前の低い壁',j:'城壁の上',u:'城壁の前'},tx:{X:'となりの部隊が「石でうめる」と、通れるようになる',u:'塔がここに着けば、橋をわたせる',Q:'通れない'},top:{P:['#b6a474','#b09e6e'],X:['#6a5a40','#64543c'],e:['#b8a678','#b2a072'],Q:['#e2d2a8','#dccca2'],j:['#ccbc90','#c6b68a'],u:['#e0b858','#dab252']},
  note:'<b>攻城塔</b>が、城壁の前（黄色いマス）に着けば、戦いは終わる。塔は1ターンに1マスしか進めないが、<b>となりに味方が2部隊いると、2マス</b>進める。とちゅうの<b>空ぼり</b>は、となりに立って「石でうめる」。2ターンめから火の玉が飛んでくる。塔のとなりの味方が火を消すので、塔をひとりにしないこと。',
  goal:['攻城塔が、城壁の前に着く','塔が燃え落ちる、またはタンクレード（金の輪）が退く'],
  fail:{unrest:{title:'つづく者がいなかった',msg:'塔は城壁にとどいたが、わたっていく兵が、ほとんどのこっていなかった。',hist:'レーモンの塔は、南の城壁の前で燃やされ、役に立たなくなったという。北の塔も、あと少しで同じになるところだった。',lines:[{bg:'eru:mizu',tag:['','十字軍の陣'],sp:'tancred',t:'……塔だけあっても、だめなんだ。'}]},senate:{title:'日がくれた',msg:'塔は、城壁の前にとどかなかった。',hist:'エジプトの援軍が近づいていた。この日をのがせば、十字軍は、町と援軍にはさまれるところだった。',lines:[{bg:'eru:mizu',tag:['','十字軍の陣'],sp:'tancred',t:'水も、もうない……。'}]}}}""",
"jerusalem:'2部隊は、いつも塔のとなりを歩こう。のこりの部隊は先に進んで、前の壁の兵をたおし、塔の正面の空ぼりをうめておく。塔は、まわりの部隊を動かしたあと、さいごに動かすと2マス進める。'")
chapter("next:'つぎの章：エルサレム","{short:'第15章',sub:'第15章',name:'エルサレム',year:'1099年 6月〜7月',from:'map:maa',pre:CH15,battle:'jerusalem',post:POST15,\n  did:'タンクレードたちは攻城塔を城壁によせ、十字軍はエルサレムに入った。町の人びとの多くが、命をうばわれた。',\n  learn:'十字軍の人びとは、ここで旅の目的を果たしたと信じた。町の人びとにとっては、くらしのすべてを失った日だった。一枚の旗で人を守ろうとした約束も、いきおいづいた兵を止められなかった。このできごとは、イスラム教徒、ユダヤ教徒、キリスト教徒、それぞれの本に、ちがう言葉で書きのこされている。',\n  next:'つぎの章：とらわれの公（準備中）'}")
# ---- しくみ：攻城塔の部隊（kind:'tower'）と、空ぼりをうめる（BD.ume）----
rep("if(u.cart){const c=gissha(mt);","if(u.kind==='tower'){const c=koutou(mt);c.scale.setScalar(.58);st.add(c);}\n else if(u.cart){const c=gissha(mt);")
rep("if(u.kind==='tower')return t==='j'?99:1;","if(u.kind==='tower')return 'jXQGKRY'.includes(t)?99:1;")
rep("${BD.yobi&&u.id==='hero'&&!F.yobi?","${BD.ume&&umeT(u)?'<button data-a=\"ume\" class=\"go2\">石でうめる</button>':''}${BD.yobi&&u.id==='hero'&&!F.yobi?")
rep("else if(a==='mud'){await doMud(u);return;}","else if(a==='mud'){await doMud(u);return;}\n else if(a==='ume'){await doUme(u);return;}")
lib.save()
b=open('tests/bot.py').read();a="          if 'feint' in bt"
if "'ume' in bt" not in b: open('tests/bot.py','w').write(b.replace(a,"          if 'ume' in bt and MODE!='hold': await btn('ume');print('  うめた',st[3]);await pg.wait_for_timeout(900);continue\n"+a,1))
