# 場面の一覧画像を作る（台本と見くらべる用）。/tmp/all4.txt に「場面,変化」を1行ずつ書き、tests/utusu.py で撮ってから使う
import os
from PIL import Image,ImageDraw
L=[l.strip().replace(',','_') for l in open('/tmp/all4.txt') if l.strip()]
N=16;w,h=236,375
for s in range(0,len(L),N):
    S=Image.new('RGB',(w*8,(h+14)*2),'white');d=ImageDraw.Draw(S)
    for i,n in enumerate(L[s:s+N]):
        x,y=i%8*w,i//8*(h+14);p=f'/tmp/after/v_{n}.png'
        if os.path.exists(p):S.paste(Image.open(p).convert('RGB').resize((w,h)),(x,y+14))
        d.text((x+3,y+1),n,fill='black')
    S.save(f'/tmp/sheet{s//N:02d}.png')
print(len(L),[n for n in L if not os.path.exists(f'/tmp/after/v_{n}.png')])
