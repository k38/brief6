# 第6章「湖の町ニカイア」（戦いなし。作業：湖をどうふさぐ？）
import sys;sys.path.insert(0,'chapters')
import lib;from lib import *
kn(""" but:{c:'#2f4a8a',m:'#b8a060',md:'#8a7440',lam:1,hl:'bare',w:'bare',be:1,hr:'#2a1c14',hs:'bowl',cp:'#7a2468',sk:'#d8a880'},   /* ブトゥミテス */
 tat:{c:'#8a3a5a',m:'#c8a048',md:'#92702a',lam:1,hl:'byz',pl:'#f0e8d8',w:'sword',be:1,hr:'#1c1410',cp:'#4a2458',sk:'#cf9a6c'}      /* タティキオス */""")
scene(r"""/* ニカイアの西の湖。base=湖から食べ物をはこぶ小舟 hiku=陸で船を引く（作業） asa=朝、湖にうかぶ帝国の船 hata=総攻撃の朝、城壁に帝国の旗 */
function scMizu(){seed=1061;const g=new THREE.Group();const sD=sky('#5a9cdc','#f0e6c8','#98a068'),sN=sky('#101a34','#3a4468','#141420'),sA=sky('#6a98cc','#f8d8a8','#a89878');g.add(sD,sN,sA);const sun=dayL(g);
 const P=PH(g,['base','hiku','asa','hata','pel']);const W=[],B=[],F=[];const p=(k,...a)=>{const q=put(P[k],...a);W.push(q);return q;};const gr=(k,c)=>{const m=mesh(new THREE.PlaneGeometry(90,60).rotateX(-Math.PI/2),M(c),0,0,-20,false);m.receiveShadow=true;P[k].add(m);};
 const mizu=(k,z)=>{const w=water(90,50,'#4a90b8');w.position.set(0,.02,z-25);P[k].add(w);for(let i=0;i<9;i++)P[k].add(place(mountain(rr(7,11),rr(3,6),false,'#7a9488'),-30+i*7.5,-.2,rr(-56,-46)));};
 const kabe=(k,x0,z,n,r=0)=>{const q=new THREE.Group();for(let i=0;i<n;i++)q.add(place(jouB(2,2.2),i*2,0,0));for(let i=0;i<=n/2;i++)q.add(place(touB(3.2,1.1),i*4-1,0,0));place(q,x0,0,z,r);P[k].add(q);return q;};
 const bune=(k,x,z,r,s,ni)=>{const b=new THREE.Group();b.add(loft([{z:-1.2,t:.04,y:.55,b:.01,k:.3},{z:-.8,t:.26,y:.42,b:.14,k:.06},{z:.7,t:.28,y:.42,b:.16,k:.05},{z:1.15,t:.06,y:.52,b:.02,k:.28}],'#8a5a34'));bx(b,.44,.03,1.5,'#a8784a',0,.24,0);if(ni){for(let i=0;i<4;i++)sp(b,.13,i%2?'#d8b878':'#c8a468',(i%2-.5)*.24,.5,-.45+i*.27);cy(b,.09,.1,.2,'#8a5a34',0,.52,.75);}b.add(place(soldier(ni?'m2':'tk0'),0,.34,.95,0,.8));place(b,x,.02,z,r,s);b.userData.b=rnd()*6;P[k].add(b);B.push(b);return b;};
 gr('base','#a0a45c');mizu('base',-4.5);kabe('base',2.8,-7.2,7,-.35);P.base.add(place(monB2(2),4.6,0,-6.7,-.35,.7));bune('base',.9,-8.0,-1.3,1.2,1);bune('base',-1.6,-11.5,-1.2,1.1,1);bune('base',-4.4,-15.5,-1.1,1.05,1);p('base','boj',-.5,.5,HL-.7,1.62);p('base','tanj',.5,.45,HR+.7,1.5);p('base','ps',-1.45,-.6,-.3);p('base','pb',1.5,-.7,.1);for(let i=0;i<9;i++){const k=mesh(cone(.05,rr(.4,.7),4),M('#7a9048'),rr(-3,3),.25,-4.3+rr(-.2,.3));P.base.add(k);}
 gr('hiku','#7a8048');for(let i=0;i<20;i++)P.hiku.add(place(i%3?zoki(rr(1.3,2)):pine(rr(1.5,2.2)),(i%2?1:-1)*rr(2.9,9),0,rr(-22,-1)));P.hiku.add(mesh(box(3.0,.02,40),M('#b09a6c'),0,.006,-12,false));P.hiku.add(stars(),moonM(-12,22,-70,2.2));
 const sh=new THREE.Group();{sh.add(place(gale('bz'),0,.62,-3.4,Math.PI,1.05));for(const z of [-2.5,-4.4]){const c=new THREE.Group();bx(c,1.0,.12,.5,'#6a4628',0,.52,0);for(const s of [-1,1]){const w=mesh(cyl(.32,.32,.1,12),M('#5a3a22'),s*.6,.32,0);w.rotation.z=Math.PI/2;c.add(w);}place(c,0,0,z);sh.add(c);}for(const s of [-1,1])for(let i=0;i<2;i++){const u=usi(['#8a5a34','#6a4a34','#a8784a','#c8a878'][(i*2+(s+1)/2)]);place(u,s*.36,0,-.35-i*1.05,Math.PI,1.35);sh.add(u);W.push(u);}bx(sh,.05,.05,2.6,'#6a4628',0,.62,-1.2);for(const s of [-1,1]){const q=put(sh,s<0?'by':'by2',s*1.05,-.1,Math.PI+s*.12,1.42);W.push(q);bx(sh,.03,.03,2.3,'#c8b080',s*.86,.8,-1.35);}for(const s of [-1,1]){const q=put(sh,'by',s*1.1,-3.4,Math.PI,1.42);W.push(q);}}P.hiku.add(sh);for(const x of [-1.9,1.9]){const k=kagari(.9);place(k,x,0,-.9);P.hiku.add(k);F.push(k.userData.f);}glowL(P.hiku,0,2.0,1.8,1.5,10);
 mizu('asa',-2.6);gr('asa','#a0a45c');P.asa.children[P.asa.children.length-1].position.z=26.6;for(const [x,z,r,s] of [[-.9,-6.0,-.5,1.5],[1.7,-8.6,-.4,1.45],[-3.4,-10.2,-.6,1.4],[4.6,-12.6,-.4,1.4],[-.6,-14.2,-.5,1.35],[-6.8,-15,-.5,1.35]]){const b=new THREE.Group();b.add(gale('bz'));b.add(place(hata('bz'),0,.6,1.15,.2,1.05));b.add(place(soldier('by'),0,.34,-.2,0,.72));place(b,x,.02,z,Math.PI+r,s);b.userData.b=rnd()*6;P.asa.add(b);B.push(b);}p('asa','boj',-.5,.55,HL-.8,1.62);p('asa','but',.5,.5,HR+.8,1.5);p('asa','ps',1.5,-.4,.1);p('asa','by',-1.5,-.4,-.1);
 gr('hata','#a0a45c');{kabe('hata',-7,-6.4,8);for(let i=0;i<4;i++){const h=hata('bz');place(h,[-3.0,-1.3,.5,2.6][i],[.9,1.5,.9,1.4][i],-5.75,.1,1.5);P.hata.add(h);}for(const x of [-1.9,.1,2.1]){const s=put(P.hata,'by',x,-6.35,Math.PI,1.1);s.position.y=2.2;}for(const [x,z] of [[-1.7,-3.9],[1.75,-4.3]]){const l=new THREE.Group();for(const s of [-1,1])bx(l,.05,3.2,.05,'#8a6238',s*.17,1.6,0);for(let i=0;i<9;i++)bx(l,.34,.04,.04,'#8a6238',0,.25+i*.35,0);place(l,x,0,z);l.rotation.x=-.5;P.hata.add(l);}for(const [k,x,z,r] of [['pb',-1.35,-2.6,.2],['ps',1.35,-2.7,-.2],['ps',.35,-3.3,0],['pb',-.5,-3.0,.1]])p('hata',k,x,z,r);p('hata','boj',-.5,.55,HL-.7,1.62);p('hata','tanj',.5,.5,HR+.6,1.5);p('hata','ray',1.55,-.5,.2,1.48);}
 gr('pel','#98a058');for(let i=0;i<14;i++)P.pel.add(place(zoki(rr(1.2,2)),(i%2?1:-1)*rr(3.4,11),0,rr(-20,-3)));
 put(P.pel,'alx0',-.55,.6,HL-.4,1.5);put(P.pel,'tanj',.5,.65,HR+.5,1.5);put(P.pel,'boj',1.3,-.15,HR+.7,1.62);put(P.pel,'pal0',-1.4,-.4,HL-.5,1.46);put(P.pel,'tat',-.35,-1.35,Math.PI-.1,1.48);P.pel.add(place(tento('#d8c8d8','#7a2468'),.1,0,-4.0,0,2.3),place(hata('bz'),-1.5,0,-1.7,.1,1.9));for(const [x,z] of [[.55,-1.3],[.85,-1.55]]){const b=new THREE.Group();bx(b,.4,.24,.28,'#7a4a2a',0,.12,0);for(let i=0;i<7;i++)sp(b,.05,i%2?'#f0c84a':'#e0b030',-.14+(i%4)*.09,.26,i%2?.05:-.05);place(b,x,0,z,rr(-.4,.4),1.3);P.pel.add(b);}
 const api={reset(){sh.position.z=-1.6;},async pull(i,ok){const z0=sh.position.z;if(!ok){await tween(.5,k=>{sh.position.z=z0+Math.sin(k*Math.PI)*.12;});return;}await tween(1.2,k=>{sh.position.z=z0+ease(k)*.75;sh.position.y=Math.abs(Math.sin(k*Math.PI*4))*.03;});}};api.reset();
 const cams={pel:[0,.95,-.5,.3,.9,5.8],base:[0,1.1,-2.4,-.3,1.35,7.1],hiku:[0,1.1,-1.8,.55,1.5,7.0],asa:[-.2,1.1,-2.4,.3,1.45,7.2],hata:[-.1,1.5,-2.6,-.2,1.2,7.6]};return scRet({g,api,fog:['#e4e4cc',20,85],cams,on(v){const k=P[v]?v:'base';for(const q in P)vis(P[q],q===k);const n=k==='hiku',a=k==='asa'||k==='hata';vis(sN,n);vis(sA,a);vis(sD,!n&&!a);sun.intensity=n?.35:.88;sun.color.set(n?'#9ab0f0':a?'#ffe0b0':'#fff2d6');const f=n?'#222a44':a?'#f0dcc0':'#e4e4cc';this.fog=[f,n?10:20,n?46:85];if(scene.fog&&cur===this)scene.fog.color.set(f);if(n)api.reset();},update(t){step(W,t,1.7,.007);B.forEach(b=>{b.position.y=.02+Math.sin(t*1.3+b.userData.b)*.04;b.rotation.z=Math.sin(t*1.1+b.userData.b)*.025;});F.forEach((f,i)=>f.scale.y=1+.2*Math.sin(t*11+i*2));}});}""","mizu:scMizu")
