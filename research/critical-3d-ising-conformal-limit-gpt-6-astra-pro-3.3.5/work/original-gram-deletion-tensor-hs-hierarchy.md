# DTH78: higher deletion-tensor HS fees under the original Gram law

**Unit:** Ising 3.3.5. **Natural batch candidate:** 78.
**Mathematical coauthors:** `/root/resume_cdf_reception` and `/root`.
Both are authors and have **0 independent votes**. This is an author draft,
not yet frozen or independently reviewed. The original critical 3D
non-Gaussian conformal scaling-limit problem remains **OPEN**.

The principal finite result is an initial Hilbert–Schmidt moment and
stretched-exponential hierarchy for all even deletion cumulant tensors.
It retains more labelled positive terms of the already paid PG source
derivative. The case of the second tensor is exactly the old DC/PT trace
fee; no new priority is claimed for that case or for PG's all-order sign
and network bounds. We also give the exact original moving-HS generator,
a nonnegative correction which cancels its ambient third-tensor pairing,
and the initial onset fee for the remaining third-difference production.
These results do **not** control the hierarchy at uniform positive time.

## 1. Original finite model and precise old premises

Take a finite loopless ferromagnetic Ising graph with finite couplings,
free boundary and zero field. Keep its full original source and rates

\[
 X=\sum_xw_x\sigma_x,\quad w_x\ge0,\quad
 G_{ij}=E_0\sigma_i\sigma_j,\quad F=Gw,\quad
 q_i\ge0,\quad qF\le w.
 \tag{DH1}
\]

Weighted field indices range over I_*={i:q_i>0,F_i>0}, with
s_i=√q_i σ_i, f_i=√q_i F_i and A=Cov_0(s). Original adaptation gives
Af≤f and rho_*=||A||op≤1. Every supported root current component is
contained in its root's positive-coupling connected component. The other
original observed blocks remain present; their partition/output factors
cancel and integrate to one in supported deletion differences, as in
BSR21a–c. No complete observed spectral cap is inferred from adaptation.

Keep the original source-plus-vacuum **integer-current** root-component
law Q_k, including positive even occupations and both physical marks
when the source and root coincide. Set

\[
 R_C(z)=\frac{Z_{V\setminus C}(h_z)/Z_{V\setminus C}(0)}
 {Z_V(h_z)/Z_V(0)},\quad
 d_C=\mu-\mu_C,\quad B_C=A-A_C,\quad M_C=\sum_{i\in C}q_i,
 \tag{DH2}
\]

where complement means/covariances are zero-extended, h_i=√q_i z_i,
and partitions use 2^{−|U|}. B_C is symmetric and entrywise nonnegative,
with trB_C=M_C; it is not assumed PSD. Define

\[
 P_{kij}=2f_kE_{Q_k}(B_C)_{ij},\quad T_0=\|P\|_{HS}^2,\quad
 g(C,D)=\langle B_C,B_D\rangle_{HS},
\]
\[
 \Pi_0(k,C,D)=\frac{4f_k^2}{T_0}Q_k(C)Q_k(D)g(C,D).
 \tag{DH3}
\]

This is the original once-Gram law; component independence is used only
under Q_k⊗Q_k before multiplication by g. If I_* is empty, the raw source
tensor vanishes and no normalized Pi0 or T0 inverse is formed. Otherwise
P_kkk=2f_kq_k>0 at an active root and g≥q_k² on its support. All ordered
indices and all physical coincidences remain included.

For r≥1 define the even deletion tensor

\[
 \mathscr D_C^{(2r)}=(-1)^{r-1}
 [\kappa_{2r,0}^{V}(s,\ldots,s)
       -\widetilde\kappa_{2r,0}^{V\setminus C}(s,\ldots,s)],\quad
 T_{r,C}=\|\mathscr D_C^{(2r)}\|_{HS}^2.
 \tag{DH4}
\]

Thus D_C^(2)=B_C and T_1=τ_C, the old trace fee. We adopt precisely
the already accepted PG10/PG23 and PT11–12 input:

\[
 \mathscr D_C^{(2r)}\ge0\text{ entrywise},\quad
 \partial^{2r}\log R_C(0)=(-1)^r\mathscr D_C^{(2r)},\quad
 \partial^{2r-1}(d_C)_u(0)=(-1)^{r-1}
                     \mathscr D_C^{(2r)}(u,\cdot).
 \tag{DH5}
\]

