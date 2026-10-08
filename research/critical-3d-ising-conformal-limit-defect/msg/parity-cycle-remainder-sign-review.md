# Review of the actual cycle remainder

Review date: 2026-10-08. The research lead read the complete saved [cycle source](parity-cycle-remainder-sign.md), equations (1)–(18), after it was declared ready. The reviewer had discussed a separate tree calibration with the coordinating lane, but did not develop this manuscript's Walsh identity, cycle class reduction, or rational formulas. The review reconstructs those claims from the saved argument and the accepted common-parity construction.

**Verdict: PASS.** The actual positive lift has the claimed strictly positive remainder, lifted energy shift, and mean kernel term on the stated homogeneous four-cycle. The negative Walsh coefficient is correctly confined to a separate strong-coupling example. No claim about the original full critical source law follows from these cycle calculations.

## Replica and source normalization

Independence of the four physical copies gives the left side of (2) as \(a^4-4m^3ab^3+3m^4b^4\), with \(a=g_{T\triangle\{u,v\}}\), \(b=g_T\). Its exact factorization is

\[
(a-mb)^2\bigl[(a+mb)^2+2m^2b^2\bigr].
\]

This is nonnegative for arbitrary real \(a,b,m\), so no ferromagnetic assumption is being silently used in that preliminary identity. The empty-character value is zero. Expanding the source kernel in the uniform Walsh basis proves (3) with its stated normalization; nonnegative coefficients would indeed suffice, but positivity of a function does not imply positivity of its coefficients.

The cycle expansion gives the stated \(m,h\), and \(m^2=h(1+h)/2\) follows directly from their rational expressions in \(t\). The original cumulant is \(2m^2+h^2-h=2h^2\) for unit source weights. Multiplication by \(\mathcal A\) therefore gives exactly \(D=2\mathcal A h^2\) and \(c=h^2\). All four singleton weights remain independent and positive. Dividing by \(2\mathcal A\) removes them precisely in the specified source normalization.

The source kernel in (6) is the conditional average of the two clock insertions, not the unprojected signed insertion as a density. Its parity-measurable tilt leaves the vacuum conditional spin law given parity unchanged. This is the conditional law used later to compute the lifted physical score.

## Fourier coefficient and class table

Four-copy independence gives the vacuum coefficients \(g_T^4\) in (7). For (9), multiplying the complete four-source clock expansion by \(h_T\) replaces each Ising subset by its symmetric difference with \(T\). The six two-element terms combine into three unordered pairings, with the factor \(1/2\) displayed in that equation. The four relevant values are \(h^2,m^2,h,h^2\); multiplication by \(g_T^2\) gives exactly (8). Odd coefficients vanish.

The four parity classes have respectively \((A_p,B_p,C_p)=(4,2,1),(0,0,-1),(0,-2,1),(-4,2,1)\), with multiplicities \(2,8,4,2\). Substitution into (7)–(8) proves every denominator and source mass in the table. In particular, the alternating source numerator is identically zero, whereas its vacuum denominator is \((1-h)^2(1+2h+2h^2)>0\). The other vacuum denominators are positive, and the three nonzero source masses sum to one. Zero source mass at that class introduces no singular quotient in the calculation.

## Fixed-source conditional score

Differentiation in the common coupling changes all four physical edges. Its vacuum score is the sum of the four centered four-copy edge energies. Rotational invariance of both the vacuum and the fixed-parameter source law permits division by four. Together with \(dh/dJ=4m(1-h)\), this gives (10).

The source weights in (10) are held fixed during the differentiation of the vacuum probability. Thus the quantity computed is \(\mathbb E_{\widehat\nu}T_e\), as required; it is not the derivative of a source expectation or a substitute tilted Gibbs score. Combining the three nonzero class masses gives the first expression in (11).

The adjacent Fourier coefficient in (8) gives \(\mathbb E_\nu p_up_v=m^4/h^2=(1+h)^2/4\). Subtracting \(m^4\) yields (12). The identity \(q_e=\Delta_e-m^3v_e\) is exactly the definition of the remainder under the vacuum-conditional lift. Substitution of the class-score expression proves (13), whose polynomial is positive on \((0,1)\): its only negative monomial is smaller in magnitude than the preceding \(19h^7\) term.

The same positivity check applies to the numerator in (11), using \(28h^5-h^6>0\). Thus \(v_e>0\) and \(q_e>0\) throughout the stated open coupling interval. This is a statement about the actual source law, not about a signed insertion used to compute its numerator.

## Response and mean kernel

Since \(D\) is proportional to \(h^2\), the homogeneous derivative of \(\log D\) is \(2h'/h\). Symmetry again divides this equally among the four edges, proving \(\ell_e=h'/(2h)\).

At probe \(01\), direct spin cancellation gives the three covariance products in the source. Their sum is \(2m^2(1-h)^2\); each obtains the same factor \(\mathcal A\) for weighted sources. Division by \(mD\) gives \(m(1-h)^2/h^2\), so (14) has no missing pair-normalization factor. Subtracting the already computed \(v_e\) from \(\ell_e\) proves (15). Its numerator is positive because \(11h^6-h^7>0\), with every remaining term positive.

The resulting cycle kernel mean is strictly positive. The source correctly treats this as a calibration, without assigning that sign to the original full-lattice mean kernel or claiming improved control of its two leading thermal terms.

## Negative coefficient and exact algebra check

Dividing the class source numerator by its vacuum denominator gives exactly (16). The four-site character has signs \(+,-,+,+\) on the four classes, so its uniform Walsh coefficient is \(P_{\rm const}/8-P_{3:1}/2+P_{2:2}/4\). Simplifying gives (17). The cubic factor has derivative \(-1-14h-33h^2<0\), with endpoint values \(3\) and \(-16\). Its single sign change and the claimed positivity for \(h\le9/41<1/4\) follow.

A new targeted exact symbolic calculation independently formed the class-score sum and the class-value Walsh sum. It verified their equalities to (11), (13), (15), and (17), and the precise rational value (18) at \(h=72/97\). This supplements the reconstruction of the class law and source normalization; it is not a rerun of an old verifier or evidence extrapolated from a numerical sample.

Thus positivity of the actual kernel's Walsh coefficients is not a graph-and-coupling-uniform explanation of the positive remainder. The manuscript explicitly excludes treating its strong-coupling negative coefficient as an example in the original critical cooling range. The finite induced cycle, singleton supports, arbitrary positive independent weights, and lack of a full critical-lattice sign theorem remain correctly stated. Only this new review was written for the audit; no source, canonical manuscript, navigation file, or commit was changed.