rep("const P=PH(g,['base','hito','wakare']);","const P=PH(g,['base','hito','wakare','mitu']);")
rep(" const cams={base:[0,.95,-.6,-.3,.95,5.8],hito:"," dai('mitu');p('mitu','but',-.55,.65,HL-.4,1.5);p('mitu','tum',.5,.6,HR+.4,1.46);p('mitu','tk0',1.4,-.4,HR+.4);p('mitu','m1',.95,-1.5,Math.PI+.3);p('mitu','by',-1.45,-.5,HL-.3);glowL(P.mitu,0,2.0,1.6,.8,8,'#ffc890');\n const cams={mitu:[0,.95,-.5,-.3,.85,5.6],base:[0,.95,-.6,-.3,.95,5.8],hito:")
rep("'boe','anna','isu','chika']);","'boe','anna','isu','chika','oku']);")
rep("'boe','anna','isu','chika'])for(","'boe','anna','isu','chika','oku'])for(")
rep(" const cams={boe:[0,1.05,-2.0,"," put(P.oku,'alx0',-.6,.55,HL-.4,1.5);put(P.oku,'tum',.5,.6,HR+.35,1.46);put(P.oku,'kod',.05,.95,HR+.6,1.0);put(P.oku,'iren',-1.4,-.5,HL-.5,1.44);put(P.oku,'tum2',1.35,-.5,HR+.4);\n const cams={oku:[0,.9,-.5,.3,.85,5.6],boe:[0,1.05,-2.0,")
mapv(R=""" R.mizu=grp();R.mizu.add(hring(29.72,40.43,'#ffd25a',.5));
 R.fune=grp(route([[29.0,40.75],[28.75,40.6],[28.9,40.45],[29.1,40.42]],pur(),.035),route([[29.14,40.42],[29.3,40.42],[29.44,40.43]],red,.035));R.fune.add(hring(29.72,40.43,'#ffd25a',.5));R.fune.children[1].userData.at=2;
 R.tatu=grp(route([[29.78,40.38],[30.0,40.1],[30.3,39.85],[30.6,39.72]],red,.07));R.tatu.add(hring(29.72,40.43,'#ffd25a',.6));""",
labels="L('ニカイア',29.72,40.6,'big',.15,'mizu|fune'),L('湖',29.5,40.36,'sea',.05,'mizu|fune'),L('海',28.85,40.52,'sea',.05,'mizu|fune'),L('陸を引く',29.2,40.28,'hl',.15,'fune'),L('ニカイア',30.0,40.7,'big',.15,'tatu'),L('ドリュラエウムへ',30.7,39.5,'hl',.15,'tatu')",
cam="mizu:cm(29.4,40.45,5.6,2.6),fune:cm(29.35,40.45,5.6,2.6),tatu:cm(30.2,40.1,10,4.5)",tex="mizu:'aft',fune:'aft',tatu:'aft'")
por(r""" butou:svgP(kao('#d8a880',23,30)+kusS('#2f4a8a','#7a2468')+kamiS('#2a1c14','bowl')+mayu(1,3,'#2a1c14')+me(76,1.05)+hana()+kuti(1)+hige('#2a1c14',2)),
 tatik:svgP(kao('#cf9a6c',24,31)+kusS('#8a3a5a','#4a2458')+mayu(2,3.4,'#1c1410')+me(75,1)+`<path d="M70 78 L63 93 Q70 98 77 93 Z" fill="#f0c84a" stroke="#a87820" stroke-width="1.6"/>`+kuti(0)+hige('#1c1410',2)+kabuN('byz','#d8b858'))""",
"butou:'ブトゥミテス',tatik:'タティキオス'")
yomi("総攻撃:そうこうげき 財産:ざいさん 天幕:てんまく 身代金:みのしろきん 岸:きし 陸:りく 三方:さんぽう 小舟:こぶね 約束:やくそく")
people(""" butou:{n:'ブトゥミテス',y:'Boutoumites',k:'皇帝がいちばん信じた将軍の一人',t:'船をひきいて湖をふさいだ。そのいっぽうで、十字軍には知らせずに町の人びとと話し合い、ニカイアを皇帝にわたさせた。このあと、町の長官になった。',ch:6,col:BL},
 tatik:{n:'タティキオス',y:'Tatikios',k:'トルコ系の生まれの、帝国の将軍',t:'鼻をなくしていて、かわりに金属の鼻をつけていたと伝えられる。2000人の兵とニカイアの戦いにくわわり、このあとは案内役として十字軍といっしょに進む。',ch:6,col:BL}""")
