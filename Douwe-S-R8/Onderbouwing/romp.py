from match import *
from collections import defaultdict
from scipy.spatial import cKDTree
from scipy.interpolate import PchipInterpolator

# Index in curves.chains(), not a CAD entity id. Rotated PDF coordinates.
wl=[{250:105,500:106,1000:100,1500:101,2000:103,3000:85,4000:87,5000:11,6000:13},
    {250:42,500:43,1000:44,1500:45,6000:50,7000:51}]
but=[{500:99,1000:80,2000:0,3000:1,4000:2,5000:3,6000:4},
     {1000:30,2000:31,3000:32,4000:33,5000:34,6000:35}]
dwars={'transom':21,'0':89,'0.5':95,'1':90,'1.5':96,'2':91,'2.5':97,'3':92,
       '3.5':98,'4':93,'14':60,'15':61,'16':62,'17':63,'17.5':65,'18':64,
       '18.5':66,'19':68,'19.5':70,'20':69}
def body(st):
    x,y=samples(C[dwars[st]]).T
    return np.c_[(1579.859-x)/K,(549-y)/K] if dwars[st] in [21,*range(89,99)] else np.c_[(x-671.999)/K,(571.62-y)/K][::-1]
def refine(st,pts):
    """Add only shape deviations from the local chord, locking both table endpoints."""
    a=body(st)
    if st=='transom':a=a[::-1]
    if st=='14':
        # Curve 60 starts between the tabulated flat and B6000. Preserve
        # the measured start rather than continuing the chord past it.
        assert pts['flat'][0]<a[0,0]<6000 and 0<a[0,1]<pts['B6000.0'][1]
        pts['spantcurve 60 begin']=tuple(a[0])
    a=a[np.r_[True,np.linalg.norm(np.diff(a,axis=0),axis=1)>.001]]
    s=span(a)
    pp=np.array(sorted(set(pts.values()),key=lambda p:(p[1],p[0])))
    # Project onto segments, not merely the sampled vertices. A long
    # segment can otherwise fail the 25 mm gate despite lying on the curve.
    ab=np.diff(a,axis=0)
    u=np.clip(((pp[:,None,:]-a[:-1])*ab).sum(axis=2)/(ab*ab).sum(axis=1),0,1)
    candidates=a[:-1]+u[:,:,None]*ab
    errors=np.linalg.norm(candidates-pp[:,None,:],axis=2)
    indices=errors.argmin(axis=1)
    take=np.arange(len(pp)),indices
    dist=errors[take]
    idx=s[indices]+u[take]*np.diff(s)[indices]
    feet=candidates[take]
    for j,(p,q) in enumerate(zip(pp,pp[1:])):
        l,r=idx[j:j+2]
        if r<=l or max(dist[j:j+2])>25 or q[1]-p[1]<10 or np.linalg.norm(q-p)<90:continue
        for t in np.linspace(0,1,int(np.ceil(np.linalg.norm(q-p)/50))+1)[1:-1]:
            yz=np.array([np.interp(l+t*(r-l),s,c) for c in a.T])
            yz+=(p-feet[j])*(1-t)+(q-feet[j+1])*t
            if not p[1]<yz[1]<q[1] or not 0<yz[0]<=6700:continue
            if abs(q[0]-p[0])<.01:continue
            if st not in ('1','1.5','2','2.5') and not p[0]<=yz[0]<=q[0]:continue
            pts[f'spantcurve {dwars[st]} vak {j} t={t:.5f}']=tuple(yz)
def span(a):
    s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(a,axis=0),axis=1))]
    return s/s[-1]
def loft(rows):
    v=[];faces=[];last=None
    for row,pts in enumerate(rows):
        s=span(np.array(pts));n=len(v);v.extend(pts)
        if last is not None:
            i=j=0
            if pts[0][0]==4567.5 and pts[0][2]<250:
                j=next(k for k,p in enumerate(pts) if p[2]==3265)
                s[:j]=0;s[j:]=span(np.array(pts[j:]))
            while i+1<len(last) or j+1<len(s):
                if j+1==len(s) or (i+1<len(last) and last[i+1]<=s[j+1]):
                    faces.append((m+i,m+i+1,n+j));i+=1
                else:
                    faces.append((m+i,n+j+1,n+j));j+=1
        m=n;last=span(np.array(pts))
    return np.array(v),faces

