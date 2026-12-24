# 第11章「塔の夜」（作業：仲間に、どこまで話す？＋戦い：夜、静かに進んで門を開く。「勝利」は出さない）
import sys;sys.path.insert(0,'chapters')
import lib;from lib import *
kn(""" fir:{c:'#5a4a6a',m:'#7a6a50',md:'#5a4c38',lam:1,hl:'bare',w:'bare',be:2,hr:'#4a3a2e',hs:'bowl',cp:'#3a3448',sk:'#cf9a70'},            /* フィールーズ */
 eti:{c:'#3a5aa0',m:'#8a8e94',hl:'bare',hr:'#8a6a4a',hs:'bob',be:1,w:'bare',cp:'#c8b45a',sk:'#ecc8a8',ju:1},                         /* エティエンヌ */
 yag2:{c:'#5a3a6a',m:'#8a7a58',md:'#66583c',lam:1,hl:'turk',w:'bare',be:2,hr:'#eae6dc',cp:'#5a3a6a',sk:'#cf9a6c'}""")
scene(r"""/* 塔の夜。base=フィールーズの塔の下（はしご） mitu=ひそかな話 niga=去っていくエティエンヌ hata=夜明けの塔の旗 asa=だれもいない朝の通り nige=にげるヤギ・シヤン */
function scTou(){seed=1111;const g=new THREE.Group();const sD=sky('#6aa0d8','#f0e6cc','#a0a070'),sN=sky('#080d1e','#222c50','#0a0c14'),sA=sky('#5a6a90','#f0c098','#6a6054');g.add(sD,sN,sA);const sun=dayL(g);const gD=new THREE.Group(),gM=new THREE.Group();flatGround(gD,'#a0a45c');flatGround(gM,'#4a4c38');g.add(gD,gM);
 const P=PH(g,['base','mitu','niga','hata','asa','nige']);const W=[],R=[],K=[];const p=(k,...a)=>{const q=put(P[k],...a);W.push(q);return q;};const rd=(k,sk,c,x,z,r,s,o={})=>{const q=rider(sk,c,o);place(q,x,0,z,r,s);q.userData.b=rnd()*6;q.userData.k=k;P[k].add(q);R.push(q);return q;};const hi=(k,x,z,s=.9)=>{const q=kagari(s);place(q,x,0,z);P[k].add(q);K.push(q.userData.f);};
 const tou=k=>{const q=P[k];for(let i=0;i<9;i++)q.add(place(jouB(2,3.0),-8+i*2,0,-4.6));const t=touB(5.0,2.2);q.add(place(t,.4,0,-4.5));bx(q,.62,.86,.08,'#1a120c',.4,3.5,-3.36);bx(q,.5,.74,.04,'#ffb860',.4,3.5,-3.33);bx(q,.84,.08,.3,'#b8a480',.4,3.05,-3.3);};
 tou('base');{const l=new THREE.Group();for(const s of [-1,1])cy(l,.025,.025,3.4,'#c8a868',s*.2,1.7,0,0,0,0,5);for(let i=0;i<11;i++)bx(l,.4,.035,.035,'#c8a868',0,.2+i*.3,0);place(l,.4,0,-2.75);l.rotation.x=-.16;P.base.add(l);const f=put(P.base,'fir',.4,-3.32,Math.PI,1.1);f.position.y=2.98;const c=put(P.base,'kis',.4,-2.72,0,1.3);c.position.y=1.15;}p('base','boh0',-.62,.5,HL-1.2,1.62);p('base','kis',1.15,.3,.25);p('base','kis',-1.5,-.5,-.4);p('base','kis',1.6,-.9,.2);p('base','kis',-.7,-1.2,-.3);P.base.add(stars());
 {const q=P.mitu;for(let i=0;i<9;i++)q.add(place(jouB(2,2.4),-8+i*2,0,-13));for(let i=0;i<4;i++)q.add(place(touB(3.6,1.2),-7+i*4.4,0,-12.9));for(let i=0;i<14;i++)q.add(place(i%3?zoki(rr(1.2,1.9)):pine(rr(1.5,2.2)),(i%2?1:-1)*rr(1.9,7),0,rr(-9,-1.4)));p('mitu','boh0',-.5,.6,HL-.45,1.62);p('mitu','fir',.5,.6,HR+.45,1.5);q.add(stars(),moonM(-13,21,-70,2.2));glowL(q,0,1.8,2.4,.55,7,'#c8d4ff');}
 {const q=P.niga;q.add(antMachi());for(const [x,z,c] of [[-2.6,-3.4,'#3a5aa0'],[2.8,-3.6,'#a89a7a']])q.add(place(tento('#d8ccb0',c),x,0,z,0,1.6));p('niga','eti',-.45,.6,HL-.5,1.52);p('niga','boj',.55,.6,HR+.5,1.62);q.add(place(horse('bay'),-1.8,0,-.6,-2.3,1.4));p('niga','kis',-1.6,-1.6,HL);p('niga','h2',1.5,-1.0,HR+.2);}
 tou('hata');{P.hata.add(place(hata('bo'),1.0,1.1,-3.2,0,1.7));p('hata','boh0',0,.4,.15,1.62);p('hata','kis',-1.3,-.6,-.1);p('hata','kis',1.35,-.7,.1);}
 {const q=P.asa;const m=mesh(new THREE.PlaneGeometry(30,40).rotateX(-Math.PI/2),M('#8a7e68'),0,.012,-12,false);m.receiveShadow=true;q.add(m);for(let i=0;i<5;i++)for(const s of [-1,1])q.add(place(ishi((i*2+(s>0))%4),s*2.75,0,-.2-i*2.5,-s*Math.PI/2+rr(-.05,.05),2.1));q.add(place(dokyo(),0,0,-15,0,2.2));{const d=new THREE.Group();bx(d,.75,1.25,.06,'#5a3a22',0,.62,0);place(d,-1.35,0,-1.5,.9);d.rotation.z=.12;q.add(d);const k=mesh(cyl(.2,.15,.24,10),M('#a07848'),.55,.15,-.15);k.rotation.z=1.4;q.add(k);for(let i=0;i<7;i++)sp(q,.06,i%2?'#d8903a':'#c8b060',.75+rr(0,.6),.06,-.2+rr(-.3,.4));const s=new THREE.Group();bx(s,.12,.06,.26,'#6a4028',0,.03,0);place(s,-.35,0,.35,.7);q.add(s);const n=mesh(box(.75,.03,.5),M('#4a6a8a'),.0,.03,-1.6);n.rotation.y=.5;q.add(n);}smoke(q,1.6,1.8,-11,8,1.5);}
 {const q=P.nige;for(let i=0;i<9;i++)q.add(place(mountain(rr(6,10),rr(4,8),false,'#7a7a68'),-26+i*7,-.2,rr(-40,-28)));for(let i=0;i<14;i++)q.add(place(zoki(rr(1.0,1.6)),(i%2?1:-1)*rr(2.2,9),0,rr(-16,-2)));rd('nige','yag2','white',0,.4,Math.PI-.5,1.5,{deco:1});rd('nige','tk','bay',1.5,-1.4,Math.PI-.5,1.36);rd('nige','tk','dun',-1.1,-1.9,Math.PI-.5,1.36);}
 const cams={base:[0,1.75,-1.8,-.5,.8,7.6],mitu:[0,.95,-.6,.3,.95,5.8],niga:[0,1.5,-2.2,-.25,.9,7.4],hata:[0,2.1,-2.2,.3,-.1,8.4],asa:[0,1.1,-3,0,.8,7.4],nige:[0,1.0,-.9,-.4,1.1,6.2]};return scRet({g,fog:['#e4e0c4',18,75],cams,on(v){const k=P[v]?v:'base';for(const q in P)vis(P[q],q===k);const n=k==='base'||k==='mitu',a=k==='hata'||k==='asa'||k==='nige';vis(gM,n);vis(gD,!n);vis(sN,n);vis(sA,a);vis(sD,!n&&!a);sun.intensity=n?.32:a?.55:.88;sun.color.set(n?'#9ab0f0':a?'#ffd0b0':'#fff2d6');const f=n?'#141c34':a?'#d8b8a0':'#e4e0c4';this.fog=[f,n?9:a?12:18,n?44:a?46:80];if(scene.fog&&cur===this)scene.fog.color.set(f);},update(t){step(W,t,1.5,.005);R.forEach(r=>{if(P[r.userData.k].visible)gallop(r.userData.h,t*8+r.userData.b,.8);});smokeTick(P.asa,t);K.forEach((f,i)=>f.scale.y=1+.2*Math.sin(t*11+i));}});}""","tou:scTou")
