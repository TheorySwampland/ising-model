# Growing component sectors, a quadratic small-loss bound, and the finite-amplitude cost

Unit Ising 3.3.2. Formation author: /root/localized_response_frontier.
Date: 2026-10-12 UTC. Complete independent review and actual
whole-report author acceptance are closed, with subsequent verification.
The [full reception record](review-growing-component-small-loss-and-finite-amplitude-hybrid.md)
retains their exact objects and the original unresolved target.

Root supplied formation feedback on splitting the actual magnetic
integral before its amplitude is extended, checking the exponential
maximum, and preserving the real-scale and endpoint conventions below.
That contribution is author-side formation feedback, not an independent
review. The accepted MO main, final review and actual author acceptance
remain unchanged.

The new positive result is a quadratic upper bound on the actual
original small-loss row over a specified microscopic range. It also
gives an explicit upper bound on M's actual saturated remainder.
A three-sector estimate then bounds D's actual cardinality/loss row.
Growing endpoint or component heads can be removed directly at finite
magnetic amplitude. Finally, the explicitly relaxed hybrid certificate
has a proved optimization obstruction; the actual inverse row and
the original non-Gaussian conformal-limit target remain open.

## 1. The unchanged original objects and paid inputs

Fix real \(R\ge1\), \(s>0\), and the actual admissible coupling
\[
w_R(x)=e^{-|x|_2^2/(2R^2)},\qquad
W_R=\sum_xw_R(x),\qquad
C_R=E_{\beta_c}^{\rm f}X_{w_R}^2,\qquad
\lambda_R=C_R/W_R,
\]
\[
\beta=\beta_R(s)=\beta_c-\frac{s}{6\lambda_R}\in(0,\beta_c).
\tag{GT1}
\]
All losses, currents and subcritical spin quantities below use this
same \(\beta\). Only \(C_R\) is the prescribed critical variance.
Here \(X_f=\sum_xf_x\sigma_x\) and
\(G_\beta(x,z)=E_\beta^{\rm f}(\sigma_x\sigma_z)\);
all source series are absolutely convergent at fixed \(R\).
Write \(C=C_R\), \(\lambda=\lambda_R\), and
\[
F_x=\sum_z w_R(z)G_\beta(x,z),\quad F_0\ge1,\quad
V=E_\beta X_{w_R}^2,\quad \rho=V/C,\quad
K=-\kappa_{4,\beta}(X_{w_R}),\quad \epsilon=K/(2C^2)>0.
\tag{GT2}
\]
The component will be denoted \(\mathscr C\), to avoid confusing its
vertex set with \(C_R\). At endpoint \(y\), it is the complete
positive-support union component of the physical root in two independent
original zero-field currents of sources
\(\varnothing,\{0\}\triangle\{y\}\), with their actual source normalizers.
Positive even counts remain. When \(y=0\), both currents are vacuum,
but the physical root and its component remain. The component is finite
almost surely at this fixed subcritical coupling and contains \(0,y\).

Use its actual induced free complement and the entire Gaussian:
\[
\Delta_{\mathscr C}
=V-E_{\beta,\mathbb Z^3\setminus\mathscr C}^{\rm f}
       X_{w_R1_{\mathscr C^c}}^2,\qquad
r=\Delta_{\mathscr C}/C,\qquad N=|\mathscr C|\ge1,
\]
\[
\nu(A)=\lambda^{-1}\sum_yG_\beta(0,y)
 E_\beta^{\varnothing,\{0\}\triangle\{y\}}1_A(y,\mathscr C),
\qquad D=\nu(1)=\chi_\beta/\lambda,\qquad
\mathcal J=\nu(r^{-1/2}).
\tag{GT3}
\]
This is the original finite measure, not a probability. Its differently
weighted version is \(\nu_w=w_R(y)\nu\), of mass \(F_0/\lambda\).
The accepted EG10, EG12--13 give
\[
\nu_w(r^{-1/2})\le\frac2{\sqrt\pi}\frac{\sqrt C}{\lambda},
\qquad
\Delta_{\mathscr C}\ge\sum_{x\in\mathscr C}w_R(x)F_x
                 \ge F_0\sum_{x\in\mathscr C}w_R(x)^2.
\tag{GT4}
\]
The first inequality uses EG's true bounded-tilt magnetic integral and
the accepted CP scalar full-hole theorem. The other two are the
elementary source-touch decomposition and Gaussian translation identity.
They are credited inputs, not new standalone claims.

