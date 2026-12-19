from _dev_v3_core import parse_word, invert_word, word_power

# Forward transition table: (state, letter) -> (new_state, token_word, k_delta)
# letter: 1 = sigma1, 2 = sigma2. token_word: list of signed x/y letters (1=x,-1=x^-1,2=y,-2=y^-1)
FORWARD = {
    (1, 1): (2, [], 0),
    (1, 2): (3, [], 0),
    (2, 1): (1, [1], 0),
    (2, 2): (4, [], 0),
    (3, 1): (5, [], 0),
    (3, 2): (1, [2], 0),
    (4, 1): (6, [], 0),
    (4, 2): (2, [-2, -1], 1),
    (5, 1): (3, [-1, -2], 1),
    (5, 2): (6, [], 0),
    (6, 1): (4, [2], 0),
    (6, 2): (5, [1], 0),
}

# Reverse lookup: for arrival_state s' and letter i, find origin_state such that
# FORWARD[(origin,i)] = (s', token, kd)
REVERSE = {}
for (origin, letter), (arrival, token, kd) in FORWARD.items():
    REVERSE[(arrival, letter)] = (origin, token, kd)


def concat_reduced(a, b):
    """Free-group concatenation with cancellation of adjacent inverse pairs."""
    result = list(a)
    for t in b:
        if result and result[-1] == -t:
            result.pop()
        else:
            result.append(t)
    return result


def pbcoords(word):
    """word: list of signed 1/2 (sigma1/sigma2). Returns (w_tokens, k), asserts final state==1."""
    state = 1
    w = []
    k = 0
    for letter in word:
        if letter > 0:
            new_state, token, kd = FORWARD[(state, letter)]
            w = concat_reduced(w, token)
            k += kd
            state = new_state
        else:
            i = -letter
            origin, token, kd = REVERSE[(state, i)]
            w = concat_reduced(w, invert_word(token))
            k += -kd
            state = origin
    assert state == 1, "PBcoords: word does not return to state 1 (not in PB3): %r ends at state %d" % (word, state)
    return w, k


def exp_sum(word):
    return sum(1 if t > 0 else -1 for t in word)


if __name__ == '__main__':
    fixtures = [
        ([1, 1], ([1], 0)),
        ([2, 2], ([2], 0)),
        ([1, 2, 1, 2, 1, 2], ([], 1)),
        ([1, 2, 2, -1], ([-2, -1], 1)),
        ([2, 1, 1, -2], ([-1, -2], 1)),
    ]
    for word, expect in fixtures:
        w, k = pbcoords(word)
        print(word, '->', w, k, 'expect', expect)
        assert (w, k) == expect, (word, w, k, expect)

    # exponent-sum identity: e_sigma = 2*(xy exp sum) + 6k
    for word, _ in fixtures:
        w, k = pbcoords(word)
        e_sigma = exp_sum(word)
        rhs = 2 * exp_sum(w) + 6 * k
        assert e_sigma == rhs, (word, e_sigma, rhs)

    print("PBcoords fixtures + exponent-sum identity: ALL PASS")
