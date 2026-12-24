# 第16章「とらわれの公」（戦いなし。作業：助けを、どう求める？）
import sys;sys.path.insert(0,'chapters')
import lib;from lib import *
kn(""" bor:{c:'#5a7a9a',m:'#8a8e94',hl:'bare',hr:'#c89a5a',hs:'bowl',be:2,w:'bare',cp:'#8a3a2a',sk:'#ecc8a8',ju:1}                      /* ブールのボードゥアン */""")
nb("""gab:{c:'#4a3a6a',f:'#d8b860',hr:'#d8d4cc',be:2,sk:'#d8a880'}""")
scene(r"""/* とらわれの公。base=山あいの谷を行く列 gab=城壁の上のガブリエル kako=丘をうめる騎馬 yoru=夜の谷をぬける兵（作業） ede=エデッサのボードゥアン ou=追いつけない道 rou=城の一室 kane=身代金を集める mon=城の門の前 */
function scTora(){seed=1161;const g=new THREE.Group();const sD=sky('#5a9ad8','#f0e6c8','#a8a070'),sN=sky('#080e20','#26305a','#10121a'),sE=sky('#6a6a98','#f0b888','#7a6850');g.add(sD,sN,sE);const sun=dayL(g);const gd=new THREE.Group();flatGround(gd,'#a89a62');g.add(gd);const yama=new THREE.Group();for(let i=0;i<11;i++)yama.add(place(mountain(rr(7,11),rr(5,9),i%3===0,'#9a9070'),-36+i*7.2,-.2,rr(-44,-30)));g.add(yama);
 const P=PH(g,['base','gab','kako','yoru','ede','ou','rou','kane','mon']);const W=[],R=[],K=[];const p=(k,...a)=>{const q=put(P[k],...a);W.push(q);return q;};const rd=(k,sk,c,x,y,z,r,s,o={})=>{const q=rider(sk,c,o);place(q,x,y,z,r,s);q.userData.b=rnd()*6;q.userData.k=k;P[k].add(q);R.push(q);return q;};const hi=(k,x,z,s=.9)=>{const q=kagari(s);place(q,x,0,z);P[k].add(q);K.push(q.userData.f);};
 const tani=k=>{const q=P[k];for(const s of [-1,1]){hillAt(q,s*5.3,-7.5,4,3.2,'#a0946a',1.5);hillAt(q,s*8,-17,6,5.5,'#988c64',1.4);}for(let i=0;i<18;i++){const s=i%2?1:-1;q.add(place(i%3?mesh(new THREE.DodecahedronGeometry(rr(.2,.5)),M('#aea078')):zoki(rr(.8,1.3)),s*rr(1.7,2.6),i%3?.1:0,rr(-3.4,-.8)));}};
 tani('base');tani('kako');tani('yoru');
 rd('base','boh0','white',-.55,0,.35,Math.PI-.5,1.52,{deco:1,flag:'bo'});p('base','aro',.68,.55,HR+.4,1.48);rd('base','nkc','bay',.9,0,-1.7,Math.PI,1.36);rd('base','nk2c','dun',-.5,0,-2.6,Math.PI,1.36);for(let i=0;i<8;i++)p('base',['kis','ps','pb','ps'][i%4],-.6+(i%3)*.6,-4.2-Math.floor(i/3)*1.1,Math.PI,1.36);{const m=horse('grey');place(m,-1.5,0,-1.2,Math.PI-.2,1.3);P.base.add(m);for(let i=0;i<3;i++)sp(P.base,.16,i%2?'#8a8e94':'#7a5a3a',-1.5+(i-1)*.18,1.02,-1.2);}
 {const q=P.gab;bx(q,14,.14,5.4,'#b8a882',0,-.02,1.4);for(let i=0;i<7;i++)q.add(place(jouB(2,1.0),-6+i*2,0,-1.2));for(const x of [-3.1,3.1])q.add(place(touB(3.0,1.5),x,0,-1.3));const f=mesh(new THREE.PlaneGeometry(90,60).rotateX(-Math.PI/2),M('#a89a62'),0,-1.4,-32,false);q.add(f);for(let i=0;i<24;i++)q.add(place(tento('#e8dcc0',['#8a3a2a','#d8b860','#5a7a3a'][i%3]),rr(-11,11),-1.4,rr(-25,-11),0,.85));p('gab','gab',-.55,.5,HL-.5,1.5);p('gab','aro',.58,.5,HR+.5,1.48);p('gab','ps',1.45,-.35,.1);}
 for(let i=0;i<14;i++){const s=i%2?1:-1,j=i>>1;const kx=2.15+(j%3)*.75,kz=-5.2-j*.75;rd('kako','tk',HC[i%5],s*kx,3.2*Math.sqrt(Math.max(0,1-((kx-5.3)/4)**2-((kz+7.5)/6)**2))-.06,kz,s>0?HR+.2:HL-.2,1.3,{flag:i%5===2?'#8a3a2a':null});}for(let i=0;i<5;i++)rd('kako','tk',HC[i],-1.6+i*.8,0,-11-(i%2),Math.PI,1.3,{flag:i===2?'#8a3a2a':null});p('kako','boh0',-.55,.5,.25,1.62);p('kako','aro',.62,.5,-.25,1.48);for(const [k,x,z] of [['kis',-1.3,-.7],['ps',.1,-.9],['pb',1.35,-.7],['ps',-.6,-1.7],['kis',.8,-1.9]])p('kako',k,x,z,rr(-.4,.4),1.42);
 hi('yoru',-1.75,-3.2,.8);hi('yoru',1.9,-6.6,.8);P.yoru.add(stars(),moonM(-13,22,-70,2.0));p('yoru','tk0',-1.35,-3.8,HL-.4,1.36);p('yoru','tk0',2.1,-7.3,HR+.5,1.36);{const w=water(12,1.0,'#3a5a7a');w.position.set(0,.03,-5.2);P.yoru.add(w);}const hasi=p('yoru','pb',0,.9,0,1.44);p('yoru','boh0',-.85,1.25,-.5,1.62);
 {const q=P.ede;const m=mesh(new THREE.PlaneGeometry(30,40).rotateX(-Math.PI/2),M('#9a8468'),0,.012,-12,false);q.add(m);q.add(mesh(box(12,5,.3),M('#c8b490'),0,2.5,-4.4));for(let i=0;i<5;i++)bx(q,.7,1.5,.04,i%2?'#3a4a7a':'#8a3a2a',-3+i*1.5,2.4,-4.22);bx(q,2.0,.08,.8,'#7a5636',0,.72,-1.7);for(const x of [-.9,.9])bx(q,.08,.7,.6,'#5a3e26',x,.35,-1.7);cy(q,.05,.06,.18,'#d8b860',.5,.85,-1.7);p('ede','bau',-.6,.5,HL-.5,1.56);p('ede','pb',.62,.5,HR+.5,1.42);sp(q,.07,'#e8c06c',-.1,.79,-1.5,1.8,.5,.8);p('ede','kis',1.45,-.9,HR+.2);p('ede','kis',-1.45,-.9,HL-.2);glowL(q,0,2.0,.6,.5,8,'#ffd9a0');}
 for(const s of [-1,1])hillAt(P.ou,s*6.4,-11,4.6,3.6,'#a0946a',1.6);rd('ou','bau','black',0,0,.35,Math.PI+.4,1.5,{deco:1,flag:'#3a4a7a'});for(let i=0;i<6;i++)rd('ou',['nkc','nk2c','nkc'][i%3],HC[i%5],-1.4+(i%3)*1.4,0,-1.7-Math.floor(i/3)*1.6,Math.PI+.3,1.34);
 {const q=P.rou;const m=mesh(new THREE.PlaneGeometry(30,40).rotateX(-Math.PI/2),M('#7a7060'),0,.012,-12,false);q.add(m);q.add(mesh(box(14,5,.1),M('#6a6050'),0,2.4,-3.1,false));for(let y=0;y<8;y++)for(let i=0;i<10;i++)q.add(mesh(box(.96,.46,.3),M((i*3+y)%4?'#a09480':'#948874'),-4.6+i+(y%2?.4:0),.24+y*.5,-3.0,false));bx(q,.7,1.1,.06,'#7ab0dc',.3,2.45,-2.86);for(const x of [.12,.3,.48])bx(q,.05,1.1,.05,'#3a3a3e',x,2.45,-2.8);bx(q,1.5,.3,.7,'#6a4a30',-1.5,.18,-2.2);bx(q,1.44,.08,.64,'#c8b490',-1.5,.37,-2.2);bx(q,.7,.06,.7,'#7a5636',1.3,.6,-1.9);cy(q,.06,.08,.58,'#5a3e26',1.3,.3,-1.9);cy(q,.05,.06,.18,'#d8b860',1.2,.72,-1.85);sp(q,.08,'#c84a3a',1.42,.7,-1.95);const c=new THREE.Group();for(let i=0;i<7;i++){const t=mesh(new THREE.TorusGeometry(.05,.015,5,10),M('#5a5a60'),0,-.08*i,0);t.rotation.y=i%2?1.57:0;c.add(t);}place(c,-.45,1.5,-2.8,0,1.2);q.add(c);p('rou','boh0',-.6,.45,HL-.5,1.62);p('rou','dan',.62,.45,HR+.5,1.5);glowL(q,.5,2.4,.4,.55,8,'#fff0d0');}
 {const q=P.kane;const m=mesh(new THREE.PlaneGeometry(30,40).rotateX(-Math.PI/2),M('#a08c6c'),0,.012,-12,false);q.add(m);for(let i=0;i<4;i++)for(const s of [-1,1])q.add(place(ishi((i*2+(s>0))%4),s*3.0,0,-2.2-i*2.5,-s*Math.PI/2,2.1));q.add(place(dokyo(),0,0,-12,0,2.0));const c=new THREE.Group();bx(c,1.0,.45,.6,'#6a4628',0,.23,0);bx(c,1.04,.06,.64,'#c8a03a',0,.45,0);for(let i=0;i<16;i++)cy(c,.07,.07,.025,i%3?'#f0c84a':'#d8a83a',-.38+(i%6)*.15,.5+Math.floor(i/6)*.03,(i%3-1)*.14,rr(-.3,.3),0,rr(-.3,.3),8);place(c,0,0,-.55);q.add(c);p('kane','bor',-.7,.5,HL-.5,1.54);p('kane','bi',.7,.5,HR+.5,1.5);p('kane','aro',-1.0,-1.2,HL-.2,1.46);p('kane','arw',1.05,-1.2,HR+.2,1.42);p('kane','arw2',.2,-1.8,Math.PI,1.42);p('kane','h1',-.45,-2.1,Math.PI+.2,1.42);}
 {const q=P.mon;for(let i=0;i<6;i++)q.add(place(jouB(2,2.8),-5+i*2,0,-5.4));q.add(place(monB2(2.3),0,0,-5.2,0,1.0));for(const s of [-1,1])q.add(place(touB(4.8,1.5),s*2.6,0,-5.4));q.add(place(hata('#8a3a2a'),-1.6,0,-3.6,.1,2.0));p('mon','boh0',-.62,.5,HL-.5,1.62);p('mon','dan',.62,.5,HR+.5,1.5);q.add(place(horse('white',1),-1.45,0,-1.4,-2.6,1.42));p('mon','tk0',1.45,-1.0,HR+.2);p('mon','emr0',.9,-2.0,Math.PI-.2,1.48);}
 const MP=[[0,.9],[-.35,-1.6],[.35,-4.1],[.1,-8.6]];const api={reset(){hasi.position.set(0,0,.9);hasi.rotation.y=0;hasi.visible=true;},async hasiru(i,ok){if(!ok)return;const [x0,z0]=MP[i],[x,z]=MP[i+1];hasi.rotation.y=-Math.atan2(x-x0,-(z-z0));await tween(1.0,k=>{hasi.position.set(x0+(x-x0)*k,Math.abs(Math.sin(k*14))*.05,z0+(z-z0)*k);});hasi.position.y=0;if(i===2)await tween(.4,k=>{hasi.position.z=z-3*k;});}};api.reset();
 const cams={base:[0,1.0,-1.2,.3,1.2,6.7],gab:[0,1.0,-.8,.3,1.25,6.2],kako:[0,1.35,-1.8,.05,1.1,7.4],yoru:[0,1.05,-2.0,.05,1.9,7.6],ede:[0,1.0,-.8,-.25,1.1,6.2],ou:[0,1.15,-1.0,-.3,1.1,6.8],rou:[0,1.15,-.8,.2,1.0,6.4],kane:[0,1.0,-1.0,.25,1.3,6.6],mon:[0,1.4,-1.6,.2,.9,7.2]};return scRet({g,api,fog:['#e6dcc0',20,85],cams,on(v){const k=P[v]?v:'base';for(const q in P)vis(P[q],q===k);vis(gd,k!=='gab');vis(yama,!['ede','rou','kane'].includes(k));const n=k==='yoru'||k==='rou'||k==='ede',e=k==='kako'||k==='ou';vis(sN,n);vis(sE,e);vis(sD,!n&&!e);sun.intensity=k==='yoru'?.3:k==='rou'||k==='ede'?.42:e?.62:.8;sun.color.set(k==='yoru'?'#9ab0f0':n?'#ffe4bc':e?'#ffc8a0':'#fff2d6');const f=k==='yoru'?'#1a2238':n?'#8a7a60':e?'#dcb090':'#e6dcc0';this.fog=[f,n?12:20,n?46:85];if(scene.fog&&cur===this)scene.fog.color.set(f);if(k==='yoru')api.reset();},update(t){step(W.filter(w=>w!==hasi),t,1.5,.006);R.forEach(r=>{const k=r.userData.k;if(P[k].visible)gallop(r.userData.h,t*(k==='kako'?6:k==='ou'?8:2.4)+r.userData.b,k==='base'?.18:k==='kako'?.3:.7);});K.forEach((f,i)=>f.scale.y=1+.2*Math.sin(t*11+i));}});}""","tora:scTora")
