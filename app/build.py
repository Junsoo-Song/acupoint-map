import json,re,os
d=json.load(open('/tmp/extract.json',encoding='utf-8'))
t=open(os.path.join(os.path.dirname(__file__),'src/template.html'),encoding='utf-8').read()
VB={'front':(400,830),'back':(400,830),'face':(400,440),'hback':(400,540),'hpalm':(400,540)}
sym=''.join(f'<symbol id="v-{k}" viewBox="0 0 {w} {h}">{d[k]}</symbol>' for k,(w,h) in VB.items())
def js(o):return json.dumps(o,ensure_ascii=False).replace('</','<\\/')
t=t.replace('__DEFS__',d['defs']).replace('__SYMBOLS__',sym).replace('__POINTS__',js(d['pts'])).replace('__CLASSIC__',js(d['classic'])).replace('__SICHONG__',js(d['sichong']))
open(os.path.join(os.path.dirname(__file__),'index.html'),'w',encoding='utf-8').write(t)
print('built',len(t))
