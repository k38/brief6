# 12/29 火の光：光のもとを炎のいちばん強く燃える所（下のまん中）に置いて動かさず、強さだけをゆらす。
# 当てるのは1回だけ（もう当ててある）。dev/ で python3 chapters/fix_1229_c.py
import sys;sys.path.insert(0,'chapters')
import lib
from lib import rep,save
rep("new THREE.SpriteMaterial({map:glowTex()","new THREE.SpriteMaterial({map:hiTex()")
rep("sp.scale.set(1.5,1.5,1);sp.position.set(0,.5,.3);g.add(sp);g.scale.setScalar(s);g.userData.fire=1;return g;}",
"hikariHi(sp,g,s<.36?.13:.17);g.add(sp);g.scale.setScalar(s);g.userData.fire=1;return g;}")
rep("function fire(s=1){","""/* 火の光。炎は scale.y でのび縮みするが、光は場所も大きさも動かさない（g のよこの大きさだけを使う）。強さだけがゆれる。h は炎の中の高さ */
let HITX=null;/* 光の絵。下側は短く消す（地面で横に切れて見えないように） */
const hiTex=()=>HITX||(HITX=dataTex(64,64,(x,y)=>{const d=y-.5,k=Math.max(0,1-Math.hypot(x-.5,d<0?d*2.7:d)*2);return[255,130+70*k,40+60*k,255*k*k*.9];}));
let HIN=0;const HIV=[new THREE.Vector3(),new THREE.Vector3(),new THREE.Vector3()];
const yuragi=(t,p)=>.8+.11*Math.sin(t*6.1+p)+.07*Math.sin(t*10.7+p*2.3)+.04*Math.sin(t*2.3+p*1.7);
function hikariHi(sp,g,h){const p=(HIN++)*2.39,[P,U,C]=HIV;sp.updateMatrixWorld=function(){const e=g.matrixWorld.elements,k=Math.hypot(e[0],e[1],e[2]);
 U.set(e[4],e[5],e[6]).normalize();P.set(e[12],e[13],e[14]).addScaledVector(U,h*k);C.setFromMatrixPosition(cam.matrixWorld).sub(P).normalize();P.addScaledVector(C,.3*k);
 this.matrixWorld.makeScale(1.5*k,1.5*k,1).setPosition(P);this.material.opacity=yuragi(performance.now()/1000,p);};}
function fire(s=1){""")
# ろうそく：光を炎のまん中へ下げ、強さをゆらす
rep("y+Math.max(h,0)+.07*s,z+.03]),3));","y+Math.max(h,0)+.04*s,z+.03]),3));")
rep("p.renderOrder=3;q.add(p);return p;};\n","p.renderOrder=3;{const f=(HIN++)*2.39;p.onBeforeRender=()=>{p.material.opacity=.75*(.55+.5*yuragi(performance.now()/1000*.7,f));};}q.add(p);return p;};\n")
save()
