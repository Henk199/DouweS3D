"""R4 ruim, mm vanaf AP/CL/BL. Zie ruim4.md voor de status van de lijnen."""
from math import cos, sin, pi


SRC = 'SC4458-245-01 lashing hold arr'
PLAN = 'SC4458-110-02 FINAL 1/2 en 2/2'
X27 = 18000
X115 = X27 + (115 - 27) * 700
# Exacte bestaande aansluitrand van Hoog en Schot in R3, niet opnieuw afgerond.
Y_BANK, Z_BANK = 2749.4719, 7099.9626


def _opening():
    """Detail A, omtrek in het schotvlak; 8 lijnsegmenten per kwartcirkel."""
    r = 52
    for corner, (sx, sz) in enumerate(((1, 1), (-1, 1), (-1, -1), (1, -1))):
        for i in range(9):
            a = (corner + i / 8) * pi / 2
            yield sx * (139 / 2 - r) + r * cos(a), sz * (254 / 2 - r) + r * sin(a)


def build(mesh, surface, line, group, ref, main_z, bak_z):
    details = group('09_Ruimdetails', (.94, .54, .14))
    contour = list(_opening())
    ring = [(i, (i + 1) % len(contour)) for i in range(len(contour))]

    def pot(label, x, y, z, side=0):
        note = 'Referentieopening 139 x 254 R52; geen product of snede. '
        if side:
            pts = [(x + u, y, z + h) for u, h in contour]
            note += 'Langsschot Y +/-5600, spant uit symbool. Webboog R127, centrum 20 buiten schotvlak.'
            # Alleen de profielboog, geen aanname over productdiepte of las.
            arc = [i * pi / 32 for i in range(-16, 17)]
            pts += [(x, y + side * (20 + 127 * cos(a)), z + 127 * sin(a)) for a in arc]
            edges = ring + [(i, i + 1) for i in range(len(contour), len(pts) - 1)]
        else:
            pts = [(x, y + u, z + h) for u, h in contour]
            note += 'Dwarsschot: symbool en maatketen, projectie detail A; geen webdiepte.'
            edges = ring
        mesh(f'FR105_Sjor_{label}_Z{z}', details, pts, [], SRC + ' Detail A', note, edges)

    pot('F027_CL', X27, 0, 6266)
    for sign, side in ((1, 'BB'), (-1, 'SB')):
        for z, step, last in ((1800, 4, 97), (6750, 8, 101)):
            for fr in range(29, last + 1, step):
                pot(f'F{fr:03}_{side}', X27 + (fr - 27) * 700, sign * 5600, z, sign)

        for fr, x, z, ys in ((27, X27, 1800, (1220, 4504)), (27, X27, 6266, (3956,)),
                             (115, X115, 1800, (1220,)), (115, X115, 6750, (1767,))):
            for y in ys:
                pot(f'F{fr:03}_{side}_Y{y}', x, sign * y, z)

        # FR115: sluit uitsluitend boven het bestaande middenschot aan.
        y = sign * Y_BANK
        vs = [(X115, 0, Z_BANK), (X115, y, Z_BANK),
              (X115, y, main_z(X115, y)), (X115, 0, main_z(X115, 0))]
        mesh(f'FR105_{side}_Schot115_boven', details, vs,
             [(3, 2, 1, 0) if sign > 0 else (0, 1, 2, 3)],
             SRC + ' Fr.115 + ' + PLAN + ' + R3 GA',
             'Van bestaande bankrand naar hoofddek R3 incl. lokale zeeg/welving; tekening nominaal Z7800.')

        # De 700 is een dwarsmaat in FR115, niet de breedte van een bankdeksel.
        line(f'FR105_{side}_FR115_koker_binnenlijn',
             [(X115, sign * (2750 - 700), z) for z in (1000, 5000, 7800)],
             SRC + ' Fr.115 + ' + PLAN, 'Binnenlijn 700-vak, alleen in dit aanzicht; geen langsextrusie.')
        line(f'FR105_{side}_FR115_tussendeklijn',
             [(X115, 0, 5000), (X115, y, 5000)], SRC + ' Fr.115',
             'TWEEN DECK op schot; geen dek door het ruim.')
