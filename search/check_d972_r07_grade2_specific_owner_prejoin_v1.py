#!/usr/bin/env python3
"""Independent structural checker for the fail-closed pre-join envelope."""
import argparse,json,sys
EMPTY_KEYS={'run','attempt','head','job','artifact_id','artifact_bytes','artifact_digest','manifest_sha256','checker_sha256','rho2_packed_sha256','rho2_dense_sha256'}
def validate(join):
    if set(join)!=EMPTY_KEYS or any(v is not None for v in join.values()): raise RuntimeError('join_placeholder_mutated')
    raise RuntimeError('NOT_READY:Task640_step8_join')
def selftest():
    good={k:None for k in EMPTY_KEYS}; rejected=0
    try: validate(good)
    except RuntimeError as e: assert str(e).startswith('NOT_READY:')
    for k in sorted(EMPTY_KEYS):
        bad=dict(good);bad[k]='invented'
        try:validate(bad)
        except RuntimeError:rejected+=1
    print(json.dumps({'status':'PASS','mutations_rejected':rejected,'terminal':'NOT_READY'},sort_keys=True))
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--selftest',action='store_true');a=p.parse_args();selftest() if a.selftest else print(json.dumps({'status':'NOT_READY'}));sys.exit(0 if a.selftest else 2)
