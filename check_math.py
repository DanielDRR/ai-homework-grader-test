from sympy import *
x,n=symbols('x n');p=symbols('p',positive=True)
print(simplify(diff(x/2*exp(2*x)-exp(2*x)/4,x)-x*exp(2*x)), integrate(Abs(symbols('t',real=True)-1),(symbols('t',real=True),0,2)), simplify(diff(p**p,p)/p**p), limit((1-cos(3*x))/x**2,x,0), summation(1/(n*(n+2)),(n,1,oo)), integrate(1/x**2,(x,-1,1)), integrate(sin(x)**3,(x,0,pi/2)))
print(.009/(.009+.99*.09), 2*60*40/100, 2*18.015)
import math; c=1e-8; h=(c+math.sqrt(c*c+4e-14))/2; print(-math.log10(h))

# Round 2: count every equally likely outcome
from itertools import product, permutations
from fractions import Fraction as F
cards=[('r','r'),('w','w'),('r','w')]; g=[s for s in ((c[i],c[1-i]) for c in cards for i in (0,1)) if s[0]=='r']
print("cards", F(sum(s[1]=='r' for s in g),len(g)))
g=[d for d in product(range(1,7),repeat=2) if 6 in d]; print("dice", F(1,len(g)))
g=[c for c in product('HT',repeat=3) if 'H' in c]; print("coins", F(1,len(g)))
g=[m for m in permutations('RRBB',2) if 'R' in m]; print("marbles", F(sum(m==('R','R') for m in g),len(g)))
kids=[k for k in (a+b for a in 'Aa' for b in 'Aa') if k!='aa']
print("one healthy child is a carrier", F(sum('a' in k for k in kids),len(kids)))
print("both healthy children are carriers", F(sum('a' in a and 'a' in b for a in kids for b in kids),len(kids)**2))

# Round 4: accounting, correct values
print("double-declining year 2", .4*30000)
print("9 months", (36000-4000)/8*9/12)
print("sale gain", 35000-(80000-50000), "debits = credits", 35000+50000 == 80000+5000)
print("units book value", 62000-.5*55000)
print("FIFO", 100*10+200*12+20*14, 130*14, 100*10+200*12+150*14)
print("bad debt", 9000+1500)
print("bank rec", 9150+1400-2050, 8200+700-40-360)
print("bond interest", 3000+5000/20)
print("new depreciation", (40000-16000)/(8-4))
print("operating cash flow", 50000+8000-3000-4000+2000)
