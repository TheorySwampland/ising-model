# Independent review of the junction spectral obstruction

Research date: 2026-10-08. Actual source reviewed: [junction-kernel-spectral-obstruction.md](junction-kernel-spectral-obstruction.md), equations (1)–(16), its complete-monotonicity argument, the complete [exact verifier](../work/junction-kernel-spectral-certificate.py), and the complete [saved witness](../work/junction-kernel-spectral-certificate.json).

**Flag: none outstanding. Verdict: PASS.** The exact computation certifies a negative polynomial-square test of the actual physical junction covariance in the specified compatible cylinder. The sole requested clarification was to state the transverse coupling magnitudes explicitly. The author saved that clarification, and the final wording was inspected: the horizontal couplings are \(+\beta_0\), and all three rung magnitudes are \(\beta_0\). No formula, verifier, or witness correction was required.

The reviewer independently reconstructed the physical transfer conversion, the symmetry quotient, the Perron enclosure, the directed interval calculation, and the complete-monotonicity consequence, then ran only this new exact verifier. The result was a certified numerator upper bound \(-2^{-419}\). Both artifact hashes match the source. This is a weakened-coupling finite-cylinder obstruction; it gives no failure claim for the full critical junction and no conclusion about the native critical tail.

## Physical model and coupling range

The saved source specifies six spins in a free \(3\times2\) transverse slice, seven transverse bonds, and six positive longitudinal bonds between successive slices. The two rung patterns differ only at the central rung. Under

\[
(Us)_{x,y}=(-1)^y s_{2-x,y},
\]

horizontal bond products are preserved up to reflection, whereas each rung product reverses sign. Thus the plus rung pattern \((+,+,-)\) transforms to \((+,-,-)\), and \(X\circ U=-X\). Applying the same transformation to two adjacent slices preserves every longitudinal product. The involution therefore relates the two original physical transfer matrices and preserves their Perron eigenvalue; it is not a substitute matrix symmetry.

The strict subcritical comparison in the source is valid. At \(\beta_1=\operatorname{artanh}(1/8)\), the maximum single-neighbor conditional influence is \(\tanh\beta_1=1/8\), so its total on the cubic lattice is at most \(6/8<1\). The resulting contraction gives uniqueness; spin-flip symmetry then gives zero spontaneous magnetization. Hence \(\beta_0<\beta_1\le\beta_c\), with no numerical critical-temperature input. All couplings in the certificate are consequently critically dominated.

## Physical covariance formula

With the physical convention \(T_+=D_+^{1/2}BD_+^{1/2}\), the tensor-product vertical matrix \(B\) is positive definite. Its one-spin factors have eigenvalues \(2\cosh\beta_0\) and \(2\sinh\beta_0\), both positive. The normalized symmetric transfer \(P=T_+/\Lambda\) therefore has positive eigenvalues at most one, with a simple Perron mode.

The common transverse involution makes the product \(\psi_-\psi_+\) invariant and \(X\) odd. Thus \(\langle\psi_-,X\psi_+\rangle=0\). The physical midpoint-to-sharp insertion gives exactly the row-one law (5), whose mean is \(b=\tanh\beta_0\). To the right of row one the transition is the physical Doob transform of \(P\) by \(\psi_+\).

In computing \(K_j\), it is enough to center the anchor, since its centered expectation is zero. Substituting this transition and (5) leaves the pointwise factor

\[
(X-b)e^{\beta_0X}=\frac{X}{\cosh\beta_0}.
\]

This proves (6), including its denominator \(O\cosh^2\beta_0\). At \(j=0\), the numerator is \(O\), so the contact covariance is \(\operatorname{sech}^2\beta_0\). The left vector is orthogonal to the Perron vector, which removes the constant spectral mode.

Polynomial expansion now proves (7) directly: \(p(P)^2=\sum_{i,j}a_i a_jP^{i+j}\). There is no positivity premise for this two-vector matrix element. A positive longitudinal moment measure would nevertheless make every such polynomial-square test nonnegative. The pointwise nonnegativity and evenness supplied separately by the allocation fold and finite relocation identity do not imply that stronger property.

## Integer transfer and orbit

The program's six-bit convention agrees with the source vertex order. Its \(\texttt{plus\_energy}\) contains precisely four positive horizontal bonds and the rung pattern \((+,+,-)\). The spin overlap \(s\cdot t\) is even and the sum of seven signed transverse products \(E_+(t)\) is odd. Hence

