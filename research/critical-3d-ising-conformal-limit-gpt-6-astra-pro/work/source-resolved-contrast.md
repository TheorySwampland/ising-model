# A source-resolved positive four-point channel kernel

Research date: 2026-10-03. Read baseline: `7dd0e3f6b47707ce8861f58c1bccecd9240bf347`. This strengthens the preceding scalar [contrast order](defect-preserving-channel-order.md): positivity, endpoint domination and channel order hold separately at every four source labels. Polarization then covers different, possibly signed, source functions. Positivity is entrywise, not positive semidefiniteness after grouping labels into pairs. The original critical-lattice target remains unresolved.

## 1. Rotated pair targets

Use any finite free, zero-field ferromagnetic Ising graph, finite nonnegative pair couplings, and two independent matched replicas sigma,tau. Write X_i=sigma_i tau_i and G_ab=E sigma_a sigma_b. Source labels can repeat and need not belong to the observed set D. Define

\[
 A_{ab}=\frac{(\sigma_a+\tau_a)(\sigma_b+\tau_b)}4,\qquad
 B_{cd}=\frac{(\sigma_c-\tau_c)(\sigma_d-\tau_d)}4.
 \tag{1}
\]

The unconditioned random variables in (1) need not be nonnegative. Their conditional overlap means are nonnegative:

\[
 a_{ab}(X)=\mathbf1_{a,b\in V_+}\,G_{V_+,2K}(a,b),\qquad
 b_{cd}(X)=\mathbf1_{c,d\in V_-}\,G_{V_-,2K}(c,d).
 \tag{2}
\]

For a=b, the first expression is just the plus-color indicator; the analogous convention applies to c=d. Finite GKS and domain monotonicity show that a_ab is increasing in the plus-color set and b_cd is decreasing. Conditional on all X, the two spin systems on V_+ and V_- are independent. If a label is shared between the pairs, their simultaneous support is empty. In both cases Cov(A_ab,B_cd|X)=0.

Let

\[
 \mathcal D_{abcd}=G_{ab}G_{cd}+G_{ac}G_{bd}+G_{ad}G_{bc}
                 -\mathbb E\sigma_a\sigma_b\sigma_c\sigma_d.
\]

An explicit expansion of (1), including repeated labels, gives

\[
 \mathbb E A_{ab}=G_{ab}/2,\quad \mathbb E B_{cd}=G_{cd}/2,
 \quad \operatorname{Cov}(A_{ab},B_{cd})=-\mathcal D_{abcd}/8.
 \tag{3}
\]

For independent coordinate observations Y of X, define the paired kernel

\[
 \boxed{K_Y(ab\mid cd)=-4\operatorname{Cov}
       \bigl(\mathbb E[A_{ab}\mid Y],\mathbb E[B_{cd}\mid Y]\bigr).}
 \tag{4}
\]

For symmetric-output channels, inversion of every output exchanges the plus and minus targets. Thus K_Y(ab|cd)=K_Y(cd|ab), in addition to symmetry inside each pair. Full permutation symmetry can be imposed by

\[
 \mathscr K_Y(a,b,c,d)=\tfrac13\bigl[K_Y(ab\mid cd)+K_Y(ac\mid bd)+K_Y(ad\mid bc)\bigr].
 \tag{5}
\]

## 2. Positivity, monotonicity and endpoint

**Theorem.** For every quadruple and independent binary-input symmetric-output coordinate channels,

\[
 \boxed{0\le K_Y(ab\mid cd)\le\mathcal D_{abcd}/2.}
 \tag{6}
\]

The same bounds hold for the symmetrized kernel. At empty observation K=0; perfect observation of every graph vertex gives K=D/2. Perfect observation of only a proper marginal need not reach the endpoint.

Here is the complete sign argument. The overlap law has weight Z_2K(V_+)Z_2K(V_-), and is log-supermodular by the induced-domain GKS argument in Section 1 of the preceding note. Multiplication by coordinate likelihood factors preserves this property. Work on the full graph before conditioning; unobserved vertices are not deleted. For all other outputs O, set