mapv(R=""" R.mel=grp(route([[36.16,36.2],[36.95,37.5],[38.2,38.3]],red,.1),route([[38.3,38.45],[37.4,39.6],[36.98,40.5]],tea(),.1));R.mel.add(hring(38.3,38.35,'#ffd25a',.7),hring(36.95,40.59,'#ff7a5a',.7),hring(36.16,36.2,'#ff7a5a',.6));R.mel.children[1].userData.at=2;""",
labels="L('アンティオキア',36.2,35.55,'big',.2,'mel'),L('マラティヤ',39.3,38.1,'big',.2,'mel'),L('エデッサ',38.8,36.7,'',.2,'mel'),L('ネオカエサレア',37.0,41.2,'big',.2,'mel')",
cam="mel:cm(37.4,38.4,21,8)",pan="mel:[cm(37.2,37.2,16,7),cm(37.6,39.6,16,7)]",tex="mel:'aft'")
por(r""" gabriel:svgP(kao('#d8a880',24,31)+taka('#4a3a6a','#d8b860')+kamiS('#d8d4cc','bowl')+mayu(4,3,'#a8a49c')+me(76,1)+hana()+siwa+kuti(-1)+hige('#d8d4cc',3)),
 bourcq:svgP(kao('#ecc8a8',24,31)+kusS('#5a7a9a','#8a3a2a')+kamiS('#c89a5a','bowl')+mayu(2,3,'#9a7438')+me2('#5a7a8a',76,1.1)+hana()+kuti(0)+hige('#c89a5a',3))""",
"gabriel:'ガブリエル',bourcq:'ブールのボードゥアン'")
yomi("身代金:みのしろきん 谷:たに 金貨:きんか るす番:るすばん 総主教:そうしゅきょう 牢:ろう 司教:しきょう")
people(""" gabriel:{n:'ガブリエル',y:'Gabriel',k:'マラティヤの領主',t:'アルメニア人の領主。ダニシュメンド朝に攻められ、ボエモンに助けを求めた。町と、娘モルフィアとの結婚を約束したという。1101年ごろ、娘はブールのボードゥアンと結婚した。',ch:16,col:'#c86a4a'},
 bourcq:{n:'ブールのボードゥアン',y:'Baudouin de Bourcq',k:'エデッサの新しい伯',t:'ゴドフロワの弟ボードゥアンの、いとこにあたるとされる。同じ名前なので「ブールの」とつけてよぶ。エルサレム王になった先の伯から、エデッサを受けついだ。ボエモンの身代金集めの中心になった。',ch:16,col:'#e8c04a'}""")
