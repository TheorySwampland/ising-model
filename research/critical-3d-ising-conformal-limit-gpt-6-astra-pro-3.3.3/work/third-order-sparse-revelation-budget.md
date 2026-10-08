# A source-normalized third coefficient for sparse allocation revelation

Ising 3.3.3. Author: transport_review. Written 2026-10-08 UTC. This is an author-frozen candidate for complete nonauthor review, not an adopted theorem or a solution of the uniform weak-observation problem.

The result controls the cubic Taylor coefficient of the **actual averaged sparse-revelation posterior variance**, uniformly in the observation window and the original source, when incident spin coupling is bounded. It applies in particular to the prescribed fixed critical cubic model and its full Gaussian source. Its bound is proportional to the original weak-observation coefficient A, not to the trace of the observation covariance. The fourth and higher remainder is not controlled uniformly. No mathematical program or numerical experiment was run.

## 1. Complete setup and statement

First take a finite free zero-field ferromagnetic pair-Ising model, with finite couplings J_xy≥0 and a fixed deterministic bound

\[
 \sup_x\sum_{y:y\sim x}J_{xy}\le B<\infty.
 \tag{TR1}
\]

Let σ and τ be independent original replicas. For the unchanged nonzero nonnegative source w, define

\[
 X=\sum_x w_x\sigma_x,\quad Y=\sum_xw_x\tau_x,\quad
 C=V=EX^2>0,\quad q_x=\sigma_x\tau_x,
\]
\[
 m=E[(X^2+Y^2)/(2V)\mid q]=E[X^2/V\mid q],\qquad Em=1,
\]
\[
 G_{ij}=E\sigma_i\sigma_j,\quad F_i=E(X\sigma_i),\quad
 s_i=F_i^2/V,\quad c_{ij}=G_{ij}^2.
 \tag{TR2}
\]

The equality in m uses replica interchange. All expectations without an explicit qualification use the original two-replica law. The allocation is not sampled under a source-biased replacement prior. In particular, q is centered and its covariance matrix is c, with c_ii=1.

Fix a finite observation index set I and deterministic u_i≥0 such that

\[
 M=D_uc_ID_u\preceq\mathrm{Id},\qquad
 a_i=u_i^2,\qquad A=\sum_{i\in I}a_i s_i^2.
 \tag{TR3}
\]

Here D_u is diagonal, and Id is the identity matrix. The diagonal of M≤Id, together with c_ii=1, implies 0≤u_i≤1. Given t∈[0,1], independently reveal coordinate i with probability p_i=t a_i. Let J be this independent random subset. The full record contains J and q_J, including absence flags. Set

\[
 m_S=E[m\mid q_S],\quad V_S=\operatorname{Var}(m_S),\quad
 \mathcal E(t)=E_J V_J
 =\operatorname{Var}E[m\mid J,q_J].
 \tag{TR4}
\]

J is independent of the original spins and source; the last equality uses E[m|J]=1. The conditional expectations in V_S have their actual allocation atom probabilities as denominators.

Write

\[
 g_*=\tanh B,\qquad \eta=(1-g_*)/2>0,\qquad
 d_*=1-g_*^4>0,
\]
\[
 \ell_{ij}=E[(m-1)q_iq_j]
 =\frac{G_{ij}}{V}\operatorname{Cov}(X^2,\sigma_i\sigma_j),
 \quad i\ne j,
\]
\[
 L_0=\sum_{i<j}a_i a_j\ell_{ij}^2,
 \qquad
 L_{\rm er}=\sum_{i<j}a_i a_j
 \frac{\ell_{ij}^2}{1-c_{ij}^2}.
 \tag{TR5}
\]

Any fixed ordering of I is used in unordered sums. At a fixed finite experiment, E(t) is a polynomial and

\[
 \mathcal E(t)=t^2L_{\rm er}+t^3T_3+O_I(t^4),
\]
\[
 T_3=\sum_{i<j<k}a_i a_j a_k
 (V_{\{i,j,k\}}-V_{\{i,j\}}-V_{\{i,k\}}-V_{\{j,k\}}).
 \tag{TR6}
\]

