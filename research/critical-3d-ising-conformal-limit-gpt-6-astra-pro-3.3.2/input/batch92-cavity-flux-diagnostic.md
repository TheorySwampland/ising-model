# Read-only closure: ordered deleted-domain flux versus reflected deficits

Unit Ising 3.3.2. This is an internal route-check record, not a new theorem manuscript, not a complete review vote, and not an assertion that the original critical non-Gaussian conformal-limit problem has advanced to a solution. No object/path/tree/ref/Forum write is authorized or performed. The current record preserves a positive-domain reflection extension and an exact unpaid remainder; it does not certify a uniform flux smaller than one. The parent independently reconstructed the same spin-conditioning remainder after this check; that overlap is explicit.

## 1. Exact law and ordered expression

Work first on a finite free nearest-neighbor subgraph H of the original beta_c cubic model. All retained pair couplings are J_e=beta_c, all fields zero. Choose a finite S and an ordered seed set U={a_1,...,a_m} strictly inside S so every cut edge u in S, v outside S has u outside U. Set W_i={a_{i+1},...,a_m}, D_i=H\W_i, S_i=S\W_i, D_0=H\U. Then D_i\a_i=D_{i-1}. The seed route previously checked gives the actual independent full double-vacuum set-connection upper bound through

F_ord(H,S,U)=sum_i sum_{uv in cut_H(S)} J_uv G_{S_i}(a_i,u)G_{D_i}(a_i,v).

The full current components and the deleted source normalization in this statement remain the actual ones. Edges into W_i do not become new exit edges. The seed enumeration is only deterministic bookkeeping. The earlier cluster partition ratio and the finite first-exit extension are already separately checked; no new claim is made here that deleting a domain is a coordinatewise current monotone coupling.

If U is a thickening of an actual FK root K, apply this fixed-set statement only after conditioning on K and only on the sector where the asserted strict separation from the S cut holds. The auxiliary double vacuum must have its actual independent law before this conditioning. Average using the original mass-biased nu, including its source mass and susceptibility denominator. This is not a replacement by unweighted FK and does not pay the needed probability of the separated sector.

## 2. Exact rank-one identity and its sign

For u,v outside U and a=a_i, spin-flip symmetry gives, in D_i,

E(sigma_u|sigma_a=+1)=G_{D_i}(u,a),
E(sigma_u sigma_v|sigma_a=+1)=G_{D_i}(u,v).

The conditional model is exactly the pair Ising model on D_{i-1}, with local nonnegative fields h_b^(i)=J_{a_i b} at retained neighbors of a_i. Thus

G_{D_i}(u,a_i)G_{D_i}(a_i,v)
 = G_{D_i}(u,v)-G_{D_{i-1}}(u,v)+R_i(u,v),

R_i(u,v)
 = G_{D_{i-1}}(u,v)
   - Cov_{D_{i-1},h^(i)}(sigma_u,sigma_v)
 >=0.

The sign is the finite inhomogeneous-field GHS inequality. Equivalently, for the actual third joint cumulant under the displayed field law,

R_i(u,v)
 = -integral_0^1 sum_b h_b^(i)
     kappa_{3,D_{i-1},t h^(i)}(sigma_u,sigma_v,sigma_b) dt.

This identity retains all normalizers: conditioning at the zero-field spin a costs P(sigma_a=+1)=1/2, exactly canceled by the spin-flip calculation; the conditional partition function is that of D_{i-1} with the actual finite neighbor field. It is not the zero-field deleted law. No Gaussian rank-one deletion identity has been substituted.

Summing the exact identity gives

sum_i G_{D_i}(u,a_i)G_{D_i}(a_i,v)
 = G_H(u,v)-G_{H\U}(u,v)+sum_i R_i(u,v).

In particular, the plain deleted-domain correlation loss is a LOWER bound for this product sum. Dropping the nonnegative remainder to infer an upper bound is wrong.

## 3. The mixed ordered flux retains two competing positive sums

Put b_i(a_i,u)=G_{D_i}(a_i,u)-G_{S_i}(a_i,u)>=0. At every actual cut edge,

G_{S_i}(a_i,u)G_{D_i}(a_i,v)
 = [G_{D_i}(u,v)-G_{D_{i-1}}(u,v)]
   +R_i(u,v)-b_i(a_i,u)G_{D_i}(a_i,v).

Consequently

F_ord = B + R - E,

B=sum_{uv in cut_H(S)} J_uv [G_H(u,v)-G_{H\U}(u,v)] >=0,
R=sum_i sum_{uv in cut_H(S)} J_uv R_i(u,v) >=0,
E=sum_i sum_{uv in cut_H(S)} J_uv b_i(a_i,u)G_{D_i}(a_i,v) >=0.