chart(""" {h:900,nodes:{danis:[180,60],alexios:[60,230],kilij:[284,230],boemon:[180,420],gabriel:[60,590],baudou:[300,590],tancred:[70,780],bourcq:[270,780]},rels:[
  {a:'danis',b:'boemon',l:'とらえた人、とらわれた人',m:.5,ev:'jihanki16',t:'3年のあいだに、二人は手を組む相手になっていった。'},
  {a:'alexios',b:'danis',l:'金貨26万枚',m:.5,ev:'seri16',t:'皇帝は、ボエモンを自分にわたすなら、大金をはらうと申し出た。'},
  {a:'kilij',b:'danis',l:'半分よこせ',m:.5,ev:'seri16',t:'クルチ・アルスラーンが分け前を求めて、もとの争いがまた始まった。'},
  {a:'gabriel',b:'boemon',l:'助けをたのむ',m:.5,ev:'yobu16',t:'町と、娘との結婚を約束して、助けをもとめた。'},
  {a:'boemon',b:'baudou',l:'髪の知らせ',m:.5,ev:'kami16',t:'髪を受け取ったボードゥアンは、すぐに兵をひきいて追いかけた。'},
  {a:'boemon',b:'tancred',l:'るすをまかせる',m:.68,ev:'rusu16',t:'タンクレードは国をよく守ったが、身代金は出さなかったという。'},
  {a:'boemon',b:'bourcq',l:'身代金を集める',m:.68,ev:'kane16',t:'エデッサの伯は、力を持ちすぎたタンクレードより、ボエモンに帰ってきてほしかったともいわれる。'}]}""")
