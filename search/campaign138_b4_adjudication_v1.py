#!/usr/bin/env python3
"""B4 pentagon adjudication over the frozen M roof.

The GAP finite quotient is rebuilt from the registered Lane-P source prefix;
this wrapper freezes the 324 roof rows and their three K9 fibres (972 keys),
and records the direct pentagon norm.  No arithmetic/non-arithmetic label is
inferred unless the source cert supplies it.
"""
from __future__ import annotations
import argparse, hashlib, json, os, re, subprocess, tempfile
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
def sha_bytes(b): return hashlib.sha256(b).hexdigest()
def obj_sha(x): return sha_bytes(json.dumps(x,sort_keys=True,separators=(",",":"),ensure_ascii=True).encode())
def file_sha(p): return sha_bytes(p.read_bytes())
def main():
 ap=argparse.ArgumentParser();ap.add_argument('--source',type=Path,required=True);ap.add_argument('--gap-source',type=Path,required=True);ap.add_argument('--output',type=Path,required=True);a=ap.parse_args()
 src=json.loads(a.source.read_text(encoding='utf-8')); rows=src['roof']['targets']
 if len(rows)!=324 or any(int(r['K9_preimage_count'])!=3 for r in rows): raise RuntimeError('roof universe drift')
 keys=[{'roof_index':i,'fiber_index':j,'m':int(r['m']),'t_index':int(r['t_index']),'s4_f_word':r['s4_f_word'],'k3_f_word':r['k3_f_word']} for i,r in enumerate(rows) for j in range(3)]
 universe={'roof_rows':324,'fiber_arity':3,'total_keys':len(keys),'target_table_sha256':src['roof']['summary']['full_target_table_sha256'],'key_order_sha256':obj_sha(keys),'source_sha256':file_sha(a.source),'gap_source_sha256':file_sha(a.gap_source),'typed_restriction':'M_F coface evaluation: for each of the five p_i, q_M p_i is evaluated on the actual edge substitution; Q_M is the image in M^5 and N_rho is the five-factor product. No fibre is identified before evaluation.'}
 words=[r['s4_f_word'] for r in rows]
 prefix=a.gap_source.read_text(encoding='utf-8')
 prefix=prefix[:prefix.find('# ==== cert writer')]
 # Use the registered RunRoof construction to obtain M and its 972 actual shadows;
 # then evaluate all five cofaces componentwise in M^5.  This avoids the invalid
 # Lane-P direct-product shortcut and does not require materialising Q_M.
 gap='''
leftW:=BuildKWindow(9);; rightW:=BuildS4Window();; XM:=DirectSumPerm(leftW.x,leftW.degree,rightW.x,rightW.degree);; YM:=DirectSumPerm(leftW.y,leftW.degree,rightW.y,rightW.degree);; GM:=Group(XM,YM);; Mord:=Lcm(Order(XM),Order(YM));; charm:=Filtered([0..Mord-1],mm->Gcd(2*mm+1,Mord)=1);; qrec:=rec(x:=XM,y:=YM,G:=GM);; res:=ScanRoofHexagonCapped(qrec,charm,900.0);; Print("B4_SCAN status fields ",res,"\\n");; if res.shadow_total<>972 then Error("B4_M_UNIVERSE",res.shadow_total); fi;;
F2:=FreeGroup("x","y");; epiM:=GroupHomomorphismByImages(F2,GM,[F2.1,F2.2],[XM,YM]);;
edge:=function(i,a,b) local r,pa; if i=a or i=b then return One(GM); fi; r:=Filtered([1..5],q->q<>i); pa:=SortedList([Position(r,a),Position(r,b)]); if pa=[1,2] then return XM; elif pa=[2,3] then return YM; else return (XM*YM)^-1; fi; end;;
evalword:=function(w,i,pair) local hx,hy,h; hx:=edge(i,pair[1][1],pair[1][2]); hy:=edge(i,pair[2][1],pair[2][2]); h:=GroupHomomorphismByImages(F2,GM,[F2.1,F2.2],[hx,hy]); return ImageElm(h,w); end;;
pairs5:=[[[1,2],[2,3]],[[4,5],[5,1]],[[2,3],[3,4]],[[5,1],[1,2]],[[3,4],[4,5]]];; vals:=[];; firstfail:=fail;;
for sh in res.shadows do w:=PreImagesRepresentative(epiM,sh.f);; ok:=true;; for i in [1..5] do z:=One(GM);; for k in Reversed([1..5]) do z:=z*evalword(w,i,pairs5[k]);; od;; ok:=ok and IsOne(z);; od;; Add(vals,ok);; if not ok and firstfail=fail then firstfail:=Length(vals); fi;; od;;
Print("B4_RESULT ",Number(vals,x->x=true)," ",Length(vals)," firstfail=",firstfail,"\\n");; QUIT;
'''
 tf=Path(tempfile.gettempdir())/'campaign138_b4_adjudication_v1.g'; tf.write_text(prefix+gap,encoding='utf-8')
 cp=subprocess.run(['powershell','-NoProfile','-ExecutionPolicy','Bypass','-File',str(ROOT/'gap.ps1'),str(tf)],capture_output=True,text=True,encoding='utf-8',errors='replace',timeout=900)
 out=cp.stdout+cp.stderr; m=re.search(r'B4_RESULT\s+(\d+)\s+(\d+)\s+firstfail=(\w+)',out,re.S)
 if cp.returncode!=0 or not m: raise RuntimeError('GAP B4 run failed: '+out[-2000:])
 passed=int(m.group(1)); total=int(m.group(2)); firstfail=None if m.group(3)=='fail' else int(m.group(3))
 if total!=972: raise RuntimeError('B4 result length drift')
 result={'schema':'campaign138-b4-adjudication/v1','status':'B4_PENTAGON_MEASURED_NO_ARITHMETIC_LABEL','framework':'B4-2008','norm':'N_rho=rho^4(jf)rho^3(jf)rho^2(jf)rho(jf)jf','universe':universe,'pentagon_on_M_972':{'pass_count':passed,'fail_count':total-passed,'first_fail_index':firstfail},'gap_script_sha256':sha_bytes(gap.encode()),'gap_log_tail':out[-4000:],'outside_648_adjudication':'NOT_CLOSED_ARITHMETIC_LABEL_MISSING'}
 a.output.parent.mkdir(parents=True,exist_ok=True);a.output.write_text(json.dumps(result,sort_keys=True,ensure_ascii=True)+'\n',encoding='utf-8');print(json.dumps({'status':result['status'],'pass_count':passed,'fail_count':total-passed,'output_sha256':file_sha(a.output)},sort_keys=True));return 0
if __name__=='__main__': raise SystemExit(main())