**Third-coefficient theorem.** Under (TR1)–(TR3),

\[
 0\le L_{\rm er}\le\frac{2A}{d_*},\qquad
 \boxed{-\frac{4A}{d_*^2}\le T_3
 \le\frac{A}{\eta^3d_*^2}.}
 \tag{TR7}
\]

In particular |T_3|≤A/(η³d_*²), since η≤1/2. These constants depend only on B. They do not depend on graph size, source support, number of observed coordinates, or Σ_i u_i². The quadratic estimate is the earlier ER11a finite-energy refinement of peer WA14, reconstructed below for a self-contained statement. The new step is the trace-free control of T_3.

For the actual nearest-neighbor critical cubic model take B=6β_c. At each fixed real R use the **full** source w_R(x)=exp(−|x|²/(2R²)), with any finite I and any admissible final strengths; in particular the original source-adapted choice u_i²=s_i/(cs)_i is allowed. The constants in (TR7) are then fixed-model constants, uniform in R and I. No power-law or H/SQ premise is needed for (TR7).

## 2. Finite energy, allocation atoms and two source budgets

Given all other spins in a finite free model,

\[
 P(\sigma_i=\varepsilon\mid\sigma_{-i})
 =\frac{1+\varepsilon\tanh(\sum_jJ_{ij}\sigma_j)}2
 \ge\eta\quad(\varepsilon=\pm1).
 \tag{TR8}
\]

For i≠j, multiply the conditional spin mean by σ_j and average. Ferromagnetic nonnegativity and the same field bound give 0≤G_ij≤g_*. Thus 1−c_ij²≥d_*.

The original allocation also has uniform one-coordinate conditional probabilities at least η. Indeed, condition first on all σ and on τ_{-i}. The original replicas are independent, so the law of τ_i is its ordinary one-spin Ising conditional law. Both choices of q_i=σ_iτ_i have probability at least η. The values of q_{-i} are determined by this conditioning. Taking its conditional average therefore proves

\[
 P(q_i=\varepsilon\mid q_{-i})\ge\eta.
\]

The same bound holds on conditioning on any smaller subset of other q coordinates. Sequential conditioning consequently gives, for every finite S,

\[
 P(q_S=z)\ge\eta^{|S|}
 \quad(z\in\{-1,+1\}^S).
 \tag{TR9}
\]

This uses the original replica law and not a presumed ordinary pair-Ising representation of q. In particular every pair and triple atom below has positive actual probability.

The source coefficient identity in (TR5) is inherited from peer QB/WA and follows directly by replica independence. GKS and the repeated-label Lebowitz bound give

\[
 0\le\ell_{ij}\le2G_{ij}\sqrt{s_i s_j}.
\]

With v_i=u_i s_i, the already proved peer WA14 computation is

\[
 L_0\le4\sum_{i<j}a_i a_j c_{ij}s_i s_j
 =2\left(v^TMv-\sum_i a_i^2s_i^2\right)
 \le2A.
 \tag{TR10}
\]

This and 1−c_ij²≥d_* prove the quadratic part of (TR7). No source resampling is used in this coefficient contraction.

A second budget will eliminate the third observation coordinate. For any original vertex i, even one outside the observation index set, let h_j=u_j c_ij for j∈I. Covariance Cauchy–Schwarz for q_i and Σ_j h_j u_j q_j gives

\[
 \|h\|_2^4
 =\left[E\left(q_i\sum_j h_j u_jq_j\right)\right]^2
 \le E q_i^2\,h^TMh\le\|h\|_2^2.
\]

Dividing only when this norm is positive yields

\[
 \sum_{j\in I}a_j c_{ij}^2\le1.
 \tag{TR11}
\]

This is an operator/covariance budget, not a row-sum or trace estimate. The square here is c_ij²=G_ij⁴, not G_ij². The same covariance argument appears in the original weak-observation projection/normalization mechanisms; its application to the remainder terms below is the relevant use.

## 3. The exact triple Gram representation

Global reversal of the second original replica takes q to −q and leaves the quadratic source unchanged. Therefore m and each conditional m_S have even versions. For an empty or singleton S, m_S=1 and V_S=0.

