# Self-review: magnetic resolvent persistence

Ising 3.3.1. Baseline `874d79e46dae54191e2227a9a500a8901da04b24`. This is an analytic self-review, not an independent review.

## Model and signs

Both compared reference models are zero-field finite pair ferromagnets. Fields are introduced only to compare their real magnetic responses. A weakening can decrease interactions and nonnegative source coefficients; deletion is implemented by zero interactions and zero source on the deleted sites. The old variance and defect are never replaced by a randomly renormalized source. A nonzero finite source has D>0 by coefficientwise fourth-defect signs and its repeated-label contributions; the weakened source may vanish. All quotient uses occur with original V,D,T strictly positive.

The positive-field ordering is of magnetization, justified by ordinary GKS in the field t w>=0. Decreasing source coefficients both decreases those fields and decreases the nonnegative coefficients in the source mean. This is not a theorem that arbitrary high field derivatives inherit the order. In particular the result does not import the unresolved CJN fourth-cumulant coupling monotonicity. The previously considered first-zero ordering route is not an input. No ordering of Lee--Yang zeros between different models is asserted.

## Scalar proof

The paired product allows a nonnegative Gaussian factor B, and only uses sum r finite. Its mean derivative is exactly Vt-2t^3 sum r^2/(1+rt^2). The r^2-weighted Jensen mean is T/(20D), including the factor 20. The weaker model is bounded below by Vtilde t-Dtilde t^3/6. Combining these TWO bounds with magnetization ordering gives the correct lower sign for Dtilde. The scalar optimization has parameter z=3T(V-Vtilde)/(10D^2). Its zero and z>=1 cases are obtained as suprema, not by division by 1-sqrt(z). The explicit square identity verifies the interior optimizer.

The power-sum lower sixth bound uses sum r<=V/2, not equality if B is retained. The upper bound is an l3/l2 comparison and gives the fourth-root coefficient (3/(2delta))^(1/4). The square consequence is a one-sided bound on (D-Dtilde)_+; it says nothing comparable about (Dtilde-D)_+. Thus ell=o(sqrt(delta)) gives a liminf statement, not relative convergence or an upper cumulant monotonicity repair.

## Actual averaging and history

Q is exactly the full sourced-plus-vacuum current component at the original ordered G-weighted source law, with repeated marks kept. The only normalization needed for the new annealed theorem is E_Q(V-V_K)=D/(2V). Convexity of g=(1-sqrt(z))_+^2 gives a LOWER Jensen estimate; reversing it would be wrong. The rare-destruction probability uses the deterministic threshold and Markov on the positive variance loss. Its q parameter is the square root of the retained defect fraction; q=0 is allowed and q=1 is excluded.

The mean upper estimate retains the previous negative sixth term, but its leading small-delta constant is still four. No extended variance-loss horizon is claimed. The sequential bound applies Theorem 1 to every realized final or intermediate remainder relative to the ORIGINAL model. Only variance loss is pathwise monotone. The checker carries an explicit ever-hit flag for D_j<=q^2D, rather than assuming the same event can be read from the last defect alone. The resulting 4^m sqrt(delta) condition controls a different event on a smaller horizon.

The heavy independent source has V=k^2(k+1), D=2k^3(k+1), not the variance of a unit-weight source. Removing the distinguished site has probability and relative loss 1/(k+1), and remaining D/D_original=1/(k+1). This proves sharp order in a class allowing nonuniform sources, not at the prescribed smooth critical profile and not sharp constants.

## Critical source audit

The new critical deduction uses exactly the original free critical state and w_N=f(./N). The prior screen retains its source mass inside the hole, and its boundary is a set of vertices. Applying it to any partial deletion or internal bond/source weakening is justified by the fully removed region being a further nonnegative weakening. Pinning is used only to rederive the GHS source-star inequality; it is not substituted for the actual free modification.

From V>=c N^3 chi and W<=C N^3, the bound delta>=V/W^2 gives delta>=c chi/N^3. Division of the screened variance loss by sqrt(delta) yields two terms: volume/(N^(3/2)sqrt(chi)) and area sqrt(chi)/N^(3/2). They are bounded by r^3/N^(3/2) and r^2/sqrt(N) using 1<=chi<=CN^2. Thus r=o(N^(1/4)) suffices. This range is not claimed optimal. The result is uniform in the hole center and strengths after the finite modification is passed through free-box spin moments. There is no fixed-ratio outer-box convergence assertion, assumed exponent, random-domain uniqueness, or assertion that an actual whole current cluster is such a microscopic hole. A relative lower bound does not prove non-Gaussianity if delta_N vanishes.

## Higher identity and evidence boundary

The artificial state process resets source weights on survival. It is not a random deletion, even though each state separately is an independent-spin Lee--Yang model. Its purpose is solely to test a logical inference from the first loss and sixth balance. Those constraints and the squared-variance drift all hold, while a logarithmic horizon can lose order-one variance. The full replica identity is not claimed. Its failure at the next Taylor coefficient is computed exactly; the true eighth identity is independently checked on the actual current laws.

The new spin-moment implementation uses parity-source polynomials and is compared with the inherited direct spin enumeration. The inherited current oracle and replica model are explicitly credited and hash-checked before import. The current hole laws are not constructed from either the sixth or eighth identity. Finite paired-product calculations are labeled algebraic checks, not examples of Ising distributions. The full cube has only spin/parity checks. No expected inequality has been weakened. A container streaming-session request failed before the first script was created; execution then used a supported synchronous call. This is an execution-interface issue, not a failed mathematical assertion.

The proofs and source records require independent mathematical review beyond this self-audit. Only five new own-unit files are selected; other unit paths, old tests and instructions are unchanged. Full-checkout consistency and central generated views remain unrun after the normal Git DNS failure. Publication, actual repetitions and exact read-back are recorded separately, not presumed.
