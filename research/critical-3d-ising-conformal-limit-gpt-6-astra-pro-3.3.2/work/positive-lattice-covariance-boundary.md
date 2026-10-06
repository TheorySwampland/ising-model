# A positive lattice comparison with recurrent Gaussian variance

Date: 2026-10-06. Ising 3.3.2, research batch 13. This is a new independent comparison manuscript. The cycle comes from the frozen envelope-information-boundary manuscript; the root proposed the positive lattice mixture below, and this note gives its complete verification.

The construction is a positive-definite lattice kernel with **coordinate site and bond reflection positivity**, specified real-space and Fourier monotonicity, ordinary and sliding infrared bounds, and the displayed DCP-type two-point inequality. Its Gaussian transform is analytic and has a positive spectral representation. It nevertheless has no regular variation or fixed pure-power amplitude, while every fixed positive threshold for \(V_*(N)/N^{9/2}\) has logarithmic density exactly \(2/3\).

The scope is narrower than the actual Ising covariance. In fact, Section 8 proves that this very kernel fails diagonal site reflection positivity, a property of the prescribed nearest-neighbor Ising state. No Ising counterexample, spin law, nearest-neighbor Gibbs specification, current representation, or four-point Binder identity is constructed. The result tests only the conditions explicitly verified here.

## 1. Explicit parameters and the comparison envelope

Set \(t_1=0\) and \(\delta_1=0\). For each integer \(j\ge1\), define \(s_j>0\) by

\[
(2e^{2j}+\delta_j)e^{-2s_j}-e^{2j}e^{-3s_j}=1,
\qquad
t_{j+1}=t_j+4s_j,\qquad
\delta_{j+1}=1-e^{2j-3s_j}.
\tag{LK1}
\]

This recursion is well defined with \(0\le\delta_j<1\). Indeed, the expression on the left of the equation for \(s_j\) is strictly decreasing for \(s\ge0\), starts at \(e^{2j}+\delta_j>1\), and tends to zero. Its derivative has sign determined by
\(-4e^{2j}-2\delta_j+3e^{2j}e^{-s}<0\). Bounding it between \(e^{2j-2s}\) and \((2e^{2j}+1)e^{-2s}\) gives

\[
j\le s_j\le j+\tfrac12\log(2+e^{-2j}),
\qquad
s_j=j+\tfrac12\log2+O(e^{-j}).
\tag{LK2}
\]

For the asymptotic assertion, the defining equation is
\(e^{2(s_j-j)}=2+\delta_je^{-2j}-e^{-s_j}\), and the last two terms are \(O(e^{-j})\). In particular \(e^{2j-3s_j}<1\), completing the induction for \(\delta_j\). Summation gives

\[
t_j=2j^2+O(j).
\tag{LK3}
\]

Define

\[
a_j=e^{-t_j/2},\qquad R_j=e^{t_j+2j},\qquad
A_j=a_jR_j^2.
\tag{LK4}
\]

The exact adjacent ratios are

\[
\frac{a_{j+1}}{a_j}=e^{-2s_j}\le e^{-2},
\quad
\frac{R_{j+1}}{R_j}=e^{4s_j+2},
\quad
\frac{A_{j+1}}{A_j}=e^{6s_j+4}\ge e^{10}.
\tag{LK5}
\]

Thus \(\sum_j a_j<\infty\), \(\sum_j a_j\log R_j<\infty\), and \(R_j\ge R_1=e^2\). The second summability follows directly from (LK2)–(LK3): \(a_j\le e^{-j(j-1)}\) and \(\log R_j=O(j^2)\).

For real \(N\ge1\), put

\[
\Phi(N)=\max_{j\ge1}\min(a_jN^2,A_j),
\qquad
S(N)=\sum_{j\ge1}\min(a_jN^2,A_j).
\tag{LK6}
\]

These are finite and

\[
\Phi(N)\le S(N)\le C\Phi(N)
\quad(N\ge1),
\tag{LK7}
\]

with one fixed constant. To prove this for \(R_j\le N<R_{j+1}\), terms \(k\le j\) are saturated and terms \(k\ge j+1\) are unsaturated. The largest terms in the two groups are \(A_j\) and \(a_{j+1}N^2\); their sums are bounded by these terms times \(1/(1-e^{-10})\) and \(1/(1-e^{-2})\), respectively. For \(1\le N<R_1\), all terms are unsaturated and the same argument applies. Consequently

