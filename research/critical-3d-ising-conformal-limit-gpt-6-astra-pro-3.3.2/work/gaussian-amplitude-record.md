# A nonlinear record constraint for the native Gaussian amplitude

Research batch 14, 2026-10-06 UTC. Model throughout: the infinite-volume free-box, zero-field, unit-coupling nearest-neighbor Ising state on Z³ at its fixed critical inverse temperature. All Gaussian observation widths are real. This manuscript adds a finite-scale constraint and a coupled upper/lower logarithmic-exponent restriction. It does not establish a fixed exponent, regular variation, or convergence of a pure-power amplitude.

## 1. Native quantity and statement

Write

\[
G(x)=\mathbb E\sigma_0\sigma_x,\qquad
H_N=\sum_xG(x)e^{-|x|^2/(4N^2)},\qquad
K_N=\sum_x\frac{G(x)e^{-|x|^2/(4N^2)}}{\sqrt{1+|x|^2}},
\qquad I_N=\frac{NK_N}{H_N}.
\tag{RE1}
\]

The actual Gaussian spin variance is

\[
V_N=\mathbb E\left(\sum_x e^{-|x|^2/(2N^2)}\sigma_x\right)^2
=\pi^{3/2}N^3H_N(1+e_N),
\qquad
|e_N|+|\partial_{\log N}e_N|\le Ce^{-cN^2}.
\tag{RE2}
\]

For each fixed real \(a>1\), define the attained past record and its relative version by

\[
M_a(N)=\max_{1\le R\le N}\frac{H_R}{R^a},
\qquad
D_a(N)=\frac{N^a M_a(N)}{H_N}
=\max_{1\le R\le N}\frac{H_R}{H_N}\left(\frac NR\right)^a.
\tag{RE3}
\]

Continuity and positivity of \(H\) make the maxima finite and attained. In particular \(D_a(N)\ge1\). There are constants \(C_a,c_a>0\), independent of \(N\), such that, for all sufficiently large real \(N\),

\[
\boxed{ I_N\le C_aD_a(N)^{1/a}, }
\tag{RE4}
\]

\[
\boxed{
D_a(N)\ge c_a\left(\frac{N^{3/2}}{H_N}\right)^{2a},
\qquad
H_N^{\,2a-1}M_a(N)\ge c_a N^{2a}.
}
\tag{RE5}
\]

The same letter \(c_a\) may be reduced between equivalent forms. The sublinear power \(1/a\) in (RE4) improves the previously retained linear estimate for this record. It follows from retaining both positivity-based bounds on an earlier Gaussian sum, rather than discarding the bound \(H_R\le H_N\).

At the distinguished exponent \(a=3/2\), put \(y_N=H_N/N^{3/2}\). Then

\[
\boxed{
y_N^2\max_{1\le R\le N}y_R\ge c>0.
}
\tag{RE6}
\]

Consequently a small present amplitude requires an earlier amplitude at least of order \(y_N^{-2}\). This is a restriction on actual successive scales; it is not merely an exponent-existence implication.

If \(R_a(N)\) is any maximizing scale in (RE3), then

\[
\boxed{
R_a(N)\le C_a\,\frac{H_N^2}{N^2}.
}
\tag{RE7}
\]

For \(1<a<2\), the native infrared upper bound also gives

\[
\boxed{
R_a(N)\ge
c_a\left(\frac{N^{2a}}{H_N^{\,2a-1}}\right)^{1/(2-a)}.
}
\tag{RE8}
\]

Constants in the lower bound absorb the one fixed infrared constant. These inequalities are informative when the right side in (RE7) is smaller than \(N\), or the right side in (RE8) is larger than one. They remain valid as inequalities in the other regimes.

## 2. Exact input and its scope

The input from the complete Gaussian radius-memory proof is

\[
H_N^2(1+I_N)\ge c_0N^3
\quad(N\ge N_0),
\tag{RE9}
\]

and the exact smaller-width representation is

\[
I_N=\frac1{\sqrt\pi}\int_0^1
\frac{H_{uN}}{H_N}
\frac{\exp[-(u^{-2}-1)/(4N^2)]}{u^2\sqrt{1-u^2}}\,du.
\tag{RE10}
\]

