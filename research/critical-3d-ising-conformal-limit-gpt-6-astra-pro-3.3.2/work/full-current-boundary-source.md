# Full-current conditioning creates an area of boundary sources

Research date: 2026-10-07 UTC. Independent unit 3.3.2, batch 17, current branch. All repository files were read only. This is an unconditional statement in the actual nearest-neighbor current model, including the critical free state. It tests the proposed multilevel use of the previously proved fixed-pair current mixing estimate.

## 1. Main statement

Let \(\mu_A^\Gamma\) be a finite free nearest-neighbor integer current on a graph \(\Gamma\) containing every vertex and every nearest-neighbor edge of \(\Lambda_{R+1}\subset\mathbb Z^3\), at a fixed homogeneous coupling \(\beta>0\), with a feasible even source set \(A\). The current probability is

\[
\mu_A^\Gamma(n)=\frac1{Z_A^\Gamma}
\mathbf1_{\{\partial n=A\}}\prod_{e\in E(\Gamma)}
\frac{\beta^{n_e}}{n_e!}.
\tag{CP1}
\]

Set \(E_{\rm in}=E(\Lambda_R)\), \(k=n|_{E_{\rm in}}\), and

\[
S_R(k)=A\triangle\partial k,\qquad
P_R(k)=\left|S_R(k)\cap\{v\in\Lambda_R:|v|_\infty=R\}\right|.
\tag{CP2}
\]

The number \(P_R\) counts source vertices in the *actual conditional exterior law*, after the complete internal integer counts have been revealed. It does not count independent original source colors or source occurrences in a Taylor ensemble.

Write

\[
t=\tanh\beta,\qquad
\epsilon_\beta=\frac{t^4}{1+t^4}>0,\qquad
m_R=R(2R+1).
\tag{CP3}
\]

**Theorem.** For every integer \(R\ge1\) and every feasible \(A\),

\[
\boxed{
\mu_A^\Gamma\left(P_R<\frac{\epsilon_\beta m_R}{2}\right)
\le \exp\left(-\frac{\epsilon_\beta m_R}{8}\right).
}
\tag{CP4}
\]

All constants are independent of the volume, the even source set and its cardinality. The same statement holds in each fixed-source critical free current law on \(\mathbb Z^3\), with \(\beta=\beta_c\). For a pair \(A=\{x,p\}\), with \(x\in\Lambda_{R-1}\) and \(p\notin\Lambda_{2R}\), these are new interface sources rather than either original endpoint. The statement is uniform over those endpoints.

Thus revealing all internal counts typically produces order \(R^2\) actual interface sources, with an exponentially small exceptional probability. The exterior conditional state is also a current on a graph with the internal edges removed. Consequently a fixed-pair, homogeneous full-lattice mixing theorem cannot simply be reapplied to that conditional state at every scale.

This conclusion does not exclude a more selective exploration that retains a small source set, a controlled many-source theorem, or a cancellation specific to the normalization observable. It quantifies the failure of the particular conditioning step that reveals the complete internal current.

## 2. The exact conditional current law

Decompose the edge weight in (CP1) over \(E_{\rm in}\) and \(E_{\rm out}=E(\Gamma)\setminus E_{\rm in}\). For any feasible internal count vector \(k\),

\[
\mu_A^\Gamma(n|_{E_{\rm in}}=k)
=\frac{w_{E_{\rm in}}(k)\,
Z_{A\triangle\partial k}^{E_{\rm out}}}{Z_A^\Gamma}.
\tag{CP5}
\]

Here the graph with edge set \(E_{\rm out}\) retains all vertices. A partition function is zero when its source constraint is infeasible. Conditioning only on a \(k\) with positive marginal probability therefore gives the exact probability law

\[
\boxed{
\mathcal L(n|_{E_{\rm out}}\mid n|_{E_{\rm in}}=k)
=\mu_{A\triangle\partial k}^{E_{\rm out}}.
}
\tag{CP6}
\]

Every integer count, including the counts on crossing edges, is retained. No square root, annealed source weight, path approximation or endpoint-only normalization appears. The denominator on the right is the actual \(Z_{A\triangle\partial k}^{E_{\rm out}}>0\).

At a strict interior vertex, all incident edges have been revealed, so \(\partial k=A\) there whenever (CP5) is positive. All remaining original exterior sources are unchanged. The additional sources therefore lie on the geometric interface. Formula (CP6) shows precisely why treating the future as another unconditioned \(\mu_{yp}\) law loses information.

