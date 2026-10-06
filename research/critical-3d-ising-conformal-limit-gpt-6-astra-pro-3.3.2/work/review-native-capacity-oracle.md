# Independent review of the finite native-capacity oracle

Date: 2026-10-06. Reviewer: full-sequence branch. Files read in full: `check_native_capacity.py` and `native-capacity-identities.json` in the shared scratch directory. The reviewer did not rerun or broaden the finite checks; this is a code and mathematical-scope review of the existing computation.

Reviewed SHA256: script `3448e17fa0b97187e6029fbd84c7c342c2f0a570a0aa29eb74f637e2b9df4082`; report `f0ba89321a294e5c5efaed2a2d212e015c38499deb0fc4482e834909cc386208`.

## Verdict

The code correctly computes the stated finite-graph comparisons in rational arithmetic, and the report's 1,115 passing checks match the enumerated categories. These checks support the finite algebra; they neither prove the critical asymptotics nor replace the analytic proof of the capacity theorem.

* An edge with integer parameters \((c,s,d)\) represents \(\cosh\beta=c/d\), \(\sinh\beta=s/d\). Every parameter triple used satisfies \(c^2-s^2=d^2\), with nonnegative coupling. Its three current classes, after multiplying each edge weight by \(d\), have masses \((d,c-d,s)\) for zero, positive even, and odd multiplicity. Thus all infinitely many integer current counts are exactly summed, with no cutoff.

* The positive-support and odd-edge components are computed separately. The parity boundary comes only from the odd class. Repeated marks in a sourceless current are retained separately at every nonzero-weight marked vertex. For distinct marks, both endpoints lie in the same current and odd-edge component, so merging the two ordered orientations into weight \(2w_aw_b\) preserves every queried component event.

* The native law uses one sourced current. The independently augmented law uses a separately sampled sourced current and a sourceless current on the full graph. The physical fourth-defect oracle instead samples two sourced currents and tests meeting in their common positive support. Those distributions are not substituted for one another.

* Direct spin enumeration uses the independent Boltzmann expression \(\prod_e(c_e+s_e\sigma_{e^-}\sigma_{e^+})\). Its partition function, variance and fourth moment are compared to the current sums. In particular, the physical meeting value is checked against the spin fourth defect, rather than being defined from it.

* Every ordered query pair, including the diagonal, is checked against the one-visit identity, the two-visit bound and the corrected subtraction with \(\max\{F_x^2,F_y^2\}\). Every nonempty deterministic subset is then queried with three explicit nonnegative vectors. The report correctly calls these tests of capacity lower quotients, not a complete numerical optimization of capacity.

* The sharpened denominator is exactly \(v^{\mathsf T}(2G-G\circ G)v\); its lower bound on conditional hitting and its improvement over the simpler quotient are separately checked. The record-dependent maximum over the three tested vectors is subsequently averaged under the original native law, then checked against both the contact probability and the physical fourth defect.

* The isolated zero-source site and a zero-coupling edge are represented correctly. Query vectors omit sites with \(F_x=0\), and zero denominators are skipped. These finite edge cases supplement the theorem's positive connected-box setting without weakening its required hypotheses.

The five cases are a uniform path, a heterogeneous square, a star with a partial source, a path with an isolated zero-source vertex, and a square with one zero coupling. None is treated as a measurement of the three-dimensional critical model or of a scaling exponent. The complete analytic proof remains `native-path-capacity-anchor.md`.
