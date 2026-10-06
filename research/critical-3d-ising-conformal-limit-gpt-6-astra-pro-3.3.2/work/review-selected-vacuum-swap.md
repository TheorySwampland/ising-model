# Independent review of local vacuum replacement under complete surplus selection

Research date: 2026-10-06 UTC. Reviewer: radial_batch16, independent unit 3.3.2. The complete interaction manuscript batch16-interaction-selected-vacuum-swap.md, all sections and SV1–SV37, was read and reconstructed. The final reviewed version has 32,563 bytes / 448 lines, SHA256 32b88d1278491b3bca71e5caa3dabf37a60319b0994402c2217bad69cafda83f, Git blob a7b873611d51d627c1dc21c48bd053c1ac6be80e. Exact initial/final reading scopes and upstream bytes are in the companion ledger. All repository and earlier peer/own manuscripts remain unchanged.

## 1. Verdict

The selected-law replacement theorem passes at its stated normalization and projection. It controls the entire integer-count vacuum record on a finite translated template jointly with the original ordered source list, selected index, entire sourced current, and vacuum exterior. The reference retains the joint marginal of that base exactly and samples the local vacuum template independently of it in the prescribed infinite homogeneous state.

The rate has the native coefficient D_N. For a fixed template it gives

\[
D_N(z)\,\|Q_{N,z}-Q^{\rm ind}_{N,z}\|_{\rm TV}
\le C_Zz^4N^{-1/3}
\]

with the displayed choice of windows. The growing-template range 0<=gamma<1/6, its source-order/cloud weights, and the actual selected fractional surplus-loss bound also pass. They are genuine statements about the original surplus-selected probability. They neither control the remaining source-position covariance nor remove D_N from the TV estimate.

The added fixed-finite-source parity construction in SV34 is valid. It constructs the prescribed sourced current by a bounded local tilt and finite count resampling and transfers double-vacuum component finiteness. Its constants are not used uniformly in a growing source set.

## 2. Original measure, source indices and reference mass

For an ordered even list P and selected index I, let rho_I=c_I-2, where c_I counts occurrences in the component of p_I in the original total T=n_s+n_v. Only the source boundary reduces the list modulo two. Each marked total component has even occurrence count, so rho_I>=0, rho_I<=m-2, and the two-label sector vanishes, including a repeated pair.

The raw augmented measure U_f sums every list, index and all three currents with coefficient

\[
\frac{z^m}{m!}\prod_j f(p_j)\,g_{A(P)}.
\]

The auxiliary third current n'_v is independent vacuum under this raw law. It is not included in T. Pair switching at the original selected index gives

\[
g_A E\rho_I
=\sum_{j\ne I}G(p_I,p_j)g_{A\triangle\{p_I\}\triangle\{p_j\}}-g_A.
\]

Summing indices and the complete even series yields

\[
\mathcal U_f(\rho_I)=z^2v_fM_f-zM_f'=W_f=M_fD_f.
\tag{SVR1}
\]

The factorial is the one for distinct indices, even when their physical sites coincide. The fourfold repeated-site coefficient already ensures W_f>0 for any nonzero nonnegative f and z>0 in the intended finite or fixed-scale model. The unnormalized statements do not divide by W_f if it vanishes.

During the final notation audit, two displayed source identities in the author text still used an ordinary two-site set where the two occurrence positions could coincide. They were corrected to separate singleton symmetric differences, both in SVR1's source partner and in the SV30 coefficient reconstruction. This is necessary literally: for four occurrences at one site, the first identity must give 3 times 1 minus 1 equals 2. The current experiment and the reconstructed coefficients already used occurrence parity. The initial and intermediate complete manuscripts were retained, and the final byte difference was checked to contain only these two source-set corrections and the inverse-Binder wording clarification discussed below.

The base Y contains (P,I), all of n_s, and all n_v counts on edges not entirely inside B=p_I+Lambda_s. Let L and L' be the n_v and n'_v records on p_I+E_*. Under the selected augmented law, n'_v remains independent of the original experiment, since rho_I does not use it. Therefore the reference law of (Y,L') has exactly the original Y marginal. In finite Gamma its local kernel is omega_(Gamma,p_I,E_*), which may depend on p_I. Only after the critical homogeneous limit does this become a fixed template law omega_* independent of Y.