\[
\Phi(N)=
\begin{cases}
a_1N^2,&1\le N<R_1,\\
\max(A_j,a_{j+1}N^2),&R_j\le N<R_{j+1}.
\end{cases}
\tag{LK8}
\]

The two terms on the second line meet at \(N=R_je^{s_j}\). Hence this \(\Phi\) is exactly the scalar \(\mathsf H\) of the frozen cycle construction, including its increasing recovery phases. In particular, \(S(N)/N^2\) and \(\Phi(N)/N^2\) are nonincreasing.

## 2. The lattice kernel and its verified positivity

For \(R\ge e^2\), define

\[
K_R(x)=\int_{1/R}^{1}e^{-u\|x\|_1}\,du,
\qquad
Z_*=\sum_{j\ge1}a_jK_{R_j}(0),
\qquad
G_*(x)=\frac1{Z_*}\sum_{j\ge1}a_jK_{R_j}(x).
\tag{LK9}
\]

Since \(K_R(0)=1-1/R\), the normalizer obeys

\[
0<1-e^{-2}\le Z_*\le\sum_ja_j\le(1-e^{-2})^{-1}.
\tag{LK10}
\]

All series converge uniformly in \(x\). The kernel is strictly positive, \(G_*(0)=1\), \(G_*(x)\le1\), and it has coordinate-permutation and coordinate-sign symmetries. Writing \(r=\|x\|_1\ge1\),

\[
K_R(x)=\frac{e^{-r/R}-e^{-r}}r,
\qquad
c\,\frac{e^{-r/R}}r\le K_R(x)\le\frac{e^{-r/R}}r,
\tag{LK11}
\]

where the lower constant can be \(1-e^{-(1-e^{-2})}\). In particular \(G_*(x)\le C/(1+\|x\|_1)\) and \(G_*(x)\to0\).

For \(u>0\), set \(r_u=e^{-u}\). The one-dimensional kernel \(r_u^{|n|}\) has the strictly positive Fourier density

\[
P_u(p)=\sum_{n\in\mathbb Z}e^{-u|n|}e^{inp}
=\frac{1-r_u^2}{1-2r_u\cos p+r_u^2}
=\frac{\sinh u}{\cosh u-\cos p}.
\tag{LK12}
\]

This follows by summing the two geometric series. The kernel \(e^{-u\|x\|_1}\) is the product of three such kernels, so it is positive definite. Integration in \(u\), positive summation in \(j\), and pointwise passage of finite quadratic forms prove that \(G_*\) is positive definite.

More explicitly, its spectral probability measure has density

\[
F_*(p)=\frac1{Z_*}\sum_{j\ge1}a_j
\int_{1/R_j}^{1}\prod_{\ell=1}^3P_u(p_\ell)\,du
\quad\text{relative to }dp/(2\pi)^3.
\tag{LK13}
\]

Tonelli gives total mass \(G_*(0)=1\), so this is a genuine positive spectral measure even though \(F_*(0)\) is infinite. Its Fourier coefficients are exactly (LK9), by Fubini with the integrable positive spectral density.

Here is the precise reflection-positivity assertion. For a coordinate plane \(x_1=c\), where \(c\) is an integer or half-integer, let \(\vartheta_c(x_1,x_\perp)=(2c-x_1,x_\perp)\). For finitely supported complex \(b_x\) on its lattice half-space \(x_1\ge c\),

\[
\sum_{x,y}\overline{b_x}b_yG_*(x-\vartheta_c y)\ge0.
\tag{LK14}
\]

For a single \(u\), the reflected kernel equals
\[
e^{-u(x_1-c)}e^{-u(y_1-c)}
e^{-u\|x_\perp-y_\perp\|_1}.
\]
Group the coefficients with each transverse location after multiplying by \(e^{-u(x_1-c)}\). The quadratic form is then one for the positive-definite two-dimensional transverse kernel. This proves (LK14) first for one \(u\), then for the integral and sum. Coordinate symmetry proves every coordinate site or bond case. This argument makes no assertion about a diagonal reflection.

