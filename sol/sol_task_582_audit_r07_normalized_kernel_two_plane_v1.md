# Sol(max) Task 582 — audit v458 normalized-kernel two-plane

Read completely:

1. sol/proof_r07_normalized_kernel_two_plane_v458.md
2. sol/proof_r07_first_rung_seven_functional_legality_v457.md
3. sol/proof_r07_a0_normalized_exponent_lattice_repair_v399.md
4. sol/proof_r07_a0_explicit_g9_two_rung_twisting_v442.md
5. sol/sol_reply_548_audit_r07_a0_explicit_g9_two_rung_twisting_v1.md
6. sol/fable_reply_r07_a0_paper_closure_v2_errata.md, especially R2

Write only
sol/sol_reply_582_audit_r07_normalized_kernel_two_plane_v1.md.

Independently and adversarially check:

1. that the marked decomposition really gives
   \(Q_2^{ab}=C_2^2\), with marked \(x,y\) a basis, hence
   \(\epsilon(R)=2\mathbf Z^2\);
2. that \(\epsilon(N)=18\mathbf Z^2\) and exactness make
   \(H_{ab}\twoheadrightarrow2\mathbf Z^2/18\mathbf Z^2\) well-defined and
   onto;
3. that the accepted rung datum is exactly
   \(H_{ab}=C_3^3\times C_9^2\), so its whole exponent is nine;
4. every use of the integral abelianization exact sequence in (3.2)--(3.6),
   including the existence of actual \(c_x,c_y\in N\);
5. that zero in \(R_{ab}\otimes\mathbf F_3\) is exactly zero under the pinned
   Fox cycle map, with no coinvariant/module-direction error;
6. the division by 18 and the conclusion
   \(\nu(c_x),\nu(c_y)=e_x,e_y\);
7. all v457 consequences: \(S_2=K_2\), dimensions 54,430 and 54,428,
   exactly five legality rows, total later deficit three, and the grade-two
   lower bound 12,092;
8. whether any statement accidentally promotes existential abelianization
   preimages to literal correction words or a physical/A0 terminal.

Try explicitly to falsify the proof by allowing order-27 preimages, a
non-basis marking on \(C_2^2\), failure of exponent-lattice surjectivity, or
confusion between \(N/[R,N]\), \(N_{ab}\), and \(R_{ab}\).

Small independent GAP checks are allowed, but do not edit implementation,
workflows, GHA, v220, or v458. Report exact hashes/sizes and any minimal
repair. End with exactly one:

~~~text
NORMALIZED_KERNEL_TWO_PLANE_V458_AUDIT_PASS
NORMALIZED_KERNEL_TWO_PLANE_V458_AUDIT_PASS_AFTER_REPAIR
NORMALIZED_KERNEL_TWO_PLANE_V458_AUDIT_FAIL
~~~

verified=false; no A0/COMMON/fake/Ihara claim.
