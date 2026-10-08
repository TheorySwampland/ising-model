# Independent review of the predictor/variance-budget manuscript

Unit **Ising 3.3.8**, batch 03. Reviewer: source-response / source-Hessian
branch, acting on the root's separate review assignment.

**Role disclosure.** I authored the antecedent all-real conditional-pressure
bound in `work/source-response-batch-03.md`. I did not author the joint
predictor/deficit deductions, examples, or proof text reviewed here. This is
an independent reconstruction of those deductions; it is not an independent
author review of my own pressure input. The pressure manuscript itself has
the root's separate independent review.

**Final disposition: PASS within the manuscript's stated scope.** The full
proof text has been read and reconstructed. No mathematical correction is
required. The final frozen identity and inspected checker record are recorded
in Section 7. No previous checker has been rerun.

## 1. Exact model and dependencies

The target text is `work/conditional-covariance-batch-03.md`, equations
(CQ1)--(CQ31), read in full. Its source is a **nonnegative**, compact smooth
reference evaluated in the original critical free zero-field Ising state,
with exactly its own variance normalization. This restriction is used twice:
the sharp original-state MGF ceiling and the pathwise conditional variance
ceiling. Neither conclusion is transferred to a signed probe normalized by
its own variance.

For the actual grid record,
\[
 P=\mathbb E[X\mid\mathcal F_r],\quad
 Q=\operatorname{Var}(X\mid\mathcal F_r),\quad D=1-Q,
\]
the reviewed cell covariance domination and nonnegative coefficients give
\(0\le Q\le1\) pathwise. The final inequality is obtained by extending the
same-cell positive covariance sum to the full original covariance sum, which
is exactly one. Conditional total variance gives \(\mathbb EP^2=\mathbb ED\).
Conditional Jensen transfers the global subgaussian ceiling to the marginal
of \(P\), and spin reversal preserves \(D\) while negating \(P\).

The text uses no additional theorem from the two scoped peer manuscripts it
read. In particular it does not identify colored two-replica observations
with the original one-replica grid sigma-field. My review requires no peer
dependency beyond those expressly adopted in the manuscript.

## 2. Canonical exponential inequality and the finite-scale positive kernel

The antecedent pressure estimate is
\[
 K(t)\ge tP+\tfrac12t^2Q-\lambda|t|^3,
 \qquad\lambda=\tfrac23\sum_Ca_C^{3/2}.
\]
Exponentiating this **lower** bound and using the exact MGF ceiling gives
\[
 \mathbb E e^{tP+t^2Q/2}
 \le e^{\lambda|t|^3}\mathbb E e^{tX}
 \le e^{t^2/2+\lambda|t|^3}.
\]
Multiplication by \(e^{-t^2/2}\) proves (CQ10) with exactly the stated sign
and constant. This is an annealed joint bound; conditioning further on
\(D\) is not justified and is not claimed.

For \(p\in\mathbb R\), \(d\in[0,1]\), \(a>0\), and \(\lambda\ge0\),
the kernel (CQ11) is a finite positive integral. Its Gaussian factor already
makes it finite when \(\lambda=0\), and the cubic damping improves the tail
when \(\lambda>0\). Multiplication of the canonical inequality by
\(\sqrt{a/(2\pi)}e^{-at^2/2-\lambda|t|^3}\), followed by Tonelli,
cancels the upper error and leaves the normalized Gaussian integral one.
This proves (CQ12). I explicitly checked that the manuscript keeps the
cubic damping at finite scale: omitting it would instead require integrating
\(e^{\lambda|t|^3-at^2/2}\), which is infinite for every \(\lambda>0\).

## 3. Boundary-layer tail and all positive moments

For the positive event \(P\ge s,D\le\delta\), the canonical integrand at
\(t\ge0\) is at least \(e^{ts-\delta t^2/2}\). Apply Markov's inequality
and then repeat at \(-t\) for the negative event; their union yields (CQ13).

With
\[
 t=\min\{s/(2\delta),\sqrt{s/(4\lambda)}\},
\]
both \(\delta t^2/2\) and \(\lambda t^3\) are at most \(st/4\). The
exponent is consequently at most
\[
 -st/2=-\tfrac14\min\{s^2/\delta,s^{3/2}/\sqrt\lambda\}.
\]
The factor two and the \(1/4\) constant in (CQ14) therefore check exactly.
Zero values of \(\delta\) or \(\lambda\) follow from the original infimum
or the stated limiting convention. If both vanish the infimum is zero for
every \(s>0\).