For integers \(j\ge0\), let \(B_j=\{x:\|x\|_\infty\le j\}\).
Write \(\chi_j^c=\sum_{x\in B_j}G_{\beta_c}(0,x)\).
For a real index \(t\ge1\), use the same sum over \(B_{\lfloor t\rfloor}\).
Retain GFR14's repaired all-ratio estimate at the critical coupling
and the all-real source facts stated in EFNR25.
With the fixed constant \(A=C_{\rm sl}\chi_1^c\ge1\), these give
\[
\chi_j^c\le A j^2\quad(j\ge1),\qquad
\lambda_R\le L R^2\quad(R\ge1),\qquad \lambda_R\longrightarrow\infty.
\tag{GT5}
\]
Here \(L\) is another fixed finite constant: GFR17 gives
\(\lambda_R\le K_{\rm GFR}\chi_R^c\), so \(L=K_{\rm GFR}A\)
after the retained integer-to-real adjustment.
The divergence of \(\lambda_R\) is the previously adopted critical
source fact in EFNR25; it is not inferred from an upper bound alone.
The \(j=0\) value is \(\chi_0^c=1\); it is not inserted into
\(A j^2\). The statements in this manuscript that use \(A n^2\)
always have an integer \(n\ge1\).

## 2. A sharp geometric source mass for every connected component

Define the deterministic increasing function on positive integers
\[
H_R(n)=\sum_{j=0}^{n-1}e^{-j^2/R^2},\qquad k=F_0/C>0.
\tag{GT6}
\]
For every finite nearest-neighbor connected vertex set \(\mathscr C\)
containing the root,
\[
\boxed{\quad
\sum_{x\in\mathscr C}w_R(x)^2\ge H_R(N),\qquad
r(\mathscr C)\ge k H_R(N).
\quad}
\tag{GT7}
\]
Choose a spanning tree rooted at zero and enumerate its vertices in an
order with each parent preceding its children. The \(j+1\)-st vertex
has a path to zero through at most \(j\) tree edges. Thus its
Euclidean norm is at most its \(\ell^1\) norm, which is at most \(j\).
Its squared Gaussian weight is at least \(e^{-j^2/R^2}\).
Summing proves the first inequality; GT4 proves the second.
The straight segment \(\{0,e_1,\ldots,(N-1)e_1\}\) attains equality
in the first inequality for every \(R,N\). This equality concerns only
the geometric source mass, not the true deletion loss or the
source-touch comparison in GT4.

For every integer \(n\ge1\), connectivity also gives
\(\mathscr C\subseteq B_{N-1}\). Hence
\[
\nu(N\le n)\le\lambda^{-1}\chi_{n-1}^\beta
           \le\frac{A n^2}{\lambda},\qquad
\nu(y\in B_n)=\frac{\chi_n^\beta}{\lambda}
           \le\frac{A n^2}{\lambda}.
\tag{GT8}
\]
For \(n=1\), the first bound uses only endpoint \(y=0\), of row mass
\(1/\lambda\), followed by \(A\ge1\). For \(n\ge2\), GKS and GT5
apply to \(\chi_{n-1}^\beta\le\chi_{n-1}^c\).
No conditional current probability has been discarded in the equality
for the endpoint event; its conditional probability is one.
Either upper bound can additionally be minimized with \(D\).

The exact geometric guarantee saturates:
\[
H_R(n)\le H_R(\infty)
\le 1+\int_0^\infty e^{-t^2/R^2}\,dt
=1+\frac{\sqrt\pi}{2}R.
\tag{GT9}
\]
The sum-integral comparison uses a decreasing positive function.
Because the geometric minimum in GT7 is attained by straight segments,
connectedness and cardinality alone cannot replace this minimum by a
larger quantity. This says nothing about an upper bound on the true
\(\Delta_{\mathscr C}\) of those segments: the full exterior response
can add loss beyond source touch.

