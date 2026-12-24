# 章を足すときの共通の道具。使い方は ch2.py を見る（dev/ で python3 chapters/chN.py。同じものを2回実行しない）
F='src.html';s=open(F,encoding='utf-8').read()
def chk(a):
    assert s.count(a)==1,(s.count(a),a[:90])
def aft(a,new):
    global s
    chk(a);s=s.replace(a,a+new)
def bef(a,new):
    global s
    chk(a);s=s.replace(a,new+a)
def rep(a,b):
    global s
    chk(a);s=s.replace(a,b)
def people(new): bef("\n};\n/* 関係図。",",\n"+new)
def chart(new): bef("\n];\nconst EVENTS=[",",\n"+new)
def events(new):
    global s
    i=s.index("const EVENTS=[");j=s.index("\n];",i);s=s[:j]+",\n"+new+s[j:]
def yomi(new): rep("/*YOMI*/'"," "+new+"/*YOMI*/'")
def kn(new): bef("\n};\nfor(const k of ['nk'",",\n"+new)          # KN 鎖かたびらの人
def nb(new): bef("};\nconst ON={",",\n "+new)                      # NB 王・貴族
def on(new): bef("};\nconst HT_={",",\n "+new)                     # ON 女の人
def ht(new): bef("};\nconst SP_={",",\n "+new)                     # HT_ 町や村の人
def por(new,names):                                                # 立ち絵と名前
    bef("\n};\nconst NAMES={",",\n"+new);bef("};/*NAMES*/",","+names)
def scene(code,names): bef("function scVoid(){",code+"\n");bef("};/*SCN*/",","+names)
def mapv(R='',labels='',cam='',pan='',tex=''):                     # 地図：矢印など、名前、カメラ、動き、色分け
    if R:bef(" const L=(t,lon,lat",R+"\n")
    if labels:bef("];/*LABELS*/",",\n  "+labels)
    if cam:bef("};/*CAM*/",","+cam)
    if pan:bef("};/*PAN*/",","+pan)
    if tex:bef("};/*TEXV*/",","+tex)
def story(code): bef("/* 絵：野を上から見た図 */",code+"\n")
def works(code): bef("const DIRS=[[1,0]",code+"\n")
def battle(code,data,lose): 
    bef("/*BATTLE_CODE*/",code+"\n");bef("\n};\nconst FAIL={",",\n"+data);bef("};/*LOSETIP*/",",\n "+lose)
def chapter(prev_next,new): rep(prev_next+"（準備中）'}",prev_next+"'},\n "+new)
def save():
    open(F,'w',encoding='utf-8').write(s)