Put \(q_*(n)=G_*(ne_1)\) for integer \(n\ge0\). It is decreasing, and the particular MMS comparisons used in the scalar argument hold directly:

\[
q_*(\|x\|_1)=G_*(x)\le q_*(\|x\|_\infty).
\tag{LK15}
\]

These displayed comparisons do not supply all reflected-spin inequalities of the Ising model.

The density \(F_*\) is decreasing in each \(|p_\ell|\) on \([0,\pi]\). For any fixed transverse momentum, \(k^2F_*(k,p_\perp)\) is nondecreasing for \(0<k\le\pi\). For the latter assertion it suffices to check \(k^2P_u(k)\), whose derivative has the sign of
\[
2(\cosh u-\cos k)-k\sin k
\ge2(1-\cos k)-k\sin k\ge0.
\]
The last inequality follows on writing \(k=2v\): its right side is \(4\sin v(\sin v-v\cos v)\), nonnegative for \(0\le v\le\pi/2\).

The ordinary Fourier infrared upper bound also holds:

\[
0<F_*(p)\le \frac C{|p|^2}
\qquad(p\in[-\pi,\pi]^3,\ p\ne0).
\tag{LK16}
\]

Indeed, for \(0<u\le1\), \(P_u(p)\le Cu/(u^2+p^2)\), by \(\sinh u\le Cu\), \(\cosh u-1\ge u^2/2\), and \(1-\cos p\ge2p^2/\pi^2\). Choose a coordinate with \(|p_\ell|=\|p\|_\infty=k>0\), and bound the other two factors by \(C/u\). The integrand in (LK13) is at most \(C/[u(u^2+k^2)]\le C/(uk^2)\). Integrate and use \(\sum_ja_j\log R_j<\infty\), together with \(k\ge |p|/\sqrt3\). No infrared theorem is being applied to a hypothetical Ising realization.

## 3. Exact Gaussian sums and the two single-kernel regimes

Define, for \(R\ge e^2\) and real \(N\ge1\),

\[
H_R(N)=\sum_xK_R(x)e^{-|x|^2/(4N^2)},
\qquad
\chi_R(L)=\sum_{\|x\|_\infty\le L}K_R(x).
\tag{LK17}
\]

Uniformly in \(R\ge e^2\), \(N,L\ge1\),

\[
c\min(N^2,R^2)\le H_R(N)\le C\min(N^2,R^2),
\quad
c\min(L^2,R^2)\le\chi_R(L)\le C\min(L^2,R^2).
\tag{LK18}
\]

For completeness, an \(\ell^1\) sphere of integer radius \(r\ge1\) in three dimensions has \(4r^2+2\) sites. This follows by extracting the coefficient of \(z^r\) in \(((1+z)/(1-z))^3\). On that sphere,
\(r^2/3\le |x|^2\le r^2\). Equations (LK11) therefore compare \(H_R(N)\) with
\[
1+\sum_{r\ge1}r e^{-r/R}e^{-c_1r^2/N^2},
\]
with two fixed positive choices of \(c_1\). Retain \(1\le r\le\lfloor\min(N,R)\rfloor\) for the lower bound. For the upper bound, dropping either exponential gives bounds \(CR^2\) and \(CN^2\). The onsite term is harmless since both widths are at least one. For the cube sum, the \(\ell^1\) ball of radius \(L\) lies inside the cube, which in turn lies inside the \(\ell^1\) ball of radius \(3L\). The same shell sums prove the second comparison; flooring a real \(L\ge1\) costs only a fixed factor.

Two asymptotic constants will be needed, beyond mere comparability:

\[
\frac{H_R(N)}{N^2}\longrightarrow
c_{\rm G}:=\int_{\mathbb R^3}
\frac{e^{-|v|^2/4}}{\|v\|_1}\,dv\in(0,\infty)
\quad\text{if }N\to\infty,\quad N/R\to0,
\tag{LK19}
\]

\[
\frac{H_R(N)}{R^2}\longrightarrow4
\quad\text{if }R\to\infty,\quad N/R\to\infty.
\tag{LK20}
\]