\[
 m=\mathbb E[X_i\mid O],\quad
 c_+=\operatorname{Cov}(A_{ab},X_i\mid O)\ge0,\quad
 c_-=\operatorname{Cov}(B_{cd},X_i\mid O)\le0.
\]

These signs follow by applying posterior FKG to (2). For a local symmetric channel, write nu=(k_++k_-)/2 and delta=(k_+-k_-)/(k_++k_-). The actual conditional output density is (1+m delta)nu. Binary regression gives a posterior-mean increment c_+ delta/(1+m delta), and the analogous formula for c_-. Consequently

\[
 K_{O,Y_i}-K_O
 =-4\mathbb E_O\left[c_+c_-\,F(m^2)\right]\ge0,
 \quad F(u)=\mathbb E_\nu\frac{\delta^2}{1-u\delta^2}.
 \tag{7}
\]

Degenerate conditional input signs have both covariances zero. Start at empty observation and add coordinates to prove the lower bound. For the upper bound, total covariance and (3) give

\[
 K_Y=\mathcal D_{abcd}/2+4\mathbb E\operatorname{Cov}(A_{ab},B_{cd}\mid Y).
\]

The last covariance is that of a_ab and b_cd in the posterior overlap law, hence nonpositive. At full exact observation it is zero. This proves (6), without a cumulant coupling-monotonicity assertion.

For nonsymmetric coordinate channels the gain uses the nonnegative factor E_nu[delta^2/(1+m delta)] before pairing output signs. Thus the same argument permits arbitrary positive one-coordinate likelihoods for the gain sign and endpoint bound; symmetry is used for the scalar channel bracket and pair-exchange symmetry. Pins follow by restricting a coordinate or taking a limit.

## 3. Entrywise Gaussian/binary channel order

For a symmetric channel define r_-=E_nu delta^2, J=E_nu[delta^2/(1-delta^2)] and r_+=J/(1+J), with r_+=1 if J is infinite. The elementary scalar bound proved in the preceding note is

\[
 \frac{r_-}{1-u r_-}\le F(u)\le\frac{r_+}{1-u r_+},\qquad0\le u<1.
\]

Multiplying by the nonnegative -4c_+c_- in (7) and replacing coordinates in succession proves the bracket ENTRYWISE for K, hence for mathscr K. For Gaussian coordinates Y_i=sqrt(s_i)X_i+Z_i the endpoints are

\[
 q_-(s)=\mathbb E\tanh^2(s+\sqrt s Z),\qquad
 q_+(s)=\frac{e^{4s}-1}{e^{4s}+3}.
\]

Thus

\[
 \boxed{0\le K_{\mathsf B_{q_-}}\le K_{\rm Gaussian}
          \le K_{\mathsf B_{q_+}}\le\mathcal D/2}
 \tag{8}
\]

coordinatewise as a four-label tensor, for every finite graph size. No subtraction of unrelated information inequalities is involved. B_q denotes squared reliability q, not flip probability. The order is not a Blackwell-equivalence claim.

## 4. Polarization and signed smearing

For four finitely supported real source vectors w^(1),...,w^(4), let mathscr K_Y[w^(1),...,w^(4)] denote the contraction of (5) against their tensor product. For a single source M_w=sum w_a sigma_a, direct expansion of the rotated squares shows