events(""" {id:'yobu16',ch:16,y:'1100年 夏',n:'ガブリエルのたのみ',img:'tora:gab',t:'アルメニア人の領主ガブリエルの町マラティヤが、ダニシュメンド朝に攻められた。助けをたのまれたボエモンは、国の北がわをひろげるよい機会と考え、わずか300騎ほどで出発した。'},
 {id:'tani16',ch:16,y:'1100年 8月',n:'山あいの待ちぶせ',img:'tora:kako',t:'ボエモンの隊は、先を調べる兵を出さず、よろいも荷物にしたまま進んでいたという。山あいでかこまれ、ほとんどの人が命を落とした。いっしょにいたアルメニア人の司教二人も、その中にいた。'},
 {id:'kami16',ch:16,y:'1100年 8月',n:'切った髪',img:'tora:yoru',t:'ボエモンは、かこまれる中で自分の髪を切り、しるしとして兵に持たせて、エデッサのボードゥアンに助けをもとめたと伝えられる。ボードゥアンは3日のあいだ追いかけたが、とりもどせなかった。'},
 {id:'jihanki16',ch:16,y:'1100年〜1103年',n:'とらわれの3年',img:'tora:rou',t:'ボエモンは、北のネオカエサレア（いまのニクサル）の城にとらえられた。このころヨーロッパから来た新しい十字軍の一部が、助けに行こうと東へ向かったが、クルチ・アルスラーンたちにやぶれた。'},
 {id:'rusu16',ch:16,y:'1101年〜1103年',n:'タンクレードのるす番',img:'ant',t:'エルサレムではゴドフロワが病気でなくなり、弟ボードゥアンが王になった。タンクレードはアンティオキアによばれ、ボエモンのかわりに国を守り、タルソスなどを帝国から取った。'},
 {id:'seri16',ch:16,y:'1102年ごろ',n:'ボエモンのねだん',img:'mal:dan',t:'アレクシオスは、ボエモンを自分にわたせば金貨26万枚をはらうと申し出た。クルチ・アルスラーンが、その半分を求めたので、話はまとまらなくなった。'},
 {id:'kane16',ch:16,y:'1103年',n:'集められた金貨',img:'tora:kane',t:'身代金は10万枚とも13万枚ともいわれる。エデッサの伯、アンティオキアの総主教、アルメニア人の領主コグ・ヴァシルたちが集めた。身分の高い人をとらえて、お金とひきかえに帰すことは、この時代、どの国でも行われていた。'},
 {id:'mon16',ch:16,y:'1103年',n:'帰ってきたボエモン',img:'tora:mon',t:'ボエモンとダニシュメンドの君主は、おたがいを助ける約束をして別れたという。昔からの敵ではなく、皇帝とスルタンという同じ相手を持つ者どうしだった。タンクレードは、ひろげた土地をボエモンにわたした。'}""")