To prove (LK19), the onsite contribution and the short exponential \(e^{-\|x\|_1}/\|x\|_1\) in (LK11) are \(O(N^{-2})\) after normalization. The remaining normalized sum is
\[
N^{-3}\sum_{x\ne0}
\frac{e^{-(N/R)\|x/N\|_1}e^{-|x/N|^2/4}}{\|x/N\|_1}.
\]
On every annulus \(\varepsilon\le\|v\|_1\le L\), it converges by ordinary Riemann sums and uniform convergence of the first exponential. The inner part is at most \(C\varepsilon^2+O(N^{-2})\), by the exact sphere count; the limiting integral has the same bound. The outer part tends uniformly to zero as \(L\to\infty\), by Gaussian shell summation. This proves the full singular Riemann-sum passage.

For (LK20), let \(T_R=\sum_xK_R(x)\). The same exact sphere count gives
\[
T_R=K_R(0)+
4\sum_{r\ge1}r(e^{-r/R}-e^{-r})
+2\sum_{r\ge1}\frac{e^{-r/R}-e^{-r}}r
=4R^2+O(1+\log R).
\]
Here \(\sum_{r\ge1}r e^{-r/R}=e^{-1/R}/(1-e^{-1/R})^2=R^2+O(1)\), and \(\sum_{r\ge1}e^{-r/R}/r=O(1+\log R)\). Moreover,
\[
0\le T_R-H_R(N)
\le\frac1{4N^2}\sum_x|x|^2K_R(x)
\le C\frac{R^4}{N^2}.
\]
The last bound follows again from (LK11) and the shell sum of \(r^3e^{-r/R}\). Division by \(R^2\) proves (LK20).

## 4. An analytic Gaussian transform with exact density \(2/3\)

For the fixed kernel \(G_*\), set

\[
H_*(N)=\sum_xG_*(x)e^{-|x|^2/(4N^2)},
\qquad
\chi_*(L)=\sum_{\|x\|_\infty\le L}G_*(x).
\tag{LK21}
\]

Positive summation, (LK18), and (LK7) give

\[
H_*(N)\asymp S(N)\asymp\Phi(N),
\qquad
\chi_*(N)\asymp S(N)\asymp\Phi(N),
\quad N\ge1.
\tag{LK22}
\]

Every comparison constant is uniform over all real widths. Since \(S(N)/N^2\) is nonincreasing, this proves the all-ratio sliding bounds

\[
\frac{H_*(M)}{M^2}\le C\frac{H_*(N)}{N^2},
\qquad
\frac{\chi_*(M)}{M^2}\le C\frac{\chi_*(N)}{N^2}
\quad(M\ge N\ge1).
\tag{LK23}
\]

This \(H_*\) is an actual analytic positive Gaussian sum. In the variable \(a=1/(4N^2)\), its defining series converges normally on every compact subset of \(\{\operatorname{Re}a>0\}\), using \(G_*(x)\le1\). Its positive spectral measure \(\rho_*\) also gives the exact formula

\[
\frac{H_*(\sqrt s)}{(4\pi)^{3/2}s^{3/2}}
=\int_{[-\pi,\pi]^3}\sum_{\ell\in\mathbb Z^3}
e^{-s|p+2\pi\ell|^2}\rho_*(dp).
\tag{LK24}
\]

Poisson summation supplies the equality and positivity supplies Tonelli. This is a positive Laplace transform in \(s\), including every Poisson term; differentiation of any fixed order is dominated by a smaller positive exponential parameter. In particular,

\[
0\le\partial_{\log N}\log H_*(N)\le3
\quad(N>0).
\tag{LK25}
\]

The lower bound follows independently by differentiating the positive real-space sum.

The logarithmic-density calculation can be verified directly from (LK8). Write
\(y_\Phi(t)=e^{-3t/2}\Phi(e^t)\). In the \(j\)-th cycle, with \(u=t-t_j\), it has the three exact phases

\[
y_\Phi(t_j+u)=
\begin{cases}
e^{u/2},&0\le u\le2j,\\
e^j e^{-3(u-2j)/2},&2j\le u\le2j+s_j,\\
v_j e^{(u-2j-s_j)/2},&2j+s_j\le u\le4s_j,
\end{cases}
\qquad v_j=e^{j-3s_j/2}.
\tag{LK26}
\]