chart(""" {h:880,nodes:{alexios:[180,60],butou:[65,250],tatik:[295,250],tuma:[65,480],boemon:[295,480],kilij:[65,680],tancred:[295,680]},rels:[
  {a:'alexios',b:'butou',l:'ひそかな命令',m:.55,ev:'himitu',t:'町を、十字軍ではなく、皇帝にわたすように話をつけよ、と命じた。'},
  {a:'alexios',b:'tatik',l:'案内役にする',m:.55,ev:'oku6',t:'タティキオスは、取りもどした町を皇帝の役人としてうけとる役目も持っていた。'},
  {a:'butou',b:'tuma',l:'町をわたす約束',m:.5,ev:'himitu',t:'町の人びとの命と財産を守り、スルタンの家族を大切にあつかうと約束した。'},
  {a:'tatik',b:'boemon',l:'いっしょに進む',m:.5,ev:'oku6',t:'アンティオキアまで、いっしょに旅をすることになる。'},
  {a:'kilij',b:'tuma',l:'夫婦',ev:'kazoku',t:'妻と子は都に送られ、のちに身代金なしで返された。'},
  {a:'boemon',b:'tancred',l:'誓いをすすめる',ev:'tenmaku',t:'ボエモンは、しぶるタンクレードに、皇帝への誓いをすすめたという。'}]}""")