This is an exact finite identity under original laws, not a sufficient-condition relabeling. It identifies the cancellation that a useful quantitative bound would have to preserve. Existing upper bounds on outer-boundary losses b_i have the wrong sign to upper-bound F_ord after this decomposition. B is an inner-deletion energy defect at the outer cut; it is not automatically the source-normalized original susceptibility deficit of FBR24. GHS alone provides the sign of R, not an estimate showing R is canceled by E or is uniformly small. No such estimate has been obtained in this investigation.

The parent independently found the same pin-field remainder. This record does not treat that overlap as a separate discovery or a second review vote.

## 4. What the reflection proof does extend to

A separate positive algebraic fact follows from the already-read BS/Camia--Jiang--Newman proof. Let A=B_T be an integer cube in Z^3. Let W be a finite vertex deletion strictly inside it, for example W subset B_{T-1}, so every edge incident to W has both endpoints in A. Write D=Z^3\W, and keep x,y in A\W. For y^(i,+/-) reflected across the six outer face planes, the same first-hit proof gives

0 <= G_D(x,y)-G_{A\W}^f(x,y)
  <= sum_faces G_D(x,y^face)
  <= sum_faces G_Z3(x-y^face).

Detailed justification:
1. Represent the deleted vertices as isolated auxiliary spins; source sites are retained. Work in finite free outer graphs first. Restricted switching bounds the covariance loss by the source backbone first hitting an outer face of A, not by an equality with a chosen backbone exit event.
2. Stop the deterministic backbone when it first reaches a face vertex u. Every edge canceled by the prefix lies in A. The original edges deleted because of W also lie in A. The original W deletion and the prefix deletion are therefore both on the interior side of the assigned reflection plane.
3. The finite paired-spin reflection proof has nonnegative monomial coefficients for this union of one-sided deletions. It gives the suffix comparison from u toward y to that toward the reflected y. The proof does not require a symmetry of W and does not introduce a wired boundary.
4. The reflected endpoint lies outside A for interior y, hence it was not visited by the retained prefix and is not in W. Recombine the same D-backbone prefix weights with compatible reflected suffixes, obtaining a subset of D-backbones from x to the reflected endpoint. Bound by G_D of those endpoints.
5. If x=y the loss is zero. If y is on the assigned face, its reflected endpoint equals y. If x is on a face, the one-sided reflection comparison itself makes that face's term at least G_D(x,y). Thus boundary endpoint cases are automatic without assuming translation/reflection invariance of the already holed graph.
6. There are finitely many prefixes in fixed A; prefix weights are bounded local spin expectations times finite cosh factors, and residual correlations have free cofinal limits. Take this limit only after the finite argument. CK supplies the actual deleted-domain kernel if it is also needed; no infinite partition function or continuity of an infinite component event is used.
7. If W meets a face and its deleted incident edges extend across that face, this one-sided argument is not justified. The strict-inner-hole hypothesis is retained.

This is a quantitative extension of the existing reflection mechanism to strictly inner finite holes, not a claim of a new general reflection principle. The bounded repository searches/read scopes below have not established exhaustive novelty. It remains an internal checked derivation because the parent requested closure rather than another formally named original-goal result.

Using the already-adopted all-scale BS16--17 bound G(z)<=C chi_R/(R^2 |z|_infinity), a nonnegative source w supported in B_R and T>=16R obeys, uniformly over these holes,

0 <= sum_{x,y retained} w_x w_y [G_D(x,y)-G_{B_T\W}(x,y)]
  <= C W_w^2 chi_R/(R^2 T),

where W_w=sum_x w_x is the original full source mass. If w is the original fixed positive smooth probe, dividing by its original undeleted variance V_R comparable to R^3 chi_R yields O(R/T). For a root and unit source in B_R, the corresponding absolute susceptibility error is <=C(R/T)chi_R. The denominator is the original undeleted susceptibility or variance. No uniform positive lower bound on the deleted susceptibility/variance has been proved, so this is not an O(R/T) estimate in an arbitrarily small deleted normalizer.

## 5. Why this has not paid the actual ordered flux

The source-source reflection gain is useful when both endpoints remain deep in the comparison box. In the ordered flux, u is on the S cut. The pertinent outer-boundary deficit b_i(a_i,u) has one endpoint on that face, and its reflected upper term can equal the original correlation. There is no extra small radius factor at this endpoint. More importantly, this deficit enters F_ord with a minus sign in Section3; an upper bound on it is not the lower bound needed to cancel R.

One may quantitatively truncate the far outer free domain while keeping fixed inner U,S, but summing the resulting absolute source errors over the moving seed set and cut does not presently yield a scale-uniform constant below one. Pointwise GKS bounds only recover the ordinary per-seed flux. A fixed-set cofinal outer limit or CK's fixed-coordinate TV cannot be exchanged for a bound at fixed physical radius ratio.