story(r"""const CH16=[
 {bg:'ant',tag:['1100年 夏','アンティオキア'],sp:'boemon_j',t:'わたしは、アンティオキア公になった。だが、国を守る騎士は、数百人しかいない。となりの国が一つでも味方なら、どれほど助かるか。'},
 {bg:'tora:gab',tag:['1100年 夏','マラティヤの城壁の上'],pp:['gabriel'],ev:'yobu16',sp:'gabriel',t:'ダニシュメンドの軍が、麦をぜんぶ焼いてしまった……。アンティオキアのボエモン公に手紙を。助けてくれるなら、町も、娘との結婚も、約束しよう。'},
 {bg:'tora',tag:['1100年 8月','マラティヤの近くの谷'],sp:'armenia',nm:'アルメニアの司教',right:1,t:'公よ。山あいの道は、あぶのうございます。先を見に行く者を、出されたほうが……。'},
 {bg:'tora',sp:'boemon_j',t:'心配はいらぬ。町は、もう目の前だ。この暑さでは、よろいを着ていては、着く前にたおれてしまう。'},
 {bg:'tora:kako',bgm:'',ev:'tani16',t:'荷物のらばが、耳を立てた。右の丘に、騎馬の影。左の丘にも。うしろにも。……気づいたときには、谷は、もう、とじられていた。'},
 {bg:'tora:kako',sp:'boemon_j',t:'わたしが、いつも敵にしてきたことだ……。つかれて、油断した所を、まわりからたたく。それを、わたしが、やられるとは。'},
 {work:'tasuke16'},
 {bg:'tora:kako',bgm:'off',tag:['1100年 8月','マラティヤの近くの谷'],t:'ほとんどの兵が、谷から帰らなかった。ボエモンは、とらえられた。'},
 {bg:'tora:ede',tag:['1100年 8月','エデッサ'],ev:'kami16',sp:'baudou',t:'この髪は……。まちがいない、ボエモンだ。あの男が、わたしに助けをもとめるとはな。馬を出せ。いますぐだ！'},
 {bg:'tora:ou',tag:['3日後','北への山道'],sp:'baudou',t:'……ここまでだ。この先は、敵の土地。これ以上追えば、わたしの町までなくしてしまう。'},
 {bg:'map:mel',tag:['1100年 秋','小アジア'],t:'ボエモンがつれて行かれたのは、北の山の中の城、ネオカエサレア。アンティオキアは、500キロもかなたになった。'},
 {bg:'tora:rou',tag:['1100年 冬','ネオカエサレアの城'],ev:'jihanki16',sp:'danis',right:1,t:'よくねむれたかな、公よ。……おぬしの名は、このあたりの子どもでも知っておる。思ったより、おとなしいのだな。'},
 {bg:'tora:rou',sp:'boemon',t:'おとなしくしていれば、食事がうまくなると聞いたのでね。……この国の言葉を、教えてもらえないか。ひまなのだ。'},
 {bg:'ant',tag:['1101年 春','アンティオキア'],ev:'rusu16',sp:'tancred',t:'おじ上の国は、おれが守る。皇帝の軍が来ても、アレッポの軍が来ても、一歩も下がらない。タルソスだって、取りもどしてみせる。'},
 {bg:'kyuden',tag:['1102年ごろ','コンスタンティノープルの宮殿'],sp:'alexios',t:'ダニシュメンドの君主に伝えよ。ボエモンを、わたしにわたせば、金貨26万枚をはらう、と。……あの男を、二度とアンティオキアに帰してはならない。'},
 {bg:'mal:dan',tag:['1102年ごろ','小アジア'],ev:'seri16',sp:'kilij',t:'26万枚だと？ 半分はわたしのものだ。昔、いっしょに戦った仲ではないか。……いやなら、軍を出すまでだ。'},
 {bg:'tora:rou',tag:['1103年','ネオカエサレアの城'],sp:'danis',right:1,t:'こまったものだ。皇帝の金を受け取れば、スルタンと戦になる。おぬし、何かよい知恵はないか。'},
 {bg:'tora:rou',sp:'boemon',t:'わたしの値段を、半分にすればいい。そのかわり、金はぜんぶ、あなたのものだ。……皇帝もスルタンも、わたしたち二人の、じゃまをする相手だろう？'},
 {bg:'tora:kane',tag:['1103年','エデッサとアンティオキア'],pp:['bourcq'],ev:'kane16',sp:'bourcq',t:'ブールのボードゥアンだ。エデッサを受けついだ。……ボエモン公に、帰ってきてもらわねばならん。金貨でも、銀のさらでも、出せる物を出してくれ。'},
 {bg:'tora:kane',t:'総主教も、アルメニアの領主も、お金を出した。だが、るすを守るタンクレードからは、金貨の1枚も、とどかなかった。'},
 {bg:'tora:mon',tag:['1103年 夏','ネオカエサレアの城の門'],ev:'mon16',sp:'danis',right:1,t:'おぬしがいなくなると、夜の話し相手がへるのう。……約束だぞ。これからは、おたがいの敵を、助けぬことだ。'},
 {bg:'tora:mon',sp:'boemon',t:'約束しよう。……3年前、わたしは、あなたを、ただの敵だと思っていた。'},
 {bg:'dare:wak',tag:['1103年 夏','アンティオキア'],sp:'tancred',right:1,t:'……おかえりなさい、おじ上。国は、前より大きくなっています。'},
 {bg:'dare:wak',sp:'boemon_j',t:'見事なものだ。……身代金のことは、聞いた。何も言うな。おまえが国を守っていなければ、帰る所もなかったのだから。'},
 {bg:'dare:wak',t:'タンクレードは、だまって町の鍵をわたした。二人とも、それきり、その話はしなかった。'}
];""")
works(r"""/* 第16章の作業：助けを、どう求める？ */
WORKS.tasuke16=async function(){
 const W=$('#wk');W.classList.add('on');const D=(t)=>`<div class="wkday">かこまれた谷${t?'　'+t:''}</div>`,YA='<path d="M0 70 V34 L18 12 L36 44 L50 56 L64 44 L82 10 L100 36 V70z" fill="#8a8058"/>',KI=(x,y)=>`<g transform="translate(${x} ${y})"><path d="M-6 6 q6 -9 12 0z" fill="#5a3a22"/><circle cy="-3" r="3.2" fill="#2f7a70"/></g>`,H=(x,y,c,s=1)=>`<g transform="translate(${x} ${y}) scale(${s})"><path d="M-7 14 q0 -14 7 -14 q7 0 7 14z" fill="${c}"/><circle cy="-5" r="4.6" fill="#e8c09a"/></g>`;
 await wkAsk(D(),'助けを、どう求める？','矢はつきかけ、日がくれようとしている。いちばん近い味方は、エデッサのボードゥアン。歩いて何日もかかる。',[
  {k:'norosi',n:'大きなのろしを上げて、遠くの味方に知らせる',svg:NO2D(YA+KI(20,16)+KI(80,14)+'<path d="M50 56 q-8 -14 2 -24 q8 -10 -2 -26" stroke="#d8d4cc" stroke-width="8" fill="none" opacity=".9"/><path d="M44 60 q6 -14 12 0z" fill="#ff8a3a"/>')},
  {k:'zenin',n:'のこった全員で、いっぺんに走ってにげる',svg:NO2D(YA+KI(20,16)+KI(80,14)+KI(68,34)+H(36,50,'#b03028')+H(46,52,'#8a7a6a')+H(56,52,'#5a7a9a')+'<path d="M62 60 h22 M76 54 l8 6 l-8 6" stroke="#ffd25a" stroke-width="3" fill="none"/>')},
  {k:'ok',n:'一人だけを、こっそり行かせる。だれの使いかわかる物を持たせて',svg:NO2D('<path d="M0 0 h100 v70 h-100z" fill="#1c2444"/>'+YA+KI(20,16)+KI(80,14)+H(50,46,'#3a4a5a')+'<path d="M66 40 h22 v14 h-22z" fill="#e8dcc0" stroke="#8a6a3a" stroke-width="2"/><path d="M66 40 l11 8 l11 -8" stroke="#8a6a3a" stroke-width="2" fill="none"/>')}],
  {norosi:'山にかくれて、エデッサからは見えない。見えるのは、まわりをかこむ敵だけだ。新しい敵まで、よびよせてしまう。',zenin:'馬は、もうほとんどいない。速い弓の騎兵を相手に、ひらけた谷を走れば、一人ずつねらわれる。'});
 await wkOk(D(),'これだ！','手紙を書く紙も、印章もない。ボエモンは短剣をぬき、自分の金色の髪を、ひとふさ切った。「これを見せれば、ボードゥアンは、わたしだとわかる。……行け。ふりむくな」','夜の谷をぬける');
 show('tora','yoru');const A=SC.tora.api;A.reset();
 const PL=['見はりの火','谷川','さいごの尾根'];for(let i=0;i<3;i++){let ok=false;while(!ok){ok=await wkGauge(D(PL[i]),['見はりが、火のそばで、むこうを向いている。印が緑の所に来たら、走ろう。','水の音で、足音が消える所がある。','もう一つ、見はりの火。これをこえれば、エデッサへの道だ。'][i],2.2+i*.4,'いまだ！',[['タタタッ','ザブッ','タッ…'][i],'待て、見られる…']);await A.hasiru(i,ok);
   if(!ok){wkSet(`${D(PL[i])}<p class="ng">見はりが、こちらを向いた。岩のかげで、じっと待つ。もう一度。</p>`);await wait(900);}else await wait(300);}}
 wkSet(`${D()}<b class="t">谷をぬけた！</b><p>兵は、ひとふさの髪をにぎりしめて、暗い山道を、南へ走りつづけた。</p><button class="wkgo" data-v="1">つぎへ</button>`);await wkWait('button');W.classList.remove('on');
};""")
chapter("next:'つぎの章：とらわれの公","{short:'第16章',sub:'第16章',name:'とらわれの公',year:'1100年〜1103年',from:'map:ant',pre:CH16,battle:null,\n  did:'マラティヤを助けに行ったボエモンは、待ちぶせにあってとらえられた。3年後、身代金とひきかえに、アンティオキアへ帰った。',\n  learn:'皇帝は、同じキリスト教徒のボエモンを、敵からお金で買おうとした。イスラム教徒の君主どうしも、その分け前で争った。ボエモンは、自分をとらえた相手と手を組んだ。だれが味方で、だれが敵かは、宗教だけでは決まらなかったのである。',\n  next:'つぎの章：ハッラーン（準備中）'}")
lib.save()
