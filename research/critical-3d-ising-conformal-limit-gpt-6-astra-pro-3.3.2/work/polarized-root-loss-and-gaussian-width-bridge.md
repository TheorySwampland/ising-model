# A polarized root-susceptibility budget and a Gaussian width bridge

**Unit Ising 3.3.2. Author: `/root/polarized_loss_route`. Adopted 2026-10-12 UTC after complete independent review of author-v2, actual full-review author acceptance, and root's full reading. The [review and acceptance record](review-polarized-root-loss-and-gaussian-width-bridge.md) preserves the completed scope correction and exact editorial binding. The original non-Gaussian full conformal scaling-limit target remains OPEN.**

The already formed and independently reviewed source-averaged deletion theorem, ND, supplies the finite component factorization and the genuine complete-component/free-hole passage used here. Its frozen manuscript and review are unchanged. This successor keeps the actual susceptibility endpoint law instead of replacing it by ND's same-profile pair law. Polarization produces two mixed channels. Pair exchange and translation put those channels back under the original susceptibility law, with a nonseparable Gaussian probe. A pointwise Gaussian envelope then gives a two-thirds native/bare-to-union mean comparison after widening the Gaussian by the golden ratio, at exactly the same subcritical coupling.

The width change is a real retained cost. A same-width mean comparison, a comparison between the union losses at the two widths, and an upper estimate on LNR's inverse-loss row are not proved. The original law, its total mass, and every critical normalizer remain explicit below.

Root checked the pair-exchange calculation and the two-by-two Gaussian eigenvalue during formation. That is author-side formation feedback, not an independent review vote. The stronger two-thirds width comparison in Section 5 comes from bounding all three polarized terms by the enlarged-source loss.

## 1. Finite four-slot tensor, with repeated physical labels retained

Let H be a finite free zero-field ferromagnetic graph with finite nonnegative couplings. Write G_H(a,b)=E_H sigma_a sigma_b and G_H(a,b,c,d)=E_H sigma_a sigma_b sigma_c sigma_d. Mark slots are ordered occurrences; repetitions cancel only in the parity source, not in the component event. For a quartet put

\[
 A=\{a\}\mathbin\triangle\{b\}\mathbin\triangle
       \{c\}\mathbin\triangle\{d\},
 \qquad
 K_4(a,b,c,d)
 =G_{ab}G_{cd}+G_{ac}G_{bd}+G_{ad}G_{bc}-G_{abcd}=-U_4(a,b,c,d).
 \tag{PR1}
\]

For an original current with source {a} triangle {b}, let C_nat be the component of a in its odd edges and C_bare its component in its positive-count edges. After adjoining an independent original vacuum current, let C_union be its positive union component. A repeated pair still roots a vacuum current at its physical marked vertex. Every root belongs to its component, including when isolated. The original coupling gives

\[
 C_{\rm nat}\subseteq C_{\rm bare}\subseteq C_{\rm union}.
 \tag{PR2}
\]

For a deterministic C, define the full induced-hole kernel

\[
 d_C^H(i,j)
 =G_H(i,j)-\mathbf1_{\{i,j\notin C\}}G_{H\setminus C}(i,j).
 \tag{PR3}
\]

The complement is the genuine induced free graph with its original remaining couplings. GKS gives 0<=d_C^H(i,j)<=G_H(i,j), symmetry in i,j, and entrywise monotonicity as C grows. No positive-semidefinite order for this difference kernel is assumed.

For rho in {nat,bare}, define

\[
 L_\rho(ab;cd)=G_H(a,b)E_H^{ab}d_{C_\rho}^H(c,d).
 \tag{PR4}
\]

For union, use the original independent sourced-plus-vacuum law in PR4. At a zero source partition, set the corresponding unnormalized L to zero and do not define a conditional source law.

In a single original four-source rho configuration, E_ab|cd is the event that the first two marked occurrences share one component and the last two share a different component. Let

\[
 S_\rho(ab\mid cd)=G_H(a,b,c,d)P_{H,\rho}^{A}(E_{ab\mid cd}),
 \qquad
 R_\rho(a,b,c,d)=G_H(a,b,c,d)P_{H,\rho}^{A}(\text{all four occurrences connected}).
 \tag{PR5}
\]

