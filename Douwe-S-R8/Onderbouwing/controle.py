"""Compare the re-opened Blender world coordinates to the GLB and drawings."""
from romp import *
from ga import data
from PIL import ImageDraw,ImageFont
import trimesh as tm
import shutil
R=Path('Douwe-S-R8')
Q=R/'Controle';Q.mkdir(exist_ok=True)
raw=json.loads(Path('model105.json').read_text())
import struct,bron4,luiken4
opened=json.loads(Path('model105-open.json').read_text())
def verify(suffix,items):
    with (R/f'Douwe-S-R8-FR105{suffix}.glb').open('rb') as file:
        file.seek(12)
        doc=json.loads(file.read(struct.unpack('<II',file.read(8))[0]))
        buf=file.read(struct.unpack('<II',file.read(8))[0])
    def values(idx):
        a=doc['accessors'][idx];v=doc['bufferViews'][a['bufferView']]
        assert 'byteStride' not in v
        n=3 if a['type']=='VEC3' else 1
        return np.frombuffer(buf,{5126:'<f4',5125:'<u4',5123:'<u2',5121:'u1'}[a['componentType']],a['count']*n,v.get('byteOffset',0)+a.get('byteOffset',0)).reshape(-1,n)
    assert set(items)==set(raw)=={o['name'] for o in doc['nodes']}
    for node in doc['nodes']:
        assert not set(node)&{'children','matrix','rotation','scale'}
        k=node['name'];o=items[k]
        p,=doc['meshes'][node['mesh']]['primitives']
        a=(values(p['attributes']['POSITION'])+np.array(node.get('translation',[0.,0.,0.])))[:,[0,2,1]]*[1000,-1000,1000]
        b=np.array(o['v'])*1000
        error=max(cKDTree(a).query(b)[0].max(),cKDTree(b).query(a)[0].max())
        assert error<.01,(k,error)
        shift=np.array(node['extras'].get('stapel_m',[0,0,0])) if suffix else 0
        assert np.max(abs(b-(np.array(raw[k]['v'])+shift)*1000))<.01,k
        ids=values(p['indices']).ravel()
        faces=sum(len(f)-2 for f in o['f'])
        if faces:
            assert p.get('mode',4)==4 and len(ids)==3*faces and not o['e'],k
            assert tm.triangles.area(a[ids.reshape(-1,3)]).min()>0,k
        else:
            assert p['mode']==1 and len(ids)==2*len(o['e']),k
        checks.append([suffix or 'dicht',k,len(b),faces,len(o['e']),error])
parts={};checks=[]
verify('',raw);verify('-open',opened)
for k,o in raw.items():
    b=np.array(o['v'])*1000
    face=[(p[0],p[j],p[j+1]) for p in o['f'] for j in range(1,len(p)-1)]
    m=tm.Trimesh(b,face,process=False);parts[k]=m
    if not face:m.metadata['lines']=b[o['e']]
def save(name,header,rows):
    with (Q/name).open('w',newline='',encoding='utf-8-sig') as file:
        w=csv.writer(file);w.writerow(header);w.writerows(rows)
save('export.csv',['stand','object','vertices_blend','driehoeken','lijnen','max_xyz_mm'],checks)
def boundary(m):
    if 'lines' in m.metadata:return m.metadata['lines']
    edges,count=np.unique(m.edges_sorted,axis=0,return_counts=True)
    return m.vertices[edges[count==1]]
def section(m,axis,level):
    n=np.eye(3)[axis];return tm.intersections.mesh_plane(m,n,n*level)
def label(img,title,subtitle):
    out=Image.new('RGB',(img.width,img.height+88),'white');out.paste(img,(0,88))
    d=ImageDraw.Draw(out)
    for y,txt,size in [(5,title,26),(47,subtitle,18)]:
        d.text((15,y),txt,fill='#173851',font=ImageFont.truetype('segoeui.ttf',size))
    return out
