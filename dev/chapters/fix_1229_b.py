# 12/29 00:53 ラリッサの門を細かい石積みに。台本と画面を1行ずつ見くらべて、合わない所を直す（kmさん）。当てるのは1回だけ
import os
D=os.path.dirname(os.path.abspath(__file__));P=os.path.join(D,'..','src.html');s=open(P,encoding='utf-8').read()
def R(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:110]);s=s.replace(a,b)
def F(fn,L):
    "関数 fn の中だけで置きかえる"
    global s
    i=s.index('function '+fn+'()');j=s.index('\nfunction ',i+5) if '\nfunction ' in s[i+5:] else len(s);t=s[i:j]
    for a,b in L:
        assert t.count(a)==1,(fn,t.count(a),a[:110]);t=t.replace(a,b)
    s=s[:i]+t+s[j:]
def B(old,new,head,n=1):
    "台本の行の場面を変える（head は、その行にしかない文の一部）"
    global s
    L=s.split('\n');h=[i for i,l in enumerate(L) if l.startswith(" {bg:'"+old+"'") and head in l]
    assert len(h)==n,(old,head,len(h))
    for i in h:L[i]=L[i].replace("bg:'"+old+"'","bg:'"+new+"'",1)
    s='\n'.join(L)
# 門
R("q.add(place(monB2(2.1),0,0,-9.6,0));for(const x of [-2.1,2.1])","q.add(place(monB2f(2.1),0,0,-9.6,0));for(const x of [-2.1,2.1])")
# アンティオキアの新しい場面
R("q.add(place(hata('se',0,1),0,4.2,-.9,0,2.2));place(q,6,yh(6,-34.5)-1.7","q.add(g.userData.siroS=place(hata('se',0,1),0,4.2,-.9,0,2.2),g.userData.siroB=new THREE.Group(),g.userData.siroT=new THREE.Group());for(const [k,c] of [['siroB','bo'],['siroT','se']])for(const x of [-1.6,1.4])g.userData[k].add(place(hata(c,0,1),x,.7,.9,.1,3.0));g.userData.siroT.visible=false;q.add(g.userData.siroT);g.userData.siroB.visible=false;place(q,6,yh(6,-34.5)-1.7")
R("function scVoid(){",open(os.path.join(D,'b9','an2.js'),encoding='utf-8').read()+"function scVoid(){")
R("ant:scAnt,","ant:scAnt,an2:scAn2,")
# 夕方の城壁の上（ヤギ・シヤン）
F('scAnt',[("on(v){const k=P[v]?v:'base';","on(v){const yu=v==='yagi2',k=yu?'yagi':P[v]?v:'base';"),("yagi:[0,1.0,-.8,.3,1.15,6.2],","yagi:[0,1.0,-.8,.3,1.15,6.2],yagi2:[0,1.0,-.8,-.3,1.15,6.2],"),
 ("const r=k==='fuyu'||k==='iti'","if(yu)g.userData.day=0;const r=k==='fuyu'||k==='iti'"),("const e=k==='otoko';","const e=k==='otoko'||yu;")])
