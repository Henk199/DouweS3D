"""Aanvullende zij- en snedelijnen in scheepsmillimeters; zie kraan6.md."""
import numpy as np
from shapely.geometry import LineString
from shapely.ops import unary_union

import ga
import bron4
from luiken4 import DETAIL, SRC, S, Z, layout


def _edges(segments, previous=None):
    """Knoop kruisende lijnen en verwijder ook gedeeltelijke dubbelingen."""
    paths = unary_union([LineString(seg) for seg in segments])
    if previous is not None:
        paths = paths.difference(previous)
    points, edges = {}, []
    for path in getattr(paths, 'geoms', [paths]):
        ids = [points.setdefault(pt, len(points)) for pt in path.coords]
        edges.extend(zip(ids, ids[1:]))
    if not edges:
        raise ValueError('Lege bronselectie kraan6')
    return list(points), edges


def _pdf(index, box, weight):
    a = bron4.lines(index)
    pairs = a[:, :4].reshape(-1, 2, 2)
    inside = ((pairs >= box[:2]) & (pairs <= box[2:])).all(axis=(1, 2))
    return pairs[inside & np.isclose(a[:, 4], weight)]


def build(mesh, surface, line, group, ref, main_z, bak_z):
    grp = group('17_Kraandetails', (.92, .57, .14))
    raw, handles = ga.data()
    xz = ((raw + [116.19671, -195.21916]*2)*5400/12.06228).round(1)
    # Zelfde wielcontact als kraan4, geen tweede geometrie van baan of wiel.
    dz = 9300 + (2068.520-2051.601)*30/(2077.041-2068.520) - 9244.4
    parts = {
        'Ladder_lang': '490D9-490DA 490E2-490E3 490E9 490EC-490ED 49105 '
                       '49107-49109 4910D 4911C 49126 49140-49143 49149 49177-49179',
        'Ladder_kort': '4910A-4910C 4910F-49110',
        'Bordes': '49125 49129-4912B 49136 49138 49147',
        'Bordes_hekken': '490F3-490FB 490FF-49102 49104 49127-49128 4912C-4912D '
                          '49137 49139-4913E 49144-49146',
        'Bordes_ring': '4912E 49131',
        'Bovenhek': '490C8-490D5 490D7',
        'Kopbalk_verdeling': '490C4-490C5 4915E 4917B-4917D',
        'Portaal_ligger': '4914B-4914C 49152 4915A-4915B 49172',
        'Portaal_einden': '4914A 4914D-49151 49154-49155 49158-49159 '
                          '4915C-4915D 49160 49173-49175',
        'Portaal_ringen': '49156 49161 49163-49166',
        'Portaal_schoren': '49167-4916C 4916E-49171',
        'Wielnaaf_contouren': '49115 4911D',
    }
    previous = None
    for name, spec in parts.items():
        keys = set()
        for span in spec.split():
            ends = span.split('-')
            keys.update(f'{i:X}' for i in range(int(ends[0], 16), int(ends[-1], 16)+1))
        seg = xz[np.isin(handles, list(keys))].reshape(-1, 2, 2)
        pts, edges = _edges(seg, previous)
        paths = unary_union([LineString(pair) for pair in seg])
        previous = paths if previous is None else previous.union(paths)
        for side, y in [('BB', 6010), ('SB', -6010)]:
            mesh('Kraan_'+name+'_'+side, grp, [(x, y, z+dz) for x, z in pts],
                 [], 'SC4458-100-05 GA '+spec,
                 'Zijprojectie op spoorhart, gespiegeld als R5. Y en aantal niet '
                 'bevestigd; geen dikte. Z-correctie wielcontact als kraan4.', edges)

    for n, x, length, _, _, dx, lift in layout():
        if n in (1, 7):
            # Alleen nieuwe binnenbocht en bovenlip, buitenlijn al in 90.
            if n == 7:
                box = (484.443, 1335.802, 485.770, 1338.201)
                u0, x0 = 400.215, 18000
            else:
                box = (823.095, 1418.601, 824.398, 1421.121)
                u0, x0 = 1066.312, 79600
            seg = _pdf(1, box, 1.44)
            # Binnenpad vanaf de lip, geen stukken van de buitenboog.
            inner = 485.404 if n == 7 else 823.552
            mask = (seg[:, :, 0] <= inner if n == 7 else seg[:, :, 0] >= inner)
            pts, edges = _edges(seg[mask.all(axis=1) | (seg[:, :, 1] == box[1]).all(axis=1)])
            mesh(f'Luik_{n:02d}_Goot_binnen', grp,
                 [(x0+(u-u0)*S-dx, 0, 9300+(1424.002-v)*S-lift) for u, v in pts],
                 [], SRC+'; open stapel', 'Lip en binnenbocht op CL; teruggelegd '
                 'uit open stand. Geen bevestigde dwarslengte.', edges)
        if n == 5:
            # Doorsnede 2-2: CAD-lijndikte als selectiefilter, niet als maat.
            seg = _pdf(2, (294.238, 2180, 1030.087, 2240.121), .96)
            pts, edges = _edges(seg)
            sx = 986/(717.369-606.246)
            sz = 380/(2239.520-2195.720)
            mesh('Luik_05_Snede_2_2', grp,
                 [(x+length/2+(u-(317.290+1007.034)/2)*sx, 0,
                   Z-460+(2239.520-v)*sz) for u, v in pts],
                 [], DETAIL+'; 2-2', 'Projectie op CL, registratie op midden en '
                 'schouder. Inclusief beide goten; geen extrusie of herhaling.', edges)
