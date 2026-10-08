# Finite-energy reflected-source entropy obstruction

Research date: 2026-10-08. This note gives a finite-state obstruction to deducing endpoint relative entropy from the combination of bounded conditional spin odds, global spin-flip symmetry, a genuine reflected two-half source representation, a uniform mixed-partition covariance bound, matching-law Fisher information, and outgoing mixed-state Rényi control. All those inputs hold in the construction below with constants independent of the number of observed spins, while reverse endpoint entropy diverges even for a shrinking parameter difference.

This is an information-theoretic obstruction for the stated joint inputs. It is not a nearest-neighbor cubic Ising model and does not satisfy an asserted spatial signed-covariance comparison for arbitrary inhomogeneous source profiles. That additional physical structure is not discarded or disproved.

## Statement

For every integer \(k\ge64\) and every \(0<d\le1\), there is a finite positive probability model with \(k\) observed spins, two conditionally independent hidden halves, and bounded finite half-sources \(H_-,H_+\), such that its observed laws \(P_\theta\), \(0\le\theta\le1\), arise from the actual fixed-source tilt

\[
\frac{d\Pi_\theta}{d\Pi_0}
=\frac{e^{\theta(H_-+H_+)}}{\Pi_0e^{\theta(H_-+H_+)}},
\qquad P_\theta=\Pi_\theta|_X.
\tag{1}
\]

The following statements hold simultaneously.

* Each \(P_\theta\) is invariant under simultaneous reversal of all observed spins. Every observed one-site conditional probability lies in \([1/4,3/4]\), even when all hidden variables and all other observed spins are specified. The same statement holds in the two-parameter mixed-source laws.
* For \(F(s,t)=\log\Pi_0e^{sH_-+tH_+}\),

\[
0\le F_{st}(s,t)\le1,
\qquad I(P_\theta)\le4,
\qquad 0\le s,t,\theta\le1.
\tag{2}
\]

* The exact reflected-half affinity identity holds. If \(Q_{s,t}\) is the actual observed law of the source \(sH_-+tH_+\), then

\[
-\log\mathcal A(P_s,P_t)\le\tfrac12|t-s|^2,
\]

\[
D_2(Q_{s,t}\Vert P_s)
=D_2(Q_{s,t}\Vert P_t)
=-2\log\mathcal A(P_s,P_t)
\le|t-s|^2.
\tag{3}
\]

* Nevertheless,

\[
\boxed{
D(P_0\Vert P_d)
\ge\frac{d^2}{32\log^2 k}
\left(\frac{k}{32}-\log5\right)-\log2.
}
\tag{4}
\]

Taking \(d=k^{-1/4}\) makes the lower bound tend to infinity, while \(d^2\log(k+1)\to0\), the matching Fisher information stays bounded by four, and the affinity tends to one. In particular, no uniform estimate \(D(P_s\Vert P_t)\le C|t-s|^2\log(k+1)\) follows from these joint inputs.

## Observed spin laws and amplitudes

Write \(X\in\{-1,1\}^k\). Let \(q_0\) be the uniform product law, and let

\[
q_\pm(x)=\prod_{i=1}^k\frac{1\pm x_i/2}{2},
\qquad q_1=\tfrac12(q_++q_-).
\tag{5}
\]

Thus \(q_+\) and \(q_-\) have plus-spin probabilities \(3/4\) and \(1/4\), respectively. Both \(q_0\) and \(q_1\) are invariant under global spin reversal. Set

\[
a=\frac{2\log k}{d},\qquad
N=k^2,\qquad \varepsilon=k^{-3},\qquad
w=a^{-2},
\]

\[
f(\theta)=N\log\bigl(1+\varepsilon(e^{a\theta}-1)\bigr),
\qquad A_\theta=e^{f(\theta)},
\qquad
U_\theta(x)=A_\theta\sqrt{q_0(x)}+\sqrt w\sqrt{q_1(x)}.
\tag{6}
\]

Define

\[
Z(s,t)=\sum_xU_s(x)U_t(x),
\qquad
P_\theta(x)=\frac{U_\theta(x)^2}{Z(\theta,\theta)},
\qquad
Q_{s,t}(x)=\frac{U_s(x)U_t(x)}{Z(s,t)}.
\tag{7}
\]

