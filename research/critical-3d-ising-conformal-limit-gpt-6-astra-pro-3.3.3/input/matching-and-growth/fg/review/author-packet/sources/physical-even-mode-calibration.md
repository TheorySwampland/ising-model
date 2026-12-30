# Physical even-mode calibration on a free chain

Unit: Ising 3.3.6. Date: 2026-10-09. This is an exact auxiliary Ising calculation, not a result for the full three-dimensional critical lattice. It uses the physical allocation densities introduced in the [source theorem](../../../../../allocation-variance/mp/author/sources/query-bridge.md). The source normalization is unchanged throughout.

## Statement

Let the graph be the free nearest-neighbor path on \(1,\ldots,N\), with zero field and a fixed coupling \(J>0\) on every edge. Put
\[
t=\tanh J\in(0,1),\qquad
X_N=\sum_{i=1}^N\sigma_i,\qquad C_N=\mathbb EX_N^2.
\]
For an independent replica \(Y_N\), let \(P_N=(X_N+Y_N)/2\), \(Q_N=(X_N-Y_N)/2\), and \(q_i=\sigma_i\tau_i\). Define the actual complete-allocation densities
\[
f_N=\frac{2\mathbb E(P_N^2\mid q)}{C_N},\qquad
g_N=\frac{2\mathbb E(Q_N^2\mid q)}{C_N},\qquad
m_N=\frac{f_N+g_N}{2},
\]
and the original normalized fourth deficit
\[
\delta_N=\frac{3C_N^2-\mathbb EX_N^4}{2C_N^2}.
\]
Then, for every fixed \(0<t<1\), as \(N\) tends to infinity,
\[
\boxed{
\begin{aligned}
N\operatorname{Var}(m_N)&\longrightarrow\frac{4t^2}{1-t^2},\\
N\delta_N&\longrightarrow\frac{1+4t+t^2}{1-t^2},\\
N\operatorname{Var}(f_N)&\longrightarrow\frac{1+4t+9t^2}{1-t^2},\\
\frac{\operatorname{Var}(f_N)}{\delta_N}
&\longrightarrow
\frac{1+4t+9t^2}{1+4t+t^2}.
\end{aligned}}
\tag{C1}
\]
Consequently, any constant \(K\) in a proposed bound
\[
\operatorname{Var}(f)\le K\delta
\tag{C2}
\]
that is asserted for every finite free ferromagnet, every positive coupling and every nonnegative source must satisfy \(K\ge7/3\). In particular, \(K=2\) is false already on sufficiently long free paths with
\[
t>\frac{2+\sqrt{11}}7.
\tag{C3}
\]
The order of the sharp-constant calibration is first \(N\to\infty\) at fixed \(t<1\), then \(t\uparrow1\). This calculation does not prove (C2) for \(K=7/3\), or for any finite universal \(K\). It is unrelated to the other units' distinct current-component collision candidate \(A_w\le2\delta_w\).

## Actual overlap law

On a free Ising tree the edge spins \(\sigma_i\sigma_{i+1}\) are independent and have mean \(t\); the root spin is an independent fair sign. The same holds independently in the second replica. Thus
\[
\kappa_i=q_iq_{i+1}
\]
are independent signs, with
\[
\mathbb P(\kappa_i=+1)=p=\frac{1+t^2}{2}.
\tag{C4}
\]
The global sign \(q_1\) is fair and independent of all these edges.

Fixing the complete \(q\), the original two-replica edge weight becomes
\[
\exp\{J\sigma_i\sigma_{i+1}(1+\kappa_i)\}.
\]
Within a constant-\(q\) run the conditional coupling is therefore \(2J\); across a change of \(q\) it is zero. Set
\[
a=\tanh(2J)=\frac{2t}{1+t^2},\qquad pa=t,\qquad I_i=\mathbf1_{\{\kappa_i=+1\}}.
\tag{C5}
\]
For a pair \(i<j\), exactly one of its plus and minus conditional correlations is \(a^{j-i}\) if the entire interval has constant \(q\), and both are zero otherwise. Summing the two actual color variances gives the exact identity
\[
\boxed{
M_N:=C_Nm_N
=N+2\sum_{\ell=1}^{N-1}a^\ell
\sum_{i=1}^{N-\ell}\prod_{k=i}^{i+\ell-1}I_k.
}
\tag{C6}
\]
No replacement allocation measure or auxiliary endpoint distribution is used. The \(I_i\) in (C6) are precisely the independent edge variables of (C4). Diagonal source labels supply the term \(N\).

