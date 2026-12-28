/* ---------- 第2章 ラリッサ：皇帝の旗を追ったあと、うばわれた陣から仲間をにがす（ボエモンの側） ---------- */
const MAPLA=['FPzzzPFF','PPPPPPPF','PPPPPPPd','uPPPPPdd','uoPPPPdd','ooPPPPdd','oPPPPPPd','PPPPPPPF','PPPPPIIF','FPPPPIIF'];
function mkUnitsLA(){
 const R=o=>bu(Object.assign({side:'r'},o)),E=o=>bu(Object.assign({side:'e',ban:'bz'},o)),K=(id,sk,col,x,y)=>R({id,name:'ノルマンの騎士',sk,cav:1,lan:1,col,x,y,mhp:26,atk:9,def:5,mov:5});
 const a=[R({id:'hero',name:'ボエモン',sk:'boh',cav:1,lan:1,ld:1,big:1,deco:1,col:'white',ban:'bo',x:3,y:7,mhp:40,atk:11,def:6,mov:5}),R({id:'br',name:'ブリエンヌ伯',sk:'bri',cav:1,lan:1,big:1,col:'grey',ban:'ro',x:4,y:7,mhp:30,atk:9,def:5,mov:5}),K('k1','nk','bay',2,7),K('k2','nk2','black',5,7),K('k3','nk3','chest',3,8),
  E({id:'mel',name:'皇帝の旗の隊',sk:'mel',cav:1,col:'white',deco:1,big:1,x:3,y:3,mhp:44,atk:7,def:7,mov:3,mode:'goal',goal:[3,0]}),E({id:'i1',name:'帝国の歩兵',sk:'by',ban:null,x:2,y:4,mhp:20,atk:7,def:4,mov:3,mode:'atk'}),E({id:'i2',name:'帝国の歩兵',sk:'by2',ban:null,x:4,y:4,mhp:20,atk:7,def:4,mov:3,mode:'atk'}),E({id:'a1',name:'帝国の弓兵',sk:'ba',ban:null,x:5,y:3,mhp:16,atk:6,def:3,mov:3,mode:'goal',goal:[4,0]}),E({id:'tk2',name:'騎馬の弓兵',sk:'tk',ban:'se',cav:1,col:'bay',x:1,y:3,mhp:16,atk:6,def:3,mov:5,mode:'kite'})];
 a.forEach(u=>{u.hp=u.mhp;u.done=false;u.gone=false;});return a;
}
/* 戦いのとちゅうで、ほかの場面を見せて、また戦いの画面へもどる */
async function midScene(lines){$('#battle').classList.remove('on');U.forEach(u=>u.bar&&(u.bar.style.display='none'));await talk(lines);const fd=$('#fade');if(!reduce){fd.classList.add('on');await wait(700);}LBGM='';show('battle_'+BD.id);bgmSet('battle');$('#battle').classList.add('on');U.forEach(u=>u.bar&&(u.bar.style.display=''));render();fd.classList.remove('on');await wait(reduce?50:600);}
async function onVip2(){S.busy=true;const m=U.find(u=>u.id==='mel');if(m&&!m.gone){pop(m,'谷へにげこんだ','s');await leaveU(m);}
 await midScene(MID2);
 for(let x=2;x<5;x++)setTile(x,0,'P');
 const E=o=>Object.assign({side:'e',pila:0,shield:false,mode:'atk',popT:'あらわれた！'},o),N=(id,name,sk,x,y,o={})=>Object.assign({id,name,sk,side:'r',ban:null,pila:0,shield:false,x,y,mhp:20,atk:0,def:3,mov:3,noatk:1,ref:1,popT:'にげてきた！'},o),AL=[[4,6],[3,7],[2,8],[3,9],[4,9],[2,7],[5,7]];
 spawnU(N('n1','陣の番をした歩兵','ns',4,7),AL);spawnU(N('n2','けがをした兵','pb',4,8,{mov:2}),AL);spawnU(N('n3','馬の世話をする者','ps',3,8,{mhp:16}),AL);
 spawnU(E({id:'alx',name:'アレクシオス',sk:'alx',cav:1,ld:1,big:1,deco:1,ban:'bz',col:'white',x:6,y:8,mhp:44,atk:9,def:7,mov:4,mode:'hold'}),[[6,9],[5,9]]);spawnU(E({id:'c1',name:'帝国の騎兵',sk:'byc',cav:1,ban:'bz',col:'bay',x:7,y:5,mhp:22,atk:8,def:4,mov:4}),[[7,4],[6,5]]);spawnU(E({id:'c2',name:'帝国の騎兵',sk:'byc',cav:1,ban:null,col:'black',x:7,y:6,mhp:22,atk:8,def:4,mov:4}),[[7,7],[6,6]]);spawnU(E({id:'z1',name:'帝国の歩兵',sk:'by',x:5,y:9,ban:null,mhp:20,atk:7,def:4,mov:3}),[[6,9],[5,8]]);
 await wait(500);await talk(MOD2);S.busy=false;render();drawHL();}
