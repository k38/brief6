# 第17章「ハッラーン」（戦い：夜の中を、味方をにがす。勝ち戦ではない）
import sys;sys.path.insert(0,'chapters')
import lib;from lib import *
kn(""" jik:{c:'#5a2a4a',m:'#d0a848',md:'#9a7430',lam:1,hl:'turk',w:'bare',be:2,hr:'#9a948a',cp:'#3a4a6a',sk:'#cf9a6c'},                /* ジェケルミシュ */
 sok0:{c:'#2a5a4a',m:'#8a7a58',md:'#66583c',lam:1,hl:'turk',w:'bare',be:2,hr:'#241812',cp:'#7a2a4a',sk:'#cf9a6c'},
 jos:{c:'#a87a2a',m:'#8a8e94',hl:'bare',hr:'#4a3020',hs:'bob',be:1,w:'bare',cp:'#6a4a1a',sk:'#e8c0a0',ju:1}                       /* ジョスラン */""")
scene(r"""/* ハッラーン。hatiE=土をつみ上げた、はちの巣の形の家  base=町の前の陣 kumi=手を組む二人 oi=にげる敵を追う隊 kako=川べりでかこまれる yami=あかりを消した列 asa=夜明けの川 ten=ソクマンの天幕 heya=エデッサの部屋 */
function hatiE(v=0){return baked('hati'+v,()=>{const g=new THREE.Group(),c=['#c8a878','#d4b484','#bc9c6c'][v%3];bx(g,1,.55,1,c,0,.27,0);for(let i=0;i<7;i++){const r=.5*(1-Math.pow(i/7.4,1.5));cy(g,r*.94,r,.17,c,0,.6+i*.16,0,0,0,0,12);}bx(g,.26,.46,.04,'#4a3624',0,.23,.5);return g;});}
function scHar(){seed=1171;const g=new THREE.Group();const sD=sky('#6aa4d8','#f4e6c4','#c0a878'),sN=sky('#070c1a','#1e2848','#0c0d12'),sE=sky('#5a6090','#f0b080','#8a7050');g.add(sD,sN,sE);const sun=dayL(g);const gd=new THREE.Group();flatGround(gd,'#b09a66');g.add(gd);
 const P=PH(g,['base','kumi','oi','kako','yami','asa','ten','heya']);const W=[],R=[],K=[];const p=(k,...a)=>{const q=put(P[k],...a);W.push(q);return q;};const rd=(k,sk,c,x,z,r,s,o={})=>{const q=rider(sk,c,o);place(q,x,0,z,r,s);q.userData.b=rnd()*6;q.userData.k=k;P[k].add(q);R.push(q);return q;};const hi=(k,x,z,s=.9)=>{const q=kagari(s);place(q,x,0,z);P[k].add(q);K.push(q.userData.f);};const kawa=(k,z,c)=>{const w=water(80,2.6,c);w.position.set(0,.03,z);P[k].add(w);for(let i=0;i<26;i++){const m=mesh(cone(.03,.5,4),M('#7a8a4a'),rr(-6,6),.22,z+(i%2?1:-1)*rr(1.3,1.7),false);P[k].add(m);}};
 {const q=P.base;for(let i=0;i<9;i++)q.add(place(jouB(2,2.0),-8+i*2,0,-9));for(const x of [-5,-1.6,2.2,5.6])q.add(place(touB(2.9,1.1),x,0,-8.9));for(let i=0;i<24;i++)q.add(place(hatiE(i%3),-8+(i%8)*2.2+rr(-.4,.4),.2+Math.floor(i/8)*.35,-10.8-Math.floor(i/8)*1.8,rr(-.3,.3),rr(1.3,1.7)));{const t=new THREE.Group();bx(t,.8,4.6,.8,'#c8a878',0,2.3,0);bx(t,.95,.12,.95,'#a88858',0,3.6,0);place(t,-.6,0,-13);q.add(t);}for(const [x,z,c] of [[-2.7,-3.8,'#b03028'],[2.7,-4.0,'#5a7a9a']])q.add(place(tento('#e8dcc0',c),x,0,z,0,1.6));p('base','boh0',-.62,.55,HL-.5,1.62);p('base','bor',.62,.5,HR+.5,1.52);p('base','tan',-1.35,-.7,HL-.3,1.5);p('base','jos',1.35,-.7,HR+.3,1.5);q.add(place(hata('bo'),-1.75,0,-1.8,.1,1.8),place(hata('#5a7a9a'),1.5,0,-2.0,.1,1.8));}
 {const q=P.kumi;q.add(place(tento('#e8dcc0','#5a2a4a'),0,0,-3.8,0,2.2),place(hata('#5a2a4a'),-1.5,0,-1.7,.1,1.9),place(hata('#2a5a4a'),1.5,0,-1.7,.1,1.9));for(let i=0;i<12;i++)q.add(place(tento('#d8c8a8',i%2?'#5a2a4a':'#2a5a4a'),(i%2?1:-1)*rr(3.4,9),0,rr(-14,-4),0,1.3));p('kumi','jik',-.58,.5,HL-.5,1.52);p('kumi','sok0',.58,.5,HR+.5,1.52);p('kumi','tk0',-1.4,-.7,HL-.3);p('kumi','tk0',1.4,-.7,HR+.3);}
 for(let i=0;i<9;i++)rd('oi','tk',HC[i%5],-2.2+(i%5)*1.1,-9-Math.floor(i/5)*1.6,Math.PI+Math.PI,1.32,{flag:i%4===1?'#2a5a4a':null});for(let i=0;i<8;i++)rd('oi',['pk','nkc','nk2c'][i%3],HC[(i*2)%5],-1.9+(i%4)*1.25,-1.6-Math.floor(i/4)*1.7,0,1.36,{flag:i===1?'#5a7a9a':null});rd('oi','boh0','white',-1.0,.75,.15,1.5,{deco:1});rd('oi','tan','bay',.75,.7,-.15,1.44);
 kawa('kako',-4.6,'#6a94a4');for(let i=0;i<12;i++){const a=-1.3+i/11*2.6;rd('kako','tk',HC[i%5],Math.sin(a)*3.6,-5.0-Math.cos(a)*2.6,Math.PI-a,1.32,{flag:i%5===2?'#5a2a4a':null});}p('kako','bor',-.45,-.2,HL-1.2,1.52);p('kako','jos',.5,-.3,HR+1.0,1.5);for(const [k,x,z,r] of [['kis',-1.35,-1.0,-.3],['ps',.05,-1.3,0],['kis',1.35,-1.1,.3]])p('kako',k,x,z,r,1.42);rd('kako','tk0','black',-1.5,.9,HL-.2,1.4);rd('kako','tk0','dun',1.7,.8,HR+.2,1.4);
 P.yami.add(stars(),moonM(15,24,-70,1.6));for(let i=0;i<12;i++)p('yami',['ps','pb','kis','w1','ps','gr'][i%6],-.75+(i%3)*.72,-1.5-Math.floor(i/3)*1.15,.12,1.4);rd('yami','boh0','white',-.75,.55,HL-.9,1.5,{deco:1});p('yami','bi',.7,.6,HR+.6,1.5);for(let i=0;i<7;i++){const f=fire(.5);f.position.set(-5+i*1.7,.2,-22);P.yami.add(f);K.push(f);}
 kawa('asa',-5.2,'#c89a8a');for(let i=0;i<7;i++)p('asa',['ps','pb','kis','ps','w1','kis','pb'][i],-1.4+(i%4)*.95,-1.2-Math.floor(i/4)*1.1,rr(-.5,.5)+Math.PI,1.4);p('asa','tan',.62,.5,HR+.5,1.5);p('asa','boh0',-.62,.5,HL-.5,1.62);
 {const q=P.ten;q.add(place(tento('#e8dcc0','#2a5a4a'),0,0,-3.6,0,2.4),place(hata('#2a5a4a'),-1.5,0,-1.7,.1,1.9));for(let i=0;i<10;i++)q.add(place(tento('#d8c8a8','#2a5a4a'),(i%2?1:-1)*rr(3.4,9),0,rr(-14,-4),0,1.3));p('ten','sok0',-.55,.5,HL-.5,1.52);p('ten','tk0',.6,.5,HR+.5,1.46);for(let i=0;i<4;i++)rd('ten','tk',HC[i],1.6+i*.7,-1.6-i*1.2,Math.PI-.5,1.3);}
 {const q=P.heya;const m=mesh(new THREE.PlaneGeometry(30,40).rotateX(-Math.PI/2),M('#9a8468'),0,.012,-12,false);q.add(m);q.add(mesh(box(12,5,.3),M('#c8b490'),0,2.5,-4.4));for(let i=0;i<5;i++)bx(q,.7,1.5,.04,i%2?'#5a7a9a':'#8a3a2a',-3+i*1.5,2.4,-4.22);bx(q,1.6,.08,.7,'#7a5636',0,.72,-1.5);for(const x of [-.7,.7])bx(q,.08,.7,.55,'#5a3e26',x,.35,-1.5);bx(q,.5,.012,.36,'#f4ecd0',-.2,.77,-1.5);for(let i=0;i<7;i++)cy(q,.06,.06,.025,'#f0c84a',.35+(i%3)*.12,.78+Math.floor(i/3)*.03,-1.5,0,0,0,8);p('heya','boh0',-.62,.5,HL-.5,1.62);p('heya','tan',.62,.5,HR+.5,1.5);glowL(q,0,2.0,.6,.5,8,'#ffd9a0');}
 const cams={base:[0,1.1,-1.8,.25,1.3,7.2],kumi:[0,.95,-.6,-.3,.95,5.9],oi:[0,1.2,-1.8,.1,1.4,7.4],kako:[0,1.1,-1.4,.05,1.4,7.0],yami:[0,1.1,-1.3,.25,1.2,6.8],asa:[0,1.0,-1.2,.25,1.2,6.6],ten:[0,.95,-.7,.3,1.0,6.1],heya:[0,1.0,-.8,-.2,1.1,6.2]};return scRet({g,fog:['#ecdcb8',20,85],cams,on(v){const k=P[v]?v:'base';for(const q in P)vis(P[q],q===k);const n=k==='yami'||k==='heya',e=k==='kumi'||k==='asa'||k==='ten'||k==='kako';vis(sN,n);vis(sE,e);vis(sD,!n&&!e);sun.intensity=k==='yami'?.26:n?.42:e?.6:.78;sun.color.set(k==='yami'?'#9ab0f0':n?'#ffe4bc':e?'#ffc8a0':'#fff2d6');const f=k==='yami'?'#121a2e':n?'#8a7a60':e?'#dca888':'#ecdcb8';this.fog=[f,n?10:20,n?44:85];if(scene.fog&&cur===this)scene.fog.color.set(f);},update(t){step(W,t,1.5,.006);R.forEach(r=>{const k=r.userData.k;if(P[k].visible)gallop(r.userData.h,t*(k==='oi'?8:3)+r.userData.b,k==='oi'?.8:.15);});K.forEach((f,i)=>f.scale.y=(f.userData.s0||(f.userData.s0=f.scale.y))*(1+.2*Math.sin(t*11+i)));}});}""","har:scHar")