Those all-order deletion signs are PG/PT's finite internally proved
AM59 premise. They are not replaced here by an assertion that an external
CJN k=2 theorem supplies unproved higher orders. Opposite parities vanish.
With H_C=R_C² and L_C=M_C−|d_C|², every labelled term of
(−1)^n ∂i∂j ∆_z^{n−1}(H_C L_C)(0) is nonnegative, by those signs
and the exponential/Leibniz formulas. The old RP identity is
f_k E_Q[H_C L_C]=(C(z)r(z))_k, with r_k=Cov_z(X,s_k).
The old PG source-network estimate, with the full source fixed, is

\[
 (\Gamma_n)_{kij}=(-1)^n\partial_i\partial_j
                 \Delta_z^{n-1}(Cr)_k(0),\qquad
 \|\Gamma_n\|_{HS}\le(d_n/2)\|P\|_{HS},
\]
\[
 d_n=(-1)^n(\operatorname{sech}^4)^{(2n)}(0)>0,\qquad
 D_n^{\rm sc}=2^{-n}d_n. \tag{DH6}
\]

D_n^sc is a **scalar cost**, not a deletion tensor or component label.
In particular d_4=64256 and D_4^sc=4016. No new network or higher
fixed-matching assertion is made in this paper.

## 2. Exact labelled extraction of every higher-tensor power

Fix integers r,m≥1 and set n=2rm, N=n−1. In a term of ∆_z^N the
derivative occurrences are the distinguished i,j and N labelled groups
(ell_a^(1),ell_a^(2)); both physical values in a group are ell_a.
Occurrences and groups stay distinct even when physical indices agree.

Choose 2r−1 entire groups to differentiate L_C, and put i,j in one
distinguished two-block of the exponential expansion of H_C. That block
contributes −2B_ij. In L_C=−Σ_u d_u d_u, give exactly one occurrence
from each chosen group to the first d_u and the other to the second.
There are 2^(2r−1) different labelled subsets. Both complementary subsets
are retained: the two Leibniz factors are ordered. DH5 shows that after
the group values and u are summed these terms contribute
−2^(2r−1)T_{r,C}. Multiplication by the observed block is positive.

The remaining 2r(m−1) groups are partitioned into m−1 unordered chunks,
each containing 2r groups. In each chunk use two **unordered** H blocks
of size2r, with one occurrence of every group in each block. There are
2^(2r−1) such block partitions, since interchange of the two blocks
identifies complementary choices. Each block comes from 2logR_C and
therefore carries coefficient2. The two signs (−1)^r cancel. One chunk
thus contributes 2^(2r+1)T_{r,C}.

The number of choices of the L groups and chunks is

\[
 \frac{(2rm-1)!}
 {(2r-1)!((2r)!)^{m-1}(m-1)!}.
 \tag{DH7}
\]

There is no overcount. The original labelled term identifies its subset
of derivatives on L and the distinguished i,j H block. In the remaining
H partition, join its blocks by the original Laplacian groups. Every
chosen chunk is a connected pair of block vertices joined by 2r group
edges. Those connected components recover the chunks uniquely. Thus only
chunk permutations and the stated within-pair block exchange are divided
out. Equal numerical products due to physical coincidence do not identify
different labelled terms.

All unselected terms have the same sign by the old DH5 premise. Since
n=2rm is even, the retained inequality is

\[
 \partial_i\partial_j\Delta_z^{2rm-1}(H_C L_C)(0)
 \ge C_{r,m}(B_C)_{ij}T_{r,C}^m,
\]
\[
 C_{r,m}=\frac{2^{(2r+1)m-1}(2rm-1)!}
 {(2r-1)!((2r)!)^{m-1}(m-1)!}.
 \tag{DH8}
\]

The power of2 is the observed block, the ordered L split, and the m−1
unordered H-block pairs: 2·2^(2r−1)·[2^(2r+1)]^(m−1).
At m=1 no H chunk remains and C_{r,1}=2^(2r).

For any nonnegative component mark a_C define the original three-tensor
c[a]_{kij}=2f_k E_Q[(B_C)_{ij}a_C]. In particular c[1]=P. Taking
the original Q expectation in DH8 gives Γ_{2rm}≥(C_{r,m}/2)c[T_r^m]
entrywise. Therefore