def construct():
    source=json.loads((D/'sections.json').read_text())
    b=list(csv.DictReader(open('breedte_R2.csv')))
    h=list(csv.DictReader(open(D/'offsets_height.csv')))
    rows=[];trace=[];checks=[];curves={}
    stem=np.vstack([[[460.379,571.62],[461.219,571.56],[462.119,571.5],[462.959,571.38]],samples(C[36]),[[526.739,477.96],[526.739,468.72]]])
    stem=np.c_[91350+(stem[:,0]-516.899)/K,(571.62-stem[:,1])/K]
    for i,(r,t,old) in enumerate(zip(b,h,source,strict=True)):
        st=r['station'];assert st==t['station']==old['station']
        x=-2200 if i==0 else 4567.5*float(st)
        pts={}
        if r['flat']:
            pts['CL']=(0,0);pts['flat']=(int(r['flat']),0)
        for z in [250,500,1000,1500,2000,3000,4000,5000,6000,7000,8000]:
            if r[str(z)] and z<int(t['upper']):pts[f'W{z}']=(int(r[str(z)]),z)
        for y in [500,1000,2000,3000,4000,5000,6000]:
            for j,z in enumerate(t[str(y)].split('/')):
                if z and int(z)<int(t['upper']):pts[f'B{y}.{j}']=(y,int(z))
        pts['upper']=(int(r['upper']),int(t['upper']))
        assert set(pts.values())=={tuple(a[1:]) for a in old['points']} and x==old['x_mm']
        if i<3:
            pts['CL']=(0,[5076,4523,body(st)[0,1]][i])
            pts['knuckle']=(int(r['knuckle_aft']),int(t['knuckle_aft']))
        if i>=26:pts['CL']=(0,np.interp(x,*stem.T))
        if st in dwars:
            a=body(st);tree=cKDTree(a)
            if st=='1':pts['CL spant 90']=(0,a[0,1])
            for k,p in pts.items():
                if a[:,1].min()<=p[1]<=a[:,1].max():
                    checks.append([st,k,'spant '+str(dwars[st]),round(tree.query(p)[0],2)])
        rows.append((x,pts))
    assert len(rows)==29
    grid=[]
    def insert(x,pts,name):
        if name.startswith('station ') and name.split()[1] in dwars:
            pts=pts.copy()
            refine(name.split()[1],pts)
        if 36540<=x<=54810:
            kim=np.array([[5900,0],[6000,8],[6450,250],[6628,500],[6700,800]])
            s=span(kim);curve=PchipInterpolator(s,kim)
            pts['flat_side tabel']=(6700,800)
            for t in np.linspace(0,1,21)[1:-1]:
                if min(abs(s-t))>.01:pts['kim PCHIP '+str(t)]=tuple(curve(t))
        vals=sorted(set(pts.values()),key=lambda p:(p[1],p[0]))
        grid.append([(x,y,z) for y,z in vals])
        for k,(y,z) in pts.items():trace.append((x,y,z,k,name))
    for f in [0,1]:
        for tag,ids,fn in [('W',wl[f],xy),('B',but[f],xz)]:
            for level,id in ids.items():curves[f,tag+str(level)]=id,fn(id,f)
        curves[f,'flat']=(54 if f else 14,xy(54 if f else 14,f))
    curves[1,'upper']=55,xy(55,1)
    for i,((u,left),(v,right)) in enumerate(zip(rows,rows[1:])):
        insert(u,left,'station '+b[i]['station'])
        f=int(u>=45675)
        for t in (.25,.5,.75):
            x=u+t*(v-u);pts={}
            if i in (2,3):continue
            for key in left:
                if key not in right:continue
                if i==25 and key=='CL':continue
                p=np.array(left[key]);q=np.array(right[key]);m=(1-t)*p+t*q
                lookup=key.split('.')[0];how='lineair'
                if (f,lookup) in curves:
                    id,a=curves[f,lookup];axis=int(key.startswith('B'))
                    vals=[intersect(a,s) for s in (u,x,v)]
                    if all(len(r)==1 for r in vals):
                        l,c,r=[r[0] for r in vals]
                        dl=p[axis]-l;dr=q[axis]-r
                        if t==.5:checks.extend([[b[i]['station'],key,id,round(dl,2)],[b[i+1]['station'],key,id,round(dr,2)]])
                        if max(abs(dl),abs(dr))<=15 and p[axis]!=q[axis]:
                            m[axis]=np.clip(c+(1-t)*dl+t*dr,min(p[axis],q[axis]),max(p[axis],q[axis]))
                            how='Bezier '+str(id)+' met eindcorrectie'
                if key=='CL' and i>=26:m[1]=np.interp(x,*stem.T);how='steven 36'
                if key=='upper' and 18270<x<22837.5:
                    m[1]=8300-500*np.clip((x-19550)/2500,0,1);how='profiel FR29+150 / FR33-150'
                pts[key+' '+how]=tuple(m)
            if i>=25:
                for z,id in wl[1].items():
                    if 'W'+str(z) in left and 'W'+str(z) not in right:
                        a=xy(id,1);ys=intersect(a,x)
                        if ys and z>np.interp(x,*stem.T):pts['WL direct '+str(id)]=(ys[0],z)
                for k in list(pts):
                    if k.startswith('B500.'):
                        ys=[z for id in [28,29] for z in intersect(xz(id,1),x)]
                        if len(ys)==1:
                            del pts[k];pts['B500.0 profiel 28/29']=(500,ys[0])
            if i==25 and x>=stem[0,0]:pts['CL steven 36']=(0,np.interp(x,*stem.T))
            if i==25 and x<stem[0,0]:
                pts['CL vlak']=(0,0)
                pts['flat lineair tot voet']=(left['flat'][0]*(stem[0,0]-x)/(stem[0,0]-u),0)
            if i>=6:
                # Avoid a local fold from crossing independently interpolated ordinates.
                for k,(y,z) in list(pts.items()):
                    if k.startswith('B') and any((Y-y)*(Z-z)<0 for label,(Y,Z) in pts.items() if not label.startswith('B')):
                        del pts[k]
            insert(x,pts,'tussenstation')
    insert(rows[-1][0],rows[-1][1],'station 20')
    # Centreline bow to upper-deck edge; no extrapolation of skin to bulwark.
    tip=np.interp(7800,stem[:,1],stem[:,0])
    for x in np.linspace(91350,tip,13)[1:-1]:
        bot=np.interp(x,*stem.T);pts={'CL profiel':(0,bot)}
        for z,id in [(6000,50),(7000,51),(7800,55)]:
            if z<=bot:continue
            a=xy(id,True);ys=intersect(a,x)
            if ys:pts['WL '+str(id)]=(ys[0],z)
            elif z==7800:pts['sluiting dekzijde']=(0,z)
        insert(x,pts,'stevenstrook')
    v,faces=loft(grid)
    v=np.vstack([v,[tip,0,7800]])
    for i in range(len(v)-1-len(grid[-1]),len(v)-2):faces.append((i,i+1,len(v)-1))
    for name,header,records in [('romp_xyz',['x','y_BB','z','veld','basis'],trace+[(tip,0,7800,'CL','profiel')]),('bronresidu',['station','veld','curve','mm'],checks)]:
        with open(name+'.csv','w',newline='') as fp:
            w=csv.writer(fp);w.writerow(header);w.writerows(records)
    return v,faces,grid,stem
if __name__=='__main__':
    v,f,g,s=construct()
    print(len(v),len(f),v.min(0),v.max(0),g[-1],s[0])
