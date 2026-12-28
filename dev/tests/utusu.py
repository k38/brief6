"""場面を iPhone 13 mini の大きさで撮り、描く量も出す（375×595、2倍）
使い方（dev で python3 -m http.server 8765 を起動してから）:
  python3 tests/utusu.py 場面,変化 場面,変化 …      # /tmp/v_場面_変化.png
  python3 tests/utusu.py --all                       # 台本で使う全部の場面
  PORT=8766 python3 tests/utusu.py …                 # 別のサーバー
出力の [回数, 三角形] は、描画回数と三角形の数。めやす：150回・10万まで（iPhone 13 mini で確認ずみの範囲）
"""
import asyncio,os,re,sys
from playwright.async_api import async_playwright
PORT=os.environ.get('PORT','8765')
def zenbu():
  s=open('src.html').read();o=[]
  for k in re.findall(r"bg:'([a-z0-9]+(?::[A-Za-z0-9]+)?)'",s):
    a=(k.split(':')+['base'])[:2]
    if a[0]!='map' and a not in o:o.append(a)
  return o
async def main():
  L=zenbu() if '--all' in sys.argv else [a.split(',') for a in sys.argv[1:]]
  async with async_playwright() as p:
    b=await p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    pg=await b.new_page(viewport={'width':375,'height':595},device_scale_factor=2);pg.on('pageerror',lambda e:print('ERR',e))
    h=open('test.html').read();m=re.search(r'([A-Za-z_]\w*)=new THREE\.WebGLRenderer',h)
    async def ok(route):
      await route.fulfill(body=h.replace('window.__gal=()=>','window.__inf=()=>[%s.info.render.calls,%s.info.render.triangles];window.__gal=()=>'%(m[1],m[1]),1),content_type='text/html; charset=utf-8')
    if m: await pg.route('**/test.html',ok)
    await pg.goto(f'http://localhost:{PORT}/test.html');await pg.wait_for_timeout(3500)
    await pg.evaluate("()=>document.querySelector('#title').classList.remove('on')")
    for k,v in L:
      await pg.evaluate("([k,v])=>{window.__show(k,v);window.__fin();}",[k,v]);await pg.wait_for_timeout(1500);await pg.screenshot(path=f'/tmp/v_{k}_{v}.png')
      print(k,v,await pg.evaluate("()=>window.__inf?__inf():''"))
    await b.close()
asyncio.run(main())
