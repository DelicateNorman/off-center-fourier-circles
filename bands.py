"""Exact finite band examples and geometric negative controls. Standard library."""
from fractions import Fraction as F
from itertools import pairwise

def require(ok,what):
    if not ok:
        raise ArithmeticError(what)

def blocks(m,targets,old,tau):
    """Angle in turns. A void rectangle is (radial start, center, halfwidth)."""
    h=F(1,m)
    eta=min(tau*h/2,min((u/3 for _,_,u in old),default=h))
    lines={a for _,a,_ in old}
    require(all((a*m).denominator==1 for a in lines),'alignment')
    void=[(F(0),a,eta) for a in sorted(lines)]
    for j,w in enumerate(targets):
        require(8*tau<=w<=1-8*tau,'density')
        reserved=eta/h*((j*h in lines)+(((j+1)*h%1) in lines))
        width=h*(w-reserved)/(1-tau)
        void.append((tau,(j+F(1,2))*h,width/2))
    return sorted(void,key=lambda x:x[1])

def openings(intervals):
    return [(b,c) for (_,b),(c,_) in pairwise([(0,0)]+intervals+[(1,1)]) if c>b]

def check(void,old,targets,tau):
    m=len(targets)
    require(all(t in [0,tau] and d>0 and d<a<1-d for t,a,d in void),'nonpositive or wrapped')
    outer=[(a-d,a+d) for t,a,d in void]
    require(all(a[1]<b[0] for a,b in pairwise(outer)),'collision')
    inner=[(a-d,a+d) for t,a,d in void if t==0]
    prior=[(a-d,a+d) for t,a,d in old]
    require(len(inner)==len(prior),'lost channel')
    for (l,r),(p,q) in zip(inner,prior):
        require(p<l<r<q and l+r==p+q,'center and nesting')
        require(2*(r-l)<q-p,'narrowing')
    # Split at angle 0. This is stricter than checking a cyclic gap.
    for (l,r),(p,q) in zip(openings(inner),openings(prior),strict=True):
        require(l<=p<q<=r,'gate')
    # Independent accounting: intersect every void with the sector grid.
    areas=[F(0)]*m
    for t,a,d in void:
        l,r=(a-d)*m,(a+d)*m
        for j in range(int(l),min(int(r)+1,m)):
            areas[j]+=(min(r,j+1)-max(l,j))*(1-t)
    require(areas==targets,'wrong area')
    return (len(inner),len(outer),min(q-p for p,q in openings(outer)))

def reject(label,pattern,void,old,targets,tau):
    try:
        check(void,old,targets,tau)
    except ArithmeticError as exc:
        require(str(exc)==pattern,'unexpected failure')
        print('rejected:',label,'-',exc)
    else:
        raise AssertionError(label)

def main():
    count=0
    for tau in [F(1,80),F(1,10**11)]:
        old=[]
        for m in [4,8,32,64,128,512,1024]:
            targets=[[8*tau,1-8*tau,F(1,3),F(3,4),F(1,2)][(5*j*j+3*j+m)%5]
                     for j in range(m)]
            new=blocks(m,targets,old,tau)
            inherited,total,gap=check(new,old,targets,tau)
            count+=m
            print("tau",tau,"cells",m,"old",inherited,"voids",total,"least gap",gap)
            if m==32:
                p=next(i for i,(t,_,_) in enumerate(new) if t==0)
                mutate=lambda i,v:new[:i]+[v]+new[i+1:]
                t,a,d=new[p]
                reject('shifted ray','center and nesting',mutate(p,(t,a+d/11,d)),old,targets,tau)
                reject('zero width','nonpositive or wrapped',mutate(p,(t,a,0)),old,targets,tau)
                reject('lost strip','lost channel',new[:p]+new[p+1:],old,targets,tau)
                t,a,d=new[0]
                reject('undersized block','wrong area',mutate(0,(t,a,d/2)),old,targets,tau)
                reject('collision','collision',mutate(p,(0,new[p-1][1],d)),old,targets,tau)
            old=new
    print(count,'cell masses exact; 10 bad constructions rejected')

if __name__=='__main__':
    main()
