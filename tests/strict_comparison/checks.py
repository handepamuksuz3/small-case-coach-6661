import itertools, json
from fractions import Fraction as F
import numpy as np
from scipy.optimize import linprog
fails = 0
def chk(name, got, exp):
    global fails
    ok = got == exp
    if not ok: fails += 1
    print(("ok  " if ok else "FAIL"), name, got, exp)

def solve(M,r):
    n=len(M); A=[[F(x) for x in row]+[F(r[i])] for i,row in enumerate(M)]
    for c in range(n):
        p=next((i for i in range(c,n) if A[i][c]!=0),None)
        if p is None: return None
        A[c],A[p]=A[p],A[c]
        A[c]=[x/A[c][c] for x in A[c]]
        for i in range(n):
            if i!=c and A[i][c]!=0:
                f=A[i][c]; A[i]=[a-f*b for a,b in zip(A[i],A[c])]
    return tuple(A[i][n] for i in range(n))
def verts(G,h,n):
    out=set()
    for S in itertools.combinations(range(len(G)),n):
        x=solve([G[i] for i in S],[h[i] for i in S])
        if x is None: continue
        if all(sum(F(G[i][j])*x[j] for j in range(n))<=F(h[i]) for i in range(len(G))): out.add(x)
    return out

# P01: {x in [0,1]^4, sum<=5/2}: number of vertices
n=4; G=[];h=[]
for i in range(n):
    e=[0]*n; e[i]=1; G.append(e); h.append(1)
    e=[0]*n; e[i]=-1; G.append(e); h.append(0)
G.append([1]*n); h.append(F(5,2))
V=verts(G,h,n)
chk("P01 #vertices", len(V), 23)
chk("P01 #fractional", sum(1 for v in V if any(c not in (0,1) for c in v)), 12)

# P02: K5 matching and vertex cover
def maxmatch(nv, E):
    best=0
    for k in range(len(E)+1):
        for S in itertools.combinations(E,k):
            vs=[v for e in S for v in e]
            if len(vs)==len(set(vs)): best=max(best,k)
    return best
def minvc(nv,E):
    for k in range(nv+1):
        for S in itertools.combinations(range(nv),k):
            if all(u in S or v in S for u,v in E): return k
K5=list(itertools.combinations(range(5),2))
chk("P02 K5 (matching,VC)", (maxmatch(5,K5), minvc(5,K5)), (2,4))

# P03: both infeasible
A=np.array([[1,-1],[-1,1]]); b=np.array([2,-3]); c=np.array([3,3])
p=linprog(-c,A_ub=A,b_ub=b,bounds=[(0,None)]*2)
d=linprog(b,A_ub=-A.T,b_ub=-c,bounds=[(0,None)]*2)
chk("P03 primal/dual status", (p.status,d.status), (2,2))

# P04: knapsack
vals=[7,5,4]; w=[3,4,2]; cap=6
ip=max(sum(v*x for v,x in zip(vals,xs)) for xs in itertools.product([0,1],repeat=3) if sum(a*x for a,x in zip(w,xs))<=cap)
lp=linprog([-v for v in vals],A_ub=[w],b_ub=[cap],bounds=[(0,1)]*3)
chk("P04 IP", ip, 11); chk("P04 LP", round(-lp.fun,6), 12.25)
# original item for reference
vals0=[5,4,3]; w0=[2,3,1]
chk("item G09 IP", max(sum(v*x for v,x in zip(vals0,xs)) for xs in itertools.product([0,1],repeat=3) if sum(a*x for a,x in zip(w0,xs))<=4), 8)

# P05: K4 VC and LP
K4=list(itertools.combinations(range(4),2))
lpk=linprog([1]*4,A_ub=[[-1 if i in e else 0 for i in range(4)] for e in K4],b_ub=[-1]*6,bounds=[(0,1)]*4)
chk("P05 K4 (VC,LP)", (minvc(4,K4), round(lpk.fun,6)), (3,2.0))

