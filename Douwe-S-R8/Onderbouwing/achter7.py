"""SC4458: buitenwerk bij de accommodatie. Alle maten in mm; zie achter7.md."""
import numpy as np
from ga import data

def build(mesh,surface,line,group,ref,main_z,bak_z):
    white=group('23_Achteropbouw',(.82,.83,.81))
    black=group('24_Schoorsteenkap',(.018,.023,.03))
    steel=group('25_Achterdek',(.27,.31,.33))
    boat=group('26_Hulpboot',(.85,.19,.025))
    arm=group('27_Bootdavit',(.87,.53,.045))
    G='SC4458-100-05 GA '
    W='SC4458-260-09B '
    P='SC4458-110-02 FINAL '
    F=G+'49514/15 49555 4C42F; '+W+'Boatdeck Funnel; '+P+'1/2 CL, 2/2 bootdek en brugdek'
    def bands(name,g,rows,source,note):
        n=len(rows[0])
        assert all(len(row)==n for row in rows)
        faces=[]
        for j in range(len(rows)-1):
            for i in range(n):
                a=j*n+i;b=j*n+(i+1)%n
                faces.extend([(a,b,b+n),(a,b+n,a+n)])
        mesh(name,g,[p for r in rows for p in r],faces,source,note)
    def rect(x,X,y,Y,z):
        return [(u,v,z(u,v) if callable(z) else z) for u,v in [(x,y),(X,y),(X,Y),(x,Y)]]
    def plate(name,g,ring,src,note):
        mesh(name,g,ring,[tuple(range(len(ring)))],src,note)
    def strokes(name,g,segs,src,note):
        mesh(name,g,[p for seg in segs for p in seg],[],src,note,[(2*i,2*i+1) for i in range(len(segs))])
    # Frame beneath the existing top plane, matched in XZ and YZ.
    src=G+'49CE1-7 49CF5-49D04 49D1A/B 4ABCA-D 4ABD0-E 4ABE0'
    bands('Dakplatform_Rand',white,[rect(10156,11911,-881,874,z) for z in (18022,18067)],
          src,'Zijranden tussen boven- en onderlijn, rechte uiteinden.')
    posts=[[(x,y,16500),(x,y,18022)] for x in (10141,11933) for y in (-852,844)]
    posts.extend([[(10141,y,z),(11933,y,z)] for z in (17015,17370) for y in (-852,844)])
    posts.extend([[(11933,-852,z),(11933,844,z)] for z in (17074,17274,17644)])
    strokes('Dakplatform_Steunprojectie',white,posts,src,
            'Projectielijnen; onderbrekingen achter railing overbrugd, koppeling hoeken volgens symmetrie. Geen bewezen staanderprofiel.')
    # The port roof and bridge wing are visible on the port quarter photograph.
    src=G+'49AC4-D 4982D/E 4987B-F; '+P+'2/2; foto 20.31.10 (1)'
    note='BB werkprojectie langs getekende dekrand, regelpeilen gespiegeld van SB. Posities BB-stijlen onbevestigd.'
    rails=[]
    for run,levels in [([(5400,4800),(8226,4800),(8847,6548),(10993,6548)],(13970,14304,14659)),
                       ([(10993,5650),(12444.5,4737)],(13948,14296,14659)),
                       ([(5040,3750),(11484,4800)],(17096,17459))]:
        for z in levels:
            rails.extend([[(x,y,z),(X,Y,z)] for (x,y),(X,Y) in zip(run,run[1:])])
    rails.extend([[(x,4800,13700),(x,4800,14659)] for x in (6096,7496)])
    for x in (5515,6096,7496,8896,10296,11207.5):
        y=3750+(x-5040)*1050/6444
        rails.append([(x,y,16500),(x,y,17459)])
    strokes('Brug_BB_Randprojectie',white,rails,src,note)
    # Lower deck: preserve the inset for the transverse stair at the BB aft corner.
    lower=W+'Maindeck 169.379–228.599; '+G+'4A28D 4A394 4A3A9/A 4A298; SC4458-220-01 hoofddek'
    note='Bruto buitenwand tot bootdek; doorgangen en drempels niet uitgesneden. Onderzijde op gemodelleerd hoofddek.'
    foot=[(1200,-4000),(4200,-4000),(4200,3200),(2200,3200),(2200,1496),(1200,1496)]
    bands('Casing_Dekberging_Noodgenerator',white,[[(x,y,main_z(x,y)) for x,y in foot],[(x,y,11000) for x,y in foot]],lower,note)
    # 110-02: x1200 at boat deck, x1500 at the top. Width from the
    # 260-09B plan, not the width of the opening through the deck.
    note='Buitenbreedte 2400 volgens bootdekplan, constant boven bootdek als werkhypothese. Achtervlak helt voorover.'
    bands('Schoorsteen_Schacht',white,[rect(1200,4200,-1200,1200,11000),
          rect(1504,4200,-1200,1200,17281)],F,note)
    def lip(x,y):return 17785+(x-644)*104/3897
    bands('Schoorsteen_Kap',black,[rect(1504,4200,-1200,1200,17281),rect(644,4541,-1200,1200,lip)],F,
          'Uitkraging uit profiel, zijkanten op schachtbreedte. Geen bekende dwarsuitkraging.')
    plate('Schoorsteen_Kapvlak',black,rect(644,4541,-1200,1200,lip),F,'Bruto bovenvlak; doorvoeren niet uitgesneden.')
    circle=[(np.cos(t),np.sin(t)) for t in np.arange(48)*np.pi/24]
    # Section strips through matched silhouette edges. Only the projected
    # XZ edges are measured; round sections are an explicit interpretation.
    for key,pairs,src in [
        ('Hoofd',[(2393,lip(2393,0),2993,lip(2993,0)),(2393,17948,2993,18059),
                   (2304,18148,2822,18489),(2119,18333,1830,19474)],'49ABD 49AC3 49D2A-D 49D38'),
        ('Klein',[(3644,lip(3644,0),3807,lip(3807,0)),(3644,17956,3807,17956),
                   (3615,18022,3726,18133),(3400,18237,3319,18541)],'49AB4-9 49D3A/B')]:
        sections=[]
        for x,z,X,Z in pairs:
            r=(pairs[0][2]-pairs[0][0])/2
            sections.append([((x+X+(X-x)*c)/2,r*s,(z+Z+(Z-z)*c)/2) for c,s in circle])
        bands('Uitlaat_'+key,black,sections,G+src+'; foto 20.31.10 (1)',
              'Gebogen zijcontour; CL en constante dwarsbreedte volgens voet als hypothese. Mond schuin afgesneden.')
    # Stern rail between the existing R6 side sheer vertices.
    src=G+'4BB41 49586; SC4458-100-06A spiegel'
    ys=[-5798,-4900,4900,5798]
    v=[pt for y in ys for pt in [(-2200,y,main_z(-2200,y)),(-2200,y,9350)]]
    mesh('Hek_Dwarsverschansing',white,v,[(j,j+1,j+3,j+2) for j in (0,2,4)],src,
         'Bruto op spiegel X−2200; GA toont helling naar −2044, niet gecombineerd met verticale R6-zijranden.')
    line('Hek_helling_GA',[(-2244,0,8296),(-2044,0,9341)],src,'Profielconflict met spiegelrand.')
    def drum(name,g,axis,at,shape,src,note):
        rings=[]
        for t,r in shape:
            rings.append([((t,at[0]+r*c,at[1]+r*s) if axis=='X' else
                          (at[0]+r*c,at[1]+r*s,t)) for c,s in circle])
        bands(name,g,rings,src,note)
    # F1 forward warping end already in beslag4.
    src='SC4458-220-01 F1 hoofddek 10/11; as 625, Y2020'
    z=main_z(-490,2020)+625
    drum('Achterlier_Trommel',steel,'X',(2020,z),[((u-135.659)/.01322,r/.01322) for u,r in
        [(125.039,7.53),(125.219,7.53),(125.219,2.43),(133.139,2.43),(133.139,7.53),(133.319,7.53)]],
        src,'Flensranden en kern uit plan, horizontale as. Geen aandrijving of fundatie.')
    # Two raft canisters and support centre-planes.
    src=W+'Boatdeck Liferaft; '+G+'53140/48/51/52/61/62'
    for s,side in [(1,'BB'),(-1,'SB')]:
        drum('Reddingsvlot_'+side,white,'X',(s*6190,11540.5),
             [(7481,111),(7533,215),(7615,296.5),(8615,296.5),(8696,215),(8748,111)],
             src,'GA-profiel op dwarshart uit plan. Ronde doorsnede benaderd, kapuiteinden volgens contour.')
        for x,X in [(7467,7481),(8763,8748)]:
            ring=[(X,s*6190+111*c,11540.5+111*d) for c,d in circle]
            mesh(f'Reddingsvlot_{side}_{x}',white,ring+[(x,s*6190,11540.5)],
                 [(i,(i+1)%48,48) if x>X else (48,(i+1)%48,i) for i in range(48)],src,'GA-eindpunt op as.')
        strokes('Vlotsteun_'+side,steel,[[(x,s*6190,z) for z in (11000,11393)] for x in (7889,8333)],
                src,'Projectie steun, breedte onbekend.')
    # 260-09B plan and GA longitudinal registration differ. Keep the GA
    # sheer in XZ and use the plan for Y. No extrapolation of a keel.
    src=W+'Boatdeck SB; '+G+'52C8E–52CA1'
    cy=(225.48-302.46)/.01974
    stations=[(205.979,302.46),(206.639,298.38),(221.339,288.54),(225.359,288.66),
              (233.219,286.08),(253.379,285.06),(264.059,285.78),(270.299,285.84),
              (277.559,286.74),(284.219,287.94),(285.599,302.46)]
    path=[]
    for u,vv in stations:
        t=(u-205.979)/(285.599-205.979)
        path.append((370+4000*t,cy+(302.46-vv)/.01974,12141+148*t,12200+133*t))
    path+=[(x,2*cy-y,z,Z) for x,y,z,Z in path[-2:0:-1]]
    bands('Hulpboot_SB_Boordrand',boat,[[(x,y,p[k]) for x,y,*p in path] for k in (0,1)],src,
          'Buitenlijn symmetrisch om planas, GA-lengte 4000; boegboog tussen planpunten benaderd. Geen onderwatervorm.')
    raw,handles=data()
    arr=(raw+[116.19671,-195.21916]*2)*(5400/12.06228)
    def trace(name,g,lo,hi,y,src):
        seg=arr[(handles>=lo)&(handles<=hi)].reshape(-1,2,2)
        seg=seg[np.linalg.norm(seg[:,0]-seg[:,1],axis=1)>.1]
        mesh(name,g,[(x,y(x),z) for x,z in seg.reshape(-1,2)],[],src+' '+lo+'–'+hi,
             'Zijprofiel op planas. Geen materiaaldoorsnede of bewezen dwarsdiepte.',
             [(2*i,2*i+1) for i in range(len(seg))])
    trace('Hulpboot_SB_Profiel',boat,'52C8E','52D94',lambda x:cy,src)
    src=W+'Boatdeck SB; '+G+'5305B-D 52F92 53038/39'
    drum('Davit_SB_Voet',arm,'Z',(5389,-5720),[(11000,285),(11919,285),(11919,181.5),(13081,181.5)],src,
         'As op GA-X, Y uit draaicirkel plan. Ronde voet en gereduceerde staander geïnterpreteerd.')
    trace('Davit_SB_Giek',arm,'52EF6','5305A',lambda x:-5720+(5389-x)*np.tan(np.pi/6),src)
