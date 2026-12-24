# 第19章「ふたたびデュッラキウム」（戦い：丸太でふさがれた山道を開き、麦の倉へ。負けいくさ）
import sys;sys.path.insert(0,'chapters')
import lib;from lib import *
kn(""" guyf:{c:'#8a3a4a',hl:'nas',hr:'#c89a5a',be:1,w:'sword',sh:'kite',sc:'#8a3a4a',s2:'#f0e6d0',sp:'c',cp:'#2f4a8a',sk:'#eac0a0'},
 guyb:{c:'#8a3a4a',m:'#8a8e94',hl:'bare',hr:'#c89a5a',hs:'bowl',be:1,w:'bare',cp:'#8a3a4a',sk:'#eac0a0'},                                /* ギー（ノルマンの身なり） */
 cla:{c:'#4a5a3a',m:'#8a8e94',hl:'bare',hr:'#3a2a1e',hs:'bob',be:1,w:'bare',cp:'#3a3a2a',sk:'#e4b896'},                                 /* クラレ */
 bry:{c:'#3a6a8a',m:'#d8b048',md:'#9a7a30',lam:1,hl:'bare',w:'bare',be:1,hr:'#3a2418',hs:'bowl',cp:'#7a2468',sk:'#e0b48c'}              /* ブリュエンニオス */""")
