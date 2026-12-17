"""Aanvulling op ruim4 en uitrusting, in mm vanaf AP, CL en BL."""

PLAN = 'SC4458-110-02 FINAL 2/2 Bulkhead 5600 off CL PS'
FRAME = 'SC4458-110-01 NORMAL FRAME'


def build(mesh, surface, line, group, ref, main_z, bak_z):
    g = group('20_Ruimextra', (.61, .48, .32))
    # Werkgrenzen van uitrusting.py; geen nieuwe plaatnaden.
    ends = (('achter', 18000, 22900), ('voor', 73080, 79600))
    for side, sign in (('BB', 1), ('SB', -1)):
        prefix = f'FR105_{side}_'
        y = sign * 5600
        for end, a, b in ends:
            for cl, z in ((1, 8800), (2, 8300)):
                pts = [(a, y, z), (b, y, z),
                       (b, sign * 5750, z), (a, sign * 5750, z)]
                mesh(prefix + f'Luikhoofd_CL{cl}_{end}', g, pts,
                     [(0, 1, 2, 3) if sign > 0 else (3, 2, 1, 0)],
                     FRAME + ' + ' + PLAN,
                     'FB150x20 op constructielijn; bruto tot dwarshoofd. '
                     'Geen dikte, eindbewerking of knieën; SB gespiegeld.')

        # Langsschot: alleen assen op bestaande wand, geen profielprojectie
        # in de lading. Afkappen bij bank of eerder getekend lijneinde.
        for z, last in ((1100, 100), (1700, 100), (2300, 100), (2900, 100),
                        (3500, 100), (4100, 103), (4700, 105), (5300, 103),
                        (5900, 105), (6600, 105)):
            # FR29 is de eerste volle spantpositie voorbij de onderbroken
            # lijn bij u440.58 (Z4100); dezelfde werkgrens voor alle rijen.
            start = 18000 + (29 - 27) * 700
            stop = 18000 + (last - 27) * 700
            mesh(prefix + f'Langsschot_as_Z{z}', g,
                 [(start, y, z), (stop, y, z)], [], PLAN + ' + ' + FRAME,
                 f'Langsverstijving in wandvlak FR29–{last}; werkgrenzen, '
                 'geen profiel of uitsparing. SB gespiegeld.', [(0, 1)])