## 3. A quadratic upper bound on the original small-loss event

Set
\[
\Theta_R=\frac{Rk}{e}=\frac{RF_0}{eC}.
\tag{GT10}
\]
For every real \(R\ge1\) and every \(0<\eta<\Theta_R\),
\[
\boxed{\quad
\nu(r\le\eta)\le
\frac{Ae^2}{\lambda}\left(\frac{\eta}{k}\right)^2.
\quad}
\tag{GT11}
\]
The estimate concerns the original full Gaussian loss and measure.
For \(\eta<k\), the event is empty by GT7. Otherwise let
\(m=\lfloor R\rfloor\ge1\). If \(N\ge m+1\), the first \(m+1\)
terms in \(H_R(N)\) are each at least \(e^{-1}\), because their
indices lie between zero and \(m\le R\). Consequently
\[
H_R(N)\ge(m+1)e^{-1}>Re^{-1}.
\]
This contradicts \(r\le\eta<\Theta_R\). Thus \(N\le m\).
For these remaining components every term of \(H_R(N)\) is at least
\(e^{-1}\), so \(r\ge kN/e\) and
\(N\le\lfloor e\eta/k\rfloor\).
If this floor is zero, the event is empty. Otherwise GT8 at this
positive integer proves GT11.
This handles noninteger and integer \(R\), the \(N=1\) atom, and the
closed event \(r\le\eta\). No endpoint atom at \(\Theta_R\) is put
into the range of GT11; the threshold restriction is strict.

In the probability row \(\nu/D\), the right side of GT11 must be
divided by the same actual \(D\). No normalization to one is implicit.
The bound can be minimized with \(D\) and with EG17 wherever both
strict threshold ranges apply. The powers \(\eta^2\) and
\(\sqrt\eta\) describe different paid bounds, not a new variance
normalization.

Two actual inverse-head consequences are useful. For \(0<\eta<\Theta_R\),
\[
\nu(r^{-1/2}1_{\{r\le\eta\}})
\le\frac{4Ae^2}{3\lambda k^2}\eta^{3/2}.
\tag{GT12}
\]
Indeed, if \(F(t)=\nu(r\le t)\), positive Tonelli gives exactly
\(\eta^{-1/2}F(\eta)+\frac12\int_0^\eta t^{-3/2}F(t)\,dt\)
for the left side. The \(r=\eta\) atom is included by the first term.
The integral is harmless at zero, since \(F(t)=0\) for \(t<k\).
Insert GT11 and integrate \(t^{1/2}\), which gives coefficient \(4/3\).

For an integer \(1\le n\le R\), GT7 and GT8 also give
\[
\boxed{\quad
\nu(r^{-1/2}1_{\{N\le n\}})
\le\frac{4A\sqrt e}{3\lambda}
          \sqrt{\frac C{F_0}}\,n^{3/2}.
\quad}
\tag{GT13}
\]
To treat the lower cardinality atom explicitly, put
\(F_N(t)=\nu(N\le t)\) for real \(t\ge1\).
The exact identity is
\[
\nu(N^{-1/2}1_{\{N\le n\}})
=n^{-1/2}F_N(n)
 +\frac12\int_1^n t^{-3/2}F_N(t)\,dt.
\]
An \(N=1\) atom contributes \(n^{-1/2}\) through the first term and
\(1-n^{-1/2}\) through the integral, hence its full mass.
For real \(t\ge1\), GT8 gives
\(F_N(t)\le A\lfloor t\rfloor^2/\lambda\le At^2/\lambda\).
The displayed expression is therefore at most
\((4A/(3\lambda))n^{3/2}\).
On \(N\le n\le R\), GT7 has \(r\ge kN/e\).
Multiplication by \(\sqrt{e/k}\) proves GT13.
Neither GT12 nor GT13 claims that this head tends to zero without
paying the displayed growing-scale factors.