mapv(R=""" R.har=grp(route([[36.16,36.2],[37.4,36.8],[38.7,37.1]],red,.08),route([[42.6,36.6],[41.0,36.9],[39.5,36.6]],tea(),.1));R.har.add(hring(38.79,37.16,'#ffd25a',.5),hring(39.03,36.86,'#ff7a5a',.4),hring(36.16,36.2,'#ff7a5a',.6));""",
labels="L('アンティオキア',36.3,35.6,'big',.2,'har'),L('エデッサ',38.6,37.75,'big',.2,'har'),L('ハッラーン',39.6,36.2,'big',.2,'har')",
cam="har:cm(38.0,36.6,16,7)",pan="har:[cm(37.2,36.6,13,6),cm(38.8,36.6,12,5)]",tex="har:'aft'")
por(r""" jekermish:svgP(kao('#cf9a6c',24,31)+kusS('#5a2a4a','#3a4a6a')+mayu(2,3.4,'#8a847a')+me(76,.95)+hana()+siwa+kuti(0)+hige('#a8a298',3)+`<path d="M44 52 C46 34 60 16 70 2 C80 16 94 34 96 52Z" fill="#c8a048"/><path d="M38 60 Q70 44 102 60 L100 50 Q70 34 40 50Z" fill="#5a2a4a"/>`),
 joscelin:svgP(kamiU('#4a3020','bob')+kao('#e8c0a0',23,30)+kusS('#a87a2a','#6a4a1a')+kamiS('#4a3020','bob')+mayu(3,3,'#34221a')+me2('#5a4a2a',76,1.1)+hana()+kuti(1)+hige('#4a3020',1))""",
"jekermish:'ジェケルミシュ',joscelin:'ジョスラン'")
yomi("捕虜:ほりょ 総主教:そうしゅきょう 追手:おって 恩人:おんじん 浅瀬:あさせ 姫:ひめ")
people(""" jekermish:{n:'ジェケルミシュ',y:'Jikirmish',k:'モスルのあるじ',t:'ケルボガの死後、モスルのあるじになった。ソクマンとは争っていたが、ハッラーンを守るために手を組んだ。戦いのあと、とらえたエデッサ伯をめぐって、またソクマンと対立する。',ch:17,col:'#3fc0a8'},
 joscelin:{n:'ジョスラン',y:'Joscelin de Courtenay',k:'エデッサ伯のいとこで、いちばんの家来',t:'エデッサの西の土地をおさめていた騎士。ハッラーンの戦いで、伯といっしょにとらえられた。のちに自由になり、伯の解放のためにはたらいた。',ch:17,col:'#e8c04a'}""")
