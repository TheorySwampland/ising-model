# Independent full review: original component-predictable damping

**Unit:** Ising 3.3.5. **Natural batch:** 69.
**Reviewer:** `/root/resume_slp_reception`.
**Reviewed authors:** `/root` and `/root/resume_cdf_reception`.
**Decision:** **PASS** for all frozen CP1–24 and every unnumbered finite,
conditional, limiting, degeneracy, priority and unpaid-boundary statement.
**Required mathematical corrections: 0. Required source corrections: 0.**
There are no blockers or candidate patches. This is **one new complete
nonauthor, nonblind CPD mathematical review**. Author votes and transferred
old votes are zero. Actual author acceptance of this review is pending.
The original critical three-dimensional non-Gaussian conformal limit is **OPEN**.

## 1. Independence, exact scope and actual reading

I did not form, derive, edit or read the CPD candidate before its frozen
review assignment. My first CPD reading followed my completed batch67
publication handoff. This is a same-team, nonblind review. I authored the
accepted MCS input and STPL, previously reviewed RSC2 and CKG, and checked
CEA publication with zero new mathematical votes. These relationships are
disclosed; neither blindness nor independence from the entire research topic
is claimed. MCS is an accepted premise, not independently recertified by one
of its authors. Its old review vote is not a CPD vote.

The exact frozen main is 15,653 B / 377 LF, SHA256
`54eabc9fc4095778fea6bbe35d8771b85379a6fc48a8d7b29934335b4ffa0737`.
The exact source is 13,582 B / 182 LF, SHA256
`5c5b686a8f78effbd027f9d43a7c56fe422d45e612ec23b568e898676861e919`.
The freeze is 3,759 B / 113 LF, SHA256
`47194eb64ee84c18e56dbf40a51509ac5609f7355d9711edcb685a5c98111a60`.
All three were actually read FULL after the assignment. Main ranges 1–205
and 206–377 were read in `678029` and `7ddd9d`; source182 in `c61c4c`;
freeze113 in `800103`. The actual formation gate138 was read FULL in `f86c9f`,
and root's author-reading control37 in `c2df8d`. All credited outputs were
untruncated. Root's reading remains root's reading, with zero independent votes.

For the direct mathematics I freshly reread the full original MCS main462,
ranges 1–235 and 236–462 in `9fc767` and `9c7833`. CPD only uses its original
finite experiment, complete-current/once-Gram identities and likelihood SDE,
not the stopped estimate as an unstopped estimate. Other MCS objects were
checked through actual declared byte descriptors and selected original gate
fields. Earlier actual reads remain historical; this review does not claim a
new FULL read of all ancestor JSON, in particular MCS review evidence745.
AGENTS31 and the original problem20 were already actually read earlier in this
same session. AGENTS2 was never read.

## 2. CP1–4: unchanged experiment and genuine original Gram law

The finite graph, finite nonnegative couplings, free boundary, zero field,
full nonnegative source and all original finite rates are retained.
The condition q_i F_i <= w_i is the original one. No extra observation spectral
cap or deletion of source-free observation coordinates is imposed.
The posterior means are functions of the one actual output O_t = t s + B_t.
Innovation W is Brownian in the usual output filtration; it is not raw noise.
The complement posterior comes from the induced complement prior, extended
by zero on the deleted component, exactly as in MCS3 and MCS6–7.

MCS4 supplies the normalized complete-current law and original tensor identity.
Retaining physical components as subsets aggregates the integer current counts
without discarding their weights. There are finitely many subsets and roots,
so the original Pi0 sum is finite even though an individual current count is
unbounded. Both physical marks, positive even counts, ordered repetitions and
all physical diagonals remain included. No new per-channel normalization is
used on a raw zero channel.