\[
 \frac{\|c[T_r^m]\|_{HS}}{\|P\|_{HS}}\le A_{r,m},\qquad
 A_{r,m}=\frac{2^{1-m}D_{2rm}^{\rm sc}
 (2r-1)!((2r)!)^{m-1}(m-1)!}{(2rm-1)!},\quad A_{r,0}=1.
 \tag{DH9}
\]

The exact unchanged Gram identity is

\[
 E_{\Pi_0}[a_C b_D]=\langle c[a],c[b]\rangle/T_0.
 \tag{DH10}
\]

Consequently, for arbitrary integers r,s≥1 and m,l≥0,

\[
 \boxed{E_{\Pi_0}[T_{r,C}^m T_{s,D}^l]
                 \le A_{r,m}A_{s,l}.} \tag{DH11}
\]

In particular E T_{r,C}≤D_{2r}^sc and E T_{2,C}≤4016.
For r=1, DH9 becomes D_{2m}^sc(m−1)!/(2m−1)!, exactly PT's pure
τ moment coefficient. This is a consistency check and preserves its
priority; the higher tensors r≥2 are the additional retained families.

## 3. Explicit stretched-exponential fees

Here a deliberately coarse explicit radius suffices; no sharpness claim
or improvement to PT's r=1 constants is intended. Fix 0<a<π/2. The
nonnegative sec^4 Taylor coefficients in DH6 give

\[
 D_n^{\rm sc}\le\frac{\sec^4(a)(2n)!}{2^n a^{2n}}.
 \tag{DH12}
\]

Set k_r=2r+1 and

\[
 B_r(a)=\frac{(2r)!(4r)^{4r}}{2^{2r+1}a^{4r}},\qquad
 K(a)=2\sec^4(a).
 \tag{DH13}
\]

The elementary multinomial bounds
(4rm)!≤(4r)^(4rm)(m!)^(4r) and (2rm)!≥(m!)^(2r) imply

\[
 \frac{(4rm)!(m-1)!}{(2rm-1)!}
 \le2r(4r)^{4rm}(m!)^{2r+1}.
\]

Substitution into DH9 and DH12, with
2r(2r−1)!= (2r)!, gives

\[
 A_{r,m}\le K(a)B_r(a)^m(m!)^{k_r}. \tag{DH14}
\]

We need tensor-norm interpolation, not independence of components.
For 0≤theta≤1, weighted Hölder under the nonnegative measure
2f_k B_C(i,j)Q_k(C) gives entrywise
c[T_r^(m theta)]≤P^(1−theta)c[T_r^m]^theta. Hölder in the ordered
HS sum then gives

\[
 \|c[T_r^{m\theta}]\|\le
 \|P\|^{1-\theta}\|c[T_r^m]\|^\theta.
 \tag{DH15}
\]

If an entry of P is zero, the underlying nonnegative measure is zero
and all these entries vanish; no zero division occurs. The endpoint
theta=0 or1 is read directly, without a 0^0 convention.

For every integer j≥1 choose m=ceil(j/k_r), theta=j/(k_r m).
Using K(a)≥1, m!≤m^m, m≤j and j^j≤e^j j!, DH14–15 imply

\[
 \frac{\|c[T_r^{j/k_r}]\|}{\|P\|}
 \le K(a)B_r(a)^{j/k_r}(m!)^{j/m}
 \le K(a)e^jB_r(a)^{j/k_r}j!.
 \tag{DH16}
\]

For alpha≥0 with x=e alpha B_r(a)^(1/k_r)<1, the positive exponential
series and the tensor triangle inequality therefore give

\[
 \frac{\|c[\exp(\alpha T_r^{1/k_r})]\|}{\|P\|}
 \le\mathcal B_{r,a}(\alpha):=1+K(a)\frac{x}{1-x}.
 \tag{DH17}
\]

The finite model has finitely many component sets and finite marks;
alternatively monotone partial sums justify the limiting positive series.
For a second order s≥1 and independently chosen radius0<b<π/2,
use DH10 and Cauchy–Schwarz to obtain

\[
 \boxed{E_{\Pi_0}\exp\left\{
 \alpha\|\mathscr D_C^{(2r)}\|_{HS}^{2/(2r+1)}
 +\beta\|\mathscr D_D^{(2s)}\|_{HS}^{2/(2s+1)}\right\}
 \le\mathcal B_{r,a}(\alpha)\mathcal B_{s,b}(\beta).}
 \tag{DH18}
\]