chart(""" {h:860,nodes:{jekermish:[60,60],sokman:[300,60],bourcq:[180,240],joscelin:[300,430],boemon:[180,600],tancred:[60,740]},rels:[
  {a:'jekermish',b:'sokman',l:'敵から味方へ',m:.5,ev:'kumu17',t:'争っていた二人が、共通の敵をむかえうつために手を組んだ。'},
  {a:'sokman',b:'bourcq',l:'とらえる',m:.5,ev:'taihai17',t:'エデッサ伯は、ソクマンの兵にとらえられたという。'},
  {a:'jekermish',b:'bourcq',l:'捕虜を横どり',m:.5,ev:'horyo17',t:'ジェケルミシュの兵が、ソクマンの天幕から伯をつれ去った。'},
  {a:'bourcq',b:'joscelin',l:'ともにとらわれる',m:.5,ev:'taihai17',t:'二人は、それから何年も自由になれなかった。'},
  {a:'boemon',b:'bourcq',l:'恩人を見すてる',m:.5,ev:'kane17',t:'伯は、ボエモンの身代金を集めてくれた人だった。'},
  {a:'boemon',b:'tancred',l:'エデッサをまかせる',m:.5,ev:'kane17',t:'伯のるすのあいだ、タンクレードがエデッサをおさめた。'},
  {a:'jekermish',b:'tancred',l:'こうかんの申し出',m:.5,ev:'kane17',t:'身内の女の人をとりもどすため、金貨か、伯か、どちらかをわたすと言った。'}]}""")
