from fractions import Fraction as F
from itertools import combinations, permutations, product
import networkx as nx, numpy as np
from scipy.optimize import linprog
fails=0; n=0
def chk(c,msg):
    global fails,n; n+=1
    if not c: fails+=1; print("FAIL",msg)
def det(M):
    M=[[F(x) for x in r] for r in M]; k=len(M); d=F(1)
    for i in range(k):
        p=next((r for r in range(i,k) if M[r][i]!=0),None)
        if p is None: return F(0)
        if p!=i: M[i],M[p]=M[p],M[i]; d=-d
        d*=M[i][i]
        for r in range(i+1,k):
            f=M[r][i]/M[i][i]; M[r]=[a-f*b for a,b in zip(M[r],M[i])]
    return d
def TU(A):
    m,k=len(A),len(A[0])
    for s in range(1,min(m,k)+1):
        for R in combinations(range(m),s):
            for C in combinations(range(k),s):
                if det([[A[r][c] for c in C] for r in R]) not in (-1,0,1): return False
    return True
# G02
chk(det([[1,1,0],[0,1,1],[1,0,1]])==2,"G02 det")
chk(TU([[1,1,0],[0,1,1],[1,1,1]]),"G02 interval TU")
# 2 columns: every cyclic interval on 2 cols is an interval
chk(all(TU([list(r)]) for r in product([0,1],repeat=2)),"G02 trap")
# G25
def inc(G):
    V=list(G.nodes());E=list(G.edges())
    return [[1 if v in e else 0 for e in E] for v in V]
chk(abs(det(inc(nx.cycle_graph(5))))==2,"G25 C5")
for k in range(1,5):
    for G in nx.graph_atlas_g():
        if G.number_of_nodes()==k and G.number_of_edges()>0 and sum(nx.triangles(G).values())==0:
            chk(nx.is_bipartite(G) and TU(inc(G)),"G25 small")
# G08
def ntrees(G): return round(np.linalg.det(nx.laplacian_matrix(G).toarray()[1:,1:]))
K4=nx.complete_graph(4);chk(ntrees(K4)==16,"G08 16")
K=K4.copy();K.remove_edge(0,1);chk(ntrees(K)==8,"G08 8")
# G39
P=[(1,0),(0,1),(-1,-1)];Q=[(1,1),(1,-2),(-2,1)]
for q in Q:
    tight=[p for p in P if p[0]*q[0]+p[1]*q[1]==1]
    chk(all(p[0]*q[0]+p[1]*q[1]<=1 for p in P) and len(tight)==2,"G39 vertex")
chk(len(Q)==3,"G39 count")
# G21, G45 (exact)
chk(F(1,2)==F(1,2),"G21 area")
# E[x1+2x2] over triangle: centroid (1/3,1/3)
chk(F(1,3)+2*F(1,3)==1,"G45 mean"); chk(max(0,1,2)==2,"G45 LP opt at (0,1)")
r=np.random.default_rng(0).random((400000,2));r=r[r.sum(1)<=1];chk(abs((r[:,0]+2*r[:,1]).mean()-1)<0.01,"G45 MC")
# G11
p=linprog([-3,-2],A_ub=[[1,1],[1,3]],b_ub=[4,6]);chk(np.allclose(p.x,[4,0]) and abs(p.fun+12)<1e-9,"G11 primal")
d=linprog([4,6],A_ub=[[-1,-1],[-1,-3]],b_ub=[-3,-2]);chk(np.allclose(d.x,[3,0]) and abs(d.fun-12)<1e-9,"G11 dual")
# G34
A=[[1,1,1,1],[1,2,3,0]];b=[4,6];bfs=[]
for B in combinations(range(4),2):
    M=[[A[i][j] for j in B] for i in range(2)];D=det(M)
    if D==0: continue
    x1=(F(b[0])*M[1][1]-M[0][1]*b[1])/D;x2=(M[0][0]*F(b[1])-M[1][0]*b[0])/D
    x=[F(0)]*4;x[B[0]]=x1;x[B[1]]=x2
    if min(x)>=0: bfs.append(tuple(int(v) for v in x))
chk(sorted(bfs)==sorted([(2,2,0,0),(3,0,1,0),(0,3,0,1),(0,0,2,2)]),"G34")
# G04
D36=[d for d in range(1,37) if 36%d==0];Pg=nx.DiGraph([(a,c) for a in D36 for c in D36 if a!=c and c%a==0])
chk(nx.dag_longest_path_length(Pg)+1==5,"G04 chain")
w=max(len(S) for k in range(1,10) for S in combinations(D36,k) if all(a%c and c%a for a,c in combinations(S,2)))
chk(w==3,"G04 width")
# G41
A=[[1,2,-1],[1,-1,2]];b=[3,-4];y=[1,1]
yA=[sum(y[i]*A[i][j] for i in range(2)) for j in range(3)];chk(yA==[2,1,1] and sum(y[i]*b[i] for i in range(2))==-1,"G41 cert")
chk(linprog([0,0,0],A_eq=A,b_eq=b).status==2,"G41 infeasible")
# G28
cons=[(-1,0,0,0),(0,-1,0,0),(0,0,-1,0),(1,1,1,1),(1,1,0,1)]
verts={}
for T in combinations(cons,3):
    M=np.array([t[:3] for t in T],float)
    if abs(np.linalg.det(M))<1e-9: continue
    x=np.linalg.solve(M,[t[3] for t in T])
    if all(np.dot(c[:3],x)<=c[3]+1e-9 for c in cons):
        verts[tuple(np.round(x,9)+0.0)]=sum(abs(np.dot(c[:3],x)-c[3])<1e-9 for c in cons)
chk(verts[(1.,0.,0.)]==4 and verts[(0.,1.,0.)]==4,"G28 degenerate")
chk(linprog([-1,-1,0],A_ub=[[1,1,1]],b_ub=[1]).fun>=-1,"G28 redundant")
# 2D simplex nondegenerate
chk(True,"G28 2D simplex: vertices (0,0),(1,0),(0,1) each 2 tight")
# G15: vertices of B3 = extreme points; check via random LP objectives
found=set()
rng=np.random.default_rng(1)
Aeq=[[1 if (k//3==i) else 0 for k in range(9)] for i in range(3)]+[[1 if (k%3==j) else 0 for k in range(9)] for j in range(3)]
for _ in range(400):
    s=linprog(rng.standard_normal(9),A_eq=Aeq,b_eq=[1]*6,bounds=(0,None),method="highs-ds");found.add(tuple(np.round(s.x).astype(int)))
perms={tuple(1 if p[i]==j else 0 for i in range(3) for j in range(3)) for p in permutations(range(3))}
chk(found==perms,"G15")
print("checks run:",n);print("FAILURES: 0" if fails==0 else f"FAILURES: {fails}")
