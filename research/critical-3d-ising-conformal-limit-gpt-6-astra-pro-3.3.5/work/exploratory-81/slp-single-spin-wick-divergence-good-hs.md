# Working illustration: divergent initial Wick series with a bounded true HS fee

Unit Ising 3.3.5. Date 2026-10-13 UTC.
Mathematical coauthors: /root and /root/resume_slp_reception; each has
zero independent votes. Root supplied the example and coefficient
argument; the writer independently checked and records them here.
This is an unfrozen working record, not an independent review, accepted
batch, or modification of frozen EB80. No numerical evidence is used.

## 1. The complete original one-spin model

Take V={1}, no edges, the zero-field symmetric spin sigma=+1 or -1,
and the original complete source/rate w=q=1. Then F=G=1, qF=w,
and the only source-plus-vacuum root component is C=D=V, including
the repeated physical source/root. B_C=1, f=1, P_111=2, T0=4 and
the original once-Gram Pi0 has one atom of mass one. Nothing is
discarded or renormalized to another current experiment.

For the physical field z and actual observation O_t=t sigma+W_t,

\[
 \zeta(z)=\cosh z,\quad R_C(z)=\operatorname{sech}z,\quad
 \Delta_C(z)=\operatorname{sech}^2z,\quad
 K(z)=\operatorname{sech}^4z,\quad
 p_t(z)=\varphi_t(z)e^{-t/2}\cosh z.                 \tag{SW1}
\]

Here phi_t is the Gaussian density of variance t. With G a standard
normal variable, the actual original fees are therefore

\[
 \overline U(t)=e^{-t/2}E\,\operatorname{sech}^3(\sqrt tG)\le1,
 \qquad
 H_d(t)=2e^{-t/2}E\,\operatorname{sech}^7(\sqrt tG)
                         \le2\overline U(t).       \tag{SW2}
\]

The factor two retains both C and D contributions. The inequalities
hold for every t>=0, with Ubar(0)=1 and H_d(0)=2. At t=0 the formulas
use the degenerate observation directly; a density is needed only
for t>0. All quantities in SW2 are finite and Ubar(t)>0.

## 2. The actual initial-derivative Wick series fails in L2

Write tan z=sum_(n>=0) b_n z^(2n+1). Its differential equation gives
b_0=1 and (2n+1)b_n=sum_(i=0)^(n-1)b_i b_(n-1-i). Induction implies
b_n>=3^(-n), since the right side is at least n 3^(-(n-1)) and
3n>=2n+1. From tanh z=-i tan(i z), the actual deletion tensor is

\[
 \mathscr D^{(2r)}
   =(-1)^{r-1}(\log\cosh)^{(2r)}(0)
   =(2r-1)!\,b_{r-1}
   \ge (2r-1)!\,3^{-(r-1)}.                        \tag{SW3}
\]

These are the model's exact initial derivatives, not DTH upper-bound
constants. Let H_k be the probabilists' Hermite polynomial, so
E H_k(G)H_l(G)=1_(k=l) k!. The auxiliary initial Wick partial sums
are

\[
 W_t^{(M)}(G)=\sum_{r=1}^{M}
       \frac{(-1)^{r-1}t^{r-1}\mathscr D^{(2r)}}{(2r-2)!}
                                      H_{2r-2}(G).
                                                               \tag{SW4}
\]

The squared L2 norm of the r-th orthogonal term is exactly
t^(2r-2)(D^(2r))^2/(2r-2)!. SW3 bounds it below by

\[
 (2r-1)^2(2r-2)!\left(\frac{t^2}{9}\right)^{r-1}.    \tag{SW5}
\]

For every fixed t>0 these terms tend to infinity, in particular not
to zero. Thus SW4 is not Cauchy in Gaussian L2 and has no Gaussian
L2 limit at any positive time. This statement does not assert a
pointwise divergence theorem for every G or rule out other summations.

The actual function Delta_C(sqrt(t)G)=sech^2(sqrt(t)G) is bounded
and has a convergent ordinary L2 Hermite expansion. Its coefficients
are t^(k/2) E[Delta_C^(k)(sqrt(t)G)]/k!, not its initial derivatives.
Consequently the failure above coexists with the all-time true
relative HS bound SW2. It strengthens the illustration of EB80's
distinction: failure can concern the actual auxiliary initial Wick
series itself, and need not come only from coarse DTH constants.

All mathematics here is elementary hand calculation. This model is
an illustration of the auxiliary-series issue; it neither refutes a
uniform true HS estimate nor solves the original critical 3D problem,
which remains OPEN. No frozen or accepted object is changed.
