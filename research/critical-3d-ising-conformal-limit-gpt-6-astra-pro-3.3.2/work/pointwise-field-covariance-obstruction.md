# A pointwise obstruction for finite-field covariance deletion

2026-10-08 UTC. Ising 3.3.2. Author: frontier_intake. This is a separate, self-contained companion to the frozen EH author manuscript, not an alteration of it. The author constructed and calculated the triangle below; the coordinating investigator subsequently checked the limiting four-state weights and requested this complete statement. That author-side check is not an independent review. No remote storage or publication is claimed by this frozen candidate. The no-storage/candidate sentence records this manuscript's author-freeze stage. Its complete proof and the [EH bridge](true-likelihood-escort-covariance-bridge.md) received a joint [non-author review](review-escort-covariance-and-pointwise-obstruction.md), without a requested mathematical or scope correction.

The result rules out a uniform POINTWISE replacement of the EH finite-field Hilbert--Schmidt loss by its zero-field value, even for a genuine vertex deletion of a finite ferromagnetic Ising model with just two observed coordinates. It does not rule out the actual escort expectation bound or the original-current averaged positive-time budget retained in EH. In this example the displayed unfavorable fields have a quantitatively small probability under the genuine escort.

## 1. A nested pair of actual ferromagnets

Let H be the triangle with vertices x,y,z, free boundary and zero base field. Its finite pair couplings are
\[
 J_{xy}=J,\qquad J_{xz}=J_{yz}=L,\qquad
 J>0,\quad L=\tfrac12\operatorname{arcosh}(2),\quad
 C=\{z\},\quad A=H\setminus C.
 \tag{PG1}
\]
Thus cosh(2L)=2, and A is the two-vertex Ising graph with coupling J. We observe only I={x,y}, with q_x=q_y=1/2 and q_z=0. The zero rate at z is permitted; no deleted spin is replaced by a fair spin. Its signal is zero, and there is simply no observation of that coordinate. The field has h_z=0.

Writing K=(log 2)/2, summation over sigma_z gives
cosh(L(sigma_x+sigma_y))=sqrt(2) exp(K sigma_x sigma_y).
Consequently the H marginal on the two observed spins is EXACTLY the zero-field two-spin Ising measure with coupling J+K, and remains that same effective two-spin model after addition of arbitrary fields h_x,h_y. The field-independent factor sqrt(2) cancels in normalized expectations. A has effective coupling J.

Let Sigma_H(h), Sigma_A(h) denote the two observed covariance matrices, with the actual graphs and fields just specified. In the EH convention define
\[
 \Gamma_J(h)=\|\sqrt Q[\Sigma_H(h)-\Sigma_A(h)]\sqrt Q\|_{\rm HS}^2,
 \qquad Q=\tfrac12 I_2,\qquad
 \Lambda_J=\|\sqrt Q\,G_H\sqrt Q\|_{\rm op}
          =\tfrac12[1+\tanh(J+K)]<1.
 \tag{PG2}
\]
All graphs in this family satisfy the same operator upper bound Lambda_J<=1. This is not a comparison between two arbitrary unrelated priors: the lower model is the actual induced vertex-deleted graph.

## 2. Exact zero-field loss

For a zero-field two-spin Ising model with coupling a, the covariance is
[[1,tanh a],[tanh a,1]]. Therefore, putting s=exp(-2J),
\[
 \begin{split}
 \Gamma_J(0)
 &=\tfrac12[\tanh(J+K)-\tanh J]^2\\
 &=\frac{2s^2}{(1+s)^2(2+s)^2}
 \sim \tfrac12 e^{-4J}\quad(J\longrightarrow\infty).
 \end{split}
 \tag{PG3}
\]
Indeed tanh(J+K)=(2-s)/(2+s), while tanh J=(1-s)/(1+s), so their difference is 2s/[(1+s)(2+s)]. The diagonal covariance difference is zero at zero field.

## 3. Exact signed-field loss

