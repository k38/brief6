# 第10章「湖のほとり」（戦い：せまい土地で待ちぶせ、予備の隊を出す時を選ぶ）
import sys;sys.path.insert(0,'chapters')
import lib;from lib import *
kn(""" fla0:{c:'#2f5a4a',m:'#8a8e94',hl:'bare',hr:'#c8a060',hs:'bowl',be:1,w:'bare',cp:'#c8a23a',sk:'#ecc4a0',ju:1},                    /* フランドル伯 */
 fla2:{c:'#2f5a4a',hl:'nas',hr:'#c8a060',be:1,w:'lance',sh:'kite',sc:'#c8a23a',s2:'#1c1c1c',sp:'c',cp:'#c8a23a',sk:'#ecc4a0',ju:1},
 rid:{c:'#7a2a4a',m:'#d0a848',md:'#9a7430',lam:1,hl:'turk',w:'sword',hr:'#1c1410',cp:'#e8c458',be:1,sk:'#cf9a6c'},                    /* リドワーン */
 rid0:{c:'#7a2a4a',m:'#d0a848',md:'#9a7430',lam:1,hl:'turk',w:'bare',hr:'#1c1410',cp:'#e8c458',be:1,sk:'#cf9a6c'},
 soq:{c:'#2a5a4a',m:'#8a7a58',md:'#66583c',lam:1,hl:'turk',w:'spear',sh:'round',sc:'#7a2a4a',s2:'#e8c458',be:2,hr:'#241812',sk:'#cf9a6c'}""")
