import numpy as np, potrace
from PIL import Image, ImageFilter
src='/home/claude/nine-tails-for-legalization-crm/promo/public/stickers/lisa.webp'
im=Image.open(src).convert('RGBA'); bb=im.getbbox(); im=im.crop(bb)
W,H=im.size
a=np.asarray(im).astype(float)
r,g,b,al=[a[...,i] for i in range(4)]
mx=np.maximum(np.maximum(r,g),b); mn=np.minimum(np.minimum(r,g),b)
sat=(mx-mn)/(mx+1e-6); light=mx
def smooth(mask, rad=2):
    m=Image.fromarray((mask*255).astype('uint8')).filter(ImageFilter.GaussianBlur(rad))
    return np.asarray(m)>127
masks={
 'body': smooth(al>128,3),
 'cream': smooth((al>128)&(sat<0.26)&(light>205),7),
 'lav': smooth((al>128)&(b>r*0.92),6),
 'dark': smooth((al>128)&(light<110),1),
}
def trace(mask, turd=40, alpha=1.1):
    bm=potrace.Bitmap(~mask)
    path=bm.trace(turdsize=turd, alphamax=alpha, opticurve=True, opttolerance=0.4)
    d=[]
    for c in path:
        s=c.start_point; d.append(f'M{s.x:.1f} {s.y:.1f}')
        for seg in c.segments:
            if seg.is_corner: d.append(f'L{seg.c.x:.1f} {seg.c.y:.1f} L{seg.end_point.x:.1f} {seg.end_point.y:.1f}')
            else: d.append(f'C{seg.c1.x:.1f} {seg.c1.y:.1f} {seg.c2.x:.1f} {seg.c2.y:.1f} {seg.end_point.x:.1f} {seg.end_point.y:.1f}')
        d.append('Z')
    return ' '.join(d)
out={k:trace(m, turd={'dark':10,'body':300,'cream':2500,'lav':400}[k]) for k,m in masks.items()}
import json; json.dump({'w':W,'h':H,**out}, open('foxtrace.json','w'))
paths=''.join(f'<path d="{out[k]}" stroke-width="{4 if k=="body" else 3}"/>' for k in ['body','cream','lav','dark'])
svg=f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}"><rect width="100%" height="100%" fill="#140B10"/><g fill="none" stroke="#FFB3A3" stroke-linejoin="round">{paths}</g></svg>'
open('/tmp/foxline.svg','w').write(svg)
print(W,H,{k:len(v) for k,v in out.items()})
