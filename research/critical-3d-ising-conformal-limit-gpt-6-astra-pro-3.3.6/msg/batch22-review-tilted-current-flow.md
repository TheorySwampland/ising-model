# Complete independent review of TF22: positive-field current tilt and exterior response flow

Reviewer: /root/peer_survey_early. Unit Ising 3.3.6. Date: 2026-10-12 UTC.

## Verdict and exact review object

**PASS. No mandatory mathematical, source-attribution or scope correction is requested.**

This verdict covers the complete frozen author manuscript, all TF1–37, its unnumbered endpoint-escape observation, all thermodynamic and improper-integral passages, the formation/source/role text, and the final finite-check scope. It does not certify the unresolved original non-Gaussian conformal-limit problem.

The exact author file is /workspace/scratch/99a2c69f634e/tilted-flow-investigation/tilted-current-flow.md:

- 30,087 UTF-8 bytes; 564 LF.
- SHA256: 9fd0e312fa63b6a961a0015a1f816aba0666b416d01b5642a90de6deac30306d.

The complete checker and author output were also read and bound:

| Object | Bytes / LF | SHA256 |
|---|---|---|
| check-tilted-current-flow.py | 8,259 / 222 | fa760d48bc8ec152804f3b051192455e571e6549d90fd722dae1d248b3ddd2b1 |
| check-tilted-current-flow.json | 818 / 31 | 3402f9d2242ec044aeb2cea9e988488c38df3d4569805a3d58ff7f9353022c8c |
| source-cl.md | 19,551 / 264 | 1ceb2633489d803b51d8c53e9caa87cbfb57b255fd8c19856cef75ebd5da4b49 |
| author-freeze.json | Complete manifest read | fbec6f8b985c1d699c36fbd3858067307642957dbca1a5e555170ad0f1832d65 |

The independent execution record is in tilted-flow-review/check-run/. The checker was copied byte-for-byte there, so execution did not rewrite the author's output or any frozen author input. Its independently generated output has exactly the same SHA256 as the author's output above.

## RTF1. Independence and actual source reading

This reviewer did not propose, derive, repair, check or edit TF22 before its freeze. The coordinator/root and /root/peer_survey_recent developed TF22. Their development checks do not count as independent votes. Before receiving the frozen candidate, this reviewer only read already published or frozen antecedents and reported their exact source scopes. The separate pre-freeze-source-intake.md records that preparation and is not an earlier review verdict.

The reviewer contributed the cavity identity, fixed-hole residual and related development checks to the preceding HC manuscript. This role is disclosed: the present review is independent of the new TF22 development, not an independent recertification of HC. The reviewer also contributed to B20 FC and cannot independently review that ancestor. The separately completed OC21 nonauthor review remains a different frozen review.

The following sources were actually read:

- Complete P333 CL main and complete paired review, fetched through the GitHub plugin at 7ba29d5ef91d706ed84c3a845880e4b312dd9a67. Their Git blobs are respectively 6de5d42da401a98627380983940f6c155f04f3a8 and b627cbcc5c6929e40e0e17b783f4649cec4d69f9. The author's source-cl.md independently hashes to the same main Git blob. The earlier HP paper/note behind CL is received through CL's explicit proof and scope here; no fresh whole-HP reading is claimed.
- Complete P332 ZCC and EFNR mains at that same fixed commit, Git blobs 8eb785064936b2f29383ca6025a00cf3a0e805c0 and 33db3c7b16e49cdc48149081f70bf2f6e1fd7d93. Long display truncations were recovered by complementary direct ranges. Their paired reviews and primary ancestors are not counted as newly fully read in this TF preparation.
- Complete P339 SFR main at the same commit, Git blob fbbf83d0c3a8588b92fc46051f74888a8629f34d. The separately bounded PFNC Section 5 and CC definitions/Sections 6–7 readings remain bounded, as recorded in the preparation file. They are overlap/scope checks, not extra assumptions for TF22.
- The retained HC author body and the precise HC15–22 passage were read during earlier development and freshly reread for source scope. The canonical file and the actual source retrieved at the TF22-cited commit 2b3be30e2139654fd5ad7ad4953d7534b76b66e0 have Git blob 137b95a519c5ab9e2160ebd3b5ed01cb03987e79. The local canonical body has SHA256 673825db494a836fbbb9534de19146b6c1e8d01cde2fc287bc4a9a070682ae02, identical to the supplied HC freeze.
- Complete P339 MUI main was freshly read locally during this review; its computed Git blob 0a1135e79c96f6b0859bdb82bb437781ea438e78 matches the pinned source listed by the author. Its physical field convention, finite GKS/GHS transfer proof, MU3/MU23 gate and scope were checked. Its reading of AF, Panis, TMI and other primary ancestors is not inherited as this reviewer's fresh full reading.