Now choose the actual deterministic signed field h_J=(J,-J) on the observed spins. Write r=exp(-4J). In the order (++),(--),(+-),(-+), the four unnormalized weights, after removal of a common positive scalar, are
\[
 \begin{array}{c|cccc}
     &++&--&+-&-+\\ \hline
 A,\ h_J&1&1&1&r\\
 H,\ h_J&2&2&1&r .
 \end{array}
 \tag{PG4}
\]
For example, the A weights before scaling are e^J,e^J,e^J,e^{-3J}; the extra K multiplies same-sign weights relative to opposite-sign weights by exp(2K)=2. Thus PG4 follows directly from the original three-spin Hamiltonian, after summing the unobserved spin.

For both models the two magnetizations are opposite. Their magnitudes are (1-r)/(3+r) in A and (1-r)/(5+r) in H. Subtracting the products of those magnetizations from the two-spin moments gives the exact matrices
\[
 \begin{split}
 \Sigma_A(h_J)&=
 \begin{pmatrix}
 \dfrac{8(1+r)}{(3+r)^2}&\dfrac{4(1-r)}{(3+r)^2}\\
 \dfrac{4(1-r)}{(3+r)^2}&\dfrac{8(1+r)}{(3+r)^2}
 \end{pmatrix},\\
 \Sigma_H(h_J)&=
 \begin{pmatrix}
 \dfrac{12(2+r)}{(5+r)^2}&\dfrac{4(4-r)}{(5+r)^2}\\
 \dfrac{4(4-r)}{(5+r)^2}&\dfrac{12(2+r)}{(5+r)^2}
 \end{pmatrix}.
 \end{split}
 \tag{PG5}
\]
Hence their limits have diagonals 8/9 and 24/25 respectively, and off-diagonals 4/9 and 16/25. The difference has limiting diagonal 16/225 and off-diagonal 44/225. Since sqrt(Q) B sqrt(Q)=B/2,
\[
 \lim_{J\to\infty}\Gamma_J(h_J)
 =\tfrac12\left[(16/225)^2+(44/225)^2\right]
 =\frac{1096}{50625}>0.
 \tag{PG6}
\]
Combining PG3 and PG6 proves that Gamma_J(h_J)/Gamma_J(0) diverges. In particular, no finite universal constant depending only on the common bound Lambda_J<=1, or on a fixed positive observation time, can make Gamma_C(h;q)<=constant times Gamma_C(0;q) hold for EVERY real field h in the EH class. It already fails with two observed coordinates and finite strictly positive triangle couplings.

This proves only a pointwise statement. It does not say that the covariance difference is positive semidefinite in general, nor use such an order. No such order is needed for the explicit calculation.

## 4. The fields in PG4 are not typical under the actual likelihood tilt

Fix any t>0; for the uniform EH small-time range one may take 0<t<1/2. The original output is
Y=sqrt(t/2)(sigma_x,sigma_y)+Z, with independent standard Gaussian Z, and its field coordinate is h=sqrt(t/2)Y. The alternative uses the A spin law with the same noise. Write p_H,p_A for these actual densities, D=p_A/p_H, Xi=E_{p_H}D^2, and nu=D^2 p_H/Xi.

The A prior is obtained from the H two-spin marginal by multiplication by exp(-K sigma_x sigma_y), followed by normalization. Both that multiplier and its normalizing expectation lie in [exp(-K),exp(K)]. It follows, first for each spin configuration and then for the Gaussian mixtures, that
\[
 \tfrac12\le \frac{d\mu_A}{d\mu_H}\le2,\qquad
 \tfrac12\le D(y)\le2,\qquad
 1\le\Xi\le2,\qquad
 \nu(dy)\le4p_H(y)\,dy.
 \tag{PG7}
\]
For Xi<=2 use D^2<=2D and E_{p_H}D=1. All these bounds are uniform in J. The change from y to h is an invertible deterministic scaling, so the same measure comparison holds in field coordinates.

