from romp import *
from ga import data
import bpy,shapely as sh
from mathutils import Vector
import math,os
R=Path('Douwe-S-R8').resolve();R.mkdir(exist_ok=True)
bpy.ops.wm.open_mainfile(filepath=str(next(D.glob('*.blend')).resolve()),use_scripts=False)
sc=bpy.context.scene
assert sc.unit_settings.scale_length==1
sc.name='Douwe-S R8 - werkmodel - FR105'
sc['tankbank']='FR105 tot FR115, nominaal 7000 mm. Boordmeting 7040 mm; verschil +40 mm, meetvlakken nog niet bevestigd.'
sc['assen']='X AP naar voor; Y BB; Z boven BL; m'
sc['vrijgave']='NEE; oppervlakken, geen solids. Zie controle en register.'
orig=json.loads((D/'sections.json').read_text())
for o in list(sc.objects):
    if o.name.startswith('MOULDED_HULL'):
        old=np.array([tuple(o.matrix_world@p.co) for p in o.data.vertices])*1000
        old[:,1]=abs(old[:,1])
        assert np.max(abs(old-np.array([p for s in orig for p in s['points']])))<.01
    if o.name.startswith(('MOULDED_HULL','ROOM_')):
        old_mesh=o.data
        bpy.data.objects.remove(o,do_unlink=True)
        if not old_mesh.users:bpy.data.meshes.remove(old_mesh)
for c in list(sc.collection.children):
    if not len(c.objects):bpy.data.collections.remove(c)
    else:
        c.name='R1_REF_'+c.name;c.hide_render=True;c.hide_viewport=True
        if 'OFFSET' in c.name:c.name='R1_REF_tabel_en_afgeleide_CL'
def group(name,color,hidden=False):
    c=bpy.data.collections.new(name);sc.collection.children.link(c)
    c.hide_render=c.hide_viewport=hidden
    m=bpy.data.materials.new(name);m.diffuse_color=(*color,1);m.use_backface_culling=False
    return c,m
hull=group('01_Moulded_werkvlakken',(.18,.37,.53))
deck=group('02_Dekken_deelvlakken',(.52,.64,.66))
room={105:group('03_Ruim_FR105',(.65,.68,.61))}
ref=group('90_R8_Bronlijnen_GEEN_export',(.96,.36,.08),True)
L='SC4458-100-06A';P='SC4458-110-02 FINAL 07.10.23';GA='SC4458-100-05 DWG'
register=[]
palette={}
def finish(obj):
    name=obj.name
    if name.startswith(('Romp_','Bakzijde_','Spiegel_')):
        key,rgb='Marineblauw',(.018,.061,.144)
    elif name.startswith(('Verschansing_','Kop_','Golfbreker_','Vent_','Hek_','Accommodatie_','Stuurhuis_','Gangboord_','Baktrap_')):
        key,rgb='Dekwit',(.83,.84,.81)
    elif name.startswith('Luik_'):
        key,rgb='Pontongrijs',(.42,.43,.42)
    elif name.startswith(('Luikhoofd_','Hoofddek_met_sparingen')):
        key,rgb='Dekrood',(.38,.018,.029)
    elif name.startswith('Kraan_'):
        key,rgb='Kraanlicht',(.69,.73,.71)
    elif name.startswith('Hulpboot_SB_'):
        key,rgb='Bootoranje',(.82,.087,.015)
    elif name.startswith(('Brugmast','Voormast','Davit_SB_')):
        key,rgb='Kraangeel',(.91,.56,.035)
    elif name.startswith('Glas_'):
        key,rgb='Raamindicatie',(.025,.09,.13)
    else:return
    if key not in palette:
        m=bpy.data.materials.new(key)
        m.diffuse_color=(*rgb,1);m.use_backface_culling=False
        m['status']='Foto-indicatie, geen kleurcode; zie R8-notitie.'
        palette[key]=m
    obj.data.materials[0]=palette[key]
    obj['kleur']=key+' indicatief'