# 広間
F('scNoko',[("PH(g,['base','tan','usa','ichi','ima','hama'])","PH(g,['base','tan','kou','rusu','kin','kara','usa','ichi','ima','hama'])"),
 ("{/* アンティオキアの広間（柱の間） */const q=P.tan;","/* アンティオキアの広間（柱の間） */const hiroma=n=>{const q=P[n];"),("k.K.push(['tan',t.userData.f])","k.K.push([n,t.userData.f])"),
 ("k.p('tan','tan',-.6,.45","return q;};{const q=hiroma('tan');k.p('tan','tan',-.6,.45"),
 ("k.p('hama','boh0',0,.1,0,1.62);","const hB=k.p('hama','boh0',0,.1,0,1.62);k.hB=hB;"),
 (" const cams={base:",""" {/* 公になったボエモン。騎士は、わずか */const q=hiroma('kou');k.p('kou','boj',.25,.35,HL-1.0,1.62);k.p('kou','kis',-1.35,-.5,HL-.3,1.42);k.p('kou','ps',1.45,-.7,HR+.3,1.42);q.add(place(hata('bo'),1.3,0,-2.4,.1,1.9),komono('kou',[['tate',-1.75,-1.9,.3,1],['yari',1.9,-1.6,0,1]]));}
 {/* るすを守るタンクレード。玉座はあいている */const q=hiroma('rusu');k.p('rusu','tanj',.3,.4,HL-.7,1.5);k.p('rusu','kis',1.4,-.6,HR+.3,1.42);k.p('rusu','aro',-1.3,-.2,HL-.5,1.46);q.add(place(hata('bo'),1.3,0,-2.4,.1,1.9),komono('rusu',[['tate',-1.85,-1.8,.3,1],['ya',1.85,-1.4,0,1]]));}
 {/* 負けたあと。金の箱は、からっぽ */const q=hiroma('kin');k.p('kin','boh0',-.55,.45,HL-.5,1.62);k.p('kin','tanj',.6,.4,HR+.5,1.5);q.add(komono('kin',[['kara',1.65,-.7,.5,1.1],['kara',1.35,-1.3,-.4,1.0],['tate',-1.8,-1.2,.4,1]]));}
 {/* だれもいない広間 */const q=hiroma('kara');q.add(place(hata('bo'),1.3,0,-2.4,.1,1.9));{const c=mesh(cone(.13,.24,9),M('#a8b0b8'),-.55,.74,-2.2);q.add(c);cy(q,.135,.135,.05,'#c8a23a',-.55,.625,-2.2,0,0,0,12);}for(const s of [-1,1]){const f=fire(.1);cy(q,.03,.03,.3,'#ece2cc',-.55+s*.8,.29,-1.9,0,0,0,8);f.position.set(-.55+s*.8,.45,-1.9);q.add(f);k.K.push(['kara',f]);}glowL(q,-.55,1.0,-1.6,.8,3,'#ffc078');}
 const cams={kou:[0,1.0,-.9,-.2,1.1,6.3],rusu:[0,1.0,-.9,.25,1.1,6.3],kin:[0,1.0,-.9,-.25,1.1,6.2],kara:[-.2,1.0,-1.4,.15,1.0,6.0],hama2:[0,1.0,-1.8,-.2,1.0,6.8],base:"""),
 ("on(v){const m=P[v]?v:'base';","on(v){const m=v==='hama2'?'hama':P[v]?v:'base',hr=['tan','kou','rusu','kin','kara'].includes(m),ku=m==='kin'||m==='kara';vis(k.hB,v!=='hama2');"),
 ("hikari(g,sun,e?'e':m==='tan'?'c':'d',","hikari(g,sun,e?'e':hr?'c':'d',"),(":m==='tan'?{i:.6,c:'#ffeccc'}:{});",":hr?{i:ku?.3:.6,h:ku?.42:.66,c:ku?'#ffc8a0':'#ffeccc'}:{});")])
# 塔の夜の前の会議・教会
F('scDare',[("PH(g,['base','inori',","PH(g,['base','zen','inori',"),(" {/* 司教のひつぎ。"," {/* 司教がいたころの、夜の会議 */const q=P.zen;kyokaiBz(q,'d1');p('zen','bi',0,-.75,Math.PI,1.52);p('zen','boj',-.72,.5,HL-.4,1.62);p('zen','ray',.8,.45,HR+.4,1.5);p('zen','god',-1.35,-.6,HL-.9,1.5);p('zen','fla0',1.4,-.55,HR+.9,1.5);p('zen','nor0',-.75,-1.9,Math.PI+.2,1.5);p('zen','gr',.8,-1.95,Math.PI-.2,1.46);tomosi(q,'dz',[[-1.75,.02,-.1,1.3,.3],[1.8,.02,.0,1.3,.3],[-.4,.02,-1.7,1.2,.24],[.42,.02,-1.7,1.2,.24]]);glowL(q,0,1.4,-.2,1.25,5,'#ffb860');}\n {/* 司教のひつぎ。"),
 ("const cams={base:[0,1.1,-1.2,.05,1.4,6.6],","const cams={base:[0,1.1,-1.2,.05,1.4,6.6],zen:[0,1.05,-1.1,-.2,1.4,6.5],"),("const n=k==='inori'||","const n=k==='zen'||k==='inori'||"),("vis(sN,k==='inori'||","vis(sN,k==='zen'||k==='inori'||"),("inori:['yo',{h:.3},'#1e1812'],","zen:['yo',{h:.3},'#1e1812'],inori:['yo',{h:.3},'#1e1812'],")])