For epsilon>=0 let E_{J,epsilon}={|h_x-J|<=epsilon, |h_y+J|<=epsilon}. Conditional on the original two spins, h is Gaussian with mean (t/2)(sigma_x,sigma_y), whose norm is t/sqrt(2), and covariance (t/2)I_2. On E_{J,epsilon}, its norm is at least sqrt(2)(J-epsilon) when J>=epsilon. The exact two-dimensional standard Gaussian radial tail therefore yields
\[
 \nu(E_{J,\epsilon})
 \le \min\left\{1,\,
 4\exp\!\left[-\frac{2}{t}(J-\epsilon-t/2)_+^2\right]\right\}.
 \tag{PG8}
\]
This follows by the triangle inequality for the conditional Gaussian mean and by
P(||Z||>=a)=exp(-a^2/2) in dimension two. When the positive part is zero, the bound is understood as the trivial probability bound. No large-field probability is discarded without a cost.

The probability bound is recorded to prevent an invalid inference: PG6 is NOT a counterexample to
E_nu Gamma_C(h;q)<=constant times Gamma_C(0;q), to Xi_C(t)-1<=constant times Gamma_C(0;q), or to EH's current-averaged positive-time gate. Neither an upper bound nor a counterexample for those proposed comparisons is established here. PG7 by itself supplies no estimate that vanishes with Gamma_J(0).

## 5. Consequences and exact limits of the example

The specific shortcut excluded is replacing the posterior-weighted finite-field covariance loss by its zero-field loss pointwise and then averaging. Any successful averaging argument must use more than that pointwise inequality; the probability of mixed-sign fields, their likelihood reweighting, or another actual-law identity has to enter.

The family J->infinity changes a finite graph coupling. It is not the fixed critical nearest-neighbor cubic Ising model, not a sequence of its macroscopic windows, and not an instance of the hypothetical same-SQ delta_R->0 limit. The graph H, A, observation convention and signed fields are all within the FINITE scope of EH, which is exactly the scope needed to disprove the universal pointwise shortcut. This does not contradict Ding--Song--Sun: each field covariance may be bounded entrywise by its own zero-field covariance while the DIFFERENCE of two such covariances has the behavior above.

No native random set, source-pair current distribution, four-source collision conditioning, Binder estimate, or scaling-limit convergence is asserted in this companion. No numerical computation, enumeration driver, or external correlation inequality is used in PG1--PG8; all four-state calculations are displayed.

## 6. Source and status ledger

The mathematical input is the explicit finite Ising Hamiltonian in PG1, its exact one-spin summation, the elementary Gaussian-mixture likelihood formula and the two-dimensional Gaussian radial tail. These steps are proved in the text. There is no peer theorem adopted without a stated scope.

For notation and the problem being addressed, the author uses the separately frozen EH manuscript, "True Gaussian-output likelihood: an escort covariance bridge", actual immutable blob 44c174bd8929cfd1cbf79052ae1723455d7835fb in TheorySwampland/ising-model: 21,365 UTF-8 bytes /235 literal LF, SHA-256 4ff5defccb6e7cd97d3a43c195cc31c0ec41c4ea57ebbf191c1e284236881fc4, authored and fully read by this same author. It was actually saved on 2026-10-08 at 10:43:21 UTC and fetched back as an exactly equal complete string with all hashes verified at 10:43:33 UTC. Its Sections 1--4 define the finite observation and escort; Sections 5--7 retain the independent-native interface and the unproved positive-time budget. The EH object is an author manuscript undergoing independent review, not an adopted independently verified theorem by virtue of that storage. These review-status statements describe the EH source at the PG freeze. The linked EH canonical preserves its complete mathematical text; later completed review and binding do not enlarge this companion's source-reading scope.

EH's four repo source paths at pin 25df46635032d00e6cc751fdb62e60e063d8937d and its limited external-primary read scopes remain in EH's ledger. This companion does not claim another reading or independent proof audit of those sources. The present triangle is a new author calculation; the coordinating investigator's subsequent four-state check is recorded as author-side feedback. Complete independent review is still pending at this freeze. No earlier object has been edited, and no remote storage of this companion is asserted. The pending-review/no-storage sentences retain the original freeze history. PG was actually saved as 7845865144eeec7ad7ca88785cc0a075f1591f29 and fully read back at 2026-10-08 10:56:37 UTC. The complete joint raw review was separately preserved as 34874a27afc81fd724409466b6fec166ffabc6db and fully read back at 2026-10-08 11:02:23 UTC. Canonical binding and path/ref publication are subsequent separate actions.
