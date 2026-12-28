# 2026-12-28 「A. まず直す不具合」。dev で python3 chapters/fix_1228_a.py（当てるのは1回だけ）
# 部品は k38/brief5（ジャンヌ）の dev/src.html から写し、鎖かたびらと十字軍の旗に合わせて直した
import re,colorsys
p='src.html'
s=open(p,encoding='utf-8').read()
def R(a,b,n=1):
  global s
  assert s.count(a)==n,(s.count(a),a[:110])
  s=s.replace(a,b)
# ---- 1. 章の題のうしろに、はじめから1枚めの画面を（変化もふくめて）用意する
R("{const fb=!skipStory&&c.pre&&c.pre.find(l=>l.bg);if(fb)setTimeout(()=>{show(fb.bg.split(':')[0]);},500);}",
  "/* 題のうしろで、1枚めの画面を（変化もふくめて）用意しておく。地図だけは、前の章の場所から動きだすので、変化なしで出す */const fb=!skipStory&&c.pre&&c.pre.find(l=>l.bg),[fn,fv]=fb?fb.bg.split(':'):[];let ready=!fb;const prep=()=>{if(ready)return;ready=true;if(fn==='map'){show(fn);return;}LBGM=fb.bgm||'';setFB(!!fb.fb);show(fn,fv);};setTimeout(prep,500);")
R(" await chapterTitle(c);\n if(!skipStory)await talk(c.pre);",
  " await chapterTitle(c);prep();if(fb&&fn!=='map'&&cur&&cur.setVariant)cur.setVariant(fv||'base');/* 動きを、題が消えたときから始める */\n if(!skipStory)await talk(c.pre);")
R("el.classList.add('on');let done=false;const fin=()=>{if(done)return;done=true;el.classList.remove('on');el.onclick=null;res();}",
  "el.classList.remove('off');el.classList.add('on');let done=false;const fin=()=>{if(done)return;done=true;el.classList.add('off');el.onclick=null;setTimeout(()=>{if(el.classList.contains('off'))el.classList.remove('on','off');},520);res();}")