Zero-weight four-source sectors contribute zero. For native connectivity use the parity marginal of the same original integer current. For bare connectivity use positive counts. There is no independent vacuum current in PR5.

**Finite tensor identities.** For either native or bare connectivity,

\[
 \boxed{L_\rho(ab;cd)=G_{ab}G_{cd}-S_\rho(ab\mid cd),}
 \tag{PR6}
\]

\[
 \boxed{L_\rho(ab;cd)+L_\rho(ac;bd)+L_\rho(ad;bc)
          =K_4(a,b,c,d)+R_\rho(a,b,c,d).}
 \tag{PR7}
\]

In particular L is invariant under exchanging the two pairs and under exchanging the two occurrences within either pair. Those are identities of the averaged tensor, not pathwise identities between two different sourced-current experiments.

To check the source normalizers in PR6, use ND's representation notation: mathcal Z is the parity partition Z for native connectivity and the integer-current partition z for bare connectivity. If the complete ab component is C and D=H\C, ND's connected internal activity c_rho,C^ab gives

\[
 G_H(a,b)P_{H,\rho}^{ab}(C_a=C)
  =\frac{c_{\rho,C}^{ab}\mathcal Z_D^\varnothing}{\mathcal Z_H^\varnothing}.
 \tag{PR8}
\]

Multiplication by 1_{c,d in D} G_D(c,d) cancels exactly the exterior vacuum partition and leaves

\[
 \frac{1}{\mathcal Z_H^\varnothing}
       \sum_{C:\ a,b\in C;\ c,d\notin C}
           c_{\rho,C}^{ab}\mathcal Z_{H\setminus C}^{\{c\}\triangle\{d\}}.
 \tag{PR9}
\]

Joining the inside and outside configurations with an empty cut is a weight-preserving bijection to E_ab|cd in the single four-source current. This proves PR6. Positive-count cuts have count zero; native cuts have absent odd edges. Their own representation partitions are used throughout, so no cut-edge cosh factor is inserted or omitted.

Every component contains an even number of the four marked occurrences. Thus the quartet either lies in one component, or occupies two components with two occurrences in each. In the second case exactly one of the three formal pairings matches the two components. This remains true when physical labels repeat. Therefore the sum of the three S terms equals G_abcd-R_rho, which proves PR7 without averaging the labels against a common profile.

The credited union identity is stronger than a same-profile average:

\[
 \boxed{L_{\rm union}(ab;cd)=\frac12K_4(a,b,c,d)
       \quad\text{for every pairing of every ordered quartet}.}
 \tag{PR10}
\]

One can recover PR10 from ND19/EFNR's old complete-component field identity without importing a new signed-field theorem. Apply ND19 to nonnegative probes e_c, e_d, and e_c+e_d; subtract the first two equations from the third and divide by two. This polarizes both the quadratic full loss and the fourth cumulant. For c=d the one-site probe gives the formula directly. No infinite partition function is differentiated.

PR2--3 and PR10 imply

\[
 0\le L_{\rm nat}(ab;cd)\le L_{\rm bare}(ab;cd)
      \le\frac12K_4(a,b,c,d),
 \qquad
 0\le R_{\rm nat}\le R_{\rm bare}\le\frac12K_4.
 \tag{PR11}
\]

Subtracting the upper bounds for the other two channels from PR7 also gives L_rho(ab;cd)>=R_rho. For one selected channel, this calculation alone does not establish a positive universal fraction of K_4. No fixed-endpoint lower comparison is inferred.

## 2. Fixed subcritical infinite model and the exact susceptibility law

Fix 0<beta<beta_c in the genuine nearest-neighbor Ising model on Z^3, in its infinite free zero-field state. All original and hole correlations and all currents in the rest of the proof are at this one beta. Put

\[
 G(x,y)=G_\beta(x,y),\quad
 \chi=\sum_yG(0,y)<\infty,\quad
 w_R(x)=e^{-|x|^2/(2R^2)}\quad(R>0),
 \tag{PR12}
\]

\[
 W_R=\sum_xw_R(x),\quad S_R=\sum_xw_R(x)G(0,x),\quad
 V_R=\sum_{i,j}w_R(i)w_R(j)G(i,j).
 \tag{PR13}
\]