events(""" {id:'kobune',ch:6,y:'1097年 5月〜6月',n:'湖からとどく食べ物',img:'mizu',t:'ニカイアの西側は、アスカニア湖（いまのイズニク湖）に面していた。十字軍は陸の側しかふさげず、食べ物やまきが小舟でとどいていた。レーモンの兵が塔をくずしても、町の人びとは夜の間に直してしまった。'},
 {id:'hune6',ch:6,y:'1097年 6月17日ごろ',n:'陸をこえた船',img:'mizu:hiku',t:'皇帝は、海から湖まで、船を車にのせて、牛と人の力で引かせた。湖にうかべた船には、旗やたいこ、ラッパをたくさんのせ、大軍に見せたという。'},
 {id:'himitu',ch:6,y:'1097年 6月',n:'ひそかな話し合い',img:'roum:mitu',t:'ブトゥミテスは、町を皇帝にわたせば、命と財産を守ると約束した。十字軍の諸侯には知らせなかった。もともと誓いでは、帝国の町は皇帝にわたす決まりだった。'},
 {id:'hata6',ch:6,y:'1097年 6月19日',n:'城壁の上の旗',img:'mizu:hata',t:'総攻撃の朝、城壁に帝国の旗があがり、ニカイアは16年ぶりに帝国の町にもどった。町の人びとはおそわれずにすんだが、町に入れてもらえなかった十字軍の兵には、不満がのこった。'},
 {id:'tenmaku',ch:6,y:'1097年 6月',n:'タンクレードの誓い',img:'mizu:pel',t:'まだ誓っていなかったタンクレードは、皇帝の大きな天幕いっぱいの宝をくれるなら誓う、と言ったと伝えられる。パレオロゴスともみ合いになったが、ボエモンにさとされて、しぶしぶ誓った。'},
 {id:'oku6',ch:6,y:'1097年 6月',n:'皇帝の忠告',img:'mizu:pel',t:'アレクシオスは、トルコ系の騎馬の弓兵がどう戦うかを、くわしく教えたという。にげる敵を追いすぎると、とりかこまれてしまう、という忠告だった。案内役には、将軍タティキオスをつけた。'},
 {id:'kazoku',ch:6,y:'1097年〜',n:'返された家族',img:'kyuden:oku',t:'スルタンの妻と子は都へ送られ、客のようにあつかわれて、のちに身代金なしで返された。帝国にとって、セルジューク朝は、これからもとなりの国だったからである。十字軍の人びとは、これにも怒った。'}""")
