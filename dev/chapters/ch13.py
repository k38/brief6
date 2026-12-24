# 第13章「アンティオキアの戦い」（戦い：せまい橋から、1ターンに1隊ずつ出て列をつくる）
import sys;sys.path.insert(0,'chapters')
import lib;from lib import *
kn(""" duq:{c:'#2a6a8a',m:'#d0a848',md:'#9a7430',lam:1,hl:'turk',w:'bare',be:1,hr:'#1c1410',cp:'#e8e0cc',sk:'#d8a67a'},                   /* ドゥカーク */
 duq2:{c:'#2a6a8a',m:'#8a8a78',md:'#66685c',lam:1,hl:'turk',w:'spear',sh:'round',sc:'#2a6a8a',s2:'#e8e0cc',be:1,hr:'#1c1410',sk:'#cf9a6c'},
 ahm:{c:'#6a5a3a',m:'#7a6a50',md:'#5a4c38',lam:1,hl:'turk',w:'bare',be:2,hr:'#3a3028',cp:'#4a5a6a',sk:'#c89468'},                      /* アフマド */
 hug:{c:'#2a4aa0',hl:'nas',hr:'#a87a44',be:1,w:'spear',sh:'kite',sc:'#2a4aa0',s2:'#e8c458',sp:'c',cp:'#2a4aa0',sk:'#ecc4a4',ju:1},
 rei:{c:'#8a6a2a',hl:'nas',hr:'#6a4426',be:1,w:'spear',sh:'kite',sc:'#8a6a2a',s2:'#f0e6d0',sp:'c',cp:'#5a4a2a',sk:'#e4b490',ju:1}""")
