"""Douwe-S R5. Werf-mm. Zie kop5.md voor registratie en beperkingen."""
import numpy as np
import shapely as sh
from ga import data
from romp import loft

GA='SC4458-100-05 DWG '
P='SC4458-110-02 FINAL '
L='SC4458-100-06A 3/3 '

def build(mesh,surface,line,group,main_z,bak_z,grid):
    fore=group('14_Kop_en_golfbreker',(.80,.81,.79))
    vents=group('15_Ruimventilatie',(.77,.79,.78))
    a,h=data()
    profile=(a+[116.19671,-195.21916]*2)*(5400/12.06228)
    ids=np.array([int(k,16) for k in h])
    # Louver strokes only, not the opening diagonals.
    bars=profile[((ids>=0x4983F)&(ids<=0x49850))|((ids>=0x49863)&(ids<=0x49876)&(ids!=0x4986B))]
    assert len(bars)==37 and np.allclose(bars[:,1],bars[:,3])
    edge=np.array([row[-1] for row in grid])
    def beam(x):return np.interp(x,edge[:,0],edge[:,1])
    for s,side in [(1,'BB'),(-1,'SB')]:
        src=GA+'4A8D1/2 4A3AD/BC 49285 49327 53946; '+P+'2/2 FORECASTLE DECK'
        note='FR119 als datum. Y-hart 2550 uit plan. GA daklijn, buitenvlakken zonder plaatdikte. Geen inwendige kanaalvorm.'
        # Same fore and aft heights at both sides; bases follow the R4 forecastle sheer.
        x0,x1=82000,83000
        y0,y1=s*2050,s*3050
        roof=[(x0,14289),(82400,14289),(x1,13948)]
        path=[(x0,bak_z(x0)),*roof,(x1,bak_z(x1)),(82215,bak_z(82215))]
        prefix='Vent_voor_'+side
        for i,(y,title) in enumerate([(y0,'binnen'),(y1,'buiten')]):
            surface(prefix+'_'+title,vents,sh.Polygon(path),lambda x,z:(x,y,z),src,note,(i==1)==(s>0))
        for j,(l,r) in enumerate(zip(path,path[1:4])):
            (x,z),(X,Z)=l,r
            pts=[(x,y0,z),(X,y0,Z),(X,y1,Z),(x,y1,z)]
            mesh(prefix+('_achter','_dak','_dakschuin')[j],vents,pts,[(0,1,2,3) if s>0 else (3,2,1,0)],src,note)
        surface(prefix+'_front',vents,sh.box(min(y0,y1),bak_z(x1),max(y0,y1),13948),
                lambda y,z:(x1,y,z),src,note)
        line(prefix+'_klep_profiel',[(x0,s*2550,z) for z in (12289,14193)],
             GA+'49326 49361/63/64','Hoogtebereik klepsymbool; geen breedte uit zijaanzicht.')
        # Behind the hold, separate the outer casing from the grilles.
        src=GA+'4A301/302/30E/30F/323/340 49531-4F 4983E-78; '+P+'1/2 hoofddek, brugdek 2/2'
        note='Achterkast X gekoppeld aan opbouw FR18; Z begrensd op brugdek. BB-opening gespiegeld uit SB-profiel. Geen vrije doorlaat berekend.'
        prefix='Vent_achter_'+side
        inn,out=(615,2015) if s>0 else (622,2015)
        lo,hi=11700,12493
        base=main_z(lo,s*out)
        assert abs(main_z(hi,s*inn)-base)<.01
        slots=[sh.box(11745,z,12448,Z) for z,Z in [(10541,12037),(12193,13541)]]
        wall=sh.box(lo,base,hi,13700)
        surface(prefix+'_buiten',vents,wall.difference(sh.union_all(slots)),lambda x,z:(x,s*out,z),src,note,s>0)
        surface(prefix+'_binnen',vents,wall,lambda x,z:(x,s*inn,z),src,note,s<0)
        surface(prefix+'_front',vents,sh.box(inn,base,out,13700),lambda y,z:(hi,s*y,z),src,note,s<0)
        lines=[[(11745,s*out,z),(12448,s*out,z)] for _,z,_,_ in bars]
        lines.extend([[(12093,s*out,z),(12093,s*out,Z)] for z,Z in [(10541,12037),(12193,13541)]])
        mesh(prefix+'_roosterlijnen',vents,[p for pair in lines for p in pair],[],src,
             note+' Getekende horizontale lijnen en middenstijlen, geen lameldiepte.',[(2*i,2*i+1) for i in range(len(lines))])
        line(prefix+'_scheiding',[(lo,s*(1215 if s==1 else 1222),base),(hi,s*(1215 if s==1 else 1222),base)],
             src,'Scheidingslijn plan; bij BB Hold vent./entr., geen deurmaat aangenomen.')
        # Sheer transition. Keep both the WL and the deck-edge ordinates at stations 17 and 17½.
        src=L+'St16–18; '+GA+'494F1 4A757/8 4A884/5 49387'
        note='Werkvlak tussen dek en boordrand. Tabel vóór GA. Tussenprofielen interpolatie, geen plaatdikte.'
        topx=[72889,73080,77647.5,79931.25,81022,82215]
        topz=[7837,7908,9678,10564,11000,11025]
        rows=[];rim=[]
        for x in sorted({*topx,*[x for x in edge[:,0] if topx[0]<x<82000],82000}):
            z=np.interp(x,topx,topz)
            rim.append([(x,s*y,z) for y in (6541 if s>0 else 6548,6700)])
            if x>82000:continue
            row=[(x,s*beam(x),7800)]
            if x in (77647.5,79931.25):
                row.extend([(x,s*(6700 if x==77647.5 else 6331),8000),(x,s*6700,9000)])
            if x==82000:row.append((x,s*6700,bak_z(x)))
            row.append((x,s*6700,z))
            rows.append(row)
        for tag,strips in [('Oploop',rows),('Bovenrand',rim),('Aansluiting',[rows[-1][1:],[(82215,s*6700,9975),(82215,s*6700,11025)]])]:
            v,f=loft(strips)
            mesh('Kop_'+tag+'_'+side,fore,v,f if (s>0)!=(tag=='Bovenrand') else [q[::-1] for q in f],src,note)
    # The duct back faces occupy the two gaps in the transverse screen.
    src=GA+'4A3DC 4BB3A/B; '+P+'1/2 profiel en hoofddek, 2/2 bakdek'
    face=[(y,main_z(82000,y)) for y in (-beam(82000),-4900,4900,beam(82000))]
    face.extend([(6700,bak_z(82000)),(-6700,bak_z(82000))])
    surface('Kop_Bakschot_FR119_bruto',fore,sh.Polygon(face),lambda y,z:(82000,y,z),src,
            'Bruto achterwand bak tussen bestaande zijden. BB deur alleen plan; geen doorgang of netto schotvorm bevestigd.',True)
    line('Kop_Bakschot_deur_BB',[(82000,y,main_z(82000,y)) for y in (3815,4533)],src,
         'GA deursymbool op dek geprojecteerd, hoogte en drempel onbekend.')
    src=GA+'4A939/F 4A944 4A9CA 4A8C6 49387; '+P+'2/2 FR119; foto 20.31.11 (1)'
    for name,y,Y in [('SB',-5852,-3050),('midden',-2050,2050),('BB',3050,5844)]:
        surface('Golfbreker_'+name,fore,sh.box(y,bak_z(82000),Y,11015),lambda u,z:(82000,u,z),
                src,'Dwarswand bij bakdekrand; bovenpeil voorlopig gelijk aan boordrand GA. Doorlopend midden volgens foto. Geen dikte.',True)
