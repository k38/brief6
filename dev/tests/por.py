"""立ち絵を大きく見る：python3 tests/por.py boemon,alexios → /tmp/por.png"""
import asyncio,sys,re
from playwright.async_api import async_playwright
s=open('src.html',encoding='utf-8').read()
i=min(s.index('\nconst INK='),s.index('\nconst kao='));j=s.index('const NAMES=')
js=s[i:j]
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();ks=sys.argv[1].split(',')
    pg=await b.new_page(viewport={'width':1200,'height':350*((len(ks)+3)//4)})
    pg.on('pageerror',lambda e:print('ERR',e))
    await pg.set_content('<body style="margin:0;background:#8aa;display:flex;flex-wrap:wrap"></body>')
    await pg.add_script_tag(content=js+"\nfor(const k of %r){const d=document.createElement('div');d.style.cssText='width:290px;height:345px';const x=POR[k];d.innerHTML=x.startsWith('<')?x:'<img style=\"width:100%%\" src=\"'+x+'\">';document.body.append(d);}"%ks)
    await pg.wait_for_timeout(300);await pg.screenshot(path='/tmp/por.png');await b.close()
asyncio.run(main())