## 3. Parity sectors retain all integer multiplicities

For the parity graph \(\eta_e=n_e\bmod2\), summing all even or odd nonnegative counts gives

\[
\sum_{\ell\ge0}\frac{\beta^{2\ell}}{(2\ell)!}=\cosh\beta,
\qquad
\sum_{\ell\ge0}\frac{\beta^{2\ell+1}}{(2\ell+1)!}=\sinh\beta.
\]

Therefore

\[
\boxed{
\mathcal L_{\mu_A^\Gamma}(\eta)
=\frac{\mathbf1_{\{\partial\eta=A\}}t^{|\eta|}}
{\sum_{\partial\zeta=A}t^{|\zeta|}}.
}
\tag{CP7}
\]

This is an exact marginal of the full count law. Conditional on \(\eta\), the edge counts are independent with the corresponding even or odd Poisson series divided by \(\cosh\beta\) or \(\sinh\beta\). The proof below only needs the parity of (CP2), so no observable is silently changed from a full count event: the number of conditional sources is intrinsically a parity statistic of the revealed full record.

## 4. Disjoint plaquette orbit

For \(j=0,\ldots,R-1\) and \(\ell=-R,\ldots,R\), put

\[
\begin{aligned}
a_{j,\ell}&=(R,-R+2j,\ell),&
b_{j,\ell}&=(R,-R+2j+1,\ell),\\
a'_{j,\ell}&=a_{j,\ell}+e_1,&
b'_{j,\ell}&=b_{j,\ell}+e_1.
\end{aligned}
\tag{CP8}
\]

Use the square cycle

\[
\mathcal P_{j,\ell}
=\{ab,bb',b'a',a'a\}.
\tag{CP9}
\]

There are exactly \(m_R=R(2R+1)\) such plaquettes. They are vertex-disjoint and therefore edge-disjoint. Their vertices lie in \(\Lambda_{R+1}\). On each square, only the edge \(ab\) belongs to \(E_{\rm in}\); the two normal edges cross the interface and \(a'b'\) lies outside.

Symmetric difference with any \(\mathcal P_{j,\ell}\) preserves the full parity source set \(A\). Because the selected cycles are edge-disjoint, their toggles generate a free action of \((\mathbb Z/2\mathbb Z)^{m_R}\) on every feasible parity sector. Partition all parity graphs into these finite orbits.

Fix an orbit and any reference \(\eta_0\) in it. Let \(q_i\in\{0,1,2,3,4\}\) be the number of reference odd edges in its \(i\)-th square. If \(s_i\in\{0,1\}\) denotes its toggle, the original parity weight factors as

\[
t^{|\eta|}
=t^{|\eta_0\setminus\bigcup_i\mathcal P_i|}
\prod_{i=1}^{m_R}
\begin{cases}
t^{q_i},&s_i=0,\\
t^{4-q_i},&s_i=1.
\end{cases}
\tag{CP10}
\]

Thus, conditional on the orbit, the \(s_i\) are independent. Every one of their two outcomes has probability at least

\[
\min_{0\le q\le4}
\frac{\min(t^q,t^{4-q})}{t^q+t^{4-q}}
=\frac{t^4}{1+t^4}
=\epsilon_\beta.
\tag{CP11}
\]

This independence is conditional on a quotient of the exact parity-sector law. It is not independence of plaquette events in the unconditional critical current, and no current FKG assertion is used.

## 5. Boundary-source count and the exponential estimate

Let \((\alpha_i,\beta_i)\in\{0,1\}^2\) be the source bits of \(A\triangle\partial(\eta_0|_{E_{\rm in}})\) at the two inside vertices \(a_i,b_i\). Toggling square \(i\) flips the one internal edge \(a_ib_i\), hence transforms the two source bits into

\[
(\alpha_i\oplus s_i,\ \beta_i\oplus s_i).
\tag{CP12}
\]

No other selected toggle changes either of these vertices. Define \(Z_i\) to be the indicator that at least one of those two bits is one.

If \(\alpha_i\ne\beta_i\), then \(Z_i=1\) for both outcomes. If \(\alpha_i=\beta_i\), exactly one toggle outcome gives two zero bits; the other gives two one bits. By (CP11), conditional on the orbit the \(Z_i\) are independent Bernoulli variables, some possibly constant one, and

\[
\Pr(Z_i=1\mid\text{orbit})\ge\epsilon_\beta.
\tag{CP13}
\]