Entrywise nonnegativity of B_C^0, with diagonal q_i 1_{i in C}, gives
< B_C^0, B_D^0 > >= q_k^2 for every supported active-root pair. This proves
positive g, positive T0 and m_CD >= 2 q_k > 0 there. It does not assert that
B_C^0 is positive semidefinite. Summing the single original Gram factor gives
exactly T0, so Pi0 is a deterministic probability measure fixed before output.
No independence of C and D under this measure is assumed. If there is no
active root, the raw weighted tensor is zero and the normalized process is
not formed. This is the correct degenerate convention.

## 3. CP5–7: predictable finite damping and exact common-path square

Fix one deterministic p > 1 and a = 4p−1. Finite partition functions make
all score differences smooth. Therefore y_C is continuous adapted, and
b_C = (a y_C−M_C)_+ is continuous adapted and predictable. Its integral D_C
is nonnegative, continuous and absolutely continuous. The elementary bound
|d_C,i| <= 2 sqrt(q_i) gives y_C <= 4 q_sum and b_C <= 4 a q_sum.
These are finite-model bounds for legality, not a uniform fee charged later.
There is no Itô differentiation of the positive part; D_C is integrated first,
so no local-time term appears.

The ratio R_C is positive, and hence A_C = R_C^2 exp(−D_C) and
Z_CD = A_C A_D are strictly positive at every finite time. The same component
gets the same A_C in every pair and root. Expanding the Hilbert–Schmidt square
of the finite sum E_Qk[A_C B_C^0] gives the two Qk sums with exactly one g.
Multiplication by 4 f_k^2/T0 proves CP7 pathwise. This uses the common actual
path and deterministic original weights; it does not factor random outputs.
It follows that G_p is continuous adapted, G_p(0)=1 and G_p(t)>0 at finite t.
No uniform positive lower comparison or positive infinite-time limit follows.

This construction uses no killing time or first-positive-return claim.
The accepted MCS distinction between the naive time-zero hit and its positive
return is not silently reused: CPD is a different continuous regularization.
Its optional-sampling stopping times below are ordinary bounded stopping times
of the stated usual filtration.

## 4. CP8–11: independent hand calculation of the exact drift

MCS7 gives dR_C/R_C = −M_C dt/2 − d_C·dW on the original output law.
For K = R_C^2 R_D^2, the product rule gives

dK/K = (−m + Y + 4h) dt − 2(d_C+d_D)·dW,

where Y=y_C+y_D and h=d_C·d_D. Taking a real positive power r adds
2r(r−1)(Y+2h) to r times this drift. Thus the coefficients are
−rm + r(2r−1)Y + 4r^2 h. Multiplication by exp[−r(D_C+D_D)]
subtracts r(b_C+b_D) and adds no quadratic covariation. This is exactly CP9.
The common-noise cross term is retained. Using 2h <= Y only now gives
r[−m+(4r−1)Y−b_C−b_D].

To verify CP10 without losing its stronger fee, put L=max(M,ay)=M+(ay−M)_+.
For 1 <= r <= p, 4r−1 is positive and y <= L/a. Therefore

L−(4r−1)y >= [1−(4r−1)/a] L = 4(p−r)L/a.

This proves both displayed inequalities, including M=0 or y=0. On ay>=M,
L=ay and the first inequality is equality. At y=M/a the mass-only inequality
is attained. At r=p the large-y bound is zero, as stated. Applying this to
the two components proves CP11 with alpha_r=4r(p−r)/(4p−1), including both
endpoints r=1 and r=p. Neither an unproved correlation sign nor a PSD matrix
assumption is needed.

The exponential compensators in CP11 cancel respectively alpha_r(m+b_C+b_D)
and alpha_r m from the drift, leaving nonpositive drift. On finite intervals
the compensators and coefficients are locally finite and predictable, so the
resulting positive continuous processes are local supermartingales. Localization
and conditional Fatou give true nonnegative supermartingales with integrable
initial value one. This is the standard nonnegative local-supermartingale
argument, not a claim of uniform integrability at infinite time. A numerical
Novikov bound is neither required nor substituted for the final budget.

## 5. CP12–15: conditional pair restart and whole-Gram supermartingale