The finite GKS/GHS contracts, critical zero-field continuity/uniqueness and zero-field susceptibility divergence retain their stated credited scope. No unaudited high-dimensional magnetic upper bound, critical exponent, Binder floor or full-edge current convergence is imported.

## RTF2. TF1–5 retain the raw and normalized ratios

The normalized spin partition carries the factor \(2^{-|H|}\). At zero field it is the sourceless physical current partition. If every edge touching C is removed, the C spins become independent with their actual homogeneous field, and the normalized partition is

\[
(\cosh h)^{|C|}Z_{H\setminus C}(h).
\]

This proves TF2 exactly after multiplying the original density by \(e^{-\mathcal E_C}\). Consequently \(r_C=Z_{H\setminus C}/Z_H\) and \(R_C=r_C(h)/r_C(0)\) have the direction stated in TF1. The original denominator retains all fields, including those on the deleted vertices.

For a complete pair-plus-vacuum union component C, the internal weight is \(W_{xy}(C)\), both cut counts vanish, and the external zero-field weight is \(Z_{H\setminus C}(0)^2\). Thus

\[
G_H(x,y)P_{H,0}^{xy,\varnothing}(C)
=W_{xy}(C)r_{H,C}(0)^2.
\]

Multiplication by \(R_C(h)^2\) produces exactly the numerator of TF4. TF3 supplies its total mass \(\Gamma_{H,h}(x,y)\). In TF5, summing these nonnegative masses over the actual ordered endpoint y gives the positive-field truncated covariance row \(\chi_H(h)\), not the Gaussian source variance and not the untruncated pair row.

The diagonal source is empty but its physical root remains. \(W_{xx}(\{x\})=1\) and \(\Gamma(x,x)=1-m_x^2\); no diagonal weight is erased. A pair with zero covariance/current mass is skipped rather than assigned a zero-denominator source law.

At signed conditional fields TF3 remains the CL/HP algebraic partition identity. Switching preserves the sign at a fixed total ghost current, and absolute convergence permits complete-component grouping. The positive exterior partition square after that grouping is not an independent signed-current probability law. TF22 only assigns its actual displayed component probability at a positive total normalizer.

## RTF3. TF7–8: exact one visit, including repeated labels

For \(z\notin C\), expanding the original and deleted partition functions by the actual spin at z gives

\[
p_\eta r_{C,h}^{z,\eta}=r_{H,C}(h)p_\eta^{\rm del},
\quad
p_\eta=\frac{1+\eta m_z}{2},
\quad
p_\eta^{\rm del}=\frac{1+\eta m_z^{H\setminus C}}{2}.
\]

The same \(e^{h\eta}/2\) occurs in both atom weights. Both probabilities are strictly positive at finite fields. The direct two-atom sum is

\[
\sum_{\eta=\pm1}\frac{(p_\eta^{\rm del})^2}{p_\eta}
=1+\frac{(m_z-m_z^{H\setminus C})^2}{1-m_z^2}.
\]

This is CL17 with its exact local variance denominator and its deleted-to-original density direction, hence TF8.

Conditional expectation on a binary spin is affine, so

\[
\operatorname{Cov}\big(E[\sigma_x\mid\sigma_z],
                         E[\sigma_y\mid\sigma_z]\big)
=\frac{\Gamma(x,z)\Gamma(z,y)}{v_z}.
\]