nb("egy:{c:'#2a4a8a',f:'#e8c458',hr:'#1c1410',hat:'turb',hc:'#f4efe2',be:2,sk:'#c08a5c'},egy2:{c:'#e8e0cc',f:'#2a4a8a',hr:'#1c1410',hat:'turb',hc:'#e8dcc0',be:1,sk:'#b8845a'}")
scene(r"""/* 湖のほとり。base=司教の天幕での会議 yoru=夜、船の橋をわたる asa=明け方、丘のうしろにかくれる rid=進んでくるリドワーンの軍 kati=馬をつれて帰る sisya=エジプトの使い */
function scMizube(){seed=1101;const g=new THREE.Group();const sD=sky('#8a9cae','#d8dcd4','#8a8c74'),sN=sky('#0a1024','#28305a','#0c0e18'),sE=sky('#5a9cdc','#f4e8c8','#a0a068');g.add(sD,sN,sE);const sun=dayL(g);flatGround(g,'#8f9458');const far=new THREE.Group();for(let i=0;i<9;i++)far.add(place(mountain(rr(7,11),rr(3,6),i%3===0,'#8a9088'),-30+i*7.5,-.2,rr(-56,-42)));g.add(far);
 const P=PH(g,['base','yoru','asa','rid','kati','sisya']);const W=[],R=[],K=[];const p=(k,...a)=>{const q=put(P[k],...a);W.push(q);return q;};const rd=(k,sk,c,x,z,r,s,o={})=>{const q=rider(sk,c,o);place(q,x,0,z,r,s);q.userData.b=rnd()*6;q.userData.k=k;P[k].add(q);R.push(q);return q;};const hi=(k,x,z,s=.9)=>{const q=kagari(s);place(q,x,0,z);P[k].add(q);K.push(q.userData.f);};
 {const q=P.base;const m=mesh(new THREE.PlaneGeometry(30,30).rotateX(-Math.PI/2),M('#7a6a4c'),0,.012,0,false);q.add(m);for(let i=0;i<9;i++)bx(q,1.35,4.2,.06,i%2?'#d8ccb0':'#b8a888',-5.2+i*1.3,2.1,-3.4);for(const x of [-2.4,2.4])cy(q,.07,.08,4.2,'#6a4628',x,2.1,-2.6,0,0,0,8);const t=new THREE.Group();bx(t,1.7,.07,.8,'#7a4a30',0,.62,0);for(const [a,b] of [[-.75,-.32],[.75,-.32],[-.75,.32],[.75,.32]])bx(t,.07,.62,.07,'#5a3420',a,.31,b);bx(t,1.2,.012,.6,'#e8d8b0',0,.66,0);bx(t,.12,.014,.5,'#5a94b0',-.35,.668,0,0,.2);cy(t,.17,.17,.014,'#4a90b8',.32,.668,-.08,0,0,0,12);for(const [a,b,c] of [[0,.05,'#c8302a'],[.05,-.14,'#c8302a'],[.05,.2,'#1f6a62']])cy(t,.03,.03,.06,c,a,.7,b);place(t,0,0,-.3,0,1.15);q.add(t);p('base','boj',-.62,.55,HL-.5,1.62);p('base','fla0',.65,.55,HR+.5,1.52);p('base','bi',.1,-1.3,Math.PI,1.5);p('base','god',-1.25,-.7,HL-.8,1.5);p('base','ray',1.35,-.7,HR+.8,1.48);glowL(q,0,2.3,.6,1.0,8,'#ffd8a0');}
 {const q=P.yoru;const w=water(70,16,'#2a4a6a');w.position.set(0,.02,-8);q.add(w);for(let i=0;i<9;i++){const z=-.6-i*1.7;const b=mesh(box(2.6,.24,.8),M('#5a3e26'),0,.08,z);q.add(b);}bx(q,1.5,.08,16,'#8a6640',0,.27,-7.4);for(let i=0;i<11;i++)rd('yoru',['pk','nk2','pk'][i%3],HC[i%5],(i%2?.32:-.32),.6-i*1.35,Math.PI-.06,1.38,{flag:i===0?'bo':null});for(const r of R)if(r.userData.k==='yoru'&&r.position.z<.1)r.position.y=.3;q.add(stars(),moonM(13,20,-70,2.4));}
 {const q=P.asa;const w1=water(16,60,'#6a90a4');w1.position.set(13.5,.02,-26);const w2=water(3.4,60,'#6a90a4');w2.position.set(-7.6,.02,-26);w2.rotation.y=-.05;q.add(w1,w2);hillAt(q,0,-7.2,5.2,2.0,'#8a9450',.6);p('asa','boj',-.55,.55,HL-.6,1.62);p('asa','fla0',.55,.5,HR+.6,1.52);for(let i=0;i<8;i++)q.add(place(horse(HC[i%5]),-2.6+(i%4)*1.75,0,-1.7-Math.floor(i/4)*1.7,rr(-.4,.4),1.35));for(const [k,x,z] of [['kis',-1.5,-.7],['ps',1.5,-.7],['kis',.2,-1.3],['kis',-1.0,-2.7]])p('asa',k,x,z,rr(-.4,.4),1.46);q.add(place(hata('bo'),-1.95,0,-1.2,.1,1.8));}
 {for(let i=0;i<24;i++){const f=i<2;rd('rid',i===0?'rid':i===1?'soq':['tk','tk0','tk'][i%3],i===0?'white':HC[i%5],f?(i?.62:-.5):-3.2+((i-2)%6)*1.28,f?.4-(i?.35:0):-1.8-Math.floor((i-2)/6)*1.8,Math.PI-.18,f?1.46:1.34,{deco:i===0,flag:i%6===3?'se':i%6===5?'#7a2a4a':null});}}
 {for(let i=0;i<7;i++)rd('kati',i?'pk':'boj',i?HC[i%5]:'white',i?-1.7+(i%3)*1.6:-.3,i?-1.7-Math.floor(i/3)*1.7:.4,Math.PI-.3,i?1.38:1.58,{deco:!i,flag:i===2?'bo':null});for(let i=0;i<7;i++)P.kati.add(place(horse(HC[(i+2)%5]),1.0+(i%2)*.95,0,-.3-i*1.05,Math.PI-.3+rr(-.15,.15),1.3));p('kati','ps',1.05,.7,HR+.6);p('kati','w1',-1.45,.3,HL-.6,1.44);P.kati.add(place(tento('#a89c84','#b03028'),-3.0,0,-3.6,.2,1.7));}
 {const q=P.sisya;q.add(place(tento('#f0e8d4','#2a4a8a'),0,0,-3.2,0,2.1),place(hata('#e8e0cc'),-1.5,0,-1.5,.1,1.9),place(rakuda(),2.3,0,-2.0,2.4,1.25),place(rakuda(),-2.8,0,-2.8,-2.2,1.25));p('sisya','egy',-.5,.55,HL-.4,1.5);p('sisya','boj',.55,.6,HR+.5,1.62);p('sisya','egy2',-1.35,-.4,HL-.3,1.48);p('sisya','ray',1.4,-.4,HR+.4,1.48);}
 const ame=ameM(200);g.add(ame);const cams={base:[0,.95,-.6,.3,1.05,5.7],yoru:[0,1.1,-1.8,1.1,1.5,6.7],asa:[0,1.05,-1.8,.3,1.25,6.7],rid:[0,1.1,-1.2,-.4,1.2,6.5],kati:[0,1.0,-1.0,.3,1.1,6.3],sisya:[0,.95,-.7,-.3,.95,5.9]};return scRet({g,fog:['#c8ccc0',18,75],cams,on(v){const k=P[v]?v:'base';for(const q in P)vis(P[q],q===k);const n=k==='yoru'||k==='base',e=k==='kati'||k==='sisya'||k==='rid';vis(ame,k==='asa');vis(sN,n);vis(sE,e);vis(sD,!n&&!e);sun.intensity=n?.3:e?.88:.55;sun.color.set(n?'#9ab0f0':e?'#fff2d6':'#d0dae4');const f=n?'#182038':e?'#e8e2c4':'#c0c6bc';this.fog=[f,n?10:18,n?48:e?88:60];if(scene.fog&&cur===this)scene.fog.color.set(f);},update(t){step(W,t,1.6,.006);ame.userData.up(t);R.forEach(r=>{const k=r.userData.k;if(P[k].visible)gallop(r.userData.h,t*(k==='rid'?4:3)+r.userData.b,k==='yoru'?.18:.3);});K.forEach((f,i)=>f.scale.y=1+.2*Math.sin(t*11+i));}});}""","mizube:scMizube")