The first inequality is the fixed critical free-state specialization of Duminil-Copin–Panis, Theorem 1.3(1.13), followed by MMS and explicit shell counting. In that derivation the entire critical denominator is retained:

\[
1\le Cq(n)\,[\chi_{4n}+nJ_{4n}],
\quad q(n)=G(ne_1),\quad
J_R=\sum_{j\le R}(j+2)q(j).
\]

The comparisons \(q(\lfloor N\rfloor)\le CH_N/N^3\), \(\chi_{4\lfloor N\rfloor}\le CH_N\), and \(J_{4\lfloor N\rfloor}\le CK_N\) give exactly (RE9). The second formula follows by the positive gamma integral for \((1+|x|^2)^{-1/2}\), Tonelli, and the change \(u=(1+4N^2s)^{-1/2}\). Neither assertion needs a pointwise power law, a current-IIC rate, or a limiting exponent.

Additional elementary or previously proved native facts used below are

\[
H_N\ge1,\qquad
H_R\le H_N\quad(0<R\le N),\qquad
H_N\le C_{\rm IR}N^2\quad(N\ge1).
\tag{RE11}
\]

The first uses \(G(0)=1\), the second is termwise monotonicity of the nonnegative real-space sum, and the last follows from the native infrared bound and Gaussian shell summation. Formula (RE2), including its differentiated error, is the exact square-completion and Poisson formula from the radius-memory proof.

Only these inputs are used in Sections 3–7. In particular, the all-ratio infrared comparison and the future-envelope occupation theorem are not additional premises for (RE4)–(RE8).

## 3. Sublinear control of the inverse-radius memory

Fix \(a>1\), \(N\ge2\), and write \(D=D_a(N)\). For \(uN\ge1\), (RE3) and monotonicity give the simultaneous bound

\[
\frac{H_{uN}}{H_N}\le\min\{1,Du^a\}.
\tag{RE12}
\]

On \(0<u<1/2\), the square-root denominator is at least \(\sqrt3/2\). Extending a positive integral to the entire positive half-line yields

\[
\begin{aligned}
\int_{1/N}^{1/2}
\frac{\min\{1,Du^a\}}{u^2\sqrt{1-u^2}}\,du
&\le \frac2{\sqrt3}\int_0^\infty\min\{1,Du^a\}\,\frac{du}{u^2}\\
&=\frac2{\sqrt3}\,\frac{a}{a-1}\,D^{1/a}.
\end{aligned}
\tag{RE13}
\]

If the displayed original integration interval is empty, its contribution is zero. To compute the last integral, split at \(u=D^{-1/a}\); the two terms are \(D^{1/a}/(a-1)\) and \(D^{1/a}\). On \(1/2\le u\le1\), the bound by one instead gives the fixed finite constant

\[
\int_{1/2}^1\frac{du}{u^2\sqrt{1-u^2}}
=\sqrt3
\le \sqrt3 D^{1/a}.
\tag{RE14}
\]

For both intervals the exponential in (RE10) is at most one. This accounts for every width \(uN\ge1\), including the integrable singularity at \(u=1\).

Widths below one must be treated with their exponential factor. Setting \(R=uN\), their contribution to \(I_N\) is

\[
\frac{N}{\sqrt\pi H_N}\int_0^1
\frac{H_R\,e^{-(R^{-2}-N^{-2})/4}}
{R^2\sqrt{1-R^2/N^2}}\,dR
\le C\frac{NH_1}{H_N}.
\tag{RE15}
\]

The integral of \(R^{-2}e^{-1/(4R^2)}\) over \((0,1)\) is finite, \(H_R\le H_1\), and \(N\ge2\) gives a uniform bound on the remaining square root and exponential factor. The endpoint \(R=1\) is harmless.

The record contains \(R=1\), so

\[
D^{1/a}\ge N(H_1/H_N)^{1/a}.
\]

Since \(0<H_1/H_N\le1\) and \(a>1\),

