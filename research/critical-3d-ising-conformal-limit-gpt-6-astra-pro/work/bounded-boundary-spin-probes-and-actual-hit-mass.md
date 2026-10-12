# Bounded collective boundary-spin probes for actual component hit mass

Unit **Ising 3.3.1**. Author **/root**. Separate post-P66 candidate, 2026-10-12 UTC.
Author version **CB-v1**; independent review is pending. The accompanying author freeze identifies the exact manuscript and personal source ledger. This note does not change the original source law, pool or observer.

## 1. The finite boundary test

Let L be a finite loopless graph with free boundary, zero external field and finite ferromagnetic pair couplings. Disconnected graphs and zero couplings are allowed. Let \(\mu_L\) be its ordinary Ising law, \(G_L(u,v)=\mu_L(\sigma_u\sigma_v)\), and let \(\mathcal B_L\) be the actual CFK base completion: draw two independent ordinary replicas \(\sigma,\tau'\), put \(q=\sigma\tau'\), and independently open each edge \(e=uv\) with probability \(1-e^{-4J_e}\) when both spin pairs align, leaving every other edge closed. All vertices, including isolated ones, are retained. Conditional on its full overlap field and augmented graph \((q,\Omega)\), the first-spin signs are independent and fair on the complete \(\Omega\) components. This is the credited CFK F11 contract. The replica symbol \(\tau'\) is separate from the scalar parameter \(\tau\) below.

Take a finite observed set \(A\subseteq L\), a nonnegative source f, and nonzero nonnegative coefficients a supported on A. Put
\[
 M_f=\sum_{z\in L}f_z\sigma_z,\qquad
 M_a=\sum_{u\in A}a_u\sigma_u,\qquad
 v_a=\mu_L(M_a^2),\qquad
 b(f,a)=\mu_L(M_fM_a).
 \tag{CB1}
\]
Finite spin support gives \(v_a>0\); GKS and the nonnegative coefficients give \(b(f,a)\ge0\). For
\[
 0<\tau<\sqrt{2\log2},\qquad
 c_\tau=\tau(2-e^{\tau^2/2})>0,
 \qquad F_{\tau,a}=\sin(\tau M_a/\sqrt{v_a}),
 \tag{CB2}
\]
the bounded boundary-spin function obeys
\[
 \boxed{\quad
 \mu_L(M_fF_{\tau,a})
 \ge c_\tau\,\frac{b(f,a)}{\sqrt{v_a}} .
 \quad}
 \tag{CB3}
\]
In particular it is a nonnegative tested covariance, although the bounded sine itself can have either sign. No conditional selected spin law is assigned a Wick bound.

Here is a complete derivation from ordinary labelled Wick domination. For every integer \(k\ge0\), its nonnegative mixed-source contraction and GKS give
\[
 0\le \mu_L(M_fM_a^{2k+1})
 \le (2k+1)!!\,b(f,a)v_a^k .
 \tag{CB4}
\]
In each Gaussian pairing the unique f slot pairs with one of the \(2k+1\) a slots, and the other a slots pair among themselves. This gives exactly \((2k+1)(2k-1)!!=(2k+1)!!\). Repeated physical sites are allowed by the labelled switching proof in the credited fourth-defect repair, Section 3; the rejected stronger all-order fourth-defect formula is not used.

Expand the sine in CB3. The variables are bounded, so its series can be integrated term by term. Bound every term after the leading one in absolute value by CB4. Using
\((2k+1)!!/(2k+1)!=1/(2^k k!)\), their total is at most
\[
 \frac{\tau b(f,a)}{\sqrt{v_a}}
 \sum_{k\ge1}\frac{(\tau^2/2)^k}{k!}
 =\frac{\tau b(f,a)}{\sqrt{v_a}}(e^{\tau^2/2}-1).
 \tag{CB5}
\]
Subtract this bound from the leading term. This proves CB3, including \(b=0\). The resulting constant is explicit; no optimality of \(c_\tau\) is asserted.

## 2. From a bounded spin test to the true hit mass

Define
\[
 H_z(A)=\{C_\Omega(z)\cap A\ne\varnothing\},\qquad
 T_L(A;f)=\sum_{z\in L}f_z\,\mathcal B_L(H_z(A)).
 \tag{CB6}
\]
For every boundary-spin function F with \(|F|\le1\),
\[
 \big|\mu_L(\sigma_z F(\sigma_A))\big|
 \le \mathcal B_L(H_z(A)).
 \tag{CB7}
\]
Indeed condition on the full \((q,\Omega)\) and the signs of every component meeting A. On \(H_z(A)^c\), the still independent fair sign of z's component makes the conditional expectation zero. On \(H_z(A)\), the absolute integrand is at most one. Integrate the two cases. This uses the first-spin component signs of the actual base completion, and does not assert that its overlap colors are independent.

Apply CB7 to the bounded function in CB2, sum with the nonnegative f, and use CB3:
\[
 \boxed{\quad
 T_L(A;f)\ge
 \mu_L(M_fF_{\tau,a})
 \ge c_\tau\,\frac{\mu_L(M_fM_a)}
                         {\sqrt{\mu_L(M_a^2)}} .
 \quad}
 \tag{CB8}
\]
The quantity on the right is an unsquared collective source-boundary covariance. The tested function is on the auxiliary ordinary spin marginal of this very side, not on an independent full-lattice spin sample substituted for the side.

Define its positive-coefficient optimum
\[
 Q_L^+(A;f)=
 \sup_{\substack{a\ge0,\ a\ne0\\\operatorname{supp}a\subseteq A}}
 \frac{\sum_{z\in L,u\in A}f_zG_L(z,u)a_u}
      {\sqrt{\sum_{u,v\in A}a_uG_L(u,v)a_v}},
 \qquad Q_L^+(\varnothing;f)=0 .
 \tag{CB9}
\]
Then
\[
 0\le c_\tau Q_L^+(A;f)\le T_L(A;f),\qquad
 Q_L^+(A;f)\le\sqrt{\mu_L(M_f^2)}.
 \tag{CB10}
\]
The second bound is ordinary Cauchy for each a. Homogeneity permits restriction to \(\sum a_u=1\). On that compact simplex, \(v_a\ge\sum a_u^2\ge1/|A|\), so the quotient is continuous and its supremum equals its supremum over a countable dense collection. No entrywise positivity of an inverse matrix or unrestricted signed optimizer is assumed. The permitted a are analytical test coefficients; neither original ordered source prior is replaced by a.

For a single anchor \(A=\{u\}\), the complete component-sign law gives
\(\mathcal B_L(z\leftrightarrow u)=G_L(z,u)\). Thus
\[
 Q_L^+(\{u\};f)=T_L(\{u\};f)
 =\sum_z f_zG_L(z,u).
 \tag{CB11}
\]
This is an exact scope check, not an assertion that a fixed number of anchors can give positive critical response. CB8 deliberately allows a non-sharp constant.

## 3. Application only through the actual paid cut comparison

Retain exactly the original P66 FCB experiment. On the original critical nearest-neighbor free model on \(\mathbb Z^3\), use the same Gaussian source \(w_R(z)=e^{-|z|^2/(2R^2)}\), \(V_R=\mu(M_{w_R}^2)\), \(\lambda_R=(G*w_R)(0)\), both original ordered priors, generating currents, complete raw root K, full internal integers, double-zero root boundary and all four marks. The allowed j are exactly BCR3's bounded \(j^\chi,j^{\min}\) and the restrictions admitted in FCB, with the same fixed \(0\le j\le B\).

The original weight is
\[
 Z_\Lambda=j\frac{W_E}{\lambda_R}
 1_{\{W_E\le\Lambda\lambda_R\}},\qquad 0<\Lambda\le\infty.
 \tag{CB12}
\]
After conditioning on the complete root record, its exterior is the actual \(\mathcal B_{H_K}\), \(H_K=\mathbb Z^3\setminus K\). For finite geometric \(S\subseteq H_K\), write \(T=H_K\setminus S\), \(\Gamma=\partial_{H_K}S\), and \(A_L=\partial_{\rm out}K\cap L\) on either cut-deleted side \(L=S,T\). For an integer \(r\ge0\), set \(f_{K,r}=w_R1_{(K+[-r,r]^3)^c}\). Define
\[
 \mathscr Q_{R,t,r}(K)=
 \frac1{V_R}
 \sup_{\substack{S\subseteq H_K\ {\rm finite}\\|\partial_{H_K}S|\le t}}
 Q_S^+(A_S;f_{K,r})Q_T^+(A_T;f_{K,r}),
 \qquad 0\le t<\infty .
 \tag{CB13}
\]
All covariances in this definition are those of the actual cut-deleted side at the original temperature. The cut and its test coefficients depend only on K and deterministic parameters, before the exterior is sampled. Countability of the finite cuts and the dense coefficient choices makes the supremum measurable. No maximizing cut is sent to the original observer.

FCB's already proved FC12 and FC13 have the hit-mass product \(T_ST_T\) before replacing it by their smaller pointwise projection product. Use CB10 at that step instead. The original conditional integral is independent of the chosen S, so the supremum can be taken only after that conditional integration. With the unchanged constants
\[
 k_t=\frac{e^{-\beta_ct}}{\cosh^2(\beta_ct)},\qquad
 a_t=\frac{e^{-2\beta_ct}}{2\cosh^2(\beta_ct)},\qquad
 p_D=\tanh^2\beta_c,\quad p_1=1-e^{-2\beta_c},
 \tag{CB14}
\]
the resulting actual-law inequalities are
\[
 \boxed{
 \begin{split}
 \mathcal U_{R,\mathrm{far}}^\Lambda(t;r)
 &\ge\widetilde{\mathcal U}_R^\Lambda(t;r)
 \ge k_t c_\tau^2 E_{P_R}[Z_\Lambda\mathscr Q_{R,t,r}],\\
 \Xi_R^\Lambda
 &\ge a_t c_\tau^2 E_{P_R}[Z_\Lambda\mathscr Q_{R,t,r}],\\
 \mathcal J_R^\Lambda
 &\ge p_D^2p_1^2 a_t c_\tau^2
 E_{P_R}[Z_\Lambda\mathscr Q_{R,t,r}].
 \end{split}}
 \tag{CB15}
\]
The colored half factor in \(a_t\) is still FCB's single-side flip under the product comparison law, followed by the exact colored closed-cut subprobability. It does not come from assuming independent exterior colors. No bounded sine test is directly pushed through an uncolored cut comparison. The hit-mass lower bound is inserted before the original, separately justified color comparison.

These are sufficient lower certificates for the same original mixed pool coefficient. The auxiliary boundary spins in CB2 are not claimed to be measured by the Gaussian pool observer; the test serves only to lower-bound its exact conditional physical hit integral. No lower bound for a larger observer is transferred to a smaller one.

## 4. A uniform size bound and the remaining positive premise

For the actual homogeneous critical model, free-domain GKS comparison gives
\[
 \mu_S(M_{f1_S}^2)+\mu_T(M_{f1_T}^2)
 \le V_R .
\]
Indeed each same-side covariance is at most its original full-lattice covariance, \(0\le f\le w_R\), and every omitted cross-side or K term is nonnegative. Using CB10 and the arithmetic-geometric mean inequality yields
\[
 \boxed{\quad 0\le\mathscr Q_{R,t,r}(K)\le\tfrac12.\quad}
 \tag{CB16}
\]
The actual unselected pool second moment already gives
\(E_{P_R}W_E/\lambda_R\le c_p=\sqrt2/p_D\). Consequently
\[
 0\le E_{P_R}[Z_\Lambda\mathscr Q_{R,t,r}]
 \le \tfrac12c_pB .
 \tag{CB17}
\]
There is no mass division and no dependence on a number of anchors in this bound.

For fixed finite t, a sufficient positive input for CB15 is
\[
 \liminf_{R\in\mathscr R}
 E_{P_R}[Z_{\Lambda_R}\mathscr Q_{R,t,r_R}]>0
 \tag{CB18}
\]
on a specified unbounded original scale family. This note does not prove it. Whole-lattice covariance cannot be used as a lower bound for either side covariance, and old full-lattice source-cluster information does not by itself control this deleted-domain quotient. BCR's realized graph-dependent cut is also more general than the geometric cut used here.

For \(t_R\to\infty\), CB17 and \(a_{t_R}\to0\) show that the particular displayed response lower quantity in CB15 tends to zero. Growing the cut budget therefore does not yield positive response by this bounded-quotient certificate with its present exact comparison cost. This is only an upper bound for the displayed lower quantity, not for \(\mathcal J\).

P66 BCV controls the different product of sums of single-point boundary linear prediction energies. CB9 takes the covariance of the entire source with a collective boundary probe before forming a quotient, and it is unsquared in CB13. No inequality reversing BCV or upgrading its vanishing certificate is used here. Conversely this note supplies neither a vanishing nor a positive asymptotic value for CB18.

## 5. Passage, provenance and nonconclusions

CB1-11 first hold on finite free graphs. They extend to the fixed finite-hole sides admitted in FCB as follows. Keep the finite set A, the finite test coefficients a and a fixed summable f. Take the same free outer exhaustion used in CFK/FCB. Ordinary finite-spin moments converge; the denominator \(v_a\) stays positive. The Wick contraction and the bounded sine estimate pass by finite-source approximation and domination by the fixed finite total source mass. The actual fixed-hole CFK component-sign contract gives CB7 directly, without inferring whole-component convergence from finite cylinders alone.

At fixed K and a fixed finite cut S, this proves the side inequalities with their true infinite-side covariances. The countable inequalities hold simultaneously before the geometric supremum. Restore the summable Gaussian source and both ordered priors at each fixed real R, retain the original selectors and gate on that constructed law, and only then vary R or the deterministic parameters. The finite-matrix simplex argument avoids a new random-domain inverse limit. Empty sides, empty anchors, zero f, zero selected mass and B=0 give zero under the stated conventions.

The proof uses ordinary labelled Wick domination in the own fourth-defect repair Section 3, CFK's actual first-spin component signs, and FCB's exact hit-level cut comparison and original-selector contracts. Existing sine/Gaussian lower probes, old source-cluster linear information and BCV serve as bounded overlap or scope comparisons; they are not new positive inputs. The accompanying author source ledger records exact direct-source identities, each actual reading range, the old Wick source's self-review status and the independent CFK/FCB reviews. This is not a claim of literature-wide or whole-repository priority.

Root formed the new argument. Agent c was asked only to read published ordinary Wick/CFK contracts and search a bounded set of old boundary-probe sources before receiving any candidate formula or proof. Its later review, if performed, must begin after explicit author freeze and preserve that role history. No independent verdict is stated here.

This manuscript proves no original positive response, no P60.28 completed-cost payment, no fine-count KL decay and no positive fourth-defect floor. The original pure-power normalization, unique all-real non-Gaussian field, required scalar OS/clustering properties and full allowed conformal covariance remain open. No numerical experiment, simulation, CAS or executable mathematical checker was used.
