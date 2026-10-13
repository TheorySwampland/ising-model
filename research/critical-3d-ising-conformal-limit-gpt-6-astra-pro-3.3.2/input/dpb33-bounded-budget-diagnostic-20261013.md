# DPB33 bounded-budget parameter diagnostic

Unit Ising 3.3.2. Root continuation calculation, 2026-10-13. Author-side diagnostic only, no independent adoption or original-model counterexample.

The accepted batch133 DPB33 at commit1049c7d0f4e9177eb7998c5dcdaa3dac9216c6e3 states an upper row with good-event fee const(T0) D_chi/(u sqrt(x)), valid for epsilon u^4/6<=T0, together with lower response 1/(1+s+delta u^2/3). It separately requires the original-Q bad-mass term D_chi Q(b<=sqrt(epsilon)/2+x) to vanish. This note changes none of those definitions.

Fix positive finite constants T0 and B, and a chosen parameter family with 0<=epsilon<=delta. For the particular sufficient route in which delta u^2<=B, define
\[
 U=\min\{(6T0/\epsilon)^{1/4},(B/\delta)^{1/2}\},
\]
with a zero denominator interpreted as infinity. The two upper budgets are exactly u<=U. A family u>=2 with both budgets and D_chi/(u sqrt(x))->0 exists precisely when U>=2 eventually and D_chi/(U sqrt(x))->0 (with 1/infinity=0). Necessity is monotonicity in u. For finite U choose u=U; at infinite-U indices choose u>=max(2,R D_chi/sqrt(x)). This proves sufficiency for R->infinity, including zero-defect indices.

Equivalently the quantitative requirement is
\[
 \frac{D_\chi}{\sqrt{x}}\max\{(\epsilon/(6T0))^{1/4},
                              (\delta/B)^{1/2}\}\longrightarrow0.
\]
It concerns only the good-event fee under these fixed budgets. It does not pay the bad-event probability, guarantee bounded s, or prove an actual Ising parameter schedule. If epsilon<=delta is the only usable comparison, a conservative sufficient requirement is D_chi delta^(1/4)/sqrt(x)->0. Delta merely tending to zero does not imply this requirement.

A scalar illustration for the bounded-s sufficient route makes the missing rate explicit: lambda_R=R^2, s=1, D_chi=lambda_R, epsilon_R=delta_R=1/log(R), x=1/8, and b identically1/4 for all sufficiently large R. These numbers satisfy the stated scalar upper normalizer order and lambda growth conditions, and their bad-mass event is empty eventually. The SLW138 window budget tends to zero. Yet U=O((log R)^(1/4)), so D_chi/(U sqrt(x)) diverges. This is only a counterexample to an implication between the selected scalar premises. It is not a construction of Ising correlations, not a claim that every previously paid model-specific input is realized, and not an obstruction to a different magnetic argument or an unbounded-s relative comparison.

There is already an actual optimization obstruction in GT121: root freshly read complete lines382--557 of work/growing-component-small-loss-and-finite-amplitude-hybrid.md, blob265ace9dfa1c28dd54d889b71c3f3019e238007a, fixed commit4c14d330620cd5d8a42b44c25f04377767e7d44c. Its GT25--28 concern a different explicit five-term relaxation at u=delta^(-1/2), using actual spin and raw-defect bounds. No whole GT manuscript or ancestor audit is newly claimed here. The present elementary cap elimination is a diagnostic for the newer DPB33 fee, not a claim to have first identified an amplitude/rate gap.

The SLW window and FCM cavity certificate address different missing terms. Neither supplies this joint quantitative condition. The original critical non-Gaussian conformal-limit target remains OPEN. No mathematical program was used.