mapv(R=""" R.hari=grp(route([[37.1,36.2],[36.85,36.2],[36.6,36.21]],tea(),.05),route([[36.2,36.24],[36.3,36.3],[36.4,36.3]],red,.04));R.hari.add(hring(36.16,36.2,'#ffd25a',.5),hring(36.52,36.21,'#6af0d8',.4));""",
labels="L('アンティオキア',36.28,35.95,'big',.15,'hari'),L('アレッポ',37.15,35.95,'hl',.15,'hari'),L('ハリム',36.62,36.02,'',.1,'hari'),L('アンティオキアの湖',36.4,36.55,'sea',.05,'hari')",
cam="hari:cm(36.55,36.25,5.0,2.4)",tex="hari:'aft'")
por(r""" flandre:svgP(kao('#ecc4a0',23,30)+kusS('#2f5a4a','#c8a23a')+kamiS('#c8a060','bowl')+mayu(2,3,'#9a7438')+me2('#4a6a8a',76,1.05)+hana()+kuti(1)+hige('#c8a060',1)),
 ridwan:svgP(kao('#cf9a6c',23,30)+kusS('#7a2a4a','#e8c458')+mayu(3,3.2,'#1c1410')+me(76,1)+hana()+kuti(-1)+hige('#1c1410',2)+`<path d="M44 52 C46 34 60 18 70 4 C80 18 94 34 96 52Z" fill="#d8b458"/><path d="M38 60 Q70 44 102 60 L100 50 Q70 34 40 50Z" fill="#5a3a4c"/>`),
 sokman:svgP(kao('#cf9a6c',24,31)+kusS('#2a5a4a','#2a5a4a')+mayu(1,3.4,'#241812')+me(76,.95)+hana()+siwa+kuti(0)+hige('#241812',3)+`<path d="M44 52 C46 34 60 18 70 4 C80 18 94 34 96 52Z" fill="#9aa2aa"/><path d="M38 60 Q70 44 102 60 L100 50 Q70 34 40 50Z" fill="#4a3a2c"/>`),
 egyshi:svgP(kao('#c08a5c',24,31)+taka('#2a4a8a','#e8c458')+mayu(0,3,'#1c1410')+me(76,1)+hana()+kuti(1)+hige('#1c1410',3)+turb('#f4efe2'))""",
"flandre:'フランドル伯',ridwan:'リドワーン',sokman:'ソクマン',egyshi:'エジプトの使い'")
yomi("予備:よび 騎:き 橋:はし 旗手:きしゅ 待ちぶせ:まちぶせ 使者:ししゃ 同盟:どうめい 荷馬:にうま 夜明け:よあけ")
people(""" ridwan:{n:'リドワーン',y:'Ridwan',k:'アレッポのあるじ',t:'ダマスカスのドゥカークの兄。父のあとをめぐって、弟とも、ヤギ・シヤンとも争っていた。もしこの三人が力を合わせていたら、十字軍は冬のうちに負けていたかもしれない。',ch:10,col:'#3fc0a8'},
 flandre:{n:'フランドル伯ロベール',y:'Robert de Flandre',k:'いまのベルギー西部の伯',t:'ボエモンとは気が合い、冬の食べ物さがしにもいっしょに出かけた。湖のほとりの戦いでは、先頭の隊をひきいたとされる。',ch:10,col:GD},
 egyshi:{n:'エジプトの使い',y:'Fatimid envoys',k:'カイロのファーティマ朝から来た使い',t:'ファーティマ朝は、イスラム教の中でもシーア派の国で、スンナ派のセルジューク朝とは長く争っていた。敵の敵である十字軍と、手をむすべないかと考えたのである。',ch:10,col:'#6a8ae0'}""")