# とじこめられた谷のあと
F('scTora',[("'kako','yoru',","'kako','ato','yoru',"),("tani('yoru',","tani('ato','#8f8258','#877c58','#988c60',1241,'#ab9868');tani('yoru',"),
 (" {/* 夜の谷："," {/* 戦いのあとの谷。のこったのは、旗と楯と、らば1頭。なくなった人は描かない */const q=P.ato;const h=hata('bo',0,1);place(h,1.25,.05,-.05,.25,1.9);h.rotation.z=1.56;neruH(h);q.add(h);q.add(komono('toraato',[['tate',-1.25,-.35,.5,1.05],['tate',.95,-1.3,-.4,1.0],['yari',1.55,-.55,0,1.05],['ya',-.7,-1.7,0,1],['kura',.65,.35,.7,1.05],['hako',-1.5,-1.9,.4,1.1],['fukuro',1.15,-2.2,.2,1.05]]));for(const [x,z,r,b] of [[.25,.75,1.3,.4],[-.85,-.75,1.2,2],[1.0,-.65,-1.3,1]]){const c=mesh(cone(.13,.24,9),M('#a8b0b8'),x,.09,z);c.rotation.set(r>0?1.75:-1.75,b,0);q.add(c);}q.add(baked('yatora',()=>{const f=new THREE.Group(),r=RN(1247);for(let i=0;i<34;i++){const x=(r()*2-1)*1.9,z=1-r()*5,a=(r()-.5)*.6;segM(f,[x,0,z],[x+a*.2,.3,z-.14],.01,.01,'#c8b07a');bx(f,.03,.07,.01,'#e4dccb',x+a*.2,.32,z-.15);}return f;}));{const m=robaM(horse('grey'));place(m,1.35,0,-3.4,1.1,1.25);q.add(m);}UP.push(['ato',kemuri(q,0,.2,-13,{s:2.4,h:1.6,a:.4,c:'#ceb68c',n:7,v:.1,dx:1})]);{const L=[],r=RN(1249);for(let i=0;i<14;i++)L.push([-.9+(i%4)*.6+(r()-.5)*.2,-12-Math.floor(i/4)*1.2,.1,1]);q.add(gun('toraC',L,'t',.95));}}\n {/* 夜の谷："),
 ("kako:[0,1.35,-1.8,.05,1.1,7.4],","kako:[0,1.35,-1.8,.05,1.1,7.4],ato:[0,1.0,-1.6,-.3,1.3,7.0],"),("e=k==='kako'||k==='ou'","e=k==='kako'||k==='ato'||k==='ou'")])
# 病気の陣（1108年）
F('scFuta',[("'tou','jin','fumi',","'tou','jin','yamai','fumi',"),(" {/* 夜の天幕と手紙 */"," {/* 夏の終わり、病気の陣 */const q=P.yamai;ji('yamai','#98905f',{sd:1663,tc:'#9a8458',nr:4});for(const [x,z,c] of [[-2.4,-3.0,'#8a7a5a'],[2.4,-3.2,'#b03028'],[.1,-5.2,'#7a4048']])q.add(place(tento('#c4b898',c,'b'),x,0,z,-x*.1,1.6));q.add(tenumi('futaq',30,r=>{const z=-8-r()*13;return[(r()*2-1)*(3+(-z-6)*.6),z];},['#8a7a5a','#b03028','#7a4048',null]));for(const [x,z,r,c,h] of [[-1.25,-.55,.5,'#7a6248',0],[1.2,-.6,-.45,'#5e6470',1],[-.55,-1.75,1.2,'#6e5a48',1],[.75,-1.95,-1.0,'#7a5a4a',0],[-1.9,-2.0,.2,'#5a6250',0]]){const b=new THREE.Group();for(let i=0;i<9;i++)bx(b,.06,.014,1.25,i%2?'#c8ae62':'#b89c50',-.24+i*.06,.008,0);sp(b,.19,c,0,.07,.1,1,.42,2.3);sp(b,.1,c,0,.07,.5,1.2,.6,1);sp(b,.1,'#d2a884',0,.13,-.46,.95,.9,1);sp(b,.103,h?'#5a3e28':'#3a2a1e',0,.145,-.5,1,.9,.9);bx(b,.3,.05,.2,'#d8ccb0',0,.035,-.48);place(b,x,0,z,r,1.2);q.add(b);}p('yamai','boh0',-.35,.7,.2,1.62);p('yamai','gr',.6,-.75,HR+.4,1.46);p('yamai','h2',1.75,-1.3,HR+.3,1.42);p('yamai','guyb',-1.9,-.2,HL-.2,1.5);q.add(komono('futaq',[['oke',.25,-.45,0,1],['oke',-.75,-.3,0,1],['kame',1.85,.1,0,1.05],['wara',.0,-2.7,0,1.5]]));}\n {/* 夜の天幕と手紙 */"),
 ("jin:[0,1.0,-1.0,-.25,1.1,6.3],","jin:[0,1.0,-1.0,-.25,1.1,6.3],yamai:[0,1.0,-1.0,.25,1.15,6.4],")])