scene(r"""/* ふたたびデュッラキウム。maruta=丸太のさく  base=26年ぶりの町の前 matu=山の上から待つ皇帝 fune=船をもやす浜 tou=もえる塔 jin=飢えた陣 fumi=夜の天幕と手紙 kura=闇の中のクラレ yama=またふさがれた道 aru=条件を決める devol=皇帝の天幕 kae=帰りの船 */
function maruta(w=2.6){return baked('maruta'+w,()=>{const g=new THREE.Group();for(let i=0;i<7;i++){const y=[.13,.13,.13,.35,.35,.35,.56][i],z=[-.24,0,.24,-.13,.12,.3,0][i];cy(g,.12,.12,w,i%2?'#8a6240':'#7a5434',0,y,z,0,0,Math.PI/2,8);}for(let i=0;i<Math.round(w*2.4);i++){const x=-w/2+.2+i*.42;const b=mesh(cone(.05,.55,5),M('#a07a50'),x,.62,-.3);b.rotation.x=-1.0;g.add(b);}return g;});}
function scFuta(){seed=1191;const g=new THREE.Group();const sD=sky('#7a9ab8','#e8e0cc','#a8a088'),sN=sky('#080e20','#26305a','#10121a'),sE=sky('#5a6090','#e8a880','#7a6a58');g.add(sD,sN,sE);const sun=dayL(g);const gd=new THREE.Group();flatGround(gd,'#a49a6a');g.add(gd);const yama=new THREE.Group();for(let i=0;i<11;i++)yama.add(place(mountain(rr(7,11),rr(5,9),i%3===0,'#8a9078'),-36+i*7.2,-.2,rr(-46,-32)));g.add(yama);const sea=water(110,60,'#4a80a4');sea.position.set(0,.03,-33.4);g.add(sea);
 const P=PH(g,['base','matu','fune','tou','jin','fumi','kura','yama','aru','devol','kae']);const W=[],K=[],B=[];const p=(k,...a)=>{const q=put(P[k],...a);W.push(q);return q;};const hi=(k,x,z,s=.9)=>{const q=kagari(s);place(q,x,0,z);P[k].add(q);K.push(q.userData.f);};const f1=(k,x,y,z,s)=>{const f=fire(s);f.position.set(x,y,z);P[k].add(f);K.push(f);};
 const mati=k=>{const q=P[k];for(let i=0;i<9;i++)q.add(place(jouB(2,2.3),-8+i*2,0,-9));for(let i=0;i<9;i++)if(i!==4)q.add(place(touB(3.0,1.1),-9+i*2.25,0,-8.8));q.add(place(monB2(2.5),.05,0,-8.7,0,1.25));for(let i=0;i<20;i++)q.add(place(ishi(i%4),-8+(i%10)*1.75,1.0,-11.4-Math.floor(i/10)*1.6,rr(-.2,.2),1.6));q.add(place(dokyo(),3.0,1.2,-12.6,0,2.0));for(const s of [-1,1])q.add(place(hata('bz'),s*1.4,3.5,-8.6,0,1.8));for(let i=0;i<7;i++)put(q,i%3?'by':'ba',-5+i*1.7,-9.0,Math.PI,1.3,2.3);};
 mati('base');p('base','boh0',-.62,-.9,HL-.5,1.62);p('base','guyb',.62,-.9,HR+.5,1.54);for(let i=0;i<9;i++)p('base',['ns','kis','ps','nk2'][i%4]==='nk2'?'kis':['ns','kis','ps','ns'][i%4],-2.0+(i%5)*1.0,-2.9-Math.floor(i/5)*1.0,rr(-.15,.15),1.4);P.base.add(place(hata('bo'),-1.6,0,-2.0,.1,1.9));
 {const q=P.matu;for(const s of [-1,1])hillAt(q,s*6,-7,4.6,3.6,'#7f8a64',1.4);for(let i=0;i<12;i++)q.add(place(pine(rr(1.6,2.4)),(i%2?1:-1)*rr(2.1,5),0,rr(-9,-2)));q.add(place(maruta(3.4),0,0,-3.4,.05,1.1));q.add(place(tento('#e0d8d0','#7a2468'),-2.4,0,-2.6,0,1.5),place(hata('bz'),1.55,0,-1.7,.1,1.9));p('matu','alx0',-.6,.5,HL-.5,1.52);p('matu','pal0',.6,.5,HR+.5,1.48);p('matu','by',-1.2,-1.6,Math.PI);p('matu','ba',1.1,-2.0,Math.PI);}
 {const q=P.fune;for(const [k,x,z,r] of [[0,-2.4,-5.4,1.2],[1,1.4,-6.0,1.9],[2,4.4,-8,1.4],[0,-5.4,-9,1.7]]){const b=norF(k,0);place(b,x,0,z,r,1.5);q.add(b);B.push(b);b.userData.b=rnd()*6;for(let i=0;i<3;i++)f1('fune',x+rr(-.8,.8),.7,z+rr(-.2,.4),rr(1.4,2.2));smoke(q,x,1.8,z,7,1.5);}p('fune','boh0',-.5,.4,.3,1.62);p('fune','guyb',.62,.3,-.3,1.54);p('fune','ns',1.5,-.8,-.3,1.4);p('fune','ps',-1.5,-.7,.3,1.4);}
 mati('tou');{const q=P.tou;const t=koutou();place(t,-.1,0,-5.4,.1,1.35);q.add(t);for(const [x,y,z,s] of [[-.6,1.0,-4.7,2.0],[.4,1.8,-4.7,2.2],[-.2,3.0,-4.7,2.4],[.3,.4,-4.6,1.8],[-.5,2.3,-4.7,2.0]])f1('tou',x,y,z,s);smoke(q,0,4.0,-5.2,12,2.0);p('tou','boh0',-.35,-1.0,.05,1.62);p('tou','guyb',.7,-1.1,-.2,1.54);for(const [x,z,r] of [[-1.4,-2.4,2.6],[1.3,-2.6,-2.6],[.5,-3.2,3.0]])p('tou','ns',x,z,r,1.4);}
 {const q=P.jin;for(const [x,z,c] of [[-2.4,-2.8,'#a89a7a'],[2.4,-3.0,'#b03028'],[0,-5.0,'#8a3a4a'],[-4.4,-5.4,'#a89a7a']])q.add(place(tento('#cfc4a8',c),x,0,z,-x*.1,1.6));hi('jin',0,-.6,.7);p('jin','boh0',-.62,.5,HL-.5,1.62);p('jin','guyb',.62,.5,HR+.5,1.54);p('jin','ps',-1.35,-1.0,HL-.2,1.4);p('jin','h2',1.35,-1.1,HR+.2,1.4);const c=new THREE.Group();bx(c,.7,.4,.5,'#7a5636',0,.2,0);bx(c,.62,.02,.42,'#1c140c',0,.405,0);place(c,.35,0,-1.7,.4);q.add(c);}
 {const q=P.fumi;q.add(place(tento('#b8ac90','#b03028'),0,0,-3.6,0,2.2));hi('fumi',1.35,-.9,.9);glowL(q,.6,1.7,.9,1.1,8);p('fumi','boh0',-.55,.5,HL-.4,1.62);p('fumi','ns',.65,.4,HR+.5,1.44);p('fumi','h2',.2,-1.0,Math.PI,1.42);{const l=mesh(box(.24,.17,.012),M('#f4ecd0'),-.22,.86,.62);l.rotation.set(-.5,-.6,0);q.add(l);}q.add(stars(),moonM(-13,21,-70,2.1));}
 {const q=P.kura;for(let i=0;i<5;i++)q.add(place(tento('#9a9078','#6a6250'),-5+i*2.5,0,-5-(i%2)*1.5,0,1.5));p('kura','cla',-.5,.5,HL-.5,1.52);p('kura','kis',.6,.5,HR+.5,1.44);for(const [c,x,z,r] of [['black',-1.5,-1.0,.5],['bay',1.4,-1.2,-.4],['dun',.2,-1.9,.2]])q.add(place(horse(c),x,0,z,r,1.38));q.add(stars());glowL(q,-1.2,1.4,1.8,.6,6,'#c8d4ff');}
 {const q=P.yama;for(const s of [-1,1])hillAt(q,s*5.2,-6,3.9,3.4,'#7f8a64',1.6);for(let i=0;i<12;i++)q.add(place(pine(rr(1.6,2.4)),(i%2?1:-1)*rr(1.9,4),0,rr(-9,-1.4)));q.add(place(maruta(3.4),0,0,-2.6,.03,1.25),place(maruta(3.4),.1,.6,-2.75,-.04,1.2),place(maruta(3.0),0,0,-4.4,.05,1.2));for(let i=0;i<4;i++)p('yama',i%2?'by':'ba',-1.2+i*.8,-5.4,Math.PI,1.4);p('yama','guyb',-.4,.4,.15,1.54);p('yama','ns',.7,.2,-.2,1.42);p('yama','ps',1.3,-.5,-.2,1.42);}
 {const q=P.aru;q.add(place(hata('bo'),-1.55,0,-1.2,.1,1.9),place(hata('bz'),1.4,0,-1.3,.1,1.9));p('aru','boh0',-.62,.5,HL-.5,1.62);p('aru','bry',.62,.5,HR+.5,1.5);p('aru','guyb',-1.35,-.6,HL-.3,1.5);p('aru','by',1.35,-.7,HR+.3);for(let i=0;i<5;i++)q.add(place(zoki(rr(1.2,1.8)),-6+i*3,0,-7-(i%2)*2));}
 {const q=P.devol;const m=mesh(new THREE.PlaneGeometry(30,40).rotateX(-Math.PI/2),M('#8a6a50'),0,.012,-12,false);q.add(m);for(let i=0;i<13;i++){const x=-4.2+i*.7;const c=mesh(cyl(.38,.38,4.6,8,1,true,0,Math.PI),M(i%2?'#7a2468':'#c8a860'),x,2.3,-4.2,false);c.material=c.material.clone();c.material.side=THREE.DoubleSide;q.add(c);}bx(q,5,.016,5,'#7a2030',0,.02,-1.2);bx(q,2.6,.2,1.3,'#a88a5a',0,.1,-3.0);{const s=new THREE.Group();bx(s,.9,.36,.6,'#e8c04a',0,.2,0);bx(s,.9,1.3,.1,'#e8c04a',0,.75,-.28);bx(s,.7,1.0,.04,'#7a2468',0,.75,-.22);place(s,-.35,.2,-3.0,0,1.15);q.add(s);const k=new THREE.Group();bx(k,.6,.34,.5,'#8a5a30',0,.17,0);bx(k,.56,.05,.46,'#7a2030',0,.36,0);place(k,.65,.2,-2.9);q.add(k);}p('devol','alx0',-.5,-1.2,HL-.7,1.52);p('devol','boh0',.38,-1.0,HR+.6,1.62);p('devol','bry',-1.4,-.4,HL-.2,1.5);p('devol','va0',1.55,-1.8,Math.PI-.4,1.5);p('devol','va',-1.7,-2.1,Math.PI+.4,1.5);glowL(q,0,2.4,.6,.6,9,'#ffd9a0');}
 {const q=P.kae;const b=norF(0,0);place(b,.8,0,-5.4,1.4,1.5);q.add(b);B.push(b);b.userData.b=1;p('kae','boh0',0,.1,0,1.62);p('kae','ns',1.3,-1.4,.2,1.4);p('kae','guyb',-1.2,-1.2,-.2,1.5);}
 const cams={base:[0,1.5,-3.4,-.25,1.3,8.2],matu:[0,1.0,-1.2,.3,1.1,6.4],fune:[0,1.2,-2.2,.2,1.1,7.4],tou:[0,1.8,-3.4,.12,1.0,8.4],jin:[0,1.0,-1.0,-.25,1.1,6.3],fumi:[0,.95,-.6,.3,.95,5.9],kura:[0,.95,-.8,-.3,1.0,6.1],yama:[0,1.2,-1.8,.1,1.2,7.2],aru:[0,1.0,-1.0,.25,1.0,6.3],devol:[0,1.15,-1.8,.12,1.2,6.8],kae:[0,1.1,-2.0,.2,1.1,7.0]};return scRet({g,fog:['#e0dcc8',18,85],cams,on(v){const k=P[v]?v:'base';for(const q in P)vis(P[q],q===k);const n=k==='fumi'||k==='kura',e=k==='fune'||k==='kae'||k==='tou',u=k==='devol';vis(sN,n);vis(sE,e||u);vis(sD,!n&&!e&&!u);vis(sea,k==='fune'||k==='kae');vis(yama,!['base','fune','tou','devol','kae'].includes(k));sun.intensity=n?.26:u?.45:e?.58:.72;sun.color.set(n?'#9ab0f0':u?'#ffe4bc':e?'#ffc8a0':'#fff2d6');const f=n?'#182038':u?'#8a6a5a':e?'#d8a888':'#e0dcc8';this.fog=[f,n?10:18,n?44:85];if(scene.fog&&cur===this)scene.fog.color.set(f);},update(t){step(W,t,1.5,.006);for(const b of B){b.position.y=Math.sin(t*1.1+b.userData.b)*.05;}K.forEach((f,i)=>f.scale.y=(f.userData.s0||(f.userData.s0=f.scale.y))*(1+.2*Math.sin(t*11+i)));if(P.fune.visible)smokeTick(P.fune,t);if(P.tou.visible)smokeTick(P.tou,t);}});}""","futa:scFuta")
