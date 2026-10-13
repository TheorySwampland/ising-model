# Small plane hulls carry an original fine-count information cost

Unit **Ising 3.3.1**. Author **/root/plane_core_successor**, 2026-10-13 UTC.
Candidate **SHM-v1**, formed independently after the exact SCE author reception. This manuscript is awaiting a complete noncontributor review. Root assigned the original gated source-mass target and preservation/source requirements, but supplied no formula, parameter, proof or repair. No unfinished b/c draft or unsaved a argument is an input.

**Result and limitation.** The actual original dense submeasure pays a logarithmic cost when its retained CPG plane hull is small compared with the original first-bin count scale. The bound uses the whole original count reference, its actual first-bin mass, and the original unnormalized selected mass. It covers every finite retained hull at once, including its cyclic plane attachments. A constant allowance compares the hull logarithm with the actual count logarithm. Combining this with SCE keeps the original singleton contribution at its full first-bin logarithm, with coefficient one, and gives a further lower bound for the other-count contribution.

No positive lower bound or small upper bound for the relevant original source mass is proved. In particular, this result is neither a typical-hull obstruction nor a payment of the original PS16 remainder. It supplies a quantitative necessary condition that the remaining source estimate must satisfy. The original non-Gaussian conformal-limit problem and O1–O5 remain OPEN.

## 1. Same original law, gate, bins and hull

Retain precisely the original critical free nearest-neighbor cubic model, a fixed integer \(L\ge8\), the original selected radii and opposite nonnegative bulk profiles \(u_R,v_R\), and the original patch
\(\Pi=\{0\}\times[-LR,LR]^2\). Write \(P=Q_{uv}\), \(Q=Q_p\), \(p=1_\Pi\), \(K_\Pi=|\Pi|\), and \(V_p=\mathbb E M_p^2\). The original bulk ordered pair has weight \(u_R(a)v_R(b)G(a,b)/C_{uv}\), followed by the full two currents with boundaries \((a\triangle b,\varnothing)\). The reference keeps all ordered plane pairs, including diagonal roots, with its own \(V_p\).

The component record is the original \(\omega=(S,F)\): the complete marked vertex component and its whole set of positive total-current edges, with every omitted internal and crossing edge zero in both currents. All integer magnitudes and allocations are summed in this record. Put \(M=|S\cap\Pi|\). The original induced-support dense gate is \(\mathsf D(S)\). It is not a gate on degrees in \(F\).

Let
\[
 q_k=Q(M=k),\qquad
 \mu_k=P(M=k,\mathsf D),\qquad 1\le k\le K_\Pi.
 \tag{SHM1}
\]
Here positive contact is implicit in the displayed \(k\)-range. The mass of \(\mu\) is at most one and is not divided out. Every \(q_k\) is the whole original reference mass. The original compact bins and the complete overflow bin are retained. For any count submeasure \(\lambda\) on that alphabet, use the original conditional information
\[
 \mathcal R(\lambda)=
 \sum_{\substack{B:\lambda_B>0\\k\in B:\lambda_k>0}}
 \lambda_k\log\frac{\lambda_kq_B}{\lambda_Bq_k},
 \qquad q_B=\sum_{k\in B}q_k .
 \tag{SHM2}
\]
Zero numerator terms are zero. No reference mass, including that arising from cemetery records, is removed.

As in [SCE](../input/received/p79/75f6e61810fb2ac41a9925ea6ce5fd6dd7057b76-SCE-main.md.txt), use only the same selected collapse family
\(0<\delta_R\le1/2\), \(\delta_R\to0\), with the same CB1 deficit of \(w_R=u_R+v_R\). Put \(a_R=(R+1)/\chi_R>0\) and \(J_R=\log(1/\delta_R)\), retain the exact original bin number \(n_R\), and set
\[
 \tau_R=(a_Rn_R)^{-1}>1,\qquad
 \ell_R=\log\tau_R,\qquad B_0=\{k:k<\tau_R\}.
 \tag{SHM3}
\]
The displayed strict inequality holds for sufficiently late radii on exactly that family by SCE5. No existence of such a family is asserted. All statements below concern those radii, and fixed \(L\).

