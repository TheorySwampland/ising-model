# Independent review of the contact-count entropy reduction

Research date: 2026-10-08. Unit: Ising 3.3.1.
Reviewer: survey_geometry, independently of the coordinating author
of the reviewed manuscript.

**Verdict: PASS for C1–C16, with the original-model and conditional
scope stated in the author text. No author revision is required.**
I read the complete [author proof](contact-count-entropy-reduction.md)
and independently recomputed the pushforward identities, finite
examples, entropy cutoff, reflected constants and path-removal
argument. This review binds to author SHA256
fda163cd35608b1210c6dc3707f2fad60a85316867756c636e55455fcbb4f500,
Git blob 8379eadfc3330b215ed8f063ff2614a8b74eef64.

The inherited inputs are the original source/support law, plane
Laplace bound, localization and reflected horizon comparison in
[HE](horizon-entropy-clearing-criterion.md), and the all-space finite
induced-path entropy bound in [IP](induced-path-likelihood-budget.md).
The remaining count-entropy premise is not proved.

## 1. Fixed profiles and exact entropy projection

C1 retains HE1's fixed nonzero nonnegative smooth profiles in the
prescribed opposite blocks, the original critical free state, the
selected integer radii, original bulk defect and unchanged rate.
The integer \(L\ge8\) is fixed before the selected-radius limit.
The source and its normalization do not vary with a component.

Every \(Q_p\) record has a marked plane endpoint, including the
diagonal source sector. Thus \(q\) is a probability on the finite
alphabet \(1,\ldots,K\). The bulk positive-contact pushforward has
mass \(m\le1\); its zero-contact mass remains outside this alphabet.
Support absolute continuity gives \(\mu_k=0\) whenever \(q_k=0\).
Summing within a count fiber proves C2 exactly:

\[
\ell_{\rm count}(M)=E_{Q_p}[L_{\rm support}\mid M].
\]

At fixed radius, finiteness of the alphabet and absolute continuity
make count entropy finite, even when support entropy is infinite.
This does not bound it uniformly in radius.

The function \(\phi(s)=s\log_+s\) is convex and nondecreasing:
its derivative jumps from zero to one at 1, then increases.
Conditional Jensen proves C4 with an extended infinite right side.
For C5 the difference from signed entropy is

\[
H_{\rm count}-J
 =\sum_{\ell_{\rm count}(k)<1}
       q_k[-\ell_{\rm count}(k)\log\ell_{\rm count}(k)]
 \in[0,1/e].
\]

Factoring out \(m\) proves
\(J=mD(\mu/m\Vert q)+m\log m\) when \(m>0\).
The normalized-KL interpretation requires \(m\) bounded below;
localization supplies this for sufficiently large fixed \(L\), as
the author states. It does not renormalize the clearing calculation.

## 2. Cutoff, singleton bound and scalar nonimplication

For \(B>1\), the finite-alphabet split gives

\[
E_{Q_{uv}}e^{-tX}
\le Q_{uv}(M=0)+H_{\rm count}/\log B+B\,E_{Q_p}e^{-tX}.
\]

Insert localization and the original plane estimate
\(E_{Q_p}e^{-tX}\le c/(c+t)\), \(c\le32L\), then choose
\(B=\sqrt{1+t/(32L)}\). This gives C6 with precisely its factor 2.
Subsequent HE6 and HE24 arguments use this Laplace bound, not the
complete support density, so C7 is a valid weaker sufficient premise.
At \(T_R=\delta_R^{-1/336}\), the logarithmic denominator is
asymptotic to \(\log(1/\delta_R)/336\) for each fixed \(L\).
All free-volume, selected-radius and finally \(L\)-limits retain
the original order.

The finite-path example is correctly normalized. Both count laws
have \(M=1\), while the whole-support likelihood is \(t^{-2\ell}\).
Thus support entropy diverges with count entropy zero in the same
finite ferromagnet. It is not a critical-cubic counterexample.

For C8, the singleton support \(\{z\}\) can only use the marked
diagonal \(z,z\). Its internal weight and plane source coefficient
are one, giving exactly \(Z_{H\setminus z}^2/(V_pZ_H^2)\).
With \(Z_H=2^{-|H|}Z_H^{\rm spin}\), summing over the spin at \(z\)
gives

\[
\frac{Z_H}{Z_{H\setminus z}}
 =E_{H\setminus z}\cosh\!\left(\beta\sum_{y\sim z}\sigma_y\right)
 \le\cosh(6\beta).
\]

There is no extra factor two. The degree bound also holds near a
finite free boundary. Summing disjoint singleton events and then
taking the fixed-radius original-state limit gives C8.
\(V_p\le C_LR^4h\), \(|\Pi_{LR}|\asymp_LR^2\) and
\(a_R\asymp(R^2h)^{-1}\) imply \(q_1\ge c_La_R\), hence C9.
These bounds do not control the bulk mass \(\mu_1\).