mapv(R=""" R.dev=grp(route([[17.6,40.7],[18.8,40.6],[19.4,41.15]],red,.09),route([[22.9,40.65],[21.9,40.85],[21.0,40.75],[20.3,40.95]],pur(),.1));R.dev.add(hring(...DY,'#ffd25a',.7),hring(20.95,40.6,'#ff7a5a',.5));R.dev.children[1].userData.at=1.5;""",
labels="L('デュッラキウム',19.2,42.0,'big',.2,'dev'),L('デヴォル',21.2,40.1,'big',.2,'dev'),L('アドリア海',18.3,41.5,'pv',.2,'dev')",
cam="dev:cm(20.2,41.0,13,6)",pan="dev:[cm(19.3,41.0,12,5.5),cm(20.7,40.9,12,5.5)]",tex="dev:'aft'")
por(r""" paleo2:svgP(kao('#d8ac84',24,30)+kusS('#2a6a7a','#c8a23a')+kamiS('#a8a098','bowl')+mayu(1,3,'#7a746a')+me(76,1)+hana()+siwa+kuti(0)+hige('#a8a098',3)),
 claret:svgP(kamiU('#3a2a1e','bob')+kao('#e4b896',22,30)+kusS('#4a5a3a','#3a3a2a')+kamiS('#3a2a1e','bob')+mayu(4,3,'#2a1c12')+me2('#5a5a3a',76,1)+hana()+kuti(-1)+hige('#3a2a1e',1)),
 bryen:svgP(kao('#e0b48c',22,29)+kusS('#3a6a8a','#7a2468')+kamiS('#3a2418','bowl')+mayu(1,2.8,'#2a1a10')+me2('#5a4030',76,1.15)+hana()+kuti(1)+hige('#3a2418',1))""",
"paleo2:'パレオロゴス',claret:'クラレ',bryen:'ブリュエンニオス'")
yomi("丸太:まるた 和約:わやく 甥:おい 臣下:しんか 倉:くら 使者:ししゃ 密使:みっし 山道:やまみち")
people(""" claret:{n:'ギヨーム・クラレ',y:'Guillaume Claret',k:'ボエモンの軍の諸侯',t:'飢えと病気の広がる陣から、騎士50人をつれてぬけ出し、皇帝のもとへ走った。皇帝から、高い位とほうびをもらったという。',ch:19,col:GD},
 bryen:{n:'ブリュエンニオス',y:'Nikephoros Bryennios',k:'帝国の将軍。アンナ・コムネナの夫',t:'ボエモンとの話し合いをまとめた一人。学問が好きで、歴史の本を書いていたが、終わる前になくなった。妻のアンナが、そのつづきのつもりで『アレクシアス』を書いた。',ch:19,col:'#4a8ae0'}""")
