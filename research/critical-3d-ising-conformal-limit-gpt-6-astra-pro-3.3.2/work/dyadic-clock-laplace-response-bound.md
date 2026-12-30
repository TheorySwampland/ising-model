# A dyadic clock bound for the actual Laplace response

Unit Ising 3.3.2. Formation author: /root/inverse_loss_frontier.
Date: 2026-10-12 UTC. Status: unchanged author-v1 with completed independent review;
the [complete report and actual author acceptance](review-loss-relative-and-dyadic-full-source-laplace-comparisons.md) are preserved.
The original non-Gaussian conformal-limit problem remains open.

The coordinating investigator proposed summing Defect's positive clock
remainder, its dyadic derivative iteration, and the fourth-order
coefficient \(1/36\). This author checked the exact coefficients,
developed the bound by \(2B/3\) with the actual full transform, read
the complete finite real-source product proof, and supplied the fixed
summable-source and true-hole passages below. All these contributions
are formation. None supplies an independent review vote.

The new finite comparison retains a product of actual transforms at
smaller field amplitudes in the coupling derivative. It improves the
Gaussian-denominator payment from \(e^{Kt^4/24}\) to \(e^{Kt^4/36}\).
It also retains the stronger exact product before that relaxation.
Neither its positive factor nor the new lower bound on a deletion ratio
is a proof of the unrestricted unit-factor scalar inequality.

## 1. Finite definitions and conclusion

Let \(H\) be any finite free zero-field ferromagnetic Ising graph with
finite unordered-pair couplings \(J_e\ge0\). Let \(f_i\ge0\), and define
\[
 X_f=\sum_i f_i\sigma_i,\qquad
 L_J(t)=E_J e^{tX_f},\qquad V_J=E_JX_f^2,\qquad
 K_J=3V_J^2-E_JX_f^4,\qquad
 B_J(t)=\frac{t^2V_J}{2}-\log L_J(t).
 \tag{DY1}
\]
Every expectation is in the actual normalized zero-field law.
The fixed field is \(tf\), not a uniform field unless \(f\) is constant.
For a coupling coordinate \(e=\{a,b\}\), \(a\ne b\), put
\[
 \Xi_J(t)=
 \frac{\prod_{k=1}^{\infty}L_J(t/2^{k/2})}{L_J(t)}
 =\exp\!\left[B_J(t)-
                 \sum_{k=1}^{\infty}B_J(t/2^{k/2})\right].
 \tag{DY2}
\]
All products and sums in DY2 converge at every real \(t\).

**Theorem 1.** For every real \(t\),
\[
 \boxed{\quad
 0\le\partial_{J_e}L_J(t)
 \le\frac{t^2}{2}\partial_{J_e}V_J
                  \prod_{k=1}^{\infty}L_J(t/2^{k/2}),\qquad
 0\le\partial_{J_e}\log L_J(t)
 \le\frac{t^2}{2}\partial_{J_e}V_J\,\Xi_J(t).
 \quad}
 \tag{DY3}
\]
The derivative at a zero coupling is a right derivative; missing
edges can be included with coupling zero. The endpoints \(a,b\) may
coincide with source sites. Moreover,
\[
 \boxed{\quad
 0\le\log\Xi_J(t)\le\frac23 B_J(t)
                   \le\frac{K_Jt^4}{36}.
 \quad}
 \tag{DY4}
\]
Thus the same actual full transform supplies a stronger bound than
merely \(e^{B_J(t)}\). No assertion that \(B_J(t)\) is
coupling-monotone is needed.

The conclusions include arbitrary cycles, arbitrary finite support
size, repeated physical labels in every moment expansion, zero
coefficients and couplings, and disconnected graphs.
If \(f=0\) or \(t=0\), all derivative bounds are direct.
The proof concerns nonnegative \(f\); evenness handles negative \(t\)
and does not give a signed spatial-source theorem.

## 2. A positive clock remainder has an exact generating function