def mesh(name,grp,v,f,src,note,edges=()):
    me=bpy.data.meshes.new(name);me.from_pydata((np.array(v)/1000).tolist(),list(edges),list(f));me.update()
    assert not me.validate(),name
    obj=bpy.data.objects.new(name,me);grp[0].objects.link(obj);me.materials.append(grp[1])
    if grp!=ref:finish(obj)
    obj['bron']=src;obj['status']=note;obj['eenheid']='m'
    register.append([name,grp[0].name,src,note,len(v),len(f)])
    return obj
def line(name,pts,src,note):
    mesh(name,ref,pts,[],src,note,[(i,i+1) for i in range(len(pts)-1)])
def surface(name,grp,poly,transform,src,note,reverse=False):
    assert poly.is_valid,name
    vs={};fs=[]
    for tri in sh.constrained_delaunay_triangles(poly).geoms:
        ids=[vs.setdefault(p,len(vs)) for p in list(tri.exterior.coords)[:-1]]
        if tri.exterior.is_ccw==reverse:ids.reverse()
        fs.append(ids)
    assert abs(sum(t.area for t in sh.constrained_delaunay_triangles(poly).geoms)-poly.area)<.001
    emit=fitted if name.startswith('Accommodatie_Onder') else mesh
    emit(name,grp,[transform(*p) for p in vs],fs,src,note)
v,f,grid,stem=construct()
line('CL_steven_R2',[(x,0,z) for x,z in stem],L+' 2/3','profiel uit PDF, geen plaatdikte')
for sign,side in [(1,'BB'),(-1,'SB')]:
    mesh('Romp_'+side,hull,v*[1,sign,1],f if sign==1 else [q[::-1] for q in f],L+' 1-3/3','Moulded; tabel + lokale Bezier-correcties + interpolatie. Open in achterschip. Zie romp_xyz.csv.')
    for fore in (0,1):
        for ids,fn,kind in [(wl[fore],xy,'WL'),(but[fore],xz,'BUT')]:
            for k,id in ids.items():
                a=fn(id,fore)
                line(f'{side}_{fore}_{kind}{k}_c{id}',[(x,sign*y,k) if kind=='WL' else (x,sign*k,y) for x,y in a],L+f' {fore+1}/3','PDF Bezier projectie; zie bronresidu')
    for st in dwars:
        x=-2200 if st=='transom' else float(st)*4567.5
        line(side+'_spant_'+st,[(x,sign*y,z) for y,z in body(st)],L+' spanten','PDF spantlijn; geen tabelcorrectie')
    # Deck side widths above main deck only where both coordinates exist.
    B=list(csv.DictReader(open('breedte_R2.csv')));H=list(csv.DictReader(open(D/'offsets_height.csv')))
    strips=[]
    for b,h in zip(B,H):
        if not (b['fore'] and h['fore']):continue
        x=float(b['station'])*4567.5
        pts=[(int(b[k]),int(h[k])) for k in ('upper','fore')]
        pts.extend((int(b[k]),int(k)) for k in ('8000','9000') if b[k])
        pts.extend((int(k),int(h[k])) for k in ('500','1000','2000','3000','4000','5000','6000') if h[k] and 7800<int(h[k])<int(h['fore']))
        if h['knuckle_fore'] and int(h['knuckle_fore'])<int(h['fore']):pts.append((int(b['knuckle_fore']),int(h['knuckle_fore'])))
        strips.append([(x,sign*y,z) for y,z in sorted(pts,key=lambda p:p[1])])
    for j,row in enumerate(strips[:-1]):
        x=row[0][0];end=strips[j+1][0][0]
        mid=[l[-1] for l in grid if x<l[0][0]<end]
        # Keep exact deck seam vertices, interpolate the other ordinates by section arc.
        for X,Y,Z in mid:
            a=np.array(row);b=np.array(strips[j+1]);t=(X-x)/(end-x)
            s=np.unique(np.r_[span(a),span(b)])
            m=np.column_stack([(1-t)*np.interp(s,span(a),A)+t*np.interp(s,span(b),B_) for A,B_ in zip(a.T,b.T)])
            m[0]=X,sign*Y,Z
            strips.append(m.tolist())
    strips.sort(key=lambda r:r[0][0])
    vv,ff=loft(strips)
    mesh('Bakzijde_'+side+'_St18_20',hull,vv,ff if sign==1 else [q[::-1] for q in ff],L+' 3/3','Tot bakdekrand, geen bakdekplaat; lineaire tussenprofielen.')
    line('Bakdekrand_'+side,[r[-1] for r in strips],L+' 3/3','station 18-20')