chart(""" {h:860,nodes:{alexios:[180,60],anna:[60,230],bryen:[290,230],boemon:[180,430],guy:[60,600],claret:[300,600],tancred:[180,740]},as:{anna:{por:'anna2'}},rels:[
  {a:'alexios',b:'boemon',l:'待って勝つ',m:.62,ev:'matu19',t:'26年前に、いそいで戦って負けた町で、こんどは待ちつづけた。'},
  {a:'alexios',b:'bryen',l:'娘のむこ',m:.5,ev:'devol19',t:'大事な話し合いを、むこにまかせた。'},
  {a:'anna',b:'bryen',l:'夫婦',m:.3,ev:'devol19',t:'アンナは、夫や父の部下から聞いたことも、本に書いた。'},
  {a:'bryen',b:'boemon',l:'条件を決める',m:.5,ev:'devol19',t:'ことわりかけたボエモンを説得したのは、ブリュエンニオスだったという。'},
  {a:'boemon',b:'guy',l:'うたがいの手紙',m:.5,ev:'fumi19',t:'にせの手紙のせいで、ボエモンは弟をうたがった。'},
  {a:'boemon',b:'claret',l:'去っていく',m:.5,ev:'nige19',t:'こちらは、にせものではなく、ほんとうの裏切りだった。'},
  {a:'boemon',b:'tancred',l:'したがわない',m:.55,ev:'devol19',t:'タンクレードは、おじの結んだ約束を、みとめなかった。'}]}""")