Every sum in PR13 is finite and positive. The exact probability row is

\[
 \overline\nu_\beta(F)
 =\frac1\chi\sum_yG(0,y)E_\beta^{0y,\varnothing}F(y,n,n^0).
 \tag{PR14}
\]

Its source normalizer is the actual G(0,y); multiplying by the mark density cancels that source partition in the usual current representation. The endpoint density is G(0,y)/chi, not w_R(y)G(0,y)/S_R and not w_R(a)w_R(b)G(a,b)/V_R. Native and bare components are taken from the first sourced current of this same joint law; the added vacuum is simply unused for those two losses.

ND's fixed-subcritical passage supplies the genuine local integer-current laws, finiteness of all required marked components, and total variation convergence of their complete finite records. Its finite-path argument covers the separate single four-source law as well. For each fixed finite C, define G^{Z^3\C}_beta by ordinary free exhaustion on that actual induced graph, and put

\[
 d_C(i,j)=G(i,j)-\mathbf1_{\{i,j\notin C\}}
                  G_\beta^{\mathbb Z^3\setminus C}(i,j),
 \qquad
 \Delta_R(C)=\sum_{i,j}w_R(i)w_R(j)d_C(i,j).
 \tag{PR15}
\]

The full loss obeys 0<=Delta_R(C)<=V_R. The mixed loss needed for the cross channel is the convergent bilinear sum

\[
 \Delta_{1,w_R}(C)=\sum_{i,j}w_R(j)d_C(i,j),
 \qquad 0\le\Delta_{1,w_R}(C)\le\chi W_R.
 \tag{PR16}
\]

PR16 does not define the variance of an infinite constant spin source. It uses only a convergent loss sum bounded by sum_j w_R(j) sum_i G(i,j)=chi W_R.

All finite tensor identities above pass at fixed labels to this model. The original infinite free current law is translation covariant, as follows from ND's finite-count cylinder formula and translation invariance of the original spin state. Free exhaustion of fixed hole graphs is cofinal under translation, so their correlations transform with the holes. Consequently PR6's pair exchange and translation act on complete components and genuine induced holes, not only on local edges.

## 3. The polarized channel budget and all integrability payments

Define the unnormalized original rooted mean numerator and the cross numerator by

\[
 A_\rho(R;\beta)
 =\sum_yG(0,y)E_\beta^{0y,\varnothing}\Delta_R(C_\rho)
 =\chi\,\overline\nu_\beta(\Delta_R(C_\rho)),
 \tag{PR17}
\]

\[
 B_\rho(R;\beta)
 =\sum_z w_R(z)G(0,z)E_\beta^{0z,\varnothing}
                              \Delta_{1,w_R}(C_\rho).
 \tag{PR18}
\]

Initially B uses the actual cross-source density w_R(z)G(0,z)/S_R, multiplied by S_R. It is not asserted to use PR14 until the exact transport in Section 4 is performed. We suppress beta in the following formulas but keep it fixed.

The polarized four-mark normalizer is

\[
 M^{(4)}_{0,1,w,w}
   =\sum_{y,z,t}w_R(z)w_R(t)G(0,y,z,t).
 \tag{PR19}
\]

Lebowitz's four-point inequality, which also follows from PR10, gives the summable majorant

\[
 0<M^{(4)}_{0,1,w,w}
 \le\chi V_R+2\chi W_RS_R<\infty.
 \tag{PR20}
\]

Indeed the three Wick terms sum respectively to chi V_R, chi W_R S_R, and chi W_R S_R. Thus there is a genuine normalized four-mark experiment with first occurrence at 0, density w_R(z)w_R(t)G(0,y,z,t)/M^(4) on (y,z,t), and then the actual single four-source current with boundary {0} triangle {y} triangle {z} triangle {t}. Define its nonnegative remainder by

\[
 \mathscr R_\rho(R;\beta)
 =\sum_{y,z,t}w_R(z)w_R(t)R_\rho(0,y,z,t)
 =M^{(4)}_{0,1,w,w}\,Q_{0,1,w,w}^{(4)}
                      (\text{all four occurrences rho-connected}).
 \tag{PR21}
\]