Use the complete Defect normalized-clock theorem and its all-order
residue-class identity. For a labeled list \(A\) of length \(2m\),
\(m\ge2\), write \(G_J(A)=E_J\prod_{\ell\in A}\sigma_{x_\ell}\).
Its identity (9) is
\[
 {\mathscr R}_J(A)
 =\frac12\sum_{\substack{\varnothing\ne B\subsetneq A\\|B|\ {\rm even}}}
                  G_J(B)G_J(A\setminus B)
       -(2^{m-1}-1)G_J(A).
 \qquad
 0\le{\mathscr R}_{J^0}(A)\le{\mathscr R}_{J^1}(A)
 \quad(0\le J^0\le J^1).
 \tag{DY5}
\]
The proof represents \(\mathscr R\) as a finite sum of normalized
two-replica clock characters selected by a residue class modulo four.
Its coefficients refer to labeled positions, even when physical
vertices repeat. This particular positive remainder is not a
higher Ursell cumulant.

Let \(\mu_{2m}(J)=E_JX_f^{2m}\), \(\mu_0=1\), and contract DY5 with
the nonnegative ordered source coefficients. The choice of a subset
of \(2q\) labeled positions contributes exactly
\(\binom{2m}{2q}\mu_{2q}\mu_{2m-2q}\). Thus
\[
 {\mathscr R}_{2m,J}(f)
 =\frac12\sum_{q=1}^{m-1}\binom{2m}{2q}
              \mu_{2q}(J)\mu_{2m-2q}(J)
       -(2^{m-1}-1)\mu_{2m}(J),
 \qquad
 {\mathscr R}_{2m,J}\ge0,\quad
 \partial_{J_e}{\mathscr R}_{2m,J}\ge0 .
 \tag{DY6}
\]
In particular \(\mathscr R_{4,J}=3V_J^2-\mu_4=K_J\).

Write \(W=\sum_i f_i\). Since \(|X_f|\le W\), all moment generating
series below converge absolutely, uniformly on compact real
\(t\)-intervals. The derivative of any spin moment in a coupling is
a covariance with \(\sigma_a\sigma_b\), of absolute value at most two.
The coefficients in DY6 therefore bound its contracted derivative
by a fixed constant times \(4^m W^{2m}\). Dividing by \((2m)!\)
makes the differentiated series absolutely convergent as well.

Sum DY6 with \(t^{2m}/(2m)!\). The first term sums to
\((L_J(t)-1)^2/2\). The second sums to
\(L_J(\sqrt2t)/2-L_J(t)+1/2\); the constant and quadratic
terms cancel exactly. Consequently
\[
 \boxed{\quad
 \sum_{m=2}^{\infty}
     \frac{t^{2m}}{(2m)!}{\mathscr R}_{2m,J}(f)
       =\frac{L_J(t)^2-L_J(\sqrt2t)}2 .
 \quad}
 \tag{DY7}
\]
This is an identity of actual normalized transforms.
Every coefficient on the left is nonnegative and
coupling-monotone. Differentiating and then replacing \(t\) by
\(t/\sqrt2\) gives, with \(D_e(t)=\partial_{J_e}L_J(t)\),
\[
 0\le D_e(t)
 \le 2L_J(t/\sqrt2)D_e(t/\sqrt2).
 \tag{DY8}
\]
The lower sign is ordinary GKS applied to the even moment series.
There is no derivative of a bare unnormalized partition function.

Iterate DY8 \(n\) times:
\[
 D_e(t)\le
 2^nD_e(t/2^{n/2})
          \prod_{k=1}^nL_J(t/2^{k/2}).
 \tag{DY9}
\]
Finite analyticity at zero and spin flip give
\(D_e(s)=s^2\partial_{J_e}V_J/2+O(s^4)\).
Also the ordinary Wick bound gives
\(0\le\log L_J(s)\le s^2V_J/2\).
Therefore
\[
 2^nD_e(t/2^{n/2})\longrightarrow
                    \frac{t^2}{2}\partial_{J_e}V_J,\qquad
 \sum_{k=1}^{\infty}\log L_J(t/2^{k/2})
                      \le\frac{t^2V_J}{2}.
 \tag{DY10}
\]
Take \(n\to\infty\) in DY9 and divide by the true \(L_J(t)>0\).
This proves DY2--3. No division by \(\partial_{J_e}V_J\) occurs;
the case where that derivative is zero is included.

## 3. The finite positive-real-source product

