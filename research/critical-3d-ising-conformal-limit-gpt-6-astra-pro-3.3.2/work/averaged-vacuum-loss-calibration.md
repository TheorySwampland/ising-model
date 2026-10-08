# Exact averaged variance-loss calibration on K5 and the cube

Research date: 2026-10-08. Unit Ising 3.3.2. Main author: branch_energy_audit; root proposed the original-current component recursion and bounded calibration direction. The author previously wrote SB and PA, so this is not their independent review. The [complete review](review-averaged-vacuum-loss-calibration.md) and [source index](../input/batch45-source-index.json) disclose all roles and reading scopes. Section 7 is a separately added exposition by root of the later one-coefficient question and branch_energy_audit's exact implementation; it was not part of the frozen BA author manuscript. The original thirteen displays and BA1--BA10 are unchanged. No earlier frozen no-computation record is modified. These are exact finite expansions, without simulation or an integer-count cutoff.

The specified twelve main cases, all with at least five positive source locations, have positive averaged B. No negative example was found within the stated bounded calculation. This supplies no general positivity or excessivity theorem and no critical cubic-lattice estimate.

## 1. Original-law definitions

Let H=(V,E) be a finite free zero-field Ising graph with finite nonnegative couplings J_e. Let f_v>=0 be fixed on V, and restrict exactly these coefficients whenever vertices are deleted. Write
\[
 Z_0(S)=\sum_{\partial n=\varnothing,\ n\text{ on }H[S]}
            \prod_{e\in E(H[S])}\frac{J_e^{n_e}}{n_e!},
 \qquad Z_0(\varnothing)=1.
 \tag{BA1}
\]
For each S subset V, use two independent original sourceless currents on H[S]. The complete positive-union component C_z retains the root z even when isolated. Define
\[
 \begin{split}
 V_f(S)&=\sum_{a,b\in S}f_af_bG_S(a,b),\\
 \Gamma_z(S)&=E^{00}_{H[S]}
       \left[\bigl(V_f(S)-V_f(S\setminus C_z)\bigr)^2\right],
       \quad z\in S,\\
 \Psi_f(S)&=\sum_{z\in S}f_z\Gamma_z(S),\\
 B_f(S)&=\sum_{w\in S}f_w
       \left(\Psi_f(S)-E^{00}_{H[S]}\Psi_f(S\setminus C_w)\right).
 \end{split}
 \tag{BA2}
\]
Gamma is an expectation of a square, not a square of an expectation. The term Psi_f(S\C_w) is a deterministic function of the free induced graph, whose Gamma definitions use fresh currents in that graph. It is not a resampling in H[S]. BA2 is exactly the fully averaged B_f of SB7 after contracting the two ordered root sums.

Empty-domain V, Gamma, Psi and B are zero. No conditional FKG property or domain monotonicity of Gamma is assumed.

## 2. Exact high-temperature data

Put t_e=tanh J_e, and for an even boundary A subset S let
\[
 P_A(S)=\sum_{\substack{\omega\subset E(H[S])\\\partial\omega=A}}
               \prod_{e\in\omega}t_e .
\]
The finite high-temperature expansion gives
\[
 Z_0(S)^2=
 \prod_{e\in E(H[S])}(1-t_e^2)^{-1}P_\varnothing(S)^2,
 \qquad
 G_S(a,b)=\frac{P_{\{a\}\triangle\{b\}}(S)}
                    {P_\varnothing(S)}.
 \tag{BA3}
\]
These expressions sum all nonnegative integer counts through the hyperbolic factors. The finite subgraph expansion is not an approximation to the current law.

The driver uses a common tangent t=r/s on each edge of the selected graph. If m(S) is its number of edges, define the integer
\[
 I_A(S)=
 \sum_{\substack{\omega\subset E(H[S])\\\partial\omega=A}}
 r^{|\omega|}s^{m(S)-|\omega|}.
\]
Then the exactly rational data used in the computation are
\[
 Z_0(S)^2=\frac{I_\varnothing(S)^2}{(s^2-r^2)^{m(S)}},
 \qquad G_S(a,b)=\frac{I_{\{a\}\triangle\{b\}}(S)}
                          {I_\varnothing(S)}.
 \tag{BA4}
\]
In particular G_S(a,a)=1.