async function turnLA(){const t=F.turn,d=F.cart?t-F.cart:0;S.busy=true;
 if(t===2&&!F.cart)await talk(T2A);if(t===6&&!F.cart){F.cart=t;await onVip2();S.busy=false;return;}
 const E=(id,name,sk,x,y,o={})=>Object.assign({id,name,sk,side:'e',cav:1,ban:null,col:HC[t%5],x,y,pila:0,shield:false,mhp:20,atk:8,def:4,mov:4,mode:'atk',popT:'あらわれた！'},o),T=(id,x,y)=>E(id,'騎馬の弓兵','tk',x,y,{ban:'se',mhp:14,atk:6,def:2,mov:5,mode:'kite'});
 if(d===1){spawnU(T('t1',7,4),[[7,3],[6,4]]);spawnU(T('t3',7,2),[[6,2],[6,3]]);}
 if(d===2){spawnU(E('c3','帝国の騎兵','byc',7,6),[[7,7],[7,5]]);spawnU(E('z2','帝国の歩兵','by2',5,9,{cav:0,mov:3}),[[6,9],[5,8]]);}
 if(d>=3&&d<=12){spawnU(E('w'+t,'帝国の騎兵','byc',7,6),[[7,5],[7,7],[7,4]]);if(d%2===1)spawnU(T('q'+t,7,3),[[7,4],[7,2]]);}
 S.busy=false;render();}
async function goalLA(e){pop(e,'谷へにげた','s');await leaveU(e);}
function decorLA(g){const np=o=>o.traverse(q=>q.userData.noPick=1),ad=(o,x,y,z,r=0,s=1)=>{place(o,x,y,z,r,s);np(o);g.add(o);return o;};
 for(let i=0;i<40;i++){const s=i%2?1:-1;ad(rnd()<.2?pine(rr(1.2,1.8)):zoki(rr(1.2,1.9)),s*rr(W/2+.8,W/2+8),0,rr(-H/2-3,H/2+2));}
 for(let y=0;y<H;y++)for(let x=0;x<W;x++){const c=MAP[y][x],p=wp(x,y);if(c==='d'&&rnd()<.8)for(let k=0;k<5;k++){const m=mesh(cone(.022,.26,4),M('#7a8a44'),p.x+rr(-.42,.42),.11,p.z+rr(-.42,.42),false);np(m);g.add(m);}if(c==='o')for(let k=0;k<4;k++){const m=mesh(cone(.02,.24,4),M('#8a9a4a'),p.x+rr(-.4,.4),.1,p.z+rr(-.4,.4),false);np(m);g.add(m);}}
 /* 手前：ノルマン軍の陣 */for(const [x,z,c] of [[1.0,.55,'#a89a7a'],[2.1,.7,'#b03028'],[3.2,.6,'#2f5a9a'],[.1,1.0,'#a89a7a'],[4.3,.9,'#a89a7a'],[-1.0,.95,'#b03028']])ad(tento('#d8ccb0',c),x,0,H/2+z,0,.8);for(const x of [1.55,2.65])ad(hata('bo'),x,0,H/2+.15,0,1.2);
 /* むこう：オオカミの口の谷 */for(const s of [-1,1]){hillAt(g,s*3.9-.5,-H/2-1.9,2.3,1.9,'#868c54',.85);hillAt(g,s*6.6-.5,-H/2-3.4,3.4,3.0,'#7c8450',.8);hillAt(g,s*3.4-.5,-H/2-5.4,2.7,2.8,'#767e4c',.8);}{const m=mesh(new THREE.PlaneGeometry(2.6,6).rotateX(-Math.PI/2),M('#a8976c'),-.5,.004,-H/2-3,false);np(m);g.add(m);}for(let i=0;i<22;i++){const s=i%2?1:-1,r=rr(.1,.24),m=mesh(geo('rkL'+(i%3),()=>new THREE.DodecahedronGeometry(1,0)),M(['#8f8a78','#a09a86','#7e7a6a'][i%3]),-.5+s*rr(1.35,1.9),r*.5,-H/2-.45-Math.floor(i/2)*.42);m.scale.setScalar(r);m.rotation.y=rr(0,6);np(m);g.add(m);}}
