# Exploratory obstruction to absorbing frontier four-point errors by earlier full loss (v2)

Status: NEW author-side exploration, not an adopted batch, not independently reviewed, and not a premise of frozen B45-B48. Author /root/critical_profile_quantitative; root supplied the strictly positive restricted-Gaussian translation construction and checked the direction. All contributors have zero independent votes. Version2 created 2026-10-13 03:36:23 UTC. The first exploration blob 89b5ba27ae24787b93a323397293b3af72676253 is retained as an earlier version; no frozen batch is edited. Local execution is offline: this text is retained in functions.store and a new content-addressed GitHub blob; no local filesystem write, branch or main mutation is claimed.

## 1. Precisely limited question

We investigate a possible finite-graph weighted four-point lower bound on a current occupation frontier. For a finite ferromagnetic zero-field induced graph H, a nonnegative source z, U=sum_i z_i sigma_i, and an edge e={p,q}, put

    F_i = sum_j z_j G_H(i,j),
    C_e = Cov_H(U^2, sigma_p sigma_q),
    A_e = 2 F_p F_q,
    T_e = 2 sum_i z_i F_i G_H(i,p)G_H(i,q),
    M_e = A_e-T_e.

A candidate inequality of the form C_e >= M_e-E_e requires an error E_e. We do NOT assert here that a particular external theorem supplies this inequality on arbitrary induced graphs or that its displayed error has any specified formula. We show that, whenever such a lower inequality is used, its necessary error cannot universally be absorbed as

    E_e <= kappa M_e + K L_past,

for fixed kappa<1 and finite K>=0, where L_past is the full variance already lost in the occupation history. Our examples have M_e>0 and C_e=0 while L_past is zero or negligible compared with M_e. They therefore disprove precisely this universal absorption step. They do not disprove a lower bound using other geometric information, other weights, later losses, or the full critical lattice.

All couplings below equal the original beta_c(Z^3), or in fact any fixed finite beta>0. Write t=tanh(beta), so 0<t<1. No numerical value, exponent or approximation is used.

## 2. Exact tree calculation and the previously paid loss

Take the induced five-vertex path a-v-b-x-y in Z^3. First observe a occupied and delete it. The present graph is v-b-x-y; v is an unqueried frontier candidate with a known occupied neighbor a. These facts concern a possible occupied-neighbor history; no independence of a future observation is assumed.

For the present candidate, use its adapted source

    z_v=0, z_b=B, z_x=X, z_y=Y,

with B,X,Y>=0. On a finite zero-field tree the bond products eta_f=sigma_i sigma_j are independent, with mean t. This follows by choosing one reference spin and changing variables from spins to that spin and all edge products; the Gibbs weight factorizes. U depends only on spins b,x,y. The leaf bond product sigma_v sigma_b is independent of those spins. Thus

    C_vb=0

exactly. In particular the entire v-star thermal derivative is zero.

Let positions b,x,y have respective distances 0,1,2 from b. Then G(i,b)=t^k, G(i,v)=t^(k+1), and G(i,j)=t^|k-l|. Since F_v=t F_b,

    M_vb = 2t [F_b^2 - sum_i z_i F_i G(i,b)^2].

The diagonal terms in the bracket cancel. For an unordered source pair at distances k<l, its contribution to M_vb is

    2t z_i z_j t^(k+l) [1-t^(2(l-k))].

Consequently the complete, exact all-pairs expression is

    M_vb =
      2t^2(1-t^2) B X
      +2t^3(1-t^4) B Y
      +2t^4(1-t^2) X Y.                         (E1)

Every coefficient is nonnegative and the final term is positive if X,Y>0. This calculation does not discard diagonal or repeated-label contributions; they have canceled explicitly.

If the original full source has values w_a,w_v,B,X,Y, then the full loss on first deleting a is

    L_past =
      w_a^2 + 2w_a(w_v t+B t^2+X t^3+Y t^4).   (E2)

The retained-source response to deleting the leaf a is zero, and (E2) is exactly its source endpoint bill. Thus no source fee has been omitted. When w_a=0, L_past=0. In the special source X=Y=1, B=w_v=w_a=0, (E1) reduces to 2t^4(1-t^2)>0. The only nonzero edge covariance Cov(U^2,sigma_i sigma_j) in the present path is the remote edge xy, with value 2(1-t^2). The remote derivative cannot be paid out of a zero earlier full loss.

## 3. Strictly positive ORIGINAL Gaussian restricted to a far translated path

