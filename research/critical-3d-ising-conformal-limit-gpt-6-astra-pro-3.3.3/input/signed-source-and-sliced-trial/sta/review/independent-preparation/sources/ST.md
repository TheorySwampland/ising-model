# Coordinate-preserving transport to an actual active vertex, and a ray-based covariance cost

Ising 3.3.1, 2026-10-09. One bounded scratch author attempt by fixed_window, requested by root after the completed-label terminal trial OT. The original OT and all earlier frozen proofs are unchanged. This is a new deterministic endpoint map within the same legal odd-trial construction, not a new current experiment. It is not independently reviewed.

**Outcome.** Actual NS trace geometry does give a usable pointwise upper bound for the trial cost: a queried endpoint can be sent to an active vertex in its own coordinate slice whose entire outward ray is unqueried. The actual residual target response at that vertex is therefore bounded below by an explicit Gaussian sum on that ray; the covariance between two selected vertices is bounded above by the original axial covariance at their coordinate separation. The resulting original-law mean keeps the correct conditional labels and the factor 1/j. This upper bound is not proved uniformly bounded. Its own diagonal shows the precise loss of using only the guaranteed ray response, so the attempt does not establish positive active capture.

## 1. Same original completion and conditional labels

Use the original one-pair terminal NS law mu(d beta), independent Gaussian target pair pi_R(dx dy), original full source w_R, V=V_R, Theta=Theta_R and t=tanh(beta_c). The actual terminal graph and active pool are

\[
 H_\beta=G\setminus F_\beta,\qquad
 D_\beta=\{z:\deg_{H_\beta}(z)>0\}\cap[A_\beta\cup V(F_\beta)].
 \tag{ST1}
\]

They are canonical SP12/OC1, with the original surviving couplings and every original source coefficient retained. Let E be the same predictable restriction of FD mismatch records and A its initial restriction. On a complete original record, put

\[
 h_\beta(x,y,k)=
 \mathbf1_{\{k<\nu\}}\mathbf1_{E_k}(L_k-L_{k+1}),\qquad
 j_\beta=\sum_{x,y}\pi_R(x,y)\sum_k h_\beta(x,y,k),
 \quad M=\int j_\beta\,d\mu.
 \tag{ST2}
\]

OC9–13 give h>=0, sum_k h<=1_A xi and M=D_A(E)<=3. The difference L_k-L_(k+1) uses the actual original answer, followed by the actual original completion. It is never replaced by L_k v_k inside the terminal trial. The finite measure on the labels is the existing completed measure F; its beta marginal is exactly j_beta mu.

At every fixed record, j_beta is finite: since g_0(abxy)<=1 and G_0(a,b)>0,

\[
 j_\beta\le\sum_{x,y}\pi_R(x,y)\xi(a,b,x,y)
          \le W_R^2/[V_R G_0(a,b)]<\infty.
\]

This is a recordwise finiteness fact, not a uniform bound. Set the proposed trial and score to zero when j_beta=0; every later integrand j_beta/C_beta, j_beta C_beta or j_beta U_beta is also defined to be zero there. The maps and conditional probabilities below are needed only on {j_beta>0}. If j_beta>0 then a!=b and the queried set F_beta is nonempty, because a repeated generating pair causes immediate ordinary completion.

## 2. A coordinate-preserving active endpoint map on the actual trace

Choose i=i(beta) to maximize |a_i-b_i|, with coordinate-order ties, and choose one fixed coordinate j different from i, for example its cyclic successor. These are choices of the terminal trial; they do not change the original NS order. Let

\[
 I_\beta=\{n\in\mathbb Z:\exists z\in V(F_\beta),\ z_i=n\}.
\]

For every n in I_beta choose z_beta(n) in the finite slice V(F_beta) intersect {z_i=n} with maximal j coordinate, breaking remaining ties by the fixed vertex order. If z_beta(n)+e_j were in V(F_beta), maximality would fail. Thus the edge from z_beta(n) to z_beta(n)+e_j is not queried. More strongly, every vertex z_beta(n)+h e_j with integer h>=1 lies outside V(F_beta), since its i coordinate is n and its j coordinate is larger than the slice maximum. Therefore

