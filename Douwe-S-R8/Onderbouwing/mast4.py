"""Douwe-S, masten en lichtassen in mm AP/CL/BL; zie mast4.md."""
from math import cos, sin, tau


def build(mesh, surface, line, group, ref, main_z, bak_z):
    g = group('10_Masten', (.82, .82, .76))
    pdf = 'SC4458-240-01A profiel, A en B-B; SC4458-100-05 DWG '
    aft = pdf + '532DC-532E4, 53447, 53605-08, 53699-9C'
    fore = pdf + '5387A, 538D5, 53928-45, 4B852'
    stern = pdf + '53720-21, 53795, 537F2, 4A7AF/B0, 4B79A'
    wing = pdf + '49BF6-8, 4ABED, 4ABF8, 53447'

    def wire(name, pts, src, note):
        note = 'Projectie-afgeleide as, geen doorsnede. ' + note
        mesh(name, g, pts, [], src, note, [(i, i+1) for i in range(len(pts)-1)])
        line('As_'+name, pts, src, note)

    def lamp(name, x, y, low, high, src, info):
        wire('Licht_'+name, [(x,y,low), (x,y,high)], src,
             info + '; lengte volgens tekeningsymbool, geen armatuurmaat.')

    # Niveaus in A zijn dragerbovenkanten; B-B bemaat de lichtassen.
    x = 6526
    roof = 16489
    low = roof + 4219
    top = low + 4000
    z1 = 7800 + 12170
    z2 = z1 + 4500
    z10 = z2 + 2000
    wire('Brugmast', [(x,0,roof), (x,0,low), (x,0,low+2000), (x,0,top),
                      (x,0,z10-129)], aft, 'Dek uit GA, top tot voet morse.')
    for z in (low, low+2000, top):
        pts = [(x+109.5*cos(i*tau/48),109.5*sin(i*tau/48),z) for i in range(48)]
        name = 'Brugmast_BB_snede_'+str(z)
        note = 'B-B Ø219 lokaal op dragerpeil; geen wanddikte of extrapolatie.'
        mesh(name,g,pts,[],aft,note,[(i,(i+1)%48) for i in range(48)])
        line('Contour_'+name,pts+[pts[0]],aft,note)
    for side, s, inner, outer, heel, toe in [('BB',1,82,1993,30,941), ('SB',-1,74,2000,37,933)]:
        for label, z in [('07_onder',low), ('08_reserve',low+2000), ('07_boven',top)]:
            wire('NUC_steun_'+label+'_'+side, [(x,0,z),(x,s*650,z)], aft,
                 'A bovenzijde drager; B-B in dwarsvlak mast.')
            wire('NUC_schoor_'+label+'_'+side, [(x,s*164,z-118),(x,s*624,z-49)],
                 aft, 'A zichtbare schuine lijn; B-B dwarsvlak.')
            lamp(label+'_'+side, x, s*600, z+41, z+327, aft, 'NUC rood 360°')
        wire('Ra_'+side, [(x,s*inner,24378),(x,s*outer,24378)],
             aft+' 53670-71,53709-A', 'Ra op X mast, uiteinden uit GA.')
        wire('Ra_schoor_'+side, [(x,s*heel,23785),(x,s*toe,24378)],
             aft+' 53672,53708', 'Dwarsvlak ra.')

    wire('Brugmast_toplichtsteun', [(x,0,z2-185),(6807,0,z2-185)], aft,
         'Profiel lijn 421,32; A hart schip.')
    lamp('02_Top_achter', 6741,0,z2-168,z2+340,aft+' 533F2-53405','Wit 225°')
    lamp('10_Morse', x,0,z10-129,z10+391,aft,'Wit 360°')

    # Ankerlicht: maat 12646 tot voet, 657 tot referentie toplicht.
    xf = 82948
    z5 = 7800 + 12646
    wire('Voormast', [(xf,0,9970),(xf,0,12481),(xf,0,15867),(xf,0,18867),
                      (xf,0,z5)], fore, 'Hart bak, getekende voet GA, top PDF.')
    wire('Voormast_toplichtsteun', [(xf,0,z1-185),(83541,0,z1-185)],
         fore, 'Bovenrand profiel, X uit 5393C.')
    wire('Voormast_toplichtschoor', [(83022,0,z1-335),(83541,0,z1-232)],
         fore, 'Schuine onderrand in profiel.')
    lamp('01_Top_voor',83393,0,z1-146,z1+340,fore,'Wit 225°')
    lamp('05_Anker_voor',xf,0,z5,z5+606,fore,'Wit 360°')

    z6 = 9341 + 2543
    z3 = z6 - 657
    z4 = z3 - 600
    wire('Hekmast', [(-1800,0,9341),(-1800,0,z6)], stern,
         'Op CL volgens symmetrisch plan; hoogte volgens lichtplan.')
    for label,z in [('03',z3),('04',z4)]:
        wire('Heksteun_'+label,[(-2243,0,z),(-1895,0,z)],stern,
             'Profiel lichtplan vanaf hekmast.')
    lamp('03_Hek',-2110,0,z3,z3+606,stern,'Wit 135°')
    lamp('04_Kielkanaal',-2110,0,z4,z4+280,stern,'Blauw 135°')
    lamp('06_Anker_achter',-1800,0,z6,z6+606,stern,'Wit 360°')
    for side,y,color in [('BB',6334,'Rood'),('SB',-6329,'Groen')]:
        lamp('09_Boord_'+side,10159,y,13748,14252,wing,color+' 112,5°; GA-kast')