For a distinct pair e={i,j}, let ψ_e=q_iq_j. Every even function on its two bits is affine in ψ_e. Thus

\[
 m_{\{i,j\}}-1
 =\frac{\ell_{ij}}{1-c_{ij}^2}(\psi_e-c_{ij}),
 \qquad V_{\{i,j\}}=\frac{\ell_{ij}^2}{1-c_{ij}^2}.
 \tag{TR12}
\]

For three distinct sites S={i,j,k}, the even functions have the basis 1, ψ_ij, ψ_ik, ψ_jk. Let l=(ell_ij,ell_ik,ell_jk)^T and let B_S be the covariance matrix of these three ψ coordinates. Its diagonal D_S has entries 1−c_e². Its zero-diagonal remainder H_S=B_S−D_S satisfies

\[
 (H_S)_{\{i,j\},\{i,k\}}
 =c_{jk}-c_{ij}c_{ik},
 \qquad 0\le(H_S)_{\{i,j\},\{i,k\}}\le c_{jk}.
 \tag{TR13}
\]

Indeed E(ψ_ij ψ_ik)=c_jk. The original GKS inequality G_jk≥G_ij G_ik and nonnegativity allow squaring to obtain c_jk≥c_ij c_ik. The other entries are obtained by permuting labels. This does not assert a Loewner ordering from entrywise inequalities.

For any real coefficient vector z, (TR9) bounds the actual variance of z·ψ by η³ times the unweighted sum over all eight q configurations. Under the uniform law, the three ψ characters are orthogonal, centered and of unit norm. Subtraction of the actual mean adds a nonnegative constant square to that uniform second moment. Hence

\[
 z^TB_Sz
 =\sum_qP(q_S=q)(z\cdot(\psi(q)-c))^2
 \ge8\eta^3\|z\|_2^2.
 \tag{TR14}
\]

In particular B_S is invertible with ||B_S^{-1}||≤(8η³)^{-1}. The normal equations for m_S−1 in this exact even-function basis are B_S b=l. Consequently

\[
 V_S=l^TB_S^{-1}l,\qquad
 \sum_{e\subset S,|e|=2}V_e=l^TD_S^{-1}l.
 \tag{TR15}
\]

The inverse matrix is the actual posterior Gram inverse; it is not replaced by the uniform-sign covariance. The finite-energy estimate controls this fixed three-dimensional inverse and does not claim a dimension-independent inverse for an arbitrary large revealed set.

## 4. Resolvent decomposition and summation without a trace

Write B=D+H for one triple. The exact second resolvent identity gives

\[
 B^{-1}-D^{-1}
 =-D^{-1}HD^{-1}
   +D^{-1}HB^{-1}HD^{-1}.
 \tag{TR16}
\]

Thus V_S−Σ_e V_e=−P_S+Q_S, where

\[
 P_S=l^TD^{-1}HD^{-1}l\ge0,\qquad
 Q_S=(HD^{-1}l)^TB^{-1}(HD^{-1}l)\ge0.
 \tag{TR17}
\]

The first sign uses l≥0 and entrywise H≥0; the second uses positive definiteness. No sign is asserted for their difference.

For the negative contribution define, for each i∈I, the vector z^(i) with z_j^(i)=u_j ell_ij for j≠i and z_i^(i)=0. Using D_ee≥d_* and (TR13), and then summing each shared-endpoint pair once, gives

\[
 \begin{aligned}
 P_{\rm tot}&:=\sum_{i<j<k}a_i a_j a_k P_{\{i,j,k\}}\\
 &\le\frac1{d_*^2}\sum_i a_i
      \sum_{\substack{j,k\ne i\\j\ne k}}
         a_j a_k\ell_{ij}\ell_{ik}c_{jk}\\
 &\le\frac1{d_*^2}\sum_i a_i (z^{(i)})^TMz^{(i)}
 \le\frac1{d_*^2}\sum_i a_i\sum_{j\ne i}a_j\ell_{ij}^2
 =\frac{2L_0}{d_*^2}\le\frac{4A}{d_*^2}.
 \end{aligned}
 \tag{TR18}
\]