R(".chap.on{display:grid}",".chap.on{display:grid}.chap.off{opacity:0;pointer-events:none;transition:opacity .5s ease}")
# ---- 2. 腕：肩・ひじ・手をつなげる。おじぎは腰から
R("const SKIN='#e2b48c';\n","""const SKIN='#e2b48c';
/* 腕：肩 a → ひじ e → 手 h を、すきまなくつなぐ。o: w=太さ c=そで c2=ひじから先 sh=肩のまるみ el=ひじ hc=手 cf=そで口 */
const segM=(g,a,b,w,d,c)=>{const p=V3(...a),q=V3(...b),l=p.distanceTo(q),m=mesh(box(w,l+w*.5,d),M(c));m.position.copy(p).add(q).multiplyScalar(.5);m.quaternion.setFromUnitVectors(V3(0,1,0),q.sub(p).normalize());m.userData.up=1;g.add(m);return m;};
const udeM=(g,a,e,h,o)=>{const w=o.w||.05,U=m=>{m.userData.up=1;};if(o.sh)U(sp(g,o.sh,o.sc||o.c,a[0],a[1],a[2]));segM(g,a,e,w,w*1.08,o.c);U(sp(g,w*.62,o.el||o.c,...e));segM(g,e,h,w*(o.fw||.9),w*(o.fw||.9),o.c2||o.c);
 if(o.cf){const k=.8,m=V3(...e).lerp(V3(...h),k);segM(g,[m.x,m.y,m.z],V3(...e).lerp(V3(...h),k+.12).toArray(),w*1.12,w*1.12,o.cf);}U(sp(g,o.hr||.026,o.hc||SKIN,...h));};
""")
i=s.index(" const W=o.w||'sword',arm=(s,rx,rz,y=.35,z=-.02)=>");j=s.index(" if(W==='couch')",i)
s=s[:i]+""" /* 鎖かたびらのそでは、ひじの先まで。その先に、下に着た服のそで口が見える */const W=o.w||'sword',cz=ride&&(W==='couch'||W==='lance'),arm=(s,h)=>{const e=[s*.142,.332,cz&&s>0?.035:.008],q=k=>V3(...e).lerp(V3(...h),k).toArray();udeM(g,[s*.096,.402,0],e,q(.72),{w:.052,fw:.84,c:m,c2:c,sh:.044,el:m,hc:c,hr:.02});segM(g,e,q(.4),.05,.05,m);segM(g,q(.44),q(.5),.054,.054,md);const n=sp(g,.027,o.sk||SKIN,...h);n.userData.up=1;};
 arm(-1,ride?[-.13,.272,-.115]:[-.15,.265,-.105]);arm(1,cz?[.165,.325,-.1]:[.158,.268,-.112]);
"""+s[j:]
R("for(const s of [-1,1])bx(g,.05,.14,.056,c,s*.118,.33,-.03,-.45,0,s*.22);sp(g,.026,SKIN,-.15,.265,-.085);sp(g,.026,SKIN,.15,.265,-.085);longbowM","for(const s of [-1,1])udeM(g,[s*.092,.395,0],[s*.142,.33,.004],[s*.15,.265,-.085],{w:.05,c,sh:.036});longbowM")
R("for(const s of [-1,1])bx(g,.048,.14,.054,c,s*.105,.35,-.06,-.95,0,s*-.3);","")
R("sp(g,.026,SKIN,.02,.335,-.15);sp(g,.026,SKIN,-.02,.335,-.24);","udeM(g,[.092,.395,0],[.132,.325,-.05],[.02,.335,-.15],{w:.048,c,sh:.036});udeM(g,[-.092,.395,0],[-.118,.33,-.09],[-.02,.335,-.24],{w:.048,c,sh:.036});")
R("for(const s of [-1,1]){bx(g,.075,.15,.09,c,s*.128,y+.19,-.03,-.4,s*.2,s*.2);bx(g,.08,.03,.095,f,s*.15,y+.125,-.065,-.4,s*.2,s*.2);sp(g,.025,SKIN,s*.125,y+.105,-.1);}","for(const s of [-1,1])udeM(g,[s*.082,y+.228,0],[s*.138,y+.15,.0],[s*.112,y+.108,-.118],{w:.06,fw:1.1,c,sh:.044,cf:f,hr:.025});")
R("for(const s of [-1,1])bx(g,.045,.13,.055,o.c2||c,s*.1,.33,-.03,-.45,0,s*.22);sp(g,.024,SKIN,-.12,.265,-.08);sp(g,.024,SKIN,.12,.265,-.08);","for(const s of [-1,1])udeM(g,[s*.076,.388,0],[s*.118,.328,.002],[s*.112,.268,-.085],{w:.044,c:o.c2||c,sh:.032,hr:.024});")
R("for(const s of [-1,1])bx(g,.048,.14,.056,c,s*.112,.335,-.02,-.4,0,s*.22);sp(g,.025,SKIN,.135,.27,-.08);sp(g,.025,SKIN,-.135,.27,-.08);","for(const s of [-1,1])udeM(g,[s*.085,.393,0],[s*.13,.33,.004],[s*.13,.268,-.082],{w:.047,c,sh:.035,hr:.025});")
R("for(const s of [-1,1]){bx(g,.07,.14,.08,c,s*.112,.33,-.03,-.6,0,s*.15);}sp(g,.028,SKIN,0,.285,-.12);","for(const s of [-1,1])udeM(g,[s*.07,.402,0],[s*.13,.325,-.02],[s*.02,.292,-.128],{w:.056,fw:1.05,c,sh:.04,hr:.024});")
R("function hosoBake(g,k,p){const fy=","function hosoBake(g,k,p){const oj=/^oj/.test(p||'')?+p.slice(2):0,n=!!NB[k];const fy=")
R("  out.add(new THREE.Mesh(b,o.material));});return out;}","  if(oj){const D=(oj*Math.PI)/180,H=n?.3:.345;for(let i=0;i<P.count;i++){v.fromBufferAttribute(P,i);let q=o.userData.up||r?1:Math.min(1,Math.max(0,(v.y-H+.03)/.08));q=q*q*(3-2*q)*D;const y=v.y-H,c=Math.cos(q),s=Math.sin(q);P.setXYZ(i,v.x,H+y*c+v.z*s,v.z*c-y*s);}}\n  out.add(new THREE.Mesh(b,o.material));});return out;}")
R(":draw（弓を引く） :sit（すわる）\n",":draw（弓を引く） :sit（すわる） :oj30（腰から30度のおじぎ。体ごと rotation.x で倒さない）\n")
# 体ごと倒していた、教皇の前の騎士たち
R("const s=put(A.ato,k,x,z,-x*.35,1.42);s.position.y=-.12;s.rotation.x=.22;","const s=put(A.ato,k+':oj28',x,z,-x*.35,1.42);s.position.y=-.12;")
# ---- 3. 旗を布にする。ふだんは垂れ下がる
R("function hata(c,mt){return baked('hata_'+c,()=>hataG(c),mt);}",r'''/* 旗の布：もようは絵にして、布の面を風でなびかせる（根もとは動かず、先ほど大きくゆれる） */
const HATW=k=>/^(bo|ro|po|se)$/.test(k)?.56:k==='bz'?.44:.42;
const HATX={};function hataTex(k){if(HATX[k])return HATX[k];const W=Math.round(HATW(k)*700),H=256,c=document.createElement('canvas');c.width=W;c.height=H;const x=c.getContext('2d'),f=(q,a,b,w,h)=>{x.fillStyle=q;x.fillRect(a,b,w,h);};
 /* 先が3つに分かれた旗 */const o=q=>{const B=W*.62,T=H/3;f(q,0,0,B+2,H);for(let i=0;i<3;i++){x.beginPath();x.moveTo(B,i*T);x.lineTo(B,(i+1)*T);x.lineTo(W-4,(i+.82)*T);x.lineTo(W-4,(i+.18)*T);x.fill();}return B;};
 if(k==='bo'){const m=o('#c02a24')/2;f('#f4e4b0',m-14,42,28,172);f('#f4e4b0',m-66,94,132,28);}
 else if(k==='ro'){const B=o('#2f5a9a');x.strokeStyle='#f0e6d0';x.lineWidth=25;for(const y of [64,132,200]){x.beginPath();x.moveTo(18,y+16);x.lineTo(B-16,y-16);x.stroke();}}
 else if(k==='bz'){f('#e8c04a',0,0,W,H);f('#8a1e4a',14,14,W-28,H-28);f('#f0c84a',W/2-14,34,28,188);f('#f0c84a',W/2-78,88,156,28);}
 else if(k==='po'){const m=o('#f4efe2')/2;f('#c8302a',m-17,14,34,228);f('#c8302a',m-94,111,188,34);}
 else if(k==='se'){const B=o('#1a5a54');for(const y of [48,184])f('#e8c458',16,y,B-32,24);}
 else f(k,0,0,W,H);
 const t=new THREE.CanvasTexture(c);t.anisotropy=4;return HATX[k]=t;}
/* たおれた旗：布も地面にねかせる */
const neruH=f=>{const n=f.children[1];if(n){n.rotation.y=1.5;n.scale.z=.3;}};
const UT={value:0},NUNX={};function nunoM(k){if(NUNX[k])return NUNX[k];const m=new THREE.MeshPhongMaterial({map:hataTex(k),alphaTest:.5,side:THREE.DoubleSide,shininess:3});m.onBeforeCompile=q=>{q.uniforms.uT=UT;q.vertexShader='uniform float uT;varying float vFd;\n'+q.vertexShader.replace('#include <begin_vertex>','#include <begin_vertex>\n float fq=clamp(position.x/.6,0.,1.),fp=position.x*13.-uT*3.6+position.y*3.;transformed.z+=sin(fp)*.034*sqrt(fq)+sin(fp*.47+1.)*.02*fq;transformed.y+=-.05*fq*fq+cos(fp*.6)*.008*fq;vFd=cos(fp)*sqrt(fq);');q.fragmentShader='varying float vFd;\n'+q.fragmentShader.replace('#include <map_fragment>','#include <map_fragment>\n diffuseColor.rgb*=.95+.2*vFd;');};return NUNX[k]=m;}
/* kaze=0：垂れ下がる（ふだん）　1〜：風になびく（城壁・塔・船の上、馬で走るとき、旗を見せたい場面） */
function hata(c,mt,kaze=0){if(mt)return baked('hata_'+c,()=>hataG(c),mt);const g=new THREE.Group(),w=HATW(c),h=c==='bz'?.38:.34;g.add(baked(c==='se'?'hatapS':'hatap',()=>{const q=new THREE.Group();cy(q,.011,.013,1.25,'#5a3a22',0,.625,0,0,0,0,5);q.add(mesh(cone(.022,.09,5),M('#d4d9e0'),0,1.29,0));if(c==='se')bx(q,.05,.16,.05,'#2a1c14',0,1.24,0);return q;}));
 const n=mesh(kaze?geo('nuno'+w,()=>{const q=new THREE.PlaneGeometry(w,h,18,3);q.translate(w/2+.008,1.05,0);return q;}):geo('tare'+w,()=>{const q=new THREE.PlaneGeometry(1,1,24,6),a=q.attributes.position;for(let i=0;i<a.count;i++){const u=a.getX(i)+.5,v=.5-a.getY(i),d=w*.8*Math.pow(u,1.25);a.setXYZ(i,.012+.14*(1-Math.exp(-2.6*u))*(1+.12*Math.sin(v*4+u*3))+Math.sin(u*15)*.012*u,1.215-v*h-d*(1-.3*v),Math.sin(u*17+v*1.6)*.036*Math.min(1,u*4));}q.computeVertexNormals();return q;}),nunoM(c));if(kaze)n.scale.z=kaze;g.add(n);return g;}''')
