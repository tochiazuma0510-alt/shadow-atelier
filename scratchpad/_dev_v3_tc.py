# Minimal from-scratch Todd-Coxeter coset enumeration (HLT-style, trivial subgroup)
# for a 2-generator presentation <x,y | relators>, generators encoded as signed
# ints 1=x,-1=x^-1,2=y,-2=y^-1. Builds the full multiplication table (regular
# permutation representation) for the quotient group.

GENS = [1, -1, 2, -2]
GEN_IDX = {1: 0, -1: 1, 2: 2, -2: 3}
INV_OF_IDX = [1, 3, 0, 2]  # inverse-generator index of index i, i.e. idx(-GENS[i]) -- computed below for clarity
# GENS[0]=1 -> inverse gen is -1 = GENS[1] -> INV_OF_IDX[0]=1
# GENS[1]=-1 -> inverse gen is 1 = GENS[0] -> INV_OF_IDX[1]=0
# GENS[2]=2 -> inverse gen is -2 = GENS[3] -> INV_OF_IDX[2]=3
# GENS[3]=-2 -> inverse gen is 2 = GENS[2] -> INV_OF_IDX[3]=2
INV_OF_IDX = [1, 0, 3, 2]


class ToddCoxeter:
    def __init__(self, relators, max_cosets=20000):
        self.relators = relators
        self.max_cosets = max_cosets
        self.table = [[None, None, None, None]]
        self.parent = [0]
        self.n_alive_hint = 1  # informational only

    def find(self, c):
        p = self.parent
        while p[c] != c:
            p[c] = p[p[c]]
            c = p[c]
        return c

    def new_coset(self):
        c = len(self.table)
        if c >= self.max_cosets:
            raise RuntimeError("ToddCoxeter: exceeded max_cosets=%d (did not close)" % self.max_cosets)
        self.table.append([None, None, None, None])
        self.parent.append(c)
        return c

    def define(self, c, gen_idx):
        c = self.find(c)
        if self.table[c][gen_idx] is not None:
            return self.table[c][gen_idx]
        c2 = self.new_coset()
        self.table[c][gen_idx] = c2
        self.table[c2][INV_OF_IDX[gen_idx]] = c
        return c2

    def set_link(self, a, gen_idx, b):
        # record table[a][gen_idx] = b and inverse, merging if conflict
        a = self.find(a)
        b = self.find(b)
        existing = self.table[a][gen_idx]
        if existing is None:
            self.table[a][gen_idx] = b
            inv_idx = INV_OF_IDX[gen_idx]
            existing_inv = self.table[b][inv_idx]
            if existing_inv is None:
                self.table[b][inv_idx] = a
            elif self.find(existing_inv) != a:
                self.merge(existing_inv, a)
        elif self.find(existing) != b:
            self.merge(existing, b)

    def merge(self, a, b):
        queue = [(a, b)]
        while queue:
            x, y = queue.pop()
            x, y = self.find(x), self.find(y)
            if x == y:
                continue
            lo, hi = (x, y) if x < y else (y, x)
            self.parent[hi] = lo
            row_hi = self.table[hi]
            row_lo = self.table[lo]
            for g in range(4):
                img_hi = row_hi[g]
                if img_hi is None:
                    continue
                img_hi_f = self.find(img_hi)
                img_lo = row_lo[g]
                if img_lo is None:
                    row_lo[g] = img_hi_f
                    inv_g = INV_OF_IDX[g]
                    ex = self.table[img_hi_f][inv_g]
                    if ex is None:
                        self.table[img_hi_f][inv_g] = lo
                    elif self.find(ex) != lo:
                        queue.append((self.find(ex), lo))
                else:
                    img_lo_f = self.find(img_lo)
                    if img_lo_f != img_hi_f:
                        queue.append((img_lo_f, img_hi_f))

    def scan_and_fill(self, c, relator):
        f = self.find(c)
        b = self.find(c)
        i = 0
        j = len(relator)
        # forward scan
        while i < j:
            g = relator[i]
            gi = GEN_IDX[g]
            nxt = self.table[f][gi]
            if nxt is None:
                break
            f = self.find(nxt)
            i += 1
        # backward scan
        while j > i:
            g = relator[j - 1]
            inv_gi = GEN_IDX[-g]
            nxt = self.table[b][inv_gi]
            if nxt is None:
                break
            b = self.find(nxt)
            j -= 1
        if i == j:
            if f != b:
                self.merge(f, b)
            return True
        if i == j - 1:
            g = relator[i]
            gi = GEN_IDX[g]
            self.set_link(f, gi, b)
            return True
        # stuck in the middle: push forward by defining a new coset
        g = relator[i]
        gi = GEN_IDX[g]
        newc = self.define(f, gi)
        # retry scan now that one more link exists (iterative caller will re-invoke)
        return False

    def run(self):
        relators = self.relators
        c = 0
        while c < len(self.table):
            cc = self.find(c)
            if cc == c:
                for r in relators:
                    # scan repeatedly until it closes or truly cannot progress without a fresh define
                    tries = 0
                    while True:
                        done = self.scan_and_fill(cc, r)
                        cc = self.find(c)
                        if done:
                            break
                        tries += 1
                        if tries > 4 * (len(r) + 2):
                            break
            c += 1
        # compaction: renumber live cosets 1..N (0-indexed internally then map to 1..N)
        live = [x for x in range(len(self.table)) if self.find(x) == x]
        remap = {old: i for i, old in enumerate(live)}
        order = len(live)
        newtable = [[None, None, None, None] for _ in range(order)]
        for old in live:
            row = self.table[old]
            for g in range(4):
                if row[g] is not None:
                    newtable[remap[old]][g] = remap[self.find(row[g])]
        self.order = order
        self.final_table = newtable
        return order


if __name__ == '__main__':
    # sanity test 1: S3 = <x,y | x^2, y^2, (xy)^3>
    tc = ToddCoxeter([[1, 1], [2, 2], [1, 2, 1, 2, 1, 2]])
    order = tc.run()
    print("S3 test: order =", order, "(expect 6)")
    assert order == 6

    # sanity test 2: dihedral of order 8 <x,y | x^2, y^2, (xy)^4>
    tc2 = ToddCoxeter([[1, 1], [2, 2], [1, 2, 1, 2, 1, 2, 1, 2]])
    order2 = tc2.run()
    print("D4 test: order =", order2, "(expect 8)")
    assert order2 == 8

    # sanity test 3: quaternion-ish via free group with a relator forcing order 12,
    # cyclic group Z/12 presented as <x,y | y, x^12>  (y trivial)
    tc3 = ToddCoxeter([[2], [1]*12])
    order3 = tc3.run()
    print("Z12 test: order =", order3, "(expect 12)")
    assert order3 == 12

    print("Todd-Coxeter smoke tests: ALL PASS")
