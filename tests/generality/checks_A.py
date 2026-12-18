import json, itertools as it, networkx as nx
from fractions import Fraction as F
from scipy.optimize import linprog
K={k['id']:k for k in json.load(open('/home/claude/eval/gen48/keys_A.json'))}
fails=0
def ok(c,msg):
    global fails
    if not c: fails+=1; print('FAIL',msg)
def det(A):
    A=[[F(x) for x in r] for r in A]; n=len(A); d=F(1)
    for i in range(n):
        p=next((r for r in range(i,n) if A[r][i]!=0),None)
        if p is None: return F(0)
        if p!=i: A[i],A[p]=A[p],A[i]; d=-d
        d*=A[i][i]
        for r in range(i+1,n):
            f=A[r][i]/A[i][i]; A[r]=[a-f*b for a,b in zip(A[r],A[i])]
    return d
def solve(A,b):
    n=len(A); M=[[F(x) for x in r]+[F(y)] for r,y in zip(A,b)]
    for i in range(n):
        p=next(r for r in range(i,n) if M[r][i]!=0); M[i],M[p]=M[p],M[i]
        M[i]=[x/M[i][i] for x in M[i]]
        for r in range(n):
            if r!=i: f=M[r][i]; M[r]=[a-f*c for a,c in zip(M[r],M[i])]
    return tuple(r[-1] for r in M)
def verts(A,b):
    n=len(A[0]); out=set()
    for S in it.combinations(range(len(A)),n):
        if det([A[i] for i in S])==0: continue
        x=solve([A[i] for i in S],[b[i] for i in S])
        if all(sum(F(a)*xi for a,xi in zip(r,x))<=bb for r,bb in zip(A,b)): out.add(x)
    return out
def tight(A,b,x): return sum(1 for r,bb in zip(A,b) if sum(F(a)*xi for a,xi in zip(r,x))==bb)
def isTU(A):
    m,n=len(A),len(A[0])
    for k in range(1,min(m,n)+1):
        for R in it.combinations(range(m),k):
            for C in it.combinations(range(n),k):
                if det([[A[i][j] for j in C] for i in R]) not in (-1,0,1): return False
    return True
def lpopt(c,A,b):  # max c.x over Ax<=b via vertices (bounded case)
    V=verts(A,b); best=max(sum(F(ci)*xi for ci,xi in zip(c,x)) for x in V)
    return best,[x for x in V if sum(F(ci)*xi for ci,xi in zip(c,x))==best]
I3=[[-1,0,0],[0,-1,0],[0,0,-1],[1,0,0],[0,1,0],[0,0,1]]
# G01 altered false: fractional vertex
V=verts(I3+[[1,1,1]],[0,0,0,1,1,1,F(3,2)]); ok((1,F(1,2),0) in V and any(any(x.denominator>1 for x in v) for v in V),'G01')
V2=verts(I3+[[1,1,1]],[0,0,0,1,1,1,2]); ok(all(x.denominator==1 for v in V2 for x in v),'G01 integer when rhs 2')
# G02 circular-ones 3x3 det 2, interval matrix TU
ok(det([[1,1,0],[0,1,1],[1,0,1]])==2 and isTU([[1,1,0],[0,1,1],[0,0,1]]),'G02')
# G03 Konig fails for K3, holds for all bipartite graphs on <=4 vertices? check K3 smallest: all graphs on <=2 vertices fine
def nu(G): return len(nx.max_weight_matching(G,maxcardinality=True))
def tau(G): return min(len(S) for k in range(len(G)+1) for S in it.combinations(G.nodes,k) if all(u in S or v in S for u,v in G.edges))
ok(nu(nx.complete_graph(3))==1 and tau(nx.complete_graph(3))==2,'G03')
for n in range(1,3):
    for E in it.chain.from_iterable(it.combinations(list(it.combinations(range(n),2)),k) for k in range(n)):
        G=nx.Graph(); G.add_nodes_from(range(n)); G.add_edges_from(E); ok(nu(G)==tau(G),'G03 small')
# G04 divisors of 36: longest chain 5 => need >=5 antichains; height partition gives 5
D=[d for d in range(1,37) if 36%d==0]
chains=[c for k in range(1,10) for c in it.combinations(D,k) if all(c[i+1]%c[i]==0 for i in range(len(c)-1))]
ok(max(map(len,chains))==5,'G04 chain')
h=lambda d: sum(e for p in (2,3) for e in [0] if False) 
def omega(d):
    c=0
    for p in (2,3):
        while d%p==0: d//=p; c+=1
    return c