chart(""" {h:860,nodes:{ridwan:[180,60],yagis:[60,220],boemon:[180,430],flandre:[60,620],tancred:[300,620],egyshi:[300,220],ademar:[180,780]},rels:[
  {a:'ridwan',b:'yagis',l:'仲たがいのあとの助け',m:.6,ev:'harim',t:'前の年に仲たがいしたばかりだったが、ヤギ・シヤンが頭を下げて、助けをたのんだ。'},
  {a:'ridwan',b:'boemon',l:'湖のほとりの戦い',m:.5,ev:'mizube',t:'せまい土地では、リドワーンの大軍も、少しずつしか戦えなかった。'},
  {a:'egyshi',b:'boemon',l:'手をむすぶ話',m:.5,ev:'egypt',t:'エルサレムをどうするかで、話はまとまらなかった。'},
  {a:'egyshi',b:'ridwan',l:'対立',m:.5,ev:'egypt',t:'同じイスラム教でも、宗派のちがう国どうしで争っていた。'},
  {a:'flandre',b:'boemon',l:'先頭の隊をまかせる',m:.45,ev:'mizube',t:'ボエモンは5つの隊を前に出し、自分の隊は最後まで動かさなかった。'},
  {a:'boemon',b:'tancred',l:'おじとおい',m:.55,ev:'kaigi10',t:'タンクレードも、のこった少ない馬の騎士の一人だった。'},
  {a:'ademar',b:'boemon',l:'天幕で会議',m:.55,ev:'kaigi10',t:'諸侯は、アデマールの天幕に集まって作戦を決めた。'}]}""")
