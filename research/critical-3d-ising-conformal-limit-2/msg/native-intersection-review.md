# Native intersection: a fixed-channel loss and an occupation obstruction

Date: 2026-10-06. This is a bounded independent investigation for the native-geometry route. The unit entry and input specification were read in full. The two results below concern different probability laws and do not establish or refute the requested critical three-dimensional Ising limit.

The first result quantifies the gap between union connectivity and intersection of the two individual source components in an actual finite random-current model. The second proves that the expected overlap scaling suggested by a power-law two-point function does not, by itself, give a meeting lower bound, even for two independent simple source-to-source paths in the cubic lattice. The latter path laws are artificial and are not Ising current laws.

## Exact fixed-channel loss

Let \(L\ge1\), and take the U-shaped nearest-neighbor graph in the plane \(z=0\) with vertices on the three segments joining

\[
a=(0,0,0),\quad b=(0,L,0),\quad
c=(L,0,0),\quad d=(L,L,0)
\]

along \(ab\), \(ac\), and \(cd\). Each segment has \(L\) edges. Every edge has the same fixed coupling \(K>0\). This is a finite subgraph, with missing ambient lattice edges; it is not a free cubic box. All four marked vertices are mutually separated by distances of order \(L\).

Take independent currents \(n_1,n_2\) with source sets \(\{a,b\}\) and \(\{c,d\}\). Put

\[
s=\operatorname{sech}K,\qquad \rho=1-s,
\qquad q=1-s^2=\tanh^2K.
\tag{1}
\]

On a tree, the prescribed sources uniquely determine edge parity. Hence \(n_1\) is odd on \(ab\) and even elsewhere; \(n_2\) is odd on \(cd\) and even elsewhere. Given this parity, edge multiplicities are independent. A current conditioned to be even on an edge is zero with probability \(1/\cosh K=s\), since its even weight sum is \(\cosh K\).

Consequently each bridge edge of \(ac\) is open in the union with probability \(q\), independently. The exact physical connection probability is

\[
P\bigl(a\longleftrightarrow c\text{ in }n_1+n_2\bigr)=q^L.
\tag{2}
\]

Write \(C_1=C_{n_1}(a)\), \(C_2=C_{n_2}(c)\). Their portions on \(ac\) are respectively the open prefix from \(a\) and the open suffix from \(c\), with independent single-current edge probability \(\rho\). These prefixes meet if the first prefix opens the whole corridor, or if its first closed edge is \(j\) and the second suffix opens edges \(j,\ldots,L\). These disjoint cases have probabilities \(\rho^L\) and \(s\rho^L\), respectively. Thus

\[
\boxed{
P(C_1\cap C_2\ne\varnothing)
=\rho^L(1+Ls),\qquad
\frac{P(C_1\cap C_2\ne\varnothing)}
{P(a\leftrightarrow c\text{ in }n_1+n_2)}
=\frac{1+Ls}{(1+s)^L}\longrightarrow0.
}
\tag{3}
\]

This is an exponential loss at fixed homogeneous coupling, despite macroscopic separation of all four sources and bounded graph degree. It quantifies the alternating-component issue already identified in the inherited [non-Gaussian route](../../critical-3d-ising-conformal-limit/work/non-gaussian-route.md). A lower bound obtained from individual source-component intersection is sufficient for a physical lower bound, but the converse can lose exponentially in a fixed channel.

### Source-average guard

Equation (3) does **not** disprove a constant comparison after the same nonnegative source average used to define the physical fourth defect. In this example let \(t=\tanh K\). The \(ab\mid cd\) pairing has correlation product \(t^{2L}\), and multiplying by (2) gives \(t^{4L}\). Each crossing pairing \(ac\mid bd\) and \(ad\mid bc\) has correlation product \(t^{4L}\); its two deterministic odd source paths already intersect, so its native intersection probability is one. Each of the three unnormalized physical contributions is therefore \(t^{4L}\), while their native contributions sum to

\[
t^{4L}\left(2+\frac{1+Ls}{(1+s)^L}\right).
\tag{4}
\]

The three-channel native-to-physical ratio tends to \(2/3\), not zero. The same-source positive average also includes repeated marks and other endpoint tuples; (4) makes no sharpness claim for that full average.

The subsequent [native-pairing theorem](native-pairing.md), equation (8), resolves the source-averaged comparison: intersection of the two individual marked **odd** components retains at least \(2/3\) of the physical connection probability, and hence so does intersection of the individual full-current components. Its invertible path switch in each fixed total-current allocation fiber supplies the additional argument; the inherited [odd-union theorem](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/parity-core-source-comparison.md) alone did not identify direct component intersection. The U-shaped example is consistent with the new theorem and still exhibits the fixed-channel loss in (3). A positive critical intersection lower bound remains unproved.

## Large mean overlap with rare meeting

Fix \(1<p<3/2\), take \(L=2^m\), and put

\[
w=2^{\lfloor(2-p)m\rfloor},\qquad
D_L=\{1,\ldots,L\}^3,\qquad N=L^2/w.
\tag{5}
\]

For large \(m\), \(w\) is even and divides \(L\). Partition \(D_L\) into the \(N\) rectangular blocks