The total covariance formula and the conditional TF3 decomposition therefore give

\[
\Gamma(x,y)-\frac{\Gamma(x,z)\Gamma(z,y)}{v_z}
=\sum_{C\ni x,y,\ z\notin C}
 W_{xy}(C)r_C(h)^2
 \left(1+\frac{d_C(z,h)^2}{v_z}\right).
\]

Subtracting this nonvisited part from TF3 proves TF7 with the stated plus sign in front of the exterior square.

All repeated-label cases have the correct value. If z=x or z=y, the nonvisited sum is empty and one covariance factor equals \(v_z\). If x=y but z differs, total covariance is the total variance decomposition, with the same two-atom factor. If x=y=z, both sides reduce to \(v_z\).

This argument applies to the full covariance. It does not prove the sign of CL18 for an arbitrary prescribed hit subset; the author correctly keeps that distinction.

## RTF4. TF9–13: exact finite transitive row and flow

The row computation requires translation invariance, which is explicitly imposed. With \(w(y,C)=W_{0y}(C)r_C^2\),

\[
\sum_{y,z}\frac{\Gamma(0,z)\Gamma(z,y)}v
=\frac{\chi^2}{v}.
\]

The left side of the summed TF7 is \(\chi E_\nu|C|\), and the summed exterior square is \(\chi E_\nu Q/v\). Dividing gives

\[
v E_\nu|C|=\chi+E_\nu Q,
\]

exactly TF9. A nontransitive free box is not substituted at this step.