# 誓いをことわるレーモン
F('scKyuden',[("'isu','chika','oku']","'isu','chika','ray','oku']"),(" p('oku','alx0',"," p('ray','alx0',-.62,.5,HL-.45,1.5);p('ray','ray',.55,.5,HR+.45,1.5);p('ray','boj',1.35,-.7,HR+.6,1.62);p('ray','gr',-1.35,-.6,HL-.5,1.46);p('ray','god',.35,-1.9,Math.PI-.1,1.48);p('ray','d2',-.75,-2.1,Math.PI+.2);\n p('oku','alx0',"),("const cams={oku:[0,.9,-.5,.3,.85,5.6],","const cams={oku:[0,.9,-.5,.3,.85,5.6],ray:[0,.9,-.5,-.3,.9,5.6],")])
# 記録を書く兵
F('scDori',[("'ato','yoru','oka']","'ato','yoru','kaku','oka']"),(" {/* 去っていくスルタン。"," {/* 夜の天幕の前で、記録を書く兵 */const q=P.kaku;jiG(q,'#525a40',{sd:1147,n:150,cs:KSY,tc:'#5e5640'});q.add(place(tento('#e0d4b8','#b03028'),-.5,0,-3.4,0,2.1));q.add(tenumi('dorQ',26,r=>{const z=-7-r()*11;return[(r()*2-1)*(3+(-z-6)*.8),z];},['#5a3a3a','#3a4a5e',null]));k.p('kaku','pb',-.1,-.55,Math.PI,1.5);k.p('kaku','ps',1.5,-1.3,HR+.4,1.42);{const t=new THREE.Group();for(let i=0;i<5;i++)bx(t,1.15,.05,.13,['#7a5636','#6c4a2e','#866040'][i%3],0,.5,-.26+i*.133);for(const x of [-.5,.5])for(const z of [-.24,.24])bx(t,.06,.5,.06,'#5a3e28',x,.25,z);bx(t,.46,.012,.34,'#ece0c0',-.02,.532,0);for(let i=0;i<7;i++)bx(t,.34-(i%3)*.05,.002,.008,'#5a4a3a',-.04+(i%3)*.02,.5395,-.13+i*.04);cy(t,.035,.045,.06,'#3a4a58',.32,.55,-.1,0,0,0,9);for(let i=0;i<3;i++)cy(t,.024,.024,.3,'#e4d8b8',-.42,.552,-.1+i*.055,0,.2,Math.PI/2,8);place(t,-.1,0,.05,0,1.1);q.add(t);}{cy(q,.03,.034,.14,'#ece2cc',-.42,.63,-.12,0,0,0,8);const f=fire(.1);f.position.set(-.42,.71,-.12);q.add(f);k.K.push(['kaku',f]);}glowL(q,-.2,1.1,.5,1.1,3.6,'#ffc070');k.hi('kaku',1.6,-.3,.75);glowL(q,1.3,1.2,.2,.8,5);for(const [x,z] of [[-3.4,-8],[2.6,-9],[5.4,-12]])k.f1('kaku',x,.08,z,.5);q.add(stars(),moonM(-13,22,-70,2.4));q.add(komono('doriq',[['tate',-1.7,-.6,.5,1.0],['yari',-2.0,-1.2,0,1.05],['maki',2.05,-.9,.5,1.05]]));}\n {/* 去っていくスルタン。"),
 ("yoru:[0,.95,-.7,.3,1.05,5.9],","yoru:[0,.95,-.7,.3,1.05,5.9],kaku:[0,.95,-.5,.25,1.0,5.6],"),("const n=m==='yoru',e=","const n=m==='yoru'||m==='kaku',e=")])