events(""" {id:'mata19',ch:19,y:'1107年 10月',n:'26年ぶりの町',img:'futa',t:'ボエモンは大軍をつれて海をわたり、デュッラキウムをかこんだ。父ロベールと来た1081年と、同じ道、同じ町である。今回、町を守っていたのは、皇帝と同じ名前のおい、アレクシオス・コムネノスだった。'},
 {id:'matu19',ch:19,y:'1107年〜1108年',n:'待つ皇帝',img:'futa:matu',t:'皇帝は、正面から戦わないことに決めた。山道という山道に兵を置き、木を切りたおしてふさぎ、海では船で食べ物を止めた。1081年には、待てという意見を聞かずに戦い、負けていた。'},
 {id:'tou19',ch:19,y:'1108年 春',n:'もえる船、もえる塔',img:'futa:tou',t:'春、ボエモンは、乗ってきた船を燃やした。兵に帰る道をあきらめさせるためだったという。だが、壁をくずす槌も、地下にほった道も、城壁より高い塔も、町の兵の火にやられた。'},
 {id:'michi19',ch:19,y:'1108年',n:'山道の戦い',img:'futa:yama',b:1,t:'弟ギーたちは、食べ物をさがして山道へ向かい、帝国の隊をやぶることもあった。だが、一つ道を開いても、皇帝はすぐに、また別の隊でふさいだ。'},
 {id:'fumi19',ch:19,y:'1108年',n:'にせの手紙',img:'futa:fumi',t:'アンナの本によると、皇帝は、ギーたち宛ての手紙を書いた。まるで、前からひそかに味方だったかのように。そして、わざとボエモンの手に入るようにした。手紙を信じたボエモンは、何日も人に会わなかったが、けっきょく、だれも罰しなかった。'},
 {id:'nige19',ch:19,y:'1108年 夏',n:'去っていく騎士',img:'futa:kura',t:'食べ物がなくなり、おなかの病気が広がった。馬も人も、つぎつぎにたおれた。ギヨーム・クラレという諸侯は、騎士50人をつれて皇帝のもとへ行き、ほうびをもらった。'},
 {id:'devol19',ch:19,y:'1108年 9月',n:'デヴォルの和約',img:'futa:devol',t:'ボエモンは皇帝の陣へ行き、皇帝の臣下になると約束した。アンティオキアは、ボエモンが生きているあいだだけ、皇帝からあずかる土地になった。だが、アンティオキアのタンクレードは、この約束をみとめなかった。'}""")