scene(r"""/* 橋の門から。base=門の中、祝福 emi=前の夜、アミールたち wata=橋をわたる隊 ke=待つケルボガ kati=からの陣 siro=山の上の城の旗 saru=去っていくケルボガ */
function scHasi(){seed=1131;const g=new THREE.Group();const sD=sky('#5a9cdc','#f4e8c8','#a4a468'),sN=sky('#0a1024','#28305a','#0c0e18'),sE=sky('#6a78b0','#f8c890','#8a7858');g.add(sD,sN,sE);const sun=dayL(g);const gd=new THREE.Group();flatGround(gd,'#a8a45c');g.add(gd);const far=new THREE.Group();for(let i=0;i<9;i++)far.add(place(mountain(rr(7,11),rr(3,6),false,'#9a9880'),-30+i*7.5,-.2,rr(-56,-42)));g.add(far);
 const P=PH(g,['base','emi','wata','ke','kati','siro','saru']);const W=[],R=[],K=[];const p=(k,...a)=>{const q=put(P[k],...a);W.push(q);return q;};const rd=(k,sk,c,x,z,r,s,o={})=>{const q=rider(sk,c,o);place(q,x,0,z,r,s);q.userData.b=rnd()*6;q.userData.k=k;P[k].add(q);R.push(q);return q;};const hi=(k,x,z,s=.9)=>{const q=kagari(s);place(q,x,0,z);P[k].add(q);K.push(q.userData.f);};
 {const q=P.base;const m=mesh(new THREE.PlaneGeometry(30,40).rotateX(-Math.PI/2),M('#9a8c70'),0,.012,-12,false);q.add(m);for(let i=0;i<4;i++)for(const s of [-1,1])q.add(place(jouB(2,3.2),s*(2.6+i*2),0,-6));for(const s of [-1,1])q.add(place(touB(4.2,1.3),s*2.1,0,-5.9));bx(q,2.9,.9,.7,'#cbb894',0,3.1,-6);for(const s of [-1,1])q.add(place(ishi(1),s*3.6,0,-1.5,-s*Math.PI/2,2.1));for(let i=0;i<14;i++)p('base',['kis','ps','pb'][i%3],(i%2?1:-1)*(.62+(i%4>1?.72:0)),-1.0-Math.floor(i/4)*1.05,0,1.42);p('base','boj',-.55,.6,HL-.5,1.62);const b=p('base','bi',.55,.6,HR+.5,1.5);{const s=new THREE.Group();cy(s,.014,.014,1.7,'#8a5a3a',0,.85,0,0,0,0,5);const t=mesh(cone(.045,.2,5),M('#b8b0a0'),0,1.8,0);s.add(t);place(s,.95,0,.45,0,1.1);q.add(s);}}
 {const q=P.emi;q.add(place(tento('#e8dcc0','#2a6a8a'),0,0,-3.8,0,2.2),place(hata('#2a6a8a'),-1.5,0,-1.6,.1,1.9));for(let i=0;i<12;i++)q.add(place(tento('#d8c8a8',['#1f6a62','#8a2a2a','#2a2a5a'][i%3]),(i%2?1:-1)*rr(3.4,9),0,rr(-14,-4),0,1.3));hi('emi',0,-.6,.9);glowL(q,0,1.8,.9,1.2,8);p('emi','duq',-.6,.55,HL-.5,1.52);p('emi','soq',.6,.55,HR+.5,1.52);p('emi','tk0',-1.4,-.5,HL-.3);p('emi','emr0',1.4,-.6,HR+.3,1.5);q.add(stars(),moonM(14,22,-70,2.3));}
 {const q=P.wata;const mc=antMachi();mc.position.set(1.6,0,3.2);q.add(mc);for(let i=0;i<12;i++){const s=p('wata',['kis','ps','pb','kis'][i%4],(i%2?.34:-.34),.3-i*.82,Math.PI+(i<4?-.15:0),1.36);if(i>2)s.userData.hy=1;s.position.y=i>3&&i<11?.8:0;}rd('wata','hug','bay',-.75,.9,Math.PI-.35,1.42,{flag:'#2a4aa0'});rd('wata','fla2','grey',.95,-.2,Math.PI+.3,1.42,{flag:'#c8a23a'});}
 {const q=P.ke;q.add(place(hata('#2a2a5a'),-1.55,0,-1.2,.1,2.0),place(hata('se'),1.7,0,-1.6,.1,1.9),place(tento('#e8dcc0','#2a2a5a'),2.6,0,-4.4,0,2.0));p('ke','keb',-.5,.6,HL-.6,1.56);p('ke','emr0',.55,.55,HR+.6,1.5);for(let i=0;i<14;i++)rd('ke','tk',HC[i%5],-4.4+(i%7)*1.35,-3.4-Math.floor(i/7)*1.8,Math.PI+rr(-.4,.4),1.3,{flag:i%5===2?'se':null});}
 {const q=P.kati;for(const [x,z,c,s] of [[-1.9,-2.8,'#2a2a5a',1.8],[1.9,-3.2,'#8a2a2a',1.8],[0,-5.6,'#1f6a62',1.9],[-4.2,-5.4,'#d8a83a',1.6],[4.3,-5.8,'#2a6a8a',1.6]])q.add(place(tento('#e8dcc0',c),x,0,z,-x*.1,s));{const h=hata('#2a2a5a');place(h,.5,.05,-.7,.5,1.8);h.rotation.z=1.44;q.add(h);}for(const [x,z] of [[-1.3,-.6],[1.25,-.9]]){const b=new THREE.Group();bx(b,.5,.28,.32,'#7a4a2a',0,.14,0);for(let i=0;i<7;i++)sp(b,.06,['#d8a860','#c84a3a','#e0b870'][i%3],-.16+(i%4)*.11,.31,(i%2-.5)*.12);place(b,x,0,z,rr(-.4,.4),1.2);q.add(b);}q.add(place(rakuda(),-2.6,0,-1.4,-1.8,1.25),place(hituji(),1.9,0,-.5,-.8,1.3),place(hituji('#d8ccb8'),2.3,0,-.9,-1.4,1.3));p('kati','ps',-.55,.55,HL-.6);p('kati','w1',.4,.6,HR+.5,1.44);p('kati','kis',1.4,.1,HR+.4);p('kati','pb',-1.5,.2,HL-.3);smoke(q,3.4,.4,-10,8,1.8);}
 {const q=P.siro;const m=mesh(cyl(6.5,9,1.2,18),M('#a09a68'),0,-.6,-2.5);q.add(m);for(let i=0;i<5;i++)q.add(place(jouB(2,2.4),-4+i*2,0,-4.4));q.add(place(monB2(2.1),0,0,-4.25,0,.95));for(const s of [-1,1])q.add(place(touB(4.4,1.5),s*2.5,0,-4.4));for(let i=0;i<9;i++)q.add(place(mountain(rr(6,10),rr(2,4),false,'#9a9880'),-30+i*7.5,-9,rr(-56,-40)));p('siro','ahm',0,-.6,Math.PI,1.5);p('siro','ray',-.72,.5,HL+.3,1.48);p('siro','boj',.72,.5,HR-.3,1.62);q.add(place(hata('bo'),.5,0,-2.3,.05,2.3));{const h=hata('ro');place(h,.35,.05,.15,2.7,1.5);h.rotation.z=1.44;q.add(h);}p('siro','tk0',-1.5,-1.9,Math.PI+.2);p('siro','tk0',1.5,-1.9,Math.PI-.2);}
 for(let i=0;i<8;i++)rd('saru',i?'tk':'keb',i?HC[i%5]:'white',i?-1.8+((i-1)%4)*1.25:-.1,i?-1.5-Math.floor((i-1)/4)*1.6:.4,Math.PI+.45,i?1.36:1.54,{deco:!i,flag:null});
 const cams={base:[0,1.05,-1.4,.3,1.25,6.5],emi:[0,.95,-.6,-.3,.95,5.9],wata:[0,1.3,-2.2,.35,1.6,8.2],ke:[0,1.05,-1.4,.3,1.1,6.4],kati:[0,1.0,-1.2,-.3,1.1,6.4],siro:[0,1.45,-1.8,.04,1.0,7.6],saru:[0,1.05,-1.2,-.4,1.1,6.4]};return scRet({g,fog:['#ece2bc',20,85],cams,on(v){const k=P[v]?v:'base';for(const q in P)vis(P[q],q===k);vis(gd,k!=='siro');vis(far,k!=='wata'&&k!=='siro');const n=k==='emi',e=k==='base'||k==='saru';vis(sN,n);vis(sE,e);vis(sD,!n&&!e);sun.intensity=n?.28:.88;sun.color.set(n?'#9ab0f0':e?'#ffd8b0':'#fff2d6');const f=n?'#182038':e?'#ecc8a0':'#ece2bc';this.fog=[f,n?10:20,n?46:85];if(scene.fog&&cur===this)scene.fog.color.set(f);},update(t){const y=W.map(q=>q.position.y);step(W,t,1.7,.006);W.forEach((q,i)=>{if(y[i]>.5)q.position.y+=.0;});for(const q of W)if(q.userData.hy&&q.position.z<-2.1&&q.position.z>-8.4)q.position.y=.8;R.forEach(r=>{const k=r.userData.k;if(P[k].visible)gallop(r.userData.h,t*(k==='saru'?8:2)+r.userData.b,k==='saru'?.8:.08);});smokeTick(P.kati,t);K.forEach((f,i)=>f.scale.y=1+.2*Math.sin(t*11+i));}});}""","hasi:scHasi")