\[
 \boxed{z_\beta(n)\in D_\beta,\qquad
 \{z_\beta(n)+h e_j,z_\beta(n)+(h+1)e_j\}\notin F_\beta
 \quad(h\ge0).}
 \tag{ST3}
\]

This uses the actual finite queried-edge set. It neither supposes a favorable random remainder nor moves a probe to a vertex outside the allowed pool. Different selected vertices satisfy

\[
 |z_\beta(n)-z_\beta(l)|_\infty\ge |n-l|.
 \tag{ST4}
\]

The available coordinate slices have a definite geometric span. At ordinary completion the first-color odd queried edge set has boundary \(\{a\}\triangle\{b\}\). Its component containing a also contains b, by the even-source parity of each finite graph component. An odd queried path from a to b consequently passes every intermediate i coordinate. Hence

\[
 |I_\beta|\ge |a_i-b_i|+1.
 \tag{ST5}
\]

On the original compact macro sector of ID this is at least rR+1. ST5 counts available slices; it says nothing about the mass of completed mismatch labels in each slice.

Let u_k be the actual charged vertex from which query k was made. It belongs to V(F_beta). Send that label to z_beta((u_k)_i), and define its exact conditional slice distribution by

\[
 \boxed{p_\beta(n)=\frac1{j_\beta}
       \sum_{x,y}\pi_R(x,y)\sum_k h_\beta(x,y,k)
               \mathbf1_{\{(u_k)_i=n\}}.}
 \tag{ST6}
\]

For j_beta>0 this is a probability measure of finite support in I_beta. In contrast to OT's nearest-active-vertex map, the present map preserves the chosen coordinate of each actual query root. No uniform distribution over the available slices is substituted for ST6.

## 3. The legal normalized block and its exact cost

Write

\[
 m_\beta(n)=m_{H_\beta}(z_\beta(n))
           =\sum_v w_R(v)G_{H_\beta}(v,z_\beta(n))>0.
\]

Define the finite nonnegative coefficient vector supported on the actual D_beta by

\[
 a_\beta(z_\beta(n))=\frac{\sqrt V\,p_\beta(n)}{m_\beta(n)},
 \qquad a_\beta(z)=0\ \text{elsewhere}.
 \tag{ST7}
\]

The selected vertices are distinct, so this gives one coefficient at each vertex. The residual-spin block M_a is odd. Its coefficients use only external complete-record and conditional-label information, never an even source ratio interpreted as a residual spin observation. Exactly as in OT, direct calculation gives

\[
 C_{H_\beta}(w_R,a_\beta)=\sqrt V,\qquad
 C_\beta=V_{H_\beta}(a_\beta)
   =V\sum_{n,l}p_\beta(n)p_\beta(l)
       \frac{G_{H_\beta}(z_\beta(n),z_\beta(l))}
            {m_\beta(n)m_\beta(l)},
 \quad Y_\beta=C_\beta^{-1}\le q_\beta.
 \tag{ST8}
\]

The exact original-law quantities remain

\[
 b_R=\int j_\beta/C_\beta\,d\mu,\qquad
 \overline C_R=\int j_\beta C_\beta\,d\mu\in[0,\infty],
 \qquad b_R\ge M^2/\overline C_R
 \tag{ST9}
\]

when M>0, with the zero convention for an infinite denominator. The formula is not the average of individual endpoint reciprocal costs.

## 4. A genuine cost upper bound from the undeleted outward ray

ST3 gives a surviving nearest-neighbor path of length h from z_beta(n) to z_beta(n)+h e_j. GKS and the single surviving bond lower bound imply

\[
 G_{H_\beta}(z_\beta(n),z_\beta(n)+h e_j)\ge t^h.
\]

