from pathlib import Path
import sys,json,hashlib
import pymupdf as fitz
from PIL import Image
D=Path('Douwe-S-bronmodel')
files=sorted((D/'bronnen').glob('*.pdf'))
def page(i):
    doc=fitz.open(files[i]);p=doc[0];p.set_rotation((p.rotation+270)%360 if p.rect.height>p.rect.width else p.rotation);return doc,p
if __name__=='__main__':
    if len(sys.argv)>1:
        i,s,*box=map(float,sys.argv[1:]);doc,p=page(int(i))
        p.get_pixmap(matrix=fitz.Matrix(s,s),clip=fitz.Rect(box) if box else None).save('detail.png')
    else:
        for f in json.loads((D/'sources.json').read_text()):
            assert hashlib.sha256((D/'bronnen'/f['file']).read_bytes()).hexdigest()==f['sha256']
        for i,f in enumerate(files):
            doc,p=page(i);print(i,f.name,len(doc),p.rect,p.rotation,len(p.get_text()))
            s=1200/p.rect.width;p.get_pixmap(matrix=fitz.Matrix(s,s)).save(f'p{i}.png')
        im=Image.new('RGB',(960,720))
        for i,f in enumerate(sorted((D/'bronnen').glob('*.webp'))):
            a=Image.open(f);a.thumbnail((320,180));im.paste(a,(320*(i%3),180*(i//3)))
        im.save('foto.jpg')