R("const f=hata(o.flag,o.mt);f.position.set(.15,.42,-.06);f.scale.setScalar(.9);h.add(f);","const k=o.kz??1.35,f=hata(o.flag,o.mt,k);f.position.set(.15,.42,-.06);f.scale.setScalar(.9);f.rotation.y=k&&!o.mt?o.fy??-.95:0;h.add(f);")
R("last=now;clock+=dt;","last=now;clock+=dt;UT.value=clock;")
# たおれた旗
def lie(m):
  return f"hata({m[1]},0,1);{m[2]}h.rotation.z=1.56;neruH(h);"
s,c=re.subn(r"hata\(('[^']+')\);(place\(h,[^;]*\);)h\.rotation\.z=(1\.\d+);",lie,s);print('たおれた旗',c);assert c==5
# 高い所（足もとの高さが .9 より上）と、船の上の旗は、なびかせる
c=0
def hi(m):
  global c
  if float(m[4])>=.9 or m[4]=='.78' or m[4]=='.6' and m[1]=='place' and m[3]=='0':c+=1;return f"{m[1]}(hata({m[2]},0,1),{m[3]},{m[4]},"
  return m[0]
s=re.sub(r"(place|ad)\(hata\(([^(),]+)\),([^,()]+),(-?[\d.]+),",hi,s);print('高い所の旗',c)
# 城壁の旗：壁の手前の空中に立っていたので、城壁の上へ
R("{const h=hata('bz');place(h,[-3.0,-1.3,.5,2.6][i],[.9,1.5,.9,1.4][i],-5.75,.1,1.5);P.hata.add(h);}","{const h=hata('bz',0,1);place(h,[-3.0,-1.3,.5,2.6][i],2.0,-6.5,.1,1.25);P.hata.add(h);}")
R("P.tar.add(place(hata(c,0,1),x,1.7,z,r,1.6));","P.tar.add(place(hata(c,0,1),x,2.1,z-.6,r,1.3));")
# ---- 4. 草と木の色：黄緑の彩度をおさえる（場面と戦いの盤）
SK={'#3f7a4a','#5a7a3a','#2a7a4a','#5a6a3a','#6a7a4a'}
def f(m):
  c=m.group(0);r,g,b=[int(c[k:k+2],16)/255 for k in(1,3,5)];h,l,q=colorsys.rgb_to_hls(r,g,b);H=h*360
  if c in SK or not(54<=H<=135 and q>.16 and .2<l<.8):return c
  if H<76:h+=6/360
  q*=.8 if l<.45 else .66;l*=.985
  return '#%02x%02x%02x'%tuple(round(v*255) for v in colorsys.hls_to_rgb(h,l,q))
