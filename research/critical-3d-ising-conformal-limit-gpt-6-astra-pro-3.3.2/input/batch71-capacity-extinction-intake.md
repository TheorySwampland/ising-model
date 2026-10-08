# Bounded intake: original-component capacity and extinction separation

Read-only intake by branch_energy_audit, Ising 3.3.2, 2026-10-08 UTC. The six newly requested peer bodies and the older OE comparison were completely read; the last completed-reading clock recorded below is 17:47:50 UTC. This is a source-and-mathematics intake, not a new independent review ticket for the peer manuscripts and not a new theorem manuscript. The writer's earlier own OL/WB/NC/AF and other roles remain distinct. No peer or own frozen text was changed, no checker was run, and no remote object or publication was written for this intake.

## 1. Actual source checkpoint and reading

The GitHub plugin returned the complete tree of commit 6dac5891cba42671a1aafedbe3554fd3e10e3924: 4,926 entries, truncated=false. Every path below was located in that tree before or alongside its actual blob fetch. P335 denotes research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/; P333 denotes research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/. Byte counts are UTF-8 and line counts are literal LF.

| Body, read in full | Actual Git blob | Bytes / LF | SHA-256 |
|---|---|---:|---|
| RC, P335 original-component-riesz-capacity.md | f69e616b5f9132d285a33df8bd3cc67958c647dd | 16021 / 251 | 14d38bba92010b8840d4bf2ddeedd5c7ce51a0b39abd4e94099b25118a88772f |
| RC complete review, P335 review-original-component-riesz-capacity.md | 0e5e9bbbb8181a5274ac16a090f65953da14a21d | 9339 / 168 | 0b97be727e8a83e3a28889f3173bde16d9cc65cae7e169c25ba78d55b08ee090 |
| SH, P335 source-extinction-sq-horizon.md | d8f6cd6fddcdf01bb5c5e33ff2ecb196f3147a2a | 7890 / 190 | 744e28f9d211bec222ee56ec4d2cf1dbb1a5d580a4f526ac21f29cc64b1b42e2 |
| SH complete review, P335 review-source-extinction-sq-horizon.md | d5cc1fa4c6cafd18691cf1c91b0fc32392b33c0e | 13078 / 111 | 20973d299c9503f02e2d9a888dc50e4e982c6fa05889921e7111eb06fddd7b0d |
| ES, P335 source-extinction-pairing-separation.md | 4a1be4ba84f75a622f75e97221bc2bc19768674a | 15443 / 304 | 747423b7d7a5b0bb23a84773360f56cbf6713eab0f66fecd58ee05bbc25e0cb8 |
| ES complete review, P335 review-source-extinction-pairing-separation.md | f3edd54aff8e86269e75e93bced2f06ad5a65f1f | 14830 / 276 | 2091c62eb8e3f12a4d78df14fb04aa330ad54aeb7a23f37ff691b6b2759dbb93 |
| Older OE, P333 record-scale-occupied-energy.md | f6baaca18bf2b7159fca03ac3fe4b31ac9e5527d | 20716 / 297 | 48a484b479d04f8e34ab3583ae5bfbb758fb9053df11f0818a6f087f7006c986 |

All six new bodies were read without omitted middle sections. RC's review expressly binds the final f69e... author body, distinguishing its old 15,926-byte frozen body and the later status-only replacement. I checked its stated final identity against the actually fetched main; I did not obtain and independently reverse-replay the old author body for this intake. SH and ES reviews bind their displayed current mathematical bodies. Their PASS labels are not substitutes for the calculations summarized below.

The preceding same-session frontier intake had fully read plain-pro ME, ns-marked-extinction-localization.md, blob f11045beddaf1d943b3d9d513d5c3c92d28e0863 (24,179 B /356 LF; SHA256 d030bd204397f08a4d59e4a08c5986859a78fa5f49aaff20aa220757783ba53a), and the complete P23 joint review e7fb7e01ec6e2609a7018e42b88c36af1bd2b7c0 (34,747 B /257 LF; SHA256 63518c71050d490eda156e6be5195afbcb1512ecb7ffdc5971ed015ffd9da675). Their unchanged objects were located again in this checkpoint. That preceding reading is retained, not described as another fresh full read here.

Earlier MP preparation had fully read DE main17865c6a8961b1b8f948e45893af0626473bb3e1 and its review, and SR main4ea05ef25c6de8851f465e191bbe4da0d314fa91 and review110e760180c68a8ea3babbb2f7f0b031873f6563. The relevant complete-record, two-visit, original-law, SQ and Gaussian comparisons remain adopted at those recorded scopes. I did not newly read the P22 SE/KS bodies, RC's source JSON, the ES checker or output, or the primary critical-current/MMS/SQ ancestor papers in this intake. No numerical replay is claimed.