def pdf(name,i,clip,s,paths,title):
    doc,p=page(i);pix=p.get_pixmap(matrix=fitz.Matrix(s,s),clip=fitz.Rect(clip))
    im=Image.frombytes('RGB',(pix.width,pix.height),pix.samples)
    dr=ImageDraw.Draw(im,'RGBA')
    for pts in paths:
        dr.line([tuple(v) for v in (np.array(pts)*s-[pix.x,pix.y])],fill=(204,34,16,190),width=3)
    label(im,title,'Zwart: originele PDF   /   Rood: R8 uit opgeslagen Blender-bestand   /   Orthografische projectie').save(Q/(name+'.png'))
def project(m,fn):
    return [[fn(*p) for p in seg] for seg in boundary(m)]
def cap(items,n):
    return np.array(items[f'Luik_{n:02}_kap']['v'])*1000
for n in range(10,1,-1):
    assert abs(cap(raw,n-1)[:,0].min()-cap(raw,n)[:,0].max()-10)<.01
for seq in ((10,8,9,6,7),(1,2,4,3,5)):
    for lo,hi in zip(seq,seq[1:]):
        assert cap(opened,hi)[:,2].min()>cap(opened,lo)[:,2].max()
gap=min(cap(opened,i)[:,0].min() for i in range(1,6))-max(cap(opened,i)[:,0].max() for i in range(6,11))
print('Kapafstand excl. goten',gap)
lip=61600-(1066.312-823.095+485.770-400.215)*luiken4.S
save('stapelmaat.csv',['referentie','mm','maat_tekening_mm','verschil_mm'],
     [['Kapgrenzen zonder goten',gap,'',''],['Gootlijnen 7 en 1 vanuit onderbroken profiel',lip,52853,lip-52853]])
for name,items,box,s in [('Luiken_dicht',raw,(370,922,2750,1004),2),('Luiken_open',opened,(205,1295,1110,1460),4)]:
    doc,p=bron4.page(1)
    pix=p.get_pixmap(matrix=fitz.Matrix(s,s),clip=fitz.Rect(box))
    im=Image.frombytes('RGB',(pix.width,pix.height),pix.samples);dr=ImageDraw.Draw(im,'RGBA')
    for n in range(1,11):
        x0,u=(79600,1066.312) if items is opened and n<=5 else (18000,400.215)
        base=1424.002 if items is opened else 974.002
        pts=[((u+(x-x0)/luiken4.S)*s-pix.x,(base-(z-9300)/luiken4.S)*s-pix.y) for x,y,z in cap(items,n)[::2]]
        dr.line(pts+pts[:1],fill=(227,32,22,175),width=2)
    label(im,name+' | Rodenstaal PD-0020778.001 C','Rood: opgeslagen kapcontouren zonder goten of steunen. Open: twee lokale spantregistraties.').save(Q/(name+'.png'))
for n,key,u in [('Bootdek','Bootdek_nominaal',586.319),('Brugdek','Brugdek_nominaal',821.219),('Kompasdek','Kompasdek_nominaal',1001.939)]:
    pdf(n,3,(u-102,724,u+140,971),6,project(parts[key],lambda x,y,z:(u+(x-5400)*11.1/700,847.605-y*118.86/7500)),n+'  |  110-02 blad 2/2, FR9 + CL')
