from sympy.combinatorics import Permutation, PermutationGroup

def P(cycles, size):
    # cycles: list of tuples, 1-indexed
    c0 = [[x-1 for x in cyc] for cyc in cycles]
    return Permutation(c0, size=size)

windows = {
 'A10-9t1': dict(n=10, deg=13,
    s1=[(1,2),(3,5),(4,10),(6,9)],
    s2=[(2,9,5),(3,4,10),(6,8,7)],
    S1=[(1,2,3,4,5,6,7,8,9),(11,12)],
    S2=[(1,5,10,3,9,7,8,6,2),(12,13)]),
 'A11-9t2': dict(n=11, deg=14,
    s1=[(2,11),(3,8),(4,5),(6,7),(9,10)],
    s2=[(1,9,11),(2,10,8),(3,7,5)],
    S1=[(1,2,3,4,5,6,7,8,9),(10,11),(12,13)],
    S2=[(1,11,8,5,4,7,6,3,10),(2,9),(13,14)]),
 'A12-9t3': dict(n=12, deg=15,
    s1=[(3,9),(4,11),(5,7),(6,12),(8,10)],
    s2=[(1,9,2),(3,8,11),(4,10,7),(5,6,12)],
    S1=[(1,2,3,4,5,6,7,8,9),(10,11),(13,14)],
    S2=[(1,2,9,11,7,12,5,10,3),(4,8),(14,15)]),
 'A13-9t4': dict(n=13, deg=16,
    s1=[(2,10),(3,8),(4,12),(5,6),(7,13),(9,11)],
    s2=[(1,9,10),(2,11,8),(3,7,12),(4,13,6)],
    S1=[(1,2,3,4,5,6,7,8,9),(10,11),(12,13),(14,15)],
    S2=[(1,10,8,12,6,5,13,3,11),(2,9),(4,7),(15,16)]),
}

for wid, w in windows.items():
    deg = w['deg']
    s1 = P(w['S1'], deg); s2 = P(w['S2'], deg)
    x = s1*s1; y = s2*s2
    Bq = PermutationGroup([s1,s2])
    PN = PermutationGroup([x,y])
    print(wid, 'deg', deg, '|Bq|=', Bq.order(), '|PN|=', PN.order(), 'PN moved pts', len(PN.orbits()), [len(o) for o in PN.orbits()])
    print('  x order', x.order(), 'y order', y.order())
    Dlt = s1*s2*s1
    dlt = s2*s1
    c = Dlt*Dlt
    print('  Dlt order', Dlt.order(), 'dlt order', dlt.order(), 'c order', c.order())