por(r""" dukak:svgP(kao('#d8a67a',23,30)+kusS('#2a6a8a','#e8e0cc')+mayu(4,3.2,'#1c1410')+me(76,1.05)+hana()+kuti(-1)+hige('#1c1410',1)+`<path d="M44 52 C46 34 60 18 70 4 C80 18 94 34 96 52Z" fill="#c8b070"/><path d="M38 60 Q70 44 102 60 L100 50 Q70 34 40 50Z" fill="#2a4a5a"/>`),
 ahmad:svgP(kao('#c89468',24,30)+kusS('#6a5a3a','#4a5a6a')+mayu(1,3.2,'#3a3028')+me(76,1)+hana()+siwa+kuti(0)+hige('#3a3028',3)+`<path d="M44 52 C46 34 60 18 70 4 C80 18 94 34 96 52Z" fill="#9aa2aa"/><path d="M38 60 Q70 44 102 60 L100 50 Q70 34 40 50Z" fill="#5a4a30"/>`)""",
"dukak:'ドゥカーク',ahmad:'アフマド'")
yomi("列:れつ 祝福:しゅくふく 領主たち:りょうしゅたち 降伏:こうふく 草:くさ 全軍:ぜんぐん 橋の門:はしのもん")
people(""" dukak:{n:'ドゥカーク',y:'Duqaq',k:'ダマスカスのあるじ',t:'アレッポのリドワーンの弟で、兄とは仲が悪かった。ケルボガの軍にくわわったが、勝ったあとにケルボガが大きな力を持つことを、おそれていた。戦いのさなかに、兵をひきいて退いた。',ch:13,col:'#3fc0a8'},
 sokman:{n:'ソクマン',y:'Soqman',k:'アルトゥク家の将軍',t:'東の地方をおさめるトルコ人の将軍。リドワーンの軍にくわわって湖のほとりで戦い、こんどはケルボガとともに来た。ほかの領主が退いたあとも、のこって戦ったと伝えられる。',ch:13,col:'#3fc0a8'},
 ahmad:{n:'アフマド・イブン・マルワーン',y:'Ahmad ibn Marwan',k:'山の上の城を守っていた将軍',t:'ケルボガから城をまかされていた。戦いのゆくえを上から見て、降伏を決めた。レーモンの旗をことわって、ボエモンの旗をかかげた。前からボエモンと約束していたともいわれる。',ch:13,col:'#3fc0a8'}""")
