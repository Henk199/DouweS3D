"""Douwe-S, open kraanprojecties op spoorhart in scheepsmm. Zie kraan4.md."""
from math import cos, sin, tau


def build(mesh, surface, line, group, ref, main_z, bak_z):
    grp = group('11_Luikenkraan', (.92, .57, .14))
    ga = 'SC4458-100-05 DWG '
    rail = 'SC4458-110-01 NORMAL FRAME 6010; Rodenstaal Hatchcovers blad 1 dwarsdetail; '
    views = '; SC4458-220-01 en 240-01A zijaanzicht'
    track = 6010
    # Rodenstaal, bron4.page(1), 270 graden. Lokale schaal uit bovenplaat 30.
    scale = 30 / (2077.041 - 2068.520)
    neck = (2068.520 - 2060.120) * scale
    head = (2060.120 - 2051.601) * scale
    width = (589.437 - 575.281) * scale
    seat = 9300
    tread = seat + neck + head
    radius = 9466.7 - 9244.4
    dz = tread - 9244.4
    note = ('GA op spoorhart, beide zijden bij symmetrie. Z verplaatst met '
            f'{dz:.1f} mm voor wielcontact; geen materiaaldikte. ')

    def panel(name, pts, src, status):
        mesh('Kraan_'+name, grp, pts, [tuple(range(len(pts)))], src, status)

    def wire(name, pts, src, status, closed=False):
        edges = [(i, i+1) for i in range(len(pts)-1)]
        if closed:
            edges.append((len(pts)-1, 0))
        mesh('Kraan_'+name, grp, pts, [], src, status, edges)

    posts = [('Aft', 15437., 15666.7), ('Voor', 18096.3, 18318.5)]
    for side, s in [('BB', 1), ('SB', -1)]:
        y = s * track
        src = rail + ga + '4E235/25C/37C/37D/415/423'
        status = 'Open werkvlakken T-baan uit lijnmeting, geen bevestigd handelsprofiel.'
        x0, x1 = 13666.7, 79703.7
        for part, a, b in [('Steg', (y, seat), (y, seat+neck)),
                           ('Kopzijde', (y, seat+neck), (y, tread)),
                           ('Loopvlak', (y-width/2, tread), (y+width/2, tread))]:
            panel('Baan_'+part+'_'+side, [(x0,*a),(x1,*a),(x1,*b),(x0,*b)], src, status)
        line('Kraan_Spoorhart_'+side, [(x0,y,tread),(x1,y,tread)], src, status)

        def profile(name, xz, handles):
            panel(name+'_'+side, [(x,y,z+dz) for x,z in xz],
                  ga+handles+views, note+'Open zijprojectie, geen dwarsmaat.')

        profile('Loopbalk', [(14829.6,9511.1),(14970.4,9325.9),(18437,9325.9),
                             (18777.8,9311.1),(18925.9,9511.1),(18925.9,9688.9),
                             (14829.6,9688.9)], '490F1/F2,49103/11/13/18')
        for label, left, right in posts:
            profile('Staander_'+label, [(left,9688.9),(right,9688.9),
                                        (right,13407.4),(left,13407.4)],
                    '490BD,C2,C3,C6,EA,EB,EE,EF,49106/12')
        profile('Kopbalk', [(15355.6,13407.4),(18407.4,13407.4),
                            (18407.4,13666.7),(15355.6,13666.7)], '490BF,C0,C7,D8')
        for label, x in [('Aft',15148.2),('Voor',18614.8)]:
            src = ga+'49115/17/19/1A/1D/21/22'+views
            pts = [(x+radius*cos(tau*i/48), y, tread+radius*(1+sin(tau*i/48)))
                   for i in range(48)]
            wire('Wiel_'+label+'_'+side, pts, src, note+
                 'Cirkel uit voorste onderboog en as; achter gelijk volgens 220. Geen breedte.', True)

    # Alleen de verbinding tussen de staanderparen; geen aangenomen koker.
    for label, left, right in posts:
        x = (left+right)/2
        z = (13407.4+13666.7)/2 + dz
        wire('Portaal_'+label, [(x,-track,z),(x,track,z)],
             rail+ga+'490BD,C2,C3,C6,D8'+views,
             note+'Schematische dwarsverbinding op staanderhart en halve kophoogte.')

    # Onbekende Y: oorspronkelijke profielhoogte, alleen in broncollectie.
    src = ga+'490C8-D7,E2,E3,ED,49107-09,1C,25,2A,38,40-43'+views
    status = 'Onverschoven profiel op CL; geen bevestigde dwarspositie.'
    for i, path in enumerate([
        [(15370.4,13666.7),(15370.4,14459.3)],
        [(18385.2,13666.7),(18385.2,14459.3)],
        [(15400,14437),(18370.4,14437)],
        [(15600,10570.4),(18163,10570.4)],
        [(15777.8,9511.1),(15777.8,13325.9)],
        [(16140.7,9511.1),(16140.7,12881.5)],
        *[[(15777.8,z),(16140.7,z)] for z in
          (9600,9829.6,10051.9,10274.1,10718.5,10948.2,11177.8,11407.4)]
    ]):
        line(f'Kraan_Profiel_{i:02}', [(x,0,z) for x,z in path], src, status)