## 4. An explicit upper bound on M's actual saturated remainder

For any \(\alpha>0\), define the actual original row
\[
\mathcal T_\alpha=\nu(e^{-\alpha r^2/\epsilon}).
\]
The new quadratic event bound gives
\[
\boxed{\quad
\mathcal T_\alpha\le
\frac{Ae^2}{\alpha\lambda}\frac{\epsilon}{k^2}
   +D e^{-\alpha\Theta_R^2/\epsilon}.
\quad}
\tag{GT14}
\]
For each positive \(r\),
\(e^{-\alpha r^2/\epsilon}
=\int_r^\infty(2\alpha t/\epsilon)e^{-\alpha t^2/\epsilon}\,dt\).
Tonelli therefore represents \(\mathcal T_\alpha\) by the same
integral against \(F(t)=\nu(r\le t)\).
Below \(\Theta_R\), use GT11; above it use \(F(t)\le D\).
The first integral is bounded by extending
\((2\alpha/\epsilon)t^3e^{-\alpha t^2/\epsilon}\) to infinity,
whose integral is \(\epsilon/\alpha\).
The second is exactly bounded by \(D e^{-\alpha\Theta_R^2/\epsilon}\).
The single integration point at \(\Theta_R\) has Lebesgue measure zero;
an atom of the loss there is fully covered by the second bound.
GT14 can always be minimized with \(D\).

M9 is exactly \(\mathcal T_{3/2}\), with the same \(\epsilon,r,\nu\).
Since \(K=2\epsilon C^2\), its new actual upper bound is
\[
\boxed{\quad
\mathcal T_R(s)\le
\frac{Ae^2K}{3\lambda F_0^2}
   +D\exp\!\left[-\frac{3R^2F_0^2}{e^2K}\right].
\quad}
\tag{GT15}
\]
This is an estimate on the original remainder, not its definition,
a substitute loss, or an inverse of a mean. The two displayed costs
have not been proved small on an original small-critical-deficit family.

## 5. A three-sector estimate on D's joint cardinality/loss row

Retain D7's exact constants
\[
c_N=\int_0^\infty\operatorname{sech}(t)^N\,dt.
\]
An elementary bound, retaining cardinality, is
\[
c_N\le\frac{\pi}{2\sqrt N}\qquad(N=1,2,\ldots).
\tag{GT16}
\]
For completeness, \(c_1=\pi/2\) follows by \(y=\tanh t\), and
\(c_2=1\) follows by integrating the derivative of \(\tanh t\).
For \(N>0\),
\[
(\tanh t\,\operatorname{sech}(t)^N)'
=(N+1)\operatorname{sech}(t)^{N+2}
 -N\operatorname{sech}(t)^N.
\]
The expression differentiated is zero at both endpoints \(0,\infty\).
Its integral therefore gives \(c_{N+2}=N c_N/(N+1)\).
Thus \((N+2)c_{N+2}^2\le N c_N^2\), since
\(N(N+2)\le(N+1)^2\). The odd and even inductions give
\(N c_N^2\le\pi^2/4\); the even starting value uses \(2\le\pi^2/4\).
This proves GT16 without a numerical evaluation.

For integers \(1\le n\le m\), choose either head
\[
E_n=\{N\le n\}\quad\hbox{or}\quad E_n=\{y\in B_n\},
\qquad
q_m=\frac{3m^2}{2R^2},\qquad
\Xi_m=kH_R(m+2).
\tag{GT17}
\]
Both choices satisfy \(\nu(E_n)\le An^2/\lambda\), and
\(E_n^c\) implies \(N\ge n+1\).
Partition its complement into
\(\mathcal B=E_n^c\cap\{\mathscr C\subseteq B_m\}\) and
\(\mathcal O=E_n^c\cap\{\mathscr C\nsubseteq B_m\}\).
On \(\mathcal B\), \(y\in B_m\), so \(1/w_R(y)\le e^{q_m}\).
On \(\mathcal O\), a root-to-exterior path gives \(N\ge m+2\),
and GT7 gives \(r\ge\Xi_m\).
These use the same complete component, rather than a different
endpoint law or a random-cluster surrogate. They also show that
\(r<\Xi_m\) confines the whole component to \(B_m\).

