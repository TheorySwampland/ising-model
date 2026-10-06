# Independent review of the positive-field singleton response note

Date: 2026-10-06. Reviewer: reflected-multipoint subtask, independent of the source-multiplicity author. **Verdict: accept the finite four-replica signs, the repeated-ghost degree-six identity, and the precisely specified finite cone separation.** They do not prove or refute the desired Ising singleton–product inequality.

## 1. Frozen object and review scope

The reviewed final object is [positive-field-singleton-response.md](positive-field-singleton-response.md), 26,050 bytes, SHA256 \(\mathtt{b07b6957d484dbb5411e8167183afa05b7eb0a5965aabdeed6bcdc293deef5ac}\), Git blob \(\mathtt{2c61d53de3ea2c0a06a18781978b7428a251ef20}\). The author corrected the marked-occurrence convention, the applicability of the cumulant transformation to arbitrary row indices, and the precise source-access statement before this final freeze. This review does not modify that file or any earlier frozen proof, checker, or report.

The main independent audit covers §§1–5. It checks the finite spin algebra, the 16-point rotated reference law, the full sign hypotheses, the repeated \(v\)-slot coefficients, and the separating functional. Sections 4–5 of this review give a direct analytic proof of the complete separator, independent of running the embedded expansion code. The root separately reported one exact replay of the author's embedded Fraction checker: all 25 displayed rows agreed, the target value was \(-4\), and the frozen file's bytes were unchanged. No checker was rerun and no new Ising-graph enumeration was performed for this review.

