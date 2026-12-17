from inspectie import *
import numpy as np
def chains():
    doc,p=page(0);m=p.rotation_matrix
    result=[];chain=[]
    for q in p.get_drawings():
        for t in q['items']:
            if t[0]!='c':continue
            a,b,c,d=[np.array(list(v*m)).round(3) for v in t[1:]]
            if not chain or not np.array_equal(chain[-1][-1],a):
                chain=[];result.append(chain)
            chain.append([a,b,c,d])
    return [np.array(c) for c in result if np.ptp(np.array(c)[:,:,0])>4 or np.ptp(np.array(c)[:,:,1])>6]
def samples(c):
    t=np.linspace(0,1,101)[:,None];s=1-t
    return np.concatenate([s**3*a+3*t*s**2*b+3*t*t*s*d+t**3*e for a,b,d,e in c])
if __name__=='__main__':
    for i,c in enumerate(chains()):
        if 450<c[0,0,1]<730:print(i,len(c),*c[0,0].round(2),*c[-1,-1].round(2))
