# B17 cactus development and precise stopping point

Unit: **Ising 3.3.6**. Author: **/root/b17_cactus**. Date: **2026-10-09 UTC**.

The assigned question was a uniform compensated comparison \(\mathcal D\le\alpha\mathcal H\), with \(\mathcal D=\mathcal E-D_0\), \(\mathcal H=K-D_0\), on arbitrary genuine nonnegative cycle sources. The accepted B16 witness forces a necessary coefficient above \(2.002\), while the old unicycle statement \(\mathcal E+D_0\le3K\) does not pay the different compensation \(\mathcal E+2D_0\le3K\). No old counterexample program, cactus scan, or author checker was rerun.

## Initial reading

The complete root AGENTS.md and own ENTRY.md, input/problem.md, and input/README.md were read. AGENTS2.md was not read. The complete B13 CQ, B14 CC, B15 CB, and B16 CF manuscripts and their complete designated reviews were read. One initial aggregate tool display was truncated; separate complete readings and the missing CF tail recovered the actual bodies. The source index records the exact current local strings, hashes, Git blob identities, full-read scopes, and intended uses. The parent supplied current remote ref `3f4424e14234e47fa5fc8c49252d5959a7e515cd` and B16 publication `9b07d1c10d95e4a0024e4e2dcdd3ea360a0b965c`; this branch did not perform a new remote tree intake or adopt any new peer body.

## Arbitrary-source attempt

The circle expression for \(3\mathcal H-\mathcal D\) has a nonnegative local long-circle part, but its finite-loop nonlocal term still requires the exact positive source cone. Bounding its pieces independently does not give a uniform constant. No source response was relaxed to an arbitrary positive function, and no proof of a sufficient arbitrary-source coefficient was obtained.

A new exact pinned-three-spin factorization was derived from the original cycle moments. With the pin and three ordered source occurrences separated by arc transmissions \(A,B,C,D\),
\[
 -\kappa_3^{i+}(\sigma_a,\sigma_b,\sigma_c)
 =\frac{2BC(AB+CD)(1-A^2)(1-D^2)}{(1+ABCD)^3}.
\]
This gives a nonnegative four-source representation of \(\mathcal H\) after the exact identity \(\mathcal H=-\tfrac12\sum_iw_i\kappa_3^{i+}(X,X,X)\). A coefficientwise comparison with \(\mathcal D\) nevertheless fails structurally: the two-position polynomial has zero \(\alpha^2\gamma^2\) coefficient in \(\mathcal H\), and a strictly positive one in \(\mathcal D\). Thus no finite coefficient can prove the desired inequality term by term in source monomials, even on an edge. Nonnegative source weights must be used across different monomials.

Another briefly considered auxiliary functional was
\[
 P(w)=\sum_{i,j}w_iw_jG_{ij}(1-G_{ij}^2)F_iF_j.
\]
The estimates \(\mathcal D\le2P\) and \(\mathcal H\ge P/4\) would have supplied a coefficient eight. They were exploratory ideas only: neither inequality was proved or used, and no program tested them. Attempts to deduce them from general GHS positivity did not supply a valid quantitative lower bound. This route was dropped before expanding its computational cost.

## Two-position extension

For the mixed response column \(z_i=G_{ia}G_{ib}\), the already proved CQ charge mechanism gives \(h=Qz\ge0\). Since \(z\le(c_{\cdot a}+c_{\cdot b})/2\), it initially gave the energy cap \(\mathcal V=z^TQz\le g\), where \(g=G_{ab}\). The exact two-source expansion then gives the sufficient residual coefficient \(1+2/(1+g)\le3\). This removes the B15 balance hypothesis at the price of a larger retained coefficient and was the first completed new result.

One fixed original-spin computation was designed at that stage. It used two heterogeneous unbalanced four-cycles sharing one vertex, with three positive original source weights and all other source weights zero. The complete original spin sum has 128 states, each block has 16 states, and the chosen observation window omits two of the three source sites. It checked the actual effective sources, every original response, the three articulation counterterms, residual additivity, overlap precision signs, and that intermediate coefficient. Its full source and result remain unchanged. The script did not check the later coefficient-two statement at that earlier execution time.