events(""" {id:'hata17',ch:17,y:'1104年 春',n:'どちらの旗を立てる？',img:'har',t:'エデッサ伯とボエモンたちは、東の大切な町ハッラーンをかこんだ。町は降伏しかけていたが、どちらの旗を先に立てるかで言い争い、町に入るのがおくれた、と伝える本もある。'},
 {id:'kumu17',ch:17,y:'1104年 5月',n:'手を組んだ二人',img:'har:kumi',t:'モスルのジェケルミシュと、マルディンのソクマンは、それまで争っていた。だがハッラーンがあぶないと知ると、争いをやめて軍を合わせた。'},
 {id:'taihai17',ch:17,y:'1104年 5月7日ごろ',n:'ハッラーンの戦い',img:'har:kako',b:1,t:'トルコ系の軍がにげるふりをすると、エデッサの隊は遠くまで追いかけ、かこまれてやぶれた。伯とジョスランはとらえられた。はなれた所にいたボエモンとタンクレードの隊は、夜の中を引きあげた。十字軍の国ぐにが、野の戦いでこれほど大きく負けたのは、初めてだった。'},
 {id:'horyo17',ch:17,y:'1104年 5月',n:'捕虜のうばい合い',img:'har:ten',t:'ジェケルミシュの兵が、ソクマンの天幕からエデッサ伯をつれ去った。ソクマンの兵はおこったが、ソクマンは、味方どうしの争いで勝利をだいなしにしたくないと言って、止めたという。二人は別れ、軍はばらばらになった。'},
 {id:'kane17',ch:17,y:'1104年',n:'金貨か、伯か',img:'har:heya',t:'エデッサを守るタンクレードたちが、敵の陣で、ジェケルミシュの身内の女の人をとらえた。ジェケルミシュは、金貨1万5千枚か、エデッサ伯の身がらと、とりかえようと言った。ボエモンとタンクレードは、金貨をえらんだ。伯が自由になったのは、4年後の1108年である。'},
 {id:'kieru17',ch:17,y:'1104年 夏',n:'きえていく旗',img:'map:har',t:'負けたと聞くと、まわりの町は、つぎつぎにアンティオキアからはなれた。西では帝国がタルソスなどと港町を取りもどし、東ではアレッポのリドワーンが土地を取り返した。'}""")