import dekken,opbouw4 as opbouw,trappen,uitrusting,beslag4,reling4,ruim4,mast4,kraan4,luiken4
main_z,bak_z=dekken.build(mesh,surface,line,group,ref,grid,stem,strips,deck,hull)
import kop5
kop5.build(mesh,surface,line,group,main_z,bak_z,grid)
def fitted(name,grp,v,f,src,note,*args):
    if name.startswith('Accommodatie_Onder'):
        v=[(x,y,main_z(x,y) if z==8300 else z) for x,y,z in v]
        note+=' Wandvoet begrensd op 8350 volgens 100-06A camber; verschil met CL-peil 8300.'
    return mesh(name,grp,v,f,src,note,*args)
for module in (opbouw,trappen,uitrusting):
    module.build(fitted,surface,line,group,ref)
trans=[(y,z) for x,y,z in grid[0]]
tz=8300+50*(5798-4900)/1800
trans+= [(4900,tz),(-4900,tz)]+[(-y,z) for y,z in trans[:0:-1]]
surface('Spiegel_werkvlak',hull,sh.Polygon(trans),lambda y,z:(-2200,y,z),L+' 1/3,2/3,3/3','CL 5076, gereduceerde camber volgens hoofddek; vlakke spiegelprojectie zonder doorvoeren. Aansluiting stroomlijnlichaam open.',True)
def plan(coords,u9):
    return [(5400+(u-u9)*700/11.1,(847.605-v)*7500/118.86) for u,v in coords]
def rounded(x,y,w,h,r):
    return sh.box(x+r,y+r,x+w-r,y+h-r).buffer(r,quad_segs=8)
boat=sh.Polygon(plan([(519.779,796.86),(567.299,796.86),(567.299,742.98),(641.399,742.98),(641.399,771.54),(686.159,771.54),(686.159,923.7),(641.399,923.7),(641.399,952.2),(560.999,952.2),(560.999,937.14),(519.779,937.14)],586.319))
# Match FR2/7/18, width 9600 and BB/SB outer edges of the accommodation to the corresponding deck boundaries.
def snap_deck(poly):
    def align(n,values):
        return next((k for k in values if abs(n-k)<5),n)
    return sh.Polygon([(align(x,[1200,4200,8900,11700]),align(y,[-6600,-4800,4800,6600])) for x,y in poly.exterior.coords])
boat=snap_deck(boat)
opening=rounded(5540,-1090,945,1890,50)
boat=boat.difference(opening).difference(rounded(1314,-1090,2777,2180,100))
bridge=sh.Polygon(plan([(805.319,771.54),(866.039,771.54),(875.879,743.82),(909.959,743.82),(909.959,758.04),(937.499,788.94),(937.499,906.24),(909.959,937.14),(909.959,951.42),(875.879,951.42),(866.039,923.7),(805.319,923.7)],821.219))
drawn=rounded(5540,-1090,798,1890,50)
for n,poly in [('Trapsparing_brug_getekend',drawn),('Trapsparing_brug_maattekst',opening)]:
    line(n,[(x,y,13700) for x,y in poly.exterior.coords],P+' 2/2','Conflict 798 / 945; maattekst als werkkeuze')