pdf('Hoofddek',4,(33,604,1630,884),2,project(parts['Hoofddek_met_sparingen'],lambda x,y,z:(391.499+(x-18000)*1009.92/61600,744.78-y*91.8/5600)),'Hoofddek  |  110-02 blad 1/2, FR27/115 + CL')
pdf('Bakdek',3,(1147,708,1373,975),6,project(parts['Bakdek_FR119'],lambda x,y,z:(1183.079+(x-82000)*9.51/600,847.605-y*9.51/600)),'Bakdek  |  110-02 blad 2/2, FR119 + CL')
shell=parts['Romp_BB']
measure=[]
for fore,tag in [(False,'Achter'),(True,'Voor')]:
    paths=[];planes=[]
    for st in (['0','0.5','1','1.5','2','2.5','3','3.5','4'] if not fore else ['14','15','16','17','17.5','18','18.5','19','19.5','20']):
        x=float(st)*4567.5
        segs=section(shell,0,x)
        assert len(segs)>0
        for seg in segs:
            paths.append([((671.999 if fore else 1579.859)+(1 if fore else -1)*y*K,(571.62 if fore else 549)-z*K) for _,y,z in seg])
        # Discrete one-way nearest distances, only on the part covered by the source curve.
        ys=np.vstack([np.linspace(s[0,1:],s[1,1:],max(2,int(np.linalg.norm(s[1]-s[0])/25)+1)) for s in segs])
        a=body(st);a=np.vstack([np.linspace(q,r,max(2,int(np.linalg.norm(r-q)/5)+1)) for q,r in zip(a,a[1:])])
        ys=ys[(ys[:,1]>=a[:,1].min())&(ys[:,1]<=a[:,1].max())&(ys[:,0]>=a[0,0])]
        delta=cKDTree(a).query(ys)[0]
        measure.append([st,len(delta),round(np.median(delta),2),round(np.percentile(delta,95),2),round(max(delta),2)])
    pdf('Spanten_'+tag,0,(664,455,770,582) if fore else (1475,455,1593,558),13,paths,'Spanten '+tag+'  |  100-06A blad '+str(1+fore)+'/3')
    for lvl in wl[fore]:
        for seg in section(shell,2,lvl):
            planes.append([((97.319 if fore else 991.439)+(x-(45675 if fore else 0))*K,(726.9 if fore else 692.58)-y*K) for x,y,z in seg])
    pdf('Waterlijnen_'+tag,0,(94,645,569,740) if fore else (927,613,1412,703),5,planes,'Waterlijnen '+tag+'  |  sneden Z = '+', '.join(map(str,wl[fore]))+' mm')
    planes=[]
    for lvl in but[fore]:
        for seg in section(shell,1,lvl):
            planes.append([((97.319 if fore else 991.439)+(x-(45675 if fore else 0))*K,(571.62 if fore else 549)-z*K) for x,y,z in seg])
    pdf('Buttocks_'+tag,0,(94,452,565,582) if fore else (927,450,1412,561),5,planes,'Langssneden '+tag+'  |  sneden Y = '+', '.join(map(str,but[fore]))+' mm')
save('doorsneden.csv',['station','samples','mediaan_mm','P95_mm','max_mm'],measure)
ga,_=data()
def overlay(name,box,s,axes,origin,keys,caption):
    l,b,r,t=box
    im=Image.new('RGB',(round((r-l)*s),round((t-b)*s)),'white');d=ImageDraw.Draw(im,'RGBA')
    for u,v,w,h in ga:
        if max(u,w)>=l and min(u,w)<=r and max(v,h)>=b and min(v,h)<=t:d.line(((u-l)*s,(t-v)*s,(w-l)*s,(t-h)*s),fill='#515964',width=1)
    for k in keys:
        for seg in boundary(parts[k]):
            a=seg[:,axes]*12.06228/5400+np.array(origin)
            d.line([((x-l)*s,(t-y)*s) for x,y in a],fill=(230,47,14,185),width=2)
    label(im,caption,'Grijs: GA rechte DWG-segmenten   /   Rood: R8 objectranden   /   Bronprojectie, geen perspectief').save(Q/(name+'.png'))
profile=(-116.19671,195.21916)
details=('Stuurhuis_Zonneklep_','Schoorsteen_','Uitlaat_','Casing_','Hek_Dwars','Achterlier_','Davit_','Hulpboot_','Reddingsvlot_')
overlay('Achteropbouw_GA',(-124,211,-86,241),54,[0,2],profile,[k for k in parts if k.startswith(details+('Glas_',))],'R8 | Accommodatie en achterdek')
checks7=[]
for k,levels in [('Casing_Dekberging_Noodgenerator',[9400]),('Schoorsteen_Schacht',[11001,13700,16500,17280]),('Schoorsteen_Kap',[17500])]:
    for z in levels:
        seg=section(parts[k],2,z)
        pts=seg.reshape(-1,3)
        x,y=pts.min(axis=0)[:2];X,Y=pts.max(axis=0)[:2]
        if k=='Schoorsteen_Schacht':
            assert abs(Y-y-2400)<.01 and abs(X-4200)<.01 and abs(x-1200-304*(z-11000)/6281)<.01
        checks7.append([k,z,x,X,y,Y])
