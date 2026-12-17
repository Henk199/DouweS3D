"""Rodenstaal #1 is forward. All displacements below in mm, not drawing units."""
import csv
import numpy as np
import shapely as sh
from bron4 import lines

SRC='Rodenstaal PD-0020778.001 C, Main design yard no.001, 07-09-2007, In progress'
PLAN='Rodenstaal PD-0024469.001 Cargo securing, Final'
DETAIL='Rodenstaal PD-0024481.001 Hatch cover 5, 03-09-2007, In progress'
S=700*7/(400.215-216.115)
# Open partial elevations: u of start of raised top, v top; separate local frame grids.
STACK={10:(273.724,1403.841),8:(268.212,1382.961),9:(268.212,1362.202),
       6:(268.326,1341.8),7:(268.326,1320.921),1:(851.041,1403.841),
       2:(856.553,1382.961),4:(856.553,1362.202),3:(858.611,1341.8),5:(858.611,1320.921)}
WIDTH=11500
Z=9300+(974.002-953.842)*S

def layout():
    x=17850
    for n in range(10,0,-1):
        length=6417 if n in (1,10) else 6122
        # Common crown width from side elevation, end panels longer on the outside.
        lead=834 if n==10 else 539.5
        trail=834 if n==1 else 539.5
        u,v=STACK[n]
        openx=(18000+(u-400.215)*S if n>=6 else 79600+(u-1066.312)*S)-lead
        yield n,x,length,lead,trail,openx-x,(1403.841-v)*S
        x+=length+10
    assert x-10==79750

def fitting():
    # Crop one actual double fitting from plan view, exclude long axes and dimension lines.
    a=lines(0)[:,:4].reshape(-1,2,2)
    b=a[((a[:,:,0]>437.6)&(a[:,:,0]<445.4)&(a[:,:,1]>195.5)&(a[:,:,1]<217.7)).all(axis=1)]
    b=np.unique(np.round((b-[441.305,206.579])*[11500/434.639,-11500/434.639],2),axis=0)
    assert len(b)>20
    return b

def build(mesh,surface,line,group,ref,R):
    g=group('12_Pontonluiken',(.29,.34,.37))
    marks=group('13_Containerbeslag',(.075,.10,.12))
    fit=fitting()
    moves={}
    with (R/'luikstanden.csv').open('w',newline='',encoding='utf8') as file:
        out=csv.writer(file);out.writerow(['luik','lengte','breedte','X_dicht','X_open','Z_top_dicht','Z_top_open','stapel','laag_vanaf_1'])
        for n,x,L,a,b,dx,dz in layout():
            levels=[10,8,9,6,7] if n>=6 else [1,2,4,3,5]
            out.writerow([n,L,WIDTH,x,round(x+dx,2),round(Z,2),round(Z+dz,2),'achter' if n>=6 else 'voor',levels.index(n)+1])
            prefix=f'Luik_{n:02d}_'
            moves[prefix]=(dx/1000,0,dz/1000)
            note='Werkcontour. 11500 breed; voegen 10. Schouder 80 onder kroon. Open plaats uit onderbroken stapelaanzicht; geen bewegingstraject.'
            crown=[(x,Z-80),(x+a-140,Z-80),(x+a,Z),(x+L-b,Z),(x+L-b+140,Z-80),(x+L,Z-80)]
            # 5 has its own construction section. Other covers use gross profile outline.
            bottom=Z-460 if n%2 else Z-(973.521-953.842)*S
            src=SRC+('; '+DETAIL+' snede 2-2' if n==5 else '')
            if n%2:
                row=[(x,bottom)]+crown+[(x+L,bottom)]
                note+=' Onderzijde Lower op 460 volgens snede 5 en zijprofiel (1321.282 tot 1338.562).'
            else:
                # Upper: relief in side silhouette, derived from the right end of no. 6.
                inset=(477.971-474.129)*S
                run=(474.129-471.842)*S
                rise=(1361.002-1356.922)*S
                left=[(x+inset+run,bottom),(x+inset,bottom+rise),(x,bottom+rise)]
                row=left+crown+[(2*x+L-u,z) for u,z in reversed(left)]
                note+=' Ondercontour Upper gespiegeld uit open zijbeeld 6; bruto, geen rubberprofiel.'
            vertices=[(u,y,z) for u,z in row for y in (-5750,5750)]
            mesh(prefix+'kap',g,vertices,[(j,j+2,j+3,j+1) for j in range(0,len(vertices)-2,2)],src,note)
            for sign,side in [(1,'BB'),(-1,'SB')]:
                surface(prefix+side,g,sh.Polygon(row),lambda u,z:(u,sign*5750,z),src,note+' Bruto zijvlak zonder uitsparingen of afdichting.',sign==1)
            if n in (7,1):
                u0,x0,profile=(400.215,18000,[(485.770,1335.802),(485.770,1337.242),(485.655,1337.961),(485.175,1338.441),(484.443,1338.562),(483.002,1338.562)]) if n==7 else (1066.312,79600,[(823.095,1418.601),(823.095,1420.16),(823.323,1420.762),(823.804,1421.242),(824.398,1421.48),(825.839,1421.48)])
                line(f'Open_gootprofiel_{n}',[(x0+(u-u0)*S,0,9300+(1424.002-v)*S) for u,v in profile],SRC,'Vaste profielprojectie open op CL, geen bevestigde Y. Voor vergelijking maat 52853.')
            # Z of the actual fittings is unknown; display only the projected plan strokes.
            vtx=[];edges=[]
            for k in (0,1):
                cx=17850+429+(10-n)*6132+k*5853
                assert x<cx<x+L
                for cy in (-5034,-2517,0,2517,5034):
                    for seg in fit:
                        p,q=seg*[1 if k==0 else -1,1]+[cx,cy]
                        if np.linalg.norm(p-q)<.01:continue
                        edges.append((len(vtx),len(vtx)+1))
                        vtx.extend((u,y,np.interp(u,*np.array(crown).T)) for u,y in (p,q))
            mesh(prefix+'FR32_258_plan',marks,vtx,[],PLAN,'10 dubbele plancontouren op kap geprojecteerd. Geen hoogte, diepte of materiaaldikte toegekend.',edges)
            if n==5:
                # Six principal web planes only on #5. No copying to other panels.
                for j,p in enumerate([575,1561,2547,3533,4519,5505]):
                    # Section datum 0 is 18 mm from the end reference.
                    u=x+18+p
                    surface(prefix+f'web_{j+1}',g,sh.box(-5750,bottom,5750,Z),lambda y,z:(u,y,z),
                            DETAIL,'Snede 2-2: webhartvlak; contour aan uiteinden niet uitgesneden, plaat 6 niet geëxtrudeerd.')
                for j,p in enumerate([325,901,1231,1887,2217,2873,3203,3859,4189,4845,5175,5752]):
                    u=x+18+p
                    z=np.interp(u,*np.array(crown).T)
                    line(prefix+f'profielas_{j+1}',[(u,-5750,z),(u,5750,z)],DETAIL,'As snede 2-2. Geen profielmaat geëxtrudeerd.')
    return moves