chart(""" {h:880,nodes:{kerboga:[180,60],dukak:[60,230],sokman:[300,230],boemon:[180,420],ademar:[60,560],flandre:[300,560],ahmad:[180,660],raymond:[60,800]},rels:[
  {a:'kerboga',b:'dukak',l:'信じ合えない',m:.5,ev:'emir13',t:'領主たちは、ケルボガのいばった態度に腹を立てていた。'},
  {a:'kerboga',b:'sokman',l:'さいごまで戦う',m:.5,ev:'emir13',t:'ソクマンたちは、ほかの領主が退いたあとも、のこって戦ったという。'},
  {a:'kerboga',b:'boemon',l:'アンティオキアの戦い',m:.55,ev:'tatakai13',t:'ケルボガは、敵がぜんぶ出てくるのを待ってから、まとめてたおそうとした。'},
  {a:'ademar',b:'boemon',l:'槍を持って進む',m:.5,ev:'tatakai13',t:'アデマールの隊には、見つかったばかりの槍が運ばれていた。'},
  {a:'flandre',b:'boemon',l:'さいしょの隊',m:.5,ev:'tatakai13',t:'ユーグとフランドル伯の隊が、いちばん先に橋をわたった。'},
  {a:'ahmad',b:'boemon',l:'旗をかかげる',m:.45,ev:'siro13',t:'アフマドは、ボエモンにだけ城をわたすと言った。'},
  {a:'ahmad',b:'raymond',l:'旗をことわる',m:.5,ev:'siro13',t:'レーモンの旗は、すぐに下ろされた。'}]}""")
events(""" {id:'emir13',ch:13,y:'1098年 6月27日',n:'まとまらない大軍',img:'hasi:emi',t:'ケルボガの軍は、いろいろな町の領主の集まりだった。領主たちは、ケルボガが勝てば、つぎは自分の町があぶないと考えていた。「戦いになったら、見すてよう」と、ひそかに決めていたと、イブン・アルアシールは書いている。'},
 {id:'matu13',ch:13,y:'1098年 6月28日 朝',n:'待ったケルボガ',img:'hasi:ke',t:'十字軍は、せまい橋の門から順に出てきた。「出てくるところを、順にたたこう」とすすめる者もいたが、ケルボガは、ぜんぶ出てくるまで待てと命じた。'},
 {id:'tatakai13',ch:13,y:'1098年 6月28日',n:'アンティオキアの戦い',img:'hasi:wata',b:1,t:'十字軍は6つの隊で橋をわたり、列をつくった。敵の一隊がうしろにまわると、ボエモンはすぐに、レナルドを大将にした7つめの隊をつくってふせいだ。敵は草に火をつけて足を止めようとしたが、ドゥカークたちが退くと、大軍はくずれた。白い馬に乗った聖人たちが助けに来た、という話も伝えられている。'},
 {id:'jin13',ch:13,y:'1098年 6月28日',n:'のこされた陣',img:'hasi:kati',t:'ケルボガの陣には、食べ物も家畜も、天幕もそのままのこっていた。にげおくれた人びとが殺され、その中には女の人もいたことを、十字軍の側の本も書いている。'},
 {id:'siro13',ch:13,y:'1098年 6月28日',n:'山の上の城の旗',img:'hasi:siro',t:'城のアフマドは、戦いの結果を見て降伏した。はじめに手わたされたレーモンの旗を下ろし、ボエモンの旗をかかげた。こうして、町のほとんどがボエモンの手に入ったが、レーモンも橋の門と総督の館をはなさなかった。'}""")