\[
B_{j,k}=\{1,\ldots,L\}\times
\{r_j,\ldots,s_j\}\times\{k\},
\quad r_j=(j-1)w+1,\quad s_j=jw,
\tag{6}
\]

where \(1\le j\le L/w\), \(1\le k\le L\). Each block has \(Lw=L^3/N\) vertices. A row-by-row nearest-neighbor snake through a block visits every vertex exactly once, starting at \((1,r_j,k)\) and ending at \((1,s_j,k)\), because \(w\) is even. Its reflection starts and ends at \(x=L\).

Use the four deterministic sources

\[
a=(-L,0,0),\quad b=(-L,L+1,L+1),\quad
c=(2L,0,L+1),\quad d=(2L,L+1,0).
\tag{7}
\]

All source distances are at least \(L\). For each selected block attach the left snake to \(a,b\) by the following exterior polygonal lattice paths; each arrow denotes the straight coordinate segment:

\[
\begin{aligned}
a&\to(0,0,0)\to(0,0,k)\to(0,r_j,k)\to(1,r_j,k),\\
b&\to(0,L+1,L+1)\to(0,L+1,k)
\to(0,s_j,k)\to(1,s_j,k).
\end{aligned}
\tag{8}
\]

The two feeders are disjoint because \(r_j<s_j\). Together with the snake they form a simple \(a\)-to-\(b\) path \(S_{j,k}\). Construct a simple \(c\)-to-\(d\) path \(T_{j,k}\) from the reflected snake using

\[
\begin{aligned}
c&\to(L+1,0,L+1)\to(L+1,0,k)
\to(L+1,r_j,k)\to(L,r_j,k),\\
d&\to(L+1,L+1,0)\to(L+1,L+1,k)
\to(L+1,s_j,k)\to(L,s_j,k).
\end{aligned}
\tag{9}
\]

All paths lie in \([-L,2L]\times[0,L+1]^2\). Outside \(D_L\), \(S\) stays in \(x\le0\) and \(T\) in \(x\ge L+1\). Therefore their only possible common vertices are in their selected blocks. Distinct blocks have disjoint vertex sets, including when they are adjacent.

Choose \(S\) and \(T\) independently by uniformly selecting their blocks. For every \(u\in D_L\),

\[
P(u\in S)=P(u\in T)=N^{-1}\asymp L^{-p}.
\tag{10}
\]

Writing \(X=|S\cap T|\), the complete intersection law is

\[
X=\frac{L^3}{N}\,1_{\{\text{the same block was chosen}\}}.
\]

In particular,

\[
\boxed{
P(X>0)=\frac1N\asymp L^{-p}\to0,\quad
EX=\frac{L^3}{N^2}\asymp L^{3-2p}\to\infty,\quad
EX^2=\frac{L^6}{N^3}.
}
\tag{11}
\]

The Cauchy–Schwarz lower bound is exactly sharp:

\[
\frac{(EX)^2}{EX^2}=\frac1N=P(X>0).
\tag{12}
\]

Thus independence, simple nearest-neighbor source paths, macroscopic source separation, a bounded macroscopic containing box, and the interior one-point occupation scale \(L^{-p}\) do not force a positive meeting probability. The divergent first moment is carried by rare intersections of size \(L^{3-p}\).

Two restrictions are essential. First, (10) holds inside \(D_L\), not throughout the exterior feeder region, where some occupations are deterministic. Second, these are artificial path laws. Each individual path can carry a current of value one with the prescribed two sources, but this support admissibility does not make the sampled law a Gibbs random-current law. The construction does not refute any estimate that uses additional Ising identities or quantitative spatial occupation correlations.

## The specific extra estimate

For two independent native source components in a set of diameter \(O(L)\), write

\[
q_i(u)=P(u\in C_i),\qquad
r_i(u,v)=P(u,v\in C_i).
\]

If a central set \(D_L\) has order \(L^3\) vertices and, uniformly there,

\[
q_i(u)\ge cL^{-p},\qquad
r_i(u,v)\le C L^{-p}(1+|u-v|)^{-p},
\qquad 1<p<3/2,
\tag{13}
\]

then independence and the shell sum give

\[
E|C_1\cap C_2\cap D_L|\ge c'L^{3-2p},\qquad
E|C_1\cap C_2\cap D_L|^2\le C'L^{6-4p}.
\tag{14}
\]

Hence meeting has a uniform positive lower bound. At \(p=3/2\), the same summation incurs a logarithm and does not give that conclusion. No assertion is made that (13) follows from a two-point Ising power law. In the artificial block law, two vertices a distance of order \(L\) apart in the same block have \(r_i(u,v)=N^{-1}\asymp L^{-p}\), exceeding the right side of (13) by order \(L^p\). This displays the precise missing control on overlap concentration.

## Review scope

The simple-path construction, source separation, feeder geometry, arbitrary-real-\(p\) choice and all moments in (10)–(12) received an independent full derivation by the delegated reviewer. The exact tree calculation and three-pairing guard are direct finite-current sums; the parent native-geometry agent separately identified and checked the source-average repair. No critical estimate, independent full-unit audit, formal certification, or literature-priority claim is made. No file outside this research unit was modified.