Set \(a=3/4\), and denote D8's actual joint row by
\(\mathcal U=\nu(c_N e^{-a r^2/\epsilon})\).
Then
\[
\boxed{\begin{split}
\nu(1_{E_n^c}c_Ne^{-a r^2/\epsilon})
&\le b\,e^{q_m}\frac{\sqrt C}{\lambda}
             \frac{\epsilon^{1/4}}{\sqrt{n+1}}
 +\frac{\pi D}{2\sqrt{m+2}}e^{-a\Xi_m^2/\epsilon},\\
\mathcal U
&\le\frac{\pi A n^2}{2\lambda}
 +b\,e^{q_m}\frac{\sqrt C}{\lambda}
             \frac{\epsilon^{1/4}}{\sqrt{n+1}}
 +\frac{\pi D}{2\sqrt{m+2}}e^{-a\Xi_m^2/\epsilon},
\qquad b=\frac{\sqrt\pi}{(3e)^{1/4}} .
\end{split}}
\tag{GT18}
\]
On \(\mathcal B\), apply GT16 and the actual density bound, then use
\[
\sup_{r>0}r^{1/2}e^{-a r^2/\epsilon}
=\left(\frac{\epsilon}{4ae}\right)^{1/4}
=\left(\frac{\epsilon}{3e}\right)^{1/4}
\tag{GT19}
\]
with the weighted inverse estimate GT4.
The product of \(\pi/2\) and \(2/\sqrt\pi\) is \(\sqrt\pi\),
giving precisely the first term of GT18.
On \(\mathcal O\), the simultaneous bounds
\(N\ge m+2\), \(r\ge\Xi_m\) give its second term, with mass at most
the original \(D\).
The head costs at most \((\pi/2)\nu(E_n)\).
This proves every term in GT18.
It is also legitimate to take the minimum with
\(\mathcal U\le(\pi/2)\mathcal T_{3/4}\) and GT14.

The retained inverse row on the same complement satisfies
\[
\nu(1_{E_n^c}r^{-1/2})
\le \frac2{\sqrt\pi}e^{q_m}\frac{\sqrt C}{\lambda}
       +\frac D{\sqrt{\Xi_m}}.
\tag{GT20}
\]
The two sectors give these two terms separately. No probability
normalizer is dropped. The near-sector term may be retained as the
smaller actual restricted weighted inverse expectation instead of
being bounded by EG's whole weighted budget.

## 6. Split the actual homogeneous magnetic integral before extending it

The response in this section is exactly
\[
q_R(s,u)=\frac{m_{\beta_R}(u/\sqrt C)}
                     {(u/\sqrt C)\lambda},\qquad u>0.
\tag{GT21}
\]
It is the original homogeneous-field response. It is not the
unweighted localized-Gaussian covariance row studied in CP/MO.

On each finite containing graph, insert the deterministic head
indicator into EFNR14 before integrating its actual homogeneous
field from zero to \(u/\sqrt C\).
On the head, the complete normalized ratio squared is at most one
at every nonnegative field. On its complement, use the already paid
M/D pointwise minimum of the Gaussian full-loss envelope and the
homogeneous independent-vertex factor. This gives, after passage,
\[
\boxed{\quad
q_R(s,u)\le
\nu(E_n)+\frac{\sqrt{\pi/2}}u
                   \nu(1_{E_n^c}r^{-1/2})
 +\frac{\sqrt C}{u}
                   \nu(1_{E_n^c}c_Ne^{-3r^2/(4\epsilon)}).
\quad}
\tag{GT22}
\]
The head fee is its actual row mass, with no \(\sqrt C/u\) factor.
This does not require defining a quotient of two infinite
homogeneous-field partition functions.

