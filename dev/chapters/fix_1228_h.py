# 12/28 23:39 第2章を、ボエモンの側から遊ぶ形に作り直す（kmさん）。当てるのは1回だけ
import os,re
D=os.path.dirname(os.path.abspath(__file__));P=os.path.join(D,'..','src.html');s=open(P,encoding='utf-8').read()
B=lambda n:open(os.path.join(D,'b7',n),encoding='utf-8').read()
def R(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:90]);s=s.replace(a,b)
def cut(a,b,new):
    global s
    assert s.count(a)==1,(s.count(a),a);i=s.index(a);j=s.index(b,i+1);s=s[:i]+new+s[j:]
# 場面
R("const P=PH(g,['base','tani','otori','toru','sima','uma'])","const P=PH(g,['base','tani','otori','toru','sima','uma','kuruma','soto','yumi'])")
R(" const ya=yaTaba(P.uma,14",B('tes.js')+" const ya=yaTaba(P.uma,14")
R("uma:[0,.9,-2.2,.2,1.7,6.8]};return scRet({g,","uma:[0,.9,-2.2,.2,1.7,6.8],kuruma:[0,.75,-2.6,.45,2.0,7.2],soto:[0,1.05,-1.6,-.35,1.05,6.2],yumi:[0,.85,-1.2,.3,1.15,5.8]};return scRet({g,api,")
R("n==='base'||n==='uma'?[5,.4]","n==='base'||n==='uma'||n==='kuruma'?[5,.4]")
R("if(P.uma.visible)ya((t*.45)%1.15);","if(P.uma.visible)ya((t*.45)%1.15);if(P.yumi.visible)ya2((t*.45)%1.15);")
R("sima=川の中州のボエモン uma=せまい","sima=川の中州のボエモン kuruma=騎士の側から見た車（作業） soto=町の外の陣 yumi=矢を受ける騎士たち uma=せまい")
i=s.index('function scTes()');j=s.index("on(v){const m=P[v]?v:'base';",i);k=j+len("on(v){const m=P[v]?v:'base';");s=s[:k]+"if(m==='kuruma')api.reset();"+s[k:]
# 台本・作業・戦い
cut("const CH2=[","const CH3=[",B('story.js'))
cut("/* 第2章の作業：おとりの旗 */","/* 第3章の作業",B('work.js'))
cut("/* ---------- 第2章 ラリッサ","/* ---------- 第5章 ニカイア",B('battle.js'))
R("pop(o,o.side==='r'?'かけつけた！':'打って出た！','s');return true;","pop(o,o.popT||(o.side==='r'?'かけつけた！':'打って出た！'),'s');return true;")
R("if(BD.esc&&!F.rout){for(const u of U.filter(u=>u.ref","if(BD.esc&&(!BD.escW||F.cart)&&!F.rout){for(const u of U.filter(u=>u.ref")
cut(" larissa:{id:'larissa'"," nikaia:{id:'nikaia'",""" larissa:{id:'larissa',pside:'ボエモンの隊',name:'ラリッサの戦い',era:'1083年',par:7,map:MAPLA,pre:B2,units:mkUnitsLA,decor:decorLA,onTurn:turnLA,onGoal:goalLA,strip:true,gcol:'#90915f',needCapt:true,flee:true,minR:.15,winH:'引きあげた',eauraT:'大将のはげまし',
  vipAt:'~',onVip:onVip2,esc:2,escW:true,escLose:'陣の仲間を、にがしきれなかった',vipLose:'陣の仲間を、にがしきれなかった',vipHist:'皇帝が陣をうばったとき、のこっていたのは歩兵たちだった。多くの兵が、命を落としたり、とらえられたりした。',fallT:ESC2,duel:[['alx','hero',DU2]],
  tn:{P:'野',o:'しめった草地',F:'林',d:'草の深い所',I:'ノルマン軍の陣',z:'谷の入り口',u:'西への道'},tx:{z:'ここまで旗を追う',I:'わたしたちの陣',u:'ギリシアの西へもどる道',d:'おくが見えにくい'},top:{P:['#989864','#949460'],o:['#768256','#727f54'],F:['#677a47','#6b7e4b'],I:['#c89a88','#c29482'],d:['#73824f','#6f7e4b'],z:['#e8c878','#e2c272'],u:['#a8987a','#a29274']},
  note:'皇帝の旗が、谷のほうへにげていく。どれか1部隊が、<b>谷の入り口</b>（黄色いマス）に着くまで追いかけよう。騎士は、<b>3マス以上走ってから攻める</b>と「突撃」になって、強くなる（攻+3）。前にいる歩兵を突撃でくずして、道を開こう。',
  goal:['旗を追って、谷の入り口に着く','ボエモン（金の輪）が退く'],
  note2:'武器のない仲間が<b>3部隊</b>、陣からにげてくる。左の「<b>西への道</b>」まで行かせよう。騎士は、仲間と敵のあいだに立って、道を守ろう。',goal2:['陣の仲間の2部隊が、「西への道」に着く','仲間の2部隊がやられる、またはボエモン（金の輪）が退く'],
  fail:{unrest:{title:'騎士がのこらなかった',msg:'仲間はにげられたが、戦える騎士が、ほとんどのこらなかった。',hist:'ボエモンは、陣をうばわれたあとも騎士をまとめ、つぎの日も戦ってから、西へ引きあげた。',lines:[{bg:'tes:soto',tag:['','ラリッサの近く'],sp:'boemon',t:'……これでは、国へ帰る道も守れない。'}]},senate:{title:'帰り道をふさがれた',msg:'戦いが長引くあいだに、皇帝の軍がまわりこみ、西への道をふさいでしまった。',hist:'皇帝は、つぎの日、ボエモンの軍をせまい谷で待っていた。',lines:[{bg:'tes:soto',tag:['','ラリッサの近く'],sp:'kishi_n',t:'だめです、もう道がありません……。'}]}}},
""")
# 目標が変わったことを、もう一度カードで見せる
R("await wait(500);await talk(MOD2);S.busy=false;","await wait(500);await talk(MOD2);await card('<h2>目標が変わった</h2><div class=\"gl\"><b class=\"w\">目標</b><span>'+BD.goal2[0]+'</span></div><div class=\"gl\"><b class=\"l\">敗北</b><span>'+BD.goal2[1]+'</span></div><p class=\"sm\">'+BD.note2+'</p>',[['もどる','ok']]);S.busy=false;")
cut(" larissa:'はじめのターンで"," nikaia:'","\u0020larissa:'まず騎士の突撃で、道をふさぐ歩兵をくずし、谷の入り口へ進もう。騎士を1、2部隊、陣の近くにのこしておくと、あとで仲間を守りやすい。仲間がにげてきたら、毎ターン左へ歩かせよう。',\n")
R("function goalCard(bt){const g=BD.goal;","function goalCard(bt){const g2=F.cart&&BD.goal2,g=g2||BD.goal,NT=g2?BD.note2:BD.note;")
R("${BD.note?'<p class=\"sm\">'+BD.note+'</p>':''}<p class=\"sm\">指揮点","${NT?'<p class=\"sm\">'+NT+'</p>':''}<p class=\"sm\">指揮点")
# 記録
R("did:'アレクシオスは、皇帝の旗をおとりにしてボエモンをさそい出し、からになった陣をうばって、ラリッサの町を助けた。'","did:'ボエモンは2度つづけて皇帝をやぶり、ラリッサの町をかこんだ。けれども、皇帝の旗を追いかけているあいだに陣をうばわれ、のこった仲間をつれて引きあげた。'")
R("learn:'正面から勝てない相手にも、勝つ方法はある。アレクシオスは、相手がいちばんほしがるものを見せて動かし、強い騎士ではなく馬をねらった。そして最後は、手紙とお金で、相手の軍をばらばらにした。'","learn:'戦いに強くても、ほしいものだけを見ていると、だまされる。アレクシオスは、ボエモンがいちばんほしがる旗を見せて動かし、強い騎士ではなく馬をねらった。そして最後は、手紙とお金で、軍をばらばらにした。'")
R("n:'車と鉄のびし',img:'tes'","n:'車と鉄のびし',img:'tes:kuruma'");R("n:'ラリッサをかこむ',img:'lar'","n:'ラリッサをかこむ',img:'tes:soto'");R("n:'馬を射よ',img:'tes:uma'","n:'馬を射よ',img:'tes:yumi'")
open(P,'w',encoding='utf-8').write(s)
