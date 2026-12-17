"""R6, open projectievlakken in scheeps-mm. Grenzen en conflicten: gang6.md."""


def build(mesh, surface, line, group, ref, main_z, bak_z):
    grp = group('18_Gangboorddetails', (.83, .79, .63))
    ga = 'SC4458-100-05 DWG '
    moor = 'SC4458-220-01 plan en profiel; '
    deck = 'SC4458-110-02 FINAL 2/2 FR119'

    # XZ horizontals, not a pitch inferred from the plan symbols.
    lower = [('49DC8', 77474, 77682, 8007), ('49DC7', 77659, 77867, 8230),
             ('49DC6', 77844, 78052, 8452), ('49DC5', 78022, 78237, 8674)]
    # X, |Y| at intersections with the triangulated Kop_Oploop in R5.
    # These are cut lines of the model, NOT proposed tread outlines.
    upper = [
        ('49DB0', 9104, [(80319, 6318.793), (80502.1875, 6301.509), (80526, 6294.121)]),
        ('49DAF', 9319, [(80489, 6353.502), (80502.1875, 6352.258), (80696, 6292.132)]),
        ('49DAE', 9526, [(80674, 6347.817), (80722.157, 6332.878), (80882, 6315.556)]),
        ('49DAD', 9733, [(80852, 6374.926), (81022, 6356.504), (81042.242, 6350.224),
                         (81059, 6350.127)]),
    ]
    for side, sign, low_y, y, Y, plan in (
        ('BB', 1, 6060.18, 6052, 6489, '53C0E/F'),
        ('SB', -1, 6055.64, 6059, 6496, '53C18/19'),
    ):
        def strip(name, pairs, source, note):
            verts = [(x, sign*b, z) for pair in pairs for x, b, z in pair]
            faces = [(i, i+2, i+3, i+1) for i in range(0, len(verts)-2, 2)]
            mesh(name+'_'+side, grp, verts, faces if sign > 0 else [f[::-1] for f in faces],
                 source, note)

        # Side projection of the R4 upper rail, only where both contours exist.
        centre = 6633.35 if sign > 0 else 6640.75
        strip('Gangboord_Boven_Zijbeeld',
              [[(x, centre, z) for z in (8785, 8741)] for x in (20303.7, 75200)],
              ga+'49D9F/A0 4A751-6; '+moor+'v357.96/358.62',
              'Zijbeeld op hart R4-bovenregel; kruisprojectie, geen gesloten profiel.')

        for i, (handle, x, X, z) in enumerate(lower, 1):
            strip(f'Baktrap_Onder_{i}', [[(u, b, z) for b in (low_y, 6491.26)] for u in (x, X)],
                  ga+handle+'; '+moor+'u916.799-931.439',
                  'Tredeprojectie; Y uit mooring. Geen dikte, neus of bevestiging.')
        for i, (handle, z, cut) in enumerate(upper, 1):
            src = ga+handle+' '+plan+'; '+moor+'u954.539-969.179; kop5.Kop_Oploop R5'
            name = f'Baktrap_Boven_{i}'
            strip(name+'_Snede', [((x, y, z), (x, b, z)) for x, b in cut], src,
                  'Alleen deel binnen R5-oploop. Buitenrand is modelsnede, geen tredevorm.')
            x, X = cut[0][0], cut[-1][0]
            line(name+'_Bron_'+side, [(u, sign*b, z) for u, b in
                 [(x, y), (X, y), (X, Y), (x, Y), (x, y)]], src,
                 'Volledige projectie conflicteert met R5-oploop; zie gang6.md.')

        # Project the visible handrail contours onto the inboard symbol edge.
        # No outward copy, inferred stanchions or filled gaps between dashes.
        def rail(label, b, pairs, handles):
            strip('Bakleuning_'+label, [[(x, b, z) for x, z in pair] for pair in pairs],
                  ga+handles+'; '+moor+'bak',
                  'XZ-contour op binnenrand plansymbool. Montagezijde onbevestigd.')

        rail('Onder', 6023.87, [((77237, 8785), (77259, 8741)),
                               ((78156, 9889), (78185, 9837)),
                               ((78348, 9889), (78348, 9837))], '49DCA')
        rail('Boven', 6022, [((80096, 9889), (80111, 9837)),
                             ((81015, 10985), (81030, 10941)),
                             ((81193, 10985), (81193, 10941))], '49DB3 '+plan)
        for i, (x, X) in enumerate([(78348, 78563), (78674, 78748), (78852, 79082),
                                    (79185, 79259), (79363, 79578), (79696, 79763),
                                    (79867, 80096)], 1):
            rail(f'Tussen_{i}', 6023.87, [((u, 9889), (u, 9837)) for u in (x, X)],
                 '4A18C-199')

        # Show level checks only in the reference collection.
        line('Baktrap_Voet_'+side, [(77393, sign*b, main_z(77393, sign*b))
             for b in (6023.87, 6523.03)], ga+'49DCC; '+moor+'110-02 1/2',
             'Lokale dekhoogte bij profielvoet Z7793; geen steun.')
        line('Baktrap_Uitloop_'+side, [(x, sign*b, bak_z(82000)) for x, b in
             [(82000, 6000), (81243, 6000), (81243, 6700), (82000, 6700)]],
             deck, 'Plancontour op bakpeil; snijdt R5-oploop, geen toegevoegd bordes.')