story(r"""const CH17=[
 {bg:'map:har',tag:['1104年 春','エデッサのまわり'],pp:['bourcq'],t:'帰国から1年。エデッサ伯となったブールのボードゥアンから、知らせが来た。「いっしょに、東のハッラーンを取ろう」。'},
 {bg:'har',tag:['1104年 春','ハッラーンの町の前'],pp:['joscelin'],sp:'joscelin',right:1,t:'はちの巣みたいな家でしょう。土をつんだだけなのに、中はすずしいんです。……町の人は、もう降伏してもいいと言っています。'},
 {bg:'har',ev:'hata17',sp:'bourcq',right:1,t:'では、わたしの旗を立てさせよう。エデッサのすぐとなりの町だ。'},
 {bg:'har',sp:'boemon',t:'待て。いっしょに来たのだから、わたしの旗が先だろう。'},
 {bg:'har',sp:'tancred',t:'（……また、これか。アンティオキアでも、マアッラでも、旗のことで、もめたのに。）'},
 {bg:'har:kumi',tag:['1104年 5月','東の野'],pp:['jekermish'],ev:'kumu17',sp:'jekermish',t:'ソクマンどの。きのうまで、わたしたちは敵どうしだった。だが、ハッラーンを取られれば、つぎは、あなたの町か、わたしの町だ。'},
 {bg:'har:kumi',sp:'sokman',right:1,t:'……わかった。争いの続きは、あとにしよう。わたしに、よい考えがある。負けたふりを、するのだ。'},
 {bg:'har:oi',tag:['1104年 5月7日ごろ','バリーフ川の近く'],t:'にらみ合いのあと、トルコ系の軍が、いっせいに背を向けた。エデッサの隊が、さけび声をあげて追いかけていく。'},
 {bg:'har:oi',sp:'tancred',right:1,t:'おじ上、おれたちも行きましょう！ 手がらを、みんな取られてしまう！'},
 {bg:'har:oi',sp:'boemon',t:'……動くな。わたしも昔、あの手を使った。にげる敵が、一度も弓をすてていない。あれは、にげているのではない。'},
 {bg:'har:kako',bgm:'off',ev:'taihai17',t:'川をわたった先で、背を向けていた騎馬が、向きを変えた。丘のかげからも、別の隊があらわれた。エデッサの隊は、のみこまれた。'},
 {bg:'har:kako',bgm:'off',sp:'bourcq',t:'もどれ！ 川の……川のこちらへ、もどれ！'},
 {bg:'har:yami',tag:['1104年 5月 夜','野の陣'],sp:'boemon',t:'伯も、ジョスランも、とらえられた。……夜が明ければ、つぎは、わたしたちだ。火をそのままにして、陣を出る。声を出すな。'}
];
const B17=[
 {bgm:'',t:'うしろの陣には、たき火だけが、のこっている。敵がそれに気づくまで、どれだけの時間があるだろう。'},
 {sp:'boemon',t:'歩く者を、先に行かせろ。騎士は、うしろを守る。だれも、置いていくな！'}
];
const T17A=[{t:'うしろで、角笛が鳴った。空の陣に、敵が気づいたのだ。ひづめの音が、近づいてくる。'}];
const T17B=[{sp:'tancred',t:'川の浅瀬は、まん中だけだ！ 水ぎわで、つまるな！'}];
const ESC17=[{t:'さいごの列が、エデッサへの道に入った。追手の声が、だんだん遠くなる。……東の空が、白くなってきた。'}];
const POST17=[
 {bg:'har:asa',tag:['1104年 5月 夜明け','エデッサへの道'],bgm:'off',t:'夜が明けた。いっしょに出発した列は、半分もいなかった。だれも、数えようとしなかった。'},
 {bg:'har:asa',bgm:'off',sp:'tancred',right:1,t:'……おれが、追いかけようと言ったんです。もし、おじ上が止めなかったら。'},
 {bg:'har:ten',tag:['1104年 5月','ソクマンの陣'],ev:'horyo17',sp:'sokman',t:'なに、ジェケルミシュの兵が、エデッサ伯を、わたしの天幕からつれ去っただと？ ……よせ、剣をしまえ。勝ったその日に、味方どうしで殺し合う気か。'},
 {bg:'har:ten',t:'ソクマンは、自分の軍だけをつれて、帰っていった。手を組んだのは、ほんの短いあいだのことだった。'},
 {bg:'har:heya',tag:['1104年','エデッサ'],ev:'kane17',sp:'tancred',right:1,t:'ジェケルミシュが、とらえた姫をかえせば、金貨1万5千枚か、エデッサ伯か、どちらかをわたす、と……。伯が帰れば、おれは、この町を出ることになります。'},
 {bg:'har:heya',t:'ボエモンは、長いあいだ、だまっていた。1年前、自分の身代金を集めてくれたのは、その伯だった。'},
 {bg:'har:heya',sp:'boemon',t:'……金貨にしよう。兵を、やとわなければならない。'},
 {bg:'map:har',tag:['1104年 夏','アンティオキアのまわり'],ev:'kieru17',t:'負けたうわさは、風より早かった。東の町も、西の港も、つぎつぎに旗を下ろした。ボエモンの国は、数か月で、町のまわりだけになった。'},
 {bg:'ant',tag:['1104年 秋','アンティオキア'],sp:'boemon',t:'東にはアレッポ、西には皇帝。兵も、金も、もうない。……のこっている道は、一つだけだ。海のむこうへ行く。'}
];""")
battle(r"""/* ---------- 第17章 ハッラーンの夜：歩く味方を、エデッサへの道までにがす ---------- */
const MAPHA=['PPPPPPPP','PPPPPPPP','PPFPPPPP','PPPPPPPP','PPPPPFPP','PPPPPPPP','RRRrrRRR','PPPPPPPP','PPPPPPFP','uuuPPPPP'];
function mkUnitsHA(){
 const R=o=>bu(Object.assign({side:'r',ban:null},o)),N=(id,name,sk,x,y,o={})=>R(Object.assign({id,name,sk,x,y,mhp:20,atk:0,def:3,mov:3,noatk:1,ref:1},o)),K=(id,x,y,o={})=>bu(Object.assign({side:'e',ban:null,id,name:'追手の弓兵',sk:'tk',cav:1,col:HC[(x+y)%5],x,y,mhp:14,atk:6,def:2,mov:5,mode:'kite'},o));
 const a=[R({id:'hero',name:'ボエモン',sk:'boh',cav:1,lan:1,ld:1,big:1,deco:1,ban:'bo',col:'white',x:3,y:1,mhp:38,atk:11,def:6,mov:5}),R({id:'ta',name:'タンクレード',sk:'tanf',cav:1,lan:1,big:1,ban:'#2a7a4a',col:'bay',x:5,y:1,mhp:32,atk:10,def:5,mov:5}),
  R({id:'k1',name:'アンティオキアの騎士',sk:'nkc',cav:1,lan:1,col:'dun',x:1,y:1,mhp:26,atk:9,def:5,mov:5}),R({id:'k2',name:'馬をなくした騎士',sk:'kis',x:4,y:2,mhp:26,atk:9,def:5,mov:4}),R({id:'x1',name:'弩の兵',sk:'gen',x:3,y:2,mhp:20,atk:7,def:3,mov:4,pila:6,sling:true}),
  N('n1','総主教ベルナール','bi',4,3,{big:1,mhp:20}),N('n2','けがをした兵','pb',2,4,{mov:2}),N('n3','歩く巡礼','w1',5,3,{mhp:16}),N('n4','つかれた歩兵','ps',3,3),
  K('b1',0,0),K('b2',7,0),K('b3',7,2)];
 a.forEach(u=>{u.hp=u.mhp;u.done=false;u.gone=false;});return a;
}
async function turnHA(){const t=F.turn;S.busy=true;
 const E=(id,name,sk,cav,x,y,o={})=>Object.assign({id,name,sk,side:'e',cav,col:HC[t%5],x,y,pila:0,shield:false,mhp:22,atk:9,def:4,mov:5,mode:'atk'},o),A=(id,x,y)=>E(id,'追手の弓兵','tk',1,x,y,{mhp:16,atk:7,def:2,mode:'kite'});
 if(t===2){await talk(T17A);spawnU(E('v1','追手の騎馬兵','tk0',1,2,0),[[1,0],[3,0]]);spawnU(E('v2','追手の騎馬兵','tk0',1,5,0),[[6,0],[4,0]]);spawnU(A('v3',0,5),[[0,4],[0,3]]);spawnU(A('v4',7,5),[[7,4],[7,3]]);}
 if(t===3){await talk(T17B);spawnU(A('c1',7,7),[[7,8],[7,6]]);spawnU(E('c2','先まわりした騎馬兵','tk0',1,7,8),[[7,9],[6,9]]);}
 if(t>=4&&t<=16){spawnU(E('w'+t,'追手の騎馬兵','tk0',1,t%2?1:6,0),[[t%2?2:5,0],[3,0]]);if(t%2===0)spawnU(A('d'+t,7,7),[[7,8],[7,6]]);}
 S.busy=false;render();}
function decorHA(g){const np=o=>o.traverse(q=>q.userData.noPick=1),ad=(o,x,y,z,r=0,s=1)=>{place(o,x,y,z,r,s);np(o);g.add(o);return o;};
 {const w=water(40,1.0,'#3a5a7a');const z=wp(0,6).z;w.position.set(0,-.05,z);np(w);g.add(w);for(let i=0;i<24;i++){const x=rr(-9,9);if(Math.abs(x)<1.2)continue;const m=mesh(cone(.028,.36,4),M('#6a7a4a'),x,.16,z+(i%2?.5:-.5),false);np(m);g.add(m);}}
 for(let i=0;i<7;i++){const x=-4.4+i*1.5;ad(tento('#d8ccb0',i%2?'#b03028':'#2a7a4a'),x,0,-H/2-1.7-(i%2)*1.0,0,1.0);const f=fire(.5);f.position.set(x+.7,.1,-H/2-1.0);np(f);g.add(f);}for(let i=0;i<12;i++){const s=i%2?1:-1;ad(zoki(rr(.8,1.3)),s*rr(W/2+1,W/2+7),0,rr(-H/2,H/2));}
 {const p=wp(1,9);const t=torch();np(t);place(t,-W/2-.3,.5,p.z,0,1.1);g.add(t);const l=new THREE.PointLight('#ffa850',.8,4);l.position.set(p.x,1.2,p.z);g.add(l);ad(hata('#5a7a9a'),-W/2-.45,0,p.z-.3,0,1.3);}}""",
r""" harran:{id:'harran',pside:'ボエモンの隊',name:'ハッラーンの夜',era:'1104年5月',par:6,map:MAPHA,pre:B17,units:mkUnitsHA,decor:decorHA,onTurn:turnHA,night:true,nightK:.46,quiet:true,gcol:'#5a5a48',needCapt:true,flee:true,minR:.15,winH:'のがれた',esc:3,escLose:'歩く味方を、にがしきれなかった',vipLose:'歩く味方を、にがしきれなかった',vipHist:'馬をなくした者や、けがをした者は、にげおくれた。この戦いで帰らなかった人の数は、本によって大きくちがう。',fallT:ESC17,eauraT:'大将のはげまし',
  tn:{P:'夜の野',F:'しげみ',R:'バリーフ川',r:'浅瀬',u:'エデッサへの道'},tx:{r:'川をわたれるのは、ここだけ',u:'歩く味方が、ここまで来ればにげられる'},top:{P:['#a49c78','#9c9472'],F:['#5a6a48','#54644a'],r:['#7a94a0','#748e9a'],R:['#3a5a7a','#365676'],u:['#c8a868','#c2a262']},
  note:'戦って勝つのではなく、<b>にがす</b>戦い。武器のない<b>4つの部隊</b>（総主教、けがをした兵、巡礼、つかれた歩兵）のうち、<b>3つ</b>が、左下の<b>エデッサへの道</b>（黄色いマス）に着けば終わる。川をわたれるのは、まん中の浅瀬だけ。追手は、あとからあとから来る。騎士は、にげる味方と追手のあいだに立とう。',
  goal:['歩く味方の3部隊が、エデッサへの道に着く','2部隊が追手にやられる、またはボエモン（金の輪）が退く'],
  fail:{unrest:{title:'騎士がのこらなかった',msg:'歩く者はにげられたが、国を守る騎士が、ほとんどのこらなかった。',hist:'この敗北のあと、アンティオキアとエデッサには、国を守る兵がまるで足りなくなった。',lines:[{bg:'har:asa',tag:['','エデッサへの道'],sp:'tancred',t:'……騎士は、これだけですか。'}]},senate:{title:'夜が明けてしまった',msg:'明るくなった野で、追手にかこまれてしまった。',hist:'ボエモンの隊が助かったのは、夜のうちに動いたからだった。',lines:[{bg:'har:asa',tag:['','エデッサへの道'],sp:'tancred',t:'もう、かくれる所がない……。'}]}}}""",
"harran:'歩く4部隊を、毎ターンまっすぐ浅瀬へ進める。浅瀬は2マスしかないので、2部隊ずつわたす。騎士は川の手前で横にならび、追手を止める。敵をぜんぶたおす必要はない。'")
chapter("next:'つぎの章：ハッラーン","{short:'第17章',sub:'第17章',name:'ハッラーン',year:'1104年 春〜夏',from:'map:mel',pre:CH17,battle:'harran',post:POST17,\n  did:'ボエモンたちはハッラーンを取ろうとしたが、大敗した。夜の中を引きあげ、とらえられたエデッサ伯は、見すてられた。',\n  learn:'同じ相手の前では手を組み、相手がいなくなると、分け前で争う。それは、どちらの側でも同じだった。ボエモンは、自分を助けてくれた人を助けなかった。国を守るため、だったのかもしれない。だが、そうして守った国も、少しずつ小さくなっていった。',\n  next:'つぎの章：西へ帰る船（準備中）'}")
# ---- しくみ：歩く味方をにがす（BD.esc＝にがす数、部隊の ref:1、マス u）----
rep(" if(BD.vipAt){const v=U.find(u=>u.vip);"," if(BD.esc&&!F.rout){for(const u of U.filter(u=>u.ref&&!u.gone&&MAP[u.y][u.x]==='u')){F.esc=(F.esc||0)+1;pop(u,'にがした！ '+F.esc+'/'+BD.esc,'s');await leaveU(u);}if((F.esc||0)>=BD.esc)F.fall=true;else if(U.filter(u=>u.ref&&!u.gone).length+(F.esc||0)<BD.esc){await lose(BD.escLose);return true;}}\n if(BD.vipAt){const v=U.find(u=>u.vip);")
rep("hp=rs.reduce((a,u)=>a+(u.gone?0:u.hp),0),r=hp/mh;","hp=rs.reduce((a,u)=>a+(u.gone&&!(u.ref&&u.left)?0:u.hp),0),r=hp/mh;")
rep("lost:rs.filter(u=>u.gone).length};","lost:rs.filter(u=>u.gone&&!(u.ref&&u.left)).length};")
lib.save()
b=open('tests/bot.py').read()
if 'u.ref' not in b:
    a="if(V&&(u.vip||(";assert b.count(a)==1;b=b.replace(a,"if(V&&(u.vip||u.ref||(")
    a="const pick=u.vip||(";assert b.count(a)==1;b=b.replace(a,"const pick=u.vip||u.ref||(")
    a="(d[k]??50)*pick+(u.vip?0:D*.8)";assert b.count(a)==1;b=b.replace(a,"(d[k]??50)*pick+(u.vip||u.ref?0:D*.8)")
    a="F.cart||u.vip?'u':'z'";assert b.count(a)==1;b=b.replace(a,"F.cart||u.vip||u.ref?'u':'z'")
    a="'QGK'.includes(MAP[Y][X])";assert b.count(a)==1;b=b.replace(a,"'QGKR'.includes(MAP[Y][X])")
    open('tests/bot.py','w').write(b)