An independent finite spin-polynomial expansion checks these integers:
\[
 2^{|S|}I_A(S)=
 \sum_{\sigma\in\{-1,1\}^S}
       \sigma_A\prod_{ab\in E(H[S])}(s+r\sigma_a\sigma_b).
 \tag{BA5}
\]
Expanding the product and summing spins proves BA5 directly. The code checks it for the empty boundary and every pair boundary in every induced domain that occurs.

## 3. Connected activity and the full component distribution

For nonempty U subset V, let c(U) be the total weight of ordered sourceless current pairs on H[U] whose positive union is connected on all of U. A singleton has c({z})=1. Define c(empty)=0 only as a computational convention.

Fix any z in nonempty S. Partition every ordered pair on H[S] by its complete component U containing z. All edges crossing U have count zero in both currents, hence weight one. The currents on S\U are two unrestricted sourceless currents. Therefore
\[
 Z_0(S)^2
 =\sum_{\substack{U\subseteq S\\z\in U}}
       c(U)Z_0(S\setminus U)^2.
 \tag{BA6}
\]
It follows recursively that
\[
 c(S)=Z_0(S)^2-
       \sum_{\substack{U\subsetneq S\\z\in U}}
                c(U)Z_0(S\setminus U)^2.
 \tag{BA7}
\]
Induction in |S| proves that this recurrence equals the nonnegative connected activity just defined; it is not a guessed probability density. If the induced graph is disconnected, c(S)=0. The recurrence may choose one root in S, but the resulting c(S) does not depend on that choice.

For every z in U subset S the original probability is
\[
 p_S(U):=P_{H[S]}^{00}(C_z=U)
       =\frac{c(U)Z_0(S\setminus U)^2}{Z_0(S)^2}.
 \tag{BA8}
\]
It has the same value for all choices of root z inside U. Without choosing a root, p_S(U) is the probability that U is one of the complete components. Its sum over all nonempty U counts the expected number of components and need not equal one. Its sum over U containing a fixed z is exactly one, as required by BA6.

Formula BA8 includes disconnected complements, isolated vertices and the zero-current record. The complement uses the original induced free law. Nothing in this argument invokes an increasing-event comparison, parity association or conditional FKG.

For each S the driver validates BA6 separately for every possible root. It also checks, independently against BA4, that
\[
 \sum_{\substack{U\subseteq S\\a,b\in U}}p_S(U)=G_S(a,b)^2.
 \tag{BA9}
\]
This is the original double-vacuum pair-connection identity; it tests the distribution beyond its normalization.

## 4. Exact contraction formulas for Gamma, Psi and B

Write f(U)=sum_{z in U}f_z. Substitution of BA8 into BA2 gives
\[
 \begin{split}
 \Gamma_z(S)
 &=\sum_{\substack{U\subseteq S\\z\in U}}
        p_S(U)\bigl(V_f(S)-V_f(S\setminus U)\bigr)^2,\\
 \Psi_f(S)
 &=\sum_{\varnothing\ne U\subseteq S}
        f(U)p_S(U)\bigl(V_f(S)-V_f(S\setminus U)\bigr)^2,\\
 B_f(S)
 &=f(S)\Psi_f(S)
   -\sum_{\varnothing\ne U\subseteq S}
          f(U)p_S(U)\Psi_f(S\setminus U).
 \end{split}
 \tag{BA10}
\]
These are finite rational formulas for rational t and f. The source-weight contraction f(U) is justified by summing exactly the roots lying in U. The code separately computes the rooted sum for Psi and the ordered-root definition of B and requires equality to BA10.

Because the law p_S(U) is independent of f, V is quadratic, Gamma quartic, Psi quintic, and B homogeneous of degree six in f. This observation by itself says nothing about signs of coefficients or values.

For calibration, let
\[
 S_f(S)=\sum_{w\in S}f_w^2\Gamma_w(S).
\]
The code verifies the deterministic-root bound Gamma_w(S)>=f_w^4 and consequently S_f(S)>=sum_{w in S}f_w^6. For each nonzero restricted source with support at most three it checks B_f(S)>=S_f(S); for support exactly four it checks B_f(S)>=(5/8)S_f(S). These are direct exact checks against the previously proved TS/FS statements, not new proofs of those general statements.

## 5. Prescribed bounded fixtures and results

The six graph/coupling models are exactly:

- K5 with vertices 0,1,2,3,4 and every unordered edge.
- The eight-vertex cube with vertices 0,...,7 and edges {a,a xor b} for b in {1,2,4}, listed once with a<a xor b.
- For each graph, the three homogeneous tangents t=1/5,1/2,4/5.

