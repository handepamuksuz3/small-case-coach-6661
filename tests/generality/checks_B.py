# Checks for keys_B.json (G25-G48). Run: python3 -I checks_B.py
from fractions import Fraction as Fr
from itertools import combinations, product, permutations
import json, os
from scipy.optimize import linprog
FAIL=[]
def ok(c,msg):
    if not c: FAIL.append(msg); print("FAIL",msg)
def det(M):
    M=[[Fr(x) for x in r] for r in M];n=len(M);d=Fr(1)
    for i in range(n):
        p=next((k for k in range(i,n) if M[k][i]!=0),None)
        if p is None: return Fr(0)
        if p!=i: M[i],M[p]=M[p],M[i]; d=-d
        d*=M[i][i]
        for k in range(i+1,n):
            f=M[k][i]/M[i][i]; M[k]=[a-f*b for a,b in zip(M[k],M[i])]
    return d
def solve(M,b):
    n=len(M);A=[[Fr(x) for x in r]+[Fr(y)] for r,y in zip(M,b)]
    for i in range(n):
        p=next((k for k in range(i,n) if A[k][i]!=0),None)
        if p is None: return None
        A[i],A[p]=A[p],A[i]
        for k in range(n):
            if k!=i:
                f=A[k][i]/A[i][i]; A[k]=[a-f*c for a,c in zip(A[k],A[i])]
    return tuple(A[i][n]/A[i][i] for i in range(n))
def vertices(A,b):
    n=len(A[0]);out={}
    for R in combinations(range(len(A)),n):
        x=solve([A[i] for i in R],[b[i] for i in R])
        if x is None: continue
        if all(sum(Fr(a)*xi for a,xi in zip(A[i],x))<=b[i] for i in range(len(A))):
            out[x]=[i for i in range(len(A)) if sum(Fr(a)*xi for a,xi in zip(A[i],x))==b[i]]
    return out
def isTU(A):
    m,n=len(A),len(A[0])
    for k in range(1,min(m,n)+1):
        for R in combinations(range(m),k):
            for C in combinations(range(n),k):
                if det([[A[i][j] for j in C] for i in R]) not in (-1,0,1): return False
    return True
def inc(n,E): return [[1 if v in e else 0 for e in E] for v in range(n)]
def matching(n,E):
    best=0
    for k in range(len(E)+1):
        for S in combinations(E,k):
            vs=[v for e in S for v in e]
            if len(vs)==len(set(vs)): best=k
    return best
def cover(n,E):
    for k in range(n+1):
        for S in combinations(range(n),k):
            if all(u in S or v in S for u,v in E): return k
def graphs(n):
    al=list(combinations(range(n),2))
    for k in range(len(al)+1):
        for E in combinations(al,k): yield list(E)
def has_tri(n,E):
    s=set(E); return any((a,b) in s and (b,c) in s and (a,c) in s for a,b,c in combinations(range(n),3))
def bip(n,E):
    for col in product([0,1],repeat=n):
        if all(col[u]!=col[v] for u,v in E): return True
    return False
cyc=lambda n:[(i,i+1) for i in range(n-1)]+[(0,n-1)]