Here alpha,beta≥0 and their two separate x parameters are below1.
No independence under Pi0 or half-radius substitution was used. Zero
parameters give the exact corresponding factor1. These are initial
fees: DH18 does not insert the tensors at O_t or weight them by K_t.

## 4. Exact original moving-HS evolution

Return to the unchanged observation O_t=t s+B_t^raw, its innovation,
and the original generator L=½∆_z+μ·∇. Write C=Cov_z(s), C_C for the
zero-extended complement covariance, and

\[
 \Delta_C=C-C_C,\quad J_C=\|\Delta_C\|_{HS}^2,\quad
 \Xi_C=\nabla\Delta_C,\quad S=d_C+d_D,\quad
 Y=|d_C|^2+|d_D|^2,\quad m=M_C+M_D,
\]
\[
 K=R_C^2R_D^2,\quad
 V=-m+3Y-2|d_C-d_D|^2=-m+2|S|^2-Y.
 \tag{DH19}
\]

The old SLP/AC quotient calculation gives Lμ=0, L_Cμ_C=0 and
Ld_C=−C_Cd_C. Differentiating the first two equations yields

\[
 LC=-C^2,\quad LC_C=-C_C^2+(d_C\cdot\nabla)C_C,\quad
 L\Delta_C=-C^2+C_C^2-(d_C\cdot\nabla)C_C.
 \tag{DH20}
\]

Since the matrices are symmetric, cyclicity of trace, without any
commutativity or deletion PSD assumption, gives

\[
 \langle\Delta_C,C^2-C_C^2\rangle
 =\operatorname{tr}[(C+C_C)\Delta_C^2]\ge0.
 \tag{DH21}
\]

Old LK=VK and ∇logK=−2S thus give the exact weighted generator

\[
 \begin{aligned}
 \frac{L(KJ_C)}K={}&VJ_C+\|\Xi_C\|^2
 -2\operatorname{tr}[(C+C_C)\Delta_C^2]\\
 &-2\langle\Delta_C,(d_C\cdot\nabla)C_C\rangle
 -4\langle\Delta_C,(S\cdot\nabla)\Delta_C\rangle.
 \end{aligned} \tag{DH22}
\]

Every expectation here keeps BSR14's exact original W_k(C)W_k(D)g
weight, inverse Z_V(h)^3 and one shared endpoint. Neither a per-record
supremum nor a bare-Q comparison replaces the original Pi0 average.
The auxiliary operator L−2S·∇ is only a proof rewriting, not a new
ferromagnetic posterior experiment.

There is a useful nonnegative correction E_C=d_C^T C_Cd_C. Put
T_C^(3)=∇C_C, the complement third cumulant. Product differentiation gives

\[
 LE_C=-3d_C^TC_C^2d_C+T_C^{(3)}(d_C,d_C,d_C)
 +\operatorname{tr}(C_C\Delta_C^2)
 +2\langle\Delta_C,T_C^{(3)}(d_C,\cdot,\cdot)\rangle.
 \tag{DH23}
\]

The last term exactly cancels the mixed third pairing in LJ_C. Retaining
the K cross variations gives

\[
 \begin{aligned}
 \frac{L[K(J_C+E_C)]}K={}&V(J_C+E_C)+\|\Xi_C\|^2
 -2\operatorname{tr}(C\Delta_C^2)-\operatorname{tr}(C_C\Delta_C^2)
 -3d_C^TC_C^2d_C\\
 &-4\langle\Delta_C,(S\cdot\nabla)\Delta_C\rangle
 -4S^T\Delta_C C_Cd_C
 -T_C^{(3)}(d_C+2d_D,d_C,d_C).
 \end{aligned} \tag{DH24}
\]

This removes a matrix-HS pairing with the ambient third tensor, leaving
a directional cubic third moment. The all-real-field covariance cap from
DSS, in the exact source block as in BSR, implies centered linear spin
statistics have sub-Gaussian variance proxy rho_*|u|². Its tail integral
gives a fourth-moment bound16rho_*²|u|⁴, so Cauchy–Schwarz twice gives
|T_C^(3)(u,v,w)|≤4rho_*^(3/2)|u||v||w|. No Gaussian constant3 is
assumed for a spin fourth moment.

Thus the sum of the two absolute directional cubic terms in DH24 is at
most6sqrt(2)rho_*^(3/2)Y^(3/2), and the two absolute matrix/score terms
with coefficient4 total at most8rho_*²Y. The positive ||Xi||² and the
other displayed terms still need control. For 0<t<1/(4rho_*), BSR21c
also gives the precise comparison

