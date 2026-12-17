from curves import *
import csv
C=chains()
K=419.58/45675
def xy(i,fore):
    x,y=samples(C[i]).T
    return np.c_[(x-(97.319 if fore else 991.439))/K+(45675 if fore else 0),((726.9 if fore else 692.58)-y)/K]
def xz(i,fore):
    a=xy(i,fore);a[:,1]-=(155.28 if fore else 143.58)/K;return a
def intersect(a,x):
    k=np.where((a[:-1,0]-x)*(a[1:,0]-x)<=0)[0]
    return [a[i,1]+(a[i+1,1]-a[i,1])*(x-a[i,0])/(a[i+1,0]-a[i,0]) for i in k if a[i+1,0]!=a[i,0]]
ev=json.loads((D/'coordinate_evidence.json').read_text())
if __name__=='__main__':
    for fore,wl,but in [(False,[10,11,12,13,14,15,16,82,83,84,85,86,87,100,101,102,103,104,105,106],[0,1,2,3,4,5,80,81,99]),(True,[*range(42,56),73,74,75],[*range(28,37)])]:
        for ids,fn,tag,j in [(wl,xy,'WL',1),(but,xz,'BUT',2)]:
            for i in ids:
                a=fn(i,fore);err={}
                for e in ev:
                    x=e['xyz_mm'][0];y=e['xyz_mm'][j]
                    if tag not in e['column'] or (y==0 or y==6700):continue
                    r=intersect(a,x)
                    if r:err.setdefault(e['column'],[]).append(round(min(abs(v-y) for v in r)))
                print(i,sorted(err.items(),key=lambda t:np.median(t[1]))[:1])