The original two-point function on this same path is \(t^{|i-j|}\), so
\[
C_N=N+2\sum_{\ell=1}^{N-1}(N-\ell)t^\ell
=\chi N+O_t(1),\qquad
\chi=\frac{1+t}{1-t}=e^{2J}.
\tag{C7}
\]

## Exact even fluctuation

Extend the independent \(I_i\) beyond the right endpoint without changing the finite path's law, and define the stationary sequence
\[
B_i=\sum_{\ell=1}^{\infty}a^\ell
\prod_{k=i}^{i+\ell-1}I_k.
\tag{C8}
\]
Every \(B_i\) lies in \([0,a/(1-a)]\). The recursion
\[
B_i=aI_i(1+B_{i+1})
\tag{C9}
\]
uses an \(I_i\) independent of \(B_{i+1}\). Taking expectations and second moments gives
\[
\mathbb EB_i=\frac{t}{1-t},\qquad
\mathbb EB_i^2
=\frac{pa^2(1+2\mathbb EB_i)}{1-pa^2}
=\frac{2t^2}{(1-t)^2}.
\]
Hence
\[
\operatorname{Var}(B_i)=\frac{t^2}{(1-t)^2}.
\tag{C10}
\]
Iterating (C9) through \(h\) edges expresses \(B_i\) as a prefix-measurable term plus
\[
a^h\Big(\prod_{k=i}^{i+h-1}I_k\Big)B_{i+h}.
\]
The prefix variables are independent of \(B_{i+h}\). Their mean multiplier is \((pa)^h=t^h\), proving
\[
\operatorname{Cov}(B_i,B_{i+h})
=t^h\operatorname{Var}(B_i).
\tag{C11}
\]
The absolutely summable covariance now gives, by summing it explicitly,
\[
\begin{aligned}
\frac1N\operatorname{Var}\Big(\sum_{i=1}^NB_i\Big)
&=\operatorname{Var}(B_1)
\Big(1+2\sum_{h=1}^{N-1}(1-h/N)t^h\Big)\\
&\longrightarrow\frac{t^2(1+t)}{(1-t)^3}.
\end{aligned}
\tag{C12}
\]

The truncation from (C8) to the finite intervals in (C6) costs only a deterministically bounded random variable:
\[
0\le N+2\sum_{i=1}^NB_i-M_N
\le2\sum_{i=1}^N\sum_{\ell>N-i}a^\ell
\le\frac{2a}{(1-a)^2}.
\tag{C13}
\]
For fixed \(t<1\), (C12) makes the variance of the long sum \(O_t(N)\). Cauchy--Schwarz therefore bounds the difference between its variance after multiplication by two and \(\operatorname{Var}(M_N)\) by \(O_t(\sqrt N)+O_t(1)=o_t(N)\). A deterministic bound on the difference does not by itself justify a uniform \(O_t(1)\) variance error, and none is claimed.

Combining (C7), (C12) and (C13) proves
\[
N\operatorname{Var}(m_N)
\longrightarrow
\frac{4t^2(1+t)}{(1-t)^3\chi^2}
=\frac{4t^2}{1-t^2}.
\tag{C14}
\]

## Original fourth deficit

