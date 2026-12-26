# Adversarial self-audit (same agent, no independent reviewer)
- MILP forbids K4 and C_l+2K1 joins exactly; it is NOT proved here that
  every saturated planar graph contains one of these. Claim is the
  K4/wheel-free extremal number for n<=8, matching Simonovits' formula.
- Optimality solver-trusted (HiGHS, mip_rel_gap=0), no certificate.
  Brute force independently confirms n<=6; n=7,8 rely on solver.
- Degree-order symmetry breaking is valid by relabelling; x_01=1 valid
  since optimum >0. Witnesses rechecked by independent checker.
- n=9 did not close in 280s; n>=9 not claimed. Formula for all n is
  Simonovits', not new. No solution/prize claim.
