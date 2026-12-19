"""koubou158_sat_f3lib_v1.py

F_3 (mod-3) one-hot CNF encoding library, for the SAT bounded-search leg
(namespace koubou158_sat_*, lane koubou159-sat-v1).

Design authority (2026-08-21 pivot, superseding the earlier 2-bit draft of
this file): `docs/notes/stochastic_witness_search_design_v1_ch2_sat.md`
sec 2.1-2.3 -- one-hot beats 2-bit because scalar multiplication (the
`c_{k,g} * (nabla r_k)` terms, coefficients always in F_3\\{0\\}) becomes a
FREE index relabeling instead of a real gate, and the design's cost
estimates (sec 2.2, 2.4) are computed against one-hot. Do not silently
revert to 2-bit; if a future design wants 2-bit again that is a new _v2
file with its own review.

Encoding convention (fixed by the design doc; do not change without a new
_v2 file):
    An F_3 value x in {0,1,2} is represented by THREE Boolean/CNF variables
    (v0, v1, v2) with the "one-hot" reading: v_k is true iff x == k.
        exactly-one constraint: 1 at-least-one clause (v0 v v1 v v2)
                                 + 3 at-most-one clauses (pairwise negation)
                                 = 4 clauses total (matches design doc sec 2.1
                                 table row "one-hot").
    Scalar multiplication z = c*x (c in {1,2}, i.e. F_3\\{0\\}) is FREE: since
    c^{-1} = c for both nonzero elements of F_3 (1*1=1, 2*2=4=1 mod 3),
        z^k == x^{(c*k) mod 3}
    is an index relabeling of the SAME three underlying CNF variables -- no
    new variables, no new clauses. This is implemented as a lightweight
    "scaled view" (F3Scaled) rather than allocating a fresh F3Var.
    Scalar multiplication by c=0 is NOT free (z is a hard constant 0); it
    allocates a genuine fresh F3Var and fixes it, matching the doc's
    implicit convention that the "coefficients in the sum" are always
    nonzero (a zero coefficient means the term is simply absent from the
    sum, per doc sec 2.2 -- the c=0 codepath here exists only for API
    completeness / defensive use, not because the target application needs
    it).

CNF variables are positive integers 1..nvars (DIMACS convention). Clauses
are lists of nonzero ints (negative = negated literal).

This module does NOT invoke any SAT solver -- see koubou158_sat_harness_v1.py
for that. It only builds CNF instances and offers a pure-Python reference
evaluator (`CNFBuilder.evaluate`) for self-test cross-checking, independent
of whatever solver ends up decoding a model.
"""

from __future__ import annotations

import itertools
import random
from dataclasses import dataclass, field
from typing import Dict, Iterable, List, Optional, Sequence, Tuple


F3 = int  # semantic alias; values are always taken mod 3


class F3Term:
    """Common interface for anything that behaves like an F_3-valued CNF
    term: real allocated one-hot variables (F3Var) and free scalar-multiply
    views (F3Scaled) both implement `lit(k)` -- the DIMACS variable id whose
    truth means "this term's value is k" (k in {0,1,2})."""

    def lit(self, k: int) -> int:
        raise NotImplementedError


@dataclass(frozen=True)
class F3Var(F3Term):
    """A genuinely allocated F_3 one-hot variable: 3 CNF vars v0,v1,v2."""
    bits: Tuple[int, int, int]
    name: str = ""

    def lit(self, k: int) -> int:
        return self.bits[k % 3]


@dataclass(frozen=True)
class F3Scaled(F3Term):
    """FREE view representing z = c*base (c in {1,2}), no new CNF vars."""
    c: int
    base: F3Term

    def lit(self, k: int) -> int:
        return self.base.lit((self.c * k) % 3)


