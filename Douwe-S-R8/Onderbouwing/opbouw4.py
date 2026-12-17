"""Douwe-S, R4: buitenvlakken in mm. Herkomst en beperkingen in opbouw4.md."""
from math import cos, radians, tan

import shapely as sh
from shapely.affinity import scale


def rounded(points, r=126):
    """Afronding binnen de theoretische snijpunten van de rechte zijden."""
    core = sh.Polygon(points).buffer(-r, join_style='mitre')
    assert not core.is_empty
    return core.buffer(r, quad_segs=8)


def build(mesh, surface, line, group, ref):
    grp = group('04_Opbouw', (.78, .78, .74))
    glassgroup = group('22_Beglazing', (.035,.115,.15))
    src = 'SC4458-260-09B + 300-01; peilen 110-02 FINAL; toets 100-05 GA'

    def panel(name, wall, xyz, holes=(), rev=False, note=''):
        for hole in holes:
            assert wall.contains_properly(hole), (name, hole.bounds)
            wall = wall.difference(hole)
        if '_kader_' in name or '_deur_' in name:
            for i,hole in enumerate(holes):
                surface(f'Glas_{name}_{i}',glassgroup,hole,xyz,src,
                        'R6: dagmaat in kadervlak, kleurindicatie zonder glasdikte of sponning.',rev)
        surface(name, grp, wall, xyz, src, note, rev)

    # 260-09B, hoofd- en bootdek: buitencontour en dagmaat afzonderlijk.
    def cabin(name, wall, xyz, centers, rev=False):
        holes = []
        for j, (u, kind) in enumerate(centers):
            half = {10: 251, 12: 201}[kind]
            outer = sh.box(u-half+126, zc-215, u+half-126, zc+215).buffer(126, quad_segs=8)
            holes.append(outer)
            panel(f'{name}_kader_{kind}_{j+1}', outer, xyz, [outer.buffer(-26)], rev,
                  '260-09B lijst: wandopening naar dagmaat, vlakke ring zonder profiel.')
        panel(name, wall, xyz, holes, rev, '260-09B plan; hart +1600 t.o.v. nominaal dek.')

    for z0, label in [(8300, 'Onder'), (11000, 'Boven')]:
        base = 'Accommodatie_' + label
        zc = z0 + 1600
        end = sh.box(-4800, z0, 4800, z0+2700)
        cabin(base+'_front', end, lambda y,z: (11700,y,z),
              [(-3000,10), (0,12), (3000,10)])
        panel(base+'_achter', end, lambda y,z: (5400,y,z), rev=True,
              note='Bruto; deur alleen in plan bekend. Zie referentielijn.')
        y1, y2 = (-3074,-2374) if z0 == 8300 else (-1972,-1270)
        line(base+'_achter_deur_plan', [(5400,y1,z0),(5400,y2,z0)], src,
             'Planprojectie van de deuropening op dekpeil; hoogte en drempel onbekend.')
        for sign, board in [(1,'BB'), (-1,'SB')]:
            xs = [7085,10377] if z0 == 11000 else ([10377] if sign > 0 else [7085,9064,10377])
            cabin(base+'_'+board, sh.box(5400,z0,11700,z0+2700),
                  lambda x,z: (x,sign*4800,z), [(x,10) for x in xs], sign > 0)

    # Maatvoering langs het hellende vlak, horizontale coördinaat in de
    # richting van het paneel. De hoogtes van de onderranden zijn verticaal.
    deck, knee, sill, roof = 13700, 14600, 14934, 16500
    a, b = radians(15), radians(7)
    ta, tb = tan(a), tan(b)
    slope = 93.5 / (952*cos(a))  # zijdelingse uitloop van ruit 1
    diag = (700**2 + 785**2)**.5

    def window(u, bottom, top, shift, angle):
        local = rounded([(u,0),(u+bottom,0),(u+shift+top,952),(u+shift,952)])
        return tuple(sh.affinity.translate(scale(p, 1, cos(angle), origin=(0,0)), yoff=sill)
                     for p in (local, local.buffer(-26)))

    def glazed(name, wall, xyz, units, rev, note):
        for number, (outer, clear) in units:
            panel(f'{name}_kader_{number}', outer, xyz, [clear], rev,
                  '260-09B detail '+str(number)+': vlakke kaderprojectie; geen glas.')
        panel(name, wall, xyz, [pair[0] for _,pair in units], rev, note)

    # Deurhoogte en lichtopening uit de werkelijke GA-contour, herplaatst
    # op de hartlijn van het deursymbool op beide nieuwe plannen.
    from ga import data
    segments, handles = data()

    def ga_shape(first, last):
        pts = [p for h,seg in zip(handles,segments) if first <= int(h,16) <= last
               for p in seg.reshape(2,2)]
        return sh.MultiPoint([((x+116.19671)*5400/12.06228+76,
                               (z-195.21916)*5400/12.06228) for x,z in pts]).convex_hull

    door = ga_shape(0x49C00, 0x49C0A)
    glass = ga_shape(0x49C0E, 0x49C10)
    front, _ = window(-1403.5,2807,2994,-93.5,a)
    # Buitenomtrek met drie afzonderlijke lichten; stijlen circa 20.
    clear = front.buffer(-26)
    lights = []
    for left,right in [(-1600,-478.5),(-458.5,458.5),(478.5,1600)]:
        cut = clear.intersection(sh.box(left,sill,right,roof))
        lights.append(cut.buffer(-99, join_style='mitre').buffer(99, quad_segs=8))

    for i,(z0,z1) in enumerate([(deck,knee),(knee,roof)]):
        prefix = f'Stuurhuis_{i}_'
        d = z1-knee
        def rise(z):
            return max(0, z-knee)

        def strip(lo, hi, lo1, hi1):
            return sh.Polygon([(lo,z0),(hi,z0),(hi1,z1),(lo1,z1)])

        xyz = lambda y,z: (11700+ta*rise(z),y,z)
        half = 1450+slope*d
        if i:
            panel(prefix+'kader_1', front, xyz, lights, note='260-09B nr. 1, stijlen circa 20.')
        panel(prefix+'front', strip(-1450,1450,-half,half), xyz, [front] if i else (),
              note='A-A 15 graden, middenraam 1 in drie delen.')
        rear = lambda y,z: (5400-tb*rise(z),y,z)
        width = 3500+tb*d
        aft = window(1600,1100,1218,0,b)
        glazed(prefix+'achter', strip(-3500,3500,-width,width), rear,
               [('9_BB',aft),('9_SB',tuple(scale(p,-1,1,origin=(0,0)) for p in aft))] if i else [],
               True, '260-09B achterruiten 9; 7 graden conform GA-achterlijn.')
        for sign,board in [(1,'BB'),(-1,'SB')]:
            # Langs de wang: oorsprong op de bewegende binnenste knik.
            def cheek(u,z):
                return (11700+ta*rise(z)-700*u/diag,
                        sign*(1450+slope*rise(z)+785*u/diag),z)
            glazed(prefix+'wang_'+board, sh.box(0,z0,diag,z1), cheek,
                   [(2,window((diag-891)/2,891,891,0,a))] if i else [], sign<0,
                   '260-09B nr. 2; verschuiving opgenomen in de wangprojectie.')
            wing = lambda y,z: (11000+ta*rise(z),sign*y,z)
            glazed(prefix+'vleugel_'+board, strip(2235,4800,2235+slope*d,4800), wing,
                   [(3,window(2272,1055,997,171,a)),(4,window(3740,853,740,113,a))]
                   if i else [], sign<0, '260-09B nrs. 3 en 4, inclusief buitenste scherm.')
            flank = lambda x,z: (x,sign*(3500+tb*rise(z)),z)
            side = strip(5400,11000,5400-tb*d,11000+ta*d)
            panel(prefix+'deur_'+board, door.intersection(side), flank,
                  [glass] if i else [], sign>0,
                  '260-09B en 300-01 beide zijden; GA 49C00-10 SB als profiel.')
            glazed(prefix+'zijde_'+board, side.difference(door), flank,
                   [(8,window(5650,1000,1118,-118,b)),(7,window(6850,952,952,0,b)),
                    (6,window(8000,952,952,0,b)),(5,window(10200,556,813,0,b))]
                   if i else [], sign>0, '260-09B B-B 7 graden; 5-8 volgens detailblad.')