\[
e(s,t)=\frac{13+s\cdot t+E_+(t)}2
\]

is an integer in the stated range. Since \(e^{2\beta_0}=11/9\),

\[
11^{e(s,t)}9^{13-e(s,t)}
=99^{13/2}\exp\!\bigl(\beta_0[s\cdot t+E_+(t)]\bigr).
\]

Thus the hard-coded integer matrix is exactly \(99^{13/2}BD_+\). There is no floating approximation to a Boltzmann weight. The source's similarity to the physical symmetric transfer is correct.

Global reversal and layer interchange commute and preserve \(E_+\), \(X\), and the vertical kernel. Burnside counting gives

\[
\frac{64+0+8+8}{4}=20
\]

orbits: twelve have size four and eight have size two. The code constructs exactly these blocks and verifies representative independence of every quotient row. Positivity and simplicity make the full Perron vector invariant under the group, so the quotient retains the physical Perron mode and the two vectors used in (6).

The compensated map \(U\) normalizes this symmetry group: it commutes with global reversal and conjugates layer interchange to layer interchange followed by global reversal. It therefore permutes the orbits. The implemented permutation has the correct involution, orbit-size, energy, and \(X\)-sign identities. The verified detailed balance weight \(n_o\,\texttt{dplus}_o\) is also consistent with the quotient of \(BD_+\); it is not an additional physical assumption.

## Numerator conversion

Let \(L=M/\lambda\), and extend an orbit vector \(r\) to its invariant full-state function. There is a positive scalar \(c\), depending on the chosen normalization of \(r\), such that

\[
\psi_+(s)=cD_+(s)^{1/2}r(s),
\qquad
\psi_-(s)=cD_-(s)^{1/2}r(Us).
\]

The similarity relation is

\[
P=D_+^{1/2}LD_+^{-1/2}.
\]

Since \(X\) is diagonal, it commutes with these diagonal weights. Consequently

\[
\begin{aligned}
\langle X\psi_-,p(P)^2X\psi_+\rangle
&=c^2\sum_sD_{\rm mid}(s)X(s)r(Us)
\,[p(L)^2Xr](s),\\
O&=c^2\sum_sD_{\rm mid}(s)r(Us)r(s).
\end{aligned}
\]

Here \(D_{\rm mid}=\sqrt{D_-D_+}=\exp(\beta_0(E_+-X))\). Its exponent is the sum of the other six signed bond products, and

\[
d_o=99^3D_{\rm mid}(s_o)
\]

is exactly the integer weight in the source and code. Grouping the two sums into orbits gives the same factor \(n_od_o\) in the numerator and denominator. The common factors \(c^2/99^3\) cancel. This proves (11)–(12) with precisely the implemented numerator, including the index \(r_{u(o)}\), the single left factor \(X_o\), and the second \(X\) inside \(p(L)^2Xr\).

The overlap expression is strictly positive. Therefore certifying the sign of this unnormalized numerator is sufficient, and its sign is exactly the sign of the physical polynomial-square covariance test.

## Perron enclosure

The saved candidate is strictly positive. For its exact ratios \(\theta_i=(Mv)_i/v_i\), the positive-matrix Perron comparison gives \(\ell\le\lambda\le h\). The shared candidate denominator cancels from every quantity in this step.

Normalize the true Perron vector by \(\min_i r_i/v_i=1\), put \(q_i=r_i/v_i\), and let \(Q=\max_iq_i\). The source's stochastic matrix satisfies

\[
\lambda q_i=\theta_i(Aq)_i.
\]

Every row of \(A\) dominates the common vector \(\eta\) of total mass \(\gamma\). Subtracting two rows therefore gives

\[
\max_i(Aq)_i-\min_i(Aq)_i
\le(1-\gamma)(Q-1),
\qquad \min_i(Aq)_i\ge1.
\]

Applying the two extreme Perron equations yields

\[
Q\le\frac h\ell
\frac{\max_i(Aq)_i}{\min_i(Aq)_i}
\le R_v\bigl[1+(1-\gamma)(Q-1)\bigr].
\]

Solving this inequality when its denominator is positive gives exactly (14). The code computes the column minorants, \(\ell,h,\gamma,R_v,Q_*\), and the positivity condition using integers and \(\texttt{Fraction}\). It checks rather than assumes all three bounds in (15). No eigenvector residual is interpreted through an unproved numerical tolerance.

After restoring the candidate denominator \(2^{1024}\), the interval vector encloses the normalized true Perron vector. The positive matrix entries divided by \(h\) and \(\ell\) likewise enclose every entry of \(M/\lambda\).

