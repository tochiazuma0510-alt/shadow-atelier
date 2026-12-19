#!/usr/bin/env python3
"""Independent (non-GAP) verification of the n=25 ell=17 witness found via
GAP local search (scratchpad/local_search_a25.g). Pure Python, does not
import or trust any GAP output beyond the raw image arrays -- recomputes
u, u^-1, checks a's cycle type, checks b := a*u^-1 under the established
"apply a first, then u^-1" convention, checks b's cycle type and order,
and performs an UNBOUNDED (iterate-to-fixpoint, not depth-capped) BFS over
the diagonal action on ordered pairs to independently confirm 2-transitivity."""
N = 25

a_images = [21, 7, 23, 5, 4, 22, 2, 20, 17, 18, 15, 24, 13, 25, 11, 19, 9, 10, 16, 8, 1, 6, 3, 12, 14]
b_images_fixture = [20, 6, 22, 4, 3, 23, 1, 21, 16, 19, 14, 25, 12, 24, 10, 18, 8, 9, 15, 7, 17, 5, 2, 11, 13]

assert len(a_images) == N
assert sorted(a_images) == list(range(1, N + 1)), "a_images not a permutation"

# build u = (1..17)(18,19)(20,21)(22,23)(24,25), independently, not from GAP output
U = {}
for i in range(1, 17):
    U[i] = i + 1
U[17] = 1
for x, y in [(18, 19), (20, 21), (22, 23), (24, 25)]:
    U[x] = y
    U[y] = x
UINV = {v: k for k, v in U.items()}

def perm_from_images(images):
    return {i: images[i - 1] for i in range(1, N + 1)}

A = perm_from_images(a_images)

def cycle_type(p):
    seen = set()
    lens = []
    for i in range(1, N + 1):
        if i in seen:
            continue
        j, ln = i, 0
        while j not in seen:
            seen.add(j)
            j = p[j]
            ln += 1
        lens.append(ln)
    return sorted(lens)

def compose_apply_first_then_second(p, q):
    # returns r with r(i) = q(p(i))  (apply p first, then q)
    return {i: q[p[i]] for i in range(1, N + 1)}

def perm_pow(p, k):
    r = {i: i for i in range(1, N + 1)}
    for _ in range(k):
        r = compose_apply_first_then_second(r, p)
    return r

def is_identity(p):
    return all(p[i] == i for i in range(1, N + 1))

def fixed_points(p):
    return [i for i in range(1, N + 1) if p[i] == i]

checks = {}

# --- u / u^-1 sanity ---
checks["u_is_involution_composed_with_17cycle_order"] = None  # informational only
uu_pow17 = perm_pow(U, 17)
checks["u^17_is_identity_on_the_17cycle_part"] = all(uu_pow17[i] == i for i in range(1, 18))

# --- a checks ---
checks["a_cycle_type_is_2^12_1"] = cycle_type(A) == sorted([1] + [2] * 12)
A2 = compose_apply_first_then_second(A, A)
checks["a_squared_is_identity"] = is_identity(A2)
checks["a_num_fixed_points_is_1"] = len(fixed_points(A)) == 1

# --- b := a*u^-1 under "apply a first, then u^-1" convention ---
B = compose_apply_first_then_second(A, UINV)
b_images_recomputed = [B[i] for i in range(1, N + 1)]
checks["recomputed_b_matches_fixture"] = b_images_recomputed == b_images_fixture

checks["b_cycle_type_is_3^8_1"] = cycle_type(B) == sorted([1] + [3] * 8)
B3 = perm_pow(B, 3)
checks["b_cubed_is_identity"] = is_identity(B3)
checks["b_num_fixed_points_is_1"] = len(fixed_points(B)) == 1

# --- inverse of b (needed as a third generator for the Cayley/orbital graph) ---
BINV = {v: k for k, v in B.items()}

# --- unbounded (iterate-to-fixpoint) BFS on ordered pairs: 2-transitivity check ---
gens = [A, B, BINV]
start = (1, 2)
visited = {start}
frontier = [start]
depth_reached = 0
max_frontier_depth = {start: 0}
while frontier:
    depth_reached += 1
    nxt = []
    for (i, j) in frontier:
        for g in gens:
            gi, gj = g[i], g[j]
            if gi == gj:
                continue  # should not happen for genuine permutations, defensive only
            np_ = (gi, gj)
            if np_ not in visited:
                visited.add(np_)
                max_frontier_depth[np_] = depth_reached
                nxt.append(np_)
    frontier = nxt
    if not frontier:
        break

checks["pair_orbit_size"] = len(visited)
checks["pair_orbit_is_all_600_ordered_pairs (2-transitive)"] = len(visited) == N * (N - 1)
checks["true_bfs_diameter_from_(1,2)"] = max(max_frontier_depth.values()) if max_frontier_depth else None
checks["bfs_terminated_in_rounds"] = depth_reached - 1 if not frontier else depth_reached

import json
print(json.dumps(checks, indent=2, default=str))

all_bool_checks_ok = all(v for k, v in checks.items() if isinstance(v, bool))
print("ALL_BOOLEAN_CHECKS_PASS:", all_bool_checks_ok)