mapv(R=""" R.ker=grp(route([[42.9,36.4],[41.2,36.9],[39.2,37.15]],tea(),.14),route([[38.5,37.05],[37.6,36.6],[36.5,36.3]],tea(),.14));R.ker.add(hring(38.79,37.16,'#ffd25a',.7),hring(36.16,36.2,'#ffd25a',.9));R.ker.children[1].userData.at=2;""",
labels="L('モスル',42.8,35.9,'hl',.2,'ker'),L('エデッサ',38.8,37.7,'',.2,'ker'),L('アンティオキア',36.5,35.65,'big',.2,'ker')",
cam="ker:cm(39.6,36.5,19,8)",pan="ker:[cm(41.2,36.5,16,7),cm(37.8,36.4,16,7)]",tex="ker:'aft'")
por(r""" firuz:svgP(kao('#cf9a70',24,30)+kusS('#5a4a6a','#3a3448')+kamiS('#4a3a2e','bowl')+mayu(4,3.2,'#3a2c22')+me(76,1)+hana()+siwa+kuti(-1)+hige('#4a3a2e',3)),
 kerboga:svgP(kao('#cf9a6c',25,32)+kusS('#2a2a4a','#8a2a2a')+mayu(3,4,'#1c1410')+me(75,1)+hana()+kuti(0)+hige('#1c1410',3)+`<path d="M44 52 C46 34 60 16 70 2 C80 16 94 34 96 52Z" fill="#c8a048"/><path d="M70 2 q-9 -6 -2 -14 q8 6 2 14z" fill="#f4efe2"/><path d="M38 60 Q70 44 102 60 L100 50 Q70 34 40 50Z" fill="#3a2c4c"/>`),
 etienne:svgP(kamiU('#8a6a4a','bob')+kao('#ecc8a8',23,30)+kusS('#3a5aa0','#c8b45a')+kamiS('#8a6a4a','bob')+mayu(4,2.8,'#6a5038')+me2('#5a7a9a',77,1.05)+hana()+kuti(-1)+hige('#8a6a4a',1))""",
"firuz:'フィールーズ',kerboga:'ケルボガ',etienne:'エティエンヌ'")
yomi("秘密:ひみつ 合図:あいず 塔:とう 見はり:みはり 息子:むすこ 裏切り:うらぎり 病気:びょうき 夜明け前:よあけまえ")
people(""" firuz:{n:'フィールーズ',y:'Firuz',k:'町の塔をいくつか守っていた人',t:'アルメニア人の生まれで、イスラム教に改宗していたという。なぜ町をうらぎったのかは、はっきりしない。お金と領地を約束されたとも、穀物をかくして罰を受け、うらんでいたとも書かれている。',ch:11,col:'#c86a4a'},
 kerboga:{n:'ケルボガ',y:'Kerbogha',k:'モスルのあるじ',t:'スルタンの名のもとに、シリアやメソポタミアの領主たちを集めて、アンティオキアへ向かった。とちゅうでエデッサを3週間ほどかこんだため、着くのがおくれた。',ch:11,col:'#3fc0a8'},
 etienne:{n:'ブロワ伯エティエンヌ',y:'Étienne de Blois',k:'フランスの大貴族。妻はイングランド王の娘',t:'妻アデルに送った手紙がのこっていて、十字軍のようすを知る大切な史料になっている。町が落ちる前の日に、病気だと言って陣を去った。帰り道で皇帝に会ったことが、大きな事件につながる。',ch:11,col:GD}""")