The product needed for DY4 is valid for arbitrary strictly positive
real \(f_i\), with no rationality or integer-multiplicity restriction.
The complete P336 MR manuscript was freshly retrieved and read;
its Lemma 2.1 supplies the following finite proof, reproduced here
to specify the exact analytic input.

A multiaffine polynomial
\(F(z_1,z_2)=a+bz_1+cz_2+dz_1z_2\) nonzero in the open bidisk
satisfies \(|a+bz_1|\ge|c+dz_1|\) for \(|z_1|<1\).
Integrate its square on \(|z_1|=\rho<1\), repeat with the variables
interchanged, add, and let \(\rho\uparrow1\).
This gives \(|a|\ge|d|\), with \(a\ne0\).
Hence its contraction \(a+dz\) is nonzero for \(|z|<1\).
With all other variables fixed in their open disks, this argument
also proves the multivariate contraction statement.

For an edge, \(q=e^{-2J_e}\in(0,1]\) and
\(1+q(z_1+z_2)+z_1z_2\) is nonzero in the bidisk:
\[
 |1+qz_1|^2-|q+z_1|^2
       =(1-q^2)(1-|z_1|^2)\ge0,\qquad 1+qz_1\ne0 .
\]
Multiply these factors in distinct edge-incidence variables.
Contract all incidence variables of each physical vertex; this
retains precisely the assignments where its incidence spins agree.
An isolated vertex contributes \(1+z_i\).
Up to a positive constant, the result is the actual Ising fugacity
partition polynomial, nonzero when every \(|z_i|<1\).
For complex \(t\) with \(\Re t>0\), substitute \(z_i=e^{-2tf_i}\).
Every modulus is strictly below one, so the field partition has
no zero there. Spin flip supplies the opposite half-plane.
As \(L_J(0)=1\), all zeros are nonzero and imaginary.

The bounded finite spin sum has
\(|L_J(t)|\le e^{W|t|}\), so its entire order is at most one.
The standard Hadamard factorization, pairing the zeros \(iy_j\)
and \(-iy_j\), gives
\[
 L_J(t)=\prod_j(1+\gamma_jt^2),\qquad
 \gamma_j=y_j^{-2}>0,\qquad
 \sum_j\gamma_j<\infty,\qquad
 V_J=2\sum_j\gamma_j,\qquad
 K_J=12\sum_j\gamma_j^2 .
 \tag{DY11}
\]
Multiplicities are retained. In the genus-one factorization the
remaining factor is \(e^{a+bt}\); evenness forces \(b=0\), and
\(L_J(0)=1\) removes the constant. Order at most one excludes a
quadratic Gaussian exponential factor. The product converges locally
uniformly. A nonzero positive source has positive variance by GKS,
so it cannot have an empty zero set and constant transform.

Hadamard factorization is the standard analytic theorem used here;
the finite disk argument and exact real-weight substitution above
are the directly checked Lee--Yang portion. This is not an assertion
that an arbitrary scaling-limit transform has no Gaussian factor.

If some coefficients vanish, replace \(f_i\) on this same finite graph
by \(f_i+\varepsilon\), prove the inequalities for \(\varepsilon>0\),
and let \(\varepsilon\downarrow0\).
Every finite moment, transform, coupling derivative and the product
DY2 are continuous in this limit. Uniform convergence of the product
follows from the bound in DY10 with the common bound on \(\sum_i f_i\).
No individual zero needs to be tracked in that passage.

## 4. The exact positive error and its sharper scalar bounds

For \(z\ge0\), set \(b(z)=z-\log(1+z)\).
Equation DY11 gives
\[
 B_J(t)=\sum_j b(\gamma_jt^2),\qquad
 H_J(t):=\log\Xi_J(t)
 =\sum_j h(\gamma_jt^2),\qquad
 h(z)=b(z)-\sum_{k=1}^{\infty}b(z/2^k).
 \tag{DY12}
\]
All rearrangements are legitimate:
\(0\le b(z)\le z^2/2\) and
\(\sum_j\gamma_j^2<\infty\) dominate each \(j\)-sum, while
\(\sum_{k\ge1}4^{-k}=1/3\) dominates the smaller-amplitude sums.
The expression for \(H_J\) follows first by differences of these
finite absolutely summable quantities.