Use the CPG hull \(\mathfrak h=\mathfrak h(S,F)\), as defined in [CPG](../input/received/p79/14c93b27f3375e854137ecf19b4badb4954aef1a-CPG-main.md.txt), Sections 4–5. Its block-cut construction protects every off-patch vertex, every positive crossing anchor and the designated first patch point, keeping the minimal protected block subtree and whole retained blocks. The removed pieces are arbitrary one-attachment plane grafts, including cycles. Let
\[
 d(\mathfrak h)=|\mathfrak h\cap\Pi|.
 \qquad 1\le d(\mathfrak h)\le M
 \quad\hbox{on every finite positive-contact record}.
 \tag{SHM4}
\]
The hull here is exactly that record map, not a newly chosen induced subgraph. Its original physical source law and true exterior are unchanged.

## 2. An integrable original first-bin inverse moment

SCE2–6, credited there to the old C and CB arguments, prove constants \(A_L^0,b_L>0\), independent of the selected radius, such that
\[
 Q(a_RM\le x)\le A_L^0 x\quad(x>0),\qquad
 q_{B_0}\ge b_L/n_R .
 \tag{SHM5}
\]
The first bound is for the original Ising reference, using the one-sided Laplace bound and its reciprocal spectral weight. The second is its actual unchanged first-bin mass. A comparison Gaussian variable is not substituted for \(Q\).

For \(Y=M/\tau_R=a_Rn_RM\), SHM5 implies, for \(0<y<1\),
\[
 Q(Y\le y\mid B_0)
 \le \frac{A_L^0\,y/n_R}{b_L/n_R}
 \le A_L y,\qquad A_L=\max(1,A_L^0/b_L).
 \tag{SHM6}
\]
The conditional reference in this line is precisely the one already appearing in SHM2's first-bin KL. It does not define a replacement experiment.

Fix once and for all \(0<\theta<1\), independently of \(R\). On \(0<Y<1\),
\(Y^{-\theta}=1+\theta\int_Y^1 r^{-\theta-1}\,dr\).
Nonnegative integration and SHM6 therefore give the uniform bound
\[
 Z_{R,\theta}:=
 \sum_{k\in B_0}\frac{q_k}{q_{B_0}}
            \left(\frac{\tau_R}{k}\right)^\theta
 \le Z_{\theta,L}:=1+\frac{A_L\theta}{1-\theta}.
 \tag{SHM7}
\]
The count has no zero value under \(Q\). The half-open bin causes no endpoint problem: changing a strict inequality at an atom changes the integrand at only finitely many integration points. No continuum density or count local limit is assumed. The bound is not uniform as \(\theta\uparrow1\).

For clarity, the required entropy inequality is elementary. If \(b=\lambda_{B_0}>0\), normalize only inside the already defined conditional KL, putting \(p_k=\lambda_k/b\) and \(r_k=q_k/q_{B_0}\) on \(B_0\). The tilted probability \(r_k e^{f_k}/\sum_jr_je^{f_j}\) has nonnegative KL from \(p\), so
\[
 bD(p\Vert r)\ge
 \sum_{k\in B_0}\lambda_k f_k
       -b\log\sum_{k\in B_0}r_ke^{f_k}.
\]
Choose \(f_k=\theta\log(\tau_R/k)\). All other bin KLs are nonnegative. Since the total mass of \(\lambda\) is at most one, SHM7 proves
\[
 \boxed{\quad
 \mathcal R(\lambda)\ge
 \theta\sum_k\lambda_k\log_+\frac{\tau_R}{k}
       -\log Z_{\theta,L}.
 \quad}
 \tag{SHM8}
\]
If \(b=0\), the logarithmic sum is zero and the conclusion follows from nonnegativity. The logarithm vanishes on all other compact bins and on overflow, but their full reference masses and their nonnegative conditional information remain in SHM2. This is an inequality for a submeasure with its original outer weights, not a conditional physical dense law.

## 3. A constant original allowance from hull to count