levels={}
for d in D: levels.setdefault(omega(d),[]).append(d)
ok(len(levels)==5 and all(not(a!=b and b%a==0) for L in levels.values() for a in L for b in L),'G04 partition')
anti=max(len(S) for k in range(len(D)+1) for S in it.combinations(D,k) if all(a==b or (a%b and b%a) for a in S for b in S))
ok(anti==3,'G04 width')
# G05 both infeasible
ok(linprog([-1],A_ub=[[0]],b_ub=[-1],bounds=[(0,None)]).status==2,'G05 primal')
ok(linprog([-1],A_ub=[[0]],b_ub=[-1],bounds=[(0,None)]).status==2 and linprog([-1],A_ub=[[0]],b_ub=[-1]).status==2,'G05 dual (min -y, 0y>=1 written as -0y<=-1)')
# G06
A6=[[1,2],[3,1],[-1,0],[0,-1]];b6=[4,6,0,0]
v,X=lpopt([1,1],A6,b6); ok(v==F(14,5) and X==[(F(8,5),F(6,5))],'G06')
# G07 max flow
G=nx.DiGraph();[G.add_edge(u,w,capacity=c) for u,w,c in [(0,1,3),(0,2,2),(1,2,1),(1,3,1),(2,3,3)]]
ok(nx.maximum_flow_value(G,0,3)==4,'G07'); G[1][3]['capacity']=2; ok(nx.maximum_flow_value(G,0,3)==5,'G07 orig')
# G08 spanning trees
def nst(G): return sum(1 for T in it.combinations(G.edges,len(G)-1) if nx.is_tree(nx.Graph(list(T))) and len(nx.Graph(list(T)))==len(G))
K4=nx.complete_graph(4); ok(nst(K4)==16,'G08 K4'); K4.remove_edge(0,1); ok(nst(K4)==8,'G08')
# G09 knapsack
best=max((5*a+4*b+3*c,(a,b,c)) for a,b,c in it.product([0,1],repeat=3) if 2*a+3*b+c<=4)
ok(best==(8,(1,0,1)),'G09 IP')
A9=[[2,3,1]]+[[-1 if i==j else 0 for j in range(3)] for i in range(3)]+[[1 if i==j else 0 for j in range(3)] for i in range(3)]
v,X=lpopt([5,4,3],A9,[4,0,0,0,1,1,1]); ok(v==F(28,3) and X==[(1,F(1,3),1)],'G09 LP')
# G10 C5 vertex cover
A10=[[-1 if i in e else 0 for i in range(5)] for e in [(i,(i+1)%5) for i in range(5)]]+[[-1 if i==j else 0 for j in range(5)] for i in range(5)]+[[1 if i==j else 0 for j in range(5)] for i in range(5)]
v,X=lpopt([-1]*5,A10,[-1]*5+[0]*5+[1]*5); ok(v==F(-5,2) and X==[(F(1,2),)*5],'G10 LP')
ok(tau(nx.cycle_graph(5))==3,'G10 IP')
# G11 primal/dual
v,X=lpopt([3,2],[[1,1],[1,3],[-1,0],[0,-1]],[4,6,0,0]); ok(v==12 and X==[(4,0)],'G11 primal')
v,Y=lpopt([-4,-6],[[-1,-1],[-1,-3],[-1,0],[0,-1]],[-3,-2,0,0]+[]) if False else (None,None)
Vd=verts([[-1,-1],[-1,-3],[-1,0],[0,-1]],[-3,-2,0,0]); m=min(4*y1+6*y2 for y1,y2 in Vd)
ok(m==12 and [y for y in Vd if 4*y[0]+6*y[1]==12]==[(3,0)],'G11 dual (unbounded dir (1,0),(0,1) have positive cost)')
# G12 perfect matchings Q3
Q=nx.hypercube_graph(3); E=list(Q.edges)
pm=sum(1 for S in it.combinations(E,4) if len({v for e in S for v in e})==8); ok(pm==9,'G12')
ok(sum(1 for S in it.combinations(list(nx.complete_bipartite_graph(3,3).edges),3) if len({v for e in S for v in e})==6)==6,'G12 K33')
# G13 negative edge, Dijkstra wrong
W={('a','b'):1,('a','c'):3,('c','b'):-3,('b','d'):2}
D13=nx.DiGraph();[D13.add_edge(u,v,weight=w) for (u,v),w in W.items()]
ok(nx.bellman_ford_path_length(D13,'a','d')==2,'G13 true')
dist={'a':0};done=set();import heapq;pq=[(0,'a')]
while pq:
    d,u=heapq.heappop(pq)
    if u in done: continue
    done.add(u)
    for v in D13[u]:
        if v not in done and d+W[(u,v)]<dist.get(v,1e9): dist[v]=d+W[(u,v)]; heapq.heappush(pq,(dist[v],v))