class CNFBuilder:
    """Minimal CNF accumulator: allocates DIMACS variable ids, collects clauses."""

    def __init__(self) -> None:
        self._nvars = 0
        self.clauses: List[List[int]] = []
        self.comments: List[str] = []
        # Op log for forward evaluation (self-test support only; the solver
        # never reads this). Each entry: ("add", z: F3Var, x: F3Term, y: F3Term).
        # Leaf f3 vars (created via new_f3_var and never the z of an "add" op)
        # must be supplied a value by the caller of evaluate().
        self._ops: List[tuple] = []
        self.all_f3vars: List[F3Var] = []

    def new_bool_var(self) -> int:
        self._nvars += 1
        return self._nvars

    @property
    def nvars(self) -> int:
        return self._nvars

    def add_clause(self, lits: Sequence[int]) -> None:
        lits = [int(l) for l in lits]
        if any(l == 0 for l in lits):
            raise ValueError("CNF literal 0 is not allowed (0 is the DIMACS terminator)")
        self.clauses.append(lits)

    def comment(self, text: str) -> None:
        self.comments.append(text)

    # -- F3 variable allocation (one-hot) ---------------------------------

    def new_f3_var(self, name: str = "") -> F3Var:
        """Allocate a fresh one-hot F_3 variable: 3 bool vars + exactly-one (4 clauses)."""
        v0 = self.new_bool_var()
        v1 = self.new_bool_var()
        v2 = self.new_bool_var()
        self.add_clause([v0, v1, v2])       # at-least-one
        self.add_clause([-v0, -v1])         # at-most-one (pairwise)
        self.add_clause([-v0, -v2])
        self.add_clause([-v1, -v2])
        v = F3Var(bits=(v0, v1, v2), name=name)
        self.all_f3vars.append(v)
        return v

    def fix_f3_const(self, v: F3Term, const: F3) -> None:
        """Force v == const (const in {0,1,2}) via a single unit clause (the
        at-most-one domain clauses then force the other two indicators false
        by propagation, whether v is a real F3Var or a free F3Scaled view)."""
        self.add_clause([v.lit(const % 3)])

    # -- gates --------------------------------------------------------------

    def encode_add(self, x: F3Term, y: F3Term, name: str = "") -> F3Var:
        """Return z (fresh F3Var) constrained so that z == x + y (mod 3).

        One-hot forward-implication gate (design doc sec 2.1): for every one
        of the 9 (i,j) index pairs, a 3-literal clause pins z's (i+j mod 3)
        indicator whenever x's i-indicator and y's j-indicator are both true.
        Since x and y always have exactly one true indicator in any
        satisfying assignment (the exactly-one domain clauses), the matching
        clause always fires and z is pinned to the unique correct value; no
        reverse implication is needed. 9 clauses total (matches doc table).
        """
        z = self.new_f3_var(name=name)
        for i in range(3):
            for j in range(3):
                k = (i + j) % 3
                self.add_clause([-x.lit(i), -y.lit(j), z.lit(k)])
        self._ops.append(("add", z, x, y))
        return z

    def encode_scalar(self, c: F3, x: F3Term, name: str = "") -> F3Term:
        """Return z == c*x (mod 3). FREE (no new vars/clauses) for c in {1,2};
        allocates + fixes a fresh var for c == 0 (see module docstring)."""
        c = c % 3
        if c == 0:
            z = self.new_f3_var(name=name or "scalar0")
            self.fix_f3_const(z, 0)
            return z
        return F3Scaled(c=c, base=x)

    def encode_linear_eq_const(
        self, terms: Iterable[Tuple[F3, F3Term]], const: F3, name_prefix: str = "lc"
    ) -> None:
        """Add constraints forcing sum_i c_i * x_i == const (mod 3), via a
        sequential mod-3 accumulator (design doc sec 2.2): T terms cost
        3*(T-1) auxiliary CNF vars and 13*(T-1) clauses (9 gate + 4 domain per
        add step; scalar multiplies are free), plus 1 final unit clause.
        With zero terms, degenerates to asserting 0 == const.
        """
        terms = list(terms)
        const = const % 3
        if not terms:
            zero = self.new_f3_var(name=f"{name_prefix}_zero")
            self.fix_f3_const(zero, 0)
            self.fix_f3_const(zero, const)  # if const != 0 this is UNSAT, as intended
            return

        acc: Optional[F3Term] = None
        for idx, (c, x) in enumerate(terms):
            scaled = self.encode_scalar(c, x, name=f"{name_prefix}_s{idx}")
            if acc is None:
                acc = scaled
            else:
                acc = self.encode_add(acc, scaled, name=f"{name_prefix}_acc{idx}")
        self.fix_f3_const(acc, const)

    # -- cardinality (Boolean, not F3-specific; design doc sec 2.3 uses this
    # for the support bound sum_{k,g} z_{k,g} <= N via a Sinz sequential
    # counter) -----------------------------------------------------------

    def encode_at_most_k(self, xs: Sequence[int], k: int) -> None:
        """Sinz (2005) sequential-counter at-most-k encoding over boolean
        literals `xs` (positive DIMACS var ids for this purpose -- pass
        negated indicator vars in directly if you need at-most-k over
        negations). O(n*k) auxiliary vars and clauses, no combinatorial
        blowup like the naive binomial encoding.
        """
        n = len(xs)
        if k < 0:
            raise ValueError("k must be >= 0")
        if k >= n:
            return  # constraint is vacuous
        if k == 0:
            for x in xs:
                self.add_clause([-x])
            return
        # s[(i,j)] for i=1..n-1, j=1..k (1-indexed, matches Sinz's paper layout)
        s: Dict[Tuple[int, int], int] = {}
        for i in range(1, n):
            for j in range(1, k + 1):
                s[(i, j)] = self.new_bool_var()

        def S(i: int, j: int) -> int:
            return s[(i, j)]

        def X(i: int) -> int:
            return xs[i - 1]

        self.add_clause([-X(1), S(1, 1)])
        for j in range(2, k + 1):
            self.add_clause([-S(1, j)])
        for i in range(2, n):
            self.add_clause([-X(i), S(i, 1)])
            self.add_clause([-S(i - 1, 1), S(i, 1)])
            for j in range(2, k + 1):
                self.add_clause([-X(i), -S(i - 1, j - 1), S(i, j)])
                self.add_clause([-S(i - 1, j), S(i, j)])
            self.add_clause([-X(i), -S(i - 1, k)])
        self.add_clause([-X(n), -S(n - 1, k)])

    # -- forward evaluation (self-test only; solver never sees this) --------

    def evaluate(self, leaf_values: Dict[int, F3]) -> Dict[int, bool]:
        """Given F_3 values for every "leaf" f3 var (those never produced by
        encode_add -- i.e. the raw inputs, keyed by id(F3Var) via the F3Var
        object itself), replay the op log to compute values for every
        derived var, then return a full DIMACS-var -> bool assignment
        covering every f3 var this builder ever allocated. Raises KeyError
        if a leaf value is missing. Independent of the solver; used only to
        build a synthetic model for encoding-fidelity self-tests.
        """
        # keyed by the F3Var objects themselves (dataclass frozen -> hashable)
        values: Dict[F3Var, F3] = dict(leaf_values)
        for (_kind, z, x, y) in self._ops:
            xv = _term_value(x, values)
            yv = _term_value(y, values)
            values[z] = (xv + yv) % 3

        bool_assign: Dict[int, bool] = {}
        for v in self.all_f3vars:
            if v not in values:
                raise KeyError(f"no value for f3 var {v.name!r} (bits={v.bits}); "
                                f"supply it in leaf_values")
            val = values[v] % 3
            for k in range(3):
                bool_assign[v.bits[k]] = (k == val)
        return bool_assign

    # -- output ----------------------------------------------------------------

    def to_dimacs(self) -> str:
        lines = ["c koubou158_sat_f3lib_v1 generated CNF (one-hot F3 encoding)"]
        for c in self.comments:
            lines.append(f"c {c}")
        lines.append(f"p cnf {self._nvars} {len(self.clauses)}")
        for cl in self.clauses:
            lines.append(" ".join(str(l) for l in cl) + " 0")
        return "\n".join(lines) + "\n"

    def write_dimacs(self, path: str) -> None:
        with open(path, "w", newline="\n") as f:
            f.write(self.to_dimacs())


