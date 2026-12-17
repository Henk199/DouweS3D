from pathlib import Path
import pymupdf as fitz
import sys,numpy as np
files=sorted(Path('Bron_R4/AI').glob('*.pdf'))
def page(i):
    doc=fitz.open(files[i]);p=doc[0];p.set_rotation(270);return doc,p
def render(i,s,fn,box=None):
    doc,p=page(i)
    p.get_pixmap(matrix=fitz.Matrix(s,s),clip=fitz.Rect(box) if box else None).save(fn)
def lines(i):
    cache=Path(f'Bron_R4/l{i}.npy')
    if not cache.exists():
        d,p=page(i);m=p.rotation_matrix
        a=[[*(e[1]*m),*(e[2]*m),q['width'] or 0] for q in p.get_drawings() for e in q['items'] if e[0]=='l']
        np.save(cache,np.array(a).reshape(-1,5).round(3))
    return np.load(cache)
if __name__=='__main__':
    if len(sys.argv)>1:
        _,i,s,name,*box=sys.argv
        render(int(i),float(s),name,list(map(float,box)))
    else:
        for i,f in enumerate(files):
            d,p=page(i);render(i,1280/p.rect.width,f'Bron_R4/p{i}.png')
            print(i,len(p.get_images()),len(lines(i)))
