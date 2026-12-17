"""Open beslagmantels in mm. Herkomst, aflezingen en conflicten: beslag4.md."""
from math import cos, sin, radians, tau


def build(mesh, surface, line, group, ref, main_z, bak_z):
    g = group('07_Beslag', (.26, .34, .38))
    m = 'SC4458-220-01 '
    a = 'SC4458-210-01 '
    n = 48
    ring = [(cos(tau*i/n), sin(tau*i/n)) for i in range(n)]

    def mantel(name, profile, place, src, note):
        # Elke profielregel (asafstand, straal) levert een ring; open uiteinden.
        vertices = [place(t, r*c, r*s) for t, r in profile for c, s in ring]
        faces = []
        for k in range(0, len(vertices)-n, n):
            for i in range(n):
                j = (i+1) % n
                faces.append((k+i, k+j, k+n+j, k+n+i))
        mesh(name, g, vertices, faces, src, note)

    def bak(x, y):
        return bak_z(x)

    def paar(tag, deck, x, y, angle, pitch, dia, height, src):
        for i, d in enumerate((-pitch/2, pitch/2), 1):
            X = x+d*cos(radians(angle))
            Y = y+d*sin(radians(angle))
            top = deck(X, Y)+height
            mantel(f'Bolder_{tag}_{i}', [(0, dia/2), (height, dia/2)],
                   lambda t, u, v: (X+u, Y+v, top if t else deck(X+u, Y+v)),
                   m+src, f'Ø{dia} lijst; h circa {height}, steek circa {pitch} uit aanzicht. '
                   'Werkmantel tot dek; geen voet, kop of pennen.')

    def rol(tag, deck, x, y, h, width, src):
        z = deck(x, y)
        mantel('Rolstoel_'+tag, [(0, width/2), (h, 335)],
               lambda t, u, v: (x+u, y+v, z+t if t else deck(x+u, y+v)),
               m+src, 'Ronde sokkel; taps profiel uit afwikkeling, voet op dek.')
        profiel = [(0, 314), (23, 314), (27, 278), (41, 248), (61, 225),
                   (254, 225), (277, 248), (288, 278), (293, 314), (309, 314)]
        mantel('Geleiderol_'+tag, profiel,
               lambda t, u, v: (x+u, y+v, z+h+t), m+src,
               'B450, rolprofiel uit E2; H~%d tot onderzijde, geen as of deksel.' % h)

    paar('G3', main_z, -1200, 0, 90, 880, 323.9, 770, '1 G3')
    rol('F2', main_z, -55, 4170, 280, 767, '8 F2')
    rol('F5', main_z, -55, 0, 550, 860, '6 F5')
    rol('F6', main_z, -870, -3500, 450, 815, '7 F6')

    # Langsscheepse as van de achterlier. F1 toont de verhaalkop.
    zf = main_z((129.179-135.659)/.01322, 2020)+625
    mantel('Meer_lier_F1_kop', [(137.999, 234), (140.579, 225),
                                (141.119, 238), (141.479, 270)],
           lambda t, u, v: ((t-135.659)/.01322, 2020+u, zf+v),
           m+'10/11 F1', 'Verhaalkop Ø450; mantel uit plan, as 625 boven dek.')
    line('Meer_lier_F1_as', [((t-135.659)/.01322, 2020, zf) for t in (118.319, 141.659)],
         m+'10/11 F1', 'Asprojectie; geen aandrijving of trommel zonder bevestigd profiel.')

    for s, side in ((1, 'BB'), (-1, 'SB')):
        paar('FR122_'+side, bak, 83800, s*3495, 90, 880, 323.9, 722, '1 FR122 / E6')
        paar('E3_'+side, bak, 85000, s*5205, -24*s, 1050, 355.6, 882, '2 E3')
        paar('E6_'+side, bak, 89200, s*1970, 0, 880, 323.9, 722, '1 E6')
        paar('F37_'+side, main_z, 765, s*5540, 16*s, 880, 323.9, 770, '1 F3/F7')
        paar('FR17_'+side, main_z, 11000, s*6050, 0, 880, 323.9, 770, '1 FR17 / F3')
        rol('E2_'+side, bak, 86200, s*2445, 670, 903, '5 E2')

        # 210: lokale v-coördinaat loopt van buiten naar CL. Dwarsas +Y/-Y.
        za = bak_z(85030)+750
        def dwars(t, u, v):
            return (85030+s*u, s*(760.98-t)/.03102, za+v)

        mantel('Ankerlier_kop_'+side,
               [(668.70, 270), (669.12, 272), (669.48, 252), (669.96, 236),
                (670.56, 227), (671.28, 225), (677.28, 235)],
               dwars, a+'7/8 plan + STB; '+m+'E1',
               'Verhaalkop, E1 Ø450; as FR124+30, hoogte 750. Profiel uit plan.')
        mantel('Ankerlier_trommel_'+side, [(689.46, 6.30/.03102), (705.06, 6.30/.03102)],
               dwars, a+'7/8 plan + STB',
               'Cilindrisch middendeel tussen flenzen uit plan; geen kettingwiel of mechaniek.')
        line('Ankerlier_kettinghart_'+side, [(85030, s*1350, za), (86800, s*1550, bak_z(86800))],
             a+'forecastle deck', 'Verbindingslijn as–kluispositie FR127+100; geen kettingloop.')

        # Bij onbekende hoogte uitsluitend de hartlijn in dekprojectie.
        for fr, x in ((44, 35500), (98, 73300)):
            y = s*6400
            line(f'Bolder14_FR{fr}_{side}', [(u, y, main_z(u, y)) for u in (x-3.06/.01322, x+3.06/.01322)],
                 m+'14 hoofddek', 'Planprojectie rechte voetlijn op hart; hoogte en aantal onzeker.')
        for tag, deck, x, y, item in [('E4', bak, 83200, 6600, 4), ('E5', bak, 87600, 5200, 3),
                                      ('E7', bak, 91060, 2212, 4), ('F48', main_z, 3000, 6600, 4),
                                      ('G25', main_z, -600, 6100, 4)]:
            z = deck(x, s*y)
            line(f'Kluis_{tag}_{side}', [(x, s*y, z), (x, s*y, z+400)], m+f'{item} {tag}',
                 'Positiemerk; 400 tot hart uit doorsnede, geen gietvorm of uitsparing.')
    z = main_z(-2200, 0)
    line('Kluis_G4', [(-2200, 0, z), (-2200, 0, z+400)], m+'3 G4', 'Hartmerk op spiegel.')