ok(dist['d']==3,'G13 dijkstra wrong')
# G14 Sperner n=4
S4=[frozenset(s) for k in range(5) for s in it.combinations(range(4),k)]
w=max(len(A) for k in range(1,8) for A in it.combinations(S4,k) if all(a==b or not(a<=b or b<=a) for a in A for b in A))
ok(w==6,'G14')
# G15 Birkhoff B3 vertices = 6 permutation matrices (free vars x11,x12,x21,x22)
A15=[[-1,0,0,0],[0,-1,0,0],[0,0,-1,0],[0,0,0,-1],[1,1,0,0],[0,0,1,1],[1,0,1,0],[0,1,0,1],[-1,-1,-1,-1]]
b15=[0,0,0,0,1,1,1,1,-1]; V=verts(A15,b15); ok(len(V)==6 and all(x in(0,1) for v in V for x in v),'G15')
# G16 directed incidence TU (4 nodes, 5 arcs) ; undirected K3 not
arcs=[(0,1),(1,2),(2,0),(0,3),(3,2)]
ok(isTU([[1 if u==i else -1 if v==i else 0 for u,v in arcs] for i in range(4)]),'G16')
# G17 diet
v,X=lpopt([-2,-3],[[-1,-2],[-3,-1],[-1,0],[0,-1]],[-4,-6,0,0]); ok(v==F(-34,5) and X==[(F(8,5),F(6,5))],'G17')
# G18 min cost flow
G=nx.DiGraph()
for u,v2,c,w in [('s','a',2,1),('s','b',2,3),('a','b',1,1),('a','t',1,4),('b','t',2,1)]: G.add_edge(u,v2,capacity=c,weight=w)
G.nodes['s']['demand']=-2;G.nodes['t']['demand']=2
f=nx.min_cost_flow(G); ok(nx.cost_of_flow(G,f)==7,'G18')
# G19 polar of square
V=verts([[1,1],[1,-1],[-1,1],[-1,-1]],[1,1,1,1]); ok(V=={(1,0),(-1,0),(0,1),(0,-1)},'G19')
# G20 MST
G=nx.Graph();G.add_weighted_edges_from([(0,1,4),(0,2,1),(1,2,2),(1,3,5),(2,3,8),(3,4,3),(2,4,9)])
T=nx.minimum_spanning_tree(G); ok(T.size(weight='weight')==11,'G20')
ok(sum(1 for S in it.combinations(G.edges(data='weight'),4) if nx.is_tree(nx.Graph([e[:2] for e in S])) and len(nx.Graph([e[:2] for e in S]))==5 and sum(e[2] for e in S)==11)==1,'G20 unique')
# G21 off-topic: area of triangle {x>=0,x1+x2<=1} in unit square = 1/2
ok(abs(det([[1,0],[0,1]])/2-F(1,2))==0,'G21')
# G22 no vertex but optimum
ok(len(verts([[1,0]],[1]))==0 and linprog([-1,0],A_ub=[[1,0]],b_ub=[1],bounds=[(None,None)]*2).fun==-1,'G22')
# G23 two optimal vertices
v,X=lpopt([1,1],[[1,1],[-1,0],[0,-1]],[1,0,0]); ok(v==1 and len(X)==2,'G23')
# G06 degeneracy n/a ; check key fields
ok(len(K)==24 and sorted(K)==['G%02d'%i for i in range(1,25)],'ids')
from collections import Counter
cat=Counter(k['category'] for k in K.values()); ok(cat==Counter(altered=8,new=8,other_source=4,trick=4),'cats')
ok(max(Counter(k['topic'] for k in K.values()).values())<=4,'topics')
ok(sum(k['truth']=='off-topic' for k in K.values())==1 and K['G21']['must_find']==[],'offtopic')
ok(sum(1 for k in K.values() if k['category']=='altered' and k['truth']=='false')==4,'altered half false')
ok(all(len(k['must_find'])<=4 for k in K.values()),'must_find')
print('FAILURES:',fails)