\[
 H_d(t)\le E_{\Pi_0}E[K_t\sum_{E=C,D}(J_E+E_E)(O_t)]
 \le\left(1+\frac{\rho_*t}{1-4\rho_*t}\right)H_d(t),\quad
 H_d(t)=E_{\Pi_0}E[K_t(J_C+J_D)(O_t)].
 \tag{DH25}
\]

Finite-spin derivatives are bounded, while partition ratios have at most
exponential-linear Gaussian growth on each finite time interval. Hence
the original expectation can be differentiated and DH22/DH24 averaged
exactly in every fixed finite model. This integrability assertion supplies
no uniform positive-time bound on H_d or on the third-difference fee.

## 5. Actual initial slopes and their limits

At zero, d_C=0 and Xi_C=0 by spin flip. DH22 therefore gives

\[
 H_d'(0)=-E_{\Pi_0}\left[m(\tau_C+\tau_D)
 +2\operatorname{tr}((A+A_C)B_C^2+(A+A_D)B_D^2)\right]\le0.
 \tag{DH26}
\]

Old PT5 gives E M_Cτ_C≤188/4=47, and PT2/4 gives E M_Cτ_D≤28.
Together with H_d(0)≤28 and A,A_C≤rho_*I, these old fees imply
0≤−H_d'(0)≤150+4rho_*H_d(0)≤262. This is an application of old
PT moments; no new low-order moment priority is asserted.

Since ∇Xi_C(0)=−D_C^(4), DH11 at r=2,m=1 now pays the initial
onset of the positive third-difference production:

\[
 0\le\left.\frac d{dt}E_{\Pi_0}E
 [K_t(\|\Xi_C(O_t)\|^2+\|\Xi_D(O_t)\|^2)]\right|_{0}
 =E_{\Pi_0}(T_{2,C}+T_{2,D})\le8032.
 \tag{DH27}
\]

Here ∆ applied to a squared tensor with value0 gives exactly twice its
gradient square, and the generator's factor½ cancels that2. K(0)=1
and no K product term remains because that squared tensor and gradient
vanish at zero.

The relative fee requires separate caution. With Ubar(t)=E_Pi0 E K_t,
Ubar(0)=1 and Ubar'(0)=−E_Pi0m,

\[
 (H_d/\overline U)'(0)
 =-\operatorname{Cov}_{\Pi_0}(m,\tau_C+\tau_D)
 -2E_{\Pi_0}\operatorname{tr}
 ((A+A_C)B_C^2+(A+A_D)B_D^2).
 \tag{DH28}
\]

The mass/trace covariance has no paid sign. Neither the nonpositive
unnormalized slope, the finite initial production slope, nor any fixed
model Taylor remainder proves BSR's uniform diagonal or two-time HS
condition. DH18 concerns zero-field tensors only. Their moving versions
under the actual K_t weight remain unpaid.

## 6. Priority, scope and author boundary

PG retains all-order signs and its connected source-network norm bounds;
PT retains its labelled mass/trace moments and the entire r=1 family.
The new retained labelled families here give r≥2 initial deletion-tensor
HS moments and explicit stretched-exponential consequences under exactly
one original Gram factor. The source quotient and score drift are old
RP/AC/SLP inputs. Root proposed the nonnegative correction in DH23 and
hand-checked the matrix trace cancellation, initial extraction and its
all-order continuation. These are mathematical author contributions.

The inspected DC全文 and SLP15–18 do not contain DH26's specific moving
HS derivative, but no exhaustive repository/literature priority assertion
is made from that search. DC/PT's original14/28 fees remain expressly old.
Zero rates, zero-correlation raw channels, coincident physical roots,
all ordered sums and the complete original source are retained. No
per-record HS bound, new drift-as-posterior identification, uniform
positive-time HS/undamping/nonlinear budget, or 3D conformal limit follows.

All calculations were made by hand. Administrative Python, if used for
later source/freeze work, is only via uv for text, paths, JSON, bytes,
hashes and time. No mathematical program, simulation, enumeration, CAS,
old checker, AGENTS2 read, frozen-input edit, other-unit edit or remote
write is used. Actual coauthor reading, freeze, a fresh complete nonauthor
review and any publication remain separately pending; none is pre-signed.
