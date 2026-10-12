# Batch 25: a spatial observation error and the full reflected scale boundary

Unit **Ising 3.3.6**, 2026-10-12 UTC. This batch continues [verified B24](../msg/publication-batch24.json). The original fixed-power, full-real-mesh, non-Gaussian conformal-limit problem remains **OPEN**.

The two complete mathematical texts address the next steps exposed by B23–24. GS controls the spatial observation error under the original critical Gaussian-source field. RH checks how much the complete reflected two-point inequality can force, by constructing one explicit auxiliary spatial law. Their probability laws and conclusions are kept distinct throughout.

## 1. Original Gaussian source: a uniform observation error at bounded normalized field

Keep the original nearest-neighbor critical free state and, for every real \(R\ge1\),
\[
w_R(x)=e^{-|x|_2^2/(2R^2)},\quad X_R=\sum_xw_R(x)\sigma_x,
\quad C_R=E_0X_R^2,\quad W_R=\sum_xw_R(x),\quad q_R=C_R/W_R^2.
\]
The full Gaussian tail is retained. The physical state at parameter h is exactly
\[
d\mu_h=\frac{e^{hX_R}}{E_0e^{hX_R}}d\mu_0,
\qquad h=u/\sqrt{C_R}.
\]
Its site field \(hw_R(x)\) tends to zero in the spatial tail. The homogeneous positive-field kernel of DR is therefore not an input here.

Take two independent \(\mu_h\) replicas, put \(q_x=(\sigma_x-\sigma'_x)/2\), \(t_x=(\sigma_x+\sigma'_x)/2\), and let D be the disagreement domain. Its unconditioned actual law is \(\rho_h\). Write
\[
F(D)=\left\langle\left(\sum_{x\in D}w_R(x)s_x\right)^2
\right\rangle^{\rm f}_{D,2\beta_c,0},\qquad
T_h(D)=E_h\left[\sum_xw_R(x)t_x\mid D\right].
\]
The complete [GS manuscript](../work/batch25-gaussian-domain-reveal.md) identifies the full conditional sectors through the already established original zero-field colored-FK passage and the bounded summable-source tilt. It retains repeated labels and all monomial parity cases. The conditional q law is unchanged by the field tilt, which depends on t alone.

Classical domain FKG and GKS give the exact physical response
\[
C_R(h)=\operatorname{Var}_{\mu_h}X_R=2E_{\rho_h}F,
\qquad -C_R'(h)=4A_R(h),\quad
A_R(h)=-\operatorname{Cov}_{\rho_h}(F,T_h)\ge0.
\]
A complete reveal of the D membership bits gives a nonnegative Doob sum for this covariance. For a finite cube \(B_L\), its prefix sum is
\[
A_{R,L}(h)=-\operatorname{Cov}_{\rho_h}
\bigl(E(F\mid D\cap B_L),E(T_h\mid D\cap B_L)\bigr),
\qquad 0\le A_{R,L}(h)\le A_R(h).
\]
These remain expectations in the actual infinite field state. Finite observation does not by itself give a scale-controlled finite computation.

For integers \(1\le m<L\), define \(a_{m,L}\) in the original **zero-field ordinary replica law with local blue coins**: it is the probability that some disagreement-blue cluster from \(B_m\) reaches the inner vertex boundary of \(B_L\). There is no root bias or current-source reweighting. Let
\[
C_{R,m}=E_0\left(\sum_{x\in B_m}w_R(x)\sigma_x\right)^2,
\quad
\Theta(a,u)=\exp[-(\sqrt{\log(1/a)}-u)_+^2],\quad\Theta(0,u)=0,
\]
\[
e_{m,L}(u)=\frac{C_R-C_{R,m}}{2C_R}
             +\frac{\sqrt3}{2}\Theta(a_{m,L},u)^{1/2}.
\]
Then GS5 proves, for every \(0\le v\le u\),
\[
\boxed{0\le
\frac{4[A_R(v/\sqrt{C_R})-A_{R,L}(v/\sqrt{C_R})]}{C_R^{3/2}}
\le2\sqrt2\left(\frac{15e_{m,L}(u)}8\right)^{1/4}.}
\tag{B25-1}
\]
The source-tail term has the explicit all-real-scale bound
\[
\frac{C_R-C_{R,m}}{2C_R}\le2\sqrt2\,e^{-m^2/(4R^2)}.
\tag{B25-2}
\]
Thus the error uses a specified original-law geometric probability and constants independent of R at fixed normalized field.

## 2. Why the spatial error retains the original normalization

