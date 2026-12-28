/* ---------- 第5章 ニカイア：南の門へ走るスルタンの軍を、おし返す（十字軍の側。上が北） ---------- */
const MAPNK=['QQQGGQQQ','RPBBBBPP','RPPooPPP','RRPPPPPP','RPPPPPFP','PPPPPPPP','PFPPPPPP','FPPPPPPF','PPPPPPPP','HHPPPPHH'];
function mkUnitsNK(){const S=Math.PI;
 const R=o=>bu(Object.assign({side:'r',ban:null,face:S},o)),E=o=>bu(Object.assign({side:'e',ban:null,face:0,cav:1},o)),T=(id,col,x,y)=>E({id,name:'騎馬の弓兵',sk:'tk',col,x,y,mhp:15,atk:6,def:2,mov:5,mode:'kite'}),L=(id,col,x,y,gx)=>E({id,name:'門へ走る騎馬兵',sk:'tk0',col,x,y,mhp:20,atk:8,def:4,mov:4,mode:'goal',goal:[gx,1]});
 const a=[R({id:'hero',name:'ボエモン',sk:'bohl',cav:1,lan:1,ld:1,big:1,deco:1,ban:'bo',col:'white',x:7,y:3,mhp:38,atk:10,def:6,mov:5}),R({id:'ta',name:'タンクレード',sk:'tan',cav:1,lan:1,big:1,ban:'#2a7a4a',col:'bay',x:7,y:2,mhp:30,atk:9,def:5,mov:5}),R({id:'k1',name:'ノルマンの騎士',sk:'nk',cav:1,lan:1,col:'dun',x:7,y:4,mhp:26,atk:9,def:5,mov:5}),
  R({id:'ra',name:'レーモン',sk:'ray2',big:1,ban:'#c8302a',x:3,y:3,mhp:32,atk:9,def:6,mov:3}),R({id:'i1',name:'レーモンの歩兵',sk:'ps',x:2,y:3,mhp:24,atk:8,def:5,mov:3}),R({id:'i2',name:'レーモンの歩兵',sk:'pb',x:5,y:3,mhp:24,atk:8,def:5,mov:3}),R({id:'x1',name:'弩の兵',sk:'gen',x:4,y:2,mhp:20,atk:7,def:3,mov:3,pila:6,sling:true}),
  L('g1','bay',2,7,2),L('g2','chest',5,7,5),L('g3','black',4,8,4),T('t1','dun',3,6),T('t2','grey',6,7),
  E({id:'em',name:'スルタンの将軍',sk:'emr',big:1,deco:1,col:'black',x:2,y:9,mhp:28,atk:9,def:5,mov:4,mode:'wait'}),E({id:'ki',name:'クルチ・アルスラーン',sk:'kil',ld:1,big:1,deco:1,ridge:1,ban:'se',col:'white',x:3,y:9,mhp:36,atk:9,def:5,mov:4,mode:'wait'})];
 a.forEach(u=>{u.hp=u.mhp;u.done=false;u.gone=false;});return a;
}
async function turnNK(){const t=F.turn,S0=Math.PI;S.busy=true;
 const E=(id,name,sk,x,y,o={})=>Object.assign({id,name,sk,side:'e',cav:1,ban:null,face:0,col:HC[(t+x)%5],x,y,pila:0,shield:false,popT:'山からおりてきた！',mhp:20,atk:8,def:4,mov:4,mode:'atk'},o),AL=[[3,8],[5,8],[2,8],[4,9],[5,9]];
 if(t===2){spawnU(E('a1','騎馬の槍兵','tk0',3,8),AL);spawnU(E('t3','騎馬の弓兵','tk',5,9,{mhp:15,atk:6,def:2,mov:5,mode:'kite'}),AL);}
 if(t===3){await talk(T5A);const G=o=>Object.assign({side:'r',cav:1,lan:1,ban:null,pila:0,face:S0},o);spawnU(G({id:'go',name:'ゴドフロワ',sk:'god2',big:1,deco:1,ban:'#c8a03a',col:'grey',x:7,y:5,mhp:32,atk:9,def:5,mov:4}),[[7,4],[7,6],[6,5]]);spawnU(G({id:'h1',name:'ゴドフロワの騎士',sk:'pk',col:'bay',x:7,y:6,mhp:26,atk:9,def:5,mov:4}),[[7,5],[7,4],[6,6]]);}
 if(t===4){await talk(T5B);for(const [id,g] of [['ki',4],['em',3]]){const u=U.find(u=>u.id===id);if(u&&!u.gone){u.mode='goal';u.goal=[g,1];pop(u,'門へ！','s');}}spawnU(E('g4','門へ走る騎馬兵','tk0',5,9,{mode:'goal',goal:[5,1]}),AL);}
 if(t>=6&&t<=20){spawnU(E('w'+t,'門へ走る騎馬兵','tk0',t%2?2:5,9,{mode:'goal',goal:[t%2?2:5,1]}),AL);}
 S.busy=false;render();}
function decorNK(g){const np=o=>o.traverse(q=>q.userData.noPick=1),ad=(o,x,y,z,r=0,s=1)=>{place(o,x,y,z,r,s);np(o);g.add(o);return o;};
 for(let i=0;i<30;i++){const s=i%2?1:-1,z=rr(s<0?1:-H/2+3,H/2+3);ad(rnd()<.35?pine(rr(1.2,1.8)):zoki(rr(1.2,1.9)),s*rr(W/2+.8,W/2+8),0,z);}
 {const w=water(16,26,'#4a90b8');w.position.set(-W/2-7.45,.03,-H/2-4);np(w);g.add(w);}
 const z0=-H/2+.5;for(let i=-3;i<=11;i++){if(i===3||i===4)continue;ad(jouB(1,1.7),i-3.5,0,z0);}ad(monB2(2),0,0,z0);for(const x of [-7,-3.9,-1.6,1.6,3.9,7])ad(touB(2.5,.95),x,0,z0-.1);
 for(let i=0;i<17;i++)ad(ishi(i%4),-6+(i%6)*2.4+rr(-.3,.3),0,z0-1.9-Math.floor(i/6)*2.0,rr(-.3,.3),1.15);ad(dokyo(),1.4,0,z0-4.6,0,1.5);ad(hata('se',0,1),-1.0,1.6,z0-.6,0,1.1);ad(hata('se',0,1),1.0,1.6,z0-.6,0,1.1);
 for(const [x,z,c] of [[5.4,-3.2,'#c8a03a'],[6.4,-1.9,'#c8a03a'],[7.4,-3.6,'#2f5a9a'],[5.9,-4.4,'#b03028']])ad(tento('#e0d4b8',c),x,0,z,0,1.0);
 for(let y=0;y<H;y++)for(let x=0;x<W;x++){const c=MAP[y][x],p=wp(x,y);if(c==='o')for(let k=0;k<3;k++){const b=mesh(box(.2,.14,.16),M('#8a6238'),p.x+rr(-.28,.28),.1,p.z+rr(-.28,.28));b.rotation.y=rnd()*3;np(b);g.add(b);}}
 for(const s of [-1,1]){hillAt(g,s*6.2,H/2+.6,3.4,2.0,'#8c9656',1);hillAt(g,s*3.6,H/2+3.2,2.6,1.3,'#94a05a',.8);}}
