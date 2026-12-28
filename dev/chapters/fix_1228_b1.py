# 2026-12-28 「B 地面・背景」「C 光」の共通部品と、見本の1場面（ant の base）。dev で実行（当てるのは1回だけ）
# 部品は k38/brief5 の dev/src.html から写した。川の kawa は、名前が重なるので mizuK にした
import re,os
p='src.html'
s=open(p,encoding='utf-8').read()
z=open(os.environ.get('B5','/home/claude/repos/brief5/dev/src.html'),encoding='utf-8').read().split('\n')
def L(head):
  i=[k for k,l in enumerate(z) if l.startswith(head)];assert len(i)==1,(head,len(i));return i[0]
def block(head,n=1):i=L(head);return '\n'.join(z[i:i+n])+'\n'
def R(a,b,n=1):
  global s
  assert s.count(a)==n,(s.count(a),a[:110])
  s=s.replace(a,b)
# ---- 光：雲のかげ（昼の場面で userData.day が 1 のときだけ効く）
i=L('/* 雲のかげ：');dp='\n'.join(z[i:i+5])+'\n'
assert dp.count(',UT={value:0}')==1;dp=dp.replace(',UT={value:0}','')
R("const MC={};const M=(c,o)=>",dp+"const MC={};const M=(c,o)=>")
R("MC[k]=new THREE.MeshPhongMaterial(Object.assign({color:c,flatShading:true,shininess:3},o||{})));};","MC[k]=dayP(new THREE.MeshPhongMaterial(Object.assign({color:c,flatShading:true,shininess:3},o||{}))));};")
R("const VCM=new THREE.MeshPhongMaterial({vertexColors:true,flatShading:true,shininess:4,side:THREE.DoubleSide});","const VCM=dayP(new THREE.MeshPhongMaterial({vertexColors:true,flatShading:true,shininess:4,side:THREE.DoubleSide}));")
R("const m=new THREE.MeshPhongMaterial({map:hataTex(k),alphaTest:.5,side:THREE.DoubleSide,shininess:3});m.onBeforeCompile=q=>{q.uniforms.uT=UT;","const m=dayP(new THREE.MeshPhongMaterial({map:hataTex(k),alphaTest:.5,side:THREE.DoubleSide,shininess:3})),f0=m.onBeforeCompile;m.onBeforeCompile=q=>{f0(q);")
R("const UT={value:0},NUNX={};","const NUNX={};")
R("const UD={value:0},US=","const UT={value:0},UD={value:0},US=")
R("clock+=dt;UT.value=clock;","clock+=dt;UT.value=clock-DAY0;const cd=cur&&cur.g.userData;UD.value=cd&&cd.day?Math.max(0,Math.min(1,(cd.sun()-.42)/.3)):0;if(UD.value)US.value.set(cd.sl.position.x,cd.sl.position.z).divideScalar(cd.sl.position.y);")
R("let clock=0,last=","let clock=0,DAY0=0,last=")
R(" if(curName!==key){fresh=true;\n"," if(curName!==key){fresh=true;DAY0=clock;\n")
# 昼の光：g.userData.day を 1 にすると、日ざしを強く、空の明かりを弱くし、雲と日の光を出す
j=L('const softTex=') if any(l.startswith('const softTex=') for l in z) else L('function softTex(')
R("const dayL=(g,o={})=>",block('function dataTex(')+block('const SFT=')+block('function maruA(')+block('function softTex(')+'''const KW=new THREE.Color('#ffffff');
/* 昼の光の新しい形。dayL のあとに dayN(g,sun) を1回よび、見せる場面で g.userData.day=1 にする */
function dayN(g,d){const h=g.children.find(q=>q.isHemisphereLight),U=g.userData;U.sl=d;const kf=(l,f)=>{let r=l.intensity;Object.defineProperty(l,'intensity',{get:()=>U.day?f(r):r,set:v=>{r=v;},configurable:true});return()=>r;},raw=kf(d,v=>v>=.6?v*1.2:v);kf(h,v=>v*.8);U.sun=raw;
 const kumo=(x,y,z,w,hh,o2,ad)=>{const m=new THREE.Mesh(new THREE.PlaneGeometry(w,hh),new THREE.MeshBasicMaterial({map:softTex('maru'),transparent:true,opacity:o2,depthWrite:false,fog:false,blending:ad?THREE.AdditiveBlending:THREE.NormalBlending}));m.position.set(x,y,z);m.renderOrder=-1;m.onBeforeRender=()=>{m.material.opacity=U.day?o2:0;if(!ad)m.position.x=x+((clock*.7+30)%60-30)*.4;};g.add(m);};
 for(const [x,y,z,w,hh] of [[-24,25,-100,40,6],[6,31,-104,46,7],[36,24,-100,36,6]]){kumo(x,y,z,w*.8,hh,.55);kumo(x+w*.16,y+hh*.2,z+.5,w*.42,hh*.95,.5);}kumo((d.position.x<0?-1:1)*34,14,-68,70,44,.15,1);}
const dayL=(g,o={})=>''')
# ---- 地面・水
i=L('const RN=n=>');parts=block('const iroM=')+block('function kusaT(')+block('function kawa(').replace('function kawa(','function mizuK(')
gr=[]
for l in z[i-1:]:
  if l.startswith('/* 雪：'):break
  gr.append(l)
