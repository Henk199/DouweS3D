"""Frontprofiel, scheeps-mm. Geen maatvoering uit de perspectieffoto's."""
import numpy as np
from ga import data

def build(mesh,surface,line,group,ref,main_z,bak_z):
    a,h=data()
    p=(a+[116.19671,-195.21916]*2)*5400/12.06228
    center=p[h=='49548'][0].reshape(2,2)
    wing=p[h=='4954A'][0].reshape(2,2)
    assert np.allclose(center[:,1],wing[:,1],atol=1)
    assert np.allclose(center[:,0]-wing[:,0],700,atol=5)
    g=group('28_Brugzonneklep',(.83,.84,.81))
    src='SC4458-100-05 49548/4954A/49554; 110-02 FINAL 2/2 kompasdek; 260-09B A-A; foto F3/F4'
    note='GA-profielen verbonden via vijf frontvelden. Y-knikken volgens kompasdek, constant in hoogte als werkhypothese. Geen plaatdikte of zijretour.'
    def row(c,w,z,b,t):
        return [(x,y,z) for x,y in [(w,-4800),(w,-t),(c,-b),(c,b),(w,t),(w,4800)]]
    lo,hi=[row(x,w,z,1673,2459) for (x,z),(w,_) in zip(center,wing)]
    # Snap the intermediate edge to the actual model deck, retaining GA extremes.
    import bpy
    mid=sorted([tuple(v.co*1000) for v in bpy.data.objects['Kompasdek_nominaal'].data.vertices
                if v.co.x>11.55],key=lambda q:q[1])
    assert len(mid)==6
    def band(name,r,s):
        f=[tri for i in range(5) for tri in [(i,i+1,i+7),(i,i+7,i+6)]]
        mesh('Stuurhuis_Zonneklep_'+name,g,r+s,f,src,note)
    band('Onder',lo,mid)
    band('Boven',mid,hi)
    z=center[0,1]
    x=11700+(z-14600)*np.tan(np.deg2rad(15))
    b=1450+(z-14600)*93.5/(952*np.cos(np.deg2rad(15)))
    band('Soffiet',lo,row(x,x-700,z,b,b+785))

def check(raw,overlay,profile,save):
    keys=[k for k in raw if k.startswith('Stuurhuis_Zonneklep_')]
    assert len(keys)==3
    overlay('Brugzonneklep_GA',(-92,230,-87,234),290,[0,2],profile,keys,'R8 | Brugzonneklep en onderzijde')
    v=lambda k:1000*np.array(raw[k]['v'])
    mid=v('Stuurhuis_Zonneklep_Onder')[6:]
    assert np.allclose(mid,v('Stuurhuis_Zonneklep_Boven')[:6])
    deck=v('Kompasdek_nominaal')
    gaps=[np.linalg.norm(deck-q,axis=1).min() for q in mid]
    assert max(gaps)<2,gaps
    a,h=data()
    rows=[]
    for q,gap in zip(mid,gaps):
        handle='49548' if abs(q[1])<2000 else '4954A'
        x,z,X,Z=(a[h==handle][0]+[116.19671,-195.21916]*2)*5400/12.06228
        rows.append([handle,*q,gap,q[0]-np.interp(q[2],[z,Z],[x,X])])
    save('Brugzonneklep.csv',['GA','X','Y','Z','afstand_dekpunt_mm','dx_tov_rechte_GA_mm'],rows)
    print('Klep: max afstand tot dekpunt, max profielverschil mm:',max(gaps),max(abs(r[-1]) for r in rows))