chart(""" {h:880,nodes:{kerboga:[180,60],yagis:[300,220],firuz:[180,400],boemon:[60,560],raymond:[300,560],etienne:[60,220],ademar:[180,740]},rels:[
  {a:'kerboga',b:'yagis',l:'助けに向かう',ev:'kerboga11',t:'ヤギ・シヤンの願いを受けて、大軍で東から向かっていた。'},
  {a:'yagis',b:'firuz',l:'塔をまかせる',m:.5,ev:'yakusoku',t:'フィールーズは、町を守る塔をまかされていた。'},
  {a:'firuz',b:'boemon',l:'ひそかな約束',m:.5,ev:'yakusoku',t:'息子を人質としてボエモンにあずけた、とも伝えられる。'},
  {a:'boemon',b:'raymond',l:'町はだれのもの？',m:.5,ev:'torikime',t:'ほかの諸侯がみとめたあとも、レーモンだけは納得していなかった。'},
  {a:'etienne',b:'boemon',l:'去っていく',m:.5,ev:'saru11',t:'エティエンヌは、ボエモンのひそかな計画を知らないまま、陣を去ったとみられる。'},
  {a:'boemon',b:'ademar',l:'会議で決める',m:.55,ev:'torikime',t:'皇帝が助けに来ないなら、町をボエモンのものにする、と決まった。'}]}""")