This strengthening was proposed by root and independently reconstructed algebraically by the author. Fix the original Gaussian parameter R=1 and integer n>=1. On one coordinate axis set

    y=(n,0,0), x=(n+1,0,0), b=(n+2,0,0),
    v=(n+3,0,0), a=(n+4,0,0).

These five vertices form precisely the preceding induced path. Put the actual original Gaussian w(s)=exp(-|s|^2/2) on every vertex; all five coefficients are strictly positive. Dividing every coefficient by w_y is allowed solely to compare homogeneous quadratic expressions. Write q=exp(-n) and

    r_j = w_(n+j)/w_n = exp(-j^2/2) q^j,  j=0,...,4.

The normalized original source is (w_a,w_v,B,X,Y)=(r_4,r_3,r_2,r_1,1). At the current v proposal the prescribed adapted source sets z_v=0, retaining the strictly positive coefficients r_2,r_1,1 on b,x,y. This zero at the candidate is part of the actual retained-source definition, not a replacement of a positive Gaussian coefficient elsewhere.

Equations (E1)-(E2), now divided by w_y^2, give exactly

    M_vb =
      2t^2(1-t^2)r_2 r_1
      +2t^3(1-t^4)r_2
      +2t^4(1-t^2)r_1
      >= 2t^4(1-t^2)exp(-1/2)q,

    L_past =
      r_4^2 + 2r_4(t^4+r_1 t^3+r_2 t^2+r_3 t)
      = O_t(q^4).

The upper estimate here is an elementary explicit bound: because 0<q<=1 and r_j<=q^j<=1,

    L_past <= [exp(-16)+8exp(-8)]q^4.

Hence

    0 <= L_past/M_vb
       <= [exp(-16)+8exp(-8)] exp(1/2)
          /[2t^4(1-t^2)] * q^3
       -> 0.                                  (E3)

Meanwhile C_vb is still exactly zero. For any fixed kappa<1 and finite K, choose n large enough that K L_past < (1-kappa)M_vb. Combining C_vb>=M_vb-E_vb with E_vb<=kappa M_vb+K L_past would give C_vb>0, a contradiction.

Thus the proposed universal absorption step fails even for every coefficient of the original restricted Gaussian strictly positive, with exact original beta_c and genuine updated finite induced graphs. This does NOT claim a counterexample on E=Z^3 with the complete Gaussian. Removing all surrounding vertices changes the problem, and the construction fixes R=1 while moving the finite graph far away. It is not a counterexample to the all-real large-R response target, to the complete boundary BFS certificate, or to the existence of a positive family q_n^cert.

## 3b. The same exact obstruction with R tending to infinity

Root subsequently suggested allowing the original Gaussian scale to diverge. This remains a local finite-graph test and is not an attack on the full-lattice event by itself. Take any real R>=1, n=ceil(R^3), and the same five axial positions n,...,n+4. After dividing by w_R(n),

    q=exp(-n/R^2),
    r_j=exp[-j^2/(2R^2)]q^j, j=0,...,4.

Then q<=exp(-R)->0, and for each fixed j<=4 the Gaussian prefactor lies in [exp(-8),1]. Formula(E1) remains exact, because the couplings and finite tree are unchanged. In particular,

    M_vb >= 2t^4(1-t^2)exp(-1/2)q,
    L_past <= q^8+8q^4 <=9q^4,
    L_past/M_vb
      <=9exp(1/2)/[2t^4(1-t^2)] q^3 ->0.

These estimates are uniform in all real R>=1. Thus the failed purely local absorption step is not rescued merely by restricting its claim to large Gaussian R.

There is an essential quantitative limitation. All these five vertices lie in the far Gaussian tail. Undoing the homogeneous normalization multiplies M_vb by w_R(n)^2=exp(-n^2/R^2)<=exp(-R^4). Formula(E1) also gives M_vb<=6 in the normalized variables. Since the original full-lattice V_R is at least its positive diagonal mass, V_R>=||w_R||_2^2 asymptotic to pi^(3/2)R^3, the exhibited positive remainder satisfies

    M_vb(original units)/V_R <= C exp(-R^4)/R^3 ->0.

An allowed o(V_R) additive error can therefore absorb this entire example. We do NOT disprove a macroscopic absorption estimate with such an error, do not construct an effective or typical full-Z^3 RI history, and do not replace the complete Gaussian by these five sites when asserting any full-lattice theorem. The scope remains a counterexample to a uniform local inequality with only kappa M and K L_past, without a separate additive error.