bridge=snap_deck(bridge).difference(opening)
comp=sh.Polygon(plan([(996.239,788.16),(1098.419,771.54),(1099.979,771.54),(1099.979,808.62),(1111.079,821.1),(1111.079,874.14),(1099.979,886.56),(1099.979,923.7),(1098.419,923.7),(996.239,907.02)],1001.939))
for name,poly,z,note in [('Bootdek',boat,11000,'Binnenste plaatrand; trapsparing 1890x945 R50 en grote opening lijnwerk R100. Kleine details open.'),('Brugdek',bridge,13700,'Brugtrapsparing voorlopig maattekst 1890x945 R50 in plaats van lijnbreedte 798. Zie beide referenties. Hoeken lijnwerk.'),('Kompasdek',comp,16500,'Buitenrand incl. voorlijn u1111.079. Drie cirkels niet als gaten bevestigd.')]:
    surface(name+'_nominaal',deck,poly,lambda x,y:(x,y,z),P+' 2/2 plattegrond + 1/2 CL','Vlak op nominale CL-hoogte, lokale welving onbevestigd. '+note)
    line(name+'_omtrek',[(x,y,z) for x,y in poly.exterior.coords],P+' 2/2','planprojectie')
for y in (2020,-2020):
    line('Kompas_cirkel_'+str(y),[(x,b,16500) for x,b in sh.Point(6800,y).buffer(1.32*700/11.1).exterior.coords],P+' 2/2','cirkel als lijnreferentie')
segments,handles=data()
for n,mask,z in [('plan',np.isin(handles,['4BBBA','4BBBB','4BBC6','4BBB8','4BBBE','4BBC5','4BBC9','4BBCB','4BBCD','4BBCF','4BBD3','4BBD5','4BBD7']),8300),('profiel',(segments[:,0]>-103.7)&(segments[:,0]<-101.8)&(segments[:,1]>213.7)&(segments[:,1]<225.9)&(segments[:,2]>-103.7)&(segments[:,2]<-101.8),0)]:
    pts=[((u+104.13443)*5400/12.06228+5400,(v-170.66438)*5400/12.06228 if z else 0,z or (v-195.21916)*5400/12.06228) for u,v in segments[mask].reshape(-1,2)]
    mesh('Trap_09_GA_'+n,ref,pts,[],GA,'Projectie incl. hulplijnen; geen tredenmodel',[(j,j+1) for j in range(0,len(pts),2)])
raw=json.loads((D/'ga_lijnwerk_en_ruim.js').read_text()[9:-1])
for fr in room:
    for i,(name,pts) in enumerate(raw[str(fr)]):
        side='BB' if i<15 else 'SB'
        vs=[]
        for x,z,y in pts:
            X=69100 if abs(x-51091.2416)<.01 else x+18000
            Y=-math.copysign(5600,y) if abs(abs(y)-5600)<4 else -y
            Z=3750 if abs(z-3750)<1 else z
            if Z==7800:Z=main_z(X,Y)
            vs.append((X,Y,Z))
        # Break the straight wall at the ends of the checked camber region.
        if name=='Wand' and i%15 in (5,6):
            x0,x1=vs[0][0],vs[1][0]
            vv=[]
            for X in sorted({x0,x1,*[row[0][0] for row in grid if x0<row[0][0]<x1]}):
                vv.extend([(X,vs[0][1],vs[0][2]),(X,vs[0][1],main_z(X,vs[0][1]))])
            vs=vv;faces=[(j,j+2,j+3,j+1) for j in range(0,len(vs)-2,2)]
        else:faces=[(0,1,2,3)]
        if side=='SB':faces=[q[::-1] for q in faces]
        mesh(f'FR{fr}_{side}_{name}_{i:02}',room[fr],vs,faces,GA+' + 110-01 + '+P+' 2/2','FR100/105/115, Y5600, Z1000/3750. Overige breedtes en Z7100 GA. Wandtop volgt hoofddek, eindaansluitingen voorlopig. '+sc['tankbank'])
