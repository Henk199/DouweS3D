"""Aanvulling op beslag4, mast4 en kop5. AP/CL/BL in mm; zie boeg6.md."""
from math import cos, sin, tau, hypot


def build(mesh, surface, line, group, ref, main_z, bak_z):
    g = group('16_Boegdetails', (.32, .39, .43))
    a = 'SC4458-210-01 '
    m = 'SC4458-220-01 '
    p = .03102
    circle = [(cos(tau*i/64), sin(tau*i/64)) for i in range(64)]

    def strips(name, rings, src, note, reverse=False):
        n = len(rings[0])
        faces = []
        for k in range(0, n*(len(rings)-1), n):
            for i in range(n):
                j = (i+1) % n
                face = (k+i, k+j, k+n+j, k+n+i)
                faces.append(face[::-1] if reverse else face)
        mesh(name, g, [pt for ring in rings for pt in ring], faces, src, note)

    def strokes(name, paths, src, note):
        v, edges = [], []
        for path in paths:
            edges.extend((i, i+1) for i in range(len(v), len(v)+len(path)-1))
            v.extend(path)
        mesh(name, g, v, [], src, note, edges)

    # Halve cirkel in hoofddekplan; dezelfde buitenlijnen tot de eerste sprong.
    strips('Voormast_onderbuis', [
        [(82948+122.5*c, 122.5*d, z) for c, d in circle]
        for z in (9970, 15867)],
        'SC4458-100-05 4BB3F, 5392C/D, 53944/45; SC4458-240-01A profiel',
        'Rond uit plan; breedte ca. 245 uit profiel, hart mast4. Geen voetkast of wanddikte.')

    # A-A ligt schuin in plan; u is NIET de dwarsscheepse ordinaat.
    dx, dy = 246.839-233.279, 721.80-693.84
    ex, ey = dx/hypot(dx, dy), dy/hypot(dx, dy)
    deck = bak_z(86800)
    axis = bak_z(85030)+750
    for s, side in ((1, 'BB'), (-1, 'SB')):
        def section(u, v, offset=0):
            t = (u-664.379)/p
            return (86800+ex*t-ey*offset, s*(1550+ey*t+ex*offset), deck+(254.16-v)/p)

        # Snij de uitwendige beschrijvenden af op dek en op de schuine mondlijn.
        # In A-A: u = u0 + helling*(v-254.16) + r*cos(theta)/cos(alpha).
        slope = (680.759-656.999)/(308.16-254.16)
        mouth = (313.80-308.16)/(698.039-680.759)
        top, end = [], []
        for c, d in circle:
            u = 664.379 + 215*p*hypot(1, slope)*c
            dv = (308.16-254.16+mouth*(u-680.759))/(1-mouth*slope)
            top.append(section(u, 254.16, 215*d))
            end.append(section(u+slope*dv, 254.16+dv, 215*d))
        strips('Ankerkluis_buis_'+side, [end, top], a+'A-A, D, forecastle deck',
               'Open buitenmantel ca. Ø430. FR127+100, 1550 uit CL. Mond volgens snede, '
               'geen huiduitsnijding, ankerkamer of ingelaste kraag.', s < 0)

        strokes('Anker_schacht_AA_'+side, [
            [section(669.659, 273.96), section(688.019, 315.66)],
            [section(674.519, 271.80), section(693.839, 315.66)],
            [section(693.659, 320.70), section(703.619, 343.26)]],
            a+'A-A / STB', 'Schachtcontour en onderste asfragment in snijvlak. '
            'Geen dikte, vloeien of verzonnen aansluiting.')

        # Alleen de rechte stukken van het getekende kettingtraject.
        def chain(u, v):
            return (85030+(u-179.399)/p, s*1350, axis+(271.50-v)/p)

        strokes('Kettingloop_'+side, [
            [chain(181.739, 264.24), chain(199.739, 269.94)],
            [chain(208.619, 272.76), chain(226.619, 278.52)],
            [chain(178.439, 294.78), chain(178.439, 391.38), chain(191.639, 401.10)]],
            a+'STB + plan 1350', 'Lijnprojecties naar stopper en in kettingbak; '
            'geen schakels, omloop of kettinghoop.')

        # B-B: 93,00 punten op schaal 1:20 = ca. 1200; FR123–125.
        corners = [(84400, 750), (85600, 750), (85600, 1950), (84400, 1950)]
        floor = bak_z(85000)-(436.38-294.78)/p
        strips('Kettingbak_'+side, [
            [(x, s*y, floor) for x, y in corners],
            [(x, s*y, bak_z(x)) for x, y in corners]],
            a+'B-B, STB', 'Vier grensvlakken tot bovenste bodemlijn. '
            'Geen bodemplaat, mangat, dekcorrectie of vrije inhoud.', s < 0)

        # Buiten- en binnenflens liggen buiten de trommelmantel van beslag4.
        for tag, v0, v1 in [('buiten', 688.74, 689.10), ('binnen', 705.36, 705.78)]:
            rings = [[(85030+s*r*c/p, s*(760.98-v)/p, axis+r*d/p)
                      for c, d in circle]
                     for v, r in [(v0, 6.30), (v0, 16.95), (v1, 16.95), (v1, 6.30)]]
            strips('Lierflens_'+tag+'_'+side, rings, a+'7/8 plan, STB; '+m+'E1',
                   'Flensomtrek uit plan om as beslag4. Binnenbegrenzing op trommelradius, geen naaf.')

        # Alleen getekende rechte voetranden, zonder afsluiting of extrusie.
        for tag, pairs in [
            ('FR122', [(u, 553.14, u, 563.16) for u in (1000.919, 1004.879)]),
            ('E6', [(1069.259, v, 1079.279, v) for v in (576.36, 580.32)]),
            ('E3', [(1012.319, 535.14, 1023.419, 540.00),
                    (1014.059, 531.12, 1025.219, 535.98)])]:
            def foot(u, v):
                x = 82000+(u-979.079)/.01322
                return x, s*(604.38-v)/.01322, bak_z(x)
            strokes('Boldervoet_'+tag+'_'+side,
                    [[foot(u, v), foot(U, V)] for u, v, U, V in pairs],
                    m+'plan '+tag, 'Rechte randen op bakdek geprojecteerd; geen voetplaatdikte.')
