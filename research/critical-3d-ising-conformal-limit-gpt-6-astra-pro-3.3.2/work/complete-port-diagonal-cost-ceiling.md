# A diagonal-cost ceiling for the complete DPB port certificate

Unit Ising 3.3.2. Batch141, 2026-10-13 UTC. Complete independent nonauthor review PASS; root actually read and accepted it at07:46:58 UTC. The [complete report and actual reception](review-complete-port-diagonal-cost-ceiling.md) preserve the exact object and scope. All mathematical statements and proofs remain unchanged from the reviewed author-complete73-LF draft. The original target remains OPEN.

## Exact pointwise setup

Fix 0<beta<beta_c in the original homogeneous nearest-neighbour Z^3 model. Let S be finite and D its true full induced complement. Retain the full Gaussian w_R(x)=exp(-|x|^2/(2R^2)), R>=1, the critical C_R=E_(beta_c)^f X_w^2, and the same-beta subcritical kernel g_beta with chi=sum_z g_beta(z)<infinity. Put
\[
 F_0^\beta=\sum_zg_\beta(z)w_R(z).
\]
This is the subcritical potential and is distinct from FCM140's critical L_R, the completed port cost L_S, and lambda_R=C_R/sum w_R.

Select any finite list of distinct genuine cut edges e_i=p_i a_i, with i=1,...,m, p_i in S, a_i in D, and any 0<=q_i<=tanh beta. Physical endpoints may repeat with the multiplicity of actual cut edges. Define exactly the DPB quantities
\[
 F_i=F_D(a_i;w_R1_D),\quad
 P_S=\sum_{i,j}q_iq_jG_S(p_i,p_j)F_iF_j,\quad
 L_S=\sum_{i,j}q_iq_jG_S(p_i,p_j)G_D(a_i,a_j),\quad
 b_S=\frac{P_S}{C_R(1+2L_S)}.
 \tag{DPC1}
\]
The index diagonals are included. No source, endpoint probability or comparison cost is replaced.

## Elementary row bound

Let K_ij=G_S(p_i,p_j). For each i, every physical internal vertex is represented by at most six selected cut edges. GKS on the induced S and the homogeneous susceptibility give
\[
 \sum_jK_{ij}\le6\sum_{u\in S}G_S(p_i,u)\le6\chi.
 \tag{DPC2}
\]
The first bound can instead retain the actual row sum, or the trivial bound m. The matrix is symmetric and entrywise nonnegative. For every real vector v, the elementary inequality 2v_i v_j<=v_i^2+v_j^2 therefore gives
\[
 \sum_{i,j}K_{ij}v_iv_j
 \le\sum_i v_i^2\sum_jK_{ij}\le6\chi\sum_i v_i^2 .
 \tag{DPC3}
\]
No spectral theorem, numerical eigenvalue computation or positivity inference for a zero-diagonal port matrix is required.

The paid Gaussian maximum OC25, together with GKS and the literal positive source restriction, gives 0<=F_i<=F_0^beta. Use v_i=q_iF_i in DPC3. Nonnegativity of every term in L_S and its true index diagonal G_S(p_i,p_i)G_D(a_i,a_i)=1 imply
\[
 P_S\le6\chi(F_0^\beta)^2\sum_iq_i^2,\qquad
 L_S\ge\sum_iq_i^2 .
 \tag{DPC4}
\]
Consequently
\[
 \boxed{\quad
 0\le b_S\le
 \frac{6\chi(F_0^\beta)^2L_S}{C_R(1+2L_S)}
 \le\frac{3\chi(F_0^\beta)^2}{C_R}.
 \quad}
 \tag{DPC5}
\]
The zero-port and zero-transmission cases are literal. The bound holds simultaneously for every admissible selection and weakening; it does not pay an event under a different selected current law. It includes ports in the same original D component and uses neither a component forest nor cavity geometry.

Together with the already paid DPB19 bound it yields
\[
 b_S\le\min\left\{\frac{V_\beta(w_R)}{2C_R},
                  \frac{3\chi(F_0^\beta)^2}{C_R}\right\}.
 \tag{DPC6}
\]
If chi(F_0^beta)^2=o(C_R) along a specified parameter family, this particular complete-port amplitude tends to zero uniformly over finite holes and selections. This sufficient condition is not claimed at the original bounded-s critical window.

## What is and is not new

DPB already supplies the exact complete response numerator, fourth-defect subtraction and loop denominator; none is rediscovered here. At fixed beta,R, DPC5 has no port-count factor: choosing more genuine cut edges, including within-component choices, cannot make this completed-cost amplitude exceed its displayed ceiling. The degree/susceptibility row estimate removes that count uniformly. A different sharper normalizer or an exact response formula is not bounded by DPC5 merely because it uses the same edges.

This is an upper bound on b_S, a sufficient comparison amplitude. It is not an upper bound on the actual deletion loss or exterior response and cannot refute the original Ising target. It supplies no lower tail in the critical regime where one needs it. No priority across other files/units, positive Binder floor, magnetic closure, pure power, all-real-mesh uniqueness or OS/Mobius hierarchy is claimed. During formation, root initially read only introductory lines1--25 and the displayed narrow keyword hits in three older work files: actual-localized-response-microscopic-obstruction.md (a7726db889fb2844037b2a4bccc546d18534cb2d), prediction-boundary-collective-loop-cost.md (b3441f980238beaf1e1d6c2eb121acb93831e04e), and head-response-and-boundary-calibration.md (af8af50693aa10553d1730ba4e1dbdbeb3e7f04a), at the published batch140 tree. This is bounded navigation, not a full reading of those proofs or an exhaustive priority claim. The later complete forming feedback and independent review are recorded separately; the former supplies zero independent votes. Root subsequently read the entire360-LF microscopic-obstruction main for route comparison at07:43:43 UTC; it is not an added premise of DPC.

## Actual source and formation scope

Root freshly read the entire published DPB133 main, blob1d3db48d713b9cbd7d89d598a394e9e390e3a3fd at1049c7d0f4e9177eb7998c5dcdaa3dac9216c6e3, work/fourth-defect-and-boundary-potential-response.md. DPC1 is its DPB9/19 data, and DPC6 retains its previously paid upper bound. Root also freshly read all477 LF of the OC main, blobc4cbc0c1d3b02cab35718207508a6427d76f2d9a atb8cbfc36d31b0a551570f10b459fee0027ed3ecc, work/original-current-energy-capacity-and-hitting-windows.md, in contiguous1--240 and241--end reads matched to the native whole body. OC25 supplies the same-beta Gaussian maximum. These readings do not include a fresh full primary-ancestor audit.

Root formed DPC1--6 and requested /root/forest_response_frontier's forming scrutiny. Its complete actual report was read and recorded at07:39:45 UTC, with zero independent votes. Independent reviewer /root/remote_after133_delta directly read the entire frozen73-LF target, reused its actual whole DPB133 reading and freshly read OC241--280 for OC25, with actual verification07:29:24--07:34:45 UTC. Its complete report arrived later and root accepted it at07:46:58 UTC. No complete new OC or primary-ancestor reading is attributed to that reviewer, and no earlier author receipt is backfilled. Other units remain equal and read-only. No mathematical program, numerical work, simulation, graph/current enumeration, CAS, formal checker or received helper was used; native text/JSON/Git identity operations only.