Each has two main positive sources: f_i=1 at every vertex, and f_i=i+1 in the displayed labeling. This gives twelve main cases with five or eight positive source locations. A single additional control profile per model is f=(1,2,3,4,0,...,0), giving six four-source controls on the original full graph. All sources are restricted without rescaling in induced domains.

The following entries are the exact integer floors of B_f(H)/S_f(H), obtained from the full rational output. They are only a compact way to display these positive values.

| Graph | t | Uniform positive source | Increasing positive source |
|---|---:|---:|---:|
| K5 | 1/5 | 3 | 2 |
| K5 | 1/2 | 4 | 4 |
| K5 | 4/5 | 4 | 4 |
| Cube8 | 1/5 | 3 | 2 |
| Cube8 | 1/2 | 7 | 5 |
| Cube8 | 4/5 | 7 | 6 |

For example, on K5 at t=1/5 the uniform-source B is exactly
49979615020039/63813616783, and the increasing-source B is
423874469145630311/574322551047. The full output records exact V, Psi, B, S, B/S and every full-graph Gamma for all eighteen profiles. It also records the minimum induced-domain B/S and all negative certificates, if any. Every negative-certificate list is empty in this run.

The full finite accounting is:

- 6 graph/coupling models, 18 profiles, and 2,592 induced-domain/profile evaluations, including empty domains.
- 864 exact high-temperature/spin normalizer identities.
- 5,616 exact high-temperature/spin pair identities.
- 3,312 root-component normalizations, checking every root of every induced domain.
- 5,616 exact current-pair equals G-squared identities.
- 1,962 nonzero restricted-source evaluations with support at most four, all satisfying the indicated known lower bound.
- No negative connected activity and no negative B among the evaluated induced-domain/profile combinations.

The induced domains are the subproblems required by BA7 and BA10. These counts include shared or repeated geometric subproblems and are not counts of distinct isomorphism classes. No graph, coupling or source search beyond the stated fixtures and six controls was performed.

The experiment has not found a negative averaged B. It also has not excluded a negative example on a different finite graph, at a different coupling or source. In particular, positivity of these values cannot justify B>=0 for every finite ferromagnetic graph or a critical cubic-lattice bound. No pointwise partition-integrand sign is inferred.

## 6. Exact artifacts and reading scope

The [BA driver](../checks/averaged-vacuum-loss-calibration.js) is a plain JavaScript function-body string using BigInt reduced rationals. Run (new Function(driverText))(), and serialize the returned object using JSON.stringify(result,null,2) followed by one LF; the [complete exact output](../checks/averaged-vacuum-loss-calibration.json) is preserved separately. The driver has no filesystem, process, network, random-number or external numerical dependency.

- Actual preserved BA driver: 7,288 UTF-8 bytes / 100 LF; SHA-256 6b3d1553dd22f11a32e88009d4c90bbaadfa9cb82314785521d42cdb34ca4fc1; Git blob 635ce5bb8c306603a85f983b0f823e3f77dc18e1.
- Actual preserved BA complete output: 26,553 bytes / 1,018 LF; SHA-256 55f12232d2cf71b4291c6cedfc1bc09655fe8f9963948d032582354ef4dbf20f; Git blob d3f07c386849a182b3f7848ebf84ab3c7edf51bb.

At the historical author freeze these were in-memory artifacts. The complete raw manuscript (actual blob944eace1dca7f4d15274dbaafe7ef9b1dfd89269, 11,981 bytes /193 LF, SHA-256 d92b6bf7c3c05d927b1f95038940153c9bc58aea652c0f63f494437bbf22ce96), BA driver/output and later BC driver/output were subsequently preserved as immutable objects and wholly read back at 06:13:09 UTC. Loose-object preservation is distinct from later path publication. The raw BA execution took 636 milliseconds; timing is incidental and not a mathematical check.

The following complete primary repository texts were freshly fetched and read:

- SB, "Clock monotonicity and the remaining variance-loss budget": actual blob 858e202d49151814556553d45359d31920710184, 19,282 bytes / 258 LF, SHA-256 a5c07848a409b68c72ddd7ee82c1ba417df84c640c688fe0e987f818b2d65a09. Its SB7 definition, ordered contractions and unresolved averaged-B scope are used here. I am its author, not its independent reviewer.
- FS, "Four-source extension of averaged vacuum-loss positivity": actual blob 29edcb721dd56c7cc49b24813e23b0ddffeda91b, 7,763 bytes / 106 LF, SHA-256 c55904c3001f62c43d2d084a5c2b56a57cfedde247a7fd178bc0a29fddaeeb4a. Its exact support-at-most-four lower bound and its stated stronger TS bound for at most three support locations specify the calibration. The TS main manuscript was not freshly reopened in this task; no new complete TS audit is claimed.

The recursive current law is reconstructed in full above. The earlier PA calculation used the same general connected-activity approach, but its old driver and fixtures were not silently reused as evidence of this new run. No reviewer status substitutes for the present finite proof or exact identities. The original non-Gaussian conformal-limit problem remains open.

## 7. Separately frozen one-coefficient calculation

This section was added after the complete BA author freeze. Root proposed the single repeated-slot test and writes this explanation; branch_energy_audit implemented and froze its exact driver and output. The complete reviewer separately reconstructed the degree argument and exact output. This is one fixed coefficient, not a search through coefficients, graphs or parameters.

Keep only the already listed K5 model with homogeneous tangent t=1/5, vertices 0,1,2,3,4. Write B(f)=B_f(V) with the original-law definition BA2. As BA10 shows, all component probabilities and correlations are independent of f. Thus B is a homogeneous polynomial of total degree six. Let e_i be the unit source at vertex i, let (\Delta_i P)(f)=P(f+e_i)-P(f), and use two physical slots at vertex 0 and one at each other vertex. The exact finite difference is
\[
 \begin{split}
 {\cal D}
 &=\Delta_0^2\Delta_1\Delta_2\Delta_3\Delta_4 B(0)\\
 &=\sum_{k=0}^2\binom2k
   \sum_{U\subseteq\{1,2,3,4\}}(-1)^{6-k-|U|}
        B\!\left(k e_0+\sum_{i\in U}e_i\right)\\
 &=2!\,[f_0^2f_1f_2f_3f_4]\,B(f).
 \end{split}
 \tag{BC1}
\]
To justify the last equality, a surviving monomial must have exponent at least two in f_0 and at least one in each other variable. Total degree six forces these five exponents to be exactly (2,1,1,1,1). The second forward difference of f_0^2 at zero is two, and each first difference of f_i at zero is one. Every other degree-six monomial is annihilated. No derivative approximation or limiting step is involved.

The six labelled binary selections number 2^6=64. Combining the two identical vertex-0 slots gives binomial multiplicities (1,2,1), leaving exactly 3 times 16=48 distinct nonnegative source vectors in BC1. One is the zero vector, whose B value is zero by homogeneity; the other 47 are evaluated by the unchanged BA component/induced-domain calculation. All required induced domains and current-law checks are retained. No new coupling or graph is introduced.

The [separate BC driver](../checks/remainder-sixth-coefficient.js) and [complete BC output](../checks/remainder-sixth-coefficient.json) give the exact rational values
\[
 {\cal D}=\frac{466939335920}{27348692907},
 \qquad
 [f_0^2f_1f_2f_3f_4]B
   =\frac{233469667960}{27348692907}>0.
 \tag{BC2}
\]
The output includes all 48 weighted terms, so the sum and factor two can be checked without redoing the original current summations. The complete review replays this existing driver exactly once and matches the entire frozen output; no enlarged test family is part of that review.

The BC driver is actual blob ed348520e88b524877859198c817cd6e9835457e, 7,549 bytes /103 LF, SHA-256 5e55ef4874314fec85ee7a195b4a541445019ce07320936ba87fb45703e1ab42. Its complete output is actual blob d4a0817a20bd45d51568c23893340840b8dc05a5, 11,412 bytes /698 LF, SHA-256 3abebf3df56d0827dc8e3ba4cb629a3a448cb6440012c946cea20b12f577ade5. These are later separate objects, not silently inserted into the earlier BA driver or raw author record.

A positive value for this one coefficient proves neither coefficientwise nonnegativity nor B(f)>=0 for arbitrary nonnegative f. Conversely, a negative polynomial coefficient alone would not prove a negative value on the nonnegative cone. The current calculation found neither a negative coefficient in its one prescribed test nor a negative averaged B in its prescribed source fixtures. It supplies no uniform critical remainder bound. The original non-Gaussian conformal-limit problem remains open.