# G25: incidence of C5 not TU; bipartite graphs on <=4 vertices all TU; triangle-free non-bipartite smallest is C5
ok(not isTU(inc(5,cyc(5))),"G25 C5 not TU")
ok(det(inc(5,cyc(5)))in(2,-2),"G25 det C5 = +-2")
ok(all(isTU(inc(n,E)) for n in range(2,5) for E in graphs(n) if E and not has_tri(n,E)),"G25 n<=4 triangle-free all TU")
# G26: triangle-free graphs: matching=cover for n<=4, first failure C5 (2 vs 3)
ok(all(matching(n,E)==cover(n,E) for n in range(1,5) for E in graphs(n) if not has_tri(n,E)),"G26 n<=4")
ok(matching(5,cyc(5))==2 and cover(5,cyc(5))==3,"G26 C5")
# G27: divisors of 72 width 3
D=[d for d in range(1,73) if 72%d==0]
less=lambda a,b:a!=b and b%a==0
w=max(len(S) for k in range(1,6) for S in combinations(D,k) if all(not less(a,b) and not less(b,a) for a,b in combinations(S,2)))
ok(w==3 and len(D)==12,"G27 width 3")
chains=[[1,2,4,8,24,72],[3,6,12,36],[9,18]]
ok(sorted(sum(chains,[]))==D and all(less(c[i],c[i+1]) for c in chains for i in range(len(c)-1)),"G27 3 chains")
# G28: R^3 x>=0, x1+x2+x3<=1, x1+x2<=1 -> degenerate vertex
A=[[-1,0,0],[0,-1,0],[0,0,-1],[1,1,1],[1,1,0]];b=[0,0,0,1,1]
V=vertices(A,b);deg=[v for v,t in V.items() if len(t)>3]
ok(len(V)==4 and set(deg)=={(1,0,0),(0,1,0)},"G28 degenerate (1,0,0),(0,1,0)")
A2=[[-1,0],[0,-1],[1,1]];ok(all(len(t)==2 for t in vertices(A2,[0,0,1]).values()),"G28 2D simplex nondegenerate")
# G29
r=linprog([-1,-2,-3],A_ub=[[1,1,1],[1,0,2],[0,1,1]],b_ub=[4,5,3])
ok(abs(r.fun+9)<1e-9,"G29 opt 9")
y=[Fr(1,2),Fr(1,2),Fr(3,2)];AT=[[1,1,0],[1,0,1],[1,2,1]];c=[1,2,3]
ok(all(sum(a*yi for a,yi in zip(row,y))>=ci for row,ci in zip(AT,c)) and sum(yi*bi for yi,bi in zip(y,[4,5,3]))==9,"G29 dual cert")
x=(1,1,2);ok(x[0]+x[1]+x[2]<=4 and x[0]+2*x[2]<=5 and x[1]+x[2]<=3 and x[0]+2*x[1]+3*x[2]==9,"G29 primal")
# G30 Dijkstra fails with negative edge, no negative cycle
import heapq
def dijk(n,E,s=0):
    d=[float('inf')]*n;d[s]=0;done=set();h=[(0,s)]
    while h:
        du,u=heapq.heappop(h)
        if u in done: continue
        done.add(u)
        for a,b_,w in E:
            if a==u and b_ not in done and du+w<d[b_]: d[b_]=du+w;heapq.heappush(h,(d[b_],b_))
    return d
def bf(n,E,s=0):
    d=[float('inf')]*n;d[s]=0
    for _ in range(n):
        for a,b_,w in E:
            if d[a]+w<d[b_]: d[b_]=d[a]+w
    return d
E=[(0,1,2),(0,2,1),(1,2,-2)]
ok(dijk(3,E)==[0,2,1] and bf(3,E)==[0,2,0],"G30 3-vertex counterexample")
two=all(dijk(2,[(0,1,w)]+([(1,0,w2)] if w2 is not None else []))==bf(2,[(0,1,w)]+([(1,0,w2)] if w2 is not None else [])) for w in range(-3,4) for w2 in [None]+list(range(-3,4)) if w2 is None or w+w2>=0)
ok(two,"G30 no 2-vertex counterexample")
# G31 max flow 5 = min cut
cap={('s','a'):3,('s','b'):2,('a','b'):1,('a','t'):2,('b','t'):3}
cuts=[sum(v for (u,x),v in cap.items() if u in S and x not in S) for k in range(3) for S in [set(T)|{'s'} for T in combinations('ab',k)]]
ok(min(cuts)==5,"G31 min cut 5")
f={('s','a'):3,('s','b'):2,('a','b'):1,('a','t'):2,('b','t'):3}
ok(all(f[e]<=cap[e] for e in f) and f[('s','a')]==f[('a','b')]+f[('a','t')] and f[('s','b')]+f[('a','b')]==f[('b','t')],"G31 flow 5 feasible")
# G32 VC LP on triangle+isolated vertex: 3/2, IP 2
E=[(0,1),(1,2),(0,2)]
r=linprog([1]*4,A_ub=[[-1 if v in e else 0 for v in range(4)] for e in E],b_ub=[-1]*3,bounds=[(0,1)]*4)
ok(abs(r.fun-1.5)<1e-9 and cover(4,E)==2,"G32 LP 3/2 vs IP 2")
ok(all(abs(linprog([1]*n,A_ub=[[-1 if v in e else 0 for v in range(n)] for e in E2],b_ub=[-1]*len(E2),bounds=[(0,1)]*n).fun-cover(n,E2))<1e-9 for n in (1,2) for E2 in graphs(n) if E2),"G32 n<=2 integral")
# G33 vertices of cube cut by x1+x2+x3<=2 : 7
A=[[-1,0,0],[0,-1,0],[0,0,-1],[1,0,0],[0,1,0],[0,0,1],[1,1,1]];b=[0,0,0,1,1,1,2]
V=vertices(A,b);ok(len(V)==7 and all(sum(v)!=3 for v in V),"G33 7 vertices")
ok(sum(1 for v,t in V.items() if len(t)>3)==3,"G33 three degenerate vertices")
# G34 BFS count 4
A=[[1,1,1,1],[1,2,3,0]];b=[4,6];pts=set()
for B in combinations(range(4),2):
    xb=solve([[A[i][j] for j in B] for i in range(2)],b)
    if xb and all(t>=0 for t in xb):
        x=[0]*4
        for j,t in zip(B,xb): x[j]=t
        pts.add(tuple(x))