story(r"""const CH19=[
 {bg:'map:dev',tag:['1107年 10月','アドリア海'],t:'1107年10月。ボエモンの船団が、アドリア海をわたった。めざすのは、デュッラキウム。'},
 {bg:'futa',tag:['1107年 11月','デュッラキウム'],ev:'mata19',sp:'boemon',t:'……26年ぶりだ。あの門も、あの塔も、そのままだ。父上は、ちょうど、おまえの立っているあたりにいた。'},
 {bg:'futa',sp:'guy',right:1,t:'おれは、イタリアで留守番でした。父上の話は、人から聞くばかりで。……兄上。こんどは、おれもいます。'},
 {bg:'futa:matu',tag:['1107年 冬','帝国の山の陣'],sp:'paleo2',right:1,t:'陛下、敵の陣が見えます。いまなら、こちらの兵のほうが多い。打って出ますか。'},
 {bg:'futa:matu',ev:'matu19',sp:'alexios',t:'パレオロゴス。26年前、おまえは、待てと言った。わたしは聞かずに戦い、親衛隊をなくした。……こんどは、待つ。山道をふさげ。1ふくろの麦も、通すな。'},
 {bg:'futa:fune',tag:['1108年 春','デュッラキウムの浜'],sp:'guy',right:1,t:'兄上、本気ですか。船をぜんぶ燃やしたら、もう、イタリアへは帰れません。'},
 {bg:'futa:fune',sp:'boemon',t:'だから、燃やすのだ。帰る船があると思えば、兵は海ばかり見る。……見るのは、あの城壁だけでいい。'},
 {bg:'futa:tou',tag:['1108年 春','デュッラキウムの城壁の前'],ev:'tou19',t:'城壁より高い塔を作った。すると町の兵は、壁の内がわに、もっと高い足場を組み、油と火をあびせた。塔は、火の柱になった。'},
 {bg:'futa:jin',tag:['1108年 初夏','ボエモンの陣'],sp:'boemon',t:'海からは、もう3か月、船が来ない。……残りの麦は。'},
 {bg:'futa:jin',sp:'guy',right:1,t:'あと、4日ぶん。……東の山のむこうの村に、麦の倉があるそうです。道は、丸太でふさがれています。おれに行かせてください。'}
];
const B19=[
 {bgm:'',t:'山道には、切りたおした木が、先をとがらせて、つみ上げられていた。両がわの岩の上には、弓兵が見える。'},
 {sp:'guy',t:'丸太をどければ、通れる！ 倉まで行って、麦をつんで帰るだけだ。……陣で、みんなが待っている！'}
];
const T19A=[{t:'岩のかげから、帝国の旗があらわれた。山じゅうに、隊がかくれているらしい。'},{sp:'guy',t:'かまうな！ 前だけ見ろ。足を止めたら、かこまれるぞ！'}];
const T19B=[{t:'うしろの道でも、木のたおれる音がした。帰り道まで、ふさぐつもりだ。'}];
const CAP19=[{sp:'guy',t:'倉だ！ 麦が……ある！ つめるだけつめ。ふくろ一つも、落とすな！'},{t:'兵たちは、ふくろをかついで走りだした。うしろで、また、山が動きはじめていた。'}];
const POST19=[
 {bg:'futa:yama',tag:['1108年 夏','東の山道'],ev:'michi19',t:'麦は、5日でなくなった。もう一度行ってみると、道は、前よりも太い丸太で、ふさがれていた。となりの道も、そのとなりの道も。'},
 {bg:'futa:fumi',tag:['1108年 夏 夜','ボエモンの天幕'],sp:'boemon',t:'……皇帝の手紙を持った使いを、つかまえた。あて名は……「わが友、ギーどの。かねてのお約束のとおり」……。'},
 {bg:'futa:fumi',t:'ギーは昔、皇帝に仕えていた。ボエモンは、その夜から6日間、だれとも会わなかった。'},
 {bg:'futa:jin',tag:['1108年 夏','ボエモンの陣'],ev:'fumi19',sp:'boemon',t:'……ギー。おまえの持ち場は、いままでどおりだ。そこを守ってくれ。'},
 {bg:'futa:jin',sp:'guy',right:1,t:'……？　はい、兄上。'},
 {bg:'futa:matu',tag:['1108年 夏','帝国の山の陣'],sp:'paleo2',right:1,t:'陛下、ボエモンは、だれも罰しなかったそうです。せっかくの、にせの手紙でしたのに。'},
 {bg:'futa:matu',sp:'alexios',t:'そうか。……だが、6日のあいだ、軍は動かなかった。それで、じゅうぶんだ。'},
 {bg:'futa:kura',tag:['1108年 夏 夜','陣のはずれ'],pp:['claret'],bgm:'senate',ev:'nige19',sp:'claret',t:'声を立てるな。50騎、そろったか。……ここにいても、飢えて死ぬだけだ。皇帝は、来た者には、金も位もくださる。'},
 {bg:'futa:kura',bgm:'senate',sp:'claret',t:'ボエモンには、だれも言うなよ。……悪く思わないでくれ。もう、終わりなんだ。'},
 {bg:'futa:jin',tag:['1108年 夏の終わり','ボエモンの陣'],bgm:'off',t:'おなかの病気が、陣に広まった。朝になるたび、目をさまさない者がふえた。戦って死んだ者より、ずっと多かった。'},
 {bg:'futa:aru',tag:['1108年 9月','陣と陣のあいだ'],pp:['bryen'],sp:'boemon',t:'会ってもいい。ただし、わたしが天幕に入ったら、皇帝は、立ってむかえること。わたしは、ひざをつかぬ。頭も下げぬ。'},
 {bg:'futa:aru',sp:'bryen',right:1,t:'皇帝が立ってむかえることは、できません。……ですが、陛下は、あなたの手をお取りになるでしょう。席も、いちばん近くに用意いたします。'},
 {bg:'futa:devol',tag:['1108年 9月','デヴォル　皇帝の天幕'],sp:'alexios',t:'よく来た、ボエモン。……おたがい、年をとったな。はじめて会ったとき、わたしは皇帝になったばかりで、おまえは、父親のとなりで馬に乗っていた。'},
 {bg:'futa:devol',sp:'boemon',right:1,t:'……あの日は、わたしたちが勝った。'},
 {bg:'futa:devol',sp:'alexios',t:'そうだ。だから、わたしは、待つことをおぼえた。……アンティオキアは、おまえが生きているあいだ、わたしの臣下としておさめよ。'},
 {bg:'futa:devol',ev:'devol19',bgm:'off',t:'長い沈黙のあと、ボエモンは、聖書に手をおいた。11年前、都でしたのと、同じ誓いだった。'},
 {bg:'futa:kae',tag:['1108年 秋','デュッラキウムの浜'],bgm:'off',t:'ボエモンは、皇帝の用意した船で、イタリアへ帰った。アンティオキアへ向かう船には、乗らなかった。'}
];""")
battle(r"""/* ---------- 第19章 ふさがれた山道：丸太をどけて、麦の倉へ ---------- */
const MAPYA=['KKKIIKKK','KKPPPPKK','APPPPPPA','KXXKKXXK','KPPPPPPK','APPPPPPA','KKXXXXKK','PPPPPPPP','PPPPPPPP','PPPPPPPP'];
const LOG19=[];function mkUnitsYA(){
 const R=o=>bu(Object.assign({side:'r',ban:null},o)),E=(id,name,sk,x,y,o={})=>bu(Object.assign({side:'e',ban:null,id,name,sk,x,y,mhp:18,atk:7,def:4,mov:3,mode:'atk'},o)),S1=(id,x,y)=>E(id,'岩の上の弓兵','byc',x,y,{mhp:16,def:3,atk:6,mode:'snipe',rng:3,bow:4,bowT:'矢！',mov:0});
 const a=[R({id:'hero',name:'ギー',sk:'guyf',ld:1,big:1,ban:'#8a3a4a',x:3,y:8,mhp:36,atk:10,def:6,mov:4}),R({id:'k1',name:'ノルマンの騎士',sk:'kis',big:1,x:4,y:8,mhp:32,atk:11,def:5,mov:4}),R({id:'k2',name:'ノルマンの騎士',sk:'kis',x:2,y:8,mhp:30,atk:10,def:5,mov:4}),R({id:'f1',name:'フランスの兵',sk:'ps',x:5,y:8,mhp:24,atk:8,def:4,mov:4}),R({id:'f2',name:'フランスの兵',sk:'ns',x:3,y:9,mhp:24,atk:8,def:4,mov:4}),R({id:'x1',name:'弩の兵',sk:'gen',x:4,y:9,mhp:20,atk:7,def:3,mov:4,pila:7,sling:true}),
  S1('s1',0,5),S1('s4',7,2),E('a1','帝国の兵','by',2,5,{mode:'hold'}),E('a2','帝国の兵','ba',5,5,{mode:'hold'}),E('a3','帝国の兵','by',3,4,{mode:'hold'}),E('b1','倉を守る兵','ba',3,1,{mode:'hold'}),E('b2','倉を守る兵','by',4,1,{mode:'hold'}),
  E('ka','カンタクゼノス','bry',4,2,{big:1,ban:'bz',mhp:22,atk:8,def:4,mode:'hold'})];
 a.forEach(u=>{u.hp=u.mhp;u.done=false;u.gone=false;});return a;
}
async function turnYA(){const t=F.turn;S.busy=true;
 const E=(id,x,y,sk='by')=>({id,name:'かけつけた帝国の兵',sk,side:'e',x,y,pila:0,shield:false,mhp:18,atk:7,def:4,mov:4,mode:'atk'});
 if(t===3){await talk(T19A);spawnU(E('v1',1,4),[[2,4],[1,5]]);U.forEach(e=>{if(e.side==='e'&&!e.gone&&e.id[0]==='a')e.mode='atk';});}
 if(t===5){await talk(T19B);spawnU(E('r1',0,8),[[0,9],[0,7]]);}
 if(t===7)U.forEach(e=>{if(e.side==='e'&&!e.gone&&e.mode==='hold')e.mode='atk';});
 if(t>=10)for(const i of t>=14?[0,1]:[t%2])spawnU(Object.assign(E('w'+t+i,i?0:7,9,i?'by':'ba'),t>=14?{mhp:24,atk:10}:{}),[[i?1:6,9],[i?0:7,8]]);
 S.busy=false;render();}
function decorYA(g){const np=o=>o.traverse(q=>q.userData.noPick=1),ad=(o,x,y,z,r=0,s=1)=>{place(o,x,y,z,r,s);np(o);g.add(o);return o;};LOG19.length=0;
 for(let y=0;y<H;y++)for(let x=0;x<W;x++){const c=MAP[y][x],p=wp(x,y);if(c==='K'){for(let i=0;i<2;i++)ad(mesh(new THREE.DodecahedronGeometry(rr(.34,.52)),M(i?'#8a9078':'#98a084')),p.x+rr(-.2,.2),.18,p.z+rr(-.2,.2),rr(0,3));if((x*3+y)%4===0)ad(pine(rr(.7,1.0)),p.x+.1,.3,p.z);}if(c==='X'){const l=ad(maruta(.95),p.x,0,p.z,0,.95);l.userData.k=x+','+y;LOG19.push(l);}}
 for(const s of [-1,1])for(let i=0;i<9;i++)ad(mountain(rr(2.2,3.4),rr(1.6,3.0),false,i%2?'#8a9078':'#7f8a6a'),s*rr(W/2+2.0,W/2+5),-.2,-H/2-1+i*1.1);for(let i=0;i<16;i++)ad(pine(rr(1.0,1.6)),(i%2?1:-1)*rr(W/2+.6,W/2+2),0,rr(-H/2,H/2-2));
 {const z=wp(3,0).z-1.1;for(const x of [-.75,.75]){ad(ie(x>0?1:0),x,0,z,0,1.2);}for(let i=0;i<6;i++){const s=mesh(sph(.16,7,5),M('#d8bc84'),-1.6+i*.64,.13,z+.75);s.scale.y=.8;np(s);g.add(s);}}
 ad(hata('bz'),-1.9,0,wp(3,1).z,0,1.2);}""",
r""" dyrr2:{id:'dyrr2',pside:'ギーの隊',name:'ふさがれた山道',era:'1108年 初夏',par:8,map:MAPYA,pre:B19,units:mkUnitsYA,decor:decorYA,onTurn:turnYA,ume:true,umeL:'丸太をどける',umeP:'どけた！',umeC:'P',umeF:(x,y)=>{const l=LOG19.find(o=>o.userData.k===x+','+y);if(l)l.visible=false;},capt:'I',captN:2,captPop:'倉に着いた',captT:CAP19,needCapt:true,quiet:true,minR:.2,winH:'麦を運んだ',gcol:'#8a9068',arrow:3,eauraT:'大将のはげまし',
  tn:{P:'山道',X:'丸太のさく',K:'岩山',A:'岩の上',I:'麦の倉'},tx:{X:'となりの部隊が「丸太をどける」と、通れるようになる',I:'味方が2部隊入れば、麦を運び出せる',A:'弓兵がいる'},top:{P:['#a8a074','#a29a6e'],X:['#8a7a54','#84744e'],K:['#7f8668','#798062'],A:['#98a084','#929a7e'],I:['#e8c878','#e2c272']},
  note:'山のおくの<b>麦の倉</b>（黄色いマス）に、<b>2部隊</b>が入れば終わる。道は<b>丸太のさく</b>で2か所ふさがれている。となりに立って「丸太をどける」と、通れるようになる。ぜんぶどける必要はない。岩の上の弓兵は、3マス先まで射てくる。長くいると、うしろからも敵が来る。',
  goal:['麦の倉に、2部隊が入る','ギー（金の輪）が退く'],
  fail:{unrest:{title:'運ぶ者がいない',msg:'倉には着いたが、麦を運んで帰れる者が、ほとんどのこっていなかった。',hist:'山道の戦いで勝つことはあっても、そのたびに兵はへり、かわりは来なかった。',lines:[{bg:'futa:jin',tag:['','ボエモンの陣'],sp:'guy',right:1,t:'……これだけしか、運べませんでした。'}]},senate:{title:'道はふさがれた',msg:'日がたつうちに、うしろの道まで、丸太でふさがれてしまった。',hist:'皇帝は、一つの道がやぶられると、すぐに別の隊を送って、またふさいだ。',lines:[{bg:'futa:yama',tag:['','東の山道'],sp:'guy',t:'前も、うしろも……。'}]}}}""",
"dyrr2:'さくの丸太は、1か所だけどければ通れる。みんなで同じ所を通ろう。岩の上の弓兵は、弩で射るか、相手にせずに走りぬける。倉の前の兵は、2部隊でかこんでたおそう。'")
chapter("next:'つぎの章：ふたたびデュッラキウム","{short:'第19章',sub:'第19章',name:'ふたたびデュッラキウム',year:'1107年〜1108年',from:'map:nisi',pre:CH19,battle:'dyrr2',post:POST19,\n  did:'ボエモンは、父と来た町をふたたびかこんだ。だが皇帝は戦わずに待ちつづけ、飢えと病気にやぶれたボエモンは、デヴォルで皇帝の臣下になると誓った。',\n  learn:'アレクシオスは、昔の失敗から「待つ」ことを学んだ。ボエモンは、昔うまくいった方法を、もう一度くり返した。27年のあいだに、二人の立場は入れかわっていた。',\n  next:'つぎの章：のこったもの（準備中）'}")
# ---- しくみ：「石でうめる」の言葉とあとのマスを、戦いごとに変えられるようにする ----
rep("""class=\"go2\">石でうめる</button>'""","""class=\"go2\">'+(BD.umeL||'石でうめる')+'</button>'""")
rep("setTile(t[0],t[1],'e');pop(u,'石でうめた','s');await wait(450);","setTile(t[0],t[1],BD.umeC||'e');if(BD.umeF)BD.umeF(t[0],t[1]);pop(u,BD.umeP||'石でうめた','s');await wait(450);")
lib.save()
b=open('tests/bot.py').read();a=""",'11':"{c:'I',ids:['fu','k1','k3','k2']}\""""
assert a in b
if "'19':" not in b: open('tests/bot.py','w').write(b.replace(a,a+""",'19':"{c:'I',ids:['k1','k2','f1','f2']}\""""))
