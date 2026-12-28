# 2026-12-28 第15〜19章の外の場面の作り込み。机の高さ。dev で実行（当てるのは1回だけ）。場面の中身は chapters/b4/*.js
import re,os
p='src.html'
s=open(p,encoding='utf-8').read()
def R(a,b,n=1):
  global s
  assert s.count(a)==n,(s.count(a),a[:120])
  s=s.replace(a,b)
def J(n):return open(f'chapters/b4/{n}.js',encoding='utf-8').read().rstrip('\n')
# 机：人の胸まであったのを、腰の少し下の高さに（km さん 12/28）
R("place(t,.03,0,-.25,0,1.15);P.takara.add(t);","place(t,.03,0,-.25,0,1.15);t.scale.y=.86;P.takara.add(t);")
R("tb.position.set(0,0,-2.9);g.add(tb);const F=[]","tb.position.set(0,0,-2.9);tb.scale.y=.82;g.add(tb);const F=[]")
R("place(t,0,0,-.15,0,1.15);P.otori.add(t);","place(t,0,0,-.15,0,1.15);t.scale.y=.78;P.otori.add(t);")
R("place(tb,0,0,-.1,0,1.2);P.manto.add(tb);","place(tb,0,0,-.1,0,1.2);tb.scale.y=.8;P.manto.add(tb);")
R("place(t,0,0,-.55,0,1.15);P[k].add(t);return t;}","place(t,0,0,-.55,0,1.15);t.scale.y=.8;P[k].add(t);return t;}")
R("place(t,0,0,-.3,0,1.15);q.add(t);p('base','boj',-.62,.55","place(t,0,0,-.3,0,1.15);t.scale.y=.76;q.add(t);p('base','boj',-.62,.55")
# 教会の机（手紙）
R("bx(q,1.5,.07,.7,'#8a6240',0,.72,-.1);for(const x of [-.65,.65])for(const z of [-.35,.15])bx(q,.07,.7,.07,'#6a4a30',x,.36,z);bx(q,.5,.012,.36,'#f4ecd0',-.05,.765,-.08);rou('tegami',.5,.76,-.2,.2);","bx(q,1.5,.07,.7,'#8a6240',0,.51,-.1);for(const x of [-.65,.65])for(const z of [-.35,.15])bx(q,.07,.49,.07,'#6a4a30',x,.255,z);bx(q,.5,.012,.36,'#f4ecd0',-.05,.555,-.08);rou('tegami',.5,.55,-.2,.2);")
R("place(h,.16,.77,-.08);q.add(h);}p('tegami'","place(h,.16,.56,-.08);q.add(h);}p('tegami'")
# エデッサの部屋と、アンナの机
R("bx(q,2.0,.08,.8,'#7a5636',0,.72,-1.7);for(const x of [-.9,.9])bx(q,.08,.7,.6,'#5a3e26',x,.35,-1.7);cy(q,.05,.06,.18,'#d8b860',.5,.85,-1.7);","bx(q,2.0,.08,.8,'#7a5636',0,.5,-1.7);for(const x of [-.9,.9])bx(q,.08,.48,.6,'#5a3e26',x,.24,-1.7);cy(q,.05,.06,.18,'#d8b860',.5,.63,-1.7);")
R("sp(q,.07,'#e8c06c',-.1,.79,-1.5,1.8,.5,.8);","sp(q,.07,'#e8c06c',-.1,.57,-1.5,1.8,.5,.8);")
R("bx(q,1.6,.08,.7,'#7a5636',0,.72,-1.5);for(const x of [-.7,.7])bx(q,.08,.7,.55,'#5a3e26',x,.35,-1.5);bx(q,.5,.012,.36,'#f4ecd0',-.2,.77,-1.5);for(let i=0;i<7;i++)cy(q,.06,.06,.025,'#f0c84a',.35+(i%3)*.12,.78+","bx(q,1.6,.08,.7,'#7a5636',0,.5,-1.5);for(const x of [-.7,.7])bx(q,.08,.48,.55,'#5a3e26',x,.24,-1.5);bx(q,.5,.012,.36,'#f4ecd0',-.2,.55,-1.5);for(let i=0;i<7;i++)cy(q,.06,.06,.025,'#f0c84a',.35+(i%3)*.12,.56+")
R("bx(q,1.7,.07,.75,'#8a6240',0,.72,-.05);for(const x of [-.75,.75])bx(q,.08,.7,.6,'#6a4a30',x,.35,-.05);bx(q,.55,.012,.4,'#f4ecd0',-.05,.765,-.05);","bx(q,1.7,.07,.75,'#8a6240',0,.51,-.05);for(const x of [-.75,.75])bx(q,.08,.49,.6,'#6a4a30',x,.245,-.05);bx(q,.55,.012,.4,'#f4ecd0',-.05,.555,-.05);")
R("[i],.55,.79+i*.07,-.1);rou('anna',-.6,.76,-.15,.24);","[i],.55,.58+i*.07,-.1);rou('anna',-.6,.55,-.15,.24);")
R("place(h,.14,.77,-.05);q.add(h);}p('anna'","place(h,.14,.56,-.05);q.add(h);}p('anna'")
# 場所の部品：yamajiro のあとに置く
i=s.index("/* ろば：馬を小さくして");s=s[:i]+J('bui')+'\n'+s[i:]
# 場面ごとの置きかえ。@名前@ は、もとの1行をそのまま使う（屋内の場面）
KEEP={'eru':{'INORI':' {const q=P.inori;'},'tora':{'EDE':' {const q=P.ede;','ROU':' {const q=P.rou;'},'har':{'HEYA':' {const q=P.heya;'},'nisi':{'HALL':" const hall=(k,c=",'ANNA':' {const q=P.anna;','ROMA':" hall('roma')",'NOA':' {const q=P.noa;','KON':' {const q=P.kon;'},'futa':{'DEVOL':' {const q=P.devol;'}}
def F(fn,name,keep):
  global s
  a=s.index(f'function {fn}(){{');b=s.index('\n',s.index('\n const cams=',a)+1)
  old=s[a:b];new=J(name)
  for k,h in keep.items():
    l=[x for x in old.split('\n') if x.startswith(h)];assert len(l)==1,(k,len(l));new=new.replace('@'+k+'@',l[0])
  s=s[:a]+new+s[b:]
# エルサレムの町（erMachi）は eru.js の頭にあるので、もとを消す
a=s.index('function erMachi(){');s=s[:a]+s[s.index('/* エルサレム。base=',a):];a=s.index('/* エルサレム。base=');s=s[:a]+s[s.index('function scEru()',a):]
for f in ['eru','tora','har','nisi','futa']:
  if os.path.exists(f'chapters/b4/{f}.js'):F('sc'+f.capitalize(),f,KEEP[f])
open(p,'w',encoding='utf-8').write(s)
