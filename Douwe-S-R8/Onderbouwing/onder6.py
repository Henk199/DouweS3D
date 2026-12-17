"""Roer en schroef, alleen wat het GA-profiel vastlegt. Eenheid mm."""
import numpy as np
import shapely as sh
from ga import data

def build(mesh,surface,line,group,ref,main_z,bak_z):
    g=group('21_Onderwaterprofiel',(.23,.075,.045))
    src='SC4458-100-05 GA zijaanzicht AP/BL '
    a,h=data()
    p=(a+[116.19671,-195.21916]*2)*5400/12.06228
    def xy(handle):
        return p[h==handle].reshape(-1,2)
    bottom=xy('4E4A4')
    top=xy('4E4A9')
    outline=sh.Polygon(np.vstack([bottom,top]))
    surface('Roer_middenprofiel',g,outline,lambda x,z:(x,0,z),
            src+'49C43 4E4A4 4E4A9 4BB49','CL-projectie onderblad; geen dikte, balansdeel of lager aangenomen.')
    codes=np.array([int(v,16) for v in h])
    for name,first,last in [('Roer_bovenlijnen','4E4A5','4E4AA'),
                            ('Schroef_naaf','4E4B5','4E54A'),
                            ('Schroef_bladsilhouet','4E647','4E64F')]:
        seg=p[(codes>=int(first,16))&(codes<=int(last,16))].reshape(-1,2,2)
        if name.startswith('Schroef'):
            seg=seg[((seg[:,:,0]>940)&(seg[:,:,0]<2450)&(seg[:,:,1]>=0)&(seg[:,:,1]<3300)).all(axis=1)]
        seg=np.unique(np.round(seg[np.linalg.norm(seg[:,0]-seg[:,1],axis=1)>.1],3),axis=0)
        mesh(name,g,[(x,0,z) for x,z in seg.reshape(-1,2)],[],src+first+'–'+last,
             'Zijbeeld op CL, geen bladgeometrie of bevestigde vrije ruimte.',
             [(2*i,2*i+1) for i in range(len(seg))])
    # Measure the swept envelope separately from the blade outlines.
    x,z=xy('4E548')[0,0],xy('4E547')[0,1]
    r=(xy('4E647')[0,1]-xy('4E64D')[0,1])/2
    line('Schroef_slagcirkel',[(x,r*np.sin(t),z+r*np.cos(t)) for t in np.linspace(0,2*np.pi,97)],
         src+'4E548/547/647/64D','Afgeleide omhullende uit extrema, geen materiaal.')
