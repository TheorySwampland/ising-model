# Exact radial cancellation in the even Taylor current ensemble

Research date: 2026-10-06. Ising 3.3.2. This is an additional derivation after the positive-source multiplicity and radial-response notes were frozen. It does not modify either proof. The main new step is a complete ordered-pair switching identity in an unrooted even Taylor ensemble. It cancels every component with exactly two marked labels, before any spatial root transport is used, and gives an explicit positive multi-source residual measure for the remaining macroscopic radial drift.

The model after the stated limits is the prescribed infinite-volume free, zero-field, nearest-neighbor critical Ising state on \(\mathbb Z^3\). Source labels always retain multiplicity. All observation scales are real. No substitute Gibbs law, continuum field, or scale-convergence assumption is introduced.

## 1. The finite even ensemble and its exact normalization

Start on a finite ferromagnetic graph with nonnegative finite couplings and zero field. Write \(g_A=\langle\sigma_A\rangle_0=Z_A/Z_\varnothing\), and let \(\mu_A\) denote the current law with boundary \(A\). Every displayed source set is reduced modulo two. Let \(f\ge0\) be a nonzero source, put

\[
Y_f=\sum_xf_x\sigma_x,\qquad v_f=\langle Y_f^2\rangle_0,\qquad
\mathcal M_f(z)=\langle e^{zY_f}\rangle_0,\qquad z>0.
\tag{ES1}
\]

No variance normalization is required for the finite identities. Let \(m\) be an even nonnegative integer and \(\mathbf p=(p_1,\ldots,p_m)\) an ordered list of vertex labels. Set \(A(\mathbf p)=\triangle_{i=1}^m\{p_i\}\). Give the list probability

\[
\frac{z^m}{m!\,\mathcal M_f(z)}
\left(\prod_{i=1}^m f_{p_i}\right)g_{A(\mathbf p)},
\tag{ES2}
\]

then, conditionally on the list, sample independent currents
\((n_0,n_1)\sim\mu_\varnothing\otimes\mu_{A(\mathbf p)}\). Denote the resulting full law by \(\mathcal E_f^z\). Terms with \(g_A=0\), if a graph is disconnected, have zero mixture mass and are omitted.

The probabilities in (ES2) sum to one: the sum over lists is \(\langle Y_f^m\rangle_0\), all odd moments vanish, and the even exponential series is exactly \(\mathcal M_f(z)\). In particular the \(m=0\) term has mass \(1/\mathcal M_f(z)\) and is a pair of sourceless currents. There is no additional factorial or current partition function in this normalization. Indeed

\[
g_A\,\mu_\varnothing(n_0)\mu_A(n_1)
=\frac{w(n_0)w(n_1)}{Z_\varnothing^2}
\]

on the indicated current boundaries.