No lower bound on a hypothetical boundary exponent, no mean-field or empirical power law, and no replacement of original field normalizers has been used. No general finite-graph counterexample is offered. The conclusion is operational: these checked attempts do not obtain the requested fixed-c quantitative payment. The precise unpaid quantity is the remaining contribution of B+R-E in the actual ordered law, or an actual bound on its conditional original-nu average. Merely assuming it below one would only restate the target and is not being proposed as a new theorem.

## 6. Finite to infinite and averaging order

Keep U,S and all retained endpoint coordinates fixed, then exhaust H by free boxes. Every zero-field G in Sections2--3 has its original free deleted-domain limit. The local-field conditional law is obtained by finite bounded reweighting on the at most six neighbors of a_i, so its local covariances and the finite integral representation have the same limit. All sums are finite at this stage. The exact identity survives; no macro-rate follows.

For a finite original source at any fixed R, a finite K-separation event can be handled conditionally and then averaged in the original nu. If taking R to infinity, that is a separate subsequent passage. This work gives no uniformly small remainder for that sequence and no paid mass of K's separated sector.

## 7. Actual sources and read scopes

CK at exact peer commit ccb6a77cd94dba5393e76b87ba249555248974ea:
- main f273bec454e0d0542f28bcdbd86ccc6eacd58d4b, 19731 bytes/215 LF, SHA256 e6fe739cb60abf8bd7a0d13bc60fcb090bb72ac3343be1753c504fd300139976;
- review 14c7f41e5d2d023e27729fd0a5a3e5478b9f9cc4, 20336 bytes/97 LF, SHA256 fa1b6b9c2465980512b52320c5e6732ecc22c65ccb0f79476b273832981729bd.
Both complete path reads, independent actual blob fetch/equality, all 215+97 LF read by 10:39:15 UTC. Source read only, no additional review vote. CK controls fixed local coordinates uniformly in graph masks; its explicit constants and modulus do not pay a moving annulus.

BS peer main 8b43886278ba9d2129945e87e7a6e660b38796e9, 35600 bytes/620 LF, SHA256 2e50f8ef469f33b51668371cb58ffefc7f7cba204d653a30421462b9d62fab12. Read actual main LF1--105,159--274,611--620, with the reflection proof LF159--274 reread in this closure; not full620. BS review a57abdf2db754fbf4f0104c331bc743d75d37eca, 12223 bytes/158 LF, SHA256 673f4729473011a9b08e77d86952d2cb3324b50a44f2ac061fa99a2a08113296, all158 LF read. No new review vote.

Primary Camia--Jiang--Newman: author-uploaded PDF at https://archive.ymsc.tsinghua.edu.cn/pacm_download/649/12316-HighDIsing021221.pdf . Read complete relevant current/backbone definitions, Propositions1--2 and proof through Eq(58), text LF476--957 (14-page PDF with1295 text LF), plus title LF0--17 and selected background LF129--214. No claim that this fetched author-uploaded body was byte-verified against arXiv v2; direct arXiv v2 retrieval was unavailable. No full-paper read and no high-dimensional power-law result adopted. The safe upper-inclusion repair in BS is retained at the suffix/event enlargements.

Previously completed direct EGPS primary proof reads at https://arxiv.org/html/2510.23423v2: LF1365--1513 (current/backbone definitions and Lemma5.7 proof),1623--1686 (full Proposition5.12 proof),1819--1867 (full Lemma6.1 proof). No d>=4 good-set estimate imported into3D. The first-exit extension to finite graphs with holes was independently reconstructed in the preceding route check, not assumed to follow merely from the printed cube hypothesis.

GHS is used only in its standard finite ferromagnetic pair-model form with componentwise nonnegative fields. This turn's publisher retrieval of Lebowitz's1974 primary paper encountered a security block; no full original GHS proof read is claimed from those attempted pages. The displayed pin-field identity was independently derived from finite spin-flip symmetry, and the parent's independent check reached the same sign.

Targeted duplicate checks only:
- peer deleted-domain recursion e8350191c91225589b4b6cc5fc0ec433eafed158,24507 bytes/487 LF,SHA256 a119847567137d07ef839624e003b8b2d12a7f3416c520aceed2f8e4175fdf7e: actual LF1--95 and keyword/header search only;
- own free-boundary-source-response c9e79b565c0bc820eb61b4c89e5240e51e3c2160,11708 bytes/237 LF,SHA25617fd33eee60cbce13e39153c1c71487c90a411b95b2e04e9e127198cfab8a866: actual LF1--142 only;
- a bounded GitHub search for reflected-image/deleted-hole terms returned empty. This is not an exhaustive novelty certification.

Earlier complete FBR, FPC, FRA, RBC, ZA, ABP, BPC, and VCB author/review read registries and all immutable full-body backups remain unchanged in memory. No current exploration has been inserted into any previously frozen raw/canonical/review body.
