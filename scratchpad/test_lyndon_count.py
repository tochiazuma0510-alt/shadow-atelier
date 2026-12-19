import itertools

def is_lyndon(w):
    n = len(w)
    for i in range(1, n):
        rot = w[i:] + w[:i]
        if rot <= w:
            return False
    return True

for k in (14, 32):
    cnt = 0
    for ones in itertools.combinations(range(k), 2):
        w = [0] * k
        for i in ones:
            w[i] = 1
        w = tuple(w)
        if is_lyndon(w):
            cnt += 1
    print(f"k={k}: lyndon depth2 count={cnt}, expected (k-2)/2={(k-2)//2}")