parts+='\n'.join(gr)+'\n'+block('/* 水ぎわのアシ')+block('function asi(')
parts+=r'''/* 川の岸：まわりの地面から、ぬれた土をへて、水の中へ下りる帯。z=水ぎわ e=1 手前の岸 / -1 むこう岸 gc=地面の色 */
function kisi(g,z,e,gc,o={}){const r=RN(o.sd||71),X=o.X||24,dx=.5,P=[],C=[],A=new THREE.Color(gc),B=new THREE.Color(o.c||'#9a8c68'),D=new THREE.Color(o.c2||'#6e6650'),rows=[];for(let x=-X;x<=X;x+=dx){const n=Math.sin(x*.9+(o.sd||0))*.16+Math.sin(x*2.3+1)*.09+(r()-.5)*.14,k=()=>(r()-.5)*.03;rows.push([[[x,.0,z+e*(.95+n*.5)],A],[[x,.052,z+e*(.42+n)],A.clone().lerp(B,.7).offsetHSL(0,0,k())],[[x,.044,z+e*(.1+n)],B.clone().offsetHSL(0,0,k())],[[x,-.05,z+e*(-.22+n)],D]]);}
 for(let i=0;i<rows.length-1;i++)for(let k=0;k<3;k++)for(const q of [rows[i][k],rows[i+1][k],rows[i+1][k+1],rows[i][k],rows[i+1][k+1],rows[i][k+1]]){P.push(...q[0]);C.push(q[1].r,q[1].g,q[1].b);}
 const b=new THREE.BufferGeometry();b.setAttribute('position',new THREE.Float32BufferAttribute(P,3));b.setAttribute('color',new THREE.Float32BufferAttribute(C,3));b.computeVertexNormals();const m=new THREE.Mesh(b,VCM);m.receiveShadow=true;g.add(m);
 const q=new THREE.Group();for(let i=0;i<(o.nr??26);i++){const x=(r()*2-1)*X*.5,m=mesh(RK(),M(['#a49c8a','#b0a894','#8f8776'][i%3]),x,.03,z+e*(.02+r()*.4));if(o.gap&&o.gap(x))continue;const k=.25+r()*.6;m.scale.set(k,k*.6,k*.8);m.rotation.y=r()*6;q.add(m);}g.add(new THREE.Mesh(bakeG(q),VCM));return m;}
/* 石のアーチ橋：まん中が高い、むかしの形。z0→z1 へわたる。W=はば H=高さ ar=[アーチのまん中のz,半径] */
function isibasi(z0,z1,W=1.5,H=.8,ar=[]){const r=RN(83),N=22,P=[],C=[],V=[],hy=k=>H*Math.pow(Math.sin(Math.PI*k),.85),c0=['#a89878','#9f8e6c','#b0a182','#978766'],col=()=>new THREE.Color(c0[Math.floor(r()*4)]),four=(a,b,c,d,q)=>{for(const p of [a,b,c,a,c,d]){P.push(...p);C.push(q.r,q.g,q.b);}};
 for(let i=0;i<=N;i++){const k=i/N;V.push([z0+(z1-z0)*k,hy(k)+.012]);}const w=W/2,t=.13,ph=.24;for(let i=0;i<N;i++){const [a,ya]=V[i],[b,yb]=V[i+1];for(let j=0;j<4;j++){const x0=-w+j*W/4,x1=x0+W/4;four([x0,ya,a],[x1,ya,a],[x1,yb,b],[x0,yb,b],col().offsetHSL(0,-.05,.02));}
  for(const s of [-1,1]){const o=s*(w+t),n=s*w;four([o,-.1,a],[o,-.1,b],[o,yb*.5,b],[o,ya*.5,a],col().offsetHSL(0,0,-.06));four([o,ya*.5,a],[o,yb*.5,b],[o,yb+ph,b],[o,ya+ph,a],col());four([n,ya,a],[n,yb,b],[n,yb+ph,b],[n,ya+ph,a],col());four([o,ya+ph,a],[o,yb+ph,b],[n,yb+ph,b],[n,ya+ph,a],col().offsetHSL(0,0,.05));}}
 for(const [i] of [[0],[N]])for(const s of [-1,1]){const [a,y]=V[i],n=s*w,o=s*(w+t);four([n,-.02,a],[o,-.02,a],[o,y+ph,a],[n,y+ph,a],col());}
 const b=new THREE.BufferGeometry();b.setAttribute('position',new THREE.Float32BufferAttribute(P,3));b.setAttribute('color',new THREE.Float32BufferAttribute(C,3));b.computeVertexNormals();const g=new THREE.Group(),m=new THREE.Mesh(b,VCM);m.castShadow=m.receiveShadow=true;g.add(m);
 g.add(baked('isb'+ar.join(),()=>{const q=new THREE.Group();for(const [z,R0] of ar)for(const s of [-1,1]){const x=s*(w+t);const d=mesh(geo('ar'+R0,()=>new THREE.CircleGeometry(R0,14,0,Math.PI)),M('#3c3a34',{side:THREE.DoubleSide}),x+s*.006,0,z);d.rotation.y=Math.PI/2;q.add(d);for(let i=0;i<9;i++){const a=(i+.5)/9*Math.PI;bx(q,.05,.09,R0*.34,i%2?'#9c8a66':'#b8a888',x+s*.012,Math.sin(a)*(R0+.045),z+Math.cos(a)*(R0+.045),-a+Math.PI/2);}}return q;}));return g;}
/* ---- 帝国の町の細かい形（_f）。町の手前がわだけに使う。遠くと戦いの盤は、もとの軽い形 ---- */
const CB=['#e0d2b4','#cfbf9c','#d9caaa','#c8b793'],RB=['#b8704e','#a9633f','#c27c58'];
/* 石のつみ方：石の段と、赤いれんがの帯。面の向き a（0=正面）、中心からの距離 R0 */
function ishiM(g,r,x0,y0,l,h,R0,a=0,n=1){const S=Math.sin(a),K=Math.cos(a),pt=(o,y,w,hh,d,c,e=0)=>bx(g,w,hh,d,c,x0+S*(R0+e)+K*o,y,K*(R0+e)-S*o,0,a,0);for(let y=.3;y<h-.1;y+=.36){for(const k of [-.026,.026]){let o=-l/2+(k>0?.05:0);while(o<l/2-.02){const w=Math.min(.24+r()*.05,l/2-o);pt(o+w/2,y0+y+k,w-.012,.042,.02,RB[Math.floor(r()*3)],.002);o+=w;}}
  for(let i=0;i<Math.round(l*3.4*n);i++){const w=.14+r()*.16;pt((r()-.5)*(l-w),y0+y+.09+Math.floor(r()*2)*.115,w,.1,.014,CB[Math.floor(r()*4)],.002);}}}
const jouBf=(l=2,h=1.5)=>baked(`jbf${l},${h}`,()=>{const g=new THREE.Group(),r=RN(Math.round(l*31+h*57)+7),c='#d8c8a8';bx(g,l,h,.36,c,0,h/2,0);bx(g,l,.14,.46,'#b9a885',0,.07,0);ishiM(g,r,0,0,l,h,.18);
 /* のこぎり壁と、その下のせり出し */bx(g,l,.05,.46,'#e2d4b6',0,h-.02,.02);const nk=Math.round(l/.25);for(let i=0;i<nk;i++)bx(g,.09,.08,.09,'#b9a885',-l/2+l*(i+.5)/nk,h-.085,.2);const n=Math.max(2,Math.round(l/.36));for(let i=0;i<n;i++){const x=-l/2+l*(i+.5)/n,w=l/n*.58;bx(g,w,.2,.13,CB[i%3],x,h+.1,.15);bx(g,w*1.12,.035,.17,'#e2d4b6',x,h+.215,.15);}
 for(const x of l>1.5?[-l/4,l/4]:[0]){bx(g,.12,.32,.02,'#e2d4b6',x,h*.62,.19);bx(g,.032,.25,.02,'#241f1c',x,h*.62,.197);}return g;});
const touBf=(h=2.2,w=.9)=>baked(`tbf${h},${w}`,()=>{const g=new THREE.Group(),r=RN(Math.round(h*43+w*91)+3),c='#d8c8a8';bx(g,w,h,w,c,0,h/2,0);bx(g,w+.12,.16,w+.12,'#b9a885',0,.08,0);for(const a of [0,Math.PI/2,-Math.PI/2])ishiM(g,r,0,0,w,h,w/2,a,.8);
 for(const s of [-1,1])for(let y=.24;y<h-.1;y+=.12)bx(g,(Math.round(y/.12)%2?.17:.11),.1,.05,'#e2d4b6',s*(w/2-.05),y,w/2);
 bx(g,w+.2,.07,w+.2,'#e2d4b6',0,h,0);const m=Math.round(w/.16);for(let i=0;i<m;i++)for(const a of [0,1.5708,-1.5708]){const o=-w/2+w*(i+.5)/m,R0=w/2+.05;bx(g,.07,.09,.09,'#b9a885',Math.sin(a)*R0+Math.cos(a)*o,h-.075,Math.cos(a)*R0-Math.sin(a)*o,0,a,0);}
 for(const [x,z] of [[-.4,.44],[0,.44],[.4,.44],[-.4,-.44],[.4,-.44],[.44,0],[-.44,0]]){bx(g,w*.24,.2,w*.2,CB[Math.floor(r()*3)],x*w,h+.13,z*w);bx(g,w*.28,.035,w*.24,'#e2d4b6',x*w,h+.245,z*w);}
 /* れんがのアーチの窓と、矢を射るすきま */for(const o of [-.2,.2]){const x=o*w,y=h*.76;bx(g,w*.16,.2,.02,'#2a2420',x,y,w/2+.012);cy(g,w*.08,w*.08,.02,'#2a2420',x,y+.1,w/2+.012,Math.PI/2,0,0,10);for(let i=0;i<7;i++){const t=(i+.5)/7*Math.PI;bx(g,.028,.05,.03,RB[i%3],x+Math.cos(t)*w*.105,y+.1+Math.sin(t)*w*.105,w/2+.014,0,0,t-Math.PI/2);}}bx(g,.12,.3,.02,'#e2d4b6',0,h*.42,w/2+.012);bx(g,.032,.24,.02,'#241f1c',0,h*.42,w/2+.02);return g;});
/* 橋の門：両がわの塔、れんがのアーチ、鉄をうった木のとびら */
const monB2f=(h=2)=>baked('monbf'+h,()=>{const g=new THREE.Group(),r=RN(61),c='#d8c8a8',T='#e2d4b6';for(const s of [-1,1]){const x=s*.87,H=h+.4;bx(g,.8,H,.8,c,x,H/2,0);bx(g,.88,.14,.88,'#b9a885',x,.07,0);ishiM(g,r,x,0,.8,H,.4,0,.9);for(const e of [-1,1])for(let y=.24;y<H-.1;y+=.12)bx(g,Math.round(y/.12)%2?.15:.1,.1,.04,T,x+e*.35,y,.395);bx(g,.96,.07,.96,T,x,H,0);for(let i=0;i<5;i++)bx(g,.07,.09,.09,'#b9a885',x-.32+i*.16,H-.075,.44);for(const o of [-.32,0,.32]){bx(g,.2,.2,.16,CB[Math.floor(r()*3)],x+o,H+.13,.36);bx(g,.23,.035,.2,T,x+o,H+.245,.36);}bx(g,.12,.3,.02,T,x,H*.6,.412);bx(g,.032,.24,.02,'#241f1c',x,H*.6,.42);}
 bx(g,1.0,h,.5,c,0,h/2,-.06);for(let y=1.4;y<h-.1;y+=.36)for(let i=0;i<4;i++)bx(g,.23,.05,.02,RB[i%3],-.36+i*.24,y,.2);bx(g,1.0,.06,.6,T,0,h-.02,0);for(let i=0;i<3;i++){bx(g,.2,.2,.14,CB[i],-.33+i*.33,h+.1,.2);bx(g,.23,.035,.18,T,-.33+i*.33,h+.215,.2);}
 bx(g,.66,.86,.04,'#1c1612',0,.43,.2);cy(g,.33,.33,.04,'#1c1612',0,.86,.2,Math.PI/2,0,0,14);for(let i=0;i<8;i++)bx(g,.074,.84-(i%2)*.0,.03,['#5e4028','#523722','#694830'][i%3],-.28+i*.08,.42,.215);for(let i=0;i<6;i++){const o=-.25+i*.1;bx(g,.09,.29*Math.sqrt(1-(o/.33)**2),.03,['#5e4028','#523722'][i%2],o,.84+.145*Math.sqrt(1-(o/.33)**2),.214);}bx(g,.02,1.1,.02,'#1c1612',0,.55,.232);for(const y of [.22,.52,.82]){bx(g,.62,.035,.014,'#3c3a3a',0,y,.236);for(let i=0;i<8;i++)bx(g,.022,.022,.02,'#6a6660',-.27+i*.077,y,.243);}
 for(let k=0;k<2;k++)for(let i=0;i<15;i++){const a=(i+.5)/15*Math.PI,R0=.36+k*.075;bx(g,.05,.066,.05,k?(i%2?T:'#b9a885'):RB[i%3],Math.cos(a)*R0,.86+Math.sin(a)*R0,.215,0,0,a-Math.PI/2);}for(const e of [-1,1])for(let i=0;i<7;i++)bx(g,.12,.115,.05,i%2?T:'#b9a885',e*.4,.06+i*.123,.215);return g;});
/* 石の家：しっくいの壁に、下の石づみ、よろい戸、1段ずつのかわら、日よけや小さなバルコニー（正面 +z） */
const ishif=(v=0)=>baked('ishif'+v,()=>{const g=new THREE.Group(),V=v%4,r=RN(V*37+13),c=['#ece0c8','#e0cda8','#d8c8b0','#f0e6d4'][V],rf=['#a5674c','#95594a','#ad7a5c','#9c6048'][V],h=[.8,1.15,.7,1.0][V],st=['#b9a885','#c8b793','#a99876'],W=['#4a6a78','#6a4a34','#5c7050','#7a4a3a'][V],up=h>.9;bx(g,1.0,h,.86,c,0,h/2,0);bx(g,1.05,.06,.91,'#b9a885',0,.03,0);
 for(let i=0;i<20;i++){const w=.1+r()*.1,y=.1+Math.floor(r()*3)*.085,e=i%4;e<3?bx(g,w,.075,.014,st[i%3],(r()-.5)*.86,y,.433):bx(g,.014,.075,w,st[i%3],(i%8<4?1:-1)*.503,y,(r()-.5)*.7);}
 for(const e of [-1,1])for(let y=.1;y<h-.04;y+=.13)bx(g,Math.round(y/.13)%2?.12:.08,.1,.02,st[1],e*(.5-.045),y,.434);if(up)bx(g,1.02,.03,.03,st[1],0,.6,.435);
 /* かわら：下から1段ずつ重ねる */const n=6,D=.55,H=.32;for(const s of [-1,1])for(let k=0;k<n;k++){const u=(k+.5)/n;const m=bx(g,1.2,.028,D/n*1.32,iroM(rf,[0,.03,-.02,.015,-.03,.02][(k+(s>0?0:2))%6]),0,h+.02+H*u,s*D*(1-u),s*Math.atan2(H,D));}for(let i=0;i<9;i++)for(const s of [1])bx(g,.024,.02,.62,iroM(rf,-.05),-.54+i*.135,h+.02+H/2+.018,s*D/2,s*Math.atan2(H,D));bx(g,1.22,.05,.09,iroM(rf,.05),0,h+H+.02,0);{const m=mesh(geo('ishT',()=>gableG(.98,.86,.27)),M(c,{side:THREE.DoubleSide}),0,h,0);g.add(m);}bx(g,1.18,.03,.03,'#6a4a30',0,h+.0,.55);
 /* とびらと窓 */bx(g,.28,.44,.02,st[1],-.22,.22,.434);cy(g,.14,.14,.02,st[1],-.22,.44,.434,Math.PI/2,0,0,10);for(let i=0;i<4;i++)bx(g,.052,.42,.02,iroM(W,(i%2)*.03),-.3+i*.055,.21,.446);cy(g,.11,.11,.02,W,-.22,.42,.446,Math.PI/2,0,0,10);bx(g,.32,.03,.1,st[2],-.22,.02,.48);
 for(const [x,y] of up?[[.22,.3],[-.22,h-.23],[.22,h-.23]]:[[.22,.42]]){bx(g,.21,.25,.02,st[1],x,y,.434);bx(g,.15,.19,.02,'#2a2624',x,y,.44);for(const e of [-1,1])bx(g,.075,.19,.016,W,x+e*.125,y,.455,0,e*-.5);bx(g,.25,.03,.07,st[1],x,y-.13,.455);}
 if(V===1){bx(g,.8,.03,.17,'#6a4a30',0,h-.4,.51);for(let i=0;i<9;i++)bx(g,.014,.12,.014,'#6a4a30',-.38+i*.095,h-.33,.59);bx(g,.8,.018,.022,'#6a4a30',0,h-.27,.59);}else if(V===3)for(let i=0;i<5;i++)bx(g,.075,.012,.24,i%2?'#e8dcc0':'#a8503a',.07+i*.075,.5,.53,.45);else for(let i=0;i<4;i++)sp(g,.028,['#5c7050','#6d8058'][i%2],.14+i*.05,(up?h-.36:.31),.47);return g;});
/* 円い屋根の教会：れんがのしま、柱つきの窓、のき、かわらの円屋根 */
const dokyof=()=>baked('dokyof',()=>{const g=new THREE.Group(),r=RN(53),c='#d0ab88',T='#d9caac',bi=(x,y,z,ry,w=.13,h=.34)=>{const q=new THREE.Group();bx(q,w+.05,h,.02,T,0,0,0);cy(q,w/2+.025,w/2+.025,.02,T,0,h/2,0,Math.PI/2,0,0,10);bx(q,w-.02,h,.02,'#2c2a30',0,0,.008);cy(q,w/2-.01,w/2-.01,.02,'#2c2a30',0,h/2,.008,Math.PI/2,0,0,10);bx(q,.014,h+.08,.02,T,0,.02,.014);place(q,x,y,z,ry);g.add(q);};
 bx(g,1.3,.9,1.3,c,0,.45,0);bx(g,.7,1.1,1.36,c,0,.55,0);bx(g,1.36,1.1,.7,c,0,.55,0);bx(g,1.42,.07,1.42,'#b9a885',0,.035,0);for(let y=.14;y<.88;y+=.12){bx(g,1.315,.035,1.315,y%.24<.12?T:'#c08a68',0,y,0);bx(g,.715,.035,1.375,y%.24<.12?T:'#c08a68',0,y,0);bx(g,1.375,.035,.715,y%.24<.12?T:'#c08a68',0,y,0);}
 bx(g,1.36,.05,1.36,T,0,.91,0);bx(g,.78,.05,1.42,T,0,1.11,0);bx(g,1.42,.05,.78,T,0,1.11,0);gable(g,1.4,.74,.2,'#9c6048',0,1.13,0);gable(g,1.4,.74,.2,'#9c6048',0,1.13,0,Math.PI/2);
 cy(g,.37,.37,.36,'#e4c4a0',0,1.36,0,0,0,0,16);for(let i=0;i<8;i++){const a=(i+.5)/8*Math.PI*2;bi(Math.sin(a)*.372,1.34,Math.cos(a)*.372,a,.1,.16);const b=i/8*Math.PI*2;cy(g,.022,.026,.34,T,Math.sin(b)*.385,1.36,Math.cos(b)*.385,0,0,0,6);}cy(g,.43,.4,.05,T,0,1.55,0,0,0,0,16);dome(g,0,1.57,0,.42,'#a5674c');for(let i=0;i<12;i++){const a=i/12*Math.PI*2;for(let k=0;k<4;k++){const u=(k+.5)/4*1.35;const m=bx(g,.02,.17,.02,'#8c5340',Math.sin(a)*Math.cos(u)*.424,1.57+Math.sin(u)*.424*.82,Math.cos(a)*Math.cos(u)*.424);m.rotation.set(-u,a,0,'YXZ');}}
 for(const s of [-1,1]){bi(s*.5,.52,.662,0);bi(.662*s,.52,.5,s*1.5708);bi(.692*s,.66,0,s*1.5708,.16,.4);}for(let i=0;i<11;i++){const a=(i+.5)/11*Math.PI;bx(g,.05,.07,.05,RB[i%3],Math.cos(a)*.18,.5+Math.sin(a)*.18,.69,0,0,a-Math.PI/2);}bx(g,.28,.5,.03,'#5a3a22',0,.25,.69);cy(g,.14,.14,.03,'#5a3a22',0,.5,.69,Math.PI/2,0,0,12);bx(g,.014,.6,.02,'#2a1c12',0,.3,.705);bx(g,.44,.05,.16,'#c8b793',0,.03,.76);bi(0,.86,.69,0,.12,.1);return g;});
/* かわいた丘の低い木と岩。at(r)=[x,y,z] */
function iwakusa(n,at,sd=91,s=1){return baked('iwk'+sd,()=>{const r=RN(sd),q=new THREE.Group(),I=()=>geo('ic1',()=>new THREE.IcosahedronGeometry(1,0));for(let i=0;i<n;i++){const [x,y,z]=at(r);if(i%5<2){const m=mesh(RK(),M(['#a8a08c','#958d79','#b5ac96'][i%3]),x,y+.05*s,z),k=(.8+r()*1.6)*s;m.scale.set(k,k*.6,k*.8);m.rotation.y=r()*6;q.add(m);}else for(let b=0;b<2;b++){const k=(.13+r()*.16)*s,m=mesh(I(),M(['#5f6c42','#6d7a4c','#56633e','#7c8354'][Math.floor(r()*4)]),x+b*k*1.2,y+k*.45,z+(r()-.5)*k);m.scale.set(k*1.2,k*.8,k);m.rotation.y=r()*6;q.add(m);}}return q;});}
'''
R("/* 横にたおす：",parts+"/* 横にたおす：")
# ---- 見本：アンティオキアの川岸（ant の base）。ほかの変化は、まだ古いまま
R("function antMachi(o={}){const g=new THREE.Group();const zw=-13;if(o.kawa!==false){","function antMachi(o={}){const g=new THREE.Group();const zw=-13;const kw=g.userData.kawa=new THREE.Group();g.add(kw);if(o.kawa!==false){")
R("w.position.set(0,.03,-8.6);g.add(w);const b=","w.position.set(0,.03,-8.6);kw.add(w);const b=")
R("place(b,-1.6,0,-8.7);g.add(b);}","place(b,-1.6,0,-8.7);kw.add(b);}")
R("c.position.set(0,0,zw-.4);c.rotation.x=.3;g.add(c);","c.position.set(0,0,zw-.4);c.rotation.x=.3;g.add(c);g.userData.oka=c;")
R("const mt=['#7d8062'","g.userData.yama=[];const mt=['#7d8062'")
R("x,h/2-.4,z);m.rotation.y=i;g.add(m);}","x,h/2-.4,z);m.rotation.y=i;g.add(m);g.userData.yama.push(m);}",s.count("x,h/2-.4,z);m.rotation.y=i;g.add(m);}"))
R("dome(g,0,1.43,0,.42,'#b86a48')","dome(g,0,1.43,0,.42,'#a5674c')")
R("if(i===8)continue;g.add(place(jouB(2,2.1),-17.6+i*2,0,zw));}g.add(place(monB2(2),-1.6,0,zw,0,1.15));for(let i=0;i<9;i++)if(i!==4)g.add(place(touB(3.1,1.1),-17.6+i*4,0,zw+.1));",
"if(i===8)continue;const x=-17.6+i*2;g.add(place((Math.abs(x)<9?jouBf:jouB)(2,2.1),x,0,zw));}g.add(place(monB2f(2),-1.6,0,zw,0,1.15));for(let i=0;i<9;i++)if(i!==4){const x=-17.6+i*4;g.add(place((Math.abs(x)<9?touBf:touB)(3.1,1.1),x,0,zw+.1));}")
R("if(rnd()<.2)continue;c.add(place(ishi((i+r*2)%4),-14.5","if(rnd()<.2)continue;c.add(place((r<2&&i>2&&i<10?ishif:ishi)((i+r*2)%4),-14.5")
R("c.add(place(dokyo(),3.2,0,-6.2,0,1.9));","c.add(place(dokyof(),3.2,0,-6.2,0,1.9));")
# 屋根がわら：あざやかすぎるオレンジをおさえる
R("r=['#b8603a','#a8523a','#c07048','#b8603a'][v%4],h=[.8,1.15,.7,1.0]","r=['#a5674c','#95594a','#ad7a5c','#9c6048'][v%4],h=[.8,1.15,.7,1.0]")
R(" p('base','boj',-.5,.5,HL-.8,1.62);p('base','tanj',.5,.45,HR+.8,1.5);p('base','ray',1.45,-.4,HR+.4,1.48);p('base','ps',-1.5,-.5,-.2);P.base.add(place(hata('bo'),-1.9,0,-1.2,.1,1.8));",
r""" p('base','boj',-.5,.5,HL-.8,1.62);p('base','tanj',.5,.45,HR+.8,1.5);p('base','ray',1.5,-.35,HR+.4,1.48);p('base','ps',-2.0,-.3,-.35);P.base.add(place(hata('bo'),-2.45,0,-1.0,.1,1.8));
 /* 川岸：かわいた草地、門へ行く土の道、石のアーチ橋、流れる川。町の丘には岩と低い木 */
 const NEW=[],GC='#929a67';{const q=new THREE.Group();g.add(q);NEW.push(q);const x1=-1.6,z1=-5.0,x0=1.15,z0=2.4,an=Math.atan2(x0-x1,z0-z1),Ld=Math.hypot(x0-x1,z0-z1),mx=z=>x1+(x0-x1)*(z-z1)/(z0-z1),miti=(x,z)=>z>z1-.5&&Math.abs(x-mx(z))<.74;
  kusaji(q,GC,{gap:(x,z)=>miti(x,z)||z<-5.6,z0:2.2,z1:-5.6,sd:151,tc:'#b39f6e',np:120,n:270,ni:50,nr:9,cs:['#a3ae70','#b5b578','#93a064','#c2b87e'],hana:['#e8dcb0','#d8c070'],s:1.3});
  const G=tutimiti(q,0,0,-Ld,1.05,'#b7a47a',{gc:GC,W1:1.35,sd:223,wr:.2,cs:['#a3ae70','#b5b578','#c2b87e']});G.position.set(x0,0,z0);G.rotation.y=an;
  const w=mizuK(80,5.3,0,.03,-8.55);w.userData.iro('#3c6f74','#5d9093','#9fc2bd','#f2fbf6',.24,2.5);q.add(w);const no=x=>Math.abs(x+1.6)<1.15;kisi(q,-6.25,1,GC,{sd:31,gap:no});kisi(q,-10.85,-1,GC,{sd:37,gap:no});q.add(place(isibasi(-5.05,-12.7,1.5,.92,[[-7.1,.5],[-8.8,.68],[-10.5,.5]]),-1.6,0,0));
  q.add(asi(46,r=>{let x;do{x=(r()*2-1)*6.5;}while(no(x)||Math.sin(x*1.7)<-.1);return[x,-6.0-r()*.42];},15));q.add(asi(36,r=>{let x;do{x=(r()*2-1)*9;}while(no(x)||Math.sin(x*1.3+2)<0);return[x,-10.75-r()*.3];},19));
  /* 城壁の下 */q.add(kusaT(110,r=>{let x;do{x=(r()*2-1)*9;}while(no(x));return[x,-11.4-r()*1.2];},{s:2.0,sd:57,cs:['#a3ae70','#b5b578','#93a064','#c2b87e']}),iwakusa(30,r=>{let x;do{x=(r()*2-1)*9;}while(no(x));return[x,0,-12.3-r()*.3];},93,.8));
  /* 町のうしろの丘 */mc.updateMatrixWorld(true);const yr=new THREE.Raycaster(),dn=V3(0,-1,0);q.add(iwakusa(150,r=>{for(;;){const x=-15+r()*30,z=-33.3+r()*9;yr.set(V3(x,40,z),dn);const h=yr.intersectObjects(mc.userData.yama)[0];if(h&&h.point.y>(-13.4-z)*.31+.35)return[x,h.point.y-.05,z];}},97,.85));
  /* 町の中の地面：木と、土の色のむら */const c=new THREE.Group();mc.userData.oka.add(c);NEW.push(c);const r=RN(63),t=new THREE.Group();for(let i=0;i<150;i++){const m=mesh(HX8(),M(['#92875f','#9d9068','#868455','#7d8351'][i%4]),(r()*2-1)*13,.01+i*.0003,-1-r()*18);m.scale.set(1.2+r()*2.4,1,.8+r()*1.2);t.add(m);}{const m=new THREE.Mesh(bakeG(t),VCM);m.receiveShadow=true;c.add(m);}}
 dayN(g,sun);""")
R("return scRet({g,api,fog:['#e8e2c4',24,95],cams,on(v){const k=P[v]?v:'base';for(const q in P)vis(P[q],q===k);","return scRet({g,api,fog:['#e8e2c4',24,95],cams,on(v){const k=P[v]?v:'base';for(const q in P)vis(P[q],q===k);const nw=k==='base';g.userData.day=nw?1:0;vis(mc.userData.kawa,!nw);NEW.forEach(q=>vis(q,nw));")
open(p,'w',encoding='utf-8').write(s)
