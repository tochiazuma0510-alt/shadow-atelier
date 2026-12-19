# Luna task 157y - moving-root power/norm theorem

Role: independent mathematical auditor/co-designer. No GAP, implementation,
git, or GHA.

Allowed write only:

- `sol/luna_reply_157y_moving_power_norm.md`

The prior CRT proposal tried to keep a roof element x fixed while killing its
lifting obstruction by writing x^n=x. Audit and repair this carefully.

1. Let b be a genuine crossed 1-cocycle on a finite group X with action
   Gamma. Prove the exact power law and check the apparent paradox: if x has
   order d and n == 1 mod d, then x^n=x, hence b(x^n)=b(x). Determine whether
   any nonzero well-defined obstruction class can actually be killed by such
   a fixed-root power. State precisely when the earlier CRT argument is
   vacuous or ill-typed.
2. Drop the fixed-root requirement. For T in GL(V) over F_p and beta in V,
   characterize exponents n with S_n(T) beta = 0, where
   S_n=1+T+...+T^(n-1). Include semisimple and unipotent/Jordan cases. Prove
   or refute the universal identity S_(p*ord(T))(T)=0.
3. Formulate the meaningful arithmetic-reset move
       x -> z=(a x)^n,  a in A, z outside A,
   where the full obstruction at z is killed. Identify exactly which data are
   needed from the current chief step (T, beta, full typed cocycle, side
   conditions) and which can be read from the 972 roof group alone.
4. Analyze the index-3 cases. If A is normal, X/A=C3; if non-normal, the coset
   action has S3 image. Determine what even/3-divisible powers can remain
   outside in each case, including transposition/3-cycle behavior. Do not
   assume the actual arithmetic subgroup or its normality is authenticated.
5. State a finite safety-game theorem that uses exact norm-zero exponents,
   not the false fixed-class scalar shortcut. Explain what still blocks
   elementary p=2,3 stages and nonabelian chief factors.

Cross-check replies 157o/q/s/t/w and the index-3/arithmetic-transport audits.
Return a correction or conditional theorem. Do not claim B4-B.
