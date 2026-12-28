# 2026-12-28 無音をやめて曲を続ける・勝利の曲・橋の上の兵の高さ・アンティオキアの教会をまっすぐに。dev で実行（当てるのは1回だけ）
import re
p='src.html'
s=open(p,encoding='utf-8').read()
def R(a,b,n=1):
  global s
  assert s.count(a)==n,(s.count(a),a[:120])
  s=s.replace(a,b)
# 物語の無音を全部やめる（km さん 12/28）
n=s.count("bgm:'off',");s=s.replace("bgm:'off',",'');print('無音',n,'のこり',s.count("bgm:'off'"))
# 静かに終わる戦い（第11・15・17・19章）でも、勝利の曲を流す（見出しの文字はそのまま）
R(" if(!why&&BD.quiet){bgmForce(null);bgmSet('off');}else bgmForce(why?'defeat':'victory');"," bgmForce(why?'defeat':'victory');")
# 橋をわたる列：2人ずつに分け、橋の丸みに合わせて高さを変える
a=s.index("for(let k=0;k<2;k++){const L=[],r=RN(707+k);");b=s.index("\n",a)
print(s[a:b][:400])
R(s[a:b],"for(let i=0;i<18;i++){const k=i%3,r=RN(707+k),u=gun('hasib'+k,[[-.38,(r()-.5)*.2,(r()-.5)*.15,0],[.38,(r()-.5)*.2,(r()-.5)*.15,0]],'f',1);q.add(u);NA.push(u);}")
R("NA.forEach((u,i)=>{const z=-6.4-((t*.32+i*5.6)%11.2);u.position.set(0,.06+Math.abs(Math.sin(t*4+i))*.02,z+1.2);});","NA.forEach((u,i)=>{const z=-5.2-((t*.32+i*.8)%14.4),k=(z+7)/-10.2;u.position.set(0,(k>0&&k<1?.34*Math.pow(Math.sin(Math.PI*k),.85):0)+.035+Math.abs(Math.sin(t*4+i*1.7))*.02,z);});")
# アンティオキアの教会：丘のかたむきを打ち消してまっすぐ立て、下に石の土台と階段
R("c.add(place(dokyof(),3.2,0,-6.2,0,1.9));","{const k=new THREE.Group();k.add(place(dokyof(),0,.42,0,0,1.9),baked('dodai',()=>{const f=new THREE.Group(),r=RN(59);bx(f,3.1,1.5,3.1,'#c4b492',0,-.33,0);bx(f,3.2,.08,3.2,'#d9caac',0,.4,0);ishiM(f,r,0,-.55,3.1,.98,1.55);for(let i=0;i<5;i++)bx(f,1.1,.12,.2,'#cdbd9b',0,.34-i*.12,1.68+i*.17);return f;}));k.position.set(3.2,0,-6.2);k.rotation.x=-.3;c.add(k);}")
open(p,'w',encoding='utf-8').write(s)