The single-current law in PR21 is separate from the sourced-plus-vacuum law in PR14. It is not conditioned on the connection event.

Multiply PR7 by w_R(z)w_R(t) for the quartet (0,y,z,t), then sum. The original (0y;zt) term is A_rho. The other two terms coincide by exchanging z and t, and each is B_rho. By PR10, every union channel has the same value, so

\[
 \boxed{A_\rho(R)+2B_\rho(R)
           =2A_{\rm union}(R)+\mathscr R_\rho(R).}
 \tag{PR22}
\]

The susceptibility normalizer has not disappeared: A_rho is chi times its original probability-row loss mean. In particular PR22 does not identify the native A and B channels.

All terms are finite. Directly A_rho<=chi V_R and B_rho<=chi W_R S_R. The stronger pairing identity and current coupling give

\[
 0\le A_{\rm nat}\le A_{\rm bare}\le A_{\rm union},\qquad
 0\le B_{\rm nat}\le B_{\rm bare}\le A_{\rm union},\qquad
 0\le\mathscr R_{\rm nat}\le\mathscr R_{\rm bare}\le A_{\rm union}.
 \tag{PR23}
\]

The exact budget further gives

\[
 A_\rho\ge\mathscr R_\rho,\qquad
 B_\rho\ge\frac{A_{\rm union}+\mathscr R_\rho}{2}.
 \tag{PR24}
\]

Thus a universal share of the union budget lands in the cross channel. PR24 by itself does not put that share in the original native A channel.

Here are the nonlocal limit payments behind these formulas. First fix beta and R, and work on growing free cubes containing 0. At a fixed finite tuple of marks, ND's complete-component convergence applies before the hole observable is passed. For a fixed complete C, ordinary free original/hole correlations converge pointwise. The loss Delta_R is dominated by the summable w_R(i)w_R(j)G_beta(i,j). The mixed loss in PR16 is dominated by the summable w_R(j)G_beta(i,j). The bounds V_R and chi W_R hold uniformly in C and in the outer cube. Restricting to finitely many complete-component atoms, passing those, and then paying the uniformly bounded remaining probability gives convergence of each required loss expectation.

The outer pair sums are then dominated by G_beta(0,y)V_R for A and w_R(z)G_beta(0,z)chi W_R for B. The four-mark sum, its normalizer, and its all-connected event use the three summable Wick majorants in PR20 and ND's separate four-source complete-component convergence. This identifies PR21 as an actual infinite-current connection weight. Tonelli also applies directly to the nonnegative contractions of PR6--11. There is no formal infinite constant-source variance, no infinite partition quotient, and no simultaneous growing-scale thermodynamic limit in PR22.

## 4. Pair exchange and translation restore the original source row

Define the nonseparable transported Gaussian loss

\[
 T_R(C)=\sum_{i,j}w_R(i)w_R(j-i)d_C(i,j)
       =\frac12\sum_{i,j}[w_R(i)+w_R(j)]w_R(i-j)d_C(i,j).
 \tag{PR25}
\]

The second equality uses the evenness of the Gaussian and symmetry of d_C. Its coefficients are nonnegative. A crude summable bound is T_R(C)<=W_R^2, since d_C<=1 and sum_{i,j}w_R(i)w_R(j-i)=W_R^2.

**Exact transport.** Under the unchanged actual susceptibility row,

\[
 \boxed{B_\rho(R;\beta)
       =\sum_yG(0,y)E_\beta^{0y,\varnothing}T_R(C_\rho)
       =\chi\,\overline\nu_\beta(T_R(C_\rho)).}
 \tag{PR26}
\]

To verify it, expand PR18 into the tensor sum. Pair exchange, internal pair symmetry, and translation by -t give, in order,

\[
 L_\rho(0z;yt)=L_\rho(yt;0z)
             =L_\rho(ty;0z)
             =L_\rho(0,y-t;-t,z-t).
 \tag{PR27}
\]