## 2. RC supplies a genuine positive event for the original augmented component

RC fixes the original full Gaussian source w, V=w^T G w, lambda=(G*w)(0), q=w/lambda, and the original ordered pair-source-plus-independent-vacuum law Q. Its C is the complete positive-union component, including even attachments and repeated physical roots. The observation cube B_R changes only the tested occupation measure, not the endpoint source law.

For mu_i=q_i 1{i in C intersect B_R}, old exact visitation and second-moment inputs give
E m>=a>0 and E m^2<=2, uniformly all real R>=1. Indeed
E m=(lambda V)^(-1)sum_{B_R} w_i F_i^2
>=W^(-1)sum_{B_R}w_i^3,
using the old cosh lower bound F_i>=lambda w_i and V<=lambda W.
Thus Q(m>=a/2)>=p0=a^2/8. The diagonal endpoint channels are retained throughout.

On the fixed SQ list, the original local covariance envelope is
G(i-j)<=C lambda R^(-3/2)(1+|i-j|_infinity)^(-3/2)
for i,j in B_R, including equality of the sites. With
I_s=R^s sum mu_i mu_j(1+|i-j|_infinity)^(-s),
the two-visit estimate yields
E I_s<=C R^(s-3/2)sum_{r=0}^{2R}(r+1)^(1/2-s).
Consequently E I_s<=K_s for 0<s<3/2 and E I_(3/2)<=K_*log(2+R). The origin shell is included.

Intersect the mass event with I_s<=2K_s/p0. Markov costs at most p0/2, independently of any correlation between the events. The probability measure mu/m then has lattice-kernel energy at most 8K_s/(a^2p0 R^s). This verifies RC14's actual positive event
Q(Cap_s(C intersect B_R)>=c_s R^s)>=p0/2.
At s=3/2 the lower bound becomes cR^(3/2)/log(2+R).
The variational kernel is explicitly (1+distance)^(-s); it is not the unregularized continuum kernel on atomic measures. No positive-semidefiniteness of this particular Riesz kernel is needed for the displayed probability-simplex definition.

The same sample event implies all covering-number bounds
N_ell(C intersect B_R)>=c_s R^s/(1+ell)^s, 1<=ell<=R,
by disjointizing any cover and applying sum blockmass^2>=1/N.
No union bound over ell or limit-set construction is required.

For the actual prediction kernel K^F(i,j)=VG(i-j)/(F_i F_j),
the original two-visit bound cancels all F_i F_j and V:
E sum mu_i mu_j K^F(i,j)
<=2 lambda^(-2)sum_{i,j in B_R}w_iw_jG(i-j)^2
=:mathfrak B_R<=C log(2+R).
The same argument gives fixed positive probability of Cap_R^F>=c/mathfrak B_R, hence c/log R. This is the nonnegative-coefficient Rayleigh capacity, bounded above by fresh-spin posterior prediction energy divided by V. It is not equality with all signed optimal regression.

These claims have valid directions and normalizations under their declared inputs. They have no Binder-vanishing premise. They nevertheless concern C, and S subset C gives Cap(S)<=Cap(C), not the reverse. The actual-kernel result also retains its endpoint logarithm. Even a constant lower bound for the larger C would not itself create a first-color native information witness.

## 3. Older OE already contains the energy input

The complete new reread of OE matters for attribution. It uses exactly the same original Q and SQ list, but its global measure is
mu_R^OE=chi_R^(-1)sum_{i in C}w_i delta_{i/R}.
RC's measure is the restriction to B_R of (chi_R/lambda_R)mu_R^OE. The ratio lambda_R/chi_R is bounded above and below on the adopted source scales. Moreover OE10's mesh-regularized kernel is exactly
(R^(-1)+|(i-j)/R|_infinity)^(-s)
=R^s(1+|i-j|_infinity)^(-s).

Therefore OE11--12 already provide the same subcritical energy estimate, on the larger global occupied measure, as well as the available O(log R) endpoint budget. Old OL/OE16 and SR supply local positive mass; OE9 or DE supplies the needed mass second moment. RC14 is an explicit finite-radius capacity consequence obtained by adding Paley--Zygmund, Markov and the normalized occupation test measure to those old budgets. It should not be described as a new energy theorem or the first original-law spatial positive quantity.

Similarly OE18 gives the actual normalized covariance envelope, and its endpoint energy budget plus local mass reproduces the c/log R prediction-capacity scale. RC19 is a useful exact presentation of the F_i F_j cancellation, but the general Rayleigh/bubble mechanism is also expressly credited by RC to earlier capacity sources. RC's listed source table omits OE; this intake will cite both instead of modifying a peer file or making an unbounded novelty assertion.