The field comparison has the same direction and hypothesis as M2--M5:
at the physical homogeneous field \(v/\sqrt C\), each scalar
comparison field \(z w_R/\sqrt C\), \(0\le z\le v\), lies below it.
Full normalized-ratio monotonicity and the finite GHS/LNR comparison
produce M's upper envelope at that unchanged physical field.
D4--D8 provide the independent-vertex bound and its integral.
No lower bound on the localized response is used as an upper bound
on \(q_R\), and no homogeneous loss is substituted for \(r\).

Here is the exact limit order for GT22. Fix \(R,s,u,n\) first.
For a fixed finite component, \(N\), the head indicator, its actual
full-source hole loss and the finite fourth source deficit converge.
The latter tends to the positive \(\epsilon\) in GT2.
The head is bounded by one, \(r^{-1/2}\le\sqrt C\) by the original
root diagonal bound, and \(c_Ne^{-3r^2/(4\epsilon)}\le\pi/2\).
EFNR20's complete-component total variation therefore passes these
integrated upper kernels at each fixed endpoint.
The summable majorant is a fixed multiple of \(G_\beta(0,y)\).
Positive-field free exhaustion passes the actual magnetization
on the left. This is a limit of finite inequalities with the full
homogeneous source, not differentiation of an infinite partition sum.
The extra parameter \(m\) and all geometric bounds can be applied
to the resulting actual infinite row at fixed parameters.
Only afterward can \(R,u,n,m\) vary.

Substituting GT18 and GT20 into GT22 gives the fully explicit bound
\[
\boxed{\begin{split}
q_R(s,u)\le \mathcal B_{n,m}(u):={}&
\frac{A n^2}{\lambda}
 +\sqrt2\,e^{q_m}\frac{\sqrt C}{\lambda u}
 +\sqrt{\frac\pi2}\frac D{u\sqrt{\Xi_m}}\\
&+b\,e^{q_m}\frac{C\epsilon^{1/4}}
                         {\lambda u\sqrt{n+1}}
 +\frac{\pi\sqrt C D}{2u\sqrt{m+2}}
                         e^{-3\Xi_m^2/(4\epsilon)}.
\end{split}}
\tag{GT23}
\]
All five terms have been estimated in the original law.
The useful stronger interface GT22 keeps the actual restricted
inverse expectation rather than replacing it by GT20.
The whole bound may also be minimized with \(D\).

There is a paid growing-head conclusion.
On the all-real admissible tail, choose
\[
n_R=\max\{1,\lfloor\lambda_R^{1/4}\rfloor\},\qquad
m_R=\lfloor R\rfloor.
\tag{GT24}
\]
GT5 gives \(n_R\to\infty\), \(n_R\le m_R\) eventually and
\(\nu(E_{n_R})\le A\lambda_R^{-1/2}\to0\).
This is uniform in the subsequently chosen finite amplitude \(u_R\).
For the component option it removes every fixed finite collection
of component sets eventually. For the endpoint option it removes
every fixed finite endpoint set eventually, including its entire
conditional current law.
It does not remove the tail terms in GT22 or GT23.
The conclusion is consistent with MO: MO concerns an integral
extended to infinite amplitude, while this head was bounded before
that extension.

## 7. The explicit hybrid relaxation has an optimization obstruction

Let \(\delta=\delta_R=K_{c,R}/(2C^2)\), with \(0<\delta\le1/4\),
and use the actual original test amplitude \(u=\delta^{-1/2}\).
M15 gives \(\epsilon\le\delta\); LNR/M16 give
\(q_R(s,u)\ge a_s=1/(s+4/3)>0\).
The elementary spin bound \(m_\beta(h)\le1\) then forces
\[
p_R:=\frac{\sqrt\delta\sqrt C}{\lambda}
      =\frac{\sqrt C}{\lambda u}\ge a_s,\qquad D\ge a_s.
\tag{GT25}
\]
This is an actual lower requirement, not an assumption on a critical
power or on the subcritical susceptibility mass.