import front8,achter7,boeg6,kraan6,gang6,hek6,ruim6,onder6
for mod in (front8,achter7,beslag4,reling4,ruim4,mast4,kraan4,boeg6,kraan6,gang6,hek6,ruim6,onder6):
    mod.build(mesh,surface,line,group,ref,main_z,bak_z)
moves=luiken4.build(mesh,surface,line,group,ref,R)
coam=group('06_Luikhoofd_einden',(.55,.33,.18))
support=P+' hoofddek FR27/115; 110-01 normaalspant; Rodenstaal PD-0020778.001 C profiel'
status='Bruto aansluiting op dekrand. Bovenrand Z9300 doorgezet, eindversterkingen en oplegblokken onbevestigd.'
for side,sg in [('BB',1),('SB',-1)]:
    y=sg*5600
    for tag,l,r in [('achter',18000,22900),('voor',73080,79600)]:
        xs=[l]+[row[0][0] for row in grid if l<row[0][0]<r]+[r]
        pts=[(x,y,z) for x in xs for z in (main_z(x,y),9300)]
        faces=[(j,j+1,j+3,j+2) for j in range(0,len(pts)-2,2)]
        mesh('Luikhoofd_'+tag+'_'+side,coam,pts,faces if sg>0 else [f[::-1] for f in faces],support,status)
        surface('Luikhoofd_strook_'+tag+'_'+side,coam,sh.box(l,5600,r,6040),lambda x,w:(x,sg*w,9300),support,status+' 440 breed als in normaalspant, extrapolatie.',sg<0)
for name,x in [('achter',18000),('voor',79600)]:
    contour=[(y,main_z(x,y)) for y in [-5600,-4900,4900,5600]]+[(5600,9300),(-5600,9300)]
    surface('Luikhoofd_dwars_'+name,coam,sh.Polygon(contour),lambda y,z:(x,y,z),support,status,x==18000)
sc.frame_start=1;sc.frame_end=2
sc.timeline_markers.new('Dicht',frame=1);sc.timeline_markers.new('Gestapeld',frame=2)
for o in sc.objects:
    if o.name[:8] not in moves or ref[0] in o.users_collection:continue
    o['stapel_m']=moves[o.name[:8]]
    for frame in (1,2):
        o.location=Vector(moves[o.name[:8]])*(frame-1)
        o.keyframe_insert(data_path='location',frame=frame)
    for fc in o.animation_data.action.fcurves:
        for k in fc.keyframe_points:k.interpolation='CONSTANT'
sc.frame_set(1)
with open(R/'objecten.csv','w',newline='',encoding='utf8') as out:
    w=csv.writer(out);w.writerow(['object','groep','bron','beperking','vertices','vlakken']);w.writerows(register)
bpy.ops.object.select_all(action='DESELECT')
bpy.context.preferences.filepaths.save_version=0
bpy.ops.wm.save_as_mainfile(filepath=str(R/'Douwe-S-R8.blend'))
bpy.ops.wm.open_mainfile(filepath=str(R/'Douwe-S-R8.blend'),use_scripts=False)
for fr in room:
    groups=[c for c in bpy.context.scene.collection.children if '01_'<=c.name<'29_']
    for frame,suffix in [(1,''),(2,'-open')]:
        bpy.context.scene.frame_set(frame)
        bpy.ops.object.select_all(action='DESELECT')
        coords={}
        for c in groups:
            c.hide_viewport=False
            for o in c.objects:
                o.select_set(True)
                coords[o.name]=dict(v=[tuple(o.matrix_world@p.co) for p in o.data.vertices],f=[list(p.vertices) for p in o.data.polygons],e=[list(e.vertices) for e in o.data.edges if e.is_loose])
        Path(f'model{fr}{suffix}.json').write_text(json.dumps(coords))
        bpy.ops.export_scene.gltf(filepath=str(R/f'Douwe-S-R8-FR{fr}{suffix}.glb'),export_format='GLB',use_selection=True,export_extras=True,export_yup=True,use_mesh_edges=True,export_animations=False,export_current_frame=True)
print('R8 saved',len(coords))