events(""" {id:'kerboga11',ch:11,y:'1098年 5月',n:'ケルボガの大軍',img:'map:ker',t:'モスルのケルボガが、これまでにない大軍を集めて西へ向かった。とちゅうでボードゥアンのエデッサをかこんだが、落とせずに3週間ほどを使った。この3週間がなければ、十字軍は町の外で、はさみうちになっていた。'},
 {id:'yakusoku',ch:11,y:'1098年 5月',n:'ひそかな約束',img:'tou:mitu',t:'ボエモンは、塔を守るフィールーズと、何度もひそかに連絡をとっていた。町へ入れてくれれば、お金と名誉をあたえると約束した。'},
 {id:'torikime',ch:11,y:'1098年 5月の終わり',n:'町を取った者のものに',img:'mizube',t:'はじめ諸侯は、「みんなで苦労したのだから、みんなのものだ」と反対した。だが、ケルボガが近いと知って、「皇帝が助けに来なければ、町を取ったボエモンにあたえる」と決めた。'},
 {id:'saru11',ch:11,y:'1098年 6月2日',n:'去ったエティエンヌ',img:'tou:niga',t:'ブロワ伯エティエンヌは、病気を理由に、兵をつれて陣を去った。町が落ちたのは、そのわずか数時間あとだった。'},
 {id:'tou11',ch:11,y:'1098年 6月3日 夜明け前',n:'二人姉妹の塔',img:'tou',b:1,t:'軍は出発するふりをして、夜のうちに引き返した。「二人姉妹の塔」とよばれた塔の窓からはしごが下ろされ、60人ほどがのぼった所で、はしごがこわれたという。のぼった兵が、中から門を開いた。'},
 {id:'asa11',ch:11,y:'1098年 6月3日',n:'アンティオキアの朝',img:'tou:asa',t:'門から入った兵たちは、町の人びとを、兵かどうかも、宗教も区別せずに殺した。イスラム教徒だけでなく、キリスト教徒も命を落とした。長い飢えとうらみがあったとしても、武器を持たない人びとを殺したことに変わりはない。当時の十字軍の側の本にも、通りは、なくなった人であふれていたと書かれている。'},
 {id:'yagis11',ch:11,y:'1098年 6月3日',n:'ヤギ・シヤンの死',img:'tou:nige',t:'ヤギ・シヤンは、わずかな兵と町を出たが、とちゅうで馬から落ち、命を落とした。家族と町を置いてきたことを、なげきつづけていたと、イブン・アルアシールは書いている。山の上の城は、息子のシャムス・アッダウラが守りつづけた。'}""")
