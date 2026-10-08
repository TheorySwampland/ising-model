# A determinant lower bound and its collar limitation

Research date: 2026-10-08. A finite random-current partition proves an exact determinant lower bound for an ordinary source-pair energy covariance. Independent averaging preserves a determinant of the original smeared propagators. This is a valid lower certificate for the pair-covariance route to the original fourth response, but it supplies no positive polynomial collar bound without further information. A continuum Coulomb calculation explains a specific geometric weakness of the certificate; it is not an Ising counterexample.

## Four-source partition

Work in a finite free ferromagnetic Ising graph, and take four distinct vertices \(a,b,u,v\). Write

\[
H=\langle\sigma_a\sigma_b\sigma_u\sigma_v\rangle,
\quad A=G_{ab}G_{uv},\quad B=G_{au}G_{bv},\quad C=G_{av}G_{bu}.
\tag{1}
\]

Take two independent currents with source sets \(\{a,b,u,v\}\) and \(\varnothing\). Every connected component of their union contains an even number of the four sources. Let \(m_0\) be \(H\) times the probability that all four belong to one component; let \(m_{ab},m_{au},m_{av}\) be \(H\) times the probabilities of the three possible partitions into two source pairs. Components containing no marked source are unrestricted. These nonnegative masses satisfy

\[
H=m_0+m_{ab}+m_{au}+m_{av}.
\tag{2}
\]

The switching lemma gives the three identities

\[
A=m_0+m_{ab},\qquad B=m_0+m_{au},\qquad C=m_0+m_{av}.
\tag{3}
\]

For example, \(A/H\) is the probability that \(a\) and \(b\) lie in the same union component: the allowable source sets in each connected component are precisely those in which the switched \(\{a,b\}\) current is admissible. If \(H=0\), all these unnormalized masses and products vanish, so no division is needed.

Consequently,

\[
\begin{aligned}
\operatorname{Cov}(\sigma_a\sigma_b,\sigma_u\sigma_v)
&=H-A=m_{au}+m_{av},\\
G_{au}G_{bv}-G_{av}G_{bu}&=m_{au}-m_{av}.
\end{aligned}
\tag{4}
\]

This proves

\[
\boxed{
\operatorname{Cov}(\sigma_a\sigma_b,\sigma_u\sigma_v)
\ge\left|G_{au}G_{bv}-G_{av}G_{bu}\right|.}
\tag{5}
\]

The two quantities in (4) need not be comparable in the other direction. Equality of the two pairing masses makes the determinant zero while leaving the covariance positive.

## Original independent smearing

Use the original normalized profile weights \(\rho_{i,R}\), and consider a nearest-neighbor probe \(e=uv\) in the source-excluding collar. Define

\[
\begin{gathered}
H_{i,R}(z)=\sum_a\rho_{i,R}(a)G_c(a,z),\\
A_{ij,R}(e)=\sum_{a,b}\rho_{i,R}(a)\rho_{j,R}(b)
\operatorname{Cov}_c(\sigma_a\sigma_b,\sigma_u\sigma_v),\\
D_{ij,R}(e)=H_{i,R}(u)H_{j,R}(v)-H_{i,R}(v)H_{j,R}(u).
\end{gathered}
\tag{6}
\]

The four vertices in (5) are distinct here. Apply (5), average with the unchanged independent weights, and use the triangle inequality after summing. Exact factorization of the two source sums gives

\[
\boxed{A_{ij,R}(e)\ge |D_{ij,R}(e)|.}
\tag{7}
\]

As usual, (5) is proved in finite volume and passes to the actual critical state at fixed \(R,e\). The source supports are finite at that stage. The weights are not changed to achieve the factorization.

The pair-covariance route to the fourth response therefore has the valid determinant certificate

\[
\sum_{\{ij\}\mid\{kl\}}A_{ij,R}(e)A_{kl,R}(e)
\ge
\sum_{\{ij\}\mid\{kl\}}|D_{ij,R}(e)D_{kl,R}(e)|,
\tag{8}
\]

where the sum runs over the three unordered partitions of \(\{1,2,3,4\}\) into pairs. A positive lower estimate for the right side would suffice at this step. Positivity of one inside–outside determinant alone does not suffice: each product also contains a determinant between two of the three outside source profiles.

## Continuum shell calculation

The following is only a diagnostic for the determinant certificate, not a replacement for the original critical lattice propagator or source law.

Take the Newton kernel \(K(x,y)=|x-y|^{-1}\) in \(\mathbb R^3\). Choose a nonzero smooth nonnegative first profile supported in a central ball. Choose the other three normalized smooth nonnegative profiles to be radial, supported in three disjoint concentric annuli, all outside a larger ball \(B(0,r_*)\). A cubical neighborhood of the first support and its collar may both be contained in \(B(0,r_*)\), so this inside–outside geometry is compatible with the type of source-excluding collar used in the actual problem.

For \(j\in\{2,3,4\}\), Newton's spherical averaging identity gives, for every \(|z|<r_*\),

\[
H_j^{\rm N}(z)
:=\int_{\mathbb R^3}\frac{\rho_j(y)}{|z-y|}\,dy
=\int_{\mathbb R^3}\frac{\rho_j(y)}{|y|}\,dy
=:c_j>0.
\tag{9}
\]

One direct verification is that the angular average of \(|z-r\omega|^{-1}\) equals \(r^{-1}\) when \(|z|<r\); integrate this identity against the radial density. Thus for any two probe points \(u,v\) in the inner collar,

\[
D_{jk}^{\rm N}(u,v)=c_jc_k-c_jc_k=0,
\qquad j,k\in\{2,3,4\}.
\tag{10}
\]

Every source pairing in (8) contains one such outside–outside pair. Hence the entire determinant-product certificate vanishes throughout this collar, even though all four profiles are nonzero, nonnegative, smooth, and pairwise disjoint. This remains true regardless of the inside–outside determinants involving the first profile.

The Newton kernel has the same inverse-distance upper scale as the standing critical infrared envelope, and on separated points it also obeys an inverse-square lower envelope after changing fixed constants. Such envelopes do not themselves explain how to rule out the cancellation in (10). A successful argument for the actual lattice kernel needs additional nonproportionality information or a lower bound retaining the sum \(m_{au}+m_{av}\) in (4), rather than only its difference. No claim is made that a Newton kernel satisfies every identity of the actual Ising model, or that the original fixed profiles have this radial form.

## Status

Equations (5) and (7) are proved for the actual Ising covariance and original smearing. Equations (9)–(10) are a separate continuum calculation showing a limitation of the determinant certificate. No polynomial nearest-neighbor collar response follows here. The exact four-source pair-covariance identity motivating (8) is proved and audited in [the quartic identity source](parity-quartic-bond-identity.md); this note assumes no additional lower bound from that identity. The complete present proof passed [independent review](parity-source-transport-review.md#determinant-transfer). The [canonical transport limitation](../work/parity-spatial-response.md#transport-limitation) links this full proof with its actual-Ising and separate continuum scopes intact.