def _term_value(t: F3Term, values: Dict) -> F3:
    if isinstance(t, F3Var):
        return values[t] % 3
    if isinstance(t, F3Scaled):
        base_v = _term_value(t.base, values)
        return (t.c * base_v) % 3
    raise TypeError(f"unknown F3Term subtype: {type(t)}")


def decode_f3_var(v: F3Var, model_true_vars: set) -> F3:
    """Given a SAT model as a set of DIMACS vars assigned true, decode v's F3
    value from its one-hot triple. Raises ValueError if not exactly one of
    the three bits is true (malformed/non-model input -- fail closed, do not
    guess)."""
    true_bits = [k for k in range(3) if v.bits[k] in model_true_vars]
    if len(true_bits) != 1:
        raise ValueError(
            f"F3Var {v.name!r} bits={v.bits} not one-hot in model "
            f"(true_bits={true_bits}); the exactly-one clauses should make "
            f"this impossible for any real solver model"
        )
    return true_bits[0]


def model_vlines_from_bool_assignment(nvars: int, bool_assign: Dict[int, bool]) -> str:
    """Render a full boolean assignment (dict var->bool covering 1..nvars) as
    kissat-style 'v ...' DIMACS model lines, terminated by a 'v 0' line."""
    lits = []
    for var in range(1, nvars + 1):
        val = bool_assign.get(var)
        if val is None:
            raise KeyError(f"assignment missing var {var}")
        lits.append(var if val else -var)
    lits.append(0)
    # kissat wraps long v-lines; a single line is valid DIMACS too and is
    # what verify_generic_cnf_model.mjs expects (it just concatenates all
    # tokens across every "v " line, so one long line is fine).
    return "v " + " ".join(str(l) for l in lits) + "\n"