events(""" {id:'harim',ch:10,y:'1098年 2月8日',n:'ハリムの援軍',img:'mizube:rid',t:'アレッポのリドワーンが、アンティオキアから35キロほどのハリムまで来た。ヤギ・シヤンとの仲直りのしるしの出陣だった。兵の数は1万2千ともいうが、多めに書かれているとみられる。'},
 {id:'kaigi10',ch:10,y:'1098年 2月8日',n:'司教の天幕の会議',img:'mizube',t:'諸侯は、歩兵を陣にのこして町をおさえ、馬のある騎士だけで援軍をむかえうつことに決めた。のこった馬は約700。その中には、荷をはこぶ馬やらばもまじっていた。'},
 {id:'mizube',ch:10,y:'1098年 2月9日',n:'湖のほとりの戦い',img:'mizube:asa',b:1,t:'夜のうちに橋をわたり、川と湖にはさまれたせまい土地で待った。6つの隊のうち5つが前に出て、ボエモンの隊が予備になった。敵の本隊がせまい所へつまった時、ボエモンの旗が進み、援軍はくずれた。'},
 {id:'uma10',ch:10,y:'1098年 2月9日',n:'手に入れた馬',img:'mizube:kati',t:'リドワーンの軍は、ハリムの城に火をつけて退いた。十字軍は、たくさんの馬と食べ物を手に入れた。同じ日、町から打って出たヤギ・シヤンの兵も、陣にのこった歩兵がくいとめた。'},
 {id:'egypt',ch:10,y:'1098年 2月〜3月',n:'エジプトの使い',img:'mizube:sisya',t:'ちょうどこのころ、カイロのファーティマ朝から使いが来ていた。セルジューク朝を共通の敵として手をむすぼうとしたが、エルサレムをわたす約束はしなかった。この年の夏、ファーティマ朝は、エルサレムをセルジューク朝の側から取りもどす。'}""")
