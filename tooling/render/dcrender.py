#!/usr/bin/env python3
"""Render a canvas dc-instance (canvas/<key>.dc.html) into a self-contained HTML page for Playwright/cloud capture.
usage: dcrender.py <key> <out.html>      e.g. p13-1, story-261220-a, story-book-3
"""
import re, sys, json, html, base64, subprocess, os
BASE='/home/claude/cm-social'
SHELL='/home/claude/chaletmonti-social/render-v2/stories/story-261219-a.html'
def shell_data():
    s=open(SHELL).read()
    d={}
    d['signet']=re.search(r'\.signet\{-webkit-mask:url\("(data:[^"]+)"',s).group(1)
    d['wort']=re.search(r'\.wort\{-webkit-mask:url\("(data:[^"]+)"',s).group(1)
    d['lockup']=re.search(r'\.cm-lockup\{-webkit-mask:url\("(data:[^"]+)"',s).group(1)
    d['f400']=re.search(r'font-weight:400;src:url\("(data:[^"]+)"',s).group(1)
    d['f300']=re.search(r'font-weight:300;src:url\("(data:[^"]+)"',s).group(1)
    return d
SD=shell_data()
BLOBMAP={'c0478b1c4ad7412a573231b7ebd4142d':SD['lockup'],'20727efd82885c61b09f5cd230ad51d8':SD['signet'],
         '4dd5bf93cc0ab76d0afe714e82125726':SD['wort'],'d181a8fce98f58742397daaae91e7baf':SD['f400'],'db5d027db4c51caa876dcf3389a9ef05':SD['f300']}
def blob(i):
    if i in BLOBMAP: return BLOBMAP[i]
    for ext,mt in (('jpg','image/jpeg'),('png','image/png')):
        p=f'{BASE}/assets/blob/{i}.{ext}'
        if os.path.exists(p): return f'data:{mt};base64,'+base64.b64encode(open(p,'rb').read()).decode()
    raise SystemExit('MISSING BLOB '+i)
def camel(k): return re.sub(r'-([a-z])',lambda m:m.group(1).upper(),k)
def render(key):
    inst=open(f'{BASE}/canvas/{key}.dc.html').read()
    imp=re.search(r'<dc-import (.*?)></dc-import>',inst,re.S).group(1)
    attrs={camel(k):html.unescape(v) for k,v in re.findall(r'([\w-]+)="(.*?)"',imp,re.S)}
    name=attrs.pop('name'); attrs.pop('hintSize',None)
    tpl=open(f'{BASE}/canvas/T-{name}.dc.html').read()
    helm_style=re.search(r'<helmet>.*?<style>(.*?)</style>',tpl,re.S).group(1)
    body=re.search(r'</helmet>(.*)</x-dc>',tpl,re.S).group(1)
    pm=re.search(r"data-props='(.*?)'",tpl,re.S).group(1)
    defs=json.loads(pm); props={}
    for k,v in attrs.items():
        d=defs.get(k,{})
        if d.get('editor')=='range':
            try: v=float(v); v=int(v) if v==int(v) else v
            except: pass
        props[k]=v
    js=re.search(r'data-dc-script[^>]*>(.*?)</script>',tpl,re.S).group(1)
    code='class DCLogic{constructor(p){this.props=p}}\n'+js+'\nprocess.stdout.write(JSON.stringify(new Component('+json.dumps(props)+').renderVals()))'
    vals=json.loads(subprocess.run(['node','-e',code],capture_output=True,text=True,check=True).stdout)
    # sc-if blocks (non-nested first, repeat)
    pat=re.compile(r'<sc-if value="\{\{(\w+)\}\}"[^>]*>((?:(?!<sc-if).)*?)</sc-if>',re.S)
    while True:
        m=pat.search(body)
        if not m: break
        body=body[:m.start()]+(m.group(2) if vals.get(m.group(1)) else '')+body[m.end():]
    def sub(m):
        v=vals.get(m.group(1),'')
        if isinstance(v,bool): v='true' if v else 'false'
        return html.escape(str(v),quote=False).replace('"','&quot;')
    body=re.sub(r'\{\{(\w+)\}\}',sub,body)
    style=helm_style
    style=re.sub(r'@font-face\{[^}]*\}','',style)
    css=style
    body=re.sub(r'/_blob/([0-9a-f]{32})',lambda m:blob(m.group(1)),body)
    css=re.sub(r'/_blob/([0-9a-f]{32})',lambda m:blob(m.group(1)),css)
    w=defs['$preview']['width']; h=defs['$preview']['height']
    return f'''<!doctype html><html lang="de"><head><meta charset="utf-8"><title>{key}</title>
<link rel="stylesheet" href="https://use.typekit.net/msp2jxx.css">
<style>
@font-face{{font-family:"Argentum Sans";font-weight:400;src:url("{SD['f400']}") format("woff2")}}
@font-face{{font-family:"Argentum Sans";font-weight:300;src:url("{SD['f300']}") format("woff2")}}
html,body{{margin:0;padding:0;overflow:hidden;background:#000}}
{css}
#post{{position:absolute;left:0;top:0;width:{w}px;height:{h}px;overflow:hidden}}
</style></head>
<body><div id="post">{body}</div>
<script>
function apply(){{var m=location.hash.match(/y=(\\d+)/);document.getElementById('post').style.top=(m?-parseInt(m[1]):0)+'px';}}
window.addEventListener('hashchange',apply);apply();
document.fonts.ready.then(function(){{document.title='READY '+(document.fonts.check('600 85px trajan-sans-pro')?'trajan':'fallback');}});
</script></body></html>'''
if __name__=='__main__':
    open(sys.argv[2],'w').write(render(sys.argv[1])); print('ok',sys.argv[2])
