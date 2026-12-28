# 2026-12-28 序章〜第8章と終章の外の場面の作り込み。dev で実行（当てるのは1回だけ）。場面の中身は chapters/b5/*.js（関数まるごと）
import re,os
p='src.html'
s=open(p,encoding='utf-8').read()
def R(a,b,n=1):
  global s
  assert s.count(a)==n,(s.count(a),a[:120])
  s=s.replace(a,b)
def J(n):return open(f'chapters/b5/{n}.js',encoding='utf-8').read().rstrip('\n')
def lift(a,b):
  """a から b の直前までを、元の場所からぬき出す"""
  global s
  assert s.count(a)==1,(s.count(a),a[:80])
  i=s.index(a);j=s.index(b,i);r=s[i:j];return i,j,r
# 1つの場面の中にあった部品を、どの場面でも使えるように外へ出す（ロマネスクの教会、民家、木の台、石の岸壁）
i,j,r=lift("baked('romakyo',()=>{",",-1.1,0,-8.8,.06,1.25)");s=s[:i]+'romakyo()'+s[j:];buhin='/* 丸いアーチの、ロマネスクの教会／石の土台の民家／木の台／石の岸壁 */\nconst romakyo=()=>'+r+';\n'
i,j,r=lift("baked('kominka'+((i+(s>0))%3),()=>{",",s*3.45,0,-1.9-i*2.35");s=s[:i]+'kominka((i+(s>0))%3)'+s[j:];buhin+='const kominka=(v=0)=>'+r.replace("'kominka'+((i+(s>0))%3)","'kominka'+v").replace("const v=(i+(s>0))%3,g=","const g=")+';\n'
i,j,r=lift("baked('dai18',()=>{",",0,0,-3.0)");s=s[:i]+'dai18()'+s[j:];buhin+='const dai18=()=>'+r+';\n'
i,j,r=lift(" /* 石の岸壁：切り石の床、つなぎ杭と縄 */const gan=","\n");s=s[:i]+s[j+1:];buhin+=r.strip()+'\n'
# デュッラキウムの町は duraMati に
i=s.index("const mati=k=>{const q=P[k];for(let i=0;i<9;i++)");j=s.index("return f;}));};",i)+len("return f;}));};");s=s[:i]+"const mati=k=>duraMati(P[k]);"+s[j:]
i=s.index("/* ろば：馬を小さくして");s=s[:i]+buhin+J('bui')+'\n'+s[i:]
def F(fn,name,pre=''):
  global s
  a=s.index(f'function {fn}(){{');b=s.index('return scRet(',a)
  m=re.compile(r'\n(?=/\*|function |const |//|let )').search(s,b);e=m.start()
  s=s[:a]+J(name)+s[e:]
for f in ['cp','toride','tuku','manz','hama','umi','dyr','jin','no','lar','tes','cler','amal','miti','mal','nik','mizu','dori','natu','noko']:
  if os.path.exists(f'chapters/b5/{f}.js'):F('sc'+f.capitalize(),f)
# はだしの行列：顔のむき（右）へ進める（km さん 12/28 20:28）
R("s.position.x=3.7-((s.userData.gx+t*.16)%7.44)","s.position.x=-3.7+((s.userData.gx+t*.16)%7.44)")
R("W.juj.position.set(3.7-((3.3+t*.16)%7.44),0,-1.05)","W.juj.position.set(-3.7+((.24+t*.16)%7.44),.12,-1.0)")
# 前の人の立ち絵の線が、消えたあとにうすく残る（iPhone）：立ち絵と名前の札を、べつの層にして、まるごと消えるようにする
R(".dpor{position:absolute;",".dpor,.dnm{will-change:transform;-webkit-backface-visibility:hidden;backface-visibility:hidden}.dpor{position:absolute;")
open(p,'w',encoding='utf-8').write(s)