The j,k ordered sum in the first bound accounts for the factor two of each off-diagonal term in P_S. Inserting its nonnegative diagonal gives the next bound. No unweighted count of third vertices occurs.

For the positive contribution put b_*=8η³. Each row of H has two possibly nonzero entries. Thus (TR13), (TR14), D_ee≥d_* and (x+y)²≤2x²+2y² give

\[
 Q_{\{i,j,k\}}
 \le\frac{2}{b_*d_*^2}\left[
 \ell_{ij}^2(c_{ik}^2+c_{jk}^2)
 +\ell_{ik}^2(c_{ij}^2+c_{jk}^2)
 +\ell_{jk}^2(c_{ij}^2+c_{ik}^2)\right].
 \tag{TR19}
\]

Summing instead first over each unordered pair makes the remaining coordinate unambiguous:

\[
 \begin{aligned}
 Q_{\rm tot}&:=\sum_{i<j<k}a_i a_j a_k Q_{\{i,j,k\}}\\
 &\le\frac{2}{b_*d_*^2}
 \sum_{i<j}a_i a_j\ell_{ij}^2
       \sum_{k\in I\setminus\{i,j\}}a_k(c_{ik}^2+c_{jk}^2)\\
 &\le\frac{4L_0}{b_*d_*^2}
 \le\frac{8A}{b_*d_*^2}
 =\frac{A}{\eta^3d_*^2}.
 \end{aligned}
 \tag{TR20}
\]

The penultimate coordinate sum is at most two by (TR11). This is the step which avoids Σ_k a_k. Combining T_3=−P_tot+Q_tot with (TR18) and (TR20) proves both sides of (TR7).

## 5. The actual polynomial coefficient and the unpaid remainder

For every finite I the true mask average is exactly

\[
 \mathcal E(t)=\sum_{S\subseteq I}
   t^{|S|}\left(\prod_{i\in S}a_i\right)
   \left(\prod_{i\notin S}(1-ta_i)\right)V_S.
 \tag{TR21}
\]

Empty and singleton contributions vanish. Its quadratic coefficient is therefore Σ_pairs a_i a_j V_ij=L_er. A triple's positive contribution at cubic order is a_i a_j a_k V_ijk, while the three contained pairs contribute the three negative terms from their absence factors. This proves the exact formula (TR6), without using a formal likelihood series with an omitted denominator.

It follows that, at each fixed finite experiment,

\[
 \mathcal E(t)
 \le\frac{2A}{d_*}t^2
     +\frac{A}{\eta^3d_*^2}t^3+O_I(t^4).
 \tag{TR22}
\]

The remainder notation is only finite-experiment notation. No bound |remainder|≤const·t⁴A with constants independent of I has been proved. Nor does coefficient control through cubic order imply a uniform inequality for any fixed t>0 as I grows. Higher revealed sets have new even characters, larger Gram matrices and higher inclusion-exclusion cancellations; the three-coordinate inverse bound (TR14) is not a solution of that problem.

The existing ER comparison, itself an application of the older EG/LG binary-regression and hybrid mechanisms together with peer WA's BSC Bayes algebra, bounds each true BSC/Gaussian even posterior variance by E(t), at the stated squared strengths/SNR. A new uniform E(t)≤Kt²A would therefore suffice for both weak observations. The present theorem does not provide that bound, and a failure of this stronger erasure target would not itself disprove either weak-channel estimate.

## 6. Fixed R, actual free state and the full Gaussian source

For the prescribed nearest-neighbor critical model, finite free boxes satisfy (TR1) with B=6β_c. The original critical coupling is fixed and finite; no numerical estimate for it is used. Thus η and d_* in this note are fixed positive model constants, the same in every outer box and at every R.

Fix R, a finite observation index set I and final deterministic u. For a finite positive source cutoff, first exhaust free outer boxes. The required original spin moments converge. The finite allocation atom bound (TR9) passes to each fixed finite atom. In particular the triple covariance matrices retain the same positive lower bound, so all pair/triple posterior variances and the displayed coefficients converge.

