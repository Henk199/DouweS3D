"""GA-trapprojecties in scheeps-mm. Geen exportgeometrie; zie trappen.md."""
from ga import data


def build(mesh, surface, line, group, ref):
    segments, handles = data()
    scale = 5400 / 12.06228
    by_id = {}
    for key, segment in zip(handles, segments):
        by_id.setdefault(key, []).append(tuple(map(float, segment)))

    def select(spec):
        # Bereiken betreffen DWG-handles, niet posities in de npz.
        for token in spec.split():
            lo, _, hi = token.partition('-')
            for i in range(int(lo, 16), int(hi or lo, 16) + 1):
                key = f'{i:X}'
                for seg in by_id[key]:
                    yield key, seg

    def project(name, spec, view, level, note, keep=None):
        seen = set()
        for key, (u, v, w, t) in select(spec):
            if keep and not keep(abs(w-u), abs(t-v)):
                continue
            edge = tuple(sorted(((u, v), (w, t))))
            if edge in seen or edge[0] == edge[1]:
                continue
            seen.add(edge)
            pts = []
            for a, b in ((u, v), (w, t)):
                x = 5400 + (a + (103.3188644 if view == 'MK' else 104.13443))*scale
                if view == 'XZ':
                    pts.append((x, level, (b-195.21916)*scale))
                else:
                    pts.append((x, (b-(122.749423 if view == 'MK' else 170.66438))*scale, level))
            line(f'TR_{name}_{view}_{len(seen):03}', pts,
                 f'SC4458-100-05 DWG {key}', 'Projectie, geen onderdeel. '+note)

    def plan(name, spec, z=8300, keep=None, view='XY'):
        project(name, spec, view, z, f'Plan op Z{z}; geen tredehoogten.', keep)

    def profile(name, spec, plan_key, keep=None):
        # Langsprojectie op het midden van het betreffende plansymbool.
        ys = [y for _, s in select(plan_key) for y in s[1::2]]
        mid = ((min(ys)+max(ys))/2-170.66438)*scale
        project(name, spec, 'XZ', mid, f'Y van plan {plan_key}, geen bevestigingslijn.', keep)

    def across(dx, dy):
        return dx > 1.5 and dy < .001

    def along(dx, dy):
        return dy > 1.5 and dx < .001

    # Twee boven elkaar zichtbare profielen, slechts één plattegrond.
    plan('FR09', '4BBBA-4BBBC 4BBC6')
    plan('FR09_trede', '4BBBE 4BBC5 4BBC9 4BBCB 4BBCD 4BBCF 4BBD1 4BBD3 4BBD5 4BBD7', keep=across)
    plan('FR09_SB_rand', '4BE42-4BE44')
    profile('FR09', '49AE6-49B78', '4BBBA', lambda dx, dy: .43 < dx < .48 and dy < .001)

    plan('Achter_BB_dwars', '4A5D4 4A5E3 4A5FB 4A5FC')
    plan('Achter_BB_dwars_trede', '4A5D5-4A5DF', keep=across)
    profile('Achter_BB_dwars', '498E7-49913 49BC0-49BD1 49C65-49C6D',
            '4A5D4', lambda dx, dy: .43 < dx < .48 and dy < .001)
    plan('Aircon_BB', '4A706 4A708 4A709 4A715 4A69B')
    plan('Aircon_BB_trede', '4A67E-4A689 4A70C 4A70D 4A714', keep=along)

    plan('MK_BB_boven', '4BBEA-4BBED')
    plan('MK_BB_boven_trede', '4BBEE-4BBF8 4BC0E', keep=along)
    profile('MK_BB_boven', '4DDCA 4DDDA 4DDE8-4DDF1', '4BBEA')
    plan('MK_BB_onder', '5671D-5672E', 1400,
         lambda dx, dy: dy > 1 or dx > 4, view='MK')
    ys = [y for _, s in select('56720') for y in s[1::2]]
    project('MK_BB_onder', '4DD73', 'XZ', (sum(ys)/2-122.749423)*scale,
            'Y midden 56720; profiel eindigt boven tanktop.')

    plan('Vlucht_SB_luik', '51FA1 51FA2 51FA5 51FA6 51FA9 51FAA 52025 52026')
    profile('Vlucht_SB', '498DC-498E1 4991A-49925', '51FA1')

    for side, outer, inner in [('BB', '53C0E 53C0F 53C11 53C13 53C15 53C17', '53AA0'),
                               ('SB', '53C18 53C19 53C1B 53C1D 53C1F 53C21', '53AA1')]:
        plan('Bak_buiten_'+side, outer, 7800,
             lambda dx, dy: dx > 3 or (dx < .001 and dy > .8))
        plan('Bak_binnen_'+side, inner, 7800,
             lambda dx, dy: dy > 2 or (dy < .001 and dx > .8))
    plan('Bak_BB_deur', '4BB3A 4BB3B', 7800)
    # Geen sluitende koppeling aan een van de vier plansymbolen.
    project('Bak_onverdeeld', '49DAD-49DB0 49DB3', 'XZ', 0,
            'Profiel op CL; zijde en aansluiting niet vastgesteld.')