story(r"""const CH10=[
 {bg:'map:hari',tag:['1098年 2月8日','アンティオキアの東'],pp:['ridwan'],ev:'harim',t:'アレッポのあるじ、リドワーンの軍が、もう一日の道のりまで来ていた。まごまごしていれば、町の兵と援軍に、前とうしろからはさまれる。'},
 {bg:'mizube:rid',tag:['1098年 2月8日','ハリムへの道'],sp:'ridwan',t:'ヤギ・シヤンめ。去年は、わたしに背を向けておいて、こまると頭を下げてくる。……だが、あの町を異国の者に取られては、つぎはアレッポだ。'},
 {bg:'mizube:rid',sp:'sokman',right:1,t:'敵は、もう馬も人もやせほそっているそうです。この数を見れば、にげ出すでしょうな。'},
 {bg:'mizube',tag:['1098年 2月8日 夜','アデマールの天幕'],pp:['flandre'],ev:'kaigi10',sp:'ademar',t:'敵は、わたしたちの何倍もいます。……どなたか、よい考えはありませんか。'},
 {bg:'mizube',sp:'boemon_j',t:'歩兵は、ぜんぶここにのこって、町の門をおさえる。援軍には、馬のある騎士だけで当たろう。'},
 {bg:'mizube',sp:'flandre',right:1,t:'馬のある騎士だけだって？ かき集めても700だぞ。うちの部下なんか、荷馬に乗っている！'},
 {bg:'mizube',sp:'boemon_j',t:'数が少ないから、場所を選ぶのだ。左は川、右は湖。そのあいだの細い土地なら、敵がどれだけ多くても、いちどに戦えるのは少しだけだ。'},
 {bg:'mizube:yoru',tag:['1098年 2月8日 真夜中','オロンテス川の橋'],t:'真夜中。700騎は、声を立てず、船をならべた橋をわたった。町の見はりに気づかれれば、すべてが終わる。'},
 {bg:'mizube:asa',tag:['1098年 2月9日 夜明け','川と湖のあいだ'],sp:'boemon_j',t:'隊を6つに分ける。5つは前へ。わたしの隊は、この丘のうしろにかくれる。'},
 {bg:'mizube:asa',sp:'flandre',right:1,t:'おい、大将がかくれるのか？'},
 {bg:'mizube:asa',sp:'boemon_j',t:'敵の本隊が、ぜんぶ、せまい所に入ってきたとき。そのときに、わたしの旗が進む。……それまで、なんとしても持ちこたえてくれ。'}
];
const B10=[
 {t:'つめたい雨の朝。やがて、ぬれた野のむこうに、先頭の騎馬の弓兵があらわれた。'},
 {sp:'flandre',right:1,t:'来たぞ。……みんな、荷馬だと笑われるなよ。5つの隊、前へ！'}
];
const HON10=[{t:'地面がふるえた。リドワーンの本隊が、せまい土地に、どっと流れこんでくる。'},{sp:'flandre',t:'ぐっ……重い！ ボエモン、まだか！'}];
const YOBI10=[{sp:'boemon_j',t:'いまだ！ ロベール、わたしの旗を進めろ。大切な人たちのことを思いうかべて、まっすぐに走れ！'},{t:'丘のかげから、赤い旗がとび出した。つまって動けない敵の本隊に、最後の隊がつっこんでいく。'}];
const HAYA10=[{sp:'boemon_j',t:'ええい、待っていられるか。行くぞ！'},{t:'だが、敵の本隊は、まだ遠くにいる。せっかくの不意打ちを、先頭の隊だけに使ってしまった。'}];
const DU10=[{sp:'ridwan',t:'その赤い旗……おまえが大将か。どこにかくれていた！'},{sp:'boemon_j',right:1,t:'ずっと、ここで待っていたのさ。おまえが来るのをな！'}];
const KATI10=[{sp:'ridwan',t:'おしもどせ！ ……だめだ、うしろがつまって、動けん。引け、引けっ！'}];
const POST10=[
 {bg:'mizube:kati',tag:['1098年 2月9日 午後','十字軍の陣'],ev:'mizube',t:'援軍は、ハリムの城に火をつけて、アレッポへ引きあげた。騎士たちは、たくさんの馬をつれて帰ってきた。'},
 {bg:'mizube:kati',ev:'uma10',sp:'junrei',t:'馬だ……本物の馬だ！ それに、パンも、チーズもある！ ……あれ、なみだで、よく見えないや。'},
 {bg:'ant:yagi',tag:['1098年 2月9日 夕方','アンティオキアの城壁の上'],sp:'yagis',t:'……リドワーンの旗では、ないのか。あの赤い旗は……。また、だめだったか。門をとじよ。'},
 {bg:'mizube:sisya',tag:['1098年 2月','エジプトの使いの天幕'],pp:['egyshi'],ev:'egypt',sp:'egyshi',t:'おみごとです。セルジューク朝は、わがファーティマ朝にとっても、長年の敵。どうです、手をむすびませんか。'},
 {bg:'mizube:sisya',sp:'raymond',right:1,t:'それで、エルサレムは、わしらにわたしてくれるのだな？'},
 {bg:'mizube:sisya',sp:'egyshi',t:'……それは、また、べつのお話です。あの町は、わたしたちにとっても、聖なる町ですから。'},
 {bg:'ant',tag:['1098年 春','アンティオキアの前'],sp:'boemon_j',t:'外から来る援軍は、追いはらえる。食べ物も、少しは手に入った。だが、あの門だけは、びくともしない。'},
 {bg:'ant',sp:'boemon_j',t:'……外からはだめだ。ならば、中から開けてもらうしかない。'}
];""")
battle(r"""/* ---------- 第10章 湖のほとり：せまい土地で受け止め、予備の隊を出す時を選ぶ ---------- */
const MAPMZ=['RPPPPPPR','RPPPPPPR','RPPPPPRR','RRPPPPRR','RRPPPPRR','RRPPPPRR','RPPPPPPR','RPHHHHPR','RPPPPPPR','RRPPPPRR'];
function mkUnitsMZ(){
 const R=o=>bu(Object.assign({side:'r',cav:1,ban:null},o)),E=o=>bu(Object.assign({side:'e',cav:1,ban:null},o)),N=(id,name,sk,col,x,y,o={})=>R(Object.assign({id,name,sk,col,x,y,lan:1,mhp:26,atk:9,def:5,mov:4},o)),K=(id,col,x,y)=>E({id,name:'騎馬の弓兵',sk:'tk',col,x,y,mhp:14,atk:6,def:2,mov:5,mode:'kite'}),A=(id,col,x,y,m='atk')=>E({id,name:'騎馬の槍兵',sk:'tk0',col,x,y,mhp:20,atk:8,def:4,mov:4,mode:m,hon:m==='wait'?1:0});
 const a=[N('hero','ボエモン','boh','white',4,9,{ld:1,big:1,deco:1,ban:'bo',mhp:36,atk:11,def:6,mov:0,yob:1}),N('hs','旗手ロベール','nk2','black',3,9,{ban:null,mhp:28,atk:10,mov:0,yob:1}),
  N('fl','フランドル伯','fla2','grey',3,6,{big:1,deco:1,ban:'#c8a23a',mhp:30}),N('ta','タンクレード','tan','chest',4,6,{big:1,mhp:28}),N('k1','十字軍の騎士','pk','bay',2,6),N('k2','十字軍の騎士','pk','dun',5,6),N('n1','荷馬に乗った騎士','kis','bay',3,8,{lan:0,mov:3,mhp:24,atk:8}),
  K('b1','bay',3,3),K('b2','dun',4,2),A('a1','chest',2,3),A('a2','black',5,3),
  E({id:'ri',name:'リドワーン',sk:'rid',ld:1,big:1,deco:1,ban:'se',col:'white',x:3,y:0,mhp:40,atk:9,def:6,mov:4,mode:'wait',hon:1,ridge:1}),E({id:'so',name:'ソクマン',sk:'soq',big:1,ban:'#7a2a4a',col:'black',x:4,y:0,mhp:28,atk:9,def:5,mov:4,mode:'wait',hon:1}),A('h1','bay',2,0,'wait'),A('h2','grey',5,0,'wait'),A('h3','dun',1,0,'wait')];
 a.forEach(u=>{u.hp=u.mhp;u.done=false;u.gone=false;});return a;
}
async function turnMZ(){const t=F.turn;S.busy=true;U.forEach(u=>{if(u.side==='r')u.amb=0;});
 if(t===3){F.hon=1;await talk(HON10);U.forEach(e=>{if(e.hon&&!e.gone){e.mode='atk';e.mov=5;}});}
 if(t===5&&!F.yobi)pop(U.find(u=>u.id==='hero'),'いまが、その時だ！','s');
 if(t===5||t===7)for(const [i,x] of [[0,2],[1,4]])spawnU({id:'z'+t+i,name:'リドワーンの兵',sk:i?'tk':'tk0',side:'e',cav:1,col:HC[(t+i)%5],x,y:0,pila:0,shield:false,mhp:i?14:20,atk:i?6:8,def:i?2:4,mov:5,mode:i?'kite':'atk'},[[x+1,0],[x-1,0],[x,1]]);
 S.busy=false;render();}
async function doYobi(c){
 S.busy=true;F.yobi=F.turn;S.mode='busy';render();const good=!!F.hon;await talk(good?YOBI10:HAYA10);
 for(const u of U)if(u.yob&&!u.gone){u.mov=5;u.done=false;}
 if(good){for(const u of U)if(u.side==='r'&&!u.gone){u.amb=1;pop(u,'攻+3','s');}for(const e of U)if(e.side==='e'&&!e.gone){e.def=Math.max(0,e.def-2);e.shield=false;paint(e);pop(e,'身動きがとれない！','r');}}
 await wait(700);reset();S.busy=false;render();await after();
}
function decorMZ(g){const np=o=>o.traverse(q=>q.userData.noPick=1),ad=(o,x,y,z,r=0,s=1)=>{place(o,x,y,z,r,s);np(o);g.add(o);return o;};
 for(const s of [-1,1]){const w=water(s>0?14:4,24,'#6a94aa');w.position.set(s*(W/2+(s>0?6.95:1.95)),-.05,-3);np(w);g.add(w);}for(let i=0;i<12;i++)ad(zoki(rr(1.1,1.7)),-W/2-rr(4.6,10),0,rr(-H/2-4,H/2+2));for(let i=0;i<7;i++)ad(mountain(rr(5,8),rr(2,4),false,'#8a9488'),-18+i*6,-.2,rr(-30,-24));
 for(let y=0;y<H;y++)for(let x=0;x<W;x++){const c=MAP[y][x],p=wp(x,y);if(c==='R'&&rnd()<.6)for(let k=0;k<3;k++){const m=mesh(cone(.025,.34,4),M('#7a8a50'),p.x+rr(-.4,.4),.14,p.z+rr(-.4,.4),false);np(m);g.add(m);}}
 for(const [x,z] of [[-2.2,-6.4],[-.4,-7],[1.4,-6.6],[2.6,-7.4]])ad(hata('se'),x,0,-H/2+z+5,0,1.2);}""",
r""" mizuumi:{id:'mizuumi',pside:'ボエモンの騎士たち',name:'湖のほとりの戦い',era:'1098年2月9日',par:7,map:MAPMZ,pre:B10,units:mkUnitsMZ,decor:decorMZ,onTurn:turnMZ,kill:['ri'],killT:KATI10,yobi:true,minR:.3,gcol:'#8f9458',arrow:3,eauraT:'大将のはげまし',duel:[['hero','ri',DU10]],
  tn:{P:'ぬれた野',H:'丘',R:'川と湖'},top:{P:['#9aa05e','#949a58'],H:['#a8aa62','#a2a45c'],R:['#6a94aa','#6690a6']},
  note:'リドワーン（オレンジの輪）を退ければ勝ち。左の川と、右の湖のあいだは、<b>4マス</b>しかない。前の5隊で、ここをふさごう。うしろの<b>ボエモンの2隊は予備</b>で、はじめは動かない。ボエモンを選んで「<b>予備の隊を出す</b>」をおすと、つっこめる。敵の本隊が、せまい所に<b>入ってきてから</b>出すと、敵はつまって動けなくなり、そのターンは味方がみな攻+3。出せるのは、1回だけ。',
  goal:['リドワーン（オレンジの輪）を退ける','ボエモン（金の輪）が退く'],
  fail:{unrest:{hist:'十字軍にのこっていた馬は、約700頭。ここで失えば、もう騎士として戦う力はなくなってしまうところだった。',lines:[{bg:'mizube:asa',tag:['','川と湖のあいだ'],sp:'flandre',t:'……馬が、ほとんどのこっていない。'}]},senate:{title:'町の兵が打って出た',msg:'戦いが長引くあいだに、町からヤギ・シヤンの兵が打って出て、るすの陣が危なくなった。',hist:'じっさいにも、同じ日にヤギ・シヤンの兵が打って出て、陣にのこった歩兵とはげしく戦っていた。',lines:[{bg:'ant:aki',tag:['','十字軍の陣'],sp:'junrei',t:'ボエモンさまは、まだですか！ もう、もちません！'}]}}}""",
"mizuumi:'前の隊は、せまい4マスに横にならんで、敵を受け止めよう。ボエモンの予備は、敵の本隊が近くまで来てから出す。早すぎると、効果がない。'")
# ボタンと操作
rep("${BD.feint&&u.id===(BD.feintBy||'hero')&&!F.feinted?","${BD.yobi&&u.id==='hero'&&!F.yobi?'<button data-a=\"yobi\" class=\"go2\">予備の隊を出す</button>':''}${BD.feint&&u.id===(BD.feintBy||'hero')&&!F.feinted?")
rep(" else if(a==='rally'){await doRally(u);return;}"," else if(a==='rally'){await doRally(u);return;}\n else if(a==='yobi'){await doYobi(u);return;}")
chapter("next:'つぎの章：湖のほとり","{short:'第10章',sub:'第10章',name:'湖のほとり',year:'1098年 2月',from:'map:kyu9',pre:CH10,battle:'mizuumi',post:POST10,\n  did:'ボエモンは、のこった700の騎馬だけで、川と湖のあいだのせまい土地に援軍をさそいこみ、最後の隊を出して追い返した。',\n  learn:'数で負けていても、場所と時を選べば戦える。ボエモンがいちばん苦労したのは、つっこむことではなく、待つことだった。そして十字軍が助かったもう一つのわけは、相手の国ぐにが、最後まで力を合わせられなかったことである。',\n  next:'つぎの章：塔の夜（準備中）'}")
lib.save()
b=open('tests/bot.py').read();a="          if 'feint' in bt"
if 'yobi' not in b: open('tests/bot.py','w').write(b.replace(a,"          if 'yobi' in bt and MODE!='hold' and st[3]>=4: await btn('yobi');print('  予備を出した',st[3]);await pg.wait_for_timeout(2500);continue\n"+a))