If u is chosen from the final actual covariance, it is held fixed throughout this passage. Finite-free GKS comparison gives 0≤c_H≤c entrywise. For signed z,
z^TD_uc_HD_uz≤|z|^TD_ucD_u|z|≤||z||².
Thus the same operator constraint is valid in the finite boxes. This uses nonnegative entries and absolute vectors, not a false entrywise-to-Loewner inference.

Next restore the complete source at this fixed R. The Gaussian weights are summable, so source sums and their squares converge uniformly on the original spin space under cutoff removal. Once a nonzero fixed part of the source has been retained, V is bounded below by its positive diagonal contribution. Consequently all normalized quadratic source observables and their conditional expectations on each fixed q_S converge uniformly. The finitely many F_i, s_i, A and ell_ij converge as well. This passes (TR5)–(TR7) and (TR21) to the original full Gaussian source. Conditional expectations on the entire infinite allocation need not be interchanged with an outer-volume limit: m_S can directly be defined by the quadratic source and the finite q_S, and the tower property then identifies it with E[m|q_S].

Only after these fixed-source and finite-observation passages may R and I vary. The bounds for L_er and T_3 are uniform over those choices because their constants depend only on β_c. The polynomial remainder has not acquired such uniformity. The source-adapted final u is admissible by the already proved WA19–20 normalization; it is never recomputed from an intermediate source cutoff during this passage.

## 7. Provenance, contribution and review boundary

The physical source, exact ell_ij coefficient, its nonnegativity and the L_0≤2A estimate remain peer 3.3.6 QB/WA inputs. This proof reconstructs their required algebra and keeps their original nonnegative-source assumptions. The pair denominator formula and the sparse-mask interface were written in the separate exploratory ER note. Its fixed-cubic finite-energy refinement ER11a was supplied by foundation_audit. That pair refinement and the elementary covariance-root budget are not claimed as new here.

The older own-unit EG5/EG10a and LG3–LG4 already supply the conditional binary-regression, exponential scalar Gaussian variance bound and hybrid-coordinate mechanism. The separately frozen ER postfreeze attribution records their exact identities and historical review participation. They do not give a q-posterior DSS theorem or the needed uniform A-budget. This manuscript adds no new channel-comparison priority claim.

Peer 3.3.2's earlier TP11–TP13 in `infinitesimal-erasure-three-pin-energy.md` already use uniform incident-coupling finite energy, three-spin atom probabilities and uniform-sign orthogonality to control the complete finite-bit Gram inverse. Its target is the odd original spin source X after complete mask-linear subtraction, under a rational mask. That finite-energy/Gram mechanism is an ancestor of (TR9), (TR14) and (TR15); it is not claimed as new here. The present original two-replica q-even target and the connected, A-normalized third mask coefficient differ from TP's three-pin Binder criterion and its Q⁴ remainder. After the T_3 derivation root identified this source; the author read LF 1–220, including the complete relevant Section 3, at the exact identity in the source ledger. No complete TP independent review or reading of its separate review is claimed.

transport_review reconstructed the q-even triple Gram representation and derived the resolvent split and trace-free negative/positive summations (TR12)–(TR20) during the present successor work, without a proof seed from root or foundation_audit. This independent reconstruction does not supersede the earlier finite-energy/Gram method just attributed. Root had asked for progress on the unresolved actual averaged budget. After the derivation, the author sent root and foundation_audit the candidate formulas and proof outline; root then requested this self-contained frozen manuscript. Receipt of that pre-freeze announcement must be disclosed in any later review, rather than described as first contact with the problem at the final freeze. Root supplied the TP source pointer after this derivation, and has not supplied a mathematical step of the T_3 derivation as of this freeze.

The source ledger preserves the exact ER/WA/WS/EG/LG/TP material used, and actual reading scopes. The peer QB ancestry is reported through WA; no new complete QB reading is claimed. This is bounded attribution, not a whole-repository or literature priority claim. No broad finite-graph scan, new simulation, or mathematical checker was used. The original complete weak-observation bound, averaged current fees, a fixed positive critical defect and the full non-Gaussian conformal scaling-limit conjunction remain open.