Raw fourth-order coupling comparison with independent spins gives
\[
K\ge2\sum_x w_R(x)^4\ge2e^{-6}R^3,\qquad
\frac K{\lambda}\ge\frac{2e^{-6}}L R.
\tag{GT26}
\]
For the second bound in the first inequality, restrict to
\(B_{\lfloor R\rfloor}\): it has at least \(R^3\) vertices,
\(|x|_2^2\le3R^2\), and \(w_R(x)^4\ge e^{-6}\).
The final inequality uses exactly GT5. This lower bound applies
to the actual \(K\) at \(\beta_R(s)\), not only at criticality.

The fourth term of GT23 is, exactly,
\[
\frac{b}{2^{1/4}}\,e^{q_m}p_R\,
                  \frac{K^{1/4}}{\sqrt{n+1}}.
\]
Since \(n+1\le2n\), \(e^{q_m}\ge1\) and \(p_R\ge a_s\),
the sum of just the first and fourth displayed fees is at least
\[
\frac{A n^2}{\lambda}
   +d_s\frac{K^{1/4}}{\sqrt n},\qquad
d_s=\frac{b a_s}{2^{3/4}}>0.
\tag{GT27}
\]
For \(x,y>0\), elementary one-variable minimization gives
\[
\inf_{t>0}(xt^2+yt^{-1/2})
=5\,4^{-4/5}x^{1/5}y^{4/5}.
\]
Apply this with \(x=A/\lambda\), \(y=d_sK^{1/4}\).
Every legal integer pair \(1\le n\le m\) therefore obeys
\[
\boxed{\quad
\mathcal B_{n,m}(\delta^{-1/2})
\ge c_s(K/\lambda)^{1/5}
\ge c_s' R^{1/5},
\quad
c_s=5\,4^{-4/5}A^{1/5}d_s^{4/5}>0 .
\quad}
\tag{GT28}
\]
Here \(c_s'=c_s(2e^{-6}/L)^{1/5}\).
The calculation even allows arbitrary positive real \(n\), so no
integer or growing-window choice defeats this lower bound on the
displayed numerical certificate. The second fee in GT23 separately
has the simpler floor \(\sqrt2 a_s\).

These statements concern the explicit relaxation that replaces the
head by \(An^2/\lambda\), the restricted weighted inverse by its
whole EG budget, and the independent-vertex integral by GT16.
They are not lower bounds on any actual sector, \(\mathcal J\),
\(\mathcal U\), \(\mathcal T_R(s)\), or \(q_R(s,u)\) obtained by
reversing GT22--GT23.
If the head fee is capped by \(D\), the two cases
\(An^2/\lambda\le D\) and \(An^2/\lambda>D\) give a floor
\(\min\{c_s'R^{1/5},a_s\}\).
Taking the minimum of the whole displayed bound with \(D\)
still leaves that fixed positive floor on a hypothetical
large-\(R\) small-deficit family.
This does not exclude estimates that retain a smaller actual
head mass, a smaller restricted weighted inverse budget,
the unextended finite-amplitude kernel, the full regional response,
or a stronger geometric description than connectedness alone.

## 8. Exact range, source boundaries and the remaining task

EG20 and SX22--24 give
\(\rho\lambda\le F_0\le 2^{3/2}\rho\lambda\).
Consequently
\[
\frac{\rho R}{eW_R}\le\Theta_R
\le\frac{2^{3/2}\rho R}{eW_R}.
\tag{GT29}
\]
With the retained all-real \(W_R\asymp R^3\), the quadratic
small-loss range has order \(\rho R^{-2}\), with the actual
\(\rho\) retained. GT9 also bounds every \(\Xi_m\) by a
constant times \(RF_0/C\), regardless of how \(m\) grows.
No scale-uniform lower bound on \(\rho\) or upper bound on \(D\)
has been supplied.

GT11--15 are newly paid original small-loss, truncated inverse and
saturated-remainder bounds. GT18 bounds the actual joint
cardinality/loss row with explicit costs. GT22--24 remove
a growing microscopic head at finite amplitude.
GT28 prevents the subsequently displayed elementary relaxations
from being presented as a route that merely needs an optimized
choice of \(n,m\).
The actual remaining quantities in GT22, and the rates in GT15
and GT18, still require stronger information.
No unconditional \(\sqrt{\delta_R}\mathcal J_R(s)\to0\), usable
joint-remainder decay, positive Binder floor, fixed anomalous
exponent, unique full-mesh non-Gaussian field, or conformal/OS/
clustering conclusion has been established.

The direct mathematical bodies are identified in the accompanying
[formation source ledger](review-growing-component-small-loss-and-finite-amplitude-hybrid.md#formation-source-ledger). The main identities are:

| Source | Exact body and scope used |
| --- | --- |
| EG accepted author-v2 | 17,074 B / 436 LF; blob d1c1b3b102679d91ea8f3e6d9c2b2d9843353130. Entire body reread for this successor. EG10, EG12--13 and EG20 are the direct positive-source inputs. |
| EG final independent report and actual acceptance | Report 40,143 B / 345 LF, blob 760e303f5850bc153da5fb2617a1a6772efd61f9; acceptance 10,684 B / 133 LF, actual acceptance time 15:39:55 UTC. Both complete bodies were actually read for this successor, as was the final 64-LF revision record. The accepted object is v2; no future reception is inferred from a draft status line. |
| M and D | Complete retained bodies at immutable commit 388e0d5856a451fe6857237ffcade012a7a1a895: M 14,534 B / 396 LF, blob 5ed8c409e36d8b5daea4d09a66f12e1ceb75f1df; D 7,459 B / 123 LF, blob a7ce6bd19d29859b790f7ce2e1350d34bf918acb. Both complete bodies were reread. Their original full-loss upper kernels, homogeneous field comparison, raw \(\epsilon\le\delta\), and vertex integral are retained. Their independent reviews are received as stated by those adopted bodies, not claimed as new full readings in this successor. |
| GFR | Complete retained source 20,041 B / 335 LF, blob 3d1a322c706a5cc1312ffdc0bdc0dca8a5178f29, at immutable commit 075aeab9bfbb1950695337fe09aac18f0d47a174. Its earlier whole reading is retained; Section 4 was reread here. GT5 uses GFR14/17 and the retained all-real divergence. The repaired VE all-ratio proof, rather than the problematic printed primary prefactor, is the adopted contract. No new whole primary-paper or VE review is asserted. |
| EFNR and LNR | Complete retained bodies: EFNR 25,009 B / 333 LF, blob 33db3c7b16e49cdc48149081f70bf2f6e1fd7d93; LNR 12,659 B / 197 LF, blob cb700ef91476b08e23c8a2c00dae50aa509c39f6. EFNR's finite covariance identity, full-ratio monotonicity and complete subcritical component passage, and LNR's unchanged original target and magnetic lower response are used. EFNR's relevant complete Sections 4--7 were reread here. The earlier full body readings and upstream sharpness/current construction scopes are retained. |
| Published SX | 20,291 B / 339 LF, blob 92431ef323239c2514ec7c030acc5c7469eef502, at immutable commit 388e0d5856a451fe6857237ffcade012a7a1a895. Entire body reread. The Gaussian comparison SX22--24 and the explicitly stated raw independent-spin bound are used; its second-moment theorem is not misused as a small-loss upper estimate. |
| Accepted MO | Frozen 21,272 B / 360 LF, blob 2cc0ed64bb6352cb6e9a4c892c18ebe1ccc7e3fc. Its complete independent report and actual author reception are closed. The retained whole reading is used only to state the difference between an infinite-amplitude actual-response obstruction and the finite-amplitude head bound here. MO is not a mathematical premise for GT7--28. |

This is a bounded source comparison. Scoped searches and partial
orientation reads of WR/PR/ND and existing local files are not
represented as whole new readings or additional proof inputs.
CP's scalar theorem is used through EG's complete accepted proof;
the separate CP whole-report reading is not claimed for this
successor author. No new remote source retrieval or fresh primary
literature audit was performed in this branch.

No numerical search, graph scan, simulation, symbolic mathematical
program or formal proof search was used. File operations only record
the exact manuscript/source bytes and reading history.
Only this author's authorized intake directory was written.
The complete independent review, actual author acceptance and
subsequent verification are preserved in the linked reception record.