The old, accepted CPG19 gives
\[
 \mathbb E_P[M\mid\mathfrak h]\le\Xi_\beta d(\mathfrak h),
 \qquad
 \Xi_\beta=1+\frac{4\tanh\beta}{1-3\tanh\beta}<\infty,
 \quad\beta=\beta_c.
 \tag{SHM9}
\]
This conditional law includes the genuine exterior weight and the complete graft alphabet. CPG verifies its strict same-model coupling premise using the old reviewed IP15 bound; this manuscript does not repeat or re-execute that source certificate. SHM9 is the old CPG result, not a new susceptibility theorem.

Let \(\eta(S,F)\) be an original record indicator supported on positive-contact records with \(S\subset\Lambda_N\), for finite \(N\) containing the patch and source supports. Write \(\nu=\eta P\). In the application \(\eta\) is exactly the original dense/spatial indicator, possibly also multiplied by \(1_{\{M\ge2\}}\). It is not an integer cap, allocation selector, relocated source or auxiliary replacement law.

Concavity of the logarithm, SHM4 and SHM9 give
\[
 0\le\mathbb E_P[\log(M/d(\mathfrak h))\mid\mathfrak h]
       \le\log\Xi_\beta.
 \tag{SHM10}
\]
The original gate can depend on the entire graft. We do **not** infer
\(\mathbb E_\nu[M\mid\mathfrak h]\le\Xi_\beta d\) after conditioning on it.
Instead, because \(\log(M/d)\ge0\), retain the original hull mass and simply bound the indicator by one:
\[
 \begin{split}
 \int\log(M/d(\mathfrak h))\,d\nu
 &=\sum_{\mathfrak h}P(\mathfrak h)
   \mathbb E_P[\eta\log(M/d(\mathfrak h))\mid\mathfrak h]\\
 &\le\sum_{\mathfrak h\ {\rm used}}P(\mathfrak h)\log\Xi_\beta
 \le\log\Xi_\beta .
 \end{split}
 \tag{SHM11}
\]
The used finite hull family is contained in the fixed box. Its full original fiber can be used for the upper bound whether or not every member passes the gate. The sum of its original \(P\)-masses is at most one. There is no division by \(\nu\)'s mass or by the probability of a selected hull.

For \(1\le d\le M\), the elementary positive-part inequality is
\[
 0\le \log_+(\tau/d)-\log_+(\tau/M)
       \le\log(M/d).
\]
Thus the actual original logarithmic observables
\[
 \mathcal W_{\rm hull}(\nu;\tau)
   =\int\log_+\frac{\tau}{d(\mathfrak h)}\,d\nu,\qquad
 \mathcal W_{\rm count}(\nu;\tau)
   =\int\log_+\frac{\tau}{M}\,d\nu
\]
satisfy the constant allowance
\[
 \boxed{\quad
 0\le\mathcal W_{\rm hull}(\nu;\tau)
        -\mathcal W_{\rm count}(\nu;\tau)
       \le\log\Xi_\beta
 \quad(\tau>0).
 \quad}
 \tag{SHM12}
\]
This remains valid for a very rare selected family with its actual mass. It pays the difference of these two observables; it does not bound either observable itself by a constant.

## 4. A lower bound for the original fine-count remainder

Let \(\lambda\) be an original count submeasure of mass at most one that dominates the count marginal of the particular \(\nu\) just considered. The logarithm in SHM8 is nonnegative, so SHM8 and SHM12 imply
\[
 \boxed{\quad
 \mathcal R(\lambda)\ge
 \theta\mathcal W_{\rm hull}(\nu;\tau_R)
       -C_{\theta,\beta,L},\qquad
 C_{\theta,\beta,L}=\log Z_{\theta,L}
                         +\theta\log\Xi_\beta.
 \quad}
 \tag{SHM13}
\]
In particular, use \(\lambda=\mu\) and
\(\nu_N=1_{\{M>0\}}1_{\mathsf D(S)}1_{\{S\subset\Lambda_N\}}P\).
Every actual finite retained hull is included in the same expectation. This is not the entropy of a selected conditional hull fiber.