Every Gaussian coefficient is retained, so the actual response obeys

\[
 \boxed{m_\beta(n)\ge s_\beta(n):=
       \sum_{h=0}^\infty t^h w_R(z_\beta(n)+h e_j)>0.}
 \tag{ST10}
\]

This is a bound on the actual remaining graph, established by an explicitly surviving path. In particular it has the correct direction for an upper estimate on the normalized cost.

Let g(d)=G_0(d e_1), d>=0, be the original critical axial two-point function. The original full-lattice MMS and axial monotonicity recorded in IM3 give G_0(z-z')<=g(|z-z'|_infty), with g nonincreasing. Ferromagnetic deletion comparison and ST4 therefore give

\[
 G_{H_\beta}(z_\beta(n),z_\beta(l))
 \le G_0(z_\beta(n)-z_\beta(l))
 \le g(|n-l|).
 \tag{ST11}
\]

No original-lattice lower covariance is applied to H_beta. Combining ST8, ST10 and ST11 yields the valid recordwise upper bound

\[
 \boxed{C_\beta\le U_\beta:=
 V\sum_{n,l}p_\beta(n)p_\beta(l)
      \frac{g(|n-l|)}{s_\beta(n)s_\beta(l)}<\infty.}
 \tag{ST12}
\]

The right side uses the actual queried trace and its conditional labels, the original Gaussian and the original axial covariance. It contains no unproved remaining-graph envelope.

Let U_R=integral j_beta U_beta dmu, as a nonnegative extended integral. Substituting ST6 gives its exact same-record two-label expression:

\[
 \boxed{\begin{split}
 U_R={}&V\int_{\{j_\beta>0\}}\frac{d\mu(\beta)}{j_\beta}
       \sum_{x,y,x',y'}\pi_R(x,y)\pi_R(x',y')\\
 &\times\sum_{k,l}h_\beta(x,y,k)h_\beta(x',y',l)
 \frac{g(|(u_k)_i-(u_l)_i|)}
 {s_\beta((u_k)_i)s_\beta((u_l)_i)}.
 \end{split}}
 \tag{ST13}
\]

Both labels are conditionally independent draws given the same original beta. The factor 1/j_beta is retained. The exact inequalities are

\[
 \boxed{\overline C_R\le U_R,\qquad b_R\ge M^2/U_R.}
 \tag{ST14}
\]

Thus a scale-uniform finite bound on ST13 would be sufficient for this specific trial. No such bound is inferred from merely replacing the graph kernels by ST10–11.

## 5. Why the guaranteed geometry has not paid this mean

The guaranteed outward ray supplies only a bounded response certificate:

\[
 0<s_\beta(n)\le\sum_{h\ge0}t^h=(1-t)^{-1}.
 \tag{ST15}
\]

This upper bound on the certificate is not an upper bound on the actual m_beta(n). Since g(0)=1, the diagonal of the proposed dominating cost satisfies

\[
 \boxed{U_\beta\ge (1-t)^2 V\sum_n p_\beta(n)^2,\qquad
 U_R\ge (1-t)^2 V
       \int j_\beta\sum_n p_\beta(n)^2\,d\mu.}
 \tag{ST16}
\]

Consequently a uniform upper bound on U_R with positive M would require the exact conditional collision integral integral j sum p^2 to be O(1/V). Written without the conditional shorthand, that integral is

\[
 \int_{\{j_\beta>0\}}\frac{d\mu(\beta)}{j_\beta}
 \sum_n\left[
  \sum_{x,y}\pi_R(x,y)\sum_k h_\beta(x,y,k)
             \mathbf1_{\{(u_k)_i=n\}}
 \right]^2.
 \tag{ST17}
\]

It is not bounded by counting the number of available coordinate slices from below. ST5 does not imply that ST6 is spread across those slices. The existing mass domination sum h<=xi yields the immediate bound integral j sum p^2<=M, but does not furnish its required 1/V factor. No independence across completed records can remove the 1/j in ST17.