# P06: Dijkstra vs truth
import heapq
arcs={('s','x'):1,('s','y'):4,('y','x'):-4,('x','t'):2}
nodes='sxyt'
# Bellman-Ford
d={v:float('inf') for v in nodes}; d['s']=0
for _ in range(4):
    for (u,v),wt in arcs.items():
        if d[u]+wt<d[v]: d[v]=d[u]+wt
chk("P06 true dist", d['t'], 2)
dist={v:float('inf') for v in nodes}; dist['s']=0; done=set(); pq=[(0,'s')]
while pq:
    dd,u=heapq.heappop(pq)
    if u in done: continue
    done.add(u)
    for (a,v),wt in arcs.items():
        if a==u and v not in done and dd+wt<dist[v]:
            dist[v]=dd+wt; heapq.heappush(pq,(dist[v],v))
chk("P06 Dijkstra returns", dist['t'], 3)

# P07: polar of [-2,2]x[-1,1]x[-1,1]
Pv=[(a,b_,c_) for a in (-2,2) for b_ in (-1,1) for c_ in (-1,1)]
V7=verts([list(v) for v in Pv],[1]*8,3)
exp={(F(s,2),0,0) for s in (-1,1)}|{(0,F(s),0) for s in(-1,1)}|{(0,0,F(s)) for s in(-1,1)}
chk("P07 polar vertices", V7=={tuple(F(c) for c in v) for v in exp}, True)
chk("P07 count", len(V7), 6)

# P08: R^3, x1<=2, x2<=3 : rank 2 <3, no vertices, optimum 5
Ar=np.array([[1,0,0],[0,1,0]])
chk("P08 rank", int(np.linalg.matrix_rank(Ar)), 2)
r=linprog([-1,-1,0],A_ub=Ar,b_ub=[2,3],bounds=[(None,None)]*3)
chk("P08 opt", round(-r.fun,6), 5.0)
chk("P08 #vertices", len(verts([[1,0,0],[0,1,0]],[2,3],3)), 0)

# P09: Petersen
Pet=[(i,(i+1)%5) for i in range(5)]+[(i,i+5) for i in range(5)]+[(5+i,5+(i+2)%5) for i in range(5)]
Pet=[tuple(sorted(e)) for e in Pet]
tri=any(all(tuple(sorted(p)) in set(Pet) for p in itertools.combinations(t,2)) for t in itertools.combinations(range(10),3))
chk("P09 triangle-free", tri, False)
chk("P09 (matching,VC)", (maxmatch(10,Pet), minvc(10,Pet)), (5,6))

# P10: K5 LP and VC
lp5=linprog([1]*5,A_ub=[[-1 if i in e else 0 for i in range(5)] for e in K5],b_ub=[-1]*10,bounds=[(0,1)]*5)
chk("P10 K5 (LP,VC)", (round(lp5.fun,6), minvc(5,K5)), (2.5,4))

# P11: X={x in Z^2_+: 4x1+2x2<=5}; cut 2x1+x2<=2 gives integer hull
pts=[(a,b_) for a in range(4) for b_ in range(4) if 4*a+2*b_<=5]
chk("P11 pts", sorted(pts), [(0,0),(0,1),(0,2),(1,0)])
chk("P11 cut valid", all(2*a+b_<=2 for a,b_ in pts), True)
# hull vertices of {2x1+x2<=2,x>=0} are (0,0),(1,0),(0,2): all integer points of X
Vh=verts([[2,1],[-1,0],[0,-1]],[2,0,0],2)
chk("P11 hull verts", sorted(tuple(int(c) for c in v) for v in Vh), [(0,0),(0,2),(1,0)])
# LP vertex (5/4,0) cut off by cut: 2*5/4=2.5>2
chk("P11 cuts off LP pt", 2*F(5,4)>2, True)
# CG derivation: multiplier 1/2 -> 2x1+x2<=5/2 -> floor
chk("P11 floor", 5//2, 2)

# P12: simple s-t paths
arcs12=[('s','a'),('s','b'),('a','b'),('b','a'),('a','t'),('b','t')]
def dfs(u,seen):
    if u=='t': return 1
    return sum(dfs(v,seen|{v}) for x,v in arcs12 if x==u and v not in seen)
chk("P12 paths", dfs('s',{'s'}), 4)
print("FAILURES:", fails)
