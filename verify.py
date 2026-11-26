from itertools import product
from math import gcd

def count(m,n,q):
    g=gcd(m,n)
    d=gcd(g,2)
    h=g//d
    return sum(((r+1)**h-2*r**h+max(r-1,0)**h)*(q-r)**h for r in range(q))**d

def brute(m,n,q):
    rows=list(product(range(q),repeat=n))
    total=0
    for a,b in product(rows,repeat=2):
        prev,cur=a,b
        for _ in range(m):
            nxt=tuple(cur[(j-1)%n]+cur[(j+1)%n]-prev[j] for j in range(n))
            if min(nxt)<0 or max(nxt)>=q:
                break
            prev,cur=cur,nxt
        else:
            total+=(prev==a and cur==b)
    return total

cases=0
for m,n,q in product(range(1,7),range(1,5),range(1,5)):
    assert brute(m,n,q)==count(m,n,q),(m,n,q)
    cases+=1
a=[0]+[count(n,n,2)//2 for n in range(1,33)]
# Q=(1-x^2)(1-4x^2)(1-2x^2); P=x(1+2x-2x^2)(1+2x^2).
P=[0,1,2,0,4,-4]
for n in range(len(a)):
    assert sum(c*a[n-j] for j,c in [(0,1),(2,-7),(4,14),(6,-8)] if j<=n)==(P[n] if n<len(P) else 0)
print("Direct time evolution matched",cases,"finite tori; binary square OGF matched through 32.")