Both full laws have mass one; their far restrictions have the same unnormalized mass; their source-weighted versions again have identical finite mass. There is no division by the far probability and no replacement of the selected index by an unbiased mark. The reference is a law of the specified projected record; it does not assert a new global vacuum current obtained by arbitrary pasting across the omitted annulus.

## 3. All-count involution and the exact density difference

For U=n_v+n'_v take all full positive components meeting p_I+A_*. On the good event that they lie in B, swap their two vacuum colors; otherwise do nothing. The decision, selected components and U are invariant. A complete component has zero crossing count in each color and even source boundary in each vacuum color. Exchanging its complete count vectors preserves the product factorial weight and both vacuum boundaries.

For each fixed (P,I), this involution S preserves the exact raw current product and fixes n_s. It also fixes Y on every configuration. On the good event L composed with S equals L', and L' composed with S equals L; on its complement S is the identity. Hence Delta rho=rho_I composed with S minus rho_I is antisymmetric and vanishes on the bad event.

The exact selected difference is

\[
\begin{aligned}
W_f[Q_f(H)-Q_f^{\rm ind}(H)]
={}&\mathcal U_f(\Delta\rho\,H(Y,L'))\\
&+\mathcal U_f\{\rho_I1_{\rm bad}
 [H(Y,L)-H(Y,L')]\}.
\end{aligned}
\tag{SVR2}
\]

This verifies SV12 before estimating either term. Since the base is fixed,

\[
\mathcal U_f(\Delta\rho\,J(Y))=0.
\tag{SVR3}
\]

For a product test the same involution gives the half-difference formula SV13. Both identities survive every source-only weight and event. In particular H=J(Y), including a source-position test alone, makes both terms in SVR2 identically zero. This is an exact marginal identity, not a small-error argument.

## 4. Wiring is used only to identify the density change

On the far event every occurrence except the selected one lies outside B. Repetitions among those exterior occurrences remain allowed. Write K=c_I-1 and let M_B count all exterior occurrences belonging to nonroot original total components meeting B. The exterior wired count is

\[
\widehat K=K+M_B,\qquad
\rho_I=\widehat K-1-M_B.
\tag{SVR4}
\]

Every relevant source-to-B path can be stopped at its first entry. Thus its exterior part, with crossing edges retained, certifies exactly that its original component meets B. Wiring can merge the different original components, but their complete occurrence counts add. The identity does not say that wiring preserves native surplus.

The original exterior is unchanged by S, so the two wired counts agree. Therefore

\[
\Delta\rho=-[M_B\circ S-M_B],\qquad
\mathcal U_f(1_{\rm far}|\Delta\rho|)
\le2\mathcal U_f(1_{\rm far}M_B).
\tag{SVR5}
\]

This is the consequential density comparison. Its right side uses the original total n_s+n_v, and the auxiliary vacuum has integrated to one. It bounds a root-excluding attachment count, rather than declaring a sourced arm rare.

## 5. Full raw nonroot sum and exact Taylor normalization

The needed input is the raw M_B estimate itself, not merely the older M_B/widehat K remainder. For a root u and odd exterior occurrence list p, set F_u=g_{ {u} triangle A(p)}. For an inner-boundary vertex y, the root-excluded source count satisfies

\[
F_u E M_y
\le2\sum_{i<j}G(y,p_i)G(y,p_j)
g_{\{u\}\triangle A(p\setminus\{i,j\})}.
\tag{SVR6}
\]

The first switch at y,p_i retains exclusion of u. In the other current both y and u are sources; the component of y avoiding u must contain another surviving source, represented by some remaining index j. A second switch, after adding a vacuum only for this upper bound, cancels the intermediate normalizer g_(E_i). Summing ordered i,j produces the factor two. Equal physical sites are not deleted together except when both selected indices are explicitly removed.

First entry bounds M_B by the sum of these M_y over the inner boundary. Each y is distinct from every source used in this argument because the far event is retained until this step. In the full list sum, selecting I gives m/m!=1/(m-1)!, and the remaining twice-unordered pair gives

\[
\frac{2\binom a2}{a!}=\frac1{(a-2)!}.
\]

The two removed positions produce ell_f(y)^2. The residual odd series is the full H_(f,u)=<sigma_u sinh(z f.sigma)>. Consequently

\[
\frac{\mathcal U_f(1_{\rm far}M_B)}{M_f}
\le \frac{z^3}{M_f}\sum_u f(u)H_{f,u}(z)
\sum_{y\in\partial_{\rm in}B_{u,s}}\ell_f(y)^2.
\tag{SVR7}
\]

This proves SV22–SV23 with the original denominator. One-mark pairing gives H_(f,u)<=z ell_f(u) exp(z^2v_f/2) coefficientwise, with (2j+1)!!/(2j+1)!=1/(2^j j!). Every order is retained.

For the auxiliary failure term, dropping rho_I only after keeping the original raw list gives the moment series with coefficient m(m-2). Pairing sums it exactly to

\[
\sum_{m\ge4,\ m\ {\rm even}}
\frac{m(m-2)z^m(m-1)!!v_f^{m/2}}{m!}
=z^4v_f^2e^{z^2v_f/2}.
\tag{SVR8}
\]

After the infinite homogeneous limit, its arm probability is independent of the selected location. At arbitrary finite Gamma the actual Gamma-dependent probability stays inside the positive source sum; no domain ordering of arbitrary current arms is used.

## 6. TV, fractional loss and the near-source term

In SVR2 use |H|<=1. SVR5 costs twice the raw M_B mass and the failure difference costs twice its selected mass. Because both compared far measures have identical mass, one half of this test supremum is TV. The exact factor D_f/W_f=1/M_f gives precisely

\[
D_f\,{\rm TV}_{\rm far}
\le \mathscr A_f(s,d)+\mathcal B_f\eta_*(s).
\tag{SVR9}
\]

Equivalently, a test between zero and one uses the zero total mass of Delta rho to gain the same half factor. Thus there is no factor-of-two loss hidden in the stated TV convention.

The actual selected fractional surplus loss also passes independently. On the positive-density support, rho_I R_I=(rho_I-rho_I composed with S)_+. At rho_I=0 this positive part is zero. Involution symmetry on the far event then gives

\[
D_f E_{\widehat{\mathcal R}}[R_I;{\rm far}]
=\frac{\mathcal U_f(1_{\rm far}|\Delta\rho|)}{2M_f}
\le\mathscr A_f(s,d).
\tag{SVR10}
\]

There is no auxiliary failure term here, because the chosen swap is the identity on that failure. The theorem controls net lost occurrence count. It does not bound every individual partner-connectivity change that might cancel in c_I.

For the near term, the actual selected coefficient with a second chosen occurrence is

\[
K_{m,1}(x,y,B')
\le\sum_{a\ne b\in B'}G(x,p_a)G(y,p_b)
g_{A(B'\setminus\{a,b\})}.
\]

The G_xy g_(B') term cancels against its GKS lower bound in the full selected coefficient. Choosing the two exterior indices then gives z^4M_f C_b(f), with no covariance-decoration term. This is the freshly reread CS32–CS34 proof and proves SV30. The near event is at most the number of remaining indices within distance d, including repeated positions at zero distance.

## 7. Native profiles, weights and growing templates

For the full exact Gaussian source, v_f=1, sum f ell_f=1, ||ell_f||_infinity^2<=C chi_N/N^3 and ||f ell_f||_infinity<=CN^-3. Therefore the raw nonroot, auxiliary, and near terms are respectively bounded by

\[
C_Zz^4(1+s)^2\chi_N/N^3,\qquad
C_Zz^4\eta_*(s),\qquad
Cz^4(1+d)^3/N^3.
\]

The RS input supplies eta_*(s)<=min(1,C|A_*|/(s-r-1)). These are exactly the three terms in SV1. The source-order/radial envelope changes the numerator source to g_N=V_N^-1/2 w_(sqrt(2)N) and the tilt to tau=e^theta z. It keeps the original W_N, and after multiplication by D_N it keeps the original M_N. The widened variance is bounded, not set to one. Its bounded profile and MGF supply all constants claimed for the weighted finite measures.

When r_N=O(N^gamma) and |A_*|=O(N^(3gamma)), choose s=d=floor(N^(gamma+1/3)). The arm and nonroot terms are O(N^(2gamma-1/3)); the near term is O(N^(3gamma-2)). This proves the logarithmic integrability exactly for the displayed sufficient range gamma<1/6. A fixed template gives gamma=0. Sparse templates may use their actual endpoint cardinality.

The available Binder lower bound only yields a possibly growing upper bound for 1/B_N. Dividing the established D-weighted majorant by that bound does not prove unweighted TV convergence. This is a limitation of the available bounds, not a lower bound on the actual inverse Binder quantity or a counterexample to selected TV convergence.

## 8. Fixed-source parity transport and passage to all counts

SV34 can be verified without an infinite product. At the homogeneous critical coupling t=tanh(beta_c), the odd-edge set eta in a finite graph has probability proportional to t^|eta| in its source class. For a fixed finite F with boundary A, eta mapsto eta triangle F is a bijection between the vacuum and A classes. Hence

\[
E_{\mu_0}t^{|F|-2|\eta\cap F|}=g_A,\qquad
R_{A,F}=\frac{t^{|F|-2|\eta\cap F|}}{g_A}.
\tag{SVR11}
\]

This local density is bounded by t^-|F|/g_A, and g_A>=t^|F|. Given parity, all edge counts have the independent even/odd factorial kernels with cosh/sinh normalizers. Tilt a vacuum current by R, flip parity on F, and resample only F's count kernels. All outside counts are unchanged; their parity also is unchanged. The result is exactly mu_A, including the integer multiplicities.

At fixed F the tilted test and resampling operation are bounded functions of finitely many original counts. Fixed-source spin convergence gives convergence of g_A, uniformly bounded away from zero for this F. Local vacuum count convergence then proves the sourced-current identity on every cylinder in the prescribed infinite law. This identifies that law directly, rather than postulating a global Radon–Nikodym derivative of an infinite product.

Append an independent vacuum. The bounded tilt preserves almost sure finiteness of all components of the original double-vacuum total. Changing finitely many edges can only split such components or join the finitely many components meeting their finitely many endpoints. Their union is finite. Thus every component of n_A+n_0 is finite for this fixed A. The proof supplies no uniform bound for moving or growing sources, and none is used in the Taylor summation.

The fixed-target swap is itself a finite-edge map: explore A_* inside B and require zero crossing counts at each discovered component boundary. Its preservation of the full infinite pair law follows on cylinder tests and then by the monotone-class theorem. No assumption of component finiteness is needed to construct this truncated swap.

For the other nonlocal counts, first fix a finite occurrence list and record its finitely many marked total components. Their exact records, including zero crossing counts, are cylinders, and their limiting masses sum to one by the preceding fixed-A localization. A finite-family truncation passes every bounded function of c_I,K,M_B,widehat K; it also applies to the transformed total, whose raw marginal is the same. Add a base cylinder, pass the equality, then extend equality of finite measures to arbitrary base tests. This does not assert continuity of arbitrary exterior events under weak convergence.

Finally keep the original Gaussian amplitude, remove finite source-support and order cutoffs with the positive factorial majorants, and only then vary N, windows and templates. The weighted versions provide the absolute envelopes for signed radial/source-order tests. All current count sums remain complete.

## 9. Consequence for the unresolved flow

The proof closes a concrete joint comparison that conditional color localization at a fixed total did not supply. It changes an observed vacuum-color coordinate while paying for the resulting original selection-density change.

Its base Y nevertheless contains the source positions and the entire sourced current with the original exterior. The new law has exactly the same Y marginal, as SVR3 proves even for F=1. It cannot estimate the remaining pair-Palm profile h_(N,z;s,d)(u), compare its values at macroscopic roots, or show that its covariance with the centered radial source score has a Cauchy logarithmic primitive.

Pair switching into the RP law is a total-current identity; a vacuum-color test is generally not a function of that total. The RP experiment also has two source sets that may both be nonempty, with a forced root-to-partner connection. No auxiliary-vacuum arm estimate is silently applied there. Fixed pure-power normalization, persistent non-Gaussianity, full-field uniqueness and the conformal/OS conclusion remain open.

This review used exact analytical reconstructions. No mathematical executable, source sampling, graph enumeration or integer-count truncation was used as verification. Python through uv was used only for file-byte metadata.
