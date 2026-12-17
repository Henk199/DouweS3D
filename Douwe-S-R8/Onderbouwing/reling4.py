"""Douwe-S: projectiestroken en hartlijnen, mm vanaf AP/CL/BL. Zie reling4.md."""


def build(mesh, surface, line, group, ref, main_z, bak_z):
    grp = group('08_Relingen', (.83, .79, .63))
    ga = 'SC4458-100-05 DWG '
    gang = ga + '49D9D-A0, 4A751-6; SC4458-220-01 profiel en plan'
    boat = ga + '5313F,53169-53294,4AB20-27,4AB64-8F; 110-02 bootdek'
    bridge = ga + '4982D/E,4987B-F,499C6-9,49BF9-C,4AAE8-FA,4AC40-43; 110-02 brugdek'
    roof = ga + '49AC4-D,4AB01-1C,4AB94-A2; 110-02 kompasdek'
    axis = 'Hartlijn uit projecties; geen doorsnede of diameter. '
    band = 'Open projectiestrook, geen profiel of plaatdikte. '

    def wire(name, pts, src, note):
        # Keep unsectioned members visible as loose edges, also in the source set.
        edges = [(i, i+1) for i in range(len(pts)-1)]
        mesh(name, grp, pts, [], src, axis+note, edges)
        line('As_'+name, pts, src, axis+note)

    def strip(name, path, offset, src, note, center=True):
        # Pair corresponding projected boundaries, without guessing a section.
        verts = [tuple(p[j]+t*offset[j] for j in range(3))
                 for p in path for t in (-.5, .5)]
        faces = [(i, i+2, i+3, i+1) for i in range(0, len(verts)-2, 2)]
        mesh(name, grp, verts, faces, src, band+note)
        if center:
            line('As_'+name, path, src, axis+note)

    def rail(name, xy, z, height, src, note):
        strip(name, [(x,y,z) for x,y in xy], (0,0,height), src, note)

    def post(name, x, y, bottom, top, width, src, note, transverse=False):
        pts = [(x,y,bottom), (x,y,top)]
        if width:
            strip(name, pts, (0,width,0) if transverse else (width,0,0), src, note)
        else:
            wire(name, pts, src, note)

    for side, s, y, inner, outer, forward in (
        ('BB', 1, 6633.35, 6533.3, 6696.3, 6540.7),
        ('SB', -1, -6640.75, -6540.7, -6703.7, -6548.2),
    ):
        # Both plan contours have the same X endpoints as the upper profile.
        strip('Gangboord_Boven_'+side, [(20081.5,y,8762.95),(75333.4,y,8762.95)],
              (0,51.9,0), gang, 'Planbreedte op middenhoogte. Onderlijn korter.')
        for label, x0, x1, z in [('Midden',21763,74296.3,8392.6),
                                 ('Onder',23229.6,73400,8037)]:
            wire('Gangboord_'+label+'_'+side, [(x0,y,z),(x1,y,z)], gang,
                 'Y volgens bovenregel. Eigen getekende eindpunten.')

        for label, a, b, inside, handles in (
            ('Achter', (3333.3,9340.7), (10496.3,9340.7), inner, '496B5,4A38A/F,4A392/3'),
            ('Achter2', (11496.3,9340.7), (17777.8,9340.7), inner, '49536,4A38A/F'),
            ('Afloop', (17777.8,9340.7), (24074.1,7837), inner, '495DB,4A386/8'),
            ('Oploop', (72888.9,7837), (81022.3,11000), forward, '494F1,4A757/8,4A884/5'),
        ):
            path = [(x,(inside+outer)/2,z) for x,z in (a,b)]
            if label!='Oploop': # R5: replace GA strip with the registered offset edge.
                strip('Verschansing_Rand_'+label+'_'+side, path, (0,abs(outer-inside),0),
                      ga+handles, 'Bovenaanzicht over profielrand; geen sluiting of verlenging.', False)
            line('Binnenrand_'+label+'_'+side, [(x,inside,z) for x,z in (a,b)],
                 ga+handles, 'Geprojecteerde binnenkant randstrook.')

        # Forward end of the outboard boat deck at FR14, not the centreline front.
        out, mid = (6526,5555.5) if s==1 else (-6533,-5559)
        wall = s*4800
        rail('Boot_Front_'+side, [(8900,wall),(8900,out)], 11974,52,boat,'FR14, wand tot hoek.')
        for i,(end,z) in enumerate(((5837,11259),(5756,11600))):
            wire(f'Boot_Front_{side}_{i}',[(8900,wall,z),(8900,s*end,z)],boat,
                 'Alleen zichtbaar deel tot uitrusting.')
        for i,(yy,w) in enumerate(((mid,45 if s==1 else 52),(out,60 if s==1 else 44))):
            post(f'Boot_Frontstijl_{side}_{i}',8900,yy,11000,11970,w,boat,'Voet op bootdek.',True)

        # Both bridge wings visible in front elevation; only SB longitudinally.
        rail('Brug_Vleugel_'+side, [(10993,s*5650),(10993,s*6548)],14659,44,
             bridge,'Buitenste dwarsdeel, projectie op voorrand vleugel.')

    note = 'SB-profiel op buitenste bootdekrand. Kettingsymbool vereenvoudigd tot lijn.'
    for i,(x,w) in enumerate(((1233,22),(1888.5,15),(3100,8),(3796,22),
                              (5700,22),(6581.5,23),(7333.5,15))):
        post(f'Boot_SB_Stijl_{i}',x,-5650 if x<3796 else -6533,11000,11993,w,boat,note)
    for i,z in enumerate((11222,11615,11993)):
        wire(f'Boot_SB_Ketting_{i}',[(1233,-5650,z),(3796,-5650,z)],boat,note)
        wire(f'Boot_SB_Ketting_voor_{i}',[(3796,-6533,z),(7326,-6533,z)],boat,note)
    rail('Boot_SB_Voor',[(7333,-6533),(8855,-6533)],11988.5,37,boat,'5316D/E, eindpunten gemiddeld.')

    note = 'Brugfront X uit hoekstijl 4987E/F; voet op brugdek.'
    rail('Brug_Front',[(12444.5,-4741),(12444.5,4733)],14659,44,bridge,note)
    for i,z in enumerate((13948,14296)):
        wire(f'Brug_Front_{i}',[(12444.5,-4711,z),(12444.5,4719,z)],bridge,note)
    for i,y in enumerate((-4737,-3933,-2674,-1333,0,1341,2674,3941,4741)):
        w = {-4737:52,4741:44}.get(y)
        post(f'Brug_Frontstijl_{i}',12444.5,y,13700,14659,w,bridge,note,True)
    note = 'SB langsprofiel, Y via dekplan; projectie via knikken plan naar GA-hoekstijl.'
    achter = [(5400,-4800),(8226,-4800),(8847,-6548)]
    rail('Brug_SB_Achter',achter+[(10993,-6548)],14659,44,bridge,note)
    for x in (6096,7496):
        post(f'Brug_SB_{x}',x,-4800,13700,14659,None,bridge,note)
    for i,z in enumerate((13970,14304)):
        wire(f'Brug_SB_Achter_{i}',[(x,y,z) for x,y in achter+[(8896,-6548)]],bridge,note)
        wire(f'Brug_SB_Vleugel_{i}',[(10993,-5650,z),(12348,-4741,z)],bridge,note)
    rail('Brug_SB_Vleugel',[(10993,-5650),(12444.5,-4737)],14659,44,bridge,note)

    # Front view of compass deck is a projection of several different X planes.
    # Only the long SB profile has an unambiguous corresponding deck flank.
    def flank(x):
        return -3750-(x-5040)*(4800-3750)/(11484-5040)
    note = 'Kompasdek SB op schuine planrand; onderzijde stijlen volgens GA-lijst.'
    rail('Kompas_SB',[(x,flank(x)) for x in (5040,11484)],17459,44,roof,note)
    wire('Kompas_SB_Tussen',[(x,flank(x),17096) for x in (5541,11178)],roof,note)
    for x,z in ((5515,16837),(6096,16859),(7496,16881),(8896,16926),(10296,16963),(11207.5,16985)):
        post(f'Kompas_SB_{int(x)}',x,flank(x),z,17437,{5515:52,11207.5:59}.get(x),roof,note)
