# 2026-12-28 第10〜14章の外の場面の作り込み。雨の陣の曲。dev で実行（当てるのは1回だけ）。場面の中身は chapters/b3/*.js
import re,os
p='src.html'
s=open(p,encoding='utf-8').read()
def R(a,b,n=1):
  global s
  assert s.count(a)==n,(s.count(a),a[:120])
  s=s.replace(a,b)
def J(n):return open(f'chapters/b3/{n}.js',encoding='utf-8').read().rstrip('\n')
# 冬の雨の陣：曲を続ける（km さん 12/28）
R("{bg:'ant:fuyu',tag:['1097年 12月','雨の陣'],ev:'ue',bgm:'off',","{bg:'ant:fuyu',tag:['1097年 12月','雨の陣'],ev:'ue',")
# 共通の部品：antMachi のすぐあとに置く
L=s.split('\n');i=[k for k,l in enumerate(L) if l.startswith('function antMachi(')][0]
while L[i]!=' return g;}':i+=1
L.insert(i+1,J('bui'));s='\n'.join(L)
# ant：川と町の丘、城壁の上は、共通の部品に置きかえ（見た目は同じ）
a=s.index("  const w=mizuK(80,5.3,0,.03,-8.55)");a=s.index("  const w=mizuK(80,5.3,0,.03,-8.55)",s.index('function scAnt()'));b=s.index(" dayN(g,sun);",a)
s=s[:a]+"  KW0.w=antKawa(mc,q);KW0.push(KW0.w);}\n"+s[b:]
a=s.index(" {const q=P.yagi;bx(q,14,.14,6.4");b=s.index("p('yagi','yag',-.5",a)
s=s[:a]+""" {const q=P.yagi;jouUe(q,{key:'yagi',c:['#b03028','#2f5a9a','#c8a03a','#a89a7a',null],n:46,nh:5,ha:['bo','#2f5a9a','#c8a03a']}).forEach(f=>UP.push(['yagi',f]));q.add(place(hata('se',0,1),-1.75,.72,-1.2,.1,1.25));q.add(komono('yagi',[['ya',-1.02,-.72,0,1],['isi',.98,-.78,0,1.05],['kame',-2.0,.1,0,1.05],['kame',-2.2,-.25,1,.85],['yari',2.05,-.55,0,.95],['tuna',.55,-.82,0,.9],['ya',1.85,.35,1,.9]]));"""+s[b:]
# 場面ごとの置きかえ。@名前@ は、もとの1行をそのまま使う（屋内の場面。光の段階で直す）
def F(fn,name,keep={}):
  global s
  a=s.index(f'function {fn}(){{');m=re.search(r'\n(?=/\* |function |const )',s[a+10:]);b=a+10+m.start();old=s[a:b];new=J(name)
  for k,h in keep.items():
    l=[x for x in old.split('\n') if x.startswith(h)];assert len(l)==1,(k,len(l));new=new.replace('@'+k+'@',l[0])
  assert '@' not in re.sub(r'[\w.]+@','',new) or True
  s=s[:a]+new+s[b:]
F('scMizube','mizube',{'BASE':' {const q=P.base;'})
for f in ['tou','kako','hasi','dare']:
  if not os.path.exists(f'chapters/b3/{f}.js'):continue
  F('sc'+f.capitalize(),f,{'kako':{'KYO':' {const q=P.kyo;'},'dare':{'KYO':' const kyo=q=>','ROU':' const rou=(','BASE':' {const q=P.base;','INORI':' {const q=P.inori;','TEGAMI':' {const q=P.tegami;'}}.get(f,{}))
open(p,'w',encoding='utf-8').write(s)