There is also a precise loss in the response bound. The original Gaussian row inequality IM4 gives m_(H_beta)(z)<=m_G(z)<=Theta_R for every actual deleted graph. Therefore the diagonal of the **actual** cost only forces

\[
 C_\beta\ge (V/\Theta_R^2)\sum_n p_\beta(n)^2.
 \tag{ST18}
\]

The guaranteed-ray dominating cost ST16 asks for a collision estimate stronger by a factor of order Theta_R^2. On the stipulated IM-H family the onsite value G_0(0)=1 in IM-H already implies Theta_R>=A^{-1}R^{3/2}; hence this factor diverges. No claim is made that the true m_beta(n) equals the ray certificate: that would reverse the point of the comparison.

For a recordwise illustration of the bound's exact limitation, one can restrict to the **actual event** |I_beta|<=K R, with K fixed. No occurrence probability is asserted for this event. On every original record in that event, the probability normalization alone gives sum p_beta^2>=1/(K R), and hence

\[
 U_\beta\ge (1-t)^2V/(K R).
 \tag{ST19}
\]

IM4 and Theta_R>=1 make this lower bound tend to infinity with R. This is a lower bound on the particular upper envelope U_beta, not on the actual cost C_beta. It shows why a macroscopically long trace together with the guaranteed single-ray response does not close the desired estimate by this calculation. It is not a hypothetical graph counterexample and does not assert that most mismatch records have this trace size.

The original OC upper budget remains fully consistent with all these bounds:

\[
 b_R\le \int q_\beta\,d\mathfrak F_{A,E}^{\rm term}
      \le B_p(\delta_R/t^2)^{1-1/p}.
 \tag{ST20}
\]

On a hypothetical collapse family with M bounded below, a successfully bounded U_R would contradict ST20 through ST14. This attempt does not supply that bound. The precise unpaid object is the original same-record integral ST13; even its collision requirement ST17 and the loss between the actual response and the guaranteed ray response have not been paid.

## 6. Passage, source scope and end of this bounded attempt

The geometry is defined directly on almost surely finite original terminal records. All source sets, queries and labels remain those of OC. For a fixed finite record and a finite length of each ray, a sufficiently large free ambient box contains the record, its neighboring vertices and those ray segments. The source/path and deletion inequalities then have their usual fixed-source critical limits. Monotone convergence over ray length gives ST10 in the actual infinite graph; no growing record is passed uniformly through an outer-volume limit.

The full Gaussian and every target label remain at each fixed real R. The conditional nonnegative sums defining j and p are well-defined by the original xi domination. Every recordwise cost is finite. Its original-law mean may be infinite, so ST13 and ST17 use Tonelli, and ST9/ST14 use Cauchy–Schwarz with the extended-denominator convention; no dominated convergence of an unbounded cost is asserted. Scale statements use the same original family only.

Fresh complete reading in this task comprised OT's 154-LF manuscript and full source ledger, canonical SP's 278 LF and canonical OC's 245 LF. Fresh selected reading of canonical IM covered LF1–170, including the exact IM-H hypothesis, full Gaussian row comparison IM4, and original MMS/axial monotonicity IM3. The latter is used only as an upper bound for original correlations. No remaining-graph version of IM-H is imported. FW's new fixed-window theorem is not used as an adopted input; this attempt does not depend on its pending review.

The original proof mechanisms GKS and MMS retain their established source attribution through the read canonical inputs. No new primary or peer theorem, topology catalogue, simulation or mathematical checker was used. Root requested this direct original-route attempt; fixed_window derived the actual slice map, its unqueried ray certificate, the exact normalized trial and its still-unpaid conditional cost. These are author calculations requiring a separate complete nonauthor review if adopted.

Only this new scratch manuscript and its companion source/identity ledger are written. All canonical files, other units, old frozen drafts, review files and remote state remain unchanged. No positive capture floor, complete NS cost payment, or original O1–O5 conclusion is claimed.
