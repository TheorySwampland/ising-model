# Hölder regularity of the signed third row response

Research date: 2026-10-08. The established all-order local clock bound and signed third-cumulant tail imply a quantitative improvement beyond \(C^3\):

\[
\boxed{\qquad
p\in C^{3,1/11}([0,1]).
\qquad}
\tag{1}
\]

The actual finite-segment pressures and compatible finite-width pressures have the same uniform third-derivative Hölder modulus. Their existing \(C^3\) convergence therefore improves to \(C^{3,\gamma}\) convergence for every \(0<\gamma<1/11\).

This is an actual Ising response statement. It does not prove \(C^4\), and no Ising counterexample to \(C^4\) is constructed here. The proof uses the existing \(C^3\) theorem as an input, without re-auditing its outward-reference construction.

## Input and constant

Use the transverse row

\[
e_i=\{(0,0,i),(1,0,i)\},\qquad
E_i=\sigma_{(0,0,i)}\sigma_{(1,0,i)}.
\]

All backgrounds satisfy \(|\kappa_e|\le\beta=\beta_c\). Put

\[
T_\kappa(i,j,k)=\operatorname{cum}_\kappa(E_i,E_j,E_k),
\qquad
U_\kappa(i,j,k,l)=\operatorname{cum}_\kappa(E_i,E_j,E_k,E_l).
\]

The uniform constants \(C_{\rm tail}\) and \(C_{\rm sum}\) are those in [signed-spatial-third-response.md, equations (3)–(6)](../work/signed-spatial-third-response.md). In particular,

\[
\sum_{\max\{|j-i|,|k-i|\}>R}|T_\kappa(i,j,k)|
\le C_{\rm tail}R^{-1/10},
\qquad
\sup_i\sum_{j,k}|T_\kappa(i,j,k)|\le C_{\rm sum}.
\tag{2}
\]

They apply to finite free volumes, finite-width limits, and canonical infinite states, including repeated indices and nonstationary segment backgrounds.

Define

\[
c=\coth\beta,\qquad
B=\max\{1,2K_{\rm IR}\},
\qquad
K_4=8B^2(c^2+2c+3).
\tag{3}
\]

The symbol \(K_4\) here is a response constant, not a graph.

## Four-energy diameter bound

The [all-order clock response theorem](../work/clock-response-comparison.md), applied with two probe energies and two inserted energies, gives

\[
|U_\kappa(i,j,k,l)|
\le4\mathcal B_2
\left[
G_c(x_i,x_j)G_c(y_i,y_j)
+G_c(x_i,y_j)G_c(y_i,x_j)
\right].
\]

For the homogeneous comparison coupling \(\beta\), its distinguished-block constant obeys

\[
\mathcal B_2\le3+2c+c^2.
\]

When the two inserted edges coincide, the last \(c^2\) is replaced by \((1+c^2)/2\), so the displayed upper bound still holds.

Joint cumulants are symmetric in all four energy labels. Choose the two most separated row indices as the probe pair and the other two as insertions. The row propagator bound \(G_c\le B/(1+|i-j|)\) then yields

\[
\boxed{
|U_\kappa(i,j,k,l)|
\le
\frac{K_4}
{(1+\operatorname{diam}\{i,j,k,l\})^2}.
}
\tag{4}
\]

All repeated-index cases are included. The estimate is uniform in the volume and in the signed background.

Fix three indices and put \(d=\operatorname{diam}\{i,j,k\}\). Their smallest containing integer interval has \(d+1\) sites. Summing the right side of (4) over \(l\) gives

\[
\begin{aligned}
\sum_l(1+\operatorname{diam}\{i,j,k,l\})^{-2}
&=\frac1{d+1}
+2\sum_{r\ge1}\frac1{(d+r+1)^2}\\
&\le\frac3{d+1}.
\end{aligned}
\tag{5}
\]

Consequently the fourth cumulant is absolutely summable in one additional row position for every fixed triple, with a diameter-dependent bound.

## Comparison of arbitrary row profiles