All the involved boundary vertex pairs are disjoint, so

\[
P_R\ge\sum_{i=1}^{m_R}Z_i.
\tag{CP14}
\]

For completeness, an exponential Markov bound yields

\[
\begin{aligned}
\Pr\left(\sum_iZ_i<\frac{\epsilon_\beta m_R}{2}
\ \middle|\ \text{orbit}\right)
&\le
\exp(\epsilon_\beta m_R/2)
\prod_iE[e^{-Z_i}\mid\text{orbit}]\\
&\le
\exp\left[-\epsilon_\beta m_R
\left(\frac12-e^{-1}\right)\right]\\
&\le \exp(-\epsilon_\beta m_R/8).
\end{aligned}
\tag{CP15}
\]

The middle step uses \(1-u\le e^{-u}\), and the last uses \(1/2-e^{-1}>1/8\). Averaging over the orbit and applying (CP14) proves (CP4). All source partitions and all total-count weights have already been accounted for in (CP5)–(CP11).

## 6. Passage to the original critical law

For fixed \(R\) and fixed finite \(A\), the event in (CP4) depends only on the counts in \(E(\Lambda_R)\). The inequality holds in every sufficiently large actual free box, at the same \(\beta\), with the same constant. Finite count vectors take values in a countable discrete space; their local convergence gives convergence of all bounded functions of that vector. Thus the inequality passes directly to the specified critical free current at \(\beta_c\).

If a particular internal vector \(k\) has positive limiting probability, conditional probabilities of any fixed finite set of exterior counts converge by dividing the convergent joint cylinder probability by the convergent positive probability of \(k\). The finite conditional formula (CP6) thereby identifies the infinite conditional law as the corresponding free-exhaustion current with internal edges removed and source set \(A\triangle\partial k\), on its whole countable exterior sigma-algebra. No conditional law is formed at a zero-probability record.

For the original current IIC, if used, first send the far endpoint to infinity at fixed \(R\), using the previously established local IIC construction. The source-count event is still local and the estimate is endpoint-uniform, so (CP4) passes. Only after that may \(R\) grow. No statement about continuity of an infinite connectivity event is needed.

The proof does not use absence of percolation, regular variation, any conjectured critical exponent, reflected-current arm bounds or higher current moments. It applies at every finite positive homogeneous \(\beta\), so its actual critical specialization is automatic.

## 7. What this says about multilevel contraction

The batch16 theorem compares the original fixed number of independent full-lattice currents, each sourced color having at most one separated pair. Theorem (CP4), together with the exact conditional formula (CP6), shows that full internal conditioning typically exits that class by an area-sized source set.

In particular, for any fixed source-count cutoff \(K\), once \(\epsilon_{\beta_c}m_R/2>K\),

\[
\Pr\big(P_R\le K\big)\le e^{-\epsilon_{\beta_c}m_R/8}.
\tag{CP16}
\]

The low-source-count conditional state needed by a naive repeated use of the fixed-pair estimate is an exponentially rare event under this observation scheme. Constants depending on a fixed number of original colors cannot be silently used with this new source cardinality, and one multi-source current is not a product of independent pair-source colors.

A valid multilevel proof must therefore specify a different sufficient record, prove a conditional comparison in this actual many-source deleted-domain family, or show that the many interface ports can be integrated out with a controlled source-dependent density. Multiplying unconditional TV errors alone supplies none of those statements.

The companion higher-insertion note offers a separate route that avoids full cut conditioning: finite colored source insertion and a distinct-scale signed correction. Its remaining quantity is an explicit centered multi-target deletion measure. Neither this theorem nor that correction proves the convergent signed primitive needed for a fixed pure-power amplitude.

## 8. Source and calculation record

The proof of (CP5)–(CP15) is included in full and uses only the original finite current definition, parity summation and elementary finite conditional probability. The critical local-current and local-IIC constructions are retained from the unit's already inspected Panis source; the optional IIC extension is not a new construction.

This branch read the root AGENTS.md, the complete ENTRY.md and original problem, the current status through the batch16 section, the complete quantitative-current-mixing.md and quantitative-annular-deficit.md, and the full archived quadratic exterior proof. No repository file was modified. AGENTS2.md was not read.

No mathematical program, finite graph enumeration or numerical critical value was needed for this theorem. A separate exploratory gain search belongs to the companion higher-insertion investigation and is not evidence for (CP4).