\[
 \mathscr K_Y[w,w,w,w]=
 \operatorname{Var}\mathbb E[M_w M'_w\mid Y]
 -\operatorname{Var}\mathbb E[M_w^2\mid Y]=:\Delta_w(Y).
 \tag{9}
\]

Suppose |w^(j)_a|<=v_a for all j,a, with v nonnegative. Entrywise positivity gives

\[
 |\mathscr K_Y[w^{(1)},...,w^{(4)}]|\le\Delta_v(Y)\le D_4(v)/2.
 \tag{10}
\]

For two coordinate experiments ordered as in (8), their kernel DIFFERENCE is also entrywise nonnegative. It therefore satisfies the corresponding difference version of (10). This is why signed mixed sources can be handled without assuming their own contrast is positive or monotone.

Let B=||G_D circ G_D|| on a nonempty observation set, and compare Gaussian strength alpha/B with homogeneous binary squared reliability alpha/B. For B>6T, the elementary endpoint bounds give entrywise

\[
 K_{\rm bin}(B\alpha/(B+\alpha))\le K_{\rm Gauss}(\alpha)
 \le K_{\rm bin}(B\alpha/(B-3\alpha)),
\]

where the arguments refer to normalized strength. Contract the bounding kernel differences against v four times. The scalar translation argument from the previous note then proves

\[
 \boxed{\int_0^T\left|\mathscr K_{\rm Gauss,\alpha/B}[w^{(1)},...,w^{(4)}]
 -\mathscr K_{\rm bin,\alpha/B}[w^{(1)},...,w^{(4)}]\right|d\alpha
 \le\frac{7T^2}{B}\,\frac{D_4(v)}2.}
 \tag{11}
\]

For clarity, the two shifts are at most T^2/(B+T) and 3T^2/(B-3T). Integrating an increment of a monotone function with range [0,D_4(v)/2] costs at most shift times that range. Their sum is at most 7T^2/B. This proves (11) without continuity assumptions, a dimension-error sum, or positivity of the four w vectors. Dividing both sides by (E M_v^2)^2 gives the normalized form when v is nonzero.

All finite-source identities pass through free-box exhaustion to finite marginals of the specified infinite critical state. With its already checked B_N tending to infinity, the normalized discrepancy in (11) tends to zero for sources bounded by a common positive envelope, which may vary with N. This is not a nonzero limit or a unique field law. It is a mixed-source extension of the existing scalar comparison, not a new proof of the critical bubble theorem.

## 5. Two cautions, with exact small graphs

Entrywise positivity is NOT positive semidefiniteness on pair labels. On a single edge with tanh K=1/2, under perfect observation of both overlaps, the kernel on ordered pair labels (00),(01),(11) is

\[
 \begin{pmatrix}1&1/2&1/4\\1/2&1/4&1/2\\1/4&1/2&1\end{pmatrix}.
\]

The coefficient vector (1,-4,1) has quadratic form -3/2. Thus no Cauchy--Schwarz inequality for a PSD pair kernel follows from (6). This vector is an arbitrary pair coefficient, not the restricted rank-one coefficient w_a w_b.

Also, the positive local gains in (7) need not diminish after additional observations. Take the homogeneous induced square 0-1-2-3-0 with leaf 3-4, all tanh K=2/3, source M=sigma_3, and exact overlap pins. With S={0,2}, i=1 and j=4, exact enumeration yields

\[
 \boxed{\Delta(S\cup\{i,j\})-\Delta(S\cup\{i\})-\Delta(S\cup\{j\})+\Delta(S)
 =\frac{3286206113578937976217600000}{16005188550336448541847871166757}>0.}
 \tag{12}
\]

The graph embeds as vertices (0,0),(1,0),(1,1),(0,1),(0,2) in a coordinate plane of Z^3. The four contrasts, in the order S, S union {j}, S union {i}, S union {i,j}, are 74030112/137305537, 16801282907248/28002019490973, 13182935328/24424042153, and 186540328471312/310488155944587. This rules out a general submodular-revelation proof, even for a source at one site. It does not refute a weak-channel estimate or the critical target; this is a fixed finite graph at an explicitly specified coupling, not a claim about the infinite critical state.

## 6. Verification and remaining task

The [standalone checker](../checks/check_source_resolved_response.py) verifies all paired entries, empty/full endpoints, channel monotonicity, contraction into the scalar contrast, and a separately organized original-replica calculation of the rotated pairs. It also checks the two guards. The [report](../output/source-resolved-response-checks.json) records exact counts and the script hash.

The model inputs are finite GKS, posterior FKG, and the rederived color decomposition. The source [record](../input/sources/source-resolved-response.json) fixes references. No independent-agent, proof-assistant or literature-wide novelty claim is made. The source-resolved kernel provides no positive macroscopic lower bound by itself. The next companion result controls the third origin coefficient; neither it nor this tensor order controls the full critical-strength remainder.