# タルソス：タンクレードの旗があがった日と、つぎの町
F('scNatu',[("'ike','tar','yoru'","'ike','tar','tar0','mami','yoru'"),(" {/* 城壁の外の夜 */",""" {/* 先に着いたタンクレードを、町の人がむかえる */const q=P.tar0,G='#a79c62';jiG(q,G,{sd:1123,z1:-5.2,cs:CK,tc:'#b6a470',gap:(x,z)=>Math.abs(x-2+(z+5)*-.12)<.6&&z<-1});shiro('tar0',-6.4);tutimiti(q,1.7,3.4,-5.8,1.4,'#bca878',{gc:G,W1:1.2,sd:1125,wr:.26,cs:CK});for(const x of [2.75,-1.6])q.add(place(hata('#2a7a4a',0,1),x,2.2,-6.5,.05,1.4));k.p('tar0','tanj',-.35,.6,HL-.6,1.5);k.p('tar0','arw',.75,.45,HR+.6,1.45);k.p('tar0','aro',1.5,-.3,HR+.5,1.48);k.p('tar0','kod',.35,-.2,HR+1.0,1.0);k.p('tar0','ar1',1.0,-1.5,HR+.5);k.p('tar0','w2',1.9,-1.9,HR+.4);for(let i=0;i<5;i++)k.p('tar0',['ps','kis','pb'][i%3],-1.4-(i%3)*.7,-1.0-Math.floor(i/3)*.9,HL-.3,1.42);q.add(place(hata('#2a7a4a'),-1.75,0,-.4,.1,1.9));q.add(komono('tar0',[['ringo',1.15,.75,0,1.1],['kago',.25,.95,0,1.05],['kame',2.15,.15,0,1.1]]));for(const [x,z,s] of [[-4.2,-4.4,2.2],[5.0,-4.2,2.2]])q.add(place(oliv(0),x,0,z,x,s));}
 {/* つぎの町の前。味方どうしが、向かい合う */const q=P.mami,G='#9c9a60';jiG(q,G,{sd:1171,z1:-5.2,cs:CK,tc:'#b6a470'});shiro('mami',-6.4);for(const [x,c,s] of [[-1.6,'#2a7a4a',1],[1.7,'#5a7a9a',-1]])q.add(place(hata(c),x*1.05,0,-1.2,.1,1.9));k.p('mami','tanj',-.75,.45,HL+.05,1.5);k.p('mami','bau',.8,.45,HR-.05,1.58);for(let i=0;i<6;i++){k.p('mami',['ps','kis','pb'][i%3],-1.35-(i%2)*.7,-.5-Math.floor(i/2)*1.0,HL,1.42);k.p('mami',['kis','ps','ps'][i%3],1.35+(i%2)*.7,-.5-Math.floor(i/2)*1.0,HR,1.42);}{const L=[],r=RN(1173);for(let i=0;i<24;i++){const s=i%2?1:-1;L.push([s*(1.6+r()*3),-3.4-r()*1.8,s>0?HR:HL,i%5===0?1:0]);}q.add(gun('natM',L,'f',.96));}q.add(komono('mami',[['tate',.1,-1.2,.4,1],['yari',-.25,-1.9,0,1]]));for(const [x,z,s] of [[-4.6,-4.4,2.2],[5.0,-4.2,2.2]])q.add(place(oliv(1),x,0,z,x,s));}
 {/* 城壁の外の夜 */"""),("tar:[-.2,1.15,-1.8,.3,1.05,6.8],","tar:[-.2,1.15,-1.8,.3,1.05,6.8],tar0:[.1,1.45,-2.0,-.3,.8,7.8],mami:[0,1.1,-1.6,.2,1.05,6.7],"),("d=m==='base'||m==='usi'||m==='tar'","d=m==='base'||m==='usi'||m==='tar'||m==='tar0'||m==='mami'")])
