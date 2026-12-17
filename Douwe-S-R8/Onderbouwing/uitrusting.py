"""Douwe-S: open werkvlakken en afzonderlijke GA-projecties, mm. Zie uitrusting.md."""
import numpy as np
import shapely as sh
from ga import data


def build(mesh,surface,line,group,ref):
    g = group('06_Uitrusting',(.55,.33,.18))
    ga = 'SC4458-100-05 DWG '
    c = 'SC4458-110-01 NORMAL FRAME + 110-02 2/2 5600 OFF CL PS'
    raw, handles = data()
    a = (raw + [116.19671, -195.21916]*2) * (5400/12.06228)
    ids = np.array([int(h,16) for h in handles])

    def segment(h):
        r, = a[handles == h]
        return tuple(map(float,r))

    # Verticaal vlak en plaatstroken op constructielijnen, geen volumemodel.
    lo, hi = 22900, 73080
    foot = 7800 + 50*(6700-5600)/(6700-4900)
    for sign, side in ((1,'BB'),(-1,'SB')):
        note = 'Werkgrens FR34-St16, geen plaateinden. Spiegeling volgens 110-01. '
        surface('Luikhoofd_langs_'+side,g,sh.box(lo,foot,hi,9300),
                lambda x,z:(x,sign*5600,z),c,note+'16 DH36; onderrand op dekzeeg/dwarshelling.',sign>0)
        for part, w, z in [('Topstrip',440,9300),('CL1',150,8800),('CL2',150,8300)]:
            surface('Luikhoofd_'+part+'_'+side,g,sh.box(lo,5600,hi,5600+w),
                    lambda x,y:(x,sign*y,z),c,note+'440x30 boven; CL.1 en CL.2 FB150x20, nominaal.',sign<0)
        line('Kraan_railreferentie_'+side,[(lo,sign*6010,9300),(hi,sign*6010,9300)],
             c,'6010 OFF CL op topvlak geprojecteerd, geen railprofiel of loophoogte.')

    # Het GA-vooraanzicht en het dekplan verschillen licht; kies de planbreedte.
    cl = segment('4B79A')[1]
    def trace(name,first,last,project,mask=True,minimum=0):
        # Verbind alleen exact aansluitende lijnstukken, nooit tussen losse contouren.
        rows = a[(ids>=int(first,16)) & (ids<=int(last,16)) & mask]
        pairs = {tuple(sorted(((u,v),(w,t)))) for u,v,w,t in rows if (u,v)!=(w,t)}
        paths = sh.line_merge(sh.MultiLineString(sorted(pairs)))
        for j,path in enumerate(sh.get_parts(paths)):
            if path.length < minimum:
                continue
            line(f'GA_{name}_{j:04}',[project(u,v) for u,v in path.coords],
                 ga+first+'-'+last,'2D bronprojectie incl. hulplijnen; geen materiaal of bevestigde diepte.')

    def profile(x,z):
        return x,0,z

    trace('Luikenkraan_profiel','490BD','49175',profile)
    trace('Voormast_profiel','53928','53946',profile)
    trace('Achtermast_profiel','532B0','5340F',profile,(a[:,0]<10000)&(a[:,1]>16000),150)
    segment_x,centre = segment('532E0')[0],segment('53447')[0]
    trace('Achtermast_dwars','53410','5370D',
          lambda u,z:(segment_x,u-centre,z),
          (a[:,0]>99000)&(a[:,0]<106000)&(a[:,1]>16000),150)
    trace('Anker_profiel','49719','497C0',profile)
    trace('Ankerlier_profiel','51872','51BA9',profile,(a[:,0]>83000)&(a[:,0]<86000)&(a[:,1]>9900),150)
    trace('Bakbeslag_profiel','51BAA','51C42',profile)
    shift = segment('4A8CC')[0]-segment('4A3DC')[0]
    trace('Bakbeslag_plan','4A8CC','57FFF',lambda u,v:(u-shift,v-cl,0),
          (a[:,0]>101300)&(a[:,2]>101300)&(a[:,0]<108000)&(a[:,2]<108000)&
          (a[:,1]>cl-4200)&(a[:,3]>cl-4200)&(a[:,1]<cl+4200)&(a[:,3]<cl+4200),300)