\[
\frac{NH_1}{H_N}\le D^{1/a}.
\tag{RE16}
\]

Equations (RE13)–(RE16), together with the factor \(1/\sqrt\pi\) in (RE10), prove (RE4). This explicitly retains and absorbs the ultraviolet head; it is not dropped in a tail asymptotic.

## 4. The record inequality and the earlier scale

Because \(D_a(N)\ge1\), (RE4) gives

\[
1+I_N\le(1+C_a)D_a(N)^{1/a}.
\]

Insert this upper bound into (RE9) and raise to the power \(a\):

\[
D_a(N)\ge
\left(\frac{c_0}{1+C_a}\right)^a
\frac{N^{3a}}{H_N^{2a}}.
\tag{RE17}
\]

Using (RE3) proves both forms in (RE5), and \(a=3/2\) gives (RE6).

Let \(R=R_a(N)\) attain \(M_a(N)\). Monotonicity implies

\[
M_a(N)=H_R/R^a\le H_N/R^a.
\]

Combining with (RE5) yields

\[
R^a\le c_a^{-1}H_N^{2a}/N^{2a},
\]

which proves (RE7). If \(1<a<2\), (RE11) also gives

\[
M_a(N)\le C_{\rm IR}R^{2-a}.
\]

The second form of (RE5) proves (RE8). In particular, if \(y_{N_j}\to0\), every maximizing scale satisfies

\[
\frac{R_a(N_j)}{N_j}\le C_a y_{N_j}^2\longrightarrow0.
\tag{RE18}
\]

The earlier GM39 argument gave separation \(R/N\to0\) for the old deficit record. Equation (RE18) gives an explicit rate in the actual amplitude and accompanies the stronger exponent in (RE17).

At a sequence with \(H_N=N^{4/3+o(1)}\), (RE7) and (RE8) together give, for each fixed \(1<a<2\),

\[
R_a(N)=N^{2/3+o(1)}.
\tag{RE19}
\]

This is a conditional description of any sequence near the old lower logarithmic exponent. It does not assert that such a sequence occurs. The retained strict theorem \(H_N/N^{4/3}\to\infty\) is compatible with \(H_N=N^{4/3+o(1)}\).

## 5. A stronger finite signed-primitive constraint

Set

\[
h_N=\partial_{\log N}\log H_N,\qquad
k_N=\tfrac12\partial_{\log N}\log V_N.
\]

Then exactly,

\[
\log D_a(N)=
\max_{1\le R\le N}
\int_{\log R}^{\log N}[a-h_{e^t}]\,dt,
\qquad
h_N=2k_N-3+O(e^{-cN^2}).
\tag{RE20}
\]

The integrated error in the second identity is bounded uniformly over every interval with \(1\le R\le N\). Taking logarithms in (RE17) therefore gives

\[
\boxed{
\max_{1\le R\le N}
\int_{\log R}^{\log N}
\left[\frac{a+3}{2}-k_{e^t}\right]dt
\ge
a\log\frac{N^{3/2}}{H_N}-C_a.
}
\tag{RE21}
\]

For \(a=1+\delta\), the retained GM41 had the same left side and coefficient one on the logarithmic amplitude deficit. The coefficient here is \(a>1\); the improvement is nontrivial when \(H_N/N^{3/2}\to0\). Every constant is independent of the final scale and of the maximizing earlier scale.

At \(a=3/2\), let

\[
P(T)=\log H_{e^T}-\tfrac32T.
\]

Equation (RE6) is the particularly simple record constraint

\[
\boxed{
2P(T)+\max_{0\le S\le T}P(S)\ge-C.
}
\tag{RE22}
\]

By (RE2), \(P(T)\) equals \(2\int_0^T[k_{e^t}-9/4]dt\), up to a fixed additive constant and an exponentially small endpoint error. Thus a negative excursion of this particular centered primitive has at most half the depth of the largest preceding positive record, up to a fixed additive constant. The primitive is still allowed to have unbounded excursions.

## 6. Coupled lower and upper logarithmic exponent

Define the actual extended limits