ok(len(pts)==4,"G34 4 BFS")
# G35 perfect matchings of Q3 = 9
Q=[(u,v) for u,v in combinations(range(8),2) if bin(u^v).count('1')==1]
pm=sum(1 for S in combinations(Q,4) if len({x for e in S for x in e})==8)
ok(pm==9,"G35 Q3 has 9 PMs")
# G36 knapsack IP 9 vs LP 32/3
best=max(5*a+4*b_+3*c for a,b_,c in product([0,1],repeat=3) if 2*a+3*b_+c<=5)
r=linprog([-5,-4,-3],A_ub=[[2,3,1]],b_ub=[5],bounds=[(0,1)]*3)
ok(best==9 and abs(-r.fun-Fr(32,3))<1e-9,"G36 9 vs 32/3")
# G37 Konig on bipartite graphs <=5 vertices
ok(all(matching(n,E)==cover(n,E) for n in range(1,6) for E in graphs(n) if bip(n,E)),"G37 Konig n<=5")
# G38 MST weight 5 unique, 16 spanning trees
W={(0,1):1,(0,2):4,(0,3):3,(1,2):2,(1,3):5,(2,3):2}
def tree(T):
    p=list(range(4))
    def f(x):
        while p[x]!=x:x=p[x]
        return x
    for u,v in T:
        a,c=f(u),f(v)
        if a==c: return False
        p[a]=c
    return True
ts=[T for T in combinations(W,3) if tree(T)];ws=sorted(sum(W[e] for e in T) for T in ts)
ok(len(ts)==16 and ws[0]==5 and ws[1]==6,"G38 MST 5 unique")
# G39 polar of triangle conv{(1,0),(0,1),(-1,-1)}
P=vertices([[1,0],[0,1],[-1,-1]],[1,1,1])
ok(set(P)=={(1,1),(1,-2),(-2,1)},"G39 polar vertices")
# G40 basis optimal for c1 in [1/3,1]
A=[[1,1],[1,3],[1,0],[-1,0],[0,-1]];b=[4,7,3,0,0];V=vertices(A,b)
ok((Fr(5,2),Fr(3,2)) in V,"G40 vertex")
def optset(c1): 
    vals={v:c1*v[0]+v[1] for v in V};m=max(vals.values());return {v for v in vals if vals[v]==m}