The principal unresolved distinction in OE19--20 remains unchanged: a positive-probability native, critical-order 3/2-energy test is a sufficient physical route, whereas proved subcritical energy of the augmented C is weaker in both the random set and the energy order.

## 4. SH now publishes the same-SQ sublinear horizon corollary

The new SH5 is exactly the deterministic shell-sum consequence previously reported in this session as a direct ME28+QT observation. It is now a published peer statement, not a new manuscript to reproduce here:
E_mu X_1^{<=n}/V
<=C[((n+1)/R)^(3/2)+((n+1)/R)^3],
1<=n<=R on the same fixed SQ list.

The proof preserves ME's actual original nominal two-parity exploration and source response. The factor chi_(2n)/lambda_R in ME28 is bounded by summing the local SQ envelope, including r=0. No changed-source history is relabeled as an original history. Thus n_R=o(R) gives vanishing early response, without a defect assumption. It is a restriction to SQ, not an improvement of ME's all-real-scale quantifier.

If delta_R->0 on a subsequence of that SQ, the exact total response
m_R=E X_1/V=2-2delta_R+l_R tends to two. The selected-query probability is
hatmu_1(d beta,j)=L_(1,j-1)(beta)mu(d beta)/(V m_R),
1<=j<=tau(beta). Hence SH7 excludes small j/R in this explicitly response-weighted law. It does not give a positive lower bound for the unweighted Q probability of a long stopping time. It also permits j/R to escape to infinity.

## 5. ES resolves the positive extinction mass into the wrong pairing sector

ES retains the distinction between two actual four-mark laws. Q4 has ordered source density
w_aw_bw_xw_y G_abxy/(cV^2), c=3-2delta,
with currents (abxy,0), while Q_ab|xy has density ww ww G_abG_xy/V^2 and currents (ab,xy). The nominal killed query algorithm on Q4 still starts from charges (ab,0), not the actual four-source boundary.

Let A4 be all four physical marks in one complete positive component, and E require a connected to b and x connected to y. Under total-record switching only,
Q4(E)=1/c, Q4(A4)=delta/c and Q_ab|xy(A4)=delta.
Repeated marks are counted physically, so the sum of the three pairing indicators is 1+2 1_A4. None of this switching is applied directly to the colored killing event K.

The important extra statement beyond ME's four-mark marginal is the deterministic decomposition
K=E^c disjoint-union (K intersect A4).
A normal stop reveals a first-color odd a--b path, hence E. On E\A4, every nominal charged vertex and queried positive edge stays in the a,b component; the separate x--y positive path remains unqueried and can be toggled as a feasible remaining-graph completion. It need not belong to one fixed color. Therefore killing inside E is possible only on A4. Finite termination and the adopted fixed-R critical termination complete the partition.

The exact first-killing normalizer is
Q4(K)=E_mu X_1/(cV)=(2-2delta+l)/c.
Subtracting Q4(E^c)=(2-2delta)/c gives
Q4(K intersect A4)=l/c,
and, for delta<1,
TV(Q4(.|K),Q4(.|E^c))
=Q4(A4|K)=l/(2-2delta+l).
This is a comparison on the same complete colored experiment. It is not a claim that switching preserves the colored query history. On a putative delta->0 branch, Q4(K)->2/3 while the collision fraction tends to zero. The positive response is therefore not by itself a new positive original collision/native input.

ES13 further gives
hatmu_1{L_1/L_2<=L}<=L l/(2-2delta+l)<=L delta/(2-2delta+l).
It controls a response-weighted selected bridge and includes the infinite-ratio convention. Combined with SH on that same weighted probability, most response can be both late and highly amplified. This still supplies no comparison to unweighted original native records.

ES's complete review explicitly records its later discovery of earlier plain-pro P23 ME10--12a and ME17. That old work already gave the asymptotic alternative-pairing explanation at the four-mark marginal level. The complete-colored-sector identity and exact conditional TV value are the additional scope of ES. This distinction is retained here.

## 6. Consequence for the current research direction

The new capacity manuscript is a correct explicit positive-event packaging of original augmented energy and mass inputs. It does not remove the one-color native gap or the critical-energy logarithm. The new extinction manuscripts make an apparent positive response route more precise, but also identify its law-changing amplification and alternative-pairing obstruction. None of these sources pays the original native floor, a positive Binder amplitude, or the full conformal-limit goal.

A prospective use must supply an additional original-law estimate, such as a lower transfer of a low-energy test measure from C to the first-color marked odd component, or an independent response-to-native comparison that retains its true source normalizers. No such estimate is proved by this intake. The previously published AF fiber obstructions forbid replacing it with a uniform assertion for every total-support record. No new theorem or numerical search is claimed here.

This complete intake remains a memory-only read-only artifact. QH's separately authorized one-object save was completed before this intake, and that authority ended; it supplies no authorization to store this report or to alter any repository or Forum object.
