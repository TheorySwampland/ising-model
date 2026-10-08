from fractions import Fraction as Q
from math import factorial
from itertools import product
from pathlib import Path
import json,hashlib
out=Path(__file__).with_suffix(".json")
M=12
def parts(n,lo=1):
    if n==0:
        yield []
    for j in range(lo,n+1):
        for tail in parts(n-j,j): yield [j]+tail
def count_labels(part):
    counts={j:part.count(j) for j in set(part)}
    den=1
    for j,k in counts.items(): den*=factorial(2*j)**k*factorial(k)
    return factorial(2*sum(part))//den
t={1:1,2:1};cm={};rec=[]
for m in range(2,M+1):
    cm[m]=sum(count_labels(p)*factorial(len(p)-1) for p in parts(m))
    b=factorial(2*m)//(24*2**(m-2)*factorial(m-2))
    value=b
    for part in parts(m):
        if len(part)==1 or all(r==1 for r in part):continue
        k=sum(r>1 for r in part);term=count_labels(part)*2**(k-1)
        for r in part:
            if r>1:term*=t[r]
        value+=term
    if m==2:assert value==1
    t[m]=value
    assert value<=factorial(2*m)*16**(m-1)
    rec.append({"m":m,"pair_avoidance_c_m":cm[m],"absolute_source_t_m":value,
                "explicit_upper":factorial(2*m)*16**(m-1)})
assert [cm[m] for m in range(2,6)]==[4,46,1114,46246]
def add(a,b):return [a[i]+b[i] for i in range(M+1)]
def scale(a,s):return [s*x for x in a]
def mul(a,b):return [sum(a[j]*b[i-j] for j in range(i+1)) for i in range(M+1)]
def exp(a):
    assert a[0]==0
    v=[Q(0)]*(M+1);v[0]=Q(1)
    for n in range(1,M+1):v[n]=sum(Q(k)*a[k]*v[n-k] for k in range(1,n+1))/n
    return v
x=[Q(0)]*(M+1);x[1]=Q(1,2);ex=exp(x)
B=[Q(0)]*(M+1)
for n in range(2,M+1):B[n]=ex[n-2]/24
u=[Q(0)]*(M+1)
for _ in range(M+1):
    new=add(B,scale(add(add(exp(add(x,scale(u,2))),scale(ex,-1)),scale(u,-2)),Q(1,2)))
    u=new
for m in range(2,M+1):assert u[m]*factorial(2*m)==t[m]
def solve(A,b):
    a=[list(map(Q,row))+[Q(v)] for row,v in zip(A,b)];n=len(b)
    for j in range(n):
        p=next(k for k in range(j,n) if a[k][j]);a[j],a[p]=a[p],a[j]
        z=a[j][j];a[j]=[y/z for y in a[j]]
        for k in range(n):
            if k!=j:
                z=a[k][j];a[k]=[a[k][l]-z*a[j][l] for l in range(n+1)]
    return [row[-1] for row in a]
stars=[]
for t0 in [Q(1,10),Q(1,3),Q(1,2),Q(2,3)]:
    states=list(product([-1,1],repeat=4))
    prob=[]
    for s in states:
        w=Q(1,16)
        for i in range(1,4):w*=1+t0*s[0]*s[i]
        prob.append(w)
    assert sum(prob)==1
    def E(vals):return sum(p*v for p,v in zip(prob,vals))
    target=[sum(s) for s in states]
    def feat(S):return [Q(__import__("functools").reduce(lambda a,i:a*s[i],S,1)) for s in states]
    def energy(sets):
        f=[feat(S) for S in sets]
        A=[[E([a*b for a,b in zip(x,y)]) for y in f] for x in f]
        b=[E([a*b for a,b in zip(x,target)]) for x in f]
        coef=solve(A,b);return sum(c*v for c,v in zip(coef,b))
    p1a=energy([(1,),(2,),(3,)])
    p3a=energy([(1,),(2,),(3,),(1,2,3)])
    p1b=energy([(0,),(1,),(2,),(3,)])
    v=E([z*z for z in target])
    gain=p3a-p1a;loss=p1b-p1a
    expected=4*t0**6*(1-t0**2)/((1+3*t0**2)*(1+2*t0**2))
    assert gain==expected>0
    assert p1b==v
    assert loss==(1-t0**2)/(1+2*t0**2)
    assert gain<=loss
    stars.append({"tanh_J":str(t0),"D3_A":str(gain),"D3_B":0,
                  "linear_loss":str(loss),"target":"sum of all four spins",
                  "full_support_states":len(states),"passes":True})
b=Path(__file__).read_bytes()
result={"status":"pass","method":"Exact rational finite author calibration; not a critical simulation or proof substitute.",
        "script_sha256":hashlib.sha256(b).hexdigest(),"absolute_source_orders":rec,
        "egf_vs_even_partition_agreement":True,"strict_deletion_counterexamples":stars}
out.write_text(json.dumps(result,indent=2)+"\n")
print(json.dumps({"status":"pass","source_constant_orders":len(rec),"star_cases":len(stars),
                  "t_2_to_5":[t[m] for m in range(2,6)],"tanh_one_third":stars[1]},indent=2))