Let \(\kappa,\kappa'\) be two admissible signed backgrounds agreeing away from the selected row, and let

\[
\delta=\|\kappa'-\kappa\|_{\ell^\infty(\mathrm{row})}.
\]

For a finite row difference \(d_l=\kappa'_{e_l}-\kappa_{e_l}\), bounded local tilting gives

\[
\frac{d}{ds}T_{\kappa+sd}(i,j,k)
=\sum_ld_lU_{\kappa+sd}(i,j,k,l).
\]

Every interpolated coupling remains in \([-\beta,\beta]\). Equations (4)–(5), followed by integration over \(s\in[0,1]\), prove

\[
\boxed{
|T_{\kappa'}(i,j,k)-T_\kappa(i,j,k)|
\le
\frac{3K_4\delta}
{1+\operatorname{diam}\{i,j,k\}}.
}
\tag{6}
\]

For an infinite profile difference, truncate it to finite intervals. Local canonical uniqueness identifies the limit of each fixed third cumulant with the target field. The uniform bound (6) then passes directly to that limit. No derivative with respect to an infinite-support source is asserted or needed.

The same statement holds in finite free volumes and fixed-width strip limits, with the same constants.

## Hölder anchored sum

For any row index set \(I\subseteq\mathbb Z\), define

\[
\Theta_\kappa^I(i)=\sum_{j,k\in I}T_\kappa(i,j,k).
\]

The sum is absolutely convergent by (2); \(I\) may be finite or infinite. This formulation includes both the full homogeneous susceptibility derivative and the clipped sums occurring in an actual finite segment.

For integer \(R\ge1\), use (6) inside
\(\max\{|j-i|,|k-i|\}\le R\) and (2) outside. Since

\[
\operatorname{diam}\{i,j,k\}
\ge\max\{|j-i|,|k-i|\},
\]

the interior sum is bounded using

\[
\sum_{\max\{|j-i|,|k-i|\}\le R}
\frac1{1+\max\{|j-i|,|k-i|\}}
=
1+8\sum_{r=1}^R\frac r{r+1}
\le8R+1.
\]

Thus, uniformly in \(i\) and \(I\),

\[
\boxed{
|\Theta_{\kappa'}^I(i)-\Theta_\kappa^I(i)|
\le
3K_4\delta(8R+1)+2C_{\rm tail}R^{-1/10}.
}
\tag{7}
\]

Let \(\alpha=1/11\). If \(0<\delta\le1\), choose
\(R=\lceil\delta^{-10/11}\rceil\). Then

\[
\delta(8R+1)\le17\delta^\alpha,
\qquad
R^{-1/10}\le\delta^\alpha.
\]

If \(\delta>1\), use the direct bound
\(|\Theta_{\kappa'}^I(i)-\Theta_\kappa^I(i)|\le2C_{\rm sum}\).
With

\[
H_*=\max\{51K_4+2C_{\rm tail},\,2C_{\rm sum}\},
\]

both cases give

\[
\boxed{
\sup_i|\Theta_{\kappa'}^I(i)-\Theta_\kappa^I(i)|
\le H_*\delta^{1/11}.
}
\tag{8}
\]

The case \(\delta=0\) is immediate. This is a Hölder bound for the anchored third response under arbitrary admissible signed row-profile changes; longitudinal stationarity is unnecessary.

## Softened pressure and its approximation

Use the actual homogeneous softened states, finite-width pressures \(p_r\), and actual finite-segment pressures \(f_N\) from [the signed \(C^3\) pressure theorem](../work/signed-spatial-third-response.md). A coordinate permutation and translation identify their row with the one above.

Their already proved derivative identities are

\[
p'''(t)=8\beta^3\Theta_{\mu_t}^{\mathbb Z}(0),
\qquad
p_r'''(t)=8\beta^3\Theta_{\mu_{r,t}}^{\mathbb Z}(0),
\]

\[
f_N'''(t)
=\frac{8\beta^3}{N}
\sum_{i=1}^N\Theta_{\mu_{N,t}}^{\{1,\ldots,N\}}(i).
\tag{9}
\]

Changing the softened parameter from \(s\) to \(t\) changes every affected row coupling by at most \(2\beta|t-s|\). All profiles remain critically dominated. Apply (8) to each identity in (9). With

\[
H_p=8\beta^3H_*(2\beta)^{1/11},
\tag{10}
\]

one obtains, for each \(g\in\{p,p_r,f_N\}\),

\[
\boxed{
|g'''(t)-g'''(s)|
\le H_p|t-s|^{1/11},
\qquad s,t\in[0,1].
}
\tag{11}
\]

The constant is independent of transverse width and segment length. In the segment case, (8) applies to the clipped index set and to each nonstationary anchor before averaging, so no homogeneous approximation near an endpoint is used.

The previous \(C^3\) theorem provides the derivatives and their continuity. Equation (11) proves \(p\in C^{3,1/11}([0,1])\), together with uniform third-derivative Hölder bounds for both approximation families. Endpoint derivatives retain their one-sided meaning.

## Stronger Taylor and convergence statement

For every admissible increment \(u\), so that \(t,t+u\in[0,1]\), the Hölder bound gives

\[
\begin{aligned}
\bigg|
g(t+u)-g(t)-g'(t)u
-\frac{g''(t)}2u^2-\frac{g'''(t)}6u^3
\bigg|
\le
\frac{H_p|u|^{3+\alpha}}
{(1+\alpha)(2+\alpha)(3+\alpha)},
\qquad \alpha=\frac1{11}.
\end{aligned}
\tag{12}
\]

This follows by integrating
\(g'''(t+v)-g'''(t)\) against the second-order Taylor kernel. It is uniform over \(p,p_r,f_N\), including admissible one-sided endpoint increments.

For \(0<\gamma<\alpha\), the existing uniform convergence of third derivatives and the common \(\alpha\)-Hölder bound imply convergence in the weaker \(\gamma\)-Hölder norm. Explicitly, if
\(\varepsilon=\|g'''-p'''\|_\infty\), then

\[
[g'''-p''']_{C^{0,\gamma}}
\le2\varepsilon^{1-\gamma/\alpha}H_p^{\gamma/\alpha}.
\]

Together with the existing lower-derivative convergence, this proves

\[
\boxed{
\|p_r-p\|_{C^{3,\gamma}([0,1])}\to0,
\qquad
\|f_N-p\|_{C^{3,\gamma}([0,1])}\to0,
\quad 0<\gamma<\frac1{11}.
}
\tag{13}
\]

Convergence in the endpoint \(C^{3,1/11}\) norm is not claimed.

## Limit of the conclusion

The diameter estimate (4) is summable in one free position after a triple has been fixed, but its displayed majorant is not summable in all three free positions at once. Therefore it does not justify differentiating the full third-response sum once more by absolute convergence.

That limitation concerns this bound, not the actual Ising fourth response. No divergence of the latter and no failure of \(C^4\) has been proved. The exponent \(1/11\) comes from balancing the established \(R^{-1/10}\) tail against the \(O(\delta R)\) local variation and is not claimed optimal.

No numerical tests, finite scans, navigation edits, or new proof branches are part of this note.
