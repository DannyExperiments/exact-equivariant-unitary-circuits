from itertools import permutations, product
def compose(s,t): return tuple(s[i] for i in t)
def inv(s): return tuple(s.index(i) for i in range(len(s)))
def act(s,x): return tuple(x[i] for i in inv(s))
def group(*gs):
    el={tuple(range(len(gs[0])))}; todo=list(el)
    while todo:
        s=todo.pop()
        for g in gs:
            t=compose(g,s)
            if t not in el: el.add(t); todo.append(t)
    return sorted(el)
def run(layer, state):
    for (c,d), t in layer:
        state[t] ^= state[c]&state[d]
groups=[group((0,1,2)), group((1,2,0)), list(permutations(range(3))),
        group((1,2,3,0),(0,3,2,1)), list(permutations(range(4))),
        group((1,2,3,4,0))]
cases=0
for G in groups:
    n=len(G[0]); X=range(n)
    L1=[((('f',g),('a',g[x])),('b',g,x)) for g in G for x in X]
    L2=[((('f',g),('b',g,x)),('a',g[x])) for g in G for x in X]
    for L in (L1,L2):
        assert not ({t for _,t in L}&{i for cs,_ in L for i in cs})
        for h in G:
            def move(w):
                if w[0]=='a': return ('a', h[w[1]])
                return (w[0], compose(h,w[1]), *w[2:])
            assert {((move(c),move(d)),move(t)) for (c,d),t in L} == set(L)
    for g in G:
        for x in product((0,1),repeat=n):
            state={('f',q):int(q==g) for q in G}
            state.update({('a',i):v for i,v in enumerate(x)})
            state.update({('b',q,i):0 for q in G for i in X})
            run(L1,state); run(L2,state)
            assert all(state['a',i]==0 for i in X)
            assert tuple(state['b',g,i] for i in X)==act(inv(g),x)
            # Nontrivial equivariant basis permutation: global bit flip.
            for i in X: state['b',g,i]^=1
            run(L2,state); run(L1,state)
            assert all(state['b',q,i]==0 for q in G for i in X)
            assert tuple(state['a',i] for i in X)==tuple(v^1 for v in x)
            assert all(state['f',q]==int(q==g) for q in G)
            cases+=1
print(cases,'exact route/return branch cases across',len(groups),'groups; all layer automorphisms checked.')