save('Schacht_sneden.csv',['deel','Z','Xmin','Xmax','Ymin','Ymax'],checks7)
for tag,clip,u,v,prefixes,cut,level in [
    ('Bootdek',(186,80,465,368),308.279,225.48,('Bootdek_','Reddingsvlot_','Hulpboot_SB_Boord','Davit_SB_Voet','Accommodatie_Boven'), 'Schoorsteen_Schacht',11001),
    ('Hoofddek',(87,680,407,976),252.299,831.42,('Accommodatie_Onder','Achterlier_','Hek_Dwars','Meer_lier_'),'Casing_Dekberging_Noodgenerator',9400)]:
    doc,p=bron4.page(7)
    pix=p.get_pixmap(matrix=fitz.Matrix(5,5),clip=fitz.Rect(clip))
    im=Image.frombytes('RGB',(pix.width,pix.height),pix.samples);dr=ImageDraw.Draw(im,'RGBA')
    for k,m in parts.items():
        if not k.startswith(prefixes) and k!=cut:continue
        for seg in (section(m,2,level) if k==cut else boundary(m)):
            dr.line([((u+(x-5400)*.01974)*5-pix.x,(v-y*.01974)*5-pix.y) for x,y,z in seg],fill=(217,28,9,165),width=2)
    label(im,tag+' | SC4458-260-09B','Rood: modelranden en snede '+cut+' bij Z '+str(level)+' mm. Registratie FR9 en CL.').save(Q/('Accommodatie_'+tag+'.png'))
windows=[]
for k,m in parts.items():
    if k.startswith('Glas_Accommodatie_'):
        dims=np.ptp(m.vertices,axis=0)
        width=450 if '_10_' in k else 350
        assert abs(max(dims[:2])-width)<.01 and abs(dims[2]-630)<.01,k
        windows.append([k,width,630,*m.bounds.mean(axis=0)])
assert len(windows)==14 and sum(row[1]==450 for row in windows)==12
save('Accommodatieramen.csv',['naam','dagbreedte','daghoogte','X','Y','Z'],windows)
for tag,box,scale,prefixes in [
    ('Roer_schroef',(-122,194,-107,205),92,('Roer_','Schroef_')),
    ('Baktrap',(54,211,69,222),104,('Baktrap_','Kop_Oploop')),
    ('Kraan',(-86,215,-71,229),83,('Kraan_',)),
    ('Boeg',(65,205,87,232),60,('Anker','Voormast','Ketting','Bolder')),
    ('Hek',(-124,211,-81,255),36,('Hek_','Glas_','Stuurhuis_'))]:
    overlay(tag,box,scale,[0,2],profile,[k for k in parts if k.startswith(prefixes)],tag+' | GA profiel')
overlay('Baktrap_plan',(54,154,69,187),52,[0,1],(-116.19671,170.66438),
        [k for k in parts if k.startswith('Baktrap_')],'Baktrap | plan GA, projecties tot aan verschansing')
conflicts=[]
for side,sign in [('BB',1),('SB',-1)]:
    for i in range(1,5):
        pts=parts[f'Baktrap_Boven_{i}_Snede_{side}'].vertices[1::2]
        for x,y,z in pts:
            segs=section(parts['Kop_Oploop_'+side],2,z)
            at=[np.interp(x,*seg[np.argsort(seg[:,0]),:2].T) for seg in segs if seg[:,0].min()-.01<=x<=seg[:,0].max()+.01]
            err=min(abs(y-value) for value in at)
            assert err<.05,(side,i,err)
            conflicts.append([side,i,x,z,abs(y),(6489 if sign>0 else 6496)-abs(y),err])
save('Baktrap_conflict.csv',['zijde','trede','X','Z','abs_Y','buiten_model_mm','snijresidu_mm'],conflicts)
front=[k for k in parts if k.startswith(('Vent_voor','Golfbreker','Kop_'))]
aft=[k for k in parts if k.startswith('Vent_achter')]
overlay('Kop_profiel',(45,211,74,230),62,[0,2],profile,front,'Kop | profiel GA, met opgaande verschansing')
overlay('Kop_plan',(101,154,114,187),52,[0,1],(-116.19671+40.191074,170.66438),
        [k for k in front if not k.startswith('Kop_')],'Bakdek | GA plan')