Finite differentiation gives \(F_C'=|C|m+D_C\) and \(w'=-2wF_C'\). Hence

\[
-\frac{\chi'}{2\chi}=mE_\nu|C|+E_\nu D.
\]

Using \(v'=-2m\chi\) and the preceding row identity,

\[
-\frac{d}{dh}\log(\chi/v)
=2\left(E_\nu D+\frac{m}{v}E_\nu Q\right).
\]

These are TF10–12. Since the actual hole means are nonnegative and no larger than the full mean at nonnegative field, \(0\le d_C(z)\le m\), so \(Q_C\le mD_C\). Therefore

\[
E_\nu D\le\mathscr D\le
\left(1+\frac{m^2}{v}\right)E_\nu D
=\frac{E_\nu D}{v}.
\]

The scalar sign makes \((\operatorname{arctanh}m)'=\chi/v\) nonincreasing. The manuscript does not claim literature priority for that scalar concavity; the displayed exterior response representation is its proposed new content.

TF13 follows atom by atom from the actual \(R_C^2\) tilt, including the susceptibility normalization at both fields. Differentiating a bounded field-independent observable gives \(-2\operatorname{Cov}_\nu(T,F_C')\). Positivity of \(F_C'\) supplies no covariance sign for a general T, so no geometric monotonicity or FKG property of this component law is obtained.

## RTF5. TF14–17: the positive-field spatial kernel and first derivative

Fix \(0<\beta\le\beta_c\) and \(h\in[\epsilon,H_*]\), with \(\epsilon>0\). The finite homogeneous normalizer estimate gives

\[
R_C(h)^2\le e^{-p_\epsilon |C|},
\qquad p_\epsilon=2\log\cosh\epsilon>0.
\]

Every connected component containing x,y has at least \(\operatorname{dist}_H(x,y)+1\) vertices. Thus TF3 and its zero-field counterpart imply TF15. On an odd torus, centered representatives have ambient distance \(|x|_1\), so its distance-kernel sum is bounded by the full lattice sum

\[
K_\epsilon=e^{-p_\epsilon}\coth^3(p_\epsilon/2).
\]

Removing or weakening edges cannot make the graph distance shorter than the ambient distance. The proof of the bound works separately in every interpolated ferromagnet and every free induced subgraph. It does not use bond monotonicity of positive-field truncated correlations.

For the stated equicontinuity, use

\[
\kappa_3(\sigma_x,\sigma_y,\sigma_z)
=\operatorname{Cov}(\sigma_x\sigma_y,\sigma_z)
-m_x\Gamma(y,z)-m_y\Gamma(x,z).
\]

GKS makes its first term nonnegative; GHS makes the cumulant nonpositive. Summing z and using \(0\le m_x,m_y\le1\) yields the lower bound \(-2K_\epsilon\) and the upper bound zero in TF16. The formula also covers repeated indices. The mean derivative is the nonnegative covariance row and is bounded by \(K_\epsilon\).

Pointwise local spin limits, these uniform Lipschitz bounds, and compactness of the field interval give uniform convergence of each local mean/covariance. This statement also holds for the finite-hole graphs. The spatial kernel pays the row tail uniformly, so the complete covariance row converges uniformly and remains continuous. Passing the finite integral identity

\[
m_H(h)-m_H(\epsilon)=\int_\epsilon^h\chi_H(t)\,dt
\]

then proves \(M_\beta'=\chi_\beta\) in TF17. An infinite derivative is not presumed in order to obtain this conclusion.

## RTF6. TF18–21: the actual infinite exterior sum is paid

At the beginning of the incident-edge interpolation, the C spins are isolated and the exterior mean is exactly the mean on the ordinary induced complement. Differentiation in that finite interpolation gives TF18's first line. At each interpolation point,

\[
0\le\operatorname{Cov}(\sigma_z,\sigma_a\sigma_b)
\le m_a\Gamma(z,b)+m_b\Gamma(z,a)
\le\Gamma(z,b)+\Gamma(z,a).
\]

The lower sign is GKS and the upper estimate is the same GHS product-cumulant decomposition. TF15 therefore gives the stated summable convolution bound for the actual deletion response. This argument includes the possibility z=a or z=b.

There are only finitely many incident endpoints for a fixed C. With centered torus coordinates and any fixed endpoint a,

\[
\operatorname{dist}_{\rm torus}(z,a)
\ge |z|_1-|a|_1.
\]

Thus the torus kernel tail outside a large centered box is bounded by a fixed multiple of the corresponding summable lattice tail, independently of the outer torus. This explicitly justifies the spatial tail assertion in Section 4.2.

Local convergence of the original and finite-hole means, uniformly in h, now passes \(D_C\). Since \(0\le d_C\le1\), the same tail bound passes \(Q_C\), and \(Q_C\le M_\beta D_C\). Summing the two endpoint kernels over each incident edge gives

\[
D_{\beta,C}\le2J_CK_\epsilon
\le12\beta K_\epsilon |C|,
\]

with each physical edge counted once. The C-internal edges cause no extra incidence factor.

The finite-hole law is the limit of the ordinary induced-hole models. Severing the finite incident edge set is a bounded strictly positive local change of density in the original state; it does not select a different unproved boundary state.

The cavity expression for \(r_{\beta,C}(h)\) is a finite local expectation and is positive. Its logarithm has the pointwise limit specified in TF20. The uniform bound on \(F_{H,C}'\) gives uniform convergence of F, while the just-proved uniform convergence of \(|C|m_H+D_{H,C}\) passes its integrated derivative identity. Hence TF21 establishes both differentiability and the value

\[
F_{\beta,C}'=|C|M_\beta+D_{\beta,C}.
\]

There is no formal differentiation of a ratio of infinite partition functions.

## RTF7. TF22–23: the complete source row and its derivative tails

The zero-field torus local spin limit at \(\beta\le\beta_c\) is the same unique prescribed state as in the free exhaustion. The fixed-source finite-edge generating-function construction therefore gives the same current law. For each fixed finite C, its exact complete-component event depends on its internal edges and its entire finite cut. Its atom converges.

For sufficiently large tori a fixed small rooted connected set cannot wrap, so its internal \(W_{0y}(C)\) is the actual lattice weight. The zero-field atom identity from RTF2, the local cavity ratio and HC's exact positive-field component passage prove the two equal expressions in TF22. The normalization is the positive-field \(\chi_\beta(h)\); no critical zero-field susceptibility probability is introduced.

The tail estimate TF23 is sufficient for every later sum. With \(n=|C|\) and \(n\ge\operatorname{dist}_H(0,y)+1\),

\[
n^kR_C(h)^2\,1_{\{n>N\}}
\le
\left(\sup_{n>N}n^ke^{-p_\epsilon n/2}\right)
e^{-p_\epsilon(\operatorname{dist}_H(0,y)+1)/2}.
\]

Use \(G_H(0,y)\le1\) and sum y. This gives precisely

\[
\left(\sup_{n>N}n^ke^{-p_\epsilon n/2}\right)
e^{-p_\epsilon/2}\coth^3(p_\epsilon/4),
\]

which tends to zero for every fixed nonnegative integer k. It does not require the zero-field susceptibility to be finite.

For \(n\le N\) there are finitely many rooted connected sets and finitely many possible endpoint labels within them. Their weights converge uniformly on the field interval. The preceding tail therefore proves uniform convergence of the unnormalized row, its needed polynomial moments and all sums involving D, Q or F', each of which is at most a constant times n.

The positive normalizer is retained uniformly:

\[
\chi_H(h)\ge v_H(h)\ge\operatorname{sech}^2(H_*+6\beta)>0.
\]

The local conditional field is bounded by \(H_*+6\beta\); conditional variance or the direct bound on the mean gives this finite-energy floor. It passes to the limit.

The finite row derivative is \(-2\sum_{y,C}wF_C'\). Uniform fixed-C convergence together with TF23 at k=1 makes these derivatives converge uniformly. Passing their integrated identity proves that \(\chi_\beta\) is continuously differentiable on positive fields with the claimed derivative. Consequently the proof does not substitute local count convergence for full-component control, or exchange a derivative with an uncontrolled exterior/endpoint sum. Full-edge total variation is never needed or claimed.

## RTF8. TF24–28: positive intervals and the two different zero endpoints

TF9–12 pass by the bounds just checked, proving the original cubic TF24–25. The local variance, susceptibility, D/Q averages and flow budget are finite and continuous on each compact positive-field interval. The individual one-visit identity also passes: its fixed-z square is bounded and converges for every finite component, while the same cardinality tail pays the remainder.

Integrating the logarithmic flow gives the first line of TF26. Integrating \((\operatorname{arctanh}M)'=\chi/v\) gives its second line with the exact \(\chi(\epsilon)/v(\epsilon)\) prefactor. The atomwise tilt relation and bounded-observable covariance derivative pass for the same first-moment reason. No association of the limiting component law is used.

For subcritical beta, entrywise GHS gives \(\Gamma_{\beta,h}\le G_\beta\) and \(\sum_yG_\beta(0,y)<\infty\). Local zero-field continuity and dominated convergence give

\[
\chi_\beta(h)\longrightarrow\chi_\beta(0),\qquad
M_\beta(h)\longrightarrow0.
\]

The nonnegative improper integral in the logarithmic flow is consequently finite. This proves TF27, including \(I_\beta(0)=0\) and continuity at that endpoint. Its arctanh identity follows by the corresponding bounded integral passage.

At criticality, any fixed finite partial covariance row tends to its zero-field row. Since those finite partial sums are unbounded as their support increases, Fatou gives \(\chi_{\beta_c}(\epsilon)\to\infty\). Together with \(M_{\beta_c}(\epsilon)\to0\), TF26 yields TF28. This is a qualitative consequence of the already known susceptibility divergence. The manuscript correctly does not use TF27 with an infinite prefactor or exchange a temperature limit with an integral starting at zero.

The unnumbered endpoint-escape observation is also valid:

\[
\nu_{\beta_c,h}(Y\in B_L)
\le\frac{\sum_{y\in B_L}G_{\beta_c}(0,y)}
         {\chi_{\beta_c}(h)}\longrightarrow0.
\]

Every sampled complete C contains both 0 and Y, so its diameter and cardinality escape fixed bounds as well. This gives no rate or moving spatial scale.

## RTF9. TF29–32: incident-edge energy and the fixed-hole integral

Only edges incident to C are interpolated, so the induced-complement partition is independent of the interpolation parameter. At t=0 the C spins are independent at field h. Differentiating the log partition differences and integrating t therefore gives TF29 with baseline \(|C|\log\cosh h\) and no missing boundary term.

For every interpolated ferromagnet, field GKS gives the nonnegative energy gap. Writing the positive-field pair mean as covariance plus product of means, then using field GHS, gives

\[
0\le\langle\sigma_a\sigma_b\rangle_{t,h}
-\langle\sigma_a\sigma_b\rangle_{t,0}
\le m_{t,h}(a)m_{t,h}(b).
\]

Mean monotonicity as incident couplings are restored bounds this product by the original torus mean squared. The free-box alternative uses the limiting homogeneous mean as an upper bound. No positive-field covariance order in the bond couplings is used.

Passing fixed finite C and h by local expectations proves TF31. Its constant is uniform over deterministic finite C because \(J_C\le6\beta|C|\), though the passage is first made separately for each fixed C.

With the actual pressure \(P_\beta(h)=\int_0^hM_\beta(t)\,dt\), HC gives \(S_\beta(C,h)\ge0\), and \(P_\beta(h)\ge\log\cosh h\) gives its upper bound from TF31. On every positive compact interval, TF21 proves \(S_C'=D_C\). Fixed-C zero-field continuity gives \(S_C(\epsilon)\to0\). Nonnegativity of D then pays the improper integral in TF32.

This is a fixed-C integral. The dynamic average in TF25 uses \(\nu_{\beta,t}\), and it cannot be obtained by placing one fixed-field component law outside that integral. The author explicitly stops that interchange. TF30–31 are upper energy bounds and supply no lower bound proportional to \(M_\beta(h)^2\).

## RTF10. TF33–37: original normalization and conditional consequences

The parameters are dimensionally exact:

\[
a=h\lambda_R=u\sqrt{C_R/W_R^2},\quad
D=\chi_\beta(0)/\lambda_R,\quad
s=6(\beta_c-\beta)\lambda_R.
\]

Thus \(sD=6(\beta_c-\beta)\chi_\beta(0)\ge1\) is the credited MUI input, and \(h\chi_\beta(0)=aD\). The symbol \(q_R\) is explicitly defined here as \(C_R/W_R^2\), so no normalized magnetization is being substituted for it.

Dropping I from TF27 gives the proposed upper comparator \(U=\tanh(aD)/a\). Since \(\tanh x\ge x/(1+x)\),

\[
U\ge \frac{D}{1+aD}.
\]

If \(sU<1\), the lower comparator also lies in the positive-denominator domain. Monotonicity of \(x/(1-sx)\) gives

\[
\frac{U}{1-sU}
\ge\frac{D}{1+(a-s)D}
\ge\frac1a,
\]

where the final inequality follows, after multiplication by the positive denominator, from \(sD\ge1\). This proves TF34. If the gate fails there is no MUI transfer. The displayed lower bound is on a proposed upper certificate, not on the actual magnetization.

The reference to the full FC finite grid is consistent with its original volume parameter: its largest \(u^2\) is at most \(2q_R^{-1/2}\), so \(a^2=u^2q_R\le2\sqrt{q_R}\to0\). No critical exponent is needed for that application.

For TF35, under the explicit premise \(M_\beta(h)\le Ba<1\), the exact arctanh integral satisfies

\[
\operatorname{arctanh}(Ba)
\ge\chi_\beta(0)e^{-2K}\min(\tau_K,h).
\]

Indeed \(I_\beta(t)<K\) before its first hitting time, and \(I_\beta\) is continuous and nondecreasing with initial value zero. This includes an infinite hitting time. If \(a\to0\), \(D\to\infty\) and B,K are fixed, division by h gives a bound asymptotic to \(e^{2K}B/D\), eventually less than one. Thus the hitting time is finite and earlier than h, and TF36 follows with both stated orders.

Finally, monotonicity of I gives

\[
\operatorname{arctanh}M_\beta(h)
\ge h\chi_\beta(0)e^{-2I_\beta(h)}.
\]

Combining with the same actual-response premise proves TF37, including the positive part since \(I_\beta\ge0\). Its asymptotic follows from \(\operatorname{arctanh}(Ba)/(Ba)\to1\):

\[
I_\beta(h)\ge\tfrac12\log D-\tfrac12\log B+o(1).
\]

TF35–37 are necessary features of an already assumed bounded actual response. They are not new independent lower inputs proving that response. Their constants and quantifiers remain explicit. The comparison with the earlier pressure-volume scale preserves that conditional status.

## RTF11. Independent finite checker audit and execution

The complete code was read before execution. It computes spin weights using rational \(e^{J_e}\) and \(e^h\), with reciprocal weights for unequal spins or negative spins. The factor \(2^{-|V|}\) is kept in every partition, including empty holes.

For each current edge, it sums the entire factorial series into the exact three sectors

\[
\text{zero}:1,\qquad
\text{positive even}:\cosh J-1,\qquad
\text{odd}:\sinh J.
\]

The two colors' parity and positive union are retained separately. There is no current-count cutoff. The first color's sources are the root-endpoint pair; the second is vacuum. The physical root is preserved for the empty source.

Grouping the two full-graph currents by endpoint and complete root component includes the outside factor \(Z_D(0)^2\). Dividing by \(Z_H(0)^2\) and multiplying by the actual \(R_C^2\) therefore gives exactly \(W_{0y}(C)r_C(h)^2\). The program compares those weights with an independently computed spin covariance row.

The triangle and four-cycle are transitive; the nonuniform path is not. The code applies TF9/11/12 only to the transitive cases. Its third derivative is the full magnetization third cumulant divided by the number of vertices, which equals the root susceptibility derivative under transitivity.

The 81 checks split as 25 on the triangle, 37 on the four-cycle and 19 on the nonuniform path. Their component atom counts are respectively 8, 18 and 6. They include source normalizers, positive-field pair mass, every root-row repeated-label TF7 case, nonnegative actual deletion means and the claimed transitive flow identities.

The actual independent execution was:

    uv run --no-project python -B tilted-flow-review/check-run/check-tilted-current-flow.py --manuscript /workspace/scratch/99a2c69f634e/tilted-flow-investigation/tilted-current-flow.md

It exited 0, reported PASS and 81 exact checks, and generated a JSON file byte-identical to the frozen author output, SHA256 3402f9d2242ec044aeb2cea9e988488c38df3d4569805a3d58ff7f9353022c8c. The executable copy retains SHA256 fa760d48bc8ec152804f3b051192455e571e6549d90fd722dae1d248b3ddd2b1. The output binds the actual manuscript SHA256 being reviewed.

These examples are finite convention checks. They are not critical cubic-model counterexamples and do not establish a thermodynamic theorem. Sections RTF5–8 above independently audit the analytic arguments that pay the infinite-volume result.

## RTF12. Final disposition

No mandatory mathematical or source/scope change was found. The frozen manuscript correctly separates:

1. The actual finite signed-field partition identity from a signed-current probability claim.
2. The transitive endpoint row from a nontransitive free-box row.
3. Fixed-positive-field spatial and component-tail control from the uncontrolled critical zero-field susceptibility mixture.
4. A fixed-hole integrated upper cost from the dynamic average under a field-dependent component law.
5. Qualitative critical budget divergence and necessary bounded-response conditions from an independently proved moving-parameter lower budget.

The accepted result supplies the actual tilted linear-plus-square exterior response flow and its carefully paid positive-field cubic limit. A lower estimate on that response budget at the original moving parameters remains unproved. No positive Binder floor, exponent, full non-Gaussian field law, uniqueness or conformal covariance is certified by this review.

Only this temporary review directory was written. The author manuscript, checker, outputs, source snapshot, freeze, all research units and all Forum objects remain unchanged by the reviewer. This verdict is bound to the exact author hash at the beginning; a subsequently changed mathematical body would require its own explicit acceptance.

