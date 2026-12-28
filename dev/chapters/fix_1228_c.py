# 2026-12-28 司教の天幕のちらつき（布の板どうしの重なり）と、第11章の戦いのあとの曲。dev で実行（当てるのは1回だけ）
p='src.html'
s=open(p,encoding='utf-8').read()
def R(a,b,n=1):
  global s
  assert s.count(a)==n,(s.count(a),a[:120])
  s=s.replace(a,b)
# 天幕の中の布：ひと続きの面。まるく囲み、ひだをつけ、上と両はしを暗くする
R("/* もようのある敷き物 */","""/* 天幕の中から見た布の壁。1枚のつながった面なので、板の重なりによるちらつきが出ない */
const makuUti=(a='#d8ccb0',b='#b8a888',R0=5.2,H=4.4)=>baked('maku'+a+b+R0,()=>{const g=new THREE.Group(),N=168,A=1.25,L=[a,b],pt=(i,y)=>{const u=i/N*2-1,t=u*A,r=R0+.05*Math.sin(i*.52)+.022*Math.sin(i*1.13+1);return[Math.sin(t)*r,y,-Math.cos(t)*r];};for(let k=0;k<2;k++)for(let j=0;j<16;j++){const P=[];for(let i=0;i<N;i++){if((Math.floor(i/12)%2)!==k)continue;const y0=H*j/16,y1=H*(j+1)/16,p=pt(i,y0),q=pt(i+1,y0),r=pt(i+1,y1),s=pt(i,y1);P.push(...p,...q,...r,...p,...r,...s);}const G=new THREE.BufferGeometry();G.setAttribute('position',new THREE.Float32BufferAttribute(P,3));G.computeVertexNormals();const c=new THREE.Color(L[k]).multiplyScalar(1-.34*Math.pow(Math.abs((j+.5)/16-.36)/.64,1.5));g.add(mesh(G,M('#'+c.getHexString()),0,0,0,false));}return g;},null,false);
/* もようのある敷き物 */""")
R("for(let i=0;i<9;i++)bx(q,1.35,4.2,.06,i%2?'#d8ccb0':'#b8a888',-5.2+i*1.3,2.1,-3.4);for(const x of [-2.4,2.4])cy(q,.07,.08,4.2,'#6a4628',x,2.1,-2.6,0,0,0,8);","q.add(place(makuUti(),0,0,1.6));for(const x of [-2.1,2.1])cy(q,.07,.08,4.2,'#6a4628',x,2.1,-2.6,0,0,0,8);q.add(place(juutan('#6a2f2a','#c8a860','#3a4a5e',3.3,2.3),0,.014,-.35));")
# 第11章の戦いのあと：曲を続ける（km さん 12/28）
import re
for bg in ["tou:hata","tou:asa","tou:nige"]:
  s,n=re.subn(r"(\{bg:'"+bg+r"'[^\n]*?)bgm:'off',",r"\1",s);print(bg,n)
s,n=re.subn(r"(\{bg:'ant',tag:\['1098年 6月3日 夕方','アンティオキア'\],)bgm:'off',",r"\1",s);assert n==1
# 遠近のきざみを細かくし、うすい重なりのちらつきをへらす
R("PerspectiveCamera(42,1,.1,300)","PerspectiveCamera(42,1,.3,300)")
# ほかの場面の、同じ面の重なり（tests/tiratuki.py で見つけた所）
R("-3.4+i*.33,.4+j*.33,-4.63,false)","-3.4+i*.33,.4+j*.33,-4.63+(i+j)%2*.008,false)")   # ルームの宮殿のタイル
R("M('#a8976e'),0,.73,.32)","M('#a8976e'),0,.742,.32)")   # デュッラキウムの城壁の床
R("CB[Math.floor(r()*4)],.002);}}}","CB[Math.floor(r()*4)],.002+i%6*.0022);}}}")   # 石積み：石ごとに、出っぱりを少し変える
R("bx(g,1.36,.05,1.36,T,0,.91,0);bx(g,.78,.05,1.42,T,0,1.11,0);","bx(g,1.375,.05,1.375,T,0,.91,0);bx(g,.78,.05,1.42,T,0,1.11,0);")   # 教会の正面の帯
R("bx(g,.17,.02,.13,'#4a2f1c',0,.275,0);for(const s of [-1,1])udeM","bx(g,.17,.022,.13,'#4a2f1c',0,.277,0);for(const s of [-1,1])udeM")   # 町の人の服の帯
R("rr(-3.6,3.6),rr(.4,4),-4.64,false)","rr(-3.6,3.6),rr(.4,4),-4.642+i%9*.0015,false)")   # 館の石の壁
R("gable(g,1.6,.3,.16,'#7a5f30',0,1.0,0)","gable(g,1.62,.32,.2,'#7a5f30',0,.995,0)")   # 村の家の屋根のてっぺん
R("q.add(place(kyokai(1),-1.2,0,-9.5,.1,2.1));for(let i=0;i<4;i++)for(const s of [-1,1])q.add(place(ie((i+(s>0))%3),s*3.6,0,-2.4-i*2.4,","q.add(place(kyokai(1),-1.2,0,-9.5,.1,2.1));for(let i=0;i<4;i++)for(const s of [-1,1])q.add(place(ie((i+(s>0))%3),s*3.6,0,-2.4-i*2.8,")   # 西の村：となりの屋根との間
open(p,'w',encoding='utf-8').write(s)
