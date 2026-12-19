#!/usr/bin/env python3
"""plan <html>...  : local @2x render (<html>.png) + Trajan tile regions (css px, x,y,w,h) as JSON lines
   compose <html> <out.jpg> x,y,w,h=tile.png ...  : paste cloud tiles (2x) onto local render"""
import sys, json
from playwright.sync_api import sync_playwright
from PIL import Image
def plan(files):
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
        pg=b.new_page(viewport={'width':1080,'height':1920},device_scale_factor=2)
        for f in files:
            pg.goto('file://'+f); pg.wait_for_timeout(400)
            H=pg.evaluate("document.getElementById('post').offsetHeight")
            rects=pg.evaluate("""()=>[...document.querySelectorAll('#post *')].filter(e=>{const s=getComputedStyle(e);return /trajan/i.test(s.fontFamily)&&e.textContent.trim()&&[...e.children].every(c=>!/trajan/i.test(getComputedStyle(c).fontFamily)||c.tagName=='SPAN')}).map(e=>{const r=e.getBoundingClientRect();return [r.top,r.bottom,parseFloat(getComputedStyle(e).fontSize)]})""")
            pg.screenshot(path=f+'.png',clip={'x':0,'y':0,'width':1080,'height':H})
            # vertical bands, padded generously (fallback font may wrap differently)
            bands=[]
            for t,bm,fs in rects:
                t=max(0,t-0.35*fs); bm=min(H,bm+0.6*fs)
                bands.append([t,bm])
            bands.sort(); merged=[]
            for t,bm in bands:
                if merged and t<=merged[-1][1]+10: merged[-1][1]=max(merged[-1][1],bm)
                else: merged.append([t,bm])
            tiles=[]
            for t,bm in merged:
                t=int(t); bm=int(bm+0.999); y=t
                while y<bm:
                    h=min(496,bm-y)
                    for x in (0,540): tiles.append([x,y,540,h])
                    y+=h
            print(json.dumps({'file':f,'H':H,'tiles':tiles}))
        b.close()
def compose(f,out,specs):
    im=Image.open(f+'.png').convert('RGB')
    for s in specs:
        r,t=s.split('='); x,y,w,h=map(int,r.split(','))
        tile=Image.open(t).convert('RGB')
        if tile.size!=(2*w,2*h): tile=tile.resize((2*w,2*h),Image.LANCZOS)
        im.paste(tile,(2*x,2*y))
    im.save(out,quality=95); print('ok',out,im.size)
if __name__=='__main__':
    if sys.argv[1]=='plan': plan(sys.argv[2:])
    else: compose(sys.argv[2],sys.argv[3],sys.argv[4:])
