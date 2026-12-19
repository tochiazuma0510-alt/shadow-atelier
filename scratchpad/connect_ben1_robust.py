#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CONNECT ben1 -- robustness probe for [G-C2].

Re-measures m(gamma_0) and m(gamma_1) under deliberately varied numerics and paths:
  * three different labelling points t_start (10^-12, 10^-18, 10^-24),
  * a stricter no-swap margin,
  * a NON-CIRCULAR gamma_1 (a square contour around 1 instead of a circle),
and checks the group-theoretic fingerprint of the measured triple.
A convention or tracking artefact would not survive all of these.
"""
import json, os, sys, cmath, itertools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import connect_ben1_conv as CV
import connect_ben1_conn as CC          # reuses the tracker (same code path)

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = []
def say(*a):
    ln = " ".join(str(x) for x in a)
    OUT.append(ln)
    print(ln)


from mpmath import mpf
tstar = float(CV.__dict__.get("_", 0)) if False else 0.2
PI = 3.141592653589793
PI2 = 2 * PI

say("== [G-C2] robustness probe ==")
say("target: m(gamma_0) = SH = %s , m(gamma_1) = Y_geom = %s"
    % (CV.zero2one(CV.SH), CV.zero2one(CV.Y_GEOM)))
say("")

rows = []
for expo in (12, 18, 24):
    ts = mpf(10) ** (-expo)
    pts0, ss, margins = CC.seed_labels(ts)
    log = []
    base = CC.track(pts0, CC.geo(complex(ts), tstar), "transport", log, h0=1.0 / 4096)
    g0 = CC.concat([CC.seg(tstar, 0.05), CC.circ(0.0, 0.05, 0.0, PI2), CC.seg(0.05, tstar)])
    g1 = CC.concat([CC.seg(tstar, 0.9), CC.circ(1.0, 0.1, PI, 3 * PI), CC.seg(0.9, tstar)])
    m0, _ = CC.match(CC.track(base, g0, "g0", log), base, "g0")
    m1, _ = CC.match(CC.track(base, g1, "g1", log), base, "g1")
    rows.append((expo, m0, m1))
    say("  t_start = 1e-%-3d  margin ratio %-12s  m(g0) = %s  m(g1) = %s  [%s]"
        % (expo, CV.zero2one(m0) and min("%.3g" % (m[1] / m[0]) for m in margins),
           CV.zero2one(m0), CV.zero2one(m1),
           "OK" if (m0 == CV.SH and m1 == CV.Y_GEOM) else "MISMATCH"))
stable_tstart = all(m0 == CV.SH and m1 == CV.Y_GEOM for _, m0, m1 in rows)

say("")
say("-- stricter no-swap margin (4 -> 10) --")
CC_OLD = None
base = CC.track(CC.seed_labels(mpf(10) ** -18)[0], CC.geo(1e-18, tstar), "transport", [],
                h0=1.0 / 4096)
src = open(os.path.join(HERE, "connect_ben1_conn.py"), encoding="utf-8").read()
assert "SWAP_MARGIN = 4.0" in src
import re
ns = {"__file__": os.path.join(HERE, "connect_ben1_conn.py"), "__name__": "strict_variant"}
exec(compile(src.replace("SWAP_MARGIN = 4.0", "SWAP_MARGIN = 10.0")
             .split("# =====")[0], "strict", "exec"), ns)
log = []
g0 = ns["concat"]([ns["seg"](tstar, 0.05), ns["circ"](0.0, 0.05, 0.0, PI2),
                   ns["seg"](0.05, tstar)])
g1 = ns["concat"]([ns["seg"](tstar, 0.9), ns["circ"](1.0, 0.1, PI, 3 * PI),
                   ns["seg"](0.9, tstar)])
m0s, _ = ns["match"](ns["track"](base, g0, "g0", log), base, "g0")
m1s, _ = ns["match"](ns["track"](base, g1, "g1", log), base, "g1")
say("  m(g0) = %s  m(g1) = %s  [%s]" % (CV.zero2one(m0s), CV.zero2one(m1s),
    "OK" if (m0s == CV.SH and m1s == CV.Y_GEOM) else "MISMATCH"))
strict_ok = (m0s == CV.SH and m1s == CV.Y_GEOM)

say("")
say("-- non-circular gamma_1 : a SQUARE contour around 1 (corners 1+-0.25+-0.25i) --")
sq = [1 - 0.25 - 0.0j, 1 - 0.25 - 0.25j, 1 + 0.25 - 0.25j, 1 + 0.25 + 0.25j,
      1 - 0.25 + 0.25j, 1 - 0.25 - 0.0j]
legs = [CC.seg(tstar, sq[0])] + [CC.seg(sq[i], sq[i + 1]) for i in range(5)] + \
       [CC.seg(sq[0], tstar)]
g1sq = CC.concat(legs)
log = []
m1sq, q = CC.match(CC.track(base, g1sq, "g1 square", log), base, "g1 square")
say("  contour: t* -> 0.75 -> 0.75-0.25i -> 1.25-0.25i -> 1.25+0.25i -> 0.75+0.25i -> 0.75 -> t*")
say("  (counter-clockwise, and it does NOT enclose 0 or the chart-escape t = 2)")
say("  m(gamma_1, square) = %s  [%s]" % (CV.zero2one(m1sq),
    "OK" if m1sq == CV.Y_GEOM else "MISMATCH"))
square_ok = (m1sq == CV.Y_GEOM)

say("")
say("-- group-theoretic fingerprint of the MEASURED triple --")
m0, m1 = rows[1][1], rows[1][2]
grp = {CV.ID}
fr = [CV.ID]
while fr:
    nf = []
    for g in fr:
        for h in (m0, m1, CV.inv(m0), CV.inv(m1)):
            q2 = CV.gap(g, h)
            if q2 not in grp:
                grp.add(q2)
                nf.append(q2)
    fr = nf
minf = CV.inv(CV.gap(m1, m0))
say("  |<m(g0), m(g1)>| = %d   (PSL(2,8) has order 504)" % len(grp))
say("  cycle types: m(g0) %s  m(g1) %s  m(ginf) %s   (passport [9],[9],[9])"
    % (CV.cycle_type(m0), CV.cycle_type(m1), CV.cycle_type(minf)))
say("  transitive on 9 points : %s" % (len({CV.ID[0] ** 0} | {g[0] for g in grp}) == 9))
fp_ok = (len(grp) == 504 and CV.cycle_type(m0) == (9,) and CV.cycle_type(m1) == (9,)
         and CV.cycle_type(minf) == (9,))
say("  fingerprint OK : %s" % fp_ok)

allok = stable_tstart and strict_ok and square_ok and fp_ok
say("")
say("ROBUSTNESS VERDICT = %s" % ("PASS" if allok else "FAIL"))

res = {"verdict": "PASS" if allok else "FAIL",
       "t_start_variation": {"1e-%d" % e: {"m_gamma_0": CV.zero2one(a),
                                           "m_gamma_1": CV.zero2one(b)}
                             for e, a, b in rows},
       "stable_under_t_start": bool(stable_tstart),
       "strict_swap_margin_10": {"m_gamma_0": CV.zero2one(m0s),
                                 "m_gamma_1": CV.zero2one(m1s), "pass": bool(strict_ok)},
       "square_contour_gamma_1": {"m_gamma_1": CV.zero2one(m1sq), "pass": bool(square_ok)},
       "group_fingerprint": {"order": len(grp),
                             "cycle_types": [list(CV.cycle_type(x)) for x in (m0, m1, minf)],
                             "pass": bool(fp_ok)}}
with open(os.path.join(HERE, "connect_ben1_robust_out.json"), "w", encoding="utf-8") as fh:
    json.dump(res, fh, indent=1)
with open(os.path.join(HERE, "connect_ben1_robust_out.txt"), "w", encoding="utf-8") as fh:
    fh.write("\n".join(OUT) + "\n")
print("\nwrote connect_ben1_robust_out.txt / .json")