The root coordinator subsequently proposed the stronger two-position coefficient two and sent a candidate circle-envelope expression. The author had derived the same two-arc integrals independently before the message. The formulas agreed. The root's suggestion is a contribution to the direction choice, and the eventual result is not described as an unprompted independent discovery. The shared formula was treated as a candidate until reconstructed in the main proof.

A fixed symbolic expansion of the two-arc criterion produced no pure squared-length term and negative mixed-length coefficient \(-4pr(p-r)^2(1-pr)^2\). The first program invocation failed at importing absent SymPy before any symbolic operation. Running the unchanged script through `uv run --no-project --with sympy python` installed the dependency and completed the one expansion. No sign was inferred by making \(x=-\log p\) and \(y=-\log r\) independent variables. No parameter scan, numerical optimizer, or interval search was performed.

The decisive improvement came from retaining the charge at the source endpoints. The exact inverse identities give
\[
 h_a\ge g[Q_{aa}-\sqrt{Q_{aa}(Q_{aa}-1)}]\ge g/2,
 \qquad h_b\ge g/2.
\]
Since the arithmetic–geometric mean cap loses exactly \((1-g)^2/2\) at each endpoint,
\[
 \mathcal V
 =g-\frac12\sum_i h_i(G_{ia}-G_{ib})^2
 \le g^2+\frac12g(1-g^2).
\]
This is a finite matrix argument on the actual original overlap covariance. It proves the complete two-position coefficient two and the exact nonnegative remainder in CM16. It applies even when the original finite graph is not a cactus, if its full overlap precision satisfies the stated M-matrix assumption. The cactus assumption supplies that sign unconditionally through CQ.

The root received this endpoint proof after it was derived and independently checked its central energy and AM–GM steps. Root will not be counted as a nonparticipant reviewer. The parent will assign a complete nonauthor review of the frozen manuscript to a different branch.

A separate exact rational certificate then read the original saved spin data and checked the upgraded coefficient two, the endpoint margin reconstructed from the exact mixed energy, the exact block remainders, their sum, and the source-omitting window. It did not rerun enumeration or change the example. The distinction between the initially tested weaker theorem and the later stronger consequence is preserved in all execution records.

## Source and target boundary

The new sufficient cactus class requires at most two positive **actual effective** source positions in each cycle. It permits arbitrary observers, arbitrary unequal complementary arc transmissions, any finite number of cycles, and genuine positive articulation sources. A chain of long cycles with sources on its articulation vertices supplies a simple class with many original source sites. No artificial globally constant response or negative articulation source is imposed.

The B16 all-source finite cycle counterexample remains valid. The new result only forces every retained-margin counterexample to have at least three effective source positions on some cycle. No counterexample with exactly three positions is known from this work, and no uniform coefficient for arbitrary effective cycle sources is proved.

The full critical cubic graph, a current-conditioned source experiment, the nonlinear posterior, a positive critical fourth amplitude, the fixed exponent, full-mesh field convergence, and the OS/Möbius conclusion are outside this finite theorem. The original full problem remains the goal.

The literature routing consisted of two search calls about GHS/correlation inequalities and one two-URL open call. Lebowitz's 1974 OCR was inspected with missing mathematical displays; the Ellis–Monroe PDF URL returned an iframe. No additional quantitative theorem was adopted. No complete new primary-paper proof reading is claimed. The direct pin factorization and endpoint charge proof are fully written in the main.

## Review entrance

The canonical main is [batch17-cactus-endpoint-margin.md](../work/batch17-cactus-endpoint-margin.md), with CM1–CM26 and all unnumbered arguments. The [source index](../input/batch17-cactus-source-index.json) preserves the exact full local dependency bodies and source scopes. The [execution history](../input/batch17-cactus-execution-history.json) distinguishes three successful mathematical executions from the single pre-computation import failure. The [author freeze](../input/batch17-cactus-author-freeze.json) binds the final complete main and every companion.

Review should pay particular attention to the lower endpoint charge, the factor one half in the energy loss, the two-source quartic coefficients, strict and zero cases, the actual effective-source hypothesis in the cactus transfer, the source-omitting window, repeated-label pin moments, and the scope of the explicit two-arc sign corollary. The exact old source and observer boundaries must remain visible. The full arbitrary-source compensation question is still open.