To verify the moment exponents independently, integrate
\(p s^{p-1}\mathbb P(|P|\ge s,D\le\delta)\) over \(s>0\), and use
\(e^{-\min(u,v)}\le e^{-u}+e^{-v}\). The two changes of variables have
scales \(\delta^{1/2}\) and \(\lambda^{1/3}\), respectively. Hence the
bound is \(C_p(\delta^{p/2}+\lambda^{p/3})\), for every \(p>0\).
The given proxy \(\lambda\le Cq^{3/2}\rho^{3/2}\) yields exactly
\(C_p(\delta^{p/2}+q^{p/2}\rho^{p/2})\), and in particular the
\(\delta+q\rho\) error in (CQ16). These are actual finite-scale
boundary-layer estimates, not just a limit criterion.

## 4. Exact fourth-order remainder and its sign

For \(R=X-P=\sum_CU_C\), conditional independence gives
\(\mathbb E[R^2\mid\mathcal F_r]=Q\),
\(\mathbb E[R^3\mid\mathcal F_r]=T_3\), and
\(\mathbb E[R^4\mid\mathcal F_r]=3Q^2+T_4\).
Expanding \((P+R)^4\) proves (CQ19) with coefficient \(4PT_3\), not a
term involving the unconditional third cumulant. Substituting \(Q=1-D\),
averaging, and using \(\mathbb EP^2=\mathbb ED\) gives
\[
 \mathbb EX^4-3
 =\mathbb E(P^4-6P^2D+3D^2)+4\mathbb E(PT_3)+\mathbb ET_4.
\]
This reconstructs (CQ20) exactly.

The constants satisfy
\( |T_3|\le4S\) and
\(|T_4|\le(16+3)\sum_Ca_C^2=19\sum_Ca_C^2\).
Since \(\mathbb E|P|\le1\), the omitted mixed remainder has magnitude at
most \(16S\), and the fourth remainder has magnitude at most
\(19\sum_Ca_C^2\). With \(q,\rho\le1\), the latter order
\(q^2\rho^3\) is bounded by a constant times
\(q^{3/2}\rho^{3/2}\). The original positive-source four-point inequality
then gives precisely (CQ21)--(CQ22). The sign is a one-sided upper bound on
the joint polynomial, not a separate bound on \(\operatorname{Var}Q\).

The text correctly retains \(\mathbb E(PT_3)\): spin flip makes both factors
odd, so their product is even and need not average to zero. It also correctly
avoids extracting a fourth coefficient from the finite-scale cubic error in
(CQ10). The separate cumulant expansion is required.

## 5. Subsequence passage and mixture identification

Subgaussianity of \(P\) supplies tightness and uniform integrability of all
fixed powers; \(D\in[0,1]\) supplies the remaining compact coordinate.
The deterministic error tends to zero whenever \(r=o(L)\). For each fixed
real \(t\), the canonical integrand is continuous and nonnegative, so the
portmanteau lower bound on the limit expectation proves (CQ24) directly.
Exponential integrability, or a countable dense-source argument, supplies
the simultaneous all-real formulation without any varying-source limit.

Only **after** this zero-error limit, Gaussian integration gives
\[
 \sqrt{\frac a{2\pi}}
 \int e^{tp-(a+d)t^2/2}\,dt
 =\sqrt{\frac a{a+d}}e^{p^2/[2(a+d)]},
\]
which verifies the sign, normalization and denominator of (CQ25). On
\(D_*=0\), the kernel is \(e^{P_*^2/(2a)}\); a nonzero predictor there
would violate the bound as \(a\downarrow0\). The zero-error version of the
tail proof gives the stronger neighborhood statement (CQ26).

The fourth bound passes by uniform integrability. Finally conditional
Gaussianization gives a scalar replacement whose law can be represented as
\(P+\sqrt{Q}\,Z\), with an independent standard Gaussian \(Z\). The map
\((p,d,z)\mapsto p+\sqrt{1-d}\,z\) is continuous on the relevant domain.
Joint convergence of the pair, the independent Gaussian, and the vanishing
cell replacement error therefore gives (CQ28). Uniform moments transfer by
the same bounds. This identifies a necessary mixture form **on a chosen
subsequence**; it does not identify the joint record or its subsequence.

## 6. Countermodels to overinterpretation, independently recomputed

