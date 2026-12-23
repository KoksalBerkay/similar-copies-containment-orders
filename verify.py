#!/usr/bin/env python3
"""Independent exact tests for the explicit ellipse construction."""
from fractions import Fraction as Q
from itertools import permutations, product, combinations
import random

if not __debug__:
    raise SystemExit("Run without Python optimization.")

def dot(a,b): return sum(x*y for x,y in zip(a,b))
def tr(A): return tuple(zip(*A))
def mv(A,x): return tuple(dot(y,x) for y in A)
def mm(A,B): return tuple(tuple(dot(a,b) for b in tr(B)) for a in A)
def det2(A): return A[0][0]*A[1][1]-A[0][1]*A[1][0]
def det3(A):
    return sum((-1)**i*A[0][i]*det2(tuple(tuple(row[j] for j in range(3) if j!=i)
        for row in A[1:])) for i in range(3))
def inv(A):
    a,b=A[0];c,d=A[1]; D=det2(A)
    return ((d/D,-b/D),(-c/D,a/D))

# Center is sqrt(2)*center0 in the common normalized coordinates.
def body(rank,r,t,k,M):
    i,j,l=rank
    A=(3*Q(i+j)+M*l)/2
    B=M*l-i-j
    z=t*B/(2*k)
    c=(1-z*z)/(1+z*z); s=2*z/(1+z*z)
    q=1+t*A
    T=((q*c,-q*r*s),(q*s/r,q*c))
    return T, (t*(j-i),t*(i-j))

def support_test(F,u):
    T,a=F;v=mv(tr(T),u)
    return dot(a,u),dot(v,v)/2

def strictly_positive(c,A,B):
    # Return the sign test for c + sqrt(A) - sqrt(B) > 0.
    if c<0:
        q=-c
        L=A+B-q*q
        return A>B and L>0 and L*L>4*A*B and A>B+q*q
    if c==0: return A>B
    L=B-c*c-A
    return L<0 or (L>=0 and 4*c*c*A>L*L)

def contained(S,T,t,inc):
    X,a=S;Y,b=T
    invY=inv(Y);J=mm(invY,X);d=mv(invY,tuple(x-y for x,y in zip(a,b)))
    P=mm(tr(J),J);v=mv(tr(J),d)
    l=1-2*t*(inc[0]+inc[1])
    W=((l-P[0][0],-P[0][1],-v[0]),(-P[1][0],l-P[1][1],-v[1]),
        (-v[0],-v[1],(1-l)/2-dot(d,d)))
    return l>=0 and W[0][0]>0 and det2(W)>0 and det3(W)>0

def fixtures():
    for n in range(2,7):
        order=tuple(range(1,n+1))
        if n<=4:
            yield from (tuple(zip(order,A,B)) for A,B in product(permutations(order),repeat=2))
        else:
            rng=random.Random(3100+n)
            for _ in range(65):
                yield tuple(zip(order,rng.sample(order,n),rng.sample(order,n)))

good=bad=sets=0
for ranks in fixtures():
    n=len(ranks)
    for r in (Q(1,100),Q(1,2),Q(9,10),Q(999,1000)):
        k=1/r-r; t=r**3*k*k/(100*n**4*(1+k)**2)
        bodies=[body(z,r,t,k,2*n) for z in ranks]
        sets+=1
        for i,j in permutations(range(n),2):
            s,T=bodies[i],bodies[j]
            inc=tuple(y-x for x,y in zip(ranks[i],ranks[j]))
            if min(inc)>0:
                assert contained(s,T,t,inc),(ranks,r,i,j)
                good+=1
            else:
                u=(-1,1) if inc[0]<0 else (1,-1) if inc[1]<0 else (1,1)
                lo,A=support_test(s,u); hi,B=support_test(T,u)
                assert strictly_positive(lo-hi,A,B),(ranks,r,i,j)
                bad+=1
assert (sets,good,bad)==(2984,5124,36420),(sets,good,bad)
print(f"{sets} cases: {good} strict containments, {bad} exact separating support tests.")