The peak is \(e^j\), the valley is \(v_j=2^{-3/4}e^{-j/2}(1+O(e^{-j}))\), and the last phase ends at one. For each fixed \(\eta>0\), once the peak exceeds \(\eta\) and the valley is below it, the total time above \(\eta\) in this cycle is exactly

\[
\frac83(j-\log\eta).
\tag{LK27}
\]

For \(\eta\ge1\), the first and second phases contribute \(2(j-\log\eta)\) and \(\frac23(j-\log\eta)\). For \(0<\eta<1\), they contribute \(2j\) and \(\frac23(j-\log\eta)\), and the third phase adds \(-2\log\eta\). Both sums equal (LK27). The total cycle duration is \(4s_j=4j+2\log2+O(e^{-j})\). Summing to a cycle endpoint therefore gives high time \(\frac43J^2+O_\eta(J)\) and total time \(2J^2+O(J)\). An incomplete last cycle changes both by \(O(J)\), proving the limit at arbitrary real final times.

Now let \(y_*(t)=e^{-3t/2}H_*(e^t)\). By (LK22), \(c y_\Phi\le y_*\le C y_\Phi\). Squeezing the high set between the two fixed-threshold sets for \(y_\Phi\) proves

\[
\boxed{
\lim_{T\to\infty}\frac1T
\bigl|\{t\in[0,T]:y_*(t)>\eta\}\bigr|=\frac23
\quad\text{for every fixed }\eta>0.
}
\tag{LK28}
\]

The comparison at the peaks and valleys also proves

\[
\liminf_{N\to\infty}\frac{H_*(N)}{N^{3/2}}=0,
\qquad
\limsup_{N\to\infty}\frac{H_*(N)}{N^{3/2}}=\infty.
\tag{LK29}
\]

Throughout cycle \(j\), \(|\log y_\Phi|=O(j)\) and \(t_j=2j^2+O(j)\). Thus

\[
\frac{\log H_*(N)}{\log N}\longrightarrow\frac32,
\qquad
\frac{\chi_*(N)}{N^{4/3}}\longrightarrow\infty.
\tag{LK30}
\]

The second assertion uses (LK22) and the strictly positive exponent gap \(3/2-4/3=1/6\), with an \(o(\log N)\) error.

## 5. The pointwise DCP-type lower bound and further critical-size checks

Define \(J_*(L)=\sum_{0\le k\le\lfloor L\rfloor}(k+2)q_*(k)\). There is one \(c_*>0\) such that

\[
\boxed{
q_*(n)\,[\chi_*(4n)+nJ_*(4n)]\ge c_*
\quad\text{for every integer }n\ge1.
}
\tag{LK31}
\]

In fact its \(nJ_*\) term alone suffices. Suppose \(R_j\le n<R_{j+1}\). The future kernel, using (LK11) and \(n/R_{j+1}<1\), gives
\[
q_*(n)\ge c\,a_{j+1}/n.
\]
For every \(1\le k\le\lfloor R_j\rfloor\), the current kernel gives \(K_{R_j}(ke_1)\ge c/k\). All these terms are present in \(J_*(4n)\), and hence
\[
J_*(4n)\ge c\,a_jR_j.
\]
Consequently

\[
nq_*(n)J_*(4n)\ge c\,a_ja_{j+1}R_j
=c\,e^{2j-2s_j}\ge c/3,
\tag{LK32}
\]

by (LK2). The fixed normalizer has been absorbed into \(c\). If \(1\le n<R_1\), the first kernel gives \(q_*(n)\ge c/n\), while \(J_*(4n)\ge2q_*(0)=2\); this handles the initial range. Thus (LK31) is proved as an algebraic property of the constructed kernel, rather than by applying the Ising DCP theorem outside its hypotheses.