These are strictly positive finite laws. Since \(k\ge64\) and \(d\le1\), one has \(0<w\le1\).

## Genuine finite source and finite energy

Let a hidden half-state space be the disjoint union
\(\mathcal Y=\{\star\}\sqcup\{0,1\}^N\).
For \(b\in\{0,1\}^N\), write

\[
r(b)=\varepsilon^{\sum_i b_i}(1-\varepsilon)^{N-\sum_i b_i},
\qquad
v(x,b)=\sqrt{q_0(x)}r(b),
\qquad
v(x,\star)=\sqrt w\sqrt{q_1(x)},
\]

\[
H(b)=a\sum_i b_i,\qquad H(\star)=0.
\tag{8}
\]

Every state has positive weight. On \((x,y_-,y_+)\), define the finite baseline law proportional to \(v(x,y_-)v(x,y_+)\). Its hidden halves are independent conditional on \(x\), and exchanging them is an exact reflection. Their source is bounded by \(0\le H\le aN\). Direct summation gives

\[
\sum_yv(x,y)e^{\theta H(y)}=U_\theta(x).
\tag{9}
\]

Thus the linear two-parameter tilt gives exactly (7), and (1) holds with \(H_\pm=H(y_\pm)\). Equivalently, \(U_\theta(x)/U_0(x)\) is the actual conditional half-source moment generating function. No arbitrary interpolation of the observed probability vector has been substituted for a source path.

Given both hidden half-states, the observed law is proportional to one of \(q_0\), \(q_1\), or \(\sqrt{q_0q_1}\), according to their active/inactive labels. Source tilting does not change that conditional law. The conditional odds of \(q_1\) lie in \([1/3,3]\), because it is a mixture of the two product laws in (5). Those of \(q_0\) equal one; those of \(\sqrt{q_0q_1}\) are the square root of the corresponding \(q_1\) odds, hence also lie in \([1/3,3]\). Therefore all observed one-site probabilities, with every hidden state and other observed spin fixed, lie in \([1/4,3/4]\). Averaging preserves this interval under any partial conditioning. Global observed spin reversal preserves every weight in (8).

This verifies the finite-energy and symmetry assertions in the statement. It does not assert a bounded physical field for the hidden half-state labels or a nearest-neighbor realization of the joint model.

## Mixed derivative and Fisher control

Put

\[
\kappa=\sum_x\sqrt{q_0(x)q_1(x)}\in(0,1),
\qquad b=\sqrt w\,\kappa,
\qquad c=w(1-\kappa^2)>0.
\]

Then

\[
Z(s,t)=A_sA_t+w+b(A_s+A_t)
=(A_s+b)(A_t+b)+c.
\tag{10}
\]

The physical log partition ratio is \(F(s,t)=\log Z(s,t)-\log Z(0,0)\). Its exact mixed derivative is

\[
F_{st}(s,t)
=\frac{cA_s'A_t'}{Z(s,t)^2}
\le w\,\frac{f'(s)}{A_s}\frac{f'(t)}{A_t}.
\tag{11}
\]

For \(z=\varepsilon(e^{a\theta}-1)\ge0\),

\[
f'(\theta)=aN\frac{z+\varepsilon}{1+z}
\le a\,[N\log(1+z)+N\varepsilon]
=a[f(\theta)+k^{-1}].
\]

Because \((u+1)e^{-u}\le1\) for \(u\ge0\),

\[
0\le f'(\theta)e^{-f(\theta)}\le a,
\qquad \theta\in[0,1].
\tag{12}
\]

Together with \(wa^2=1\), this proves \(0\le F_{st}\le1\). The observed score is twice the centered function \(\partial_\theta\log U_\theta\), while \(F_{st}(\theta,\theta)\) is its unmultiplied variance. Hence \(I(P_\theta)=4F_{st}(\theta,\theta)\le4\).

The exact affinity is

\[
\mathcal A(P_s,P_t)
=\frac{Z(s,t)}{\sqrt{Z(s,s)Z(t,t)}}.
\tag{13}
\]

