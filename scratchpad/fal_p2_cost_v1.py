#!/usr/bin/env python3
# fal_p2_cost_v1.py -- FALSIFIER: arithmetic audit of PILOT-2 spec v1 s4.1 (cost model)
import math
OUT=[]
def say(*a):
    s=" ".join(str(x) for x in a); OUT.append(s); print(s)
def cosh_d(a,b,c):
    return (math.cos(math.pi/a)*math.cos(math.pi/b)+math.cos(math.pi/c))/(math.sin(math.pi/a)*math.sin(math.pi/b))
for (a,b,c),claim in ((( 9,9,9),15.58166),((3,7,2),1.198879)):
    ch=cosh_d(a,b,c); d=math.acosh(ch); t=math.exp(d)
    say("(a,b,c)=%s cosh d=%.6f (spec %.6f)  d=%.6f  t=e^d=%.6f  |w(z_b)|=(t-1)/(t+1)=%.6f"
        %((a,b,c),ch,claim,d,t,(t-1)/(t+1)))
say("")
say("PILOT-1 kite parameter mu (spec/cert value 1.86017): computed %.5f"%math.exp(math.acosh(cosh_d(3,7,2))))
say("")
def diskarea(r): return 4*math.pi*r*r/(1-r*r)
say("exact lower bound rho for FD area 12pi : r=sqrt(3)/2=%.4f  (disk area %.4f pi)"%(math.sqrt(3)/2, diskarea(math.sqrt(3)/2)/math.pi))
say("PILOT-1: rho=0.55 -> disk area %.4f, FD area 3pi/7=%.4f, ratio %.3f"
    %(diskarea(0.55), 3*math.pi/7, diskarea(0.55)/(3*math.pi/7)))
say("PILOT-1: rho=0.56 -> ratio %.3f  (cert says rho=0.56 in pilot1 index; spec s4.1 uses 0.55)"
    %(diskarea(0.56)/(3*math.pi/7)))
for ratio,label in ((4.048,"ratio from rho=0.55"),(4.372,"ratio from rho=0.56")):
    A=ratio*12*math.pi; r2=A/(A+4*math.pi); say("  extrapolated rho (%s) = %.4f"%(label,math.sqrt(r2)))
say("")
say("N(D) = 2.3026 D / (-ln rho):")
for rho in (0.93,0.95,0.96,0.961,0.9612,0.97,0.98,0.9886):
    say("  rho=%.4f  N(15)=%6.0f  N(20)=%6.0f  N(30)=%6.0f"%(rho,
        math.log(10**15)/(-math.log(rho)), math.log(10**20)/(-math.log(rho)),
        math.log(10**30)/(-math.log(rho))))
say("")
say("A-1 (coarea 4pi): exact lower bound r=1/sqrt2=%.4f ; 4.05-extrapolation:"%(1/math.sqrt(2)))
A=4.048*4*math.pi; r2=A/(A+4*math.pi); rA=math.sqrt(r2)
say("  rho_A1 = %.4f   N(20) = %.0f   N ratio = %.2f   MGS ratio = %.1f"
    %(rA, math.log(10**20)/(-math.log(rA)),
      (math.log(10**20)/(-math.log(0.9612)))/(math.log(10**20)/(-math.log(rA))),
      ((math.log(10**20)/(-math.log(0.9612)))/(math.log(10**20)/(-math.log(rA))))**3))
say("")
say("TRIGGER CHECK: A-1 trigger is N(D=20)>1200  <=> rho > %.5f"%math.exp(-math.log(10**20)/1200))
say("               W1 trigger is N(D=15)>3000  <=> rho > %.5f"%math.exp(-math.log(10**15)/3000))
say("               spec's own point estimate rho ~ 0.961 -> N(20) = %.0f"%(math.log(10**20)/(-math.log(0.9612))))
say("")
say("areas: (9,9,9) triangle=%.5f pi  kite=%.5f pi  FD(9 kites)=%.1f pi  GB 2pi(2g-2)=%d pi"
    %(1-3/9., 2*(1-3/9.), 9*2*(1-3/9.), 2*(2*4-2)))
say("PILOT-1 (2,3,7): triangle=pi/42, kite=pi/21, FD=9*pi/21=3pi/7=%.5f ; orbifold GB 2pi(-2+6/7+6/7+1/2)=%.5f"
    %(3*math.pi/7, 2*math.pi*(-2+6/7+6/7+0.5)))
say("")
say("KMSV (4.10) at (9,9,9): A=%s B=%s C=%s ; C-A-B=%s (=1/b) ; B-A=%s (=1/c)"
    %(0.5*(1+1/9-1/9-1/9), 0.5*(1+1/9-1/9+1/9), 1+1/9,
      (1+1/9)-0.5*(1+1/9-1/9-1/9)-0.5*(1+1/9-1/9+1/9), 0.5*(1+1/9-1/9+1/9)-0.5*(1+1/9-1/9-1/9)))
say("dim M_6(Delta(9,9,9)) = 1-6+3*floor(3*8/9) = %d"%(1-6+3*int(3*8/9)))
say("dim S_2=g=4 ; dim S_k=3k-3 for even k>=4 -> %s"%[3*k-3 for k in (4,6,8,10,12)])
say("h0(2K)=%d Sym2=%d kerSym2=%d ; h0(3K)=%d Sym3=%d kerSym3=%d ; h0(3K-9P)=%d"
    %(2*6-4+1,10,10-(2*6-4+1),3*6-4+1,20,20-(3*6-4+1),18-9-4+1))
open("scratchpad/fal_p2_cost_v1_out.txt","w").write("\n".join(OUT)+"\n")