\[
\alpha_+=\limsup_{N\to\infty}\frac{\log H_N}{\log N},
\qquad
\alpha_-=\liminf_{N\to\infty}\frac{\log H_N}{\log N}.
\tag{RE23}
\]

The native infrared upper bound gives \(\alpha_+\le2\). One may use the already retained strict \(N^{4/3}\) growth to get \(\alpha_-\ge4/3\). There is also a short route sufficient to avoid importing that refinement: (RE5) at \(a=2\), together with \(M_2(N)\le C_{\rm IR}\), gives \(H_N\ge cN^{4/3}\). In particular \(\alpha_+>1\).

For any fixed \(a>\alpha_+\), the definition of a limsup gives an eventual bound \(H_R\le R^b\) for some \(b\) strictly between \(\alpha_+\) and \(a\). The compact earlier interval is finite, so

\[
\sup_{R\ge1} H_R/R^a<\infty.
\tag{RE24}
\]

Equation (RE5) now gives

\[
\alpha_-\ge\frac{2a}{2a-1}.
\]

Let \(a\downarrow\alpha_+\). The denominator stays positive. We have proved

\[
\boxed{
\frac32\le\alpha_+\le2,\qquad
\frac{2\alpha_+}{2\alpha_+-1}\le\alpha_-\le\alpha_+.
}
\tag{RE25}
\]

Equivalently,

\[
\boxed{\frac2{\alpha_-}+\frac1{\alpha_+}\le2.}
\tag{RE26}
\]

To obtain the lower bound \(3/2\) on \(\alpha_+\) from this deduction alone, combine \(\alpha_-\le\alpha_+\) with the first inequality for \(\alpha_-\), then divide by the positive \(\alpha_+\). The prior density theorem already gives \(\alpha_+\ge3/2\). The additional result here is the coupled relation with \(\alpha_-\), including the finite record inequality from which it follows.

The variance logarithmic exponents are \(v_\pm=3+\alpha_\pm\), by (RE2). Thus

\[
\frac2{v_--3}+\frac1{v_+-3}\le2.
\tag{RE27}
\]

If the Gaussian logarithmic exponent exists, it lies in \([3/2,2]\), without needing regular variation or an axial exponent assumption. If a target fixed pure-power variance exists, this recovers the already known necessary scaling-dimension restriction \(\Delta_\sigma\le3/4\). It does not supply the exponent's existence, and is not being counted as a new resolution of that old conditional restriction.

## 7. A tail version retains the fixed head explicitly

The record in (RE3) includes ultraviolet widths. A useful version makes the contribution of any fixed earlier head explicit.

Fix \(L\ge1\) and put

\[
M_{a,L}(N)=\max_{L\le R\le N}H_R/R^a
\quad(N\ge2L).
\]

Let \(K^{<L}_N\) denote the positive part of the exact \(R\)-integral for \(K_N\) with \(0<R<L\). For \(N\ge2L\), it is bounded by one finite constant \(C_L\), because its entire interval is fixed and the factor \(e^{-1/(4R^2)}\) controls zero. The remaining part can be bounded exactly as in (RE13)–(RE14), now using \(M_{a,L}\); no ultraviolet absorption is needed:

\[
K_N\le C_L+
C_aM_{a,L}(N)^{1/a}H_N^{1-1/a}.
\tag{RE28}
\]

The last term also absorbs \(H_N/N\), since \(N\) belongs to the maximization interval. Substituting into \(H_N^2+NH_NK_N\ge c_0N^3\) gives the explicit two-channel statement

\[
c_0N^3
\le C'_a N M_{a,L}(N)^{1/a}H_N^{2-1/a}
+C_LNH_N.
\tag{RE29}
\]

If \(H_N/N^2\to0\), then for every fixed \(L\), the second term is at most \(c_0N^3/2\) at all sufficiently large \(N\), with the threshold permitted to depend on \(L\). Consequently

\[
H_N^{2a-1}M_{a,L}(N)\ge c_a' N^{2a}
\quad(N\ge N_1(L,a)).
\tag{RE30}
\]

