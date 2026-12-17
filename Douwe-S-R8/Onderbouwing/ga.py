import json,numpy as np,sys
from PIL import Image,ImageDraw
from pathlib import Path
def data():
    if not Path('ga.npz').exists():
        seg=[];handles=[]
        for e in json.load(open('ga.json',encoding='utf8')):
            if e['type']=='LINE':pts=[e['startPoint'],e['endPoint']]
            elif e['type']=='LWPOLYLINE':
                pts=e['vertices']
                if e['flag']&1:pts=pts+pts[:1]
            else:continue
            for a,b in zip(pts,pts[1:]):
                if a.get('bulge',0):continue
                seg.append([a['x'],a['y'],b['x'],b['y']]);handles.append(e['handle'])
        np.savez('ga.npz',s=seg,h=handles)
    f=np.load('ga.npz');return f['s'],f['h']
if __name__=='__main__':
    a,h=data()
    if len(sys.argv)==1:
        print(a.min(0),a.max(0))
        for i in np.argsort(abs(a[:,0]-a[:,2]))[-20:]:print(h[i],a[i].round(4))
    else:
        x,y,X,Y,s=map(float,sys.argv[1:6])
        im=Image.new('RGB',(round((X-x)*s),round((Y-y)*s)),'white');dr=ImageDraw.Draw(im)
        for u,v,w,t in a:
            dr.line(((u-x)*s,(Y-v)*s,(w-x)*s,(Y-t)*s),fill='black')
        im.save(sys.argv[6]+'.png')