The historical publication information for Ellis–Monroe, *A simple proof of the GHS and further inequalities*, CMP 41 (1975), 33–38, was independently checked against the [publisher's DOI page](https://link.springer.com/article/10.1007/BF01608545). The publisher PDF request redirected to the subscription preview, and an original PDF was not obtained. Thus the adoption here rests on the complete finite-spin proof in the reviewed note, independently verified below. It does not rest on reconstructing a missing sign or matrix from the available transcription. The broader literature audit and immutable peer pins in the author's §§6–7 were separately handled by the root; this review does not silently certify an unread primary theorem in those sections.

## 2. The rotated sign proof has the required hypotheses

Let \(H\) be the orthogonal matrix in the author's Eq. (7), and let \(X=H\sigma\) for four independent unbiased spins at one site. The sixteen equiprobable values split into eight points \(\pm2e_r\) and eight vectors in \(\{-1,1\}^4\) with coordinate product \(-1\). This can also be seen directly: the original configurations proportional to rows of \(2H\) give the axis points, and the eight remaining configurations give the signed corner points.

For the one-site reference moment of \(\prod_r(X^r)^{n_r}\):

* If all exponents are even, every nonzero summand is nonnegative.
* If all exponents are odd, the axis contributions vanish and every corner contributes \(-1\), giving exactly \(-1/2\).
* In every other parity pattern, the reference expectation is zero. The corner sum is a character sum on the product-\(-1\) subgroup coset; any possible axis contribution also cancels between its two signs.

After rotation, the four-replica exponent is

\[
\sum_{xy}J_{xy}\sum_{r=0}^3X_x^rX_y^r
+2\sum_xh_xX_x^0.
\tag{R1}
\]

Every Taylor coefficient is nonnegative under the explicit assumptions \(J_{xy}\ge0\) and \(h_x\ge0\). The graph is finite and the rotated variables are bounded, so the Taylor expansion with an inserted finite monomial is absolutely summable. Termwise factorization over reference sites is justified.

In each nonzero term, let \(k\) be the number of sites whose four local exponents are all odd. Its sign is \((-1)^k\). Bond factors change the total degree of their row by two, while field factors affect only row zero. Hence the total inserted parities in rows \(1,2,3\) must all equal \(k\bmod2\). Their common even parity gives a nonnegative expectation, their common odd parity gives a nonpositive expectation, and unequal parities force zero. At zero field the same condition also includes row zero. The four-replica partition function is positive and does not change the sign.

This establishes exactly the author's Eq. (10). It allows unequal couplings, nonnegative site-dependent fields, repeated insertion sites, and repeated row indices. It never declares the rotated components independent. The extension from a uniform field to arbitrary nonnegative site fields follows from the same argument, since only the signs of the coefficients \((2h_x)^\ell/\ell!\) are used.

The finite conditional ghost identity and the cumulant expansion in the author's Eqs. (3)–(6) also check out. In particular, all even spin moments are unchanged by conditioning the new ghost to \(+1\); each odd moment acquires one ghost insertion. The target remains

\[
T=D_4(u,a,b,c)-G_{uv}D_4(v,a,b,c).
\tag{R2}
\]

This is not automatically a nonnegative quadratic form.

## 3. The fourth- and sixth-order coefficients

The cumulant transformation holds for arbitrary row indices:

\[
\kappa_j(X_{x_1}^{r_1},\ldots,X_{x_j}^{r_j})
=\left(\sum_{\ell=1}^4\prod_{t=1}^jH_{r_t\ell}\right)
\kappa_j(\sigma_{x_1},\ldots,\sigma_{x_j}).
\tag{R3}
\]

Independence of the original replicas kills mixed-replica cumulants, and multilinearity gives the remaining coefficient. For the four distinct rows the fourth-order coefficient is \(1/4\); for rows \(1,2,3\) the third-order coefficient is \(1/2\). Since the row-zero mean is \(2m_u\), the degree-four moment is precisely

\[
\langle X_u^0X_a^1X_b^2X_c^3\rangle
=\frac14\kappa_{4,h}(u,a,b,c)
+m_u\kappa_{3,h}(a,b,c).
\tag{R4}
\]

Thus averaging the three port choices gives the coefficient \(4/3\) in the author's Eq. (14). It does not give the required coefficient one.

For the repeated-ghost calculation, retain four marked occurrences \(A=(u,a,b,c)\), even when physical labels coincide. Write

\[
D=D_4(A),\qquad
d_i=G_{iv}D_4(v,A\setminus i),\qquad S=\sum_{i\in A}d_i.
\]

A field \(s\) at \(v\) in a zero-field model changes each odd moment by the factor \(t=\tanh s\) and one \(v\)-insertion, while leaving each even moment unchanged. Expanding the fourth cumulant gives

\[
\kappa_{4,s\delta_v}(A)
=-D+t^2S-6t^4\prod_{i\in A}G_{iv}.
\tag{R5}
\]

The coefficient of \(t^2\) can be checked without omitting any partition:

\[
-\sum_{i\in A}G_{iv}g(v(A\setminus i))
+2\sum_{\{i,j\}\subset A}G_{ij}G_{kv}G_{\ell v},
\qquad \{k,\ell\}=A\setminus\{i,j\}.
\]

Each triple product appears twice in \(\sum_i d_i\), proving that this coefficient is \(S\). Two field derivatives at zero give

\[
\kappa_{6,0}(u,a,b,c,v,v)=2S.
\tag{R6}
\]

Repeated labels in this formula remain repeated cumulant slots; only products of spins use \(\sigma_v^2=1\).

Assign the four distinct rows to \(A\), and give both \(v\)-slots the row of \(i\). All six rotated variables are centered. Their moment-cumulant expansion has the following nonzero contributions:

| Partition type | Contribution |
| --- | --- |
| One six-slot cumulant | \((1/16)(2S)=S/8\) |
| Pair the two \(v\)-slots | \(-D/4\), since \(\operatorname{Var}(X_v^r)=1\) at zero field |
| Pair \(i\) with one \(v\)-slot | Two terms \(-d_i/4\), totaling \(-d_i/2\) |
| Three pairs | Zero: the other three rows occur once each |

Every other fourth-plus-second partition has a cross-row covariance and vanishes. Thus

\[
\left\langle X_u^0X_a^1X_b^2X_c^3
(X_v^{r(i)})^2\right\rangle
=-\frac D4+\frac{S-4d_i}{8}.
\tag{R7}
\]

Its row multiplicities are \(3,1,1,1\), so the sign proved in §2 is nonpositive. This establishes the author's Eqs. (16), (19), and (20), with all constants accounted for. In particular, \((X_v^r)^2\) cannot be replaced by one: it is a genuine rotated square with possible values \(0,1,4\).

## 4. Independent analytic verification of the separating functional

For this section the physical symbols \(u,a,b,c,v\) are distinct, exactly as in the author's finite cone. Distinguish the two occurrences of \(v\) as slots \(v_1,v_2\), while retaining their equal physical label. Put

\[
b_{ij\mid k\ell}=G_{ij}G_{k\ell},\qquad
t_{ij}=G_{ij}G_{kv}G_{\ell v},\qquad
z_i=G_{iv}g(v(A\setminus i)),
\tag{R8}
\]

where \(\{k,\ell\}=A\setminus\{i,j\}\). The formal moment space has the fourteen monomials

\[
g(A),\qquad
\{b_{ij\mid k\ell}\}_{3\ {\rm pairings}},\qquad
\{t_{ij}\}_{6\ {\rm pairs}},\qquad
\{z_i\}_{4\ {\rm slots}}.
\]

Every replica expansion lies in their span: the six slots have four singly occurring physical labels and one doubly occurring label, and each surviving replica factor has even source parity after cancellation. The possibilities are one four-spin moment, two two-spin moments, three two-spin moments, or a four-spin moment times one two-spin moment. They give exactly the displayed fourteen formal monomials.

Let \(\mathscr L\) be the author's functional. In this notation it gives value two to

\[
g(A),\quad b_{ua\mid bc},\quad
t_{ub},\quad t_{ab},\quad t_{uc},\quad t_{ac},
\]

and zero to the other eight basis monomials. Directly,

\[
\mathscr L(D)=0,\qquad
\mathscr L(d_i)=4\quad(i\in A),\qquad
\mathscr L(S)=16.
\tag{R9}
\]

In particular, \(\mathscr L(T)=0-4=-4\), as claimed. This use of \(\mathscr L\) is linear on complete monomials; it does not multiply assigned values of separate correlations.

### A six-slot combinatorial formula

On the six marked slots, define the distinguished matching

\[
F=\{\{u,a\},\{b,c\},\{v_1,v_2\}\},
\]

and let \(E\) be the edge set of \(K_6\) with these three edges removed. Thus \(E\) is the complete tripartite graph with parts \(\{u,a\}\), \(\{b,c\}\), and \(\{v_1,v_2\}\). Let \(\mathcal M\) consist of \(F\) itself and the eight perfect matchings using only edges of \(E\).

For any row assignment \(r\) retained by the author's Eq. (22), let \(N_E(r)\) count the edges of \(E\) whose endpoints carry the same row. Let \(N_{\mathcal M}(r)\) count the matchings in \(\mathcal M\) whose three pairs each carry equal rows. Then

\[
\boxed{
\mathscr L(\langle M_r\rangle)
=2-N_E(r)+2N_{\mathcal M}(r).
}
\tag{R10}
\]

Here is a direct derivation. The rows of \(2H\) are the four characters of the Klein group. The retained global row parity is exactly the condition that the product of all six row characters is trivial. Consequently the six-cumulant coefficient is \(1/16\). A same-row pair leaves a trivial product for the remaining four rows, whose fourth-cumulant coefficient is \(1/4\). Cross-row pairs have zero covariance. Hence the six-variable moment consists of the full sixth cumulant, every same-row pair times the remaining fourth cumulant, and every same-row perfect matching.

Under \(\mathscr L\), the sixth-cumulant term is \((2\mathscr L(S))/16=2\). The pair \(v_1v_2\) contributes zero because \(\mathscr L(D)=0\). Each pair \(iv_j\) contributes \(-\mathscr L(d_i)/4=-1\). For \(i,j\in A\), the repeated-spin identity

\[
\kappa_4(k,\ell,v,v)=-2G_{kv}G_{\ell v}
\]

shows that its pair term contributes \(-\mathscr L(t_{ij})/2\), which is \(-1\) on the four cross-part pairs \(ub,ab,uc,ac\) and zero on \(ua,bc\). These are exactly the edge contributions \(-N_E\).

Finally, a three-pair product has functional value two precisely for the matching \(F\) or for one of the eight perfect matchings of \(E\); all other perfect matchings have value zero. If \(v_1,v_2\) are paired together, only the remaining pairing \(ua\mid bc\) contributes. If the two \(v\)-slots are paired to separate \(A\)-slots, the remaining \(A\)-pair must be one of \(ub,ab,uc,ac\), giving four choices and two assignments of the \(v\)-slots. This proves the last term of (R10), and the formula follows.

### All allowed row assignments have the required sign

The formula reduces the complete 1,024-assignment check to the following cases:

| Row multiplicities | \(N_E\) and \(N_{\mathcal M}\) | Raw functional value |
| --- | --- | ---: |
| \(6\) | \(12\) edges, \(9\) matchings | \(8\) |
| \(4+2\), the two-slot color is an edge of \(F\) | \(4\) edges, \(1\) matching | \(0\) |
| \(4+2\), the two-slot color is an edge of \(E\) | \(6\) edges, \(2\) matchings | \(0\) |
| \(2+2+2\), all three color pairs belong to \(F\) | \(0\) edges, \(1\) matching | \(4\) |
| \(2+2+2\), exactly one color pair belongs to \(F\) | \(2\) edges, \(0\) matchings | \(0\) |
| \(2+2+2\), no color pair belongs to \(F\) | \(3\) edges, \(1\) matching | \(1\) |
| \(3+1+1+1\), the triple contains an edge of \(F\) | \(2\) edges, \(0\) matchings | \(0\) |
| \(3+1+1+1\), the triple meets all three parts once | \(3\) edges, \(0\) matchings | \(-1\) |

These alternatives exhaust the allowed row multiplicities. In the \(2+2+2\) case exactly two color pairs from \(F\) is impossible, because then the third is also forced. In the \(3+1+1+1\) case there are no monochromatic perfect matchings, and the triple either contains one distinguished pair or meets the three parts separately.

The all-even cases have nonnegative raw value. The all-odd cases require the negative of the raw expectation and therefore give values zero or one. This proves analytically, for every permitted assignment,

\[
\mathscr L(\mathcal G_r)\ge0,
\qquad
\mathscr L(T)=-4.
\tag{R11}
\]

No floating optimization, guessed moment realization, or Ising-graph test enters this proof.

## 5. Why the full list has exactly twenty-five polynomials

The code's use of XOR to remove repeated spins separately within each original replica is correct. Its exclusion of odd replica source sets is the zero-field spin-flip rule. The factor \(1/64\) is exactly the product of the six \(1/2\) rotation coefficients. Sorting moment masks merges products because replica labels disappear after independence has been used. The target masks correctly represent \(D-d_u\).

The count of 1,024 retained words is independently immediate:

\[
4
+15(4\cdot3)
+15(4\cdot3\cdot2)
+20(4!)
=4+180+360+480.
\tag{R12}
\]

There is also a short analytic check of the twenty-five distinct signed polynomials. Exchange of \(v_1,v_2\) does not change a polynomial. Before the following two mergers, the even patterns have \(1+11+9=21\) classes and the odd patterns have \(14\) classes.

First, an even \(4+2\) pattern whose two-slot block is \(\{i,v_1\}\) has the same polynomial as the signed odd pattern whose triple is \(A\setminus i\). Their common polynomial is

\[
-\frac S8+\frac{d_i+z_i}{2}.
\tag{R13}
\]

There are four such mergers. Second, an odd triple \(\{i,j,v_1\}\), after its prescribed minus sign, agrees with the even three-pair pattern

\[
\{i,j\},\ \{k,v_1\},\ \{\ell,v_2\},
\qquad \{k,\ell\}=A\setminus\{i,j\}.
\]

Their common polynomial is

\[
-\frac S8+\frac{d_i+d_j}{4}+\frac{t_{ij}}2.
\tag{R14}
\]

These six mergers give \(21+14-4-6=25\). The resulting classes and multiplicities are:

| Polynomial family | Number of classes | Row words per class |
| --- | ---: | ---: |
| One six-slot row | \(1\) | \(4\) |
| \(4+2\), small block is two \(A\)-slots or both \(v\)-slots | \(7\) | \(12\) |
| Merged family (R13) | \(4\) | \(48\) |
| Three pairs with \(v_1v_2\) a color pair | \(3\) | \(24\) |
| Merged family (R14) | \(6\) | \(96\) |
| Odd triple containing both \(v\)-slots | \(4\) | \(24\) |

The table has 25 classes and total multiplicity \(4+84+192+72+576+96=1024\), matching the author's complete table.

No further mergers occur. One can distinguish the classes directly in the fourteen-monomial basis. In an unsigned retained pattern, put \(\delta=\mathbf1_{\{r(v_1)=r(v_2)\}}\) and \(n_i=\mathbf1_{\{r(i)=r(v_1)\}}+\mathbf1_{\{r(i)=r(v_2)\}}\). The coefficient of \(g(A)\) is \(\delta/4\), and that of \(z_i\) is \((-1+2n_i)/8\); multiply both by the prescribed sign for the signed generator. These coefficient patterns separate the listed families except for the following explicit cases. The four polynomials (R13) are distinguished by which three \(t\)-coefficients are \(+1/4\), with the other three \(-1/4\). The even \(4+2\) class with a \(v_1v_2\) small block has all three \(b\)-coefficients \(3/4\), whereas each three-pair class containing \(v_1v_2\) has one \(b\)-coefficient \(3/4\) and the other two \(-1/4\). This finishes the independent completeness check.

The sign column in the author's table belongs to the representative row word. A merged class can contain words whose raw expectations had opposite prescribed signs before normalization to \(\mathcal G_r\). Its combined multiplicity is still correct; it need not all come from the representative's parity family.

## 6. Mathematical consequence and its boundary

If \(T\) were a nonnegative linear combination of the specified degree-six generators, applying \(\mathscr L\) would give \(\mathscr L(T)\ge0\), contradicting (R11). The same obstruction holds after adding the fourteen basis monomials themselves as nonnegative generators, because their functional values are zero or two.

This proves a finite linear-cone nonmembership statement. It does not provide an Ising correlation assignment: the functional is not multiplicative, does not satisfy all realizability constraints, and is not a spin probability measure. Multiplying other inequalities, adding new labels, using higher degree, using nonlinear constraints, or introducing current geometry lies outside the stated cone.

The exact square identity \(\sum_{r=0}^3(X_v^r)^2=4\) does place the four-slot replica signs inside the specified cone: multiplication by the sum of the four squares writes each such sign as a positive combination of the degree-six signs with the same parity. This confirms that including those lower-degree signs alone does not remove the separator.

The accepted new content is therefore the valid six-slot inequalities together with a complete obstruction to one precisely defined proof strategy. It is compatible with the independently proved approximate transport estimate in [rooted-connection-source-order.md, Eqs. (14)–(18)](rooted-connection-source-order.md), whose error uses a nonroot current event and actual critical spatial control. The separator supplies neither that spatial input nor a zero-error replacement for it. The general singleton–product inequality, the full matching-reflection inequality, and the intended conformal scaling-limit mechanism remain unresolved at these points.