Now take exactly the original SCE15/PS cutoff
\(N_R^{\rm box}=\lceil R\lceil\max(8,R^3)\rceil\rceil\).
Set \(\nu_R=\nu_{N_R^{\rm box}}\), \(\Gamma_R=\nu_R(M=1)\), and
\[
 \mathcal W_R^{\ge2}
  =\int 1_{\{M\ge2\}}
       \log_+\frac{\tau_R}{d(\mathfrak h)}\,d\nu_R .
 \tag{SHM14}
\]
This \(\Gamma_R\) is precisely SCE's original gated source entry, including its true double-vacuum exterior and original ordered bulk source weights. It is not a probability conditioned on count one. Since \(M=1\) forces \(d=1\),
\[
 \mathcal W_{\rm hull}(\nu_R;\tau_R)
       =\Gamma_R\ell_R+\mathcal W_R^{\ge2}.
 \tag{SHM15}
\]
Apply SHM13 also with
\(\lambda=\mu^{\ge2}=\mu-\mu_1\delta_1\) and
\(\nu=1_{\{M\ge2\}}\nu_R\). The full reference \(q\) stays unchanged:
\[
 \mathcal R(\mu^{\ge2})
       \ge\theta\mathcal W_R^{\ge2}-C_{\theta,\beta,L}.
 \tag{SHM16}
\]

The already proved SCE17 is the constant-error original identity
\[
 \left|\mathcal R(\mu)-\mathcal R(\mu^{\ge2})
              -\Gamma_R\ell_R\right|
       \le C_L+C_L/R.
\]
Combining it with SHM16, and absorbing that old paid allowance for sufficiently large \(R\), gives
\[
 \boxed{\quad
 \mathcal R(\mu)\ge
       \Gamma_R\ell_R+\theta\mathcal W_R^{\ge2}
                       -C'_{\theta,\beta,L}.
 \quad}
 \tag{SHM17}
\]
The singleton keeps its **complete** first-bin logarithm and coefficient one. It has not been counted again inside \(\mathcal W_R^{\ge2}\). Neither nonnegative term on the right has been proved small here.

For the retained CPG signed gap, CPG30 independently supplies its old constant comparison with \(\mathcal R(\mu)\). Thus, in exactly its original bin/count/hull notation,
\[
 \mathscr C^{\mathfrak h}_{N_R^{\rm box}}
       -\mathscr H^{\mathfrak h}_{N_R^{\rm box}}
 \ge \Gamma_R\ell_R+\theta\mathcal W_R^{\ge2}
                    -C''_{\theta,\beta,L}.
 \tag{SHM18}
\]
This does not assume the signed gap is nonnegative or small. It shows that subtraction of the original hull-given-count information cannot cancel the displayed original-mass logarithmic cost beyond the stated constant allowance.

## 5. Actual mass consequences and the still-unpaid requirement

For any deterministic \(D\ge1\), let
\[
 m_R(D)=\nu_R(d(\mathfrak h)\le D).
\]
The actual mass obeys
\[
 \begin{split}
 m_R(D)\log_+(\tau_R/D)
   &\le \mathcal W_{\rm hull}(\nu_R;\tau_R),\\
 [m_R(D)-\Gamma_R]\log_+(\tau_R/D)
   &\le \mathcal W_R^{\ge2}.
 \end{split}
 \tag{SHM19}
\]
Indeed the logarithm decreases with \(d\), and every singleton belongs to the set \(d\le D\). These inequalities keep the true \(m_R(D)\), however small. They are uniform in \(D\), so they also apply to any deterministically specified \(D_R\ge1\). For \(D\ge\tau_R\) the displayed factor is zero.