# ---------------------------------------------------------------------------
# Pure-Python reference (non-SAT) tools, used only for self-test cross-checks.
# These never touch the CNF/solver path; they are the "independent
# recomputation" side of the crosscheck discipline (CLAUDE.md: search/ vs
# crosscheck/ split -- this stays inside search/, it is a same-side sanity
# oracle, not the independent crosscheck/ implementation).
# ---------------------------------------------------------------------------


def random_f3_linear_system(
    n_vars: int, n_eqs: int, rng: random.Random
) -> Tuple[List[List[F3]], List[F3]]:
    """Return (A, b): an n_eqs x n_vars matrix over F_3 and RHS vector, random dense."""
    A = [[rng.randrange(3) for _ in range(n_vars)] for _ in range(n_eqs)]
    b = [rng.randrange(3) for _ in range(n_eqs)]
    return A, b


def brute_force_solutions(A: List[List[F3]], b: List[F3]) -> List[Tuple[F3, ...]]:
    """Exhaustive search over F_3^n_vars for solutions of A x = b (mod 3). Small n only."""
    n_vars = len(A[0]) if A else 0
    sols = []
    for assignment in itertools.product(range(3), repeat=n_vars):
        ok = True
        for row, rhs in zip(A, b):
            s = sum(c * x for c, x in zip(row, assignment)) % 3
            if s != rhs % 3:
                ok = False
                break
        if ok:
            sols.append(assignment)
    return sols


def build_linear_system_cnf(
    A: List[List[F3]], b: List[F3]
) -> Tuple[CNFBuilder, List[F3Var]]:
    """Encode 'A x = b (mod 3)' as a CNFBuilder instance. Returns (builder, x_vars)."""
    n_vars = len(A[0]) if A else 0
    builder = CNFBuilder()
    builder.comment(f"F3 linear system: {len(A)} eqs x {n_vars} vars (one-hot)")
    x_vars = [builder.new_f3_var(name=f"x{i}") for i in range(n_vars)]
    for row_idx, (row, rhs) in enumerate(zip(A, b)):
        terms = [(c, x_vars[i]) for i, c in enumerate(row) if c % 3 != 0]
        builder.encode_linear_eq_const(terms, rhs, name_prefix=f"eq{row_idx}")
    return builder, x_vars