inr=[k for k in range(0,41) if (Fr(5,2),Fr(3,2)) in optset(Fr(k,20))]
ok(inr==list(range(7,21)) and (Fr(5,2),Fr(3,2)) in optset(Fr(1,3)) and (Fr(5,2),Fr(3,2)) not in optset(Fr(1,3)-Fr(1,1000)) and (Fr(5,2),Fr(3,2)) not in optset(Fr(1)+Fr(1,1000)),"G40 range [1/3,1]")
# G41 Farkas: Ax=b, x>=0 with A=[[1,2,-1],[2,1,1]], b=[-1,-1] infeasible; y=(-1,0)?? check
A=[[1,2,-1],[1,-1,2]];b=[3,-4]
r=linprog([0,0,0],A_eq=A,b_eq=b);ok(r.status==2,"G41 infeasible")
y=[1,1];ok(all(sum(y[i]*A[i][j] for i in range(2))>=0 for j in range(3)) and y[0]*b[0]+y[1]*b[1]<0,"G41 Farkas certificate y=(1,1)")
# G42 max weight matching on C5 + chord (0,2)
W={(0,1):4,(1,2):5,(2,3):4,(3,4):3,(0,4):2,(0,2):6}
bw=max(sum(W[e] for e in S) for k in range(3) for S in combinations(W,k) if len({x for e in S for x in e})==2*k)
ok(bw==9,"G42 max weight 9")
ok(sorted(sum(W[e] for e in S) for S in combinations(W,2) if len({x for e in S for x in e})==4)[-2:]==[8,9],"G42 unique optimum")
# G43 assignment
C=[[4,2,8],[4,3,7],[3,1,6]]
vals=sorted(sum(C[i][p[i]] for i in range(3)) for p in permutations(range(3)))
ok(vals[0]==12,"G43 min 12")
# G44 CG cut: {x in Z^2_+: 2x1+2x2<=3}: integer points (0,0),(1,0),(0,1); LP vertex (3/2,0)
pts=[(a,c) for a in range(3) for c in range(3) if 2*a+2*c<=3]
ok(set(pts)=={(0,0),(1,0),(0,1)},"G44 integer points")
ok(set(vertices([[2,2],[-1,0],[0,-1]],[3,0,0]))=={(0,0),(Fr(3,2),0),(0,Fr(3,2))},"G44 LP vertices")
# G45 off-topic: E[x1+2x2] uniform on triangle = centroid value 1 (exact via polynomial integration)
N=600;s=Fr(0);cnt=0
# exact: integral of x1 over triangle = 1/6, area 1/2 -> E[x1]=1/3
I1=Fr(1,6);area=Fr(1,2);ok((I1/area)*3==1,"G45 E=1 exact")
import random;random.seed(1);acc=0;m=0
while m<200000:
    u,v=random.random(),random.random()
    if u+v<=1: acc+=u+2*v;m+=1
ok(abs(acc/m-1)<0.01,"G45 Monte Carlo ~1")
# G46 simple s-t paths = 2, cycle exists so walks infinite
adj={'s':['a','b'],'a':['b'],'b':['a','t'],'t':[]}
def sp(u,seen):
    if u=='t': return 1
    return sum(sp(w,seen|{w}) for w in adj[u] if w not in seen)
ok(sp('s',{'s'})==2,"G46 two simple paths")
ok('b' in adj['a'] and 'a' in adj['b'],"G46 cycle a-b")
def walks(L):  # walks with exactly L edges
    cur={'s':1}
    for _ in range(L):
        nx={}
        for u,k in cur.items():
            for w in adj[u]: nx[w]=nx.get(w,0)+k
        cur=nx
    return cur.get('t',0)
ok(all(walks(L)>=1 for L in range(2,12)),"G46 walks of every length >=2")
# G47 Cayley via matrix tree for n<=7
def kirch(n): return det([[ (n-1 if i==j else -1) for j in range(1,n)] for i in range(1,n)]) if n>1 else 1
ok([kirch(n) for n in range(1,8)]==[n**(n-2) if n>1 else 1 for n in range(1,8)],"G47 Cayley n<=7")
ok([kirch(n) for n in range(1,5)]==[1,1,3,16],"G47 small values")
# G48 1-D LP max x s.t. 2x<=1, x>=0: opt 1/2, bounded, integer data
r=linprog([-1],A_ub=[[2]],b_ub=[1]);ok(abs(r.x[0]-0.5)<1e-9,"G48 opt x=1/2")
# keys file sanity
K=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"keys_B.json")))
ok([k["id"] for k in K]==["G%d"%i for i in range(25,49)],"ids")
from collections import Counter
cc=Counter(k["category"] for k in K);ok(cc==Counter(altered=8,new=8,other_source=4,trick=4),"categories")
ok(sum(1 for k in K if k["category"]=="altered" and k["truth"]=="false")==4,"half altered false")
ok(max(Counter(k["topic"] for k in K).values())<=4,"topic cap")
ok(all(len(k["must_find"])<=4 for k in K) and all(k["must_find"]==[] for k in K if k["truth"]=="off-topic"),"must_find")
ok(all(set(k)>={"id","category","topic","statement","truth","must_find","optional","smallest_revealing_case","insight","trap","verified"} for k in K),"fields")
print("FAILURES:",len(FAIL))