story(r"""const CH11=[
 {bg:'map:ker',tag:['1098年 5月','モスルからアンティオキアへ'],pp:['kerboga'],ev:'kerboga11',t:'東のモスルから、ケルボガがひきいる、これまでにない大軍が動きだした。いまは、ボードゥアンのいるエデッサをかこんでいる。ここへ来るのは、もう時間の問題である。'},
 {bg:'tou:mitu',tag:['1098年 5月 夜','アンティオキアの城壁の外'],pp:['firuz'],ev:'yakusoku',sp:'firuz',right:1,t:'……わたしは、塔を三つあずかっている。約束を守ってくれるなら、あなたの兵を、中へ入れよう。'},
 {bg:'tou:mitu',sp:'boemon_j',t:'かならず守る。金も、名誉もだ。……このことは、だれにも言うな。わたしも、時が来るまで言わない。'},
 {bg:'mizube',tag:['1098年 5月','アデマールの天幕'],sp:'boemon_j',t:'もし、だれか一人が町を取ることができたら、その者に、町をあたえてはどうだろう。'},
 {bg:'mizube',sp:'raymond',right:1,t:'ばかを言うな。みなで飢え、みなで戦ってきたのだ。町は、みなのものだ。……それに、皇帝への誓いを、わすれたのか。'},
 {bg:'mizube',t:'数日後。ケルボガがエデッサをあきらめ、こちらへ向かったという知らせがとどいた。会議の天幕は、静まりかえった。'},
 {work:'himitu11'},
 {bg:'mizube',ev:'torikime',sp:'ademar',t:'では、こうしましょう。皇帝が、約束どおり助けに来られたら、町は皇帝へ。来られなければ、町を取った者のものに。……よろしいですね。'},
 {bg:'tou:niga',tag:['1098年 6月2日','十字軍の陣'],pp:['etienne'],ev:'saru11',sp:'etienne',t:'わたしは……病気なのだ。海べの町で、少し休ませてもらう。……きみも、にげたほうがいい。もう、おしまいだよ。'},
 {bg:'tou:niga',t:'大貴族のエティエンヌが、兵をつれて去っていく。ボエモンは、その背中を、何も言わずに見送った。'},
 {bg:'tou:mitu',tag:['1098年 6月2日 夜','山のかげ'],t:'夕方、軍は南へ出発した。町の見はりにも、よく見えるように。そして日がくれると、足音をしのばせて、引き返してきた。'},
 {bg:'tou',tag:['1098年 6月3日 夜明け前','二人姉妹の塔の下'],ev:'tou11',sp:'firuz',right:1,t:'なんだ、これだけか。……ボエモンは、どこにいる。早くしろ、見まわりが来るぞ！'},
 {bg:'tou',sp:'boemon_j',t:'ここだ。……音を立てるな。目をさまさせずに進み、門のかんぬきをはずす。それだけを考えろ。'}
];
const B11=[
 {t:'60人ほどがのぼった所で、はしごが、音をたててこわれた。もう、うしろからは、だれも来ない。'},
 {sp:'boemon_j',t:'……のぼった者だけで行くしかない。左の道の見はりは、眠っている。できるだけ、静かに。'}
];
const T11A=[{sp:'firuz',t:'いそげ！ 東の空が、白くなってきた。もうすぐ、交代の兵が起きてくる！'}];
const T11B=[{t:'角笛が鳴った。塔という塔で、見はりの兵が、いっせいに目をさます。'},{sp:'boemon_j',t:'もう、かくれてもむだだ。門まで走れ！'}];
const CAP11=[{t:'重いかんぬきが、はずれた。二人がかりで、門をおす。……外の朝の光が、細く、さしこんできた。'}];
const POST11=[
 {bg:'tou:hata',tag:['1098年 6月3日 夜明け','二人姉妹の塔'],bgm:'off',t:'門の外で待っていた大軍が、町へ流れこんだ。塔の上に、赤い旗があがった。'},
 {bg:'tou:asa',tag:['1098年 6月3日','アンティオキアの町'],ev:'asa11',bgm:'off',t:'兵たちは、町の人びとを、つぎつぎに殺した。武器を持たない人も、女の人も、子どももいた。暗がりの中で、同じキリスト教徒の家にも、おし入った。'},
 {bg:'tou:asa',bgm:'off',t:'8か月のあいだ、この町の中で、パンを焼き、いのり、くらしていた人たちだった。止める者は、いなかった。'},
 {bg:'tou:nige',tag:['1098年 6月3日','町の外の山道'],ev:'yagis11',bgm:'off',sp:'yagis',t:'……わたしは、なぜ、にげているのだ。家族も、町の者も、みんな、あそこに……。'},
 {bg:'ant',tag:['1098年 6月3日 夕方','アンティオキア'],bgm:'off',t:'町は、十字軍のものになった。けれども、山の上の城だけは、ヤギ・シヤンの息子が門をとじ、旗をおろさなかった。'},
 {bg:'map:ker',tag:['1098年 6月','アンティオキアへ'],t:'そして、わずか二日ほどあと。東の丘に、ケルボガの大軍の、先頭の旗があらわれた。かこんでいた者たちが、こんどは、かこまれる番だった。'}
];""")
works(r"""/* 第11章の作業：仲間に、どこまで話す？ */
WORKS.himitu11=async function(){
 const W=$('#wk');W.classList.add('on');const D='<div class="wkday">アデマールの天幕</div>',H=(x,y,c,s=1)=>`<g transform="translate(${x} ${y}) scale(${s})"><path d="M-7 14 q0 -14 7 -14 q7 0 7 14z" fill="${c}"/><circle cy="-5" r="4.6" fill="#e8c09a"/></g>`,FU=(x,y,w,t='')=>`<path d="M${x} ${y} h${w} v16 h-${w*.55} l-6 7 v-7 h-${w*.45-6}z" fill="#fff"/>${t}`,TO='<path d="M66 60 V26 h4 v4 h5 v-4 h5 v4 h5 v-4 h4 v34z" fill="#d8c8a8"/><path d="M74 40 h7 v8 h-7z" fill="#ffb860"/>';
 await wkAsk(D,'仲間に、どこまで話す？','ケルボガが着くまで、あと数日。塔の約束のことを知っているのは、ボエモンだけだ。どこかから町にもれれば、フィールーズは殺され、すべてが終わる。',[
  {k:'zenbu',n:'フィールーズの名前も塔のことも、みんなに話す',svg:NO2D(H(20,44,'#b03028',1.2)+FU(32,10,44,'<path d="M50 14 v9 h-4 v-4 M58 14 v9 M50 18 h8" stroke="#8a6a3a" stroke-width="2" fill="none"/>')+H(66,48,'#7a2030')+H(80,48,'#c8a03a')+H(92,50,'#5a7a5a'))},
  {k:'damaru',n:'だれにも言わず、自分の隊だけで町に入る',svg:NO2D(TO+H(22,42,'#b03028',1.2)+H(38,46,'#8a5a5a')+H(50,46,'#8a5a5a')+'<path d="M14 18 h16 M18 24 h8" stroke="#fff" stroke-width="2"/>')},
  {k:'ok',n:'「町に入る方法がある」とだけ言い、町をどうするかを決める',svg:NO2D(H(20,44,'#b03028',1.2)+FU(32,10,30,'<path d="M42 18 h10 M47 14 v8" stroke="#c8241e" stroke-width="2.4"/>')+H(66,48,'#7a2030')+H(80,48,'#c8a03a')+'<path d="M84 14 h10 v12 h-10z M86 14 v-4 q3 -5 6 0 v4" fill="#e8c04a" stroke="#8a6a20" stroke-width="1.6"/>')}],
  {zenbu:'陣には、町に知り合いのいる商人も、敵の見はりもまじっている。話は、その日のうちに町へとどいてしまう。',damaru:'一つの隊だけでは、大きな町をおさえきれない。それに、あとで「だました」と、仲間どうしの戦いになる。'});
 await wkOk(D,'これだ！','くわしいことは話せない、とはっきり言う。そのうえで、いちばんもめそうな「町はだれのものか」を、先に決めてしまう。レーモンは、最後まで、むずかしい顔をしていた。','つぎへ');W.classList.remove('on');
};""")
battle(r"""/* ---------- 第11章 塔の夜：城壁の上から、眠る見はりのあいだをぬけて、門を開く ---------- */
const MAPTU=['QQQGGQQQ','YPPIIPPY','YPPPPPPY','YPPYYPPY','PPPYYPPP','PPYYYYPP','PPPPPPPP','YAAAAAAY','QAAAAAAQ','QQQAAQQQ'];
function mkUnitsTU(){
 const R=o=>bu(Object.assign({side:'r',ban:null},o)),K=(id,name,sk,x,y,o={})=>R(Object.assign({id,name,sk,x,y,mhp:24,atk:9,def:5,mov:4},o)),S0=(id,x,y,sk='tk0')=>bu({side:'e',ban:null,id,name:'眠っている見はり',sk,x,y,mhp:15,atk:8,def:3,mov:3,mode:'sleep',m1:'atk'}),W0=(id,x,y,m,o={})=>bu(Object.assign({side:'e',ban:null,id,name:'起きている見はり',sk:'tk0',x,y,mhp:18,atk:8,def:4,mov:3,mode:m},o));
 const a=[K('hero','ボエモン','bohf',3,8,{ld:1,big:1,mhp:36,atk:11,def:6}),K('fu','フーシェ','kis',4,8,{big:1,mhp:28,atk:10}),K('k1','ボエモンの騎士','kis',2,8),K('k2','ボエモンの騎士','kis',5,8),K('k3','ボエモンの兵','ps',3,9,{atk:8}),K('k4','ボエモンの兵','ps',4,9,{atk:8}),
  S0('s1',1,6),S0('s2',0,4),S0('s3',2,4),S0('s4',1,2),W0('w1',6,5,'hold'),W0('w2',5,4,'hold'),W0('w3',6,2,'hold'),W0('g1',3,1,'hold',{name:'門の見はり',mhp:22,def:5}),W0('g2',4,1,'hold',{name:'門の見はり',mhp:22,def:5})];
 a.forEach(u=>{u.hp=u.mhp;u.done=false;u.gone=false;});return a;
}
async function turnTU(){const t=F.turn;S.busy=true;
 if(t===4)await talk(T11A);
 if(t===6){await talk(T11B);U.filter(u=>!u.gone&&u.mode==='sleep').forEach(wakeU);U.forEach(u=>{if(u.side==='e'&&!u.gone&&u.mode==='hold'&&u.id[0]==='w')u.mode='atk';});}
 if(t>=6&&t<=14)for(const [i,x,y] of [[0,0,4],[1,7,4]])spawnU({id:'z'+t+i,name:'かけつけた守りの兵',sk:i?'tk':'tk0',side:'e',x,y,pila:0,shield:false,mhp:18,atk:8,def:4,mov:4,mode:'atk'},[[x,y+1],[x,y+2],[x?6:1,y]]);
 S.busy=false;render();}
function decorTU(g){const np=o=>o.traverse(q=>q.userData.noPick=1),ad=(o,x,y,z,r=0,s=1)=>{place(o,x,y,z,r,s);np(o);g.add(o);return o;};const kab=new Set();
 for(let y=0;y<H;y++)for(let x=0;x<W;x++){const c=MAP[y][x],p=wp(x,y);if(c==='Y')ad(ishi((x*3+y)%4),p.x,0,p.z,rr(-.1,.1),.82);if(c==='Q'&&y===0)ad(jouB(1,1.6),p.x,0,p.z);if(c==='Q'&&y>0)ad(jouB(1,.95),p.x,0,p.z+.2);}
 const z0=wp(0,0).z;ad(monB2(1.9),0,0,z0,Math.PI,.95);for(let i=0;i<6;i++)for(const s of [-1,1])ad(jouB(2,1.6),s*(W/2+1+i*2),0,z0);for(const x of [-4.4,-1.9,1.9,4.4])ad(touB(2.6,.95),x,0,z0-.1);
 for(let i=0;i<44;i++){const s=i%2?1:-1;ad(ishi(i%4),s*rr(W/2+.9,W/2+8),0,rr(-H/2+1.4,H/2-1.2),rr(-.4,.4),rr(.95,1.3));}ad(dokyo(),-W/2-2.6,0,-1.2,0,1.5);
 {const p=wp(3,9);for(const s of [-1,1])ad(touB(2.6,1.0),p.x+.5+s*1.75,0,p.z+.3);}for(const [x,y] of [[5,2],[6,6],[2,2]]){const p=wp(x,y);const t=torch();t.traverse(q=>q.userData.noPick=1);place(t,p.x+.42,.5,p.z-.42,0,1);g.add(t);const l=new THREE.PointLight('#ffa850',.7,3.4);l.position.set(p.x+.3,1.0,p.z-.3);g.add(l);}}""",
r""" tou:{id:'tou',pside:'ボエモンの隊',name:'塔の夜',era:'1098年6月3日',par:6,map:MAPTU,pre:B11,units:mkUnitsTU,decor:decorTU,onTurn:turnTU,night:true,nightK:.42,gcol:'#4a4c3c',capt:'I',captT:CAP11,needCapt:true,quiet:true,minR:.2,winH:'門が開いた',eauraT:'大将のはげまし',
  tn:{P:'通り',Y:'家',A:'城壁の上',Q:'城壁',G:'門（とじている）',I:'門のかんぬき'},tx:{I:'味方が1部隊、ここに入れば、門が開く',Y:'通れない'},top:{P:['#a89c80','#a2967a'],Y:['#8a7e66','#847860'],A:['#c8b890','#c2b28a'],Q:['#b8a880','#b2a27a'],G:['#8a6a44','#846440'],I:['#e8c878','#e2c272']},
  note:'<b>門のかんぬき</b>（黄色いマス）に、だれか1部隊が入れば、門が開く。左の道の見はりは<b>眠っている</b>。眠っている敵は、反撃してこない。ただし、<b>戦いの音</b>がすると、2マス以内の者が目をさます。右の道の見はりは起きていて、近づくと攻めてくる。6ターンめには夜が明けて、みんなが起きてしまう。',
  goal:['門のかんぬきに、1部隊が入る','ボエモン（金の輪）が退く'],
  fail:{unrest:{title:'もどれなくなった',msg:'門は開いたが、塔をのぼった兵のほとんどが、たおれてしまった。',hist:'塔をのぼったのは60人ほどだったという。町じゅうの兵が起きてくる前に、門を開かなければならなかった。',lines:[{bg:'tou',tag:['','二人姉妹の塔の下'],sp:'firuz',t:'……もっと静かに、もっと早く、行くべきだったのだ。'}]},senate:{title:'夜が明けた',msg:'門に着く前に、町じゅうの兵が目をさましてしまった。',hist:'もしこの夜に失敗していたら、十字軍は数日のうちに、町の兵とケルボガの大軍に、はさまれていた。',lines:[{bg:'tou',tag:['','二人姉妹の塔の下'],sp:'firuz',t:'夜が明けてしまった……。もう、おしまいだ。'}]}}}""",
"tou:'左の道の眠っている見はりの横を、戦わずに通りぬけよう。門の前の2人だけは、みんなでかこんで退ける。かんぬきのマスに入れば、敵がのこっていても終わる。'")
chapter("next:'つぎの章：塔の夜","{short:'第11章',sub:'第11章',name:'塔の夜',year:'1098年 5月〜6月3日',from:'map:hari',pre:CH11,battle:'tou',post:POST11,\n  did:'ボエモンは、フィールーズの手引きで夜の塔をのぼり、門を開いた。町に入った十字軍は、多くの町の人びとを殺した。',\n  learn:'8か月かけても落とせなかった町は、一人のうらぎりで落ちた。十字軍の人びとは、これを神の助けだと喜んだ。けれども、その朝、命をうばわれた人たちがいた。同じできごとが、だれの目で見るかによって、まったくちがうものになる。',\n  next:'つぎの章：かこまれた町（準備中）'}")
# ---- しくみ：眠っている見はり（源平合戦 第13章から移したもの）と、静かな終わり方 ----
rep("BT.units.add(u.obj);\n","BT.units.add(u.obj);if(u.mode==='sleep'){u.obj.userData.st.rotation.x=1.35;u.obj.userData.st.position.y=.1;}\n") if lib.s.count("BT.units.add(u.obj);\n")==1 else None
rep("const zoc=(u,x,y)=>U.some(o=>!o.gone&&o.side!==u.side","const zoc=(u,x,y)=>U.some(o=>!o.gone&&o.mode!=='sleep'&&o.side!==u.side")
rep("const LDR=a=>U.filter(u=>!u.gone&&u!==a","const LDR=a=>U.filter(u=>!u.gone&&u.mode!=='sleep'&&u!==a")
rep("const bd=(a.amb?3:0)+","const bd=(a.amb?3:0)+(d.mode==='sleep'?3:0)+")
rep("if(d.shield)l.push('楯のかげ 守+2');const td","if(d.mode==='sleep')l.push('眠っている 攻+3・反撃なし');if(d.shield)l.push('楯のかげ 守+2');const td")
rep("const tags=[];if(u.shield)tags.push('楯のかげ 守+2');","const tags=[];if(u.mode==='sleep')tags.push('眠っている。近くで戦いの音がすると、目をさます');if(u.shield)tags.push('楯のかげ 守+2');")
rep("back=(t==='atk'&&after>0)?calc(d,a,'atk'):0","back=(t==='atk'&&after>0&&d.mode!=='sleep')?calc(d,a,'atk'):0")
rep("if(!d.noatk){await lunge(d,a);await hit(a,calc(d,a,'atk'));}","if(!d.noatk&&d.mode!=='sleep'){await lunge(d,a);await hit(a,calc(d,a,'atk'));}")
rep("async function fight(a,d,t){\n","""/* 眠っている敵（mode:'sleep'）：動かず、反撃もしない。攻撃は+3。戦いの音がすると、2マス以内の者が目をさます */
function wakeU(u){if(u.mode!=='sleep')return;u.mode=u.m1||'atk';if(u.name.startsWith('眠っている'))u.name='目をさました見はり';if(u.obj){const s=u.obj.userData.st,r0=s.rotation.x;tween(.35,k=>{s.rotation.x=r0*(1-k);s.position.y=.1*(1-k);});}pop(u,'目をさました！','s');}
async function fight(a,d,t){await fightX(a,d,t);const w=U.filter(u=>!u.gone&&u.mode==='sleep'&&(u===d||md(u,d)<=2));if(w.length){w.forEach(wakeU);await wait(450);}}
async function fightX(a,d,t){
""")
rep("async function enemyAct(e){\n","async function enemyAct(e){\n if(e.mode==='sleep')return;\n")
rep(" bgmForce(why?'defeat':'victory');"," if(!why&&BD.quiet){bgmForce(null);bgmSet('off');}else bgmForce(why?'defeat':'victory');")
rep("await talk(BD.captT||ROUT);await Promise.all(","await talk(BD.captT||ROUT);if(!BD.quiet)await Promise.all(")
lib.save()
b=open('tests/bot.py').read();a="""CAPT={'2':"{c:'I',ids:['hero','c1','c2','tk1']}\""""
assert a in b
if "'11':" not in b: open('tests/bot.py','w').write(b.replace(a,a+""",'11':"{c:'I',ids:['fu','k1','k3','k2']}\""""))