C10–C11 also check directly. Upward rounding of a uniform variable
gives the first Laplace bound; the second is equivalent to
\(\tanh(t/2)\le t/2\). The negative moment is the right Riemann sum
for the decreasing integrable function \(x^{-r}\), \(0<r<1\).
The \(n\)-state alphabet fits within the available \(O(R^2)=O(n^4)\)
capacity. For sufficiently large \(n\), the two positive bulk
densities \(\theta n,(1-\theta)n\) exceed one, so C11's entropy
formula is exact. Its horizon and small-count exponent are
\(T_R=n^{1/112}\) and \(T_RX=n^{-111/112}\), respectively.

Assigning the same abstract count at each height makes every
translated \(L^2\) difference zero. Thus the example satisfies the
listed scalar estimates while failing clearing and the sublogarithmic
entropy rate. It does not impose the unlisted Ising/current identities,
exactly as its stated scope requires. No actual-model counterexample
is inferred.

## 3. Reflected constants in C12–C13

HE24 and the fixed-patch horizon error imply, with the author's
\(d=\log(1+T_R/(32L))\), \(z=(1+T_R/(32L))^{-1/2}\),

\[
\Delta_R
\le \frac{C_R}{V_R}
       \left(\frac{C}{L}+\frac{2H_{\rm count}}d+z\right)
       +\frac{C_L}{2}\delta_R^{1/42}
\le \frac{C}{2L}+\frac{H_{\rm count}}d+\frac z2
       +\frac{C_L}{2}\delta_R^{1/42}.
\]

Rearrangement and \(H_{\rm count}\ge0\) prove C12. The \(1/2\)
comparison and the 2 in C6 leave coefficient one in front of
\(H_{\rm count}/d\). No entropy premise has entered.
On a branch \(\delta_R\to0\), \(d/\log(1/\delta_R)\to1/336\)
and the other errors vanish at fixed \(L\). This proves C13.
For \(L\ge C/\eta\), the bracket is at least \(\eta/2\), giving
\(\eta/672\). A positive upper limit of the Schur deficit justifies
the corresponding positive-deficit subsequence, not every branch.

## 4. Path removal with the unchanged reference count law

The conditional expectation of \(L_{\rm support}1_A\) given \(M\)
is precisely \(\ell_{\rm path}\). Since \(\phi(0)=0\), Jensen gives

\[
E_q\phi(\ell_{\rm path})
 \le E_{Q_p}\phi(L_{\rm support}1_A)
 =E_{Q_p}[L_{\rm support}\log_+L_{\rm support};A].
\]

IP10 covers every finite induced path with positive bulk weight
and queried contact over all space and lengths, so it applies to
this exact event. There is no residual spatial-cutoff assumption.

For \(a,b\ge0\), convexity and the elementary logarithm bound give

\[
\phi(a+b)\le\tfrac12\phi(2a)+\tfrac12\phi(2b)
 \le\phi(a)+\phi(b)+(a+b)\log2,
\qquad \phi(b)\le\phi(a+b).
\]

With \(a=\ell_{\rm path}\), \(b=\ell_{\rm rest}\), their integrated
sum is the original positive-contact bulk mass, at most one.
This proves C15 with the additive \(\log2\). Entropy is not asserted
to decompose additively. Since \(H_{\rm path,count}\to0\) and
\(\log(1/\delta_R)\to\infty\), division proves both directions of C16.

Keeping the original denominator \(q_k\) is essential. Conditioning
the reference law on non-path supports would give another quantity
and an uncontrolled additional factor; no such operation is used.
By inherited almost-sure finiteness, a remaining positive-density
connected induced support is either a branched tree or has an
induced cycle. This concerns the graph induced by the vertex support:
an induced chord may put a record in the remaining class even if
its actually occupied current edges form a path. Supports with
missing bulk weight or no queried contact contribute zero.

## 5. Certification boundaries

I read back HE, including HE1–3, HE8, HE13, HE22 and the complete
reflected HE23–24 comparison. Its SHA256 is
64257b47f744204d96c1f057ea8bc0cbebb5589f135a998bf77fcd3e6fcabe8a.
The previous independent HE audit remains the certification of
its longer inherited current/spatial chain; no fresh audit of that
entire chain is claimed here.

The final IP input has SHA256
af43b5735ddc17dd31dc24946c71ff91ca708e9f82f2e3c48b21c2e0e98847ac,
Git blob 67f769c0e42446e0d7588eb2cda35a109cc77cef.
I read its finite/infinite-normalization clarification. I contributed
the earlier path proof, so this count review does not purport to be
an independent audit of that separate theorem; its own non-author
review is the appropriate record. C14–C16's new use of IP10 was
recomputed independently of this count manuscript's author.

No numerical experiment was needed or substituted for these proofs.
The new sufficient condition genuinely needs only count entropy,
and its unresolved entropy rate can omit every finite induced path.
The remaining rate, positive physical fourth defect, original
fixed-power full law and conformal covariance are still unproved.