The elementary identity
\[
 b(z)-2b(z/2)
   =\log\!\left(1+\frac{z^2}{4(1+z)}\right)
\]
implies \(h(z)-h(z/2)=b(z)-2b(z/2)\).
Iterate this equality. The remainder \(h(z/2^N)\) tends to zero
because \(|h(s)|\le 2s^2/3\). Hence
\[
 \boxed{\quad
 h(z)=\sum_{n=0}^{\infty}
       \log\!\left(1+
          \frac{z^2}{4\,4^n(1+z/2^n)}\right)
       \ge0,\qquad h(z)\le \frac{z^2}{3}.
 \quad}
 \tag{DY13}
\]
For the upper bound, use \(\log(1+x)\le x\), drop only the
positive denominator \(1+z/2^n\ge1\), and sum
\(\sum_{n\ge0}4^{-n}=4/3\). This proves directly
\(0\le H_J(t)\le K_Jt^4/36\).

A stronger retained-transform estimate follows from
\[
 b(sz)=s^2\int_0^z\frac{v}{1+sv}\,dv
           \ge s^2 b(z)\qquad(0\le s\le1).
\]
Take \(s=2^{-k}\), sum in \(j\) and then in \(k\), and obtain
\[
 B_J(t/2^{k/2})\ge4^{-k}B_J(t),\qquad
 \sum_{k\ge1}B_J(t/2^{k/2})\ge\frac13B_J(t),\qquad
 H_J(t)\le\frac23B_J(t)\le\frac{K_Jt^4}{36}.
 \tag{DY14}
\]
This proves all of DY4.

For each fixed nonzero finite positive source,
\(h(z)/z^2\to1/3\) as \(z\downarrow0\).
The domination in DY13 then gives
\[
 \lim_{t\to0}\frac{H_J(t)}{K_Jt^4}=\frac1{36}.
\]
Thus \(1/36\) cannot be reduced in a bound of this precise form for
the dyadic error \(H_J\). This is not an optimality claim for the
actual coupling derivative or the full-hole inequality.
Moreover \(h(z)>0\) for \(z>0\); thus \(\Xi_J(t)>1\) at nonzero
\(t\) for such a source. The dyadic estimate itself does not remove
the normalization factor.

## 5. An actual full-hole consequence, with its source cost retained

For any deterministic \(C\subseteq H\), let \(D=H\setminus C\)
be the induced free complement, and set
\[
 \Delta_C=V_H(f)-V_D(f_D),\qquad
 a_C=\sum_{i\in C}f_i^2 .
\]
Cut every coupling with at least one endpoint in \(C\), including
all internal \(C\) edges, while retaining all vertices.
The cut graph has
\(V_0=V_D+a_C\) and
\(L_0(t)=L_D(tf_D)\prod_{i\in C}\cosh(tf_i)\).
Restore the cut couplings along a finite nonnegative path.
The \(m=2\) case of Defect's ordered Wick theorem gives
\(K_v(f)\le K_H(f)\); it is exactly fourth-deficit monotonicity.
Sum DY3 in the nonnegative edge velocities, use DY4 at each
intermediate graph, and integrate the increasing variance.
Finally use \(\log\cosh(tf_i)\le t^2f_i^2/2\) on the isolated sources.
Both increments are nonnegative by GKS. The result is
\[
 \boxed{\quad
 0\le\log\frac{L_H(tf)}{L_D(tf_D)}
 \le\frac{t^2}{2}
       \left[a_C+e^{K_H(f)t^4/36}(\Delta_C-a_C)\right]
 \le\frac{t^2}{2}e^{K_H(f)t^4/36}\Delta_C .
 \quad}
 \tag{DY15}
\]
The source increment is exactly paid by its variance \(a_C\);
the restored-interaction variance is \(\Delta_C-a_C\ge0\).
There is no interpolation on a hole marginal or conditioned spin law,
and no replacement of the true full denominator.

The previously available direct raw Wick-increment difference and its
full-transform ratio lower bound are unaffected. DY15 changes the
coupling-path cost by retaining the positive clock remainder before
relaxing it to a Gaussian pairing bound.
It does not prove that \(B_H(t)\ge B_D(t)\).

## 6. Fixed summable-source infinite passage