L=s.split('\n');a=next(i for i,l in enumerate(L) if l.startswith('let WD='));b=next(i for i,l in enumerate(L) if l.startswith('function scVoid('))
n=0
for i,l in enumerate(L):
  sc=a<=i<b
  bt=l.startswith('const TOP=') or 'gcol:' in l or ',top:{' in l
  if (sc or bt) and '<svg' not in l:
    t=re.sub(r'#[0-9a-f]{6}\b',f,l);n+=t!=l;L[i]=t
s='\n'.join(L);print('色を直した行',n)
# ---- 6. 城壁の上の兵：のこぎり壁のうしろに立たせ、足もとを壁より下げる
R("const s=put(q,'tk',x,-5,Math.PI,1.15);s.position.y=2.4;","const s=put(q,'tk',x,-5.06,Math.PI,1.15);s.position.y=2.2;")
R("const s=put(P.hata,'by',x,-6.35,Math.PI,1.1);s.position.y=2.2;","const s=put(P.hata,'by',x,-6.46,Math.PI,1.1);s.position.y=1.92;")
# ---- 7. クレルモンの町なみ：家の間をあけ、高さを少しずつ変える
R("for(const x of [-1,1])for(let i=0;i<6;i++)q.add(place(mati((i+(x>0?2:0))%4),x*2.25,0,.6-i*1.7,-x*Math.PI/2,1.45));","for(const x of [-1,1])for(let i=0;i<5;i++){const m=place(mati((i+(x>0?2:0))%4),x*(2.3+(i%2)*.12),0,.5-i*2.1-(x>0?.5:0),-x*Math.PI/2,1.45);m.scale.y=1.45*[1,1.09,.94,1.04][(i*3+(x>0?1:0))%4];q.add(m);}")
# ---- たおれた馬：いちばん低い所を地面に合わせる
R("/* 馬に乗った人 */","/* 横にたおす：いちばん低い所が、地面（y）にぴったりつく高さにする */\nfunction neruU(h,a=1.5,y=0){h.rotation.z=a;const L=h.userData.legs;if(L)[.5,.15,-.45,-.1].forEach((r,i)=>{L[i].rotation.x=r;});h.updateMatrixWorld(true);h.position.y+=y-.012-new THREE.Box3().setFromObject(h,true).min.y;return h;}\n/* 馬に乗った人 */")
R("place(h,x,.16,z,r,1.35);h.rotation.z=1.35;P.uma.add(h);","place(h,x,0,z,r,1.35);neruU(h);P.uma.add(h);")
R("place(h,-1.75,.16,.1,1.9,1.35);h.rotation.z=1.4;P.base.add(h);","place(h,-1.75,0,.1,1.9,1.35);neruU(h);P.base.add(h);")
# 塔の窓から出した旗：柄が、壁の手前の空中に立っていた → 窓の下の台に立てる
R("P.hata.add(place(hata('bo',0,1),1.0,1.1,-3.2,0,1.7));","P.hata.add(place(hata('bo',0,1),.74,3.08,-3.24,0,1.15));")
# 谷の騎馬：馬を、丘のかたむきに合わせる
R("const kx=2.15+(j%3)*.75,kz=-5.2-j*.75;rd('kako','tk',HC[i%5],s*kx,3.2*Math.sqrt(Math.max(0,1-((kx-5.3)/4)**2-((kz+7.5)/6)**2))-.06,kz,s>0?HR+.2:HL-.2,1.3,{flag:i%5===2?'#8a3a2a':null});}",
"const kx=2.95+(j%3)*.65,kz=-5.2-j*.75,ry=s>0?HR+.2:HL-.2,H=d=>{const X=Math.abs(s*kx-Math.sin(ry)*d),Z=kz-Math.cos(ry)*d;return 3.2*Math.sqrt(Math.max(0,1-((X-5.3)/4)**2-((Z+7.5)/6)**2));},a=H(.32),b=H(-.32),q=rd('kako','tk',HC[i%5],s*kx,(a+b)/2-.1,kz,ry,1.3,{flag:i%5===2?'#8a3a2a':null});q.rotation.order='YXZ';q.rotation.x=Math.max(-.32,Math.min(.32,Math.atan((a-b)/.64)));}")
R("hillAt(q,0,-7.2,5.2,2.0,'#7e8b55',.6)","hillAt(q,0,-7.2,5.2,2.0,'#8c9069',.6)")
open(p,'w',encoding='utf-8').write(s)