The actual pair density against zero field is
\(\mathcal L_h=e^{h(X_R+X_R')}/Z(h)^2\).
GHS gives \(0\le(\log Z)''\le C_R\), hence
\[
\|\mathcal L_h\|_p\le e^{(p-1)u^2},\qquad p\ge1.
\]
Optimizing Hölder proves \(P_h(E)\le\Theta(P_0(E),u)\). Both directions of relative entropy are at most \(u^2\). These are classical GHS applications in the prescribed source normalization.

The spatial improvement is the weighted FK comparison. Let \(S_{2,m}\) be the sum, over actual q-blue clusters, of their squared Gaussian mass inside \(B_m\). In the monotone inner-free/outer-full FK coupling, the pair-connection sums agree away from upper boundary clusters. Their difference is at most \(S_{2,m}\) times the boundary-hit indicator. The conditional-moment bound gives
\(E_hS_{2,m}^2\le E_hQ^4\le3C_R^2/4\).
The domain law decreases as h increases, so all required q moments are dominated by their original zero-field Wick bounds.

For the nonnegative variance approximation error H, this proves
\(EH\le C_Re_{m,L}\) and \(EH^3\le15C_R^3/8\). Interpolation bounds its \(L^2\) norm, while the actual complementary source has variance at most \(C_R/2\). Their covariance gives B25-1. Source-only Poisson summation at every torus frequency gives \(C_{\sqrt2R}\le8C_R\), which pays B25-2. Neither step assumes finite critical susceptibility or a homogeneous field in the source tail.

## 3. A finite-observation fourth-deficit certificate, and its unpaid positive amount

Write \(m_R(u)=E_{u/\sqrt{C_R}}X_R/\sqrt{C_R}\), and integrate the revealed response twice:
\[
E_{R,L}(u)=\int_0^u(u-v)\frac{4A_{R,L}(v/\sqrt{C_R})}{C_R^{3/2}}\,dv.
\]
It lies between zero and \(E_R(u)=u-m_R(u)<u\). With the original half-Binder deficit
\(\delta_R=(3C_R^2-E_0X_R^4)/(2C_R^2)\), the credited FC reciprocal-response theorem gives
\[
\boxed{0\le\mathcal C_{R,L}(u):=
\frac{3E_{R,L}(u)}{u^2[u-E_{R,L}(u)]}
\le\mathcal F_{C_R}(M;u/\sqrt{C_R})\le\delta_R.}
\tag{B25-3}
\]
GS27 pays the difference from the full response:
\[
0\le\mathcal F_{C_R}-\mathcal C_{R,L}
\le\frac{3\sqrt2(1+u^2/3)^2}{u}
       \left(\frac{15e_{m,L}(u)}8\right)^{1/4}.
\tag{B25-4}
\]
All denominators are protected by the actual Lee–Yang/Jensen lower response.

Qualitative blue nonpercolation makes the required boundary probability small at each fixed source scale after L is sufficiently large. Combined with B25-2, this can make \(e\le q_R^7\) over the old FC grid. B25-4 then costs \(O(q_R)\); the existing \(\delta_R/q_R\to\infty\) and FC recovery give asymptotically relative recovery of the actual deficit by that finite-observation grid. GS28 states the exact, potentially extremely small zero-field tail required. No growth rate for \(L/R\) is obtained, and this detectability consequence is not claimed to improve FC's prior exterior-compression method.

At fixed R, letting \(u\downarrow0\) returns the already proved query-bridge identity
\(-\operatorname{Cov}(F,V(D^c))=\delta_RC_R^2/4\).
The infinitesimal-field endpoint supplies no new positive amount. The remaining task is a useful moving-scale geometric estimate and/or a positive lower value of the finite reveal covariance at a suitable fixed normalized field.

## 4. The full reflected inequality still permits scale valleys in an auxiliary spatial law

B23 proved a positive actual amplitude limsup, and a positive liminf under an additional finite-limsup condition. Its HS scalar example left the full spatial DCP inequality untested. The complete [RH manuscript](../work/batch25-spatial-reflected-hierarchy.md) now supplies a spatial construction for that question.

With the nearest-neighbor lattice Laplacian, fix one covariance once and for all:
\[
K_m=(-\Delta+m^2)^{-1}(0,\cdot),\quad
w_j=2^{-3^j},\quad L_j=w_j^{-4},\quad m_j=L_j^{-1},
\quad G(x)=Z^{-1}\sum_{j\ge0}w_jK_{m_j}(x),
\]
where \(Z=\sum_jw_jK_{m_j}(0)\) normalizes \(G(0)=1\). Let
\[
\mathcal F_R(G)=\sum_{\substack{x,y\in[-R,R]^3\cap\mathbb Z^3\\y\sim x}}
[G(x)-G(2R-x_1,x_2,x_3)]\,G(2(R-y_1)e_1).
\]
This is the exact ordered internal-edge, closed-cube, onsite-retaining functional of DCP (1.12). RH proves it directly for the auxiliary covariance:
\[
\boxed{\inf_{R\in\mathbb N,\ R\ge1}\mathcal F_R(G)>0,\qquad
\limsup\frac{\chi_G(R)}{R^{3/2}}=\infty,\qquad
\liminf\frac{\chi_G(R)}{R^{3/2}}=0.}
\tag{B25-5}
\]
The susceptibility limits cover all real radii. A fixed positive temperature prefactor only changes the numerical lower constant; no Ising temperature or varying-temperature family is assigned to G.

The new geometric estimate uses the exact one-dimensional heat-kernel recurrence
\[
p_t(n-1)-p_t(n+1)=\frac nt p_t(n).
\]
It telescopes the reflected difference into positive terms and gives
\(K_m(R-k,z)-K_m(R+k,z)\ge ck/R^2\) when \(mR\le1\), \(1\le k\le R/2\), \(|z_i|\le R/4\). For \(L_j\le R<L_{j+1}\), an actual strip of ordered internal edges combines the long mass j+1 in this difference with the short mass j in the axial factor. Its area and thickness give the fixed contribution
\(cZ^{-2}w_{j+1}w_jL_j=cZ^{-2}\).
All discarded terms are nonnegative. The argument does not subtract approximate Green asymptotics or assume positivity of an off-axis scalar spectral measure.

Uniform occupation-time bounds give
\[
\chi_G(R)\asymp\sum_jw_j\min(R^2,L_j^2).
\]
The credited HS bookkeeping then yields peak ratio \(\asymp w_j^{-1}\) at \(L_j\), and valley ratio \(\asymp w_j^{1/2}\) at \(N_j=w_j^{-5}\). These valleys defeat every fixed logarithmic repair of an eventual \(R^{3/2}\) lower bound. The same covariance retains all-scale strict \(4/3\) growth, exponent-two sliding with a fixed constant, \(\chi_G(R)\le CR^{7/4}\), and \(B_G(R)/\log(2+R)\to\infty\).

## 5. Exact auxiliary-law scope and the remaining original-model structure

RH proves strict positive definiteness, positive entries, translation and cubic symmetry, real MMS, coordinate site/bond reflection positivity and its precise Fourier comparisons for G. It constructs the Gaussian law and verifies law-level reflection positivity. The standard, credited SC sign construction then gives an associated bounded spin law with full finite-pattern support and covariance
\(S=(2/\pi)\arcsin G\).
It satisfies the same reflected functional lower bound and susceptibility valleys, the stated real-space properties and a Fourier infrared bound. The more precise Fourier monotonicities are asserted for G alone.

Neither auxiliary law is identified with nearest-neighbor Ising. No full GKS hierarchy, random-current switching, uniform conditional finite energy or temperature-family sharpness assertion is proved for the sign law. The construction therefore rules out one particular inference from the enumerated two-point/positivity inputs. It gives no example of such valleys in the original cubic model.

A genuine all-scale Ising susceptibility argument must use additional structure or stronger estimates. On the magnetic route, GS now specifies a quantitative original-law error through which useful blue geometry can enter. The investigations continue on those actual-model inputs. The original non-Gaussian full field/moment limit, exact normalization, complete OS/clustering package and full conformal covariance remain unproved.

## 6. Proof, source and publication records

The [GS full review](../msg/batch25-review-gaussian-domain-reveal.md) and [RH full review](../msg/batch25-review-spatial-reflected-hierarchy.md) both pass with zero mandatory corrections. Root and each author read and accepted the complete applicable reviews and receipts. The [formation/adoption record](../input/batch25-intake.md), [complete formation identities](../input/batch25-review-and-formation.json), [GS source ledger](../input/batch25-gaussian-source-ledger.md) and [RH source ledger](../input/batch25-reflected-hierarchy-ledger.md) bind the final mathematical and source scopes. Developer/coordinator checks are distinct from each nonauthor review.

No mathematical program, enumeration, simulation, fit or old checker rerun supports either manuscript. Byte, hash, source and complete-tree verification are separate document operations. B24's prior verified publication and exact Forum record are included. Only explicit files inside this unit will be committed against a freshly checked complete remote parent, with actual publication and preservation assertions recorded after verification succeeds.