The fixed-parameter results hold on any countable locally finite
graph with finite nonnegative pair couplings, in its zero-field free
state, for every fixed \(f\in\ell^1\), \(f\ge0\).
DY3 concerns a fixed edge or a finite nonnegative combination of
edge derivatives. DY15 concerns any fixed hole \(C\), finite or infinite.

First construct the free states in increasing finite induced graphs:
fixed even spin moments increase and are bounded by one by GKS;
odd moments vanish. Their finite Walsh probabilities converge
consistently, independently of the cofinal exhaustion.
For \(|X_f|\le W=\sum_i f_i\), a finite source cutoff with tail \(q\)
changes the \(k\)-th power by at most \(kW^{k-1}q\) and the transform
on a bounded real \(t\)-interval by at most \(|t|e^{|t|W}q\).
Thus all fixed moments and transforms pass by first fixing that
finite source support and then decreasing its deterministic tail.

For a single edge \(e=\{a,b\}\), the actual limiting local coupling
perturbation is the bounded tilt
\[
 E_{J+v1_e}F
 =\frac{E_J[F e^{v\sigma_a\sigma_b}]}
        {E_J e^{v\sigma_a\sigma_b}},\qquad
 \partial_{J_e}L_J(t)
       =\operatorname{Cov}_J(e^{tX_f},\sigma_a\sigma_b),\qquad
 \partial_{J_e}V_J
       =\operatorname{Cov}_J(X_f^2,\sigma_a\sigma_b).
 \tag{DY16}
\]
The identity follows by passing the exact finite-volume tilt for
bounded cylinder functions and then the deterministic source tails.
It holds on every finite admissible interval of \(v\); the derivative
at a zero original coupling is taken to the right.
It does not assume differentiability in infinitely many couplings.

These bounded covariance formulas pass DY3 from the finite graphs.
The product in DY2 passes uniformly on compact real \(t\)-intervals:
its logarithmic tail is at most
\(t^2W^2\sum_{k>N}2^{-k}/2\), uniformly in the containing graph.
For its error representation, the finite inequality
\(K\le2V^2\le2W^4\) and the bound
\(B(s)\le Ks^4/24\) uniformly dominate the remaining \(B\)-tail.
Consequently DY2--4, including the actual \(2B/3\) bound,
pass without an infinite zero product.

For the hole result, apply DY15 to \(H_n\) and
\(D_n=H_n\setminus(C\cap H_n)\).
The second sequence exhausts the actual induced graph \(D=H\setminus C\),
even when \(C\) is infinite. The source-tail argument passes
\(V_H,V_D,K_H,a_C,L_H,L_D\).
Zero-field spin flip gives \(L_H,L_D\ge1\), so logarithms pass.
This proves DY15 for that fixed infinite graph and hole.
No infinite cut-edge interpolation is invoked.
At \(J_e=\beta j_e\), these are fixed finite-\(\beta\) free-state
statements, not merely subcritical assertions.

## 7. The unchanged original susceptibility row

For the nearest-neighbor cubic model and real \(R\ge1\), retain
\[
 \begin{gathered}
 w_R(x)=e^{-|x|^2/(2R^2)},\quad W_R=\sum_xw_R(x),\quad
 C_R=E_{\beta_c}^{\rm f}X_{w_R}^2,\quad
 \lambda_R=C_R/W_R,\quad
 \beta=\beta_R(s)=\beta_c-\frac{s}{6\lambda_R}>0,\quad s>0,\\
 \epsilon=\frac{K_\beta(w_R)}{2C_R^2},\qquad
 r(\mathcal C)=\frac{\Delta_{\beta,\mathcal C}(w_R)}{C_R},\qquad
 \alpha(\mathcal C)=\frac{\sum_{x\in\mathcal C}w_R(x)^2}{C_R},\\
 \nu(F)=\frac1{\lambda_R}\sum_yG_\beta(0,y)
       E_\beta^{\varnothing,\{0\}\triangle\{y\}}F(\mathcal C),
 \qquad D_\chi=\nu(1)=\frac{\chi_\beta}{\lambda_R}.
 \end{gathered}
 \tag{DY17}
\]
The currents are exactly the independent original zero-field vacuum
and sourced currents with their actual factorial weights and source
normalizers. The component \(\mathcal C\) is their complete positive
union component rooted at zero; positive even counts and the physical
root for \(y=0\) remain. Each complement is the genuine full induced
free graph. The field and every current/hole quantity use the same
\(\beta_R(s)<\beta_c\); \(C_R\) remains critical.