For a component \(C\) of the positive support of \(n_0+n_1\), let
\(c_C=\#\{i:p_i\in C\}\), counting all labels, even if their parity cancels. Every \(c_C\) is even by the component parity constraint. A component containing a selected label therefore has \(c_C\ge2\). Components with no labels have \(c_C=0\); they contribute to none of the sums below. Let \(c_i=c_{C(p_i)}\).

Define the nonnegative surplus

\[
\mathsf S=\sum_C c_C(c_C-2)
=\sum_{i=1}^m(c_i-2)\ge0.
\tag{ES3}
\]

This vanishes for every component with zero or two labels. A four-label component contributes \(8\); a six-label component contributes \(24\). These are label counts, not counts of distinct lattice sites. All four labels at the same site still give a four-label component and contribute \(8\).

## 2. Ordered-pair switching before the Taylor sum

For distinct label indices \(i\ne j\), put \(u=p_i,v=p_j\). The ordinary switching lemma gives

\[
g_{A(\mathbf p)}
(\mu_\varnothing\otimes\mu_{A(\mathbf p)})(u\leftrightarrow v)
=G(u,v)\,g_{A(\mathbf p)\triangle\{u\}\triangle\{v\}}.
\tag{ES4}
\]

On the switched side the first current has boundary \(\{u,v\}\); for \(u\ne v\) this forces its connection between the two marks. If \(u=v\), the switched source set is empty, the marked self-connection is automatic, and both sides are simply \(g_A\). Thus (ES4) also applies to repeated vertex labels. The condition \(i\ne j\) concerns indices, not sites.

Let \(a\) be any real function on the vertices. Sum (ES4) over every ordered pair \(i\ne j\), multiply by (ES2), and sum the even Taylor series. Since
\[
\sum_{j\ne i}\mathbf1_{\{p_i\leftrightarrow p_j\}}=c_i-1,
\]
the left side is the expected marked sum below. On the right, choosing the two ordered indices contributes \(m(m-1)\), so
\(m(m-1)/m!=1/(m-2)!\). The two chosen source weights give \(f_u f_v G(u,v)a(u)\); the remaining even list has length \(m-2\). Its entire Taylor sum is \(\mathcal M_f(z)\), cancelling the original ensemble normalizer. Consequently

\[
\boxed{
\mathbb E_{\mathcal E_f^z}\sum_{i=1}^m a(p_i)(c_i-1)
=z^2\sum_{u,v}a(u)f_u f_vG(u,v).
}
\tag{ES5}
\]

There is no factor \(1/2\): the pairs are ordered, and \(a\) is evaluated at the first label. Equivalently, one may sum over unordered pairs and place \(a(p_i)+a(p_j)\) on that pair; this gives exactly the same identity.

A single selected label has intensity

\[
\boxed{
\mathbb E_{\mathcal E_f^z}\sum_i a(p_i)
=z\sum_u a(u)f_u m_u(z;f),
\qquad m_u(z;f)=\frac{\langle\sigma_u e^{zY_f}\rangle_0}{\mathcal M_f(z)}.
}
\tag{ES6}
\]

Here the selection contributes \(m/m!=1/(m-1)!\), and the remaining odd Taylor series is \(\langle\sigma_u\sinh(zY_f)\rangle_0\). In particular
\(\mathbb E m=z\mathcal M_f'(z)/\mathcal M_f(z)\).

Subtracting (ES6) from (ES5) gives a positive marked measure:

\[
\boxed{
\mathbb E_{\mathcal E_f^z}\sum_i a(p_i)(c_i-2)
=\sum_u a(u)\,[z^2 f_u(Gf)_u-zf_um_u(z;f)].
}
\tag{ES7}
\]

For nonnegative \(a\), both sides are nonnegative. Taking \(a=1\) gives the exact total surplus

\[
\boxed{
\mathscr D_f(z):=\mathbb E_{\mathcal E_f^z}\mathsf S
=z^2v_f-z\frac{\mathcal M_f'(z)}{\mathcal M_f(z)}.
}
\tag{ES8}
\]

These statements use a complete Taylor sum. A fixed even source list does not have the same cancellation of its normalizer.

### Relation to the earlier rooted ensemble

Select one of the labels of the unrooted ensemble and condition its location to be \(u\), using the counting intensity of all labels. Its intensity is \(zf_um_u(z;f)\). Remove that selected label from the ordered list and keep it as the distinguished root mark. The remaining list is odd, its boundary together with the root is unchanged, and its conditional law is precisely the earlier positive-source rooted ensemble. The earlier root multiplicity is \(K_u=c_i-1\). Thus its identity \(\Omega_u=\mathbb E K_u\) agrees with
\[
zf_um_u\,(\Omega_u-1)=z^2 f_u(Gf)_u-zf_um_u.
\]
The weighting of root locations here is \(zf_um_u\), not \(f_u(Gf)_u\). This distinction is what supplies the surplus measure in (ES7).

## 3. Passage to the actual critical law

For a fixed finite list of lattice labels, the retained critical-current theorem applies to \(\mu_\varnothing\otimes\mu_A\): its marked components are almost surely finite, and finite free-box laws pass through finite-component localization. The component parity argument, switching identity, and all finite-list connectedness functions above therefore pass first for fixed sources. This is the same prescribed-state passage used in the frozen source-multiplicity proof.

The countable Taylor mixture causes no growing-source assumption. Pairing gives
\[
\langle Y_f^{2n}\rangle_0\le(2n-1)!!\,v_f^n,
\]
so
\[
\mathbb E_{\mathcal E_f^z}m^2
\le e^{z^2v_f/2}(2z^2v_f+z^4v_f^2).
\tag{ES9}
\]
All higher fixed moments of \(m\) have similar finite exponential-series bounds. Since \(\mathsf S\le m^2\), a fourth-moment bound makes the surplus uniformly integrable on bounded tilt intervals with \(v_f\) uniformly bounded. Finite-list convergence, followed by this tail control, passes (ES5)–(ES8).

At a fixed real Gaussian scale, use
\[
w_N(x)=e^{-|x|^2/(2N^2)},\qquad
f_N=b_Nw_N,\qquad b_N=V_N^{-1/2}.
\tag{ES10}
\]
Truncate \(f_N\) in \(\ell^1\), retaining this fixed \(b_N\). At each cutoff the finite identities are valid without requiring its variance to equal one. The spin sums converge uniformly, the MGF normalizers converge, and the label probabilities converge pointwise with limiting mass one. Hence the full mixtures converge in total variation. The finite-cutoff variances are at most one, so (ES9) and its higher-moment versions are uniform.

For the radial weights used below, their unboundedness is also controlled. For any nonnegative \(a\) with
\(\sum_x a(x)f_N(x)(Gf_N)_x<\infty\), the nonnegative form of (ES5) bounds the absolute selected-label sum by this finite quantity. The same identity with \(a\mathbf1_{\{a>L\}}\) controls its location tail uniformly over source cutoffs. For its source-order tail, selecting the ordered pair in (ES5) while retaining \(\mathbf1_{\{m>K\}}\) leaves the tail of the even Taylor series of order greater than \(K-2\); the same cancellation argument and pairing make that tail tend to zero. Thus all uses with \(a=1,q_N,|q_N-k_N|\), or any fixed power of \(q_N\), pass by truncation. Gaussian summability and the fixed-factor variance bounds ensure their finite right sides. The critical volume limit and source cutoff are removed at each fixed real \(N,z\), before any large-scale or small-tilt limit.

## 4. Exact removal of the two-label sectors in the radial flow

For the normalized Gaussian source write
\[
\ell_{N,x}=(Gf_N)_x,\quad
\mu_N(x)=f_N(x)\ell_{N,x},\quad
q_N(x)=|x|^2/N^2,\quad
k_N=\tfrac12\partial_{\log N}\log V_N.
\]
Then \(\sum_x\mu_N(x)=1\), \(\mathbb E_{\mu_N}q_N=k_N\), and
\(\partial_{\log N}f_N=(q_N-k_N)f_N\), as in the frozen radial proof. Set \(\mathcal E_{N,z}=\mathcal E_{f_N}^z\).

Taking \(a=q_N-k_N\) in (ES5) gives exactly
\[
\mathbb E_{\mathcal E_{N,z}}
\sum_i(q_N(p_i)-k_N)(c_i-1)=0.
\tag{ES11}
\]

Differentiation of the original MGF, or (ES6), gives
\[
\partial_{\log N}\log\mathcal M_N(z)
=\mathbb E_{\mathcal E_{N,z}}\sum_i(q_N(p_i)-k_N).
\]
Subtract (ES11). The result is

\[
\boxed{
\partial_{\log N}\log\mathcal M_N(z)
=-\mathbb E_{\mathcal E_{N,z}}
\sum_C(c_C-2)\sum_{\{i:p_i\in C\}}(q_N(p_i)-k_N).
}
\tag{ES12}
\]

For a component with zero labels the inner sum is empty and its contribution is zero. For a component with two labels its coefficient is zero. Every surviving component has at least four labels, with multiplicities retained. This removal of the two-label sectors occurs before an absolute value or a spatial window is introduced. Equation (ES12) has no sum over nearest-neighbor transport paths, so it incurs no factor \(N\) from such a path.

The minus sign is essential. It follows from \((c_i-1)=1+(c_i-2)\) and the zero mean in (ES11), rather than from any claim that the individual radial marks have one sign.

## 5. The explicit positive multi-source residual measure

The surplus is strictly positive at every fixed \(N,z>0\). For example the \(m=4\) lists with all four labels at one site contribute positively, and all other surplus contributions are nonnegative. Thus \(\mathscr D_N(z)>0\).

Define a probability measure \(\mathscr R_{N,z}\) on an even list, its two currents, and one selected label index \(i\) by

\[
\boxed{
d\mathscr R_{N,z}(m,\mathbf p,n_0,n_1,i)
=\frac{c_i-2}{\mathscr D_N(z)}
d\mathcal E_{N,z}(m,\mathbf p,n_0,n_1),
\qquad 1\le i\le m.
}
\tag{ES13}
\]

The right side is interpreted with counting measure in \(i\). It vanishes unless the selected component has at least four labels. It is an actual multi-source current measure, not only a definition through a spin covariance. Let \(\nu^\star_{N,z}\) be the pushforward by the selected location \(p_i\), and put
\(\mathfrak q_N(z)=\mathbb E_{\mathscr R_{N,z}}q_N(p_i)\).

The exact marked density, from (ES7), is

\[
\boxed{
\mathscr D_N(z)\nu^\star_{N,z}(x)
=z^2\mu_N(x)(1-\rho_{N,x}(z)),
\qquad
\rho_{N,x}(z)=\frac{m_{N,x}(z)}{z\ell_{N,x}}.
}
\tag{ES14}
\]

It follows that the frozen radial covariance and its current representation are precisely

\[
\boxed{
\operatorname{Cov}_{\mu_N}(q_N,\rho_N(z))
=-\frac{\mathscr D_N(z)}{z^2}\,[\mathfrak q_N(z)-k_N],
\qquad
\partial_{\log N}\log\mathcal M_N(z)
=-\mathscr D_N(z)[\mathfrak q_N(z)-k_N].
}
\tag{ES15}
\]

Thus the remaining sign is the difference between the mean squared radius of a label in a genuine surplus component and the mean squared radius under the linear pair measure \(\mu_N\). Every quantity in (ES13) is specified by the original graph, its currents, and the source coefficients; no conditional covariance is left unspecified inside that definition.

## 6. The four-label endpoint and its exact factors

For a fixed ordered four-label list \(\mathbf p\), let
\[
\mathcal U_4(\mathbf p)
=g_{A(\mathbf p)}
(\mu_\varnothing\otimes\mu_{A(\mathbf p)})
(\text{all four marked labels lie in one component}).
\]
The four-label pairing identity is
\[
\boxed{-\kappa_4(\sigma_{p_1},\sigma_{p_2},\sigma_{p_3},\sigma_{p_4})
=2\mathcal U_4(\mathbf p).}
\tag{ES16}
\]
To verify its coefficient directly, select the first label as root in (ES4) and sum its three possible partners. The root component has either two or four labels, so \(c_1-1=1+2\mathbf1_{\{\text{all four connected}\}}\). The right side is the sum of the three Wick pair products. Subtract \(g_A\), proving (ES16). This includes all coincidences of labels.

Consequently
\[
B_N=-\kappa_4(Y_N,Y_N,Y_N,Y_N)
=2\sum_{\mathbf p\in(\mathbb Z^3)^4}
\left(\prod_{j=1}^4 f_N(p_j)\right)\mathcal U_4(\mathbf p)>0.
\tag{ES17}
\]

At fixed \(N\), the leading contribution to the surplus is \(m=4\), with value \(8\) on its one-component event. Thus
\[
\mathscr D_N(z)
=\frac{8z^4}{4!}\sum_{\mathbf p}f_N(\mathbf p)\mathcal U_4(\mathbf p)+O_N(z^6)
=\frac{B_Nz^4}{6}+O_N(z^6).
\tag{ES18}
\]

In the limit \(z\downarrow0\), \(\mathscr R_{N,z}\) converges to the following probability: choose the ordered four-label current configuration with density
\[
\frac{2}{B_N}\left(\prod_{j=1}^4 f_N(p_j)\right)
g_{A(\mathbf p)}\,
d(\mu_\varnothing\otimes\mu_{A(\mathbf p)})
\mathbf1_{\{\text{all four connected}\}},
\]
and then choose one of the four label indices uniformly. The leading term has the stated total mass by (ES17); the higher-order tail is \(O_N(z^2)\) after normalization, by the positive Taylor series. This is a fixed-scale limit.

With the frozen fourth-response profile
\[
a_N(x)=\frac{-\kappa_4(\sigma_x,Y_N,Y_N,Y_N)}{\ell_{N,x}},
\]
its selected-label marginal is
\[
\boxed{\nu^\star_{N,0}(x)=\frac{\mu_N(x)a_N(x)}{B_N}.}
\tag{ES19}
\]
In particular
\[
\boxed{\partial_{\log N}\log B_N=4[\mathfrak q_N(0)-k_N].}
\tag{ES20}
\]
One may obtain this by differentiating (ES17), with four source weights, or from the exact frozen Binder identity. No small-tilt limit is exchanged with an infinite scale integral.

## 7. What exterior wiring adds to the signed expression

The full-current surplus in (ES12) has already removed every native two-label component. An exterior wiring can merge distinct such components and create surplus that was not present in the original current.

Fix a deterministic finite set \(W\). List the original current components meeting \(W\) as \(C_1,\ldots,C_J\), including any with zero labels. Let
\[
c_j=\#\{i:p_i\in C_j\},\qquad
A_j(a)=\sum_{\{i:p_i\in C_j\}}a(p_i),\qquad
C_W=\sum_jc_j,\quad A_W=\sum_jA_j.
\]
Delete the internal edges of \(W\) and wire \(W\). Every original component meeting \(W\) becomes part of one wired component: a path from an exterior site to its first visit to \(W\) uses no deleted internal edge, and sites already in \(W\) are wired directly. Components avoiding \(W\) are unchanged.

Hence the unweighted surplus increase is exactly
\[
C_W(C_W-2)-\sum_jc_j(c_j-2)
=2\sum_{j<k}c_jc_k.
\tag{ES21}
\]
For the signed marked sum appearing in (ES12), its increase is
\[
\boxed{
(C_W-2)A_W-\sum_j(c_j-2)A_j
=\sum_{j<k}\bigl[c_kA_j+c_jA_k\bigr].
}
\tag{ES22}
\]

The two terms for a pair of distinct components have a plus sign. They are not an antisymmetric difference of the two component ownerships. At \(a=q_N-k_N\), the global equality \(\mathbb E_{\mu_N}a=0\) controls the native connected-pair sum in (ES5); it does not set the cross-component sum (ES22) to zero.

There is a corresponding exact rooted-Palm expression. If \(w_j\) is the number of labels of \(C_j\) located in \(W\), then
\[
z\sum_{u\in W}f_N(u)m_{N,u}(z)
\mathbb E_{\mathcal Q_{u,N}^z}M_W^{\rm nr}
=\mathbb E_{\mathcal E_{N,z}}\sum_{j\ne k}w_jc_k.
\tag{ES23}
\]
To see this, select a label located in \(W\) using (ES6). If its component is \(C_j\), the nonroot multiplicity meeting \(W\) is \(\sum_{k\ne j}c_k\). Sum over the \(w_j\) possible selected indices. A signed root weight \(a(u)\) replaces \(w_j\) by \(\sum_{i:p_i\in C_j\cap W}a(p_i)\). This shows exactly what the weighted nonroot term counts.

Equations (ES21)–(ES23) are identities in the original model; no independent-component hypothesis is used. They identify the correction needed if one replaces the native surplus measure by an exterior-wired one. They do not prove that this signed cross-component correction vanishes. The earlier small-window bounds control its related nonroot attachment terms before a macroscopic transport sum, but supply neither its centered radial expectation nor a convergent signed scale integral.

## 8. Size of the residual and the energy interpretation

For completeness, the retained scalar Lee–Yang product gives a useful exact scale for the positive residual mass. At the same fixed \(N\), write the canonical root masses as \(p_j\ge0\), \(\sum_jp_j\le1\). Then
\[
\mathscr D_N(z)
=\frac{z^4}{2}\sum_j\frac{p_j^2}{1+p_jz^2/2},
\qquad B_N=3\sum_jp_j^2.
\]
The Gaussian canonical mass cancels in the first formula. These statements follow by differentiating the canonical product; the sums and derivatives converge locally uniformly because \(\sum_jp_j^2<\infty\). Since \(p_j\le1\),
\[
\boxed{
\frac{B_Nz^4}{6(1+z^2/2)}
\le\mathscr D_N(z)\le\frac{B_Nz^4}{6}.
}
\tag{ES24}
\]

Only this scalar same-scale consequence of the retained product is used here. Its extension from finite support to the fixed Gaussian follows by \(\ell^1\) source convergence and the uniform product-tail bound already proved in the Lee–Yang note; no assertion about convergence of the root masses as \(N\to\infty\) is made.

Let
\[
\mathcal L_N(z)=\mathbb EK_N-\mathbb E_{zf_N}K_N>0\quad(z>0)
\]
be the actual real-tilt gradient-energy loss. The retained native heat identity, with its exact variance cancellation, is
\[
\partial_{\log N}\log\mathcal M_N(z)
=-c_N\mathscr D_N(z)+z^2\mathcal L_N(z)+\varepsilon_N^{\rm heat}(z),
\]
\[
c_N=3-k_N,\qquad
|\varepsilon_N^{\rm heat}(z)|\le C_Zz^4e^{-cN}\quad(0\le z\le Z).
\]
Combining with (ES15) yields
\[
\boxed{
\mathfrak q_N(z)=3-\frac{z^2\mathcal L_N(z)}{\mathscr D_N(z)}
-\frac{\varepsilon_N^{\rm heat}(z)}{\mathscr D_N(z)}.
}
\tag{ES25}
\]

This also identifies the variables of the companion real-tilt balance. With
\(H_N(z)=z^2/2-\log\mathcal M_N(z)\),
\(\Xi_N(z)=zH_N'(z)/H_N(z)=\mathscr D_N(z)/H_N(z)\),
\(\Theta_N(z)=z^2\mathcal L_N(z)/H_N(z)\), and
\(\epsilon_N(z)=-\varepsilon_N^{\rm heat}(z)/H_N(z)\), the same exact relations read
\[
\boxed{
\partial_{\log N}\log H_N(z)
=\Xi_N(z)[\mathfrak q_N(z)-k_N],
\qquad
\frac{\Theta_N(z)}{\Xi_N(z)}
=3-\mathfrak q_N(z)+\frac{\epsilon_N(z)}{\Xi_N(z)}.
}
\tag{ES25a}
\]
The final error equals \(-\varepsilon_N^{\rm heat}(z)/\mathscr D_N(z)\). It has the same integrable bound used below. Neither identity orders \(\mathfrak q_N(z)\) and \(k_N\).

The sign of the heat error here is minus. Positivity of the measure gives \(\mathfrak q_N(z)\ge0\); positivity of the energy loss and (ES24) give
\[
0\le\mathfrak q_N(z)\le3+C_Ze^{-cN}/B_N
\quad(0<z\le Z).
\tag{ES26}
\]
The error is uniform even near zero because the two factors \(z^4\) cancel. The retained Binder lower bound makes \(e^{-cN}/B_N\) integrable in \(dN/N\).

At zero tilt, the exact fourth-order version is
\[
\mathfrak q_N(0)=3-3d_N/B_N+e_N/(4B_N),
\tag{ES27}
\]
where \(d_N=-\operatorname{Cov}(K_N,Y_N^2)=P_N+R_N\) and \(e_N\) has the sign convention of the frozen Binder heat equation. The apparently different error sign from (ES25) is consistent: its fourth-order coefficient is \(\varepsilon_N^{\rm heat}(z)=-e_Nz^4/24+O_N(z^6)\). In particular \(0<d_N/B_N\le1+O(e^{-cN}/B_N)\). This explicit pointwise upper constant follows from the nonnegative radial mark; it does not identify \(d_N/B_N\) with \(c_N/3\).

Since \(0\le k_N\le3\), equations (ES15), (ES24), and (ES26) give a native pointwise drift bound
\[
\boxed{
|\partial_{\log N}\log\mathcal M_N(z)|
\le \tfrac12 z^4B_N+C_Zz^4e^{-cN}
\quad(0<z\le Z).
}
\tag{ES28}
\]
This controls the drift at the scale of the actual non-Gaussian defect. It supplies no integrable upper bound for \(B_N\) over logarithmic scale.

## 9. The remaining signed estimate

For any fixed determining sequence \(z_j>0\) with \(z_j\to0\), the scalar full-family condition in the frozen radial proof is now equivalently
\[
\boxed{
\int_{\log N_0}^{\infty}
\mathscr D_{e^t}(z_j)
\bigl[\mathfrak q_{e^t}(z_j)-k_{e^t}\bigr]\,dt
\quad\text{converges to a finite real number for every }j.
}
\tag{ES29}
\]
The integrand is the explicit signed radial mark of the positive multi-source current measure (ES13). The equivalence follows by integrating the exact identity (ES15), with no Taylor expansion.

This formulation has removed the order-\(N\) adjacent-edge accumulation and the two-label sectors exactly. It has not proved the centered radial drift in (ES29) is summable or has a convergent signed primitive. The currently available estimates give \(\mathscr D_N(z)\asymp_z B_N\), a bounded nonnegative residual mean radius, and an integrable lattice error. They do not compare that mean radius to \(k_N\) with a convergent signed error. The four-label endpoint retains precisely the two-pin residual through (ES27); exterior wiring adds the explicit cross-component correction (ES22).

A useful sufficient next estimate would be a genuinely model-derived bound
\[
\int^\infty B_N\,|\mathfrak q_N(z_j)-k_N|\,\frac{dN}{N}<\infty
\]
for the determining amplitudes, or a direct convergent signed primitive in (ES29). No such estimate follows from (ES26)–(ES28) and the retained bounds \(0<B_N\le2\), \(N^{3/4}\log(2+N)B_N\to\infty\). If a positive Binder limit is to survive, decay of the surplus mass cannot be the mechanism; the centered radial mark itself must be controlled.

The fixed pure-power variance primitive remains a separate obligation. Equations (ES12)–(ES29) concern the actual normalized Gaussian scalar and its explicit surplus-current response. They do not settle the full joint field law, non-Gaussianity of a limit, OS axioms, or conformal covariance.

## 10. Proof and source record

The new combinatorial arguments (ES2)–(ES8), the weighted cancellation (ES11)–(ES15), four-label factors, and wiring corrections are proved above. The ordinary switching lemma and the fixed-source critical-current passage are the same fully reviewed inputs as in the frozen positive-source multiplicity proof. Its digest is a3cca94383093eebf8fc0308091cedce42eeac18183f5f65251fa8bc97e9c6e9.

The frozen positive-tilt radial-response note was read and audited completely at digest 7f5a2ce0adb48f494f54029041d953a6543ada18e83450c858d74adcce36832c. Its variance-centered radial identity and scalar determining-family criterion are used with exactly their stated single-Gaussian-source scope.

For (ES24), the complete Sections 1–2 of the retained Lee–Yang coordinates note were reread, including the paired product, canonical closure, and uniform product-tail proof. Its digest is e16abc29915a8f078595955b71f672e14a802ed0c96a767e24777226f3b2dc9c. The whole current-batch real-tilt balance note was read at digest 49cfe8cd6462fef0b23c0cbc584c2ed14de6375df663a3cceb4194a150cd0797; its same-scale scalar product differentiation agrees with (ES24). This is not a new full audit of every primary theorem cited by those retained notes.

The native heat identity was reread through Sections 1–6 of the Gaussian law-flow gradient-energy note, digest 845dbb0c6dde2e4e49a926dd9c93d39a35b91643b578d0b2affc691463383058. The actual real-tilt energy sign and pinning decomposition are retained own-unit results, already checked in the frozen profile cross-review. Their means and signed gradient coefficients are retained in (ES25)–(ES27).

No simulation or comparison family is used to infer the critical model's behavior. All other research units remain read-only.