The positive constant \(c_a'\) can be chosen independent of \(L\); only the tail threshold depends on the head. At \(a=3/2\), arbitrarily late small-amplitude minima therefore require arbitrarily late preceding quadratic amplitude records, under the stated \(H_N/N^2\to0\) condition.

If there is a sequence with \(H_N/N^{3/2}\to0\), the all-ratio sliding infrared comparison does imply \(H_N/N^2\to0\) on the full tail: its coefficient has a subsequence tending to zero, and all later coefficients are bounded by one fixed multiple of that subsequence value. This last deduction is the only use of the sliding comparison in this section. It is not needed for the main record theorem.

There is a strict version of the upper-to-lower power implication. For each fixed \(1<a\le2\),

\[
\boxed{
H_N=o(N^a)
\quad\Longrightarrow\quad
\frac{H_N}{N^{\,2a/(2a-1)}}\longrightarrow\infty.
}
\tag{RE31}
\]

Indeed the premise implies \(H_N/N^2\to0\), and
\(\varepsilon_L=\sup_{R\ge L}H_R/R^a\to0\). First fix \(L\) in (RE30), bound its record by \(\varepsilon_L\), and let \(N\to\infty\). Then let \(L\to\infty\). This gives a lower limit of \(H_N/N^{2a/(2a-1)}\) at least \(c_a'^{1/(2a-1)}\varepsilon_L^{-1/(2a-1)}\), which is arbitrarily large. The order of limits is explicit; no rate of the little-o term is asserted.

For \(a=2\), this mechanism is the already credited strict susceptibility refinement, expressed through the present record inequality. If \(H_N/N^2\) does not tend to zero, the all-ratio comparison forces that coefficient to have positive lower limit: otherwise a subsequence tending to zero would force the whole tail to zero. That alternative already gives \(H_N/N^{4/3}\to\infty\). Thus this recovers the old unconditional strict result; it is not counted again as a new theorem. The additional assertion in (RE31) is the dependence on a genuinely smaller upper exponent.

## 8. Scope and source record

The complete own-unit ENTRY.md and input/problem.md were read. The current batch-13 section of output/status.md was read in full, and the historical variance, DLR, entropy, and field-Hessian sections were inspected for possible overlap. The complete manuscripts read for the mathematical input and comparison boundary were:

* work/gaussian-radius-memory.md, especially GM5 and the complete derivation GM16–GM29, plus the earlier linear record bound GM37–GM41.
* work/variance-density-envelope.md, all sections, including the all-ratio comparison and complete-excursion proof.
* work/weighted-radial-moment-growth.md, all sections, including the preserved \(N^{4/3}\) susceptibility attribution.
* work/massive-green-covariance-boundary.md, all sections and its explicit listed-condition boundary.

These own-unit files are unchanged from commit 838bf2522e1695c77efdb9f81b54dd37334822e6 at the root investigator's current checkpoint 9996b6f663059cc14f1e9d1d6adf0dee2839449c. Their raw byte record accompanies this manuscript. A targeted source search found no existing statement of the sublinear record bound, the quadratic past-amplitude record, or the coupled inequality (RE26); this is a within-unit overlap check, not a literature-priority claim.

The present deduction uses the fully read own proof of the already adopted Duminil-Copin–Panis critical inequality. Its external location remains arXiv:2404.05700v2, Theorem 1.3(1.13); the complete primary theorem proof was not freshly reread by this branch in batch 14. The same distinction applies to the retained native infrared theorem. Web searches for recent correlation-asymptotic results were exploratory; no newly found theorem is an input here.

The massive-Green comparison has \(\alpha_-=\alpha_+=3/2\) and unbounded amplitude extrema. It remains compatible with (RE25), and nothing in this note proves that its amplitude cycle is impossible for the actual covariance. Equation (RE6) does establish a sharper actual-model relation between a trough and its preceding peak. A Cauchy estimate for the target centered primitive, with the correct unknown exponent, remains absent. The full-sequence non-Gaussian field, final OS properties, and Möbius covariance remain open.

No mathematical checker or numerical experiment was run. The proof consists of positive integral estimates, a compact maximization, and exact identities for the actual lattice variance.
