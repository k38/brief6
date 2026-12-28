# ちらつき（同じ面の重なり）さがし：奥ゆきの計算（near）だけを少しずつ変えて撮り、色が大きく変わる点の数を数える。
# 使い方: python3 tests/tiratuki.py [場面,変化 …]   dev で http.server 8765 を動かしておく
import asyncio,sys
from playwright.async_api import async_playwright
JS="""([k,v])=>{const E=x=>(0,eval)(x);window.__show(k,v);window.__fin();window.__raf=1;
 const Q=window.__kiki(),ren=Q.ren,cam=Q.cam,sc=Q.scene,g=ren.getContext(),w=g.drawingBufferWidth,h=g.drawingBufferHeight,S=[];
 if(cam.position.length()>500)return 0;const p=cam.position.clone();
 const N0=cam.near;for(const d of [1,1.07,1.19,.93]){cam.near=N0*d;cam.updateProjectionMatrix();ren.render(sc,cam);const b=new Uint8Array(w*h*4);g.readPixels(0,0,w,h,g.RGBA,g.UNSIGNED_BYTE,b);S.push(b);}
 cam.near=N0;cam.updateProjectionMatrix();let n=0,X=0,Y=0;for(let i=0;i<w*h;i++){let m=0;for(let a=1;a<4;a++){const j=i*4;m=Math.max(m,Math.abs(S[a][j]-S[a-1][j])+Math.abs(S[a][j+1]-S[a-1][j+1])+Math.abs(S[a][j+2]-S[a-1][j+2]));}if(m>24){n++;X+=i%w;Y+=h-1-Math.floor(i/w);}}
 return [n,n?Math.round(X/n/w*100):0,n?Math.round(Y/n/h*100):0];}"""
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    pg=await b.new_page(viewport={'width':375,'height':595});pg.on('pageerror',lambda e:print('ERR',e))
    await pg.goto('http://localhost:8765/test.html');await pg.wait_for_timeout(3000)
    L=[a.split(',') for a in sys.argv[1:]] or await pg.evaluate("()=>{const r=[];for(const k in __scenes){}return r}")
    if not L:
      L=[l.split()[:2] for l in open('/tmp/all.txt') if '[' in l]
    R=[]
    for k,v in L:
      try:R.append((await pg.evaluate(JS,[k,v]),k,v))
      except Exception as e:print('NG',k,v,str(e)[:160])
    R=[r for r in R if r[0]];R.sort(key=lambda r:-r[0][0])
    for r in R[:40]:print(r[1],r[2],r[0])
asyncio.run(main())