For comparison with the retained memory inequality, define
\[
W_\Phi(t)=e^{-t/2}+\int_0^t e^{-(t-r)/2}y_\Phi(r)\,dr.
\]
Solving \(W_\Phi'=y_\Phi-W_\Phi/2\) on the three phases gives \(y_\Phi W_\Phi\ge1\): in the first phase the product is \(e^u+\delta_j\); in the second it is the decreasing expression in (LK1), stopped at one; in the last it is \(y_\Phi^2+1-v_j^2\). At the last endpoint, \(W_\Phi=2-v_j^2=1+\delta_{j+1}\), so these formulas hold inductively starting from \(W_\Phi(0)=1\). If
\[
\mathcal Z_*(t)=z_0e^{-t/2}+\int_0^t e^{-(t-r)/2}y_*(r)\,dr
\]
with a sufficiently large fixed \(z_0\), (LK22) gives \(\mathcal Z_*\ge cW_\Phi\). This memory function is distinct from the constant normalizer \(Z_*\) in (LK9). Therefore the same analytic transform satisfies

\[
y_*(t)\mathcal Z_*(t)\ge c>0
\quad(t\ge0),
\tag{LK33}
\]

and in particular the retained weaker \(y_*(y_*+\mathcal Z_*)\) memory barrier. This also follows by repeating the elementary shell and Gaussian-memory conversion from (LK31).

The axial logarithmic exponent exists:

\[
\frac{\log q_*(n)}{\log n}\longrightarrow-\frac32,
\qquad
\frac{n^2q_*(n)}{\log n}\longrightarrow\infty.
\tag{LK34}
\]

Here is a direct check rather than an inference from susceptibility. For \(R_j\le n<R_{j+1}\), the above lower bound and a matching coarse upper bound give

\[
c\,\frac{a_{j+1}}n\le q_*(n)\le C\,\frac{a_j}n.
\tag{LK35}
\]

For the upper bound, future coefficients sum to \(Ca_j\). If \(k<j\), put \(d=j-k\) and \(B=R_j/R_k\). By (LK5),
\(a_k/a_j=B^{1/2}e^{-d}\). Since \(n\ge R_j\), its numerator in (LK11) is at most
\(a_je^{-d}B^{1/2}e^{-B}\le Ca_je^{-d}\). Sum over \(d\). As \(\log n\) differs from \(t_j\) and \(t_{j+1}\) by \(O(j)\), (LK35) says
\(\log q_*(n)=-\frac32\log n+O(j)\), where \(\log n\asymp j^2\). This proves both assertions in (LK34).

The bubble also diverges. For \(1\le r\le R_j\), \(q_*(r)\ge c a_j/r\); hence

\[
\sum_{\|x\|_1\le R_j}G_*(x)^2
\ge c a_j^2R_j=c e^{2j}\longrightarrow\infty.
\tag{LK36}
\]

This uses the exact \(\ell^1\)-sphere count. These checks prevent a failure of one of these specified scalar growth conditions from being mistaken for the cause of the construction's oscillations.

## 6. Two distinct scale-ratio limits for the analytic transform

Fix any \(\lambda>1\). Define the two real scale sequences

\[
N_j=e^{t_j+j}=R_je^{-j},
\qquad
N'_j=R_je^{s_j/2}.
\tag{LK37}
\]

For the first sequence, \(N_j\to\infty\) and \(N_j/R_j\to0\). Equation (LK19) gives
\[
a_jH_{R_j}(N_j)\sim c_{\rm G}a_jN_j^2.
\]
The past and future terms are negligible relative to this term. By (LK18) and geometric summation, their respective relative upper bounds are

\[
C\frac{A_{j-1}}{a_jN_j^2}
=Ce^{2j-6s_{j-1}-4}\longrightarrow0,
\qquad
C\frac{a_{j+1}}{a_j}
=Ce^{-2s_j}\longrightarrow0.
\tag{LK38}
\]

The same estimates hold at \(\lambda N_j\), with constants depending only on the fixed \(\lambda\); (LK19) applies there as well. Thus

\[
\frac{H_*(\lambda N_j)}{H_*(N_j)}\longrightarrow\lambda^2.
\tag{LK39}
\]

For the second sequence, \(R_j\to\infty\) and \(N'_j/R_j=e^{s_j/2}\to\infty\), so (LK20) gives
\[
a_jH_{R_j}(N'_j)\sim4A_j.
\]
Past and future relative bounds are now

\[
C\frac{A_{j-1}}{A_j}
=Ce^{-6s_{j-1}-4}\longrightarrow0,
\qquad
C\frac{a_{j+1}(N'_j)^2}{A_j}
=Ce^{-s_j}\longrightarrow0.
\tag{LK40}
\]

Again the bounds hold at \(\lambda N'_j\). Hence

\[
\frac{H_*(\lambda N'_j)}{H_*(N'_j)}\longrightarrow1.
\tag{LK41}
\]

Equations (LK39) and (LK41) prove the failure of regular variation for every fixed \(\lambda>1\). Mere comparison with the nonsmooth envelope would not prove these ratio limits; the single-kernel limits and the negligible remaining terms are essential.

## 7. The actual Gaussian quadratic form of this covariance

Let \(w_N(x)=e^{-|x|^2/(2N^2)}\), and define the covariance quadratic form

\[
V_*(N)=\sum_{x,y}w_N(x)w_N(y)G_*(x-y).
\tag{LK42}
\]

It is finite and positive; no spin-valued realization is needed for this definition. Square completion and the exact lattice theta formula give

\[
V_*(N)=\pi^{3/2}N^3H_*(N)(1+\varepsilon_N),
\qquad |\varepsilon_N|\le Ce^{-cN^2}.
\tag{LK43}
\]

Indeed the inner translation sum is
\[
\sum_xe^{-|x-h/2|^2/N^2}
=\pi^{3/2}N^3
\left[1+\sum_{m\ne0}e^{-\pi^2N^2|m|^2}(-1)^{m\cdot h}\right],
\]
uniformly for every integer \(h\); positivity of the outer weights proves (LK43). The differentiated error bound also holds, because the derivative of the theta error is exponentially small and (LK25) bounds the derivative of its weighted average.

It follows from (LK28)–(LK30), using fixed-threshold squeezing to absorb \(1+\varepsilon_N\), that for every fixed \(b>0\),

\[
\lim_{T\to\infty}\frac1T
\bigl|\{t\in[0,T]:V_*(e^t)>b e^{9t/2}\}\bigr|=\frac23,
\tag{LK44}
\]

and
\[
\liminf\frac{V_*(N)}{N^{9/2}}=0,\qquad
\limsup\frac{V_*(N)}{N^{9/2}}=\infty,\qquad
\frac{\log V_*(N)}{\log N}\longrightarrow\frac92.
\]
At any other power, the logarithmic exponent excludes a finite nonzero amplitude. At the power \(9/2\), the displayed liminf and limsup exclude it. Thus no fixed positive pure-power amplitude exists for this quadratic form. Its two ratio subsequences have limits \(\lambda^5\) and \(\lambda^3\), respectively, by (LK39)–(LK43).

## 8. An explicit failure of diagonal reflection positivity

The coordinate qualification in (LK14) is necessary for this very mixture, not only for its individual summands. Let
\(\vartheta(x_1,x_2,x_3)=(x_2,x_1,x_3)\). For a positive integer \(L\), choose points
\[
p_1=(L,0,0),\qquad p_2=(3L,0,0),\qquad p_3=(3L,2L,0),
\]
all in the strict half-space \(\{x:x_1>x_2\}\), and coefficients \((1,-3,1)\). The reflected Gram matrix \([G_*(p_i-\vartheta p_j)]_{i,j=1}^3\) is

\[
\begin{pmatrix}
q_*(2L)&q_*(4L)&q_*(4L)\\
q_*(4L)&q_*(6L)&q_*(4L)\\
q_*(4L)&q_*(4L)&q_*(2L)
\end{pmatrix},
\]

whose quadratic form at those coefficients is

\[
\mathcal Q_L=2q_*(2L)+9q_*(6L)-10q_*(4L).
\tag{LK45}
\]

Define
\[
\psi(x)=e^{-2x}+\tfrac32e^{-6x}-\tfrac52e^{-4x}
=\tfrac12e^{-2x}(1-e^{-2x})(2-3e^{-2x}).
\]
One has \(\psi(x)=-x+O(x^2)\) as \(x\downarrow0\), and \(\psi(x)>0\) for \(x>\frac12\log(3/2)\). The contribution of a single \(K_R\) to (LK45) is exactly

\[
\frac{\psi(L/R)-\psi(L)}L.
\tag{LK46}
\]

Take \(L=L_j=\lfloor R_je^{-j}\rfloor\). For all sufficiently large \(j\), \(L_j\ge1\), \(L_j/R_j\to0\), and \(\psi(L_j)>0\). The \(j\)-th term of \(Z_*\mathcal Q_{L_j}\) is therefore at most \(-a_j/(2R_j)\). All terms with \(k>j\) are nonpositive: \(0<L_j/R_k\le L_j/R_j\) lies in the interval where \(\psi<0\), while \(\psi(L_j)>0\).

For the earlier terms use \(\psi(x)\le C e^{-2x}\) and discard the nonpositive \(-\psi(L_j)\). Their total positive part is at most

\[
\frac C{L_j}\sum_{k<j}a_ke^{-2L_j/R_k}
\le\frac C{L_j}e^{-2L_j/R_{j-1}}.
\tag{LK47}
\]

Here \(\sum a_k\) is bounded. Since \(L_j\ge R_je^{-j}/2\) eventually and
\[
\frac{R_je^{-j}}{R_{j-1}}
=e^{4s_{j-1}+2-j}\ge e^{3j-2},
\]
the ratio of (LK47) to \(a_j/R_j\) is at most
\[
C\exp\{j+t_j/2-e^{3j-2}\}\longrightarrow0.
\]
It follows that \(\mathcal Q_{L_j}<0\) for every sufficiently large \(j\). Thus \(G_*\) fails diagonal site covariance reflection positivity.

The prescribed nearest-neighbor Ising state does have this property. A direct finite-volume proof is enough here. Take a reflection-symmetric free box and condition on the spins on the fixed plane \(x_1=x_2\). No nearest-neighbor edge connects the two strict half-spaces without touching this plane: the integer difference \(x_1-x_2\) changes by at most one along an edge. Conditional on the plane, the two half-space spin families are therefore independent, and reflection identifies their conditional laws. For any complex function \(F\) of spins in one half,
\[
\langle\overline F\,\vartheta F\rangle
=\mathbb E\left|\mathbb E(F\mid\text{plane spins})\right|^2\ge0.
\]
For linear \(F\), this is precisely the nonnegativity of every reflected two-point Gram matrix. Pass symmetric free boxes to the prescribed free critical state for any fixed finite support. Hence the negative form (LK45) rules out this \(G_*\) as that Ising covariance already at the two-point level.

The construction does not show that all native two-point information is insufficient, nor that only a four-point argument could improve the normalization result. It shows insufficiency of the explicitly verified collection, while identifying an additional native reflection property that this particular comparison does not satisfy.

## 9. Sources, reading scope, and status

The frozen root manuscript, batch13-envelope-information-boundary.md, was completely read and independently reviewed before this construction. Its EB8–EB19 supply the cycle idea and occupation calculation. Equations (LK1)–(LK8) and (LK26)–(LK30) rederive the needed statements here; the positive lattice mixture and its consequences are new deductions from the proposed kernels.

The variance-density-envelope manuscript was completely read and audited in the separate batch13-review-variance-density.md. It specifies the native scalar hypotheses being tested. The retained own-unit work/gaussian-radius-memory.md and its complete review were fully read during this batch; its Gaussian square-completion/spectral section and exact pointwise DCP input were reopened for this proof. The constructed inequality (LK31) is proved directly. It does not use the original DCP theorem for a model outside that theorem's hypotheses.

The cached primary [Aizenman–Duminil-Copin arXiv:1912.07973v4](https://arxiv.org/abs/1912.07973v4) TeX source was read at lines 1090–1145 for the MMS reflection types and the two displayed radial comparisons. This is a section reading, not a new full-paper audit. The native diagonal site reflection proof above is also self-contained in finite nearest-neighbor boxes. No primary source is being cited for the new Fourier or reflection assertions of the constructed kernel: those assertions are proved explicitly here.

The source branch independently checked the mixture-dominance, pointwise product, and negative diagonal form before the manuscript was frozen; its full manuscript review is separate. The companion source record gives every actual input path, hash, byte count, and reading range. No numerical experiment or mathematical checker was used.

This manuscript changes none of EB, SW, ST, the canonical unit files, or other units. It does not resolve fixed pure-power normalization, full-sequence convergence, non-Gaussianity, or conformal covariance for the original critical Ising field. It gives a concrete positive-kernel boundary for the listed extracted estimates and preserves the additional diagonal obstruction in full.