# 総攻撃：旗があがる前と、あと
F('scMizu',[("for(let i=0;i<4;i++)q.add(place(hata('bz',0,1),[-3.0,-1.35,.6,2.65][i],2.1,-6.65,.1,1.3));for(const x of [-2.0,.1,2.0])put(q,x?'by':'by2',x,-6.6,Math.PI,1.1,2.12);{const L=[];for(let i=0;i<7;i++)L.push([-5+i*1.7,-6.7,Math.PI,0,2.12]);q.add(gun('mizuB',L,'b',.86));}",
 "const FB=q.userData.FB=new THREE.Group(),FS=q.userData.FS=new THREE.Group();q.add(FB,FS);for(let i=0;i<4;i++)FB.add(place(hata('bz',0,1),[-3.0,-1.35,.6,2.65][i],2.1,-6.65,.1,1.3));for(const x of [-2.0,.1,2.0])put(FB,x?'by':'by2',x,-6.6,Math.PI,1.1,2.12);{const L=[];for(let i=0;i<7;i++)L.push([-5+i*1.7,-6.7,Math.PI,0,2.12]);FB.add(gun('mizuB',L,'b',.86));FS.add(gun('mizuT',L,'t',.86));}for(const x of [-3.0,.6])FS.add(place(hata('se',0,1),x,2.1,-6.65,.1,1.3));"),
 ("hata:[-.1,1.5,-2.6,-.2,1.2,7.6]}","hata:[-.1,1.5,-2.6,-.2,1.2,7.6],sou:[-.1,1.5,-2.8,.2,1.1,7.9]}"),("on(v){const m=P[v]?v:'base';","on(v){const m=v==='sou'?'hata':P[v]?v:'base';vis(P.hata.userData.FB,v!=='sou');vis(P.hata.userData.FS,v==='sou');")])
# 橋の門：開く前
F('scHasi',[("const NA=[];{/* 橋の門の内がわ","const NA=[],DR=[];{/* 橋の門の内がわ"),("d.rotation.y=Math.PI/2+s*.12;q.add(d);","d.rotation.y=Math.PI/2+s*.12;q.add(d);DR.push([d,s]);"),
 ("const cams={base:[0,1.05,-1.4,.3,1.4,6.5],","const cams={base:[0,1.05,-1.4,.3,1.4,6.5],toji:[0,1.05,-1.4,-.2,1.3,6.4],"),("on(v){const k=P[v]?v:'base';","on(v){const k=P[v]?v:'base',tj=v==='toji';DR.forEach(([d,s])=>{d.position.set(s*(tj?.655:1.62),0,tj?-5.35:-5.0);d.rotation.y=tj?0:Math.PI/2+s*.12;});NA.forEach(u=>vis(u,!tj));")])
# 台本の場面をさしかえる
B('cp','an2:ikusa','先に着いたゴドフロワは');B('kyuden:chika','kyuden:ray','ほかの主人を持つ気はない')
B('mizu:hata','mizu:sou','総攻撃の朝');B('dori:ato','dori:kaku','日記のような記録')
B('natu:tar','natu:tar0','先に着いたのは、タンクレード');B('natu:tar','natu:mami','門さえ開けてくれていたら');B('natu:tar','natu:mami','味方どうしで戦ってしまう')
B('ant:yagi','ant:yagi2','リドワーンの旗では');B('ant','ant:tori','外から来る援軍は');B('ant','ant:tori','中から開けてもらうしかない')
B('tou:mitu','an2:yakou','夕方、軍は南へ出発した');B('ant','an2:yuu','町は、十字軍のものになった')
B('mizube','dare:zen','待っていれば、みな飢えて');B('mizube','dare:zen','のこった馬は、200頭ほど')
B('hasi','hasi:toji','3日のあいだ、みなで断食し');B('hasi','hasi:toji','隊は6つ。')
B('ant','an2:nirami','山の上には、赤い旗');B('ant','an2:natu','敵は去った。だが、真夏の道');B('ant','an2:aka','レーモンの兵を追い出した')
B('ant','noko:kou','そのころ、北のアンティオキアでは');B('ant','noko:kou','わたしは、アンティオキア公になった')
B('tora:kako','tora:ato','ほとんどの兵が、谷から帰らなかった');B('ant','noko:rusu','おじ上の国は、おれが守る');B('ant','noko:kin','東にはアレッポ、西には皇帝')
B('futa:jin','futa:yamai','おなかの病気が、陣に広まった');B('noko:hama','noko:hama2','1111年3月、ボエモンは');B('noko:tan','noko:kara','そのタンクレードも')
open(P,'w',encoding='utf-8').write(s)