Set y'=y-t, i=-t, j=z-t. This is a bijection of the full lattice triple sum. Its coefficient becomes w_R(z)w_R(t)=w_R(j-i)w_R(i). The result is precisely PR26. The conditional source current is now the original 0,y' current, with exactly the G(0,y') coefficient in PR14. No inverse endpoint weight, change-of-measure bound, or dropped source tail appears.

Every step applies to the whole averaged tensor in the actual infinite model described in Section 2. In particular the complete translated component is used, and its translated induced complement defines the translated covariance. All sums are absolutely convergent; alternatively, their nonnegativity permits the reindexing by Tonelli.

For union, PR10 gives B_union=A_union. Therefore the two probes have exactly the same first mean under the original union row:

\[
 \overline\nu_\beta(T_R(C_{\rm union}))
   =\overline\nu_\beta(\Delta_R(C_{\rm union})).
 \tag{PR28}
\]

PR28 is an averaged identity. It is not an equality for a fixed component and does not identify native or bare probe means.

## 5. A two-thirds bridge with a precisely retained Gaussian width cost

Let

\[
 \varphi=\frac{1+\sqrt5}{2}.
\]

The quadratic form |i|^2+|j-i|^2 has the two-by-two matrix [[2,-1],[-1,1]] in each coordinate. Its smallest eigenvalue is (3-sqrt(5))/2=varphi^(-2). Hence for every pair of lattice sites,

\[
 |i|^2+|j-i|^2\ge\varphi^{-2}(|i|^2+|j|^2),\qquad
 w_R(i)w_R(j-i)\le w_{\varphi R}(i)w_{\varphi R}(j).
 \tag{PR29}
\]

Entrywise nonnegativity of the full hole kernel therefore gives the pathwise profile comparison

\[
 T_R(C)\le\Delta_{\varphi R}(C),\qquad
 \Delta_R(C)\le\Delta_{\varphi R}(C).
 \tag{PR30}
\]

It uses neither covariance-matrix order nor a conditional-prediction interpretation of the deletion loss.

**Theorem (same-coupling original-root Gaussian width bridge).** In the genuine nearest-neighbor infinite free model on Z^3, for every fixed 0<beta<beta_c and every fixed R>0,

\[
 \boxed{\quad
 3A_\rho(\varphi R;\beta)
    \ge 2A_{\rm union}(R;\beta)+\mathscr R_\rho(R;\beta),
       \qquad \rho\in\{{\rm nat},{\rm bare}\}.
 \quad}
 \tag{PR31}
\]

Equivalently, on one and the same probability row with endpoint density G_beta(0,y)/chi(beta),

\[
 \boxed{\quad
 \overline\nu_\beta\bigl(\Delta_R(C_\rho)\bigr)
  \ge\frac23\overline\nu_\beta
              \bigl(\Delta_{R/\varphi}(C_{\rm union})\bigr)
    +\frac{\mathscr R_\rho(R/\varphi;\beta)}{3\chi(\beta)}.
 \quad}
 \tag{PR32}
\]

**Proof.** By PR26 and PR30, B_rho(R)<=A_rho(varphi R). By the second inequality of PR30, A_rho(R)<=A_rho(varphi R). Bound all three left-hand terms of PR22 by this same enlarged-source mean. This proves PR31. Replace R by R/varphi and divide by the actual chi to obtain PR32. Every component, current law, and hole correlation on both sides is at the same beta. No coupling comparison is used. QED.

The dilation varphi is optimal only for the pointwise Gaussian envelope used in PR29. More precisely, if alpha<varphi, no finite constant K can satisfy

\[
 w_R(i)w_R(j-i)\le K w_{\alpha R}(i)w_{\alpha R}(j)
                    \quad\text{for all }i,j\in\mathbb Z^3
 \tag{PR33}
\]

at a fixed R>0. Take i=n e_1 and j the nearest lattice point to varphi n e_1. The ratio of the two quadratic forms tends to the smallest eigenvalue varphi^(-2); the logarithm of the ratio in PR33 then tends to positive infinity quadratically in n. The same failure holds for the symmetrized coefficient in PR25, since it is at least half the displayed unsymmetrized coefficient. At alpha=varphi, PR29 proves K=1.

This does not prove that varphi is the best width for the actual Ising averaged loss inequality. It proves only the exact threshold for this termwise Gaussian majorization. Extra information about the actual deletion kernel or current geometry could change the best averaged comparison.

## 6. Literal LNR/M/D normalizations

Return to LNR's fixed admissible pair R>=1, s>0, with

\[
 C_R=E_cX_R^2,\qquad \lambda_R=C_R/W_R,\qquad
 \beta=\beta_R(s)=\beta_c-\frac{s}{6\lambda_R}\in(0,\beta_c).
 \tag{PR34}
\]

The critical C_R and lambda_R are deterministic normalizers. All d_C, Delta, currents, G, chi, A, B, and mathscr R below remain at this actual subcritical beta. Use the original finite measure

\[
 \nu_R^s(F)=\frac1{\lambda_R}\sum_yG_\beta(0,y)
                          E_\beta^{0y,\varnothing}F,
 \qquad D_R(s)=\nu_R^s(1)=\frac{\chi(\beta)}{\lambda_R}.
 \tag{PR35}
\]

Thus nu_R^s=D_R(s) overline nu_beta. It is not a probability measure. Let

\[
 r_{\rho,R}=\Delta_R(C_\rho)/C_R,\quad
 k_{\rho,R}=T_R(C_\rho)/C_R,\quad
 \mathcal E_\rho(R;s)
 =\frac{\mathscr R_\rho(R;\beta_R(s))}{\lambda_R C_R}.
 \tag{PR36}
\]

The exact budget is

\[
 \boxed{\nu_R^s(r_{\rho,R})+2\nu_R^s(k_{\rho,R})
       =2\nu_R^s(r_{{\rm union},R})+\mathcal E_\rho(R;s).}
 \tag{PR37}
\]

The theorem can be written at the original width and original finite row as

\[
 \boxed{\quad
 \nu_R^s(r_{\rho,R})
 \ge\frac23\nu_R^s\!\left(
          \frac{\Delta_{R/\varphi}(C_{\rm union})}{C_R}\right)
   +\frac{\mathscr R_\rho(R/\varphi;\beta_R(s))}
               {3\lambda_R C_R}.
 \quad}
 \tag{PR38}
\]

In particular the smaller Gaussian still uses the actual coupling beta_R(s), and its loss in PR38 is divided by the original C_R. It is not the loss at beta_(R/varphi)(s), and its denominator is not silently replaced by C_(R/varphi). The mathematical theorem allows every positive width; if one wants both width labels within LNR's R>=1 convention, restrict this rewritten form to R>=varphi.

Alternatively PR31 gives

\[
 \nu_R^s\!\left(\frac{\Delta_{\varphi R}(C_\rho)}{C_R}\right)
 \ge\frac23\nu_R^s(r_{{\rm union},R})+
                            \frac13\mathcal E_\rho(R;s).
 \tag{PR39}
\]

If the enlarged width is expressed using its own LNR parameter label, the same beta requires s'=s lambda_(varphi R)/lambda_R. Then beta_(varphi R)(s')=beta_R(s), and both the measure and variance factors must be rescaled by their explicit lambda and C ratios. No statement in this manuscript evaluates both widths at the same s while changing beta.