overlay('Vent_achter_plan',(-94,163,-84,178),86,[0,1],(-116.19671,170.66438),aft,'Ruimventilatie achter | hoofddek')
overlay('Vent_achter_profiel',(-94,212,-84,228),86,[0,2],profile,aft,'Ruimventilatie achter | profiel')
rows=[]
for s,side in [(1,'BB'),(-1,'SB')]:
    deckpts=parts['Bakdek_FR119'].vertices
    pts=deckpts[np.abs(np.linalg.norm(deckpts[:,:2]-[82500,s*2550],axis=1)-400)<.01]
    assert len(pts)>=96,(side,len(pts))
    for loc,keys,z,width in [('voor',front,11500,1000),('achter',aft,10000,1400 if s>0 else 1393)]:
        name='Vent_'+loc+'_'+side
        segs=np.vstack([section(parts[k],2,z) for k in keys if k.startswith(name) and len(parts[k].faces)])
        xy=segs.reshape(-1,3)[:,:2]
        dx,dy=np.ptp(xy,axis=0)
        assert abs(dy-width)<.01 and abs(dx-(1000 if loc=='voor' else 793))<.01
        rows.append([name,z,round(dx,2),round(dy,2),round(xy[:,0].min(),2),round(xy[:,1].min(),2)])
    assert abs(parts['Vent_voor_'+side+'_achter'].bounds[0,2]-parts['Golfbreker_'+side].bounds[0,2])<.01
save('Ventilatie_sneden.csv',['object','Z_mm','lengte_mm','breedte_mm','X_min_mm','Y_min_mm'],rows)
overlay('GA_zij',(-124,192,94,238),14,[0,2],profile,[k for k in parts if not k.startswith('FR105')],'SC4458-100-05  |  Zijaanzicht, AP–FR9 / BL')
overlay('GA_opbouw',(-119,211,-84,234),45,[0,2],profile,[k for k in parts if k.startswith(('Accommodatie','Stuurhuis','Bootdek','Brugdek','Kompasdek')) and not k.endswith('_BB')],'Accommodatie en stuurhuis  |  GA profiel')
overlay('GA_tankplan',(31,108,68,137),44,[0,1],(-115.3811444,122.749423),[k for k in parts if k.startswith('FR105')],'FR105  |  GA tankplan, verschoven oorsprong')
overlay('GA_tankprofiel',(30,193,67,215),44,[0,2],profile,[k for k in parts if k.startswith('FR105')],'FR105  |  profiel toont sprong één vak verder voorlijk')
for fn in ['romp_xyz.csv','bronresidu.csv','tabelcontrole.csv','breedte_R2.csv']:
    shutil.copy2(fn,Q)
print('GLB',len(parts),'max',max(r[-1] for r in checks),'sneden',measure)

import front8
front8.check(raw,overlay,profile,save)
im=Image.open(R/'Onderbouwing/Fotos8/F3.jpg').resize((1024,768))
draw=ImageDraw.Draw(im)
frames=[k for k in parts if k.startswith('Glas_Accommodatie_') and '_front_' in k]
centers={k:parts[k].bounds.mean(axis=0)[1:] for k in frames}
outer=sorted((k for k in frames if '_10_' in k),key=lambda k:tuple(centers[k][::-1].round()))
assert len(outer)==4
M=[];rhs=[]
for k,(u,v) in zip(outer,[(264,585),(730,585),(270,385),(738,386)]):
    y,z=centers[k]
    M.extend([[y,z,1,0,0,0,-u*y,-u*z],[0,0,0,y,z,1,-v*y,-v*z]])
    rhs.extend([u,v])
H=np.append(np.linalg.solve(M,rhs),1).reshape(3,3)
def photo(y,z):
    u,v,w=H@[y,z,1]
    return u/w,v/w
for k in frames:
    for seg in boundary(parts[k]):
        draw.line([photo(y,z) for x,y,z in seg],fill='cyan' if k in outer else 'yellow',width=2)
print('F3: CL onder voorspeld / waargenomen px',photo(0,9900),(494,578))
label(im,'F3 | Alleen het vlak van de voorwand','Cyaan: vier ijkramen. Geel: overige glascontouren vanuit R8. Geen diepte- of maatcontrole.').save(Q/'Voorwand_F3.png')