Let
\(S_{\rm loc}(u)=\lambda_R^{-1}\sum_y
 \operatorname{Cov}_{\beta,\,uw_R/\sqrt{C_R}}(\sigma_0,\sigma_y)\),
with \(u>0\).
At each fixed \(R,s,u\), EFNR14 and its complete-component passage
EFNR18--20 give exactly
\(S_{\rm loc}(u)=\nu({\cal R}_{uw_R/\sqrt{C_R}}^2)\).
The field is summable, so its spin law is the actual bounded tilt
of the prescribed free state. The whole component converges in total
variation on finite vertex sets at this fixed strictly subcritical
\(\beta\); the actual ratios are bounded by one and the endpoint
sum is dominated by the summable \(G_\beta(0,y)\).
This is the same fixed-parameter passage as in EFNR, not an
infinite partition derivative or a changed endpoint prior.

Apply DY15 with \(t=u/\sqrt{C_R}\). The improved exponent is exactly
\(K_\beta t^4/36=\epsilon u^4/18\). For every \(\eta>0\), this gives
\[
 \boxed{\quad
 {\cal R}_{uw_R/\sqrt{C_R}}(\mathcal C)^2
 \ge \exp\!\left[-u^2
       \{\alpha+e^{\epsilon u^4/18}(r-\alpha)\}\right]
 \ge e^{-u^2r e^{\epsilon u^4/18}},\qquad
 \nu(r\le\eta)\le e^{u^2\eta e^{\epsilon u^4/18}}S_{\rm loc}(u).
 \quad}
 \tag{DY18}
\]
These are lower ratio bounds and an upper small-loss certificate
in terms of the true localized-field covariance row.
In probability notation the right side of the small-loss inequality
is divided by \(D_\chi\), exactly as its left side is.

For any fixed \(T>0\), the constant-error regime is
\[
 \eta_T^{\rm dyad}
   =e^{-T}\sqrt{\frac{\epsilon}{18T}},\qquad
 u_\eta=e^{-T/2}\eta^{-1/2},\qquad
 \eta\ge\eta_T^{\rm dyad}
 \ \Longrightarrow\
 \frac{\epsilon u_\eta^4}{18}\le T,\quad
 \nu(r\le\eta)\le e\,S_{\rm loc}(u_\eta).
 \tag{DY19}
\]
It has the same order \(\eta\asymp\sqrt\epsilon\) as the preceding
fourth-budget comparison. The coefficient improves; the unresolved
very small-loss sector does not disappear.

For clarity, the original inverse moment has the unchanged identity
and resulting certificate
\[
 \begin{split}
 {\cal J}_R(s):=\nu(r^{-1/2})
 &=D_\chi+\frac12\int_{C_R^{-1}}^1
                       \eta^{-3/2}\nu(r\le\eta)\,d\eta\\
 &\le D_\chi+\frac12\int_{C_R^{-1}}^1\eta^{-3/2}
      \min\{D_\chi,\,
             e^{u(\eta)^2\eta e^{\epsilon u(\eta)^4/18}}
                         S_{\rm loc}(u(\eta))\}\,d\eta .
 \end{split}
 \tag{DY20}
\]
Here \(C_R^{-1}\le r\le1\) follows from the physical root and GKS;
\(u(\eta)>0\) may be a finite measurable choice.
No sufficient upper estimate on \(S_{\rm loc}\) is proved.
Replacing it by its known bound \(D_\chi\) returns only
\({\cal J}\le\sqrt{C_R}D_\chi\).
This localized covariance row is not the integrated homogeneous
magnetization response in M/LNR. No field-ordering step replaces
one by the other in the upper certificate.

## 8. Source boundary, comparison and remaining task

All source objects below were read in full. The two Defect raw
proofs have their original bytes, including the literal CR in the
clock source. The all-even raw body was also completely reread,
all 305 LF, for this successor. The new GFR and P336 MR snapshots
were fetched at the exact pins in the table and read in full.
Their other conclusions are context and are not imported here.

