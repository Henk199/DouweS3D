from inspectie import *
import csv,numpy as np
from collections import defaultdict
S=8
doc,p=page(1)
pix=p.get_pixmap(matrix=fitz.Matrix(S,S),colorspace=fitz.csGRAY,clip=fitz.Rect(160,239,1555,887))
a=np.frombuffer(pix.samples,dtype='uint8').reshape(pix.height,pix.width)<145
db=defaultdict(list);cells=[]
for k,kind in enumerate(['breadth','height']):
    for r,row in enumerate(csv.DictReader(open(D/f'offsets_{kind}.csv'))):
        for j,(key,val) in enumerate(list(row.items())[1:]):
            x=(190 if not k else 995.04)+44.6667*j
            if j and not k:x+=1.08
            y=250.27+22.3333*r
            u,v=round((x-160)*S),round((y-239)*S)
            sub=a[v-70:v+70,u-166:u+166]
            spans=np.where(np.diff(np.r_[False,sub.any(axis=0),False]))[0].reshape(-1,2)
            glyphs=[]
            for l,h in spans:
                g=sub[:,l:h];g=g[g.any(axis=1)]
                glyphs.append(np.asarray(Image.fromarray(g).resize((22,32))).astype(float))
            cells.append((kind,row['station'],key,val,x,y,glyphs))
            if len(val)==len(glyphs) and val.isdigit():
                for digit,g in zip(val,glyphs):db[digit].append(g)
templates={d:np.median(samples,axis=0) for d,samples in db.items()}
with open('tabelcontrole.csv','w',newline='') as f:
    out=csv.writer(f);out.writerow(['tabel','station','veld','invoer','herkend','u_pt','v_pt','controle'])
    for kind,st,key,val,x,y,gs in cells:
        text=''.join(min(templates,key=lambda d:np.mean(abs(templates[d]-g))) for g in gs)
        if len(gs)==3 and all(g.mean()>.8 for g in gs):text=''
        status='sjabloon'
        if '/' in val:
            text={'1':'420/2213/3265','1.5':'524/1883/2741'}[st]
            status='visueel detail drie snijpunten'
        if text!=val:
            assert (kind,st,key,text)==('breadth','11','fore','')
            status='visueel bevestigd ---; CSV gecorrigeerd'
        out.writerow([kind,st,key,val,text,round(x,2),round(y,2),status])
rows=list(csv.reader(open(D/'offsets_breadth.csv')))
next(r for r in rows if r[0]=='11')[rows[0].index('fore')]=''
with open('breedte_R2.csv','w',newline='') as f:csv.writer(f).writerows(rows)