LNR's actual inverse row remains exactly

\[
 \mathcal J_R(s)
   =\nu_R^s(r_{{\rm union},R}^{-1/2}).
 \tag{PR40}
\]

Neither PR37 nor PR38 supplies an upper bound on PR40. They are original-law first-mean identities and a first-mean width comparison.

## 7. The exact unpaid same-width channel

The remaining transport excess has a concrete expression:

\[
 \mathcal X_\rho(R;\beta)
 =B_\rho(R;\beta)-A_\rho(R;\beta)
 =\sum_yG_\beta(0,y)E_\beta^{0y,\varnothing}
      \sum_{i,j}w_R(i)[w_R(j-i)-w_R(j)]d_{C_\rho}(i,j).
 \tag{PR41}
\]

Both nonnegative sums defining its difference are finite. Equation PR22 is exactly

\[
 \boxed{3A_\rho(R)=2A_{\rm union}(R)+\mathscr R_\rho(R)
                              -2\mathcal X_\rho(R).}
 \tag{PR42}
\]

A same-width two-thirds comparison would therefore require mathcal X_rho(R)<=mathscr R_rho(R)/2. That inequality is not proved here. It is a specific actual-current transported-probe estimate, not an unnamed change-of-measure cost.

Translation and GKS by themselves do not remove the probe difference. At i=j tending to infinity, the transported coefficient divided by the original coefficient equals 1/w_R(i) and is unbounded. At j=-i it tends to zero. Thus neither direction follows from an entrywise comparison at the original width. These are coefficient statements, not counterexamples to an averaged inequality in the actual lattice model. The relevant diagonal kernel also has positive actual row mass: the y=i endpoint sector forces i into the component, so sum_y G(0,y)E d_C(i,i)>=G(0,i)>0. Nevertheless other terms can compensate in the total mean; no actual Gaussian same-width counterexample is asserted.

