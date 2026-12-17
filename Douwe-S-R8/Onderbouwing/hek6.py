"""R6, achterschip in mm AP/CL/BL. Projectiegrenzen: zie hek6.md."""
from ga import data


def build(mesh, surface, line, group, ref, main_z, bak_z):
    g = group('19_Hekdetails', (.78, .78, .74))
    ga = 'SC4458-100-05 DWG '
    raw, handles = data()
    by_id = {}
    for h, seg in zip(handles, raw):
        by_id.setdefault(int(h, 16), []).append(seg)

    def trace(name, ids, origin, place, note, visible=False):
        vertices, edges = {}, {}
        for interval in ids.split():
            bounds = [int(h, 16) for h in interval.split('-')]
            for key in range(bounds[0], bounds[-1]+1):
                for seg in by_id.get(key, ()):
                    a, b = [place(*((p-origin)*(5400/12.06228)).round(2))
                            for p in seg.reshape(2, 2)]
                    if a != b:
                        edge = tuple(sorted(vertices.setdefault(p, len(vertices)) for p in (a, b)))
                        edges[edge] = None
        assert edges, name
        mesh('Hek_'+name, g if visible else ref, list(vertices), [], ga+ids, note, list(edges))

    profile = (-116.19671, 195.21916)
    front = (112.92054, 195.21916)
    plan = (-116.19671, 170.6644)

    def strip(name, section, y0, y1, src, note):
        # Open stroken tussen twee in dwarsrichting afgelezen grenzen.
        v = [(x, y, z) for x, z in section for y in (y0, y1)]
        f = [(i, i+2, i+3, i+1) for i in range(0, len(v)-2, 2)]
        mesh('Hek_'+name, g, v, f, ga+src, note)

    # R7: lower casing and entire funnel now built in achter7.
    trace('Achterdek_plan', '4A298 4A2A4-4A2A6 4A394-4A397 4A3A9-4A3AA',
          plan, lambda x, y: (x, y, main_z(x, y)),
          'Planlijnen bij casing op lokaal dek; geen opstanden aangenomen.')
    for name, ids in [('Schoorsteen', '49514-49515 49555 4C42F 49ABA-49ABB'),
                      ('Uitlaatprofiel', '49D2A-49D39 49D3B'),
                      ('Vrijevalboot', '52B52 52B57-52B5C 52B6A-52B6F 52B72-52B7A 52B93-52B94'),
                      ('Lanceerframe', '52626 5262B 5263D 52658 5265D-5265E 526AE 526B3-526B6'),
                      ('Boot_en_stoelen', '52C8E-52C91 52C94-52C9C 52CA1 52EF5'),
                      ('Davit', '52F00 52F89-52F8D 52F92 52F94 52F9E-52FA0 52FE8 53038-53039 53042 5305A')]:
        trace(name, ids, profile, lambda x, z: (x, 0, z),
              'Alleen GA-zijprojectie op CL; dwarspositie onbekend, functie geïnterpreteerd.')

    # Brugmast: balkranden op identieke peilen in beide projecties.
    strip('Navigatiebalk', [(6319, 18630), (6726, 18630), (6726, 18830),
                            (6319, 18830), (6319, 18630)], -2319, 2319,
          '533CA 533BF 5346C-5346D', 'Rechte envelop van dwarsbalk; koppen open.')
    mastplane = lambda y, z: (6526, y, z)
    trace('Navigatiesteunen', '5346E-53471', front, mastplane,
          'Dwarsaanzicht in vlak brugmast 532E0; geen voetdoorsnede.', True)
    trace('Radar_BB', '53472-53489', front, mastplane,
          'Scanner en voet als aanzicht in mastvlak 532E0; geen draairuimte.', True)
    trace('Radar_SB_voet', '5348A-53490', front, mastplane,
          'Zichtbare voetlijnen in mastvlak 532E0, geen spiegelkopie van BB.', True)
    trace('Radar_langs', '5332A-5332B 533A0-533A2 533AA 533AF 533B0-533B3',
          profile, lambda x, z: (x, -2015, z),
          'Langsprojectie bij SB-as 5370C; peil 20126 volgt 5348C/D.', True)
    strip('Dakplatform', [(10156, 18067), (11911, 18067)], -881, 874,
          '49D1A 4ABDD', 'Bovenvlak rechte deel, rechthoekige interpretatie; geen randprofiel.')
