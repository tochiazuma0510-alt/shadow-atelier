#!/usr/bin/env python3
"""C5 nonabelian class-2 kernel gate for the frozen PSL2(8) heart."""

from __future__ import annotations

import argparse
import hashlib
import itertools
import json
from pathlib import Path
from typing import Any

import numpy as np

P = 3
PAIRS7 = list(itertools.combinations(range(7), 2))
PAIRS21 = list(itertools.combinations(range(21), 2))


def canon(x: object) -> bytes:
    return json.dumps(x, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode()


def sha(x: object) -> str:
    return hashlib.sha256(canon(x)).hexdigest()


def rref(a: np.ndarray) -> tuple[np.ndarray, list[int]]:
    w = np.asarray(a, dtype=np.int64).copy() % P; piv=[]; r=0
    for c in range(w.shape[1]):
        q=np.flatnonzero(w[r:,c])
        if not len(q): continue
        q=r+int(q[0]); w[[r,q]]=w[[q,r]]; w[r]=w[r]*pow(int(w[r,c]),-1,P)%P
        rows=np.flatnonzero(w[:,c]); rows=rows[rows!=r]
        if len(rows): w[rows]=(w[rows]-w[rows,c,None]*w[r])%P
        piv.append(c); r+=1
        if r==w.shape[0]: break
    return w,piv


def rank(a: np.ndarray) -> int:
    return len(rref(a)[1])


def nullspace(a: np.ndarray) -> np.ndarray:
    red,piv=rref(a); free=[c for c in range(red.shape[1]) if c not in piv]
    out=np.zeros((red.shape[1],len(free)),dtype=np.int64)
    for j,c in enumerate(free):
        out[c,j]=1
        for i,p in enumerate(piv): out[p,j]=(-red[i,c])%P
    return out


def wedge_matrix(g: np.ndarray, pairs: list[tuple[int,int]]) -> np.ndarray:
    out=np.zeros((len(pairs),len(pairs)),dtype=np.int64)
    for col,(i,j) in enumerate(pairs):
        for row,(p,q) in enumerate(pairs): out[row,col]=(g[p,i]*g[q,j]-g[q,i]*g[p,j])%P
    return out


def hom_system(generators: list[np.ndarray]) -> np.ndarray:
    cols=[]
    for out_index in range(7*21):
        beta=np.zeros((7,21),dtype=np.int64); beta.flat[out_index]=1
        pieces=[]
        for g in generators:
            pieces.append((beta@wedge_matrix(g,PAIRS7)-g@beta).reshape(-1))
        cols.append(np.concatenate(pieces))
    return np.column_stack(cols)%P


def hom_system_independent(generators: list[np.ndarray]) -> np.ndarray:
    # Different reconstruction: fill each coefficient equation directly in
    # (output, wedge-pair) coordinates rather than multiplying beta matrices.
    rows=[]
    for g in generators:
        W=wedge_matrix(g,PAIRS7)
        for k in range(7):
            for c in range(21):
                row=np.zeros(147,dtype=np.int64)
                for q in range(21): row[k*21+q]=(row[k*21+q]+W[q,c])%P
                for l in range(7): row[l*21+c]=(row[l*21+c]-g[k,l])%P
                rows.append(row)
    return np.asarray(rows,dtype=np.int64)%P


def bracket_matrix(beta: np.ndarray, component: int) -> np.ndarray:
    out=np.zeros((7,210),dtype=np.int64); lo=7*component
    for q,(i,j) in enumerate(PAIRS7): out[:,PAIRS21.index((lo+i,lo+j))]=beta[:,q]
    return out


def main() -> int:
    ap=argparse.ArgumentParser(); ap.add_argument("--freeze",type=Path,required=True); ap.add_argument("--output",type=Path,required=True)
    args=ap.parse_args(); freeze=json.loads(args.freeze.read_text(encoding="utf-8"))
    if freeze.get("status")!="FROZEN_BEFORE_LIFT_OUTCOME" or freeze["roof"]["row_count"]!=324: raise RuntimeError("C4 freeze gate")
    U=[np.asarray(freeze["modules"][3][key],dtype=np.int64)%P for key in ("rho_x","rho_y")]
    A=hom_system(U); B=hom_system_independent(U)
    if rank(np.vstack((A, B))) != rank(A): raise RuntimeError("Hom systems disagree")
    H=nullspace(A); hom_dim=H.shape[1]
    beta=H[:,0].reshape(21,7).T if hom_dim else np.zeros((7,21),dtype=np.int64)
    theta=np.asarray(freeze["marking"]["theta_28"],dtype=np.int64)%P
    tau=np.asarray(freeze["marking"]["tau_28"],dtype=np.int64)%P
    Vtheta=theta[:21,:21]; Vtau=tau[:21,:21]
    Ztheta=theta[21:28,21:28]; Ztau=tau[21:28,21:28]
    triples=[list(c) for c in itertools.product(range(P),repeat=3)]
    Bs=[bracket_matrix(beta,i) for i in range(3)]
    twist_results=[]; valid_nonzero=[]
    # A central marking may be multiplied by a scalar character.  Enumerate
    # both invertible F3 scalar choices independently; order constraints are
    # recorded rather than silently pruning the universe.
    for lambda_theta, lambda_tau in itertools.product((1,2), repeat=2):
        mark_rows=[]
        for M,Z,lam in ((Vtheta,Ztheta,lambda_theta),(Vtau,Ztau,lambda_tau)):
            W=wedge_matrix(M,PAIRS21)
            mark_rows.append(np.column_stack([(b@W-lam*Z@b).reshape(-1) for b in Bs])%P)
        mark_system=np.vstack(mark_rows)%P
        valid=[c for c in triples if not np.any(mark_system@np.asarray(c,dtype=np.int64)%P)]
        twist_results.append({"lambda_theta":lambda_theta,"lambda_tau":lambda_tau,
                              "theta_order_ok":lambda_theta**2%P==1,
                              "tau_order_ok":lambda_tau**3%P==1,
                              "equation_rank":rank(mark_system),"valid_scalar_triples":valid})
        valid_nonzero.extend([dict(lambda_theta=lambda_theta,lambda_tau=lambda_tau,scalar=c) for c in valid if any(c)])
    artifact={
        "schema":"campaign138-c5-class2-kernel/v1", "status":"NO_MARKED_EQUIVARIANT_BETA" if not valid_nonzero else "MARKED_BETA_REQUIRES_B3",
        "freeze_sha256":sha(freeze), "field":{"prime":3}, "U_dimension":7, "V_dimension":21, "H_dimension":28,
        "hom_lambda2U_to_U":{"equation_shape":list(A.shape),"rank":rank(A),"dimension":hom_dim,
                              "beta_sha256":sha(beta.tolist()),"nonzero":bool(np.any(beta))},
        "independent_system":{"equation_shape":list(B.shape),"rank":rank(B),"equal_row_space":bool(rank(np.vstack((A,B)))==rank(A))},
        "bracket":{"components":["chi_xy","chi_x","chi_y"],"different_components_zero":True,"jacobi":"automatic_center",
                   "scalar_universe_count":len(triples),"central_scalar_twists":twist_results,
                   "nonzero_marked_scalar_twists":valid_nonzero},
        "gauge_universe":{"scalar_triples":triples,"central_shear":"enumerated only after marked beta survives","status":"closed_at_mark_gate" if not valid_nonzero else "open"},
        "b3":{"status":"NOT_RUN_NO_MARKED_BETA" if not valid_nonzero else "PENDING","surj":"NOT_RUN","rank_obstruction":"NOT_RUN","outside_648":"NOT_RUN"},
    }
    args.output.parent.mkdir(parents=True,exist_ok=True); args.output.write_text(json.dumps(artifact,sort_keys=True)+"\n",encoding="utf-8")
    print(json.dumps({"schema":artifact["schema"],"status":artifact["status"],"hom_dimension":hom_dim,"mark_valid":len(valid_nonzero),"output_sha256":sha(artifact)},sort_keys=True)); return 0


if __name__=="__main__": raise SystemExit(main())