All comparison examples are correctly labeled as non-Ising tests of the
derived constraints, not counterexamples to a theorem needing additional
native grid input.

For the elementary two-event example, \(\mathbb EP^2=\mathbb ED=1/2\),
\(\mathbb Ee^{tP}=(1+\cosh t)/2\le e^{t^2/2}\), but half the mass has
\(D=0,|P|=1\). Thus the elementary scalar bounds alone do not imply the
new joint conclusion. For the example including a fourth budget, my exact
manual expansion is
\[
 \tfrac14\tfrac1{16}
 +\tfrac34\left(\tfrac{121}{144}-\tfrac{11}{2}+3\right)
 =-\tfrac{59}{48}.
\]
Its variance budget is \(3/4\), and \(|P|<1\) again supplies the stated
marginal subgaussian ceiling. Positive predictor mass on \(D=0\) makes its
zero-error canonical MGF diverge at large real source, so it fails the full
constraint despite satisfying the fourth inequality.

For the independent Gaussian-variance mixture,
\(\mathbb E[e^{tP-t^2D/2}\mid D]=1\). With equally likely
\(D=1/4,3/4\), \(\operatorname{Var}Q=1/16\) and
\(\operatorname{Cov}(P^2,Q)=\operatorname{Cov}(D,1-D)=-1/16\), while
the completed scalar source is exactly standard Gaussian.

For the adaptive Gaussian disclosure example let
\(A=\{|Z|\ge c\}\), \(p=\mathbb P(A)\),
\(u=\mathbb E[Z^2\mathbf1_A]\), and \(d=b-a\). Direct conditioning gives
\[
 \mathbb E[P^2\mid Z]=Z^2+d\mathbf1_{A^c},\quad
 Q=1-b+d\mathbf1_A,
\]
so \(\mathbb EP^2=b-dp\) and
\[
 \operatorname{Cov}(P^2,Q)
 =d\{u-(b-dp)p\}=d\{u-bp+dp^2\}.
\]
The hypothesis \(c^2>b\) makes this strictly positive. Given the revealed
record, the unobserved residual is Gaussian of variance \(1-D\); therefore
the completed source is standard Gaussian and the canonical inequality is
again an equality. The observation really is adaptive and is not the fixed
Ising grid. These examples establish exactly the stated non-implications:
no self-averaging, no forced non-Gaussianity, and no universal sign for the
mixed covariance follow just from the reduced constraints.

## 7. Frozen verification record and disposition

Final reviewed manuscript:

- `work/conditional-covariance-batch-03.md`;
- SHA256 `3a6087da3feee25a72b67f5bd03f263b81601fbdbd90c101c1b6cfd98e61f852`.

The author's immediately preceding hash changed only because the header's UTC
research date was corrected to `2026-10-08`. The final file also records its
completed checker output and the frozen pressure antecedent. I directly
verified the final SHA and read the final header and verification paragraph,
in addition to the full mathematical text already reconstructed above.

The targeted checker and result were both read in full, with identities:

- `check/check_conditional_covariance.py`, SHA256
  `9e0d0a377c82342bd49376222048f7bb4aa46c8eb99de4f4efa39355d6af3e0b`;
- `check/conditional-covariance-result.json`, SHA256
  `d3b68c3e318a85ed3ca8a8f91b9cbee0dd80cae907d2ba96bd821dff003c9066`.

The saved output reports **186 exact rational assertions passed**. Inspection
confirmed that the three-spin star has integer/nonnegative source weights,
that its variance is exactly `w*w+w+1`, and that all terms in the fourth
identity carry the correct powers of this variance normalizer. The two
finite countermodels are evaluated using fair implicit signs, and the
Gaussian adaptive example is checked as a polynomial coefficient identity,
without pretending that arbitrary rational coefficients are Gaussian tail
probabilities. The source cumulants, examples and tail constants were also
recomputed analytically above. I did **not** execute the checker again:
there was no identified risk requiring a duplicate run.

All analytic conclusions pass this review. The novel joint conclusions are
the finite positive-kernel certificate, the actual-state shrinking-boundary
predictor estimate, and the controlled signed fourth budget, together with
their necessary zero-error joint-limit structure. The non-Ising examples
correctly show why those constraints do not force self-averaging,
non-Gaussianity, or either sign of the mixed covariance. This review does not
certify a pure-power amplitude, physical-scale contraction, full-sequence
uniqueness, or conformal scaling limit; the reviewed text makes none of
those claims. Only this new review file was changed for the assignment.