story(r"""const CH13=[
 {bg:'hasi:emi',tag:['1098年 6月27日 夜','ケルボガの軍の陣'],pp:['dukak'],ev:'emir13',sp:'dukak',t:'あのケルボガという男、どうも気に入らん。まるで、われわれの王のようなふるまいだ。'},
 {bg:'hasi:emi',sp:'sokman',right:1,t:'だが、いまは敵が先だろう。ばらばらになれば、われらも、つぎつぎにやられるぞ。'},
 {bg:'hasi:emi',sp:'dukak',t:'……あの男が勝てば、つぎにねらわれるのは、わたしのダマスカスかもしれん。いっそ、負けてくれたほうが……。'},
 {bg:'hasi',tag:['1098年 6月28日 朝','アンティオキアの橋の門'],sp:'ademar',right:1,t:'3日のあいだ、みなで断食し、いのりました。おそれることはありません。……さあ、門を開けましょう。'},
 {bg:'hasi',sp:'boemon_j',t:'隊は6つ。ユーグとフランドル伯から順に、橋をわたれ。出たら立ち止まらず、野に広がって列をつくる。わたしの隊は、いちばん最後だ。'},
 {bg:'hasi',t:'鎖の音がして、三週間ぶりに門が開いた。先頭の騎士が乗っているのは、ろばだった。それでも、だれも笑わなかった。'},
 {bg:'hasi:ke',tag:['1098年 6月28日 朝','ケルボガの本陣'],sp:'emir',nm:'ワッサーブ',right:1,t:'敵が、橋から出てきます。せまい所で、少しずつしか出られません。いま、順にたたけば……！'},
 {bg:'hasi:ke',ev:'matu13',sp:'kerboga',t:'待て。いま手を出せば、のこりは、また町へにげこむ。ぜんぶ出てきたところを、一度に、残らずたたくのだ。'}
];
const B13=[
 {bgm:'',t:'さいしょの隊が、橋をわたりきった。野のむこうには、数えきれない旗がならんでいる。'},
 {sp:'flandre',right:1,t:'橋の前をあけろ！ つぎの隊が出てこられないぞ。前へ、横へ、広がれ！'}
];
const T13A=[{sp:'ademar',t:'さあ、わたしたちも行きましょう。この槍のうしろに、続いてください。'}];
const T13B=[{t:'川ぞいの草のかげから、別の敵の隊があらわれた。橋を、うしろからふさぐつもりだ。'},{sp:'boemon_j',t:'来たか。レナルド！ のこった者を集めて、7つめの隊をつくれ。うしろは、おまえにまかせる！'}];
const T13C=[{sp:'kerboga',t:'……もう、ぜんぶ出てきたのか。なぜだ、なぜ、くずれない。草に火をつけろ。けむりで、足を止めるのだ！'}];
const T13D=[{sp:'dukak',t:'これまでだ。……ダマスカスの兵は、引きあげる。旗をまけ。'},{sp:'kerboga',right:1,t:'なっ……ドゥカーク！ どこへ行く！ もどれ！'},{t:'一つの旗が消えると、となりの旗も、そのとなりの旗も、ゆれはじめた。'}];
const KATI13=[{sp:'kerboga',t:'ばかな……。わたしの軍は、敵の何倍もいたのだぞ。……敵に負けたのではない。味方に、負けたのだ。'}];
const POST13=[
 {bg:'hasi:saru',tag:['1098年 6月28日','東へ'],ev:'tatakai13',t:'大軍は、朝もやのように消えていった。ケルボガは、わずかな兵とともに、モスルへにげ帰った。'},
 {bg:'hasi:kati',tag:['1098年 6月28日','ケルボガの陣のあと'],ev:'jin13',sp:'junrei',t:'羊だ……。麦も、油も、こんなに……。きのうの夜は、木の葉のスープだったのに。'},
 {bg:'hasi:kati',bgm:'off',t:'にげおくれた人びとも、陣にのこっていた。その多くが、命をうばわれた。飢えていた者も、勝ったとたんに、うばう者になった。'},
 {bg:'hasi:siro',tag:['1098年 6月28日','山の上の城'],pp:['ahmad'],sp:'ahmad',t:'城をわたそう。……だが、これは、だれの旗だ。レーモン？ ちがう。わたしが約束したのは、ボエモンだ。'},
 {bg:'hasi:siro',ev:'siro13',sp:'raymond',t:'なんだと！ ……ボエモン。おぬし、いつのまに、そんな話を……。'},
 {bg:'hasi:siro',sp:'boemon_j',right:1,t:'わたしの旗を、いちばん高い所へ。……レーモンどの、会議で決めたはずだ。皇帝は、来なかった。'},
 {bg:'ant',tag:['1098年 6月の終わり','アンティオキア'],t:'山の上には、赤い旗。だが、橋の門と総督の館には、レーモンの兵が立てこもった。敵が去った町で、こんどは、味方どうしのにらみ合いが始まった。'}
];""")
battle(r"""/* ---------- 第13章 アンティオキアの戦い：せまい橋から、1ターンに1隊ずつ ---------- */
const MAPAN=['PPPPPPPP','PPPPPPPP','PPPPPPPP','PPPPPPPP','PPPPPPPP','PPPPPPPP','PPPPPPPP','RRRnnRRR','RRRnnRRR','QQQggQQQ'];
const HAN13=[[3,7],[4,7],[3,8],[4,8],[3,6],[4,6],[2,6],[5,6],[3,9]];
function mkUnitsAN(){
 const R=o=>bu(Object.assign({side:'r',ban:null},o)),E=o=>bu(Object.assign({side:'e',ban:null},o)),K=(id,col,x,y)=>E({id,name:'騎馬の弓兵',sk:'tk',cav:1,col,x,y,mhp:14,atk:6,def:2,mov:5,mode:'kite'}),A=(id,x,y,m,o={})=>E(Object.assign({id,name:'ケルボガの兵',sk:'tk0',x,y,mhp:20,atk:8,def:4,mov:3,mode:m,hon:m==='wait'?1:0},o)),D=(id,x,y,o={})=>A(id,x,y,'wait',Object.assign({name:'ダマスカスの兵',sk:'duq2',dam:1},o));
 const a=[R({id:'hero',name:'ボエモン',sk:'bohf',ld:1,big:1,ban:'bo',x:4,y:9,mhp:38,atk:11,def:6,mov:0}),
  R({id:'fl',name:'フランドル伯',sk:'fla2',cav:1,lan:1,big:1,deco:1,ban:'#c8a23a',col:'grey',x:3,y:6,mhp:30,atk:9,def:5,mov:4}),R({id:'hu',name:'ユーグ',sk:'hug',big:1,ban:'#2a4aa0',x:4,y:6,mhp:28,atk:9,def:5,mov:3}),R({id:'x1',name:'弩の兵',sk:'gen',x:3,y:7,mhp:20,atk:7,def:3,mov:3,pila:6,sling:true}),
  K('b1','bay',2,3),K('b2','dun',5,3),A('a1',1,3,'atk'),A('a2',6,2,'atk'),
  E({id:'ke',name:'ケルボガ',sk:'keb',cav:1,ld:1,big:1,deco:1,ridge:1,ban:'#2a2a5a',col:'white',x:3,y:0,mhp:42,atk:10,def:6,mov:4,mode:'wait',hon:1}),A('g1',2,1,'wait'),A('g2',4,1,'wait'),A('g3',3,1,'wait',{mhp:24}),D('d1',5,0),D('d2',6,0),D('d3',6,1),D('du',7,0,{name:'ドゥカーク',sk:'duq',cav:1,col:'black',big:1,ban:'#2a6a8a',mhp:28})];
 a.forEach(u=>{u.hp=u.mhp;u.done=false;u.gone=false;});return a;
}
async function turnAN(){const t=F.turn;S.busy=true;
 const G=(id,name,sk,o={})=>spawnU(Object.assign({id,name,sk,side:'r',ban:null,cav:0,pila:0,x:o.x||3,y:o.y||8,mhp:26,atk:9,def:5,mov:4},o),HAN13);
 if(t===2){G('go','ゴドフロワ','god2',{big:1,ban:'ro',mhp:32});G('g_1','馬をおりた騎士','kis',{x:4});}
 if(t===3){G('no','ノルマンディー公','nor2',{big:1,mhp:30});G('n_1','十字軍の歩兵','ps',{x:4,atk:8});}
 if(t===4){await talk(T13A);G('ade','アデマールの隊','ps',{big:1,ban:'po',mhp:34,def:6,atk:8,ld:0});G('a_1','南フランスの兵','pb',{x:4,atk:8});}
 if(t===5){await talk(T13B);for(const [i,x,y] of [[0,0,6],[1,1,6]])spawnU({id:'s'+i,name:'うしろへまわった兵',sk:i?'tk':'tk0',side:'e',cav:1,col:HC[i],x,y,pila:0,shield:false,mhp:i?14:20,atk:i?6:8,def:i?2:4,mov:4,mode:i?'kite':'atk'},[[0,5],[1,5],[0,4]]);G('re','レナルドの隊','rei',{big:1,ban:'#8a6a2a',mhp:30,def:6});G('ta','タンクレード','tanf',{x:4,big:1,mhp:30});const h=U.find(u=>u.id==='hero');h.mov=4;pop(h,'出るぞ！','s');}
 if(t===6){await talk(T13C);F.hi=[1,2,3];for(const x of F.hi)if(!unitAt(x,3))setTile(x,3,'y');hiAN(1);U.forEach(e=>{if(e.hon&&!e.dam&&!e.gone)e.mode='atk';});}
 if(t===7){await talk(T13D);for(const e of U.filter(u=>u.dam&&!u.gone))await leaveU(e);for(const e of U)if(e.side==='e'&&!e.gone){e.def=Math.max(0,e.def-1);pop(e,'うろたえた','r');paint(e);}}
 if(t===8&&F.hi){for(const x of F.hi)if(MAP[3][x]==='y')setTile(x,3,'P');hiAN(0);const k=U.find(u=>u.id==='ke');if(k&&!k.gone)k.mode='atk';}
 if(t>=10&&t%2===0&&t<=20)for(const [i,x] of [[0,2],[1,5]])spawnU({id:'z'+t+i,name:'ケルボガの兵',sk:'tk0',side:'e',x,y:0,pila:0,shield:false,mhp:22,atk:9,def:4,mov:4,mode:'atk'},[[x+1,0],[x-1,0],[x,1]]);
 for(const u of U)if(u.side==='r'&&!u.gone&&u.id!=='ade'&&u.hp<u.mhp){const a=U.find(o=>o.id==='ade'&&!o.gone);if(a&&md(a,u)===1){const h=Math.min(3,u.mhp-u.hp);u.hp+=h;paint(u);pop(u,'槍を見て +'+h,'s');}}
 S.busy=false;render();}
const FIRE13=[];function hiAN(on){for(const f of FIRE13)f.visible=!!on&&MAP[3][f.userData.x]==='y';}
function decorAN(g){const np=o=>o.traverse(q=>q.userData.noPick=1),ad=(o,x,y,z,r=0,s=1)=>{place(o,x,y,z,r,s);np(o);g.add(o);return o;};
 {const w=water(40,2.0,'#5a94b0');const z=(wp(0,7).z+wp(0,8).z)/2;w.position.set(0,-.05,z);np(w);g.add(w);for(const s of [-1,1])bxw(g,s*1.03,z);}
 for(let i=-3;i<=11;i++){if(i===3||i===4)continue;ad(jouB(1,1.5),i-3.5,0,H/2-.5);}for(const x of [-6,-3.6,-1.55,1.55,3.6,6])ad(touB(2.3,.9),x,0,H/2-.4);for(let i=0;i<14;i++)ad(ishi(i%4),-6+(i%7)*2,0,H/2+1.5+Math.floor(i/7)*1.8,rr(-.2,.2),1.1);
 for(let i=0;i<14;i++)ad(tento('#e8dcc0',['#2a2a5a','#1f6a62','#8a2a2a','#2a6a8a','#d8a83a'][i%5]),-7+(i%7)*2.3,0,-H/2-1.6-Math.floor(i/7)*1.9,0,.9);for(const [x,c] of [[-5,'se'],[-2,'#2a2a5a'],[1.4,'#8a2a2a'],[4.6,'#2a6a8a']])ad(hata(c),x,0,-H/2-.7,0,1.4);for(let i=0;i<12;i++){const s=i%2?1:-1;ad(zoki(rr(1.0,1.6)),s*rr(W/2+1.2,W/2+8),0,rr(-H/2,H/2-4));}
 FIRE13.length=0;for(const x of [1,2,3])for(const d of [-.25,.2]){const p=wp(x,3);const f=fire(.95);f.position.set(p.x+d,0,p.z+rr(-.2,.2));f.visible=false;f.userData.x=x;np(f);g.add(f);FIRE13.push(f);}}
function bxw(g,x,z){const m=mesh(box(.12,.3,2.1),M('#b8a480'),x,.14,z);m.userData.noPick=1;g.add(m);}""",
r""" antiochia:{id:'antiochia',pside:'十字軍',name:'アンティオキアの戦い',era:'1098年6月28日',par:10,map:MAPAN,pre:B13,units:mkUnitsAN,decor:decorAN,onTurn:turnAN,kill:['ke'],killT:KATI13,minR:.3,gcol:'#a8a45c',arrow:3,eauraT:'大将のはげまし',
  tn:{P:'草の野',n:'橋',R:'オロンテス川',Q:'城壁',g:'橋の門',y:'燃える草'},tx:{n:'ここが混むと、つぎの隊が出てこられない',y:'2ターンのあいだ、通れない'},top:{P:['#aca85e','#a6a258'],n:['#cbb894','#c5b28e'],R:['#5a94b0','#5690ac'],Q:['#c8b890','#c2b28a'],g:['#a8906a','#a38b65'],y:['#6a4a2a','#644626']},
  note:'ケルボガ（オレンジの輪）を退ければ勝ち。味方は、<b>毎ターン2部隊ずつ、橋から出てくる</b>。橋の前をあけて、横に広がろう。ケルボガの本隊は、6ターンめまで動かない。それまでに列をととのえる。<b>アデマールの隊</b>のとなりにいると、毎ターン体力が3もどる。敵はとちゅうで草に火をつけ、うしろからも回りこんでくる。',
  goal:['ケルボガ（オレンジの輪）を退ける','ボエモン（金の輪）が退く'],
  fail:{unrest:{hist:'十字軍の馬は200頭ほどしかのこっていなかった。ほとんどの騎士が、歩いて戦った。',lines:[{bg:'hasi',tag:['','橋の門'],sp:'ademar',t:'……生きて帰った者が、こんなに少ないとは。'}]},senate:{title:'日がくれた',msg:'戦いが長引き、つかれきった兵は、町へもどるしかなくなった。',hist:'食べ物のない十字軍にとって、この日に勝てなければ、もうつぎはなかった。',lines:[{bg:'hasi',tag:['','橋の門'],sp:'junrei',t:'もう、おなかがすいて、一歩も……。'}]}}}""",
"antiochia:'はじめの部隊は、橋の前に立ち止まらず、左右に広がろう。6ターンめまでは前へ出すぎず、近づく敵だけをたおす。本隊が動いたら、みんなでケルボガをかこむ。'")
chapter("next:'つぎの章：アンティオキアの戦い","{short:'第13章',sub:'第13章',name:'アンティオキアの戦い',year:'1098年 6月28日',from:'map:fil',pre:CH13,battle:'antiochia',post:POST13,\n  did:'飢えた十字軍は、橋の門から順に出て列をつくり、ケルボガの大軍をやぶった。山の上の城には、ボエモンの旗があがった。',\n  learn:'数でも、馬でも、食べ物でも、ケルボガのほうがずっと上だった。だが、いっしょに戦う領主たちは、おたがいを信じていなかった。敵がいなくなったとたん、こんどは十字軍の中でも、同じことが始まる。',\n  next:'つぎの章：だれの町か（準備中）'}")
lib.save()