## 4. A finite induced example with a cycle and frontier degree two

The zero-source version is not confined to forests or current degree one. In the plane z=0 choose

    v=(0,0,0), c=(1,0,0), b=(1,1,0), d=(0,1,0),
    a=(-1,0,0), x=(2,1,0), y=(3,1,0).

The induced graph consists of the square v-c-b-d-v, a leaf a attached to v, and the path b-x-y. There are no additional nearest-neighbor edges. Its maximum degree is three. Use source U=sigma_x+sigma_y and zero coefficients on the other five vertices. First observe a occupied and delete it. This earlier full loss is exactly zero. The candidate v now has two surviving neighbors c,d and the occupied anchor a.

Integrate the entire square except its attaching spin sigma_b. Spin flip shows that its partition factor with sigma_b fixed is independent of that sign. It follows that changing either or both of the v-star couplings changes no marginal of the source component b-x-y. Thus C_vc=C_vd=0 and the full v-star thermal derivative is zero. This proves the conclusion for arbitrary changes of those couplings, not just a first-order cancellation.

Let r_p=G_square(p,b). Conditional independence through the articulation b gives G_H(p,x)=r_p t and G_H(p,y)=r_p t^2. The source values satisfy F_x=F_y=1+t. For either square edge e={p,q},

    A_e = 2r_p r_q t^2(1+t)^2,
    T_e = 2r_p r_q(1+t)(t^2+t^4),
    M_e = 2r_p r_q t^3(1-t^2).                 (E4)

For e={v,c}, the square high-temperature expansion gives

    r_v = 2t^2/(1+t^4),
    r_c = (t+t^3)/(1+t^4),

and r_d=r_c. Both M_vc and M_vd are strictly positive. Their sum is 4r_v r_c t^3(1-t^2)>0, whereas both the frontier derivative sum and prior full loss vanish. Thus the same absorption obstruction survives a cycle and a current frontier degree of two. This version uses a nonnegative source with zeros; section3 separately provides the strictly positive restricted-Gaussian version.

Again this is a finite induced-graph obstruction, not a claim about the complete cubic-lattice Gaussian model or its RI law.

## 5. Scope of the motivating primary-source examination

The author actually retrieved Kamijima--Sakai, arXiv:2501.06592v2, PDF https://arxiv.org/pdf/2501.06592 (PDF dated September1,2025). Actual text intake covered L0-433; L458-830 and isolated find snippets; L569-717; L1931-1936 and L1967-2665; and L2514-3098. The printed page17 (PDF index16) was visually read from screenshot at2026-10-13 03:23:23 UTC. These ranges cover the finite-torus setup, the critical-limit definition of the bubble B, Proposition2.3/Lemma2.4, Lemma4.1 equation(4.8), and the schematic four-replica/cluster-pivotal argument. They do NOT constitute reading the complete34-page article or fully checking its quantum representation.

The paper's susceptibility summation explicitly uses translation invariance, and its B is not an arbitrary truncated bubble. Neither step is imported to an RI-updated graph. In particular we do not assume a finite critical bubble in d=3, replace B by a finite-volume quantity without proof, infer nu<=1, or assert an arbitrary-graph version of its displayed theorem. The present counterexamples are direct spin/bond/partition computations and remain valid independently of whether that extension can be proved.

The exploratory question came from the ongoing weighted-source/frontier attack after B48 froze. Root supplied the far-translation restricted-Gaussian improvement and its all-real R-to-infinity strengthening in messages after the initial path obstruction; the author independently checked the exact ratios, uniform constants, Gaussian-tail limitation and all-pairs algebra, and added the cyclic pendant decoration. These are coformation contributions, zero independent votes. They are not independent review and are not B47/B48 inputs.

## 6. Current conclusion and remaining research

The useful result is a precise failure of one potential error-absorption lemma, including a strict-positive restricted-Gaussian case and a cyclic degree-two case. It says an earlier full-loss budget alone cannot control the remote four-point derivative error with a uniform coefficient below the positive local remainder.

It supplies no positive RI threshold probability, no capacity-to-thermal lower bound and no new batch. Any successful full-lattice argument must retain additional source/geometric information or obtain a different form of error payment. Original macroscopic response positivity, and the full non-Gaussian conformal-field scaling-limit goal, remain open.

This document will be created as a new blob, fetched, and personally read in full. Its exact identity and actual read completion will be reported separately. No future reading time or independent vote is prefilled.