For completeness, the needed original cumulant asymptotic follows from the two-by-two transfer matrix, without using any numerical exponent or an infinite-volume scaling hypothesis. In a uniform field \(h\), use
\[
T(h)=
\begin{pmatrix}
e^{J+h}&e^{-J}\\
e^{-J}&e^{J-h}
\end{pmatrix},\qquad
v(h)=
\begin{pmatrix}e^{h/2}\\e^{-h/2}\end{pmatrix}.
\]
The free partition function is \(Z_N(h)=v(h)^{\!T}T(h)^{N-1}v(h)\). The leading eigenvalue is
\[
\lambda_+(h)=
e^J\cosh h+
\sqrt{e^{2J}\sinh^2h+e^{-2J}}.
\tag{C15}
\]
At fixed finite \(J\), its spectral gap and the nonzero leading boundary coefficient persist in a sufficiently small complex neighborhood of \(h=0\). The analytic spectral decomposition gives
\[
\log Z_N(h)=(N-1)\log\lambda_+(h)+O_t(1),
\tag{C16}
\]
where the error and its derivatives through order four are uniformly bounded in \(N\) on a smaller neighborhood. This follows directly by separating the two analytic eigenvalues: the ratio has modulus bounded below one, and the leading boundary coefficient is nonzero at zero.

Differentiating (C15) at zero gives
\[
(\log\lambda_+)''(0)=\chi,\qquad
(\log\lambda_+)^{(4)}(0)=\chi-3\chi^3.
\tag{C17}
\]
For example the first derivative is
\[
\frac{d}{dh}\log\lambda_+(h)
=\frac{\sinh h}{\sqrt{\sinh^2h+e^{-4J}}},
\]
whose linear and cubic Taylor coefficients immediately give (C17). Since the derivatives of \(\log Z_N(h)\) are the original spin cumulants,
\[
\kappa_4(X_N)=N(\chi-3\chi^3)+O_t(1).
\tag{C18}
\]
The source normalization (C7) then yields
\[
N\delta_N
\longrightarrow\frac{3\chi^2-1}{2\chi}
=\frac{1+4t+t^2}{1-t^2}.
\tag{C19}
\]

Finally, the physical color-interchange identity from the source theorem is exact at each finite \(N\):
\[
\operatorname{Var}(f_N)
=\delta_N+2\operatorname{Var}(m_N).
\tag{C20}
\]
Equations (C14) and (C19) prove all of (C1). The limiting ratio increases to \(7/3\) as \(t\uparrow1\); its difference from two has the sign of \(7t^2-4t-1\), giving (C3). For any proposed \(K<7/3\), choose a fixed \(t<1\) with limiting ratio above \(K\), then a finite sufficiently large \(N\). This is an actual finite Ising counterexample to that value of \(K\).

## Consequence and scope

At every fixed \(J>0\), the actual common even mode is of the same order \(N^{-1}\) as the original fourth deficit. Its leading contribution cannot be discarded in a sharp physical response comparison. Both nevertheless tend to zero, so this chain family supplies no lower bound on the critical cubic deficit.

The allowed graph is a free induced path, which embeds in the cubic lattice but omits all surrounding lattice edges. The \(7/3\) universal-constant obstruction varies the coupling and then the path length. It is not a counterexample restricted to the prescribed critical cubic coupling and full lattice. It also does not imply any failure of a comparison for a specially chosen three-dimensional macroscopic observation.

The earlier finite-graph sweeps motivated an exact calculation but are not proof inputs. The proof above uses only the original two-replica free-chain law, elementary independent-edge moments, the exact finite transfer matrix and the accepted physical identity (C20). A separate tree-path manuscript records a broader geometric representation; that manuscript was developed concurrently and is not needed for (C1).

## Review

The query-bridge contributor independently reconstructed (C8)--(C19) before the manuscript was written and identified the appropriate \(o(N)\), rather than an unsupported \(O(1)\), variance-error statement. This was a development check. The complete manuscript then passed a separate nonparticipant review by the energy-bridge contributor, recorded in [the full review](../../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/msg/physical-even-mode-review.md). That reviewer reconstructed the physical source, all moments, boundary estimate, transfer matrix and scope without using the development verdict. The query contributor's separate tree-path representation and the coordinator's chain calculation have a shared physical-source starting point; they are not two independent discoveries of the same theorem.
