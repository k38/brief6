# 2026-12-28 火の形（先が集まる）と、屋内・教会の光の作り込み。dev で実行（当てるのは1回だけ）。中身は chapters/b6/
import re
p='src.html'
s=open(p,encoding='utf-8').read()
def R(a,b,n=1):
  global s
  assert s.count(a)==n,(s.count(a),a[:120])
  s=s.replace(a,b)
def J(n):return open(f'chapters/b6/{n}.js',encoding='utf-8').read().rstrip('\n')
# 火
i=s.index('function honoG(t){');j=s.index('\n',i);s=s[:i]+J('hono').split('\n',1)[1]+s[j:]
s=s.replace('function honoG(t)','/* 炎：外の舌ほど根もとが広く、先はまん中へ集まる（しずくの形）。t=1 はろうそく・たいまつ */\nfunction honoG(t)',1)
i=s.index("/* ろば：馬を小さくして");s=s[:i]+J('bui')+'\n'+s[i:]
# 館・宮殿・ルームの宮殿・都の宿は、関数まるごと
KEEP={'kos':{'NIKU':' const br=new THREE.Group()','API':' const S={k:0};const api='}}
for f in ['yakata','kyuden','roum','kos']:
  fn='sc'+f.capitalize();a=s.index(f'function {fn}(){{');b=s.index('return scRet(',a);e=re.compile(r'\n(?=/\*|function |const |//|let )').search(s,b).start();old=s[a:e];new=J(f)
  for k,h in KEEP.get(f,{}).items():
    l=[x for x in old.split('\n') if x.startswith(h)];assert len(l)==1;new=new.replace('@'+k+'@',l[0])
  s=s[:a]+new+s[e:]
# 作業「肉を焼く」のあかり
R("glowL(P.niku,0,1.2,.4,1.3,6);","glowL(P.niku,0,1.1,.3,1.2,4.6);")
# 1つの変化だけの置きかえ
B={};k=None
for l in J('gyo').split('\n'):
  if l.startswith('//@@'):k=l[4:];B[k]=[];continue
  B[k].append(l)
def L(fn,head,name):
  global s
  a=s.index(f'function {fn}(){{');b=s.index('return scRet(',a);i=s.index('\n'+head,a);assert i<b,(fn,head);j=s.index('\n',i+1);s=s[:i+1]+'\n'.join(B[name])+s[j:]
L('scDare',' {const q=P.base;kyo(q);','dare_base');L('scDare',' {const q=P.inori;kyo(q);','dare_inori');L('scDare',' {const q=P.tegami;kyo(q);','dare_tegami')
L('scKako',' {const q=P.kyo;yuka','kako_kyo');L('scEru',' {const q=P.inori;const m=','eru_inori');L('scTora',' {const q=P.ede;','tora_ede');L('scTora',' {const q=P.rou;','tora_rou');L('scHar',' {const q=P.heya;','har_heya')
L('scNisi',' {const q=P.anna;','nisi_anna');L('scNisi'," hall('roma');",'nisi_roma');L('scNisi',' {const q=P.noa;','nisi_noa');L('scNisi',' {const q=P.kon;','nisi_kon');L('scFuta',' {const q=P.devol;','futa_devol')
# 使わなくなった、古い教会と広間を消す
for fn,h in [('scDare',' const kyo=q=>{'),('scDare',' const rou=(k,x,y,z'),('scNisi',' const hall=(k,c=')]:
  a=s.index(f'function {fn}(){{');i=s.index('\n'+h,a);j=s.index('\n',i+1);s=s[:i]+s[j:]
# 光：屋内の変化だけ、まわりを暗くする。外の変化へもどるときは、空の明かりをもどす
def LT(fn,d,modo=False):
  global s
  a=s.index(f'function {fn}(){{');b=s.index('return scRet(',a);t='if(scene.fog&&cur===this)scene.fog.color.set(f);';i=s.index(t,b)+len(t)
  s=s[:i]+("hemi.intensity=.64;hemi.color.set('#f0f8ff');" if modo else '')+f"nakaOn(this,g,sun,{d}[k]);"+s[i:]
s=s.replace("/* 色つきの面をじかに作る。","const nakaOn=(sc,g,sun,L)=>{if(!L)return;okunai(g,sun,L[0],L[1]||{});kiri(sc,L[2]||'#2a2018',L[3]||12,L[4]||36);};\n/* 色つきの面をじかに作る。",1)
LT('scDare',"{base:['kyo',{},'#3a3024',14,40],inori:['yo',{h:.3},'#1e1812'],tegami:['yo',{h:.3},'#1e1812']}",True)
# 司教アデマールの天幕（第10章の会議）
LT('scMizube',"{base:['yo',{h:.32,hc:'#c4b4a8'},'#1e1812']}")
R("t.scale.y=.76;q.add(t);p('base','boj',-.62,.55","t.scale.y=.76;q.add(t);tomosi(q,'mzb',[[-.62,.51,-.5,1.3,.18],[.72,.51,-.45,1.2,.14],[-1.9,1.08,-1.9,1.4,.2],[1.9,1.08,-1.9,1.4,.2]]);for(const s of [-1,1])q.add(place(shokudai(),s*1.9,0,-1.9,0,1));turi(q,'mzb',0,2.5,-1.6,.4,7,5);glowL(q,0,1.5,-.4,.55,4.4,'#ffc070');glowL(q,0,2.4,-2.2,.35,4.2,'#ffbc70');p('base','boj',-.62,.55")
LT('scKako',"{kyo:['yo',{h:.27},'#1a140e']}")
LT('scEru',"{inori:['kyo',{i:.26,h:.28},'#2a2218',13,40]}",False)
LT('scTora',"{ede:['hi',{},'#3a3024'],rou:['hi',{i:.24,h:.32,hc:'#b8bcc4',c:'#e8ece8'},'#26241e']}")
LT('scHar',"{heya:['hi',{},'#3a3024']}")
LT('scNisi',"{anna:['yo',{h:.3},'#1e1614'],roma:['kyo',{},'#3a3226',14,42],noa:['kyo',{},'#3a3226',14,42],kon:['kyo',{i:.42,h:.38},'#4a4030',14,42]}")
LT('scFuta',"{devol:['yo',{i:.3,h:.32},'#2a1a1e',12,36]}")
i=s.index('function scEru(){');j=s.index('\n',s.index('return scRet(',i));b=s[i:j]
assert b.count("this.fog=[f,n?12:22,n?40:85]")==1;b=b.replace("this.fog=[f,n?12:22,n?40:85]","{const h=g.children.find(o=>o.isHemisphereLight);h.intensity=E0[0];h.color.copy(E0[1]);}this.fog=[f,n?12:22,n?40:85]").replace("const sun=dayL(g)","const E0=[],sun=dayL(g);{const h=g.children.find(o=>o.isHemisphereLight);E0[0]=h.intensity;E0[1]=h.color.clone();}const e0_=0",1) if "const sun=dayL(g);" in b else b
s=s[:i]+b+s[j:]
open(p,'w',encoding='utf-8').write(s)
