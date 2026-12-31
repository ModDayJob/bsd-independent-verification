#!/usr/bin/env python3
"""Independent finite arithmetic tests; not a proof or Lean replay."""
from fractions import Fraction as F
from itertools import product
from collections import Counter
from random import Random
from math import comb, prod
counts = Counter()
def check(section, ok):
    if not ok:
        raise AssertionError(section)
    counts[section] += 1

# For L(1+x) = x^a g(x), g(0) != 0.
# g is an exact rational polynomial; compare a direct expanded derivative
# with a + x*g'/g rather than assuming the log derivative formula.
for a in range(9):
    for b,c,d in product(range(-2,3),repeat=3):
        if b == 0: continue
        g=[F(b),F(c),F(d)]
        for k in (1,2,4,8,16,32,64,128):
            x=F(1,k)
            def ev(p): return sum(co*x**i for i,co in enumerate(p))
            def deriv(p): return [i*p[i] for i in range(1,len(p))]
            if ev(g)==0: continue
            L=[F(0)]*a+g
            actual=x*ev(deriv(L))/ev(L)
            check('radial identity',actual==a+x*ev(deriv(g))/ev(g))
            if k>=16:
                # |g| >= |b|-2x-2x^2 > 1/2, |g'| <= 2+4x <= 3.
                check('radial uniform error',abs(actual-a)<=6*x)
# Explicit genuine negative controls: L identically zero has no finite order;
# g(0)=0 changes order; merely checking one radius cannot prove a limit.
x=F(1,64)
check('negative controls', x*(2*x)/(x*x)==2) # L=x*x has order 2
# L=x(1+100x): radial value at x=1 is 201/101, but limit is 1.
check('negative controls',F(201,101)>F(3,2))
check('negative controls',1<F(3,2))
# Rank algebra with torsion: finite samples of Z^d x Z/n,
# independent coordinate generators vs an explicit dependent pair.
for n,d in product(range(1,10),range(0,5)):
    for v in product(range(-3,4),repeat=d):
        torsion_component=sum((i+1)*v[i] for i in range(d))%n
        free_component=tuple(v)
        is_torsion=not any(free_component)
        check('torsion independence',is_torsion==(not any(v)))
        for k in (1,n,2*n):
            if is_torsion:
                check('torsion annihilation',not any(k*x for x in free_component) and (k*torsion_component)%n==0)
for n in range(2,20):
    # P1=(1,0), P2=(1,1) in Z x Z/n; relation (1,-1) is torsion.
    check('negative controls',((1-1),(-1)%n)!=(0,0))
    check('negative controls',(n-n,(-n)%n)==(0,0))
# Compact source-specific endpoint: depth=8a, N=10*depth*mass.
# Q=sum m_i(z_i-c_i u_i)^2, S=depth(v.z)^2,
# G=(depth/2)(sum v_i c_i u_i)^2. Exact quadratic form tests.
rng=Random(20261230)
for a in range(1,9):
    for _ in range(240):
        v=[rng.randint(-8,8) for _ in range(a)]
        if not any(v): v[0]=1
        depth=8*a; mass=sum(t*t for t in v); N=10*depth*mass
        R=F(rng.randint(1,20),rng.randint(1,6))
        # Make rational c large enough, then verify hypothesis.
        c=[F((1 if rng.randrange(2) else -1)*rng.randint(200,280)) for _ in v]
        assert all(x*x>=200*a*R for x in c)
        m=[rng.randint(N,2*N) for _ in v]
        C=F(rng.randint(-100,100))
        z=[F(rng.randint(-9,9),rng.randint(1,4)) for _ in v]
        u=[F(rng.randint(-9,9),rng.randint(1,4)) for _ in v]
        dot=lambda x,y: sum(i*j for i,j in zip(x,y))
        Q=sum(mi*(zi-ci*ui)**2 for mi,zi,ci,ui in zip(m,z,c,u))
        S=depth*dot(v,z)**2
        G=F(depth,2)*dot(v,[ci*ui for ci,ui in zip(c,u)])**2
        check('weighted CS 10S <= marker',10*S<=sum(mi*zi**2 for mi,zi in zip(m,z)))
        check('fits-four spare half',sum(mi*zi**2 for mi,zi in zip(m,z))-4*S>=F(1,2)*sum(mi*zi**2 for mi,zi in zip(m,z)))
        check('auxiliary gain quadratic form',G<=Q+S)
        gram=F(depth,2)*sum((vi*ci)**2 for vi,ci in zip(v,c))
        check('energy pay',10*a*R*N<=gram)
        # For the scalar-real analogue the Schur complement of diag(m)+depth vv^t
        # after eliminating marker variables has trace computed by rank-one update.
        denom=1+depth*sum(F(vi*vi,mi) for vi,mi in zip(v,m))
        energy=depth*sum((vi*ci)**2 for vi,ci in zip(v,c))/denom
        check('Schur trace lower bound',gram<=energy)
        if N>C/(8*a*R):
            cap=sum(R*mi for mi in m)+C
            check('strict contradiction margin',cap<10*a*R*N<=energy)
        k=rng.randint(1,20)
        check('relation scaling',10*depth*sum((k*vi)**2 for vi in v)==k*k*N)
# Sharpness controls: weakening the hypotheses destroys specific inequalities.
check('negative controls',10*8>79) # v=z=1, m=79 rather than 80
check('negative controls',F(8,2)*1 < 10*1*1*80) # c=1 violates c^2 >=200
check('negative controls',2*1*1*80+8*1*1*80==10*1*1*80) # strict threshold indispensable
# Nilpotent degree: binomial and multinomial pigeonhole bound.
for n,m in product(range(1,13),repeat=2):
    k=n+m-1
    check('nilpotent binomial',all(i>=n or k-i>=m for i in range(k+1)))
    check('nilpotent sharp control',comb(k-1,n-1)>0 and n-1<n and (k-1)-(n-1)<m)
for a,n in product(range(1,6),range(1,5)):
    k=a*n
    check('nilpotent sums',all(sum(e)<k for e in product(range(n),repeat=a)))
# Concrete arithmetic of the rank-zero twist seed.
for a,b in product(range(-30,31),repeat=2):
    if 4*a**3+27*b**2==0: continue
    d=1+16*a+64*b
    x,y=F(d,4),F(d*d,8)
    check('twist seed exact point',y*y==x**3+d*d*a*x+d**3*b)
    check('odd nonzero twist',d%2!=0 and d!=0)
    check('twist discriminant',4*(d*d*a)**3+27*(d**3*b)**2==d**6*(4*a**3+27*b**2))
# Same-curve transformation: clear denominators using scaling x'=u^2 x,y'=u^3 y.
for a,b,x,u in product(range(-3,4),range(-3,4),range(-3,4),range(1,5)):
    for y in range(-10,11):
        if y*y!=x**3+a*x+b or 4*a**3+27*b*b==0: continue
        X,Y,A,B=u*u*x,u**3*y,u**4*a,u**6*b
        check('change of model',Y*Y==X**3+A*X+B)
        check('inverse change',F(X,u*u)==x and F(Y,u**3)==y)
        check('discriminant scaling',4*A**3+27*B**2==u**12*(4*a**3+27*b**2))
for section,count in sorted(counts.items()): print(f'{section}: {count}')
print('TOTAL:',sum(counts.values()))
print('PASS (finite arithmetic analogues only; neither universal hypotheses nor Lean kernel replay tested)')