Symmetry and integration of (11) over the parameter square prove its bound in (3). Squaring \(Q_{s,t}\), dividing by either endpoint law, and summing gives

\[
\sum_x\frac{Q_{s,t}(x)^2}{P_s(x)}
=\frac{Z(s,s)Z(t,t)}{Z(s,t)^2},
\tag{14}
\]

and the same expression for the other endpoint. This proves both outgoing mixed-state Rényi bounds without an estimate of a reverse divergence.

## Endpoint entropy lower bound

Let \(T(x)\) count the plus spins and put

\[
E=\{|T-k/2|\ge k/8\}.
\]

The elementary product-Bernoulli tail estimate gives

\[
q_0(E)\le2e^{-k/32},
\qquad q_1(E)\ge1-e^{-k/32}.
\tag{15}
\]

For completeness, the usual scalar bound \(\log\mathbb E e^{\lambda(B-\mathbb EB)}\le\lambda^2/8\) for a Bernoulli variable, summed over the independent coordinates and optimized in \(\lambda\), gives a one-sided deviation bound \(e^{-2u^2/k}\). Apply it with \(u=k/8\). The fair law uses two tails; under either biased component, the complement of \(E\) lies in one tail.

At the initial amplitude, \(Z(0,0)=1+w+2\sqrt w\kappa\le4\), so (15) and \(k\ge64\) give

\[
P_0(E)\ge\frac w8.
\tag{16}
\]

At the target amplitude, \(e^{ad}=k^2\), and

\[
f(d)=k^2\log(1+k^{-1}-k^{-3})\ge k/2.
\tag{17}
\]

The last bound follows from \(\log(1+x)\ge x-x^2/2\) for \(x\ge0\), giving \(f(d)\ge k-k^{-1}-1/2\) for \(k\ge2\). Expanding the square in (7), using \(Z(d,d)\ge A_d^2\), and bounding the normalized cross-component event probability by one yield

\[
P_d(E)
\le q_0(E)+wA_d^{-2}+2\sqrt w\kappa A_d^{-1}
\le5e^{-k/32}.
\tag{18}
\]

Data processing to the indicator of \(E\), followed by the elementary binary entropy bound \(H_2(p)\le\log2\), gives

\[
D(P_0\Vert P_d)
\ge P_0(E)\log\frac1{P_d(E)}-\log2
\ge\frac w8\left(\frac k{32}-\log5\right)-\log2.
\tag{19}
\]

The parenthesis is positive for \(k\ge64\). Substituting \(w=d^2/(4\log^2k)\) proves (4).

For \(d=k^{-1/4}\), the first term grows as a positive constant times \(\sqrt k/\log^2k\). Yet \(-\log\mathcal A\le d^2/2\to0\) and each outgoing mixed-state \(D_2\) is at most \(d^2\to0\). The corresponding reverse mixed-state entropy also diverges: the exact square-root midpoint identity gives

\[
D(P_0\Vert Q_{0,d})
=\tfrac12D(P_0\Vert P_d)+\log\mathcal A(P_0,P_d).
\tag{20}
\]

Its second term tends to zero, while its first diverges.

## Consequence for the physical route

Bounded physical-spin conditional odds do not by themselves make matching-law Fisher information control the same conditional scores under another amplitude's observation history. The construction satisfies even the exact finite two-half partition and outgoing mixed-state order-two identities, so those additions do not repair that transport step.

The open Ising target may still use stronger information absent here: the spatial comparison for arbitrary inhomogeneous physical row couplings, a signed-field two-point comparison after pinning, or a direct estimate of the transported conditional susceptibility or inverse boundary weight. The construction does not establish or contradict any such estimate. It supplies a precise joint-input obstruction rather than a claim that the actual critical cubic entropy target fails.

The [independent actual-file review](finite-energy-half-source-obstruction-review.md) reconstructed all twenty equations and passed the simultaneous finite-energy, reflected-source, mixed-partition, and entropy assertions without correction. The coordinating lattice-response author also read and approved the complete review. This remains a supporting message note; no canonical or navigation file or commit was changed.
