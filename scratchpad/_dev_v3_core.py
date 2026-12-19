# Development/testing scratch for the independent survival_v3 crosscheck engine.
# (Not the final checker -- just used to validate each subsystem before assembly.)

import re

# ---------------------------------------------------------------------------
# GAP-style sigma-word string parser: "a","b", "^n" exponents, "*" concat,
# nested parens with their own exponent. Output: flat list of signed ints,
# 1 = sigma1(a), -1 = sigma1^-1, 2 = sigma2(b), -2 = sigma2^-1.
# ---------------------------------------------------------------------------

def tokenize(s):
    toks = []
    i = 0
    n = len(s)
    while i < n:
        c = s[i]
        if c in '()*':
            toks.append(c)
            i += 1
        elif c in 'ab':
            toks.append(c)
            i += 1
        elif c == '^':
            j = i + 1
            start = j
            if j < n and s[j] == '-':
                j += 1
            while j < n and s[j].isdigit():
                j += 1
            toks.append(('exp', int(s[start:j])))
            i = j
        else:
            raise ValueError("unexpected char %r in %r at %d" % (c, s, i))
    return toks


def parse_word(s):
    toks = tokenize(s)
    pos = [0]

    def peek():
        return toks[pos[0]] if pos[0] < len(toks) else None

    def parse_expr():
        result = []
        result.extend(parse_term())
        while peek() == '*':
            pos[0] += 1
            result.extend(parse_term())
        return result

    def parse_term():
        tk = peek()
        if tk == '(':
            pos[0] += 1
            inner = parse_expr()
            assert peek() == ')', "expected ) in %r" % s
            pos[0] += 1
            exp = 1
            if peek() is not None and isinstance(peek(), tuple) and peek()[0] == 'exp':
                exp = peek()[1]
                pos[0] += 1
            return word_power(inner, exp)
        elif tk in ('a', 'b'):
            pos[0] += 1
            base = 1 if tk == 'a' else 2
            exp = 1
            if peek() is not None and isinstance(peek(), tuple) and peek()[0] == 'exp':
                exp = peek()[1]
                pos[0] += 1
            return word_power([base], exp)
        else:
            raise ValueError("unexpected token %r in %r" % (tk, s))

    out = parse_expr()
    assert pos[0] == len(toks), "leftover tokens parsing %r" % s
    return out


def invert_word(w):
    return [-t for t in reversed(w)]


def word_power(w, n):
    if n == 0:
        return []
    if n < 0:
        return invert_word(w) * (-n)
    return list(w) * n


if __name__ == '__main__':
    tests = [
        ("(a^-3*b*a^-1)^2", None),
        ("a^-1*(b*a^2*b)^2*a^-1", None),
        ("a^-6", [-1]*6),
        ("(a^-1*b)^3*(b^2*a^-2)^2", None),
    ]
    for s, expect in tests:
        w = parse_word(s)
        print(s, '->', w)
        if expect is not None:
            assert w == expect, (w, expect)
    print("parser smoke tests OK")