| Direct object | Immutable commit | Bytes / LF | Git blob |
|---|---|---:|---|
| Defect work/signed-energy-product.md | 070dcdf05c3784093e896738009e50a0c6670f56 | 11241 / 303 | 4b31d0e121b4678328a042b8ca4518afc62bb4b0 |
| Defect work/wick-increment-comparison.md | 070dcdf05c3784093e896738009e50a0c6670f56 | 17165 / 305 | 8adf595f9eb316e9908855e0260afdfddfed08c1 |
| Own work/log-normalizer-inverse-deletion-loss.md | 070dcdf05c3784093e896738009e50a0c6670f56 | 12659 / 197 | cb700ef91476b08e23c8a2c00dae50aa509c39f6 |
| Own work/gaussian-field-removal.md | 075aeab9bfbb1950695337fe09aac18f0d47a174 | 20041 / 335 | 3d1a322c706a5cc1312ffdc0bdc0dca8a5178f29 |
| P336 work/batch15-spatial-magnetic-response.md | bc175f5bff3d515466877fba44e8a886c1953bf3 | 24531 / 398 | 656b67288e43c8fc86d6941276f735e669c8e25b |
| Own work/exterior-field-normalizer-loss-and-subcritical-response.md | 388e0d5856a451fe6857237ffcade012a7a1a895 | 25009 / 333 | 33db3c7b16e49cdc48149081f70bf2f6e1fd7d93 |

The actual source links are the
[Defect clock proof](https://github.com/TheorySwampland/ising-model/blob/070dcdf05c3784093e896738009e50a0c6670f56/research/critical-3d-ising-conformal-limit-defect/work/signed-energy-product.md),
[Defect all-even proof](https://github.com/TheorySwampland/ising-model/blob/070dcdf05c3784093e896738009e50a0c6670f56/research/critical-3d-ising-conformal-limit-defect/work/wick-increment-comparison.md),
[LNR](https://github.com/TheorySwampland/ising-model/blob/070dcdf05c3784093e896738009e50a0c6670f56/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/log-normalizer-inverse-deletion-loss.md),
[GFR](https://github.com/TheorySwampland/ising-model/blob/075aeab9bfbb1950695337fe09aac18f0d47a174/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/gaussian-field-removal.md),
[P336 MR](https://github.com/TheorySwampland/ising-model/blob/bc175f5bff3d515466877fba44e8a886c1953bf3/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/batch15-spatial-magnetic-response.md),
and [EFNR](https://github.com/TheorySwampland/ising-model/blob/388e0d5856a451fe6857237ffcade012a7a1a895/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/exterior-field-normalizer-loss-and-subcritical-response.md).

DY5 is the existing normalized positive clock identity itself.
The deduction here is its exact entire generating function, the
iterated actual coupling derivative, the retained dyadic normalization,
and the sharper scalar/full-hole payments.
The finite positive-real-source product is the classical
Lee--Yang/Asano argument explicitly proved in MR, followed by standard
Hadamard factorization. No integer approximation to the real Gaussian
weights, selected-zero motion theorem, or general higher-Ursell
coupling monotonicity is used.

Own M, D, EFNR and HF were completely reread for the separate full-source
predecessor immediately before this work. HF18--20 already pay raw
moment/entire-transform differences by the all-even Wick increment;
they do not contain the normalized dyadic derivative above.
The separately frozen predecessor manuscript is not used as an
unreviewed theorem: the cut/source proof, infinite passage, and
actual-row consequences needed here are given in full.
These are bounded direct-source distinctions, not an exhaustive
priority search over the repository.

The same \(\beta_R(s)\), original critical \(C_R\), full Gaussian
source, total row mass \(D_\chi=\chi_\beta/\lambda_R\), complete
positive-current component, and actual full-hole denominator are
retained. No event-filtered or weighted-kernel PSD assertion is used.
No mathematical program, simulation, symbolic calculation or numerical
scan was executed for this derivation. Source/file scripts only
retrieved and identified text.

The missing original-model work is still an upper control of the
actual small-loss sector or of the localized response strong enough
for DY20, including its bottom interval. The dyadic factor is strictly
positive and its improved fourth-order coefficient does not pay that
scale estimate. No Binder floor, non-Gaussian continuum law, fixed
power, full-mesh uniqueness, or conformal covariance follows.