Apply the supermartingale property to e^{alpha_r m t} Z_CD(t)^r at deterministic
s<=t and divide by its positive F_s-measurable factor. This yields CP12.
For bounded S<=T, optional sampling of the process with the full compensator
and division by the corresponding F_S factor yields CP13 exactly. The random
D_C(S) and D_D(S) are retained; they are not reset. No new independent future
experiment, deleted posterior or resampled current pair is introduced.

At r=p, alpha_p=0, so each pair Z_CD^p is a true nonnegative supermartingale.
For a finite deterministic probability vector Pi0, the conditional Lp triangle
inequality gives

(E[(sum Pi0 Z_CD(t))^p | F_s])^{1/p}
<= sum Pi0 (E[Z_CD(t)^p | F_s])^{1/p}
<= sum Pi0 Z_CD(s).

Each conditional moment is finite by the preceding pair bound. Taking p-th
powers proves that G_p^p itself is a supermartingale, rather than only bounding
it by the different mixture sum Pi0 Z_CD(s)^p. Continuity, nonnegativity and
initial value one are already proved. Bounded optional sampling then gives
CP15. This argument is valid for noninteger p>1 and never changes Pi0 into an
output-dependent posterior law. No matrix PSD assumption enters the scalar
conditional Minkowski step.

## 6. CP16–17: restart maxima, infinite horizon and all 0<r<p

For bounded S and a fixed positive threshold, stop G_p^p at its first subsequent
hit or S+N. The nonnegative terminal value and bounded optional sampling bound
the conditional hitting probability by G_p(S)^p/u^p, with the trivial bound
one. S+N is bounded even when S is random. For strict exceedance, continuity
ensures a finite hit. Increasing N exhausts finite times; lower positive
thresholds increasing to u then capture the event that the supremum equals u
only in the limit. This validates the non-strict event in CP16. No terminal
value at infinity or uniform-integrability assertion is needed.

F_S-measurable positive thresholds follow by simple conditional approximation;
the process after S is not restarted at zero. Conditional layer-cake integration
of min(1,G_p(S)^p/u^p) gives precisely p G_p(S)^r/(p−r).
Finite-time positivity makes G_p(S)>0; the same calculation would also handle
zero by its limiting convention. The layer-cake proof allows every 0<r<p,
including r<1, despite the separate drift proof's restriction 1<=r<=p.
The constants at S=0 and p=2,r=1 follow immediately. The manuscript does not
claim the divergent endpoint r=p integral is finite. Changing p changes the
component damping and hence changes the process, so different p estimates are
not a higher-moment assertion about a single fixed regularizer.

## 7. CP18–21: mass hierarchy and the joint damping-rate payment

At r=1, gamma=4(p−1)/(4p−1)>0. The exact drift of each Z_CD is bounded by
−gamma(m+b_C+b_D)Z_CD. Multiply by deterministic m^j and sum with the finite
original Pi0 weights. Adding gamma times the accumulated H_{j+1}+B_j cancels
that upper drift. The result is a continuous local supermartingale whose two
displayed summands are nonnegative. Its finite initial value H_j(0) makes the
nonnegative-local-to-true argument applicable. Finite-model higher initial mass
moments are used only for this statement; no uniform bound on H_j(0), j>0,
is asserted. The finite sum justifies the martingale-part combination.

Bounded optional sampling gives the inequality with the full accumulated
integral. The integral accumulated before S is F_S-measurable and integrable,
so subtracting it proves CP20 with integral from S to T. For j=0,S=0 the initial
value is one. Drop the nonnegative terminal G_p(T), and increase deterministic
T to infinity. The integrands are nonnegative, so monotone convergence yields
the single combined fee 1/gamma. It is not a sum of two separately charged fees.

