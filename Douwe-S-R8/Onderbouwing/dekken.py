"""R3 werkvlakken. Alle lengtes in mm. Zie controle.md voor bronconflicten."""
import csv
import numpy as np
import shapely as sh
from romp import xy,intersect,D

def build(mesh,surface,line,group,ref,grid,stem,strips,deck,hull):
    src='SC4458-110-02 FINAL 1/2 hoofddek; SC4458-100-06A 1-3/3'
    fore='SC4458-110-02 FINAL 2/2 bakdek; SC4458-100-06A 2-3/3'
    # Match the actual moulded edges, including the stem endpoint.
    outer=np.array([row[-1] for row in grid]+[(np.interp(7800,stem[:,1],stem[:,0]),0,7800)])
    X,Y,Z=outer.T
    def main_z(x,y):
        # 50 at y4900; clip the slope where the side no longer reaches 6700.
        return np.interp(x,X,Z)+max(0,np.interp(x,X,Y)-max(4900,abs(y)))*50/1800
    def plan(pts):
        return [(18000+(u-391.499)*61600/(1401.419-391.499),(744.78-v)*5600/91.8) for u,v in pts]
    def box(u,v,U,V,r=0):
        (l,t),(w,b)=plan([(u,v),(U,V)])
        rect=sh.box(l+r,b+r,w-r,t-r)
        return rect.buffer(r,quad_segs=6) if r else rect
    holes=[box(330.839,732.48,350.519,757.08), box(102.239,771.66,115.319,785.58,50),
           box(151.319,658.86,164.459,672,90),box(62.339,754.62,75.419,767.7,90),
           box(225.119,723.48,250.499,736.56),
           sh.Polygon(plan([(118.799,694.8),(130.859,694.8),(130.859,721.56),(163.199,721.56),(163.199,768),(118.799,768)])),
           box(1413.719,716.1,1438.319,740.7,50),box(1426.019,792.48,1439.159,805.62,50),
           box(1480.979,735.78,1498.979,753.78,50),
           box(1481.039,713.7,1498.919,731.58,50),box(1481.039,757.98,1498.919,775.86,50)]
    # Openings without a dimensioned corner: preserve the vector bounds, not an invented fillet.
    cut=sh.union_all([sh.box(18000,-5600,79600,5600),*holes])
    def assemble(name,grp,regions,z,source,note):
        vs={};faces=[]
        for region in regions:
            for t in sh.constrained_delaunay_triangles(region).geoms:
                if t.area<.001:continue
                ids=[vs.setdefault((round(x,4),round(y,4)),len(vs)) for x,y in list(t.exterior.coords)[:-1]]
                if len(set(ids))==3:faces.append(ids if t.exterior.is_ccw else ids[::-1])
        mesh(name,grp,[(x,y,z(x,y)) for x,y in vs],faces,source,note)
    def panels():
        for (x,w,_),(u,r,_) in zip(outer,outer[1:]):
            section=sh.Polygon([(x,-w),(u,-r),(u,r),(x,w)]).difference(cut)
            for a,b in [(-7000,-4900),(-4900,4900),(4900,7000)]:
                yield section.intersection(sh.box(x,a,u,b))
    assemble('Hoofddek_met_sparingen',deck,panels(),main_z,src,
             'Zijde uit romp; dekknik 4900/6700 camber 50. Versmalde einden en zeeg voorlopig. FR27-115 luik; overige openingen lijn-afgeleid, niet compleet.')
    for i,g in enumerate(holes):
        line(f'Hoofddek_plan_{i}',[(x,y,main_z(x,y)) for x,y in g.exterior.coords],src,'Vectorgrenzen hoofddek, hoekdetails niet alle bevestigd')
    # Forecastle aft boundary at FR119. Source profile gives different levels at CL and side.
    edge=np.array([row[-1] for row in strips])
    edge[:,1]=abs(edge[:,1])
    aft=82000
    aft_z=edge[0,2]-(edge[0,0]-aft)*(edge[1,2]-edge[0,2])/(edge[1,0]-edge[0,0])
    tip=stem[-1,0]
    foreline=xy(75,True)
    bow=[(aft,6700,aft_z),*edge.tolist()]
    for x in np.linspace(91350,tip,25)[1:-1]:
        y=intersect(foreline,x)
        if y:bow.append((x,y[0],np.interp(x,[91350,tip],[10180,10199])))
    bow.append((tip,0,10199))
    bx,by,bz=np.array(bow).T
    # 110-02, u1183.079 at FR119; spacing 9.51 pt. Paired squares in forecastle plan.
    def fcbox(u,v,U,V):
        return sh.box(aft+(u-1183.079)*600/9.51,(847.605-V)*600/9.51,
                      aft+(U-1183.079)*600/9.51,(847.605-v)*600/9.51)
    openings=sh.union_all([fcbox(1221.539,817.08,1239.779,835.32),fcbox(1221.539,859.86,1239.779,878.1),
                            *[sh.Point(82500,y).buffer(400,quad_segs=24) for y in (-2550,2550)]])
    plate=sh.Polygon(list(zip(bx,by))+list(zip(bx[-2::-1],-by[-2::-1]))).difference(openings)
    def forecastle():
        for l,r in zip(bx,bx[1:]):yield plate.intersection(sh.box(l,-7000,r,7000))
    assemble('Bakdek_FR119',deck,forecastle(),lambda x,y:np.interp(x,bx,bz),fore,
             'Langszeeg uit tabel; dwarswelving onbevestigd. R5: Ø800 onder beide ventilatoren als dekdoorvoer geïnterpreteerd, 500 voor FR119, Y uit plan. Zie kop5.md.')
    # Swept fore shell forward of station 20 from actual longitudinal curves.
    # Ring at FP retains table points. Use intersections at 8 and 9 metres as available.
    from romp import loft
    for sign,side in [(1,'BB'),(-1,'SB')]:
        def top(x):return (x,np.interp(x,bx,by),np.interp(x,bx,bz))
        def lower(x):return (x,np.interp(x,X,Y),7800.)
        rows=[np.abs(strips[-1])]
        for x in sorted(set(X[X>91350])|set(bx[(bx>91350)&(bx<tip)])):
            low=lower(x) if x<=X[-1] else (x,0,np.interp(x,stem[:,0],stem[:,1]))
            row=[low]
            for level,idx in [(8000,53),(9000,74)]:
                hits=intersect(xy(idx,True),x)
                if hits and level>low[2]:row.append((x,hits[0],level))
            rows.append(row+[top(x)])
        vs,fs=loft(rows)
        vs=np.vstack([vs,[tip,0,10199]])
        for i in range(len(vs)-1-len(rows[-1]),len(vs)-2):fs.append((i,i+1,len(vs)-1))
        mesh('Bakzijde_'+side+'_FP',hull,vs*[1,sign,1],fs if sign==1 else [f[::-1] for f in fs],fore,
             'Voorsteven en waterlijnen 8000/9000; interpolatie, niet vrijgegeven als sluitplaat.')
        wall=[lower(aft),top(aft)]
        vs,fs=loft([wall,np.abs(strips[0])])
        mesh('Bakzijde_'+side+'_FR119',hull,vs*[1,sign,1],fs if sign==1 else [f[::-1] for f in fs],fore,
             'Aanzet FR119 tot station 18; achterhoek niet gedetailleerd.')
    # Actual bulwark edges, not inferred railings. Straight ruled patches only above deck.
    B=list(csv.DictReader(open('breedte_R2.csv')));H=list(csv.DictReader(open(D/'offsets_height.csv')))
    for sign,side in [(1,'BB'),(-1,'SB')]:
        for name,indices in [('Achter',range(0,12)),('Voor',range(24,29))]:
            pairs=[]
            for j in indices:
                x=-2200 if j==0 else float(B[j]['station'])*4567.5
                low=top(x) if j>=24 else (x,int(B[j]['upper']),int(H[j]['upper']))
                high=(x,int(B[j]['bulwark']),int(H[j]['bulwark']))
                pairs.append([low,high])
            if name=='Voor':
                for x in bx[bx>91350]:
                    hits=intersect(xy(73,True),x)
                    if hits or x==tip:pairs.append([top(x),(x,hits[0] if hits else 0,np.interp(x,[91350,tip],[11185,11200]))])
            vv,ff=loft(pairs)
            mesh(f'Verschansing_{name}_{side}',hull,vv*[1,sign,1],ff if sign==1 else [t[::-1] for t in ff],
                 'SC4458-100-06A 1-3/3','Bruto tussen dek- en verschansingslijn. Geen uitsparingen of plaatdikte; geen reling.')
    return main_z,lambda x:float(np.interp(x,bx,bz))