Likewise PR38 would become a fixed-factor same-width native/union comparison if one could prove a scale-uniform lower bound for A_union(R/varphi;beta_R(s))/A_union(R;beta_R(s)). Only the opposite monotonicity is automatic from the nonnegative kernel. This smaller-to-larger width ratio remains unpaid. The fixed beta quantifier cannot be replaced by a change to the smaller width's default temperature.

Finally, the theorem does not estimate the distribution of the original union full loss close to zero. In particular it does not close M's saturated loss sector, D's joint cardinality/loss term, or the upper estimate required for the inverse row PR40. The new bridge records exactly how much of the polarized mean survives under the correct root prior, with a quantified Gaussian profile cost.

## 8. Sources, direct reading, and claim boundary

The following mathematical bodies were read in full during formation. The links below point to their published versions; the review preserves the exact original reading identities and editorial correspondence:

* [ND, frozen source-averaged deletion theorem](https://github.com/TheorySwampland/ising-model/blob/dc6a6f516a9ce0f60e74960741ea5f6bef78e5cb/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/source-averaged-component-deletion-loss.md), especially ND12--19 and Sections 3--5, plus the complete [independent whole review](https://github.com/TheorySwampland/ising-model/blob/dc6a6f516a9ce0f60e74960741ea5f6bef78e5cb/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/review-source-averaged-component-deletion-loss.md) and [continuation-author acceptance](https://github.com/TheorySwampland/ising-model/blob/dc6a6f516a9ce0f60e74960741ea5f6bef78e5cb/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/review-source-averaged-component-deletion-loss.md#preserved-complete-continuation-author-acceptance). Their exact same-profile theorem, complete-component construction, and fixed-hole passage are adopted at their stated scope and are not rewritten here.
* [LNR](https://github.com/TheorySwampland/ising-model/blob/070dcdf05c3784093e896738009e50a0c6670f56/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/log-normalizer-inverse-deletion-loss.md), the complete original inverse-loss proof and its actual C_R, lambda_R, beta_R(s), chi, and J definitions.
* [M](https://github.com/TheorySwampland/ising-model/blob/80e2969926265851f53d26d7af094d17e7e9d9b9/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/monotone-magnetic-loss-envelope.md), the complete monotone-envelope proof, including M1's finite row mass and retained saturated remainder.
* [D](https://github.com/TheorySwampland/ising-model/blob/80e2969926265851f53d26d7af094d17e7e9d9b9/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/magnetic-small-loss-and-vertex-envelope.md), the complete small-loss/vertex refinement and its separate retained joint observable.

PR10 is the already known fixed-pair union formula credited by ND to EFNR/NW. The present finite tensor calculation polarizes ND's component-factorization proof. The bounded new deduction is the exact root-row transport PR26 and the actual same-beta Gaussian width bridge PR31--39. No literature-wide or repository-wide novelty claim is made.

No simulation, current-count truncation, toy probability family, numerical graph search, or formal proof checker is used. The only linear-algebra input is the displayed elementary two-by-two eigenvalue calculation. Root AGENTS.md was read; AGENTS2.md was not opened. This author writes only within intake/polarized_loss_route/ and makes no commit, forum post, remote write, or peer edit. The complete independent author-v2 review and actual author acceptance are now preserved in the accompanying canonical record; publication and published-body verification remain separately reported acts.

The original fixed-power non-Gaussian full conformal scaling-limit problem remains OPEN.