On exactly the original fixed-\(L\) collapse family, \(J_R\to\infty\). SHM17 and nonnegativity of its two explicit terms imply the necessary conditions
\[
 \mathcal R(\mu)=o(J_R)
 \quad\Longrightarrow\quad
 \Gamma_R\ell_R=o(J_R),\qquad
 \mathcal W_R^{\ge2}=o(J_R),\qquad
 \mathcal W_{\rm hull}(\nu_R;\tau_R)=o(J_R).
 \tag{SHM20}
\]
The first condition was already isolated by SCE. The new one controls the other-count mass over all small plane hulls, with its actual original weight. In conjunction with SHM19 it requires
\(m_R(D_R)\log_+(\tau_R/D_R)=o(J_R)\) for every such threshold sequence.

For any one fixed \(0<\theta<1\), SHM13 gives a lower bound on the lower limit of \(\mathcal R(\mu)/J_R\). Taking \(\theta\uparrow1\) only **after** that selected-radius lower limit yields
\[
 \liminf_R\frac{\mathcal R(\mu)}{J_R}
 \ \ge\
 \liminf_R
  \frac{\mathcal W_{\rm hull}(\nu_R;\tau_R)}{J_R}.
 \tag{SHM21}
\]
Both sides are nonnegative extended numbers, so the same conclusion holds when the right side is infinite. No uniform estimate as \(\theta\uparrow1\), and no radius-dependent choice \(\theta_R\), is asserted.

A positive lower bound for the right side of SHM21 would therefore be an obstruction for the actual original fine-count target. No such lower bound, positive typical hull mass, or original singleton lower bound is established by this manuscript. Conversely, SHM20's logarithmic small-hull condition alone does not prove that the rest of the within-bin likelihood variation is small. It is not promoted to an equivalence or a full PS16 solution.

## 6. Source, limit and formation boundaries

The direct mathematical inputs are the two exact accepted source chains: SCE for the full original reference bounds, unchanged first bin, original source entry and signed singleton identity; CPG for its particular plane hull, full-original conditional graft moment and signed-gap comparison. Their complete proofs, complete independent reviews and actual author acceptances are identified separately in the personal ledger. This actor authored both sources and actually accepted their b reviews; neither that old author role nor any new source reading supplies an independent SHM review vote. Source reading by root or b is not inherited.

The new deductions are SHM6–8's uniformly bounded fractional inverse count moment and its original conditional-entropy lower bound, SHM10–13's constant original-weight comparison of hull and count logarithms, and the combined lower bounds SHM16–21. CPG's conditional count moment and information payment, SCE's first-bin reference facts and exact singleton term, and the old PS spatial allowance retain their original credit. The entropy variational inequality and logarithm concavity are elementary techniques, not new general principles.

The current manuscript works in the already constructed original critical free state. The two imported source chains have already passed their finite identities with complete source normalizers and local partition observables at fixed \(R,L,N\). For each fixed retained box the hull/record family is finite. All sums here are finite, and the inverse-moment integral is nonnegative. Thus no entropy-continuity theorem for growing outer volumes, infinite conditional exploration, uniform outer-volume threshold in \(R\), or alteration of the original limiting order is needed. Afterwards \(R\) follows its original selected family at fixed \(L\), and \(L\) is last.

All original outside paths, positive and zero edges, source supports, dense gates, complete count probabilities, compact bins, overflow and cemetery contributions are retained. The logarithm's being zero on some count sectors does not delete those sectors from the measure or target. No fresh half-space, source-free comparison process, conditioned rare-fiber mass, current truncation or favorable endpoint selection is introduced.

Earlier reflection/surface estimates and the finite-time resolution calculation were preserved as unfinished checkpoints; neither supplies a theorem used above. The fresh peer 3.3.8 B46 report was read only as a published report and route comparison. Its HB proof, review, formation and primary censoring paper are not adopted inputs or reviewed here. Bounded web searches did not supply a new primary theorem. Their exact reading boundaries, including clipped navigation outputs, remain separate from the operative source ledger.

All new mathematics was formed and checked by hand. Python was restricted to self-written offline text/JSON/byte/hash/copy/time administration. No mathematics program, CAS, simulation, enumeration, received helper, old checker, Git CLI or AGENTS2 was used. Only this author's new directory is written; old author, reviewer, source, acceptance, checkpoint, peer, shared and canonical objects remain unchanged. No forbidden TCL directory is read, hashed or written.