## Interval arithmetic and witness

The complete JSON was read. It supplies twenty candidate numerators, nineteen root numerators, candidate and root precision \(1024\), and interval precision \(1536\). The polynomial used by the verifier is the monic rational polynomial

\[
p(x)=\prod_{a=1}^{19}(x-q_a),
\]

with the saved dyadic roots \(q_a\), the last of which is exactly one. The roots are test-polynomial coefficients encoded in factored form; no assertion that they equal true eigenvalues is needed for the proof.

Every interval endpoint in the normal verification path is an integer divided by \(2^{1536}\). Rational conversion uses floor division for lower endpoints and the corresponding exact ceiling for upper endpoints. The multiplication routine takes all four signed endpoint products and rounds outward after rescaling. Addition, subtraction, and signed integer multiplication are exact on this grid. These rules are valid for negative as well as positive intermediate values.

Each polynomial factor computes the interval enclosure of \((M/\lambda-q_aI)\) applied to the current vector. The two successive polynomial calls therefore enclose \(p(M/\lambda)^2Xr\). The final signed integer weights and interval products enclose exactly the bilinear numerator in (11). Discarding the dependence among repeated occurrences of \(r\), \(\lambda\), and intermediate coordinates enlarges these enclosures; it cannot exclude the true simultaneous values.

The default path imports no floating-point or numerical package and writes no artifact. The optional discovery path is not run and has no evidentiary role in the saved certificate. The entry-point guard rejects Python optimization mode, so the proof checks cannot silently disappear through disabled assertions.

The final upper endpoint is a negative grid integer \(-a/2^{1536}\). The reported exponent is \(\lfloor\log_2a\rfloor-1536\), computed by integer bit length. Thus the printed bound \(-2^{-419}\) is a valid weaker upper bound, not a rounded decimal sign estimate.

## New verification result

The reviewer ran the specified command from the repository root:

```sh
uv run --no-project python research/critical-3d-ising-conformal-limit-defect/work/junction-kernel-spectral-certificate.py
```

It exited successfully and reported:

* Orbit count: \(20\).
* Polynomial degree: \(19\); moment degree: \(38\).
* Directed interval precision: \(1536\) bits.
* \(\gamma>1/10\).
* Perron-vector relative enclosure and eigenvalue relative spread both below \(2^{-1000}\).
* Certified numerator upper bound: \(-2^{-419}<0\).

An independent SHA-256 calculation matched both source identifiers:

* Verifier: `fe47189c002987f1a0580e5628db9e33345c083550e9fccba086ef1e83ee617e`.
* Witness: `0cef7b42e222de066434c35616e95fb895f73ce6fdeaaabb0a96ab455a45064c`.

Only this new certificate was executed. No discovery calculation, previous proof, old test, or numerical scan was rerun.

## Complete monotonicity and scope

The positive denominator in (12), together with the certified numerator, proves a strictly negative test using only \(K_0,\ldots,K_{38}\). Therefore these physical junction values cannot be moments of a positive measure on \([0,1]\).

The separate complete-monotonicity argument is valid without invoking a converse moment theorem. Nonnegative alternating differences would make the functional \(\mathcal L\) nonnegative on every \(x^n(1-x)^m\), and hence on the Bernstein polynomial of every polynomial nonnegative on \([0,1]\). For fixed polynomial degree, the binomial falling-factorial expansion shows that those Bernstein polynomials have bounded degree and converge coefficientwise. Applying \(\mathcal L\) in that finite-dimensional space gives \(\mathcal L(f)\ge0\). The choice \(f=p^2\) contradicts the exact certificate.

The result is compatible with pointwise \(K_j\ge0\), evenness, and a positive-definite physical transfer matrix. It concerns a longitudinal moment representation, not a possible Fourier representation of the even extension.

The saved theorem retains its precise domain: this compatible cylinder has coupling \(\beta_0=\operatorname{artanh}(1/10)\), not \(\beta_c\). It obstructs an argument based only on the general critically dominated cylinder structure, relocation symmetry, and allocation association. It does not establish failure for all-critical finite cylinders or the full critical junction, determine the canonical half-diagonal third-response sign, or prove or disprove the native little-o inverse-square decay or second inverse-gap moment.

This audit wrote only this separate review note. The source author made the requested coupling-magnitude clarification; the reviewer made no source, certificate, witness, canonical, navigation, or peer-file edit and no commit.