story(r"""const CH6=[
 {bg:'map:mizu',tag:['1097年 6月','ニカイア'],t:'ボエモンたちの側に、話をもどそう。スルタンの軍が去っても、ニカイアは落ちなかった。町の西側が、大きな湖に面していたからである。'},
 {bg:'mizu',tag:['1097年 6月','ニカイアの西の湖'],ev:'kobune',t:'三方を十字軍がかこんでも、湖だけはふさげない。夜が明けると、きょうも、食べ物やまきをつんだ小舟が、町へ入っていく。'},
 {bg:'mizu',sp:'tancred',right:1,t:'見てくださいよ、おじ上。あいつら、手までふっていますよ！'},
 {bg:'nik:juji',tag:['1097年 6月','ニカイアをかこむ陣'],sp:'raymond',right:1,t:'わしの兵が、きのう、塔の足もとをほりくずした。ところが、朝には、もう直っておった。……元気な者どもだ。'},
 {bg:'nik:juji',sp:'boemon_j',t:'食べ物があるかぎり、町は負けない。湖の道を、なんとかしなければならないのだ。'},
 {work:'mizuumi'},
 {bg:'map:fune',tag:['1097年 6月','海から湖へ'],t:'皇帝アレクシオスは、すぐに船を用意させた。船は海ぞいに進み、そこから先は、丘をこえて湖まで引かれていった。'},
 {bg:'mizu:asa',tag:['1097年 6月17日ごろ','朝の湖'],pp:['butou'],ev:'hune6',t:'つぎの朝、町の人びとは目をうたがった。きのうまで何もなかった湖に、旗を立てた船がならび、たいことラッパが鳴りひびいている。'},
 {bg:'mizu:asa',sp:'butou',right:1,t:'旗を多めに立てておきました。遠くからは、数えきれないほどの大軍に見えるでしょう。'},
 {bg:'mizu:asa',sp:'boemon_j',t:'たいしたものだ。これで、町は袋のねずみ。……あとは、いっせいに攻めるだけだな。'},
 {bg:'roum:mitu',tag:['1097年 6月','ニカイアの宮殿'],ev:'himitu',bgm:'senate',sp:'butou',t:'町を、皇帝陛下におわたしください。命も財産も、かならずお守りします。……外の者たちには、この話は、まだ知らせておりません。'},
 {bg:'roum:mitu',bgm:'senate',sp:'tuma',right:1,t:'夫は、いちばんよいと思うようにせよ、と言いのこしました。……町の人びとが助かるのなら、門を開きましょう。'},
 {bg:'roum:mitu',bgm:'senate',sp:'butou',t:'では、あさっての朝に。十字軍が攻め始めたら、城壁の上に、帝国の旗をあげます。'},
 {bg:'mizu:hata',tag:['1097年 6月19日','ニカイアの城壁の前'],t:'総攻撃の朝。兵たちが、はしごをかついで走りだした、そのとき――。'},
 {bg:'mizu:hata',ev:'hata6',sp:'tancred',right:1,t:'……あれは、帝国の旗？ なんで、もう中にいるんだ！'},
 {bg:'mizu:hata',sp:'raymond',right:1,t:'やられた。わしらが汗を流しているあいだに、皇帝は、うらで話をつけておったのだ。'},
 {bg:'mizu:hata',sp:'junrei',t:'町には、10人ずつしか入れてもらえないそうです。5週間も、いのちがけで戦ってきたのに……。'},
 {bg:'nik:juji',tag:['1097年 6月','ニカイアをかこむ陣'],sp:'boemon_j',t:'たしかに、誓いどおりではある。帝国の町は、皇帝にわたす約束だった。……だが、せめて、ひとこと言うべきだったな。'},
 {bg:'mizu:pel',tag:['1097年 6月','皇帝の陣'],pp:['tatik'],sp:'alexios',t:'町のことは、よくやってくれた。諸侯には金貨と馬を、兵たちにも、銅貨を配ろう。……ところで、まだ誓っていない者がいるようだが。'},
 {bg:'mizu:pel',ev:'tenmaku',sp:'tancred',right:1,t:'その大きな天幕に、いっぱいの金貨をつめてくれるなら、誓ってもいいですよ！'},
 {bg:'mizu:pel',sp:'boemon_j',right:1,t:'やめろ、タンクレード。……ここから先は、皇帝の案内も、食べ物もいるのだ。'},
 {bg:'mizu:pel',ev:'oku6',sp:'alexios',t:'東の騎馬の弓兵は、にげながら矢を射てくる。けっして、追いすぎてはならぬ。……この忠告だけは、どうか忘れないでくれ。'},
 {bg:'kyuden:oku',tag:['1097年 夏','コンスタンティノープルの宮殿'],ev:'kazoku',sp:'alexios',t:'こわがらなくてよい。あなたがたは、わたしの客だ。……夫君とは、これからも、となりの国どうしなのだから。'},
 {bg:'map:tatu',tag:['1097年 6月の終わり','ニカイアから東へ'],t:'6月の終わり、十字軍は東へ出発した。大軍が一度に進むと、水も食べ物も足りなくなる。そこで二つに分かれ、先を行くのはボエモンの隊になった。'}
];""")
works(r"""/* 第6章の作業：湖をふさぐ */
WORKS.mizuumi=async function(){
 const A=SC.mizu?SC.mizu.api:null;const W=$('#wk');W.classList.add('on');const D=t=>`<div class="wkday">ニカイアの陣${t?'　'+t:''}</div>`,MZ='<path d="M0 34 h100 v36 h-100z" fill="#4a90b8"/><path d="M6 44 q5 -3 10 0 t10 0 M60 60 q5 -3 10 0 t10 0" stroke="#a8d4ec" stroke-width="1.6" fill="none"/>',FN=(x,y,c,s=1)=>`<g transform="translate(${x} ${y}) scale(${s})"><path d="M-16 0 q16 11 32 0 l-3 8 h-26z" fill="${c}"/><path d="M0 0 v-17" stroke="#5a3a22" stroke-width="2"/><path d="M1 -16 h11 v8 h-11z" fill="#8a1e4a"/></g>`,HT=(x,y)=>`<g transform="translate(${x} ${y})"><path d="M-3.6 9 q0 -9 3.6 -9 q3.6 0 3.6 9z" fill="#8a94a0"/><circle cy="-3" r="2.8" fill="#e8c09a"/></g>`;
 await wkAsk(D(),'湖を、どうふさぐ？','湖は、とても大きい。はしからはしまで、30キロ以上もある。十字軍には、湖にうかべる船が1そうもない。',[
  {k:'ikada',n:'木を切って、いかだを作る',svg:NO2D(MZ+[0,1,2,3].map(i=>`<rect x="${34+i*8}" y="42" width="7" height="20" rx="3" fill="#a87a48"/>`).join('')+HT(42,40)+HT(58,40))},
  {k:'kisi',n:'湖の岸を、ぐるりと兵でかこむ',svg:NO2D('<ellipse cx="50" cy="37" rx="28" ry="14" fill="#4a90b8"/>'+[[14,34],[26,18],[50,12],[74,18],[86,34],[74,56],[50,60],[26,56]].map(a=>HT(...a)).join(''))},
  {k:'ok',n:'皇帝にたのみ、海の船を、陸の上で引いてくる',svg:NO2D('<path d="M0 54 h100 v16 h-100z" fill="#a89a5a"/>'+FN(38,36,'#5a3a5a',1.15)+'<circle cx="28" cy="51" r="5.4" fill="#6a4628"/><circle cx="48" cy="51" r="5.4" fill="#6a4628"/><path d="M58 44 H78" stroke="#d8c08a" stroke-width="2"/>'+HT(82,42)+HT(91,43))}],
  {ikada:'いかだは、おそくて、向きも変えにくい。町の小舟に、すいすいとにげられ、矢のまとになってしまう。',kisi:'ひとまわりすると、歩いて何日もかかる広さだ。兵を分けたら、こんどは町の前が手うすになる。'});
 await wkOk(D(),'これだ！','船がないなら、持ってくればいい。海は、丘のむこうにある。船を車にのせ、牛と人で引いて、湖まではこぶのだ。','船を引く');
 show('mizu','hiku');const Q=SC.mizu.api;Q.reset();
 const PL=['海べの坂','丘の上','湖のほとり'];for(let i=0;i<3;i++){let ok=false;while(!ok){ok=await wkGauge(D(PL[i]),['牛とならんで、つなを肩にかける。印が緑の所に来たら、いっせいに引こう。','いちばん高い所だ。ここをこえれば、湖が見える。','夜が明ける前に、水にうかべてしまおう。'][i],2.2+i*.4,'引け！',[['ギシギシ','ゴトンッ','ザブーン！'][i],'そろわない…']);await Q.pull(i,ok);
   if(!ok){wkSet(`${D(PL[i])}<p class="ng">かけ声が、ばらばらだ。もう一度。</p>`);await wait(800);}else await wait(300);}}
 wkSet(`${D()}<b class="t">船が、湖にうかんだ！</b><p>町の人びとは、まだ、だれも気づいていない。</p><button class="wkgo" data-v="1">つぎへ</button>`);await wkWait('button');W.classList.remove('on');
};""")
chapter("next:'つぎの章：湖の町ニカイア","{short:'第6章',sub:'第6章',name:'湖の町ニカイア',year:'1097年 6月',from:'map:hiku',pre:CH6,battle:null,\n  did:'帝国の船が陸をこえて湖をふさぎ、ニカイアは皇帝に降伏した。町に入れなかった十字軍には、不満がのこった。',\n  learn:'皇帝は、誓いのとおりに町を取りもどし、町の人びとの命も守った。けれども、だまって話を進めたことで、いっしょに戦う仲間の信頼をなくした。約束を守ることと、気持ちが通じ合うことは、べつのものである。',\n  next:'つぎの章：ドリュラエウム（準備中）'}")
lib.save()
