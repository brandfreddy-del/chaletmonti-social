#!/usr/bin/env python3
"""automatch.py <html> <out.jpg> <regionsJSON> tile1.png tile2.png ...  -> assigns each region the best-matching tile vs local render"""
import sys, json, numpy as np
from PIL import Image
f,out,regs=sys.argv[1],sys.argv[2],json.loads(sys.argv[3]); tiles=sys.argv[4:]
loc=Image.open(f+'.png').convert('RGB')
T=[Image.open(t).convert('RGB') for t in tiles]
def small(im): return np.asarray(im.resize((60,max(4,int(60*im.size[1]/im.size[0]))),Image.BILINEAR),dtype=float)
used=set(); spec=[]
for (x,y,w,h) in regs:
    ref=small(loc.crop((2*x,2*y,2*(x+w),2*(y+h))))
    best=None
    for i,t in enumerate(T):
        if i in used or t.size!=(2*w,2*h): continue
        d=np.abs(small(t)-ref).mean()
        if best is None or d<best[0]: best=(d,i)
    if best is None: raise SystemExit(f'no tile for {(x,y,w,h)}')
    used.add(best[1]); spec.append((x,y,w,h,T[best[1]])); print('region',(x,y,w,h),'->',tiles[best[1]][-20:],'diff %.1f'%best[0])
for x,y,w,h,t in spec: loc.paste(t,(2*x,2*y))
loc.save(out,quality=95); print('ok',out,loc.size)