For each component M_C+b_C=max(M_C,a y_C)>=a y_C. Consequently
m+b_C+b_D>=a(y_C+y_D), and dividing the combined fee by a gives the stated
score fee 1/[4(p−1)]. At p=2 these are 7/4 and 1/4; the maximum first-moment
fee is 2. Each constant concerns the explicitly damped, original-weighted
process and is independent of q_sum. No new law, second Gram factor or hidden
total-observation-mass payment has appeared.

## 8. CP22: exactly the restricted minimality statement

For the supported diagonal D=C, Y=2y_C, h=y_C, m=2M_C and the damping sum is
2 delta_C. Substitute these in the exact exponent-p drift and divide by p:
it becomes 2[(4p−1)y_C−M_C−delta_C]. A nonnegative instantaneous component rate
making this diagonal drift nonpositive must therefore be at least
[(4p−1)y_C−M_C]_+. CP5 attains that pointwise minimum. Diagonal pairs remain
in the original support, so this criterion is substantive. It is precisely
an instantaneous diagonal drift criterion; it proves neither optimality among
nonlocal path regularizers nor a sharp original research-budget constant.

## 9. CP23–24: exact unpaid original correction and all boundaries

All D_C are nonnegative and all K_CD are positive at finite times. Thus
U−G_p=sum Pi0 K_CD(1−exp[−D_C−D_D]) is exactly nonnegative. Absolute continuity
of D_C+D_D gives 1−exp[−D_C(t)−D_D(t)] as the integral of
exp[−D_C(v)−D_D(v)](b_C(v)+b_D(v)). The factor multiplying this integral is
K_CD(t), not K_CD(v). The finite sum and nonnegative integrand permit exchanging
sum and integral. Since K_CD(v)>0, the second line of CP24 follows exactly by
multiplying Z_CD(v) by K_CD(t)/K_CD(v).

CP21 pays only the regularized rate insertion; no assertion established here
controls its additional future likelihood ratio. Neither the future ratio nor
the original undamped defect may be dropped. The proof consequently gives no
original undamped-process supermartingale, original positive-time exit fee,
moving signed Hessian/nonlinear remainder or full critical3D limit. It also
makes no false deterministic endpoint-density or independent-output reduction.
At a deterministic time the original Gaussian denominator from MCS remains
p_t^{-3}; path damping has not supplied a new normalized endpoint density.

Time zero gives R=1, D=0, Z=1, G_p=1 and defect zero. Empty complement or zero
coordinates cause no division by a score or mass. The scalar inequalities cover
zero mass as algebra, while supported active pairs have strictly positive mass.
If no active root exists, the raw tensor convention replaces the undefined
normalization. Infinite horizons occur only through the proved nonnegative
limits. All finite-path positivity and continuity claims are consistent with
the absence of a uniform lower comparison or infinite-volume conclusion.

## 10. Direct source verification, protection and finalization

I wrote and ran only my own administrative byte/JSON/path/hash checker via
`uv run python`. It reopens the actual direct objects and original carrier nodes;
it does not execute the received formation helper. The 11 direct identities,
8 selected original binding nodes, source12/freeze2/formation4/root-reading1
current identity nodes all match every declared standard field. The actual
original MCS acceptance fields match the frozen source, and root's control
binds the actual CPD main. Declared-fields arrays are names, including path,
not dictionaries of field values. The prescribed eight-route digest and
11-object protection digest reproduce exactly. The original formation14
protection digest also reproduces; adding its gate protects 15 actual objects.
No unrelated ancestor JSON is recursively replayed.

This source verification is separate from the hand mathematics above. The
frozen three and all predecessors are unchanged. Root and writing-author reads
are attributed to their actual controls; their votes remain zero. Saved
pending fields are historical. The actual formation gate and root's delivery
close the formation readback chronology without editing those fields.

My review and evidence are new objects. After saving them I will actually read
both final versions FULL and run a fresh protection/descriptor gate. A separate
external handoff will record those completed reads and final bytes, without
pretending this save-time sentence already records a later read. Actual CPD
author acceptance and publication remain pending; I sign neither for root nor
for the writing author. **One new CPD nonauthor mathematical vote; original goal OPEN.**
