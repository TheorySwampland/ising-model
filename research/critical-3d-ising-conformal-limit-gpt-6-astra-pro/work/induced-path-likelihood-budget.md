# All-space finite induced-path likelihood budget

Research date: 2026-10-08. Unit: Ising 3.3.1. This extends the
published straight-support estimate to every finite induced path
support across all of space. It does not cover branched trees or
cyclic supports and does not close the original O1–O5 problem.

[Independent review](review-induced-path-likelihood-budget.md) |
[Source record](../input/sources/induced-path-likelihood-budget.json) |
[Exact constant certificate](../checks/check_induced_path_ir_constants.py) |
[Preceding straight-support proof](component-likelihood-low-moment-budget.md)

## 1. Original source law and precise family

Use the actual zero-field nearest-neighbor critical Ising free state
on Z^3, with unit unordered-edge coupling. Keep the selected integer
radii R and the fixed nonzero nonnegative smooth source profiles of
the preceding note: u and v are supported in
3e_1+[-1,1]^3 and -3e_1+[-1,1]^3, respectively, and
u_R(x)=u(x/R), v_R(x)=v(x/R).
For fixed L>0 let p=1_{Pi_ceil(LR)}. Write

    C_uv=E M_u M_v,     V_p=E M_p^2,
    C_uv >= c R^6 h_R,  h_R >= c R^(-3/2),
    V_p/C_uv <= C_L R^(-2).                                  (IP1)

These are the same original-model selected-scale normalizers as
LM8. No covariance on a deleted graph replaces them.

For each complete finite component support S, let W_S(a,b) be the
connected spanning internal sourced-plus-vacuum current coefficient,
including marked diagonal pairs. Put

    A_uv(S)=sum_(a,b in S) u_a v_b W_S(a,b),
    A_p(S)=sum_(z,z' in S intersect Pi) W_S(z,z').

The original laws have finite-volume probabilities

    Q_(uv,H)(C=S)= A_uv(S)/C_(uv,H) * Z_(H\S)^2/Z_H^2,
    Q_(p,H)(C=S) = A_p(S)/V_(p,H) * Z_(H\S)^2/Z_H^2.

Here both Q laws and both covariance normalizers belong to that
same original finite graph H. The infinite-state C_uv,V_p in IP1
are their fixed-source free-exhaustion limits, not replacements for
the finite normalizers inside this exact finite identity.

On positive plane contact the unrenormalized bulk submeasure has
density

    L_uv(S)=(V_p/C_uv) A_uv(S)/A_p(S).                         (IP2)

Thus E_Qp[L_uv^q;C=S]=Q_uv(C=S)L_uv(S)^(q-1) for q>=1
on atoms of positive density; zero-density atoms contribute zero.
This is not the bulk law conditioned on contact.

Let P_R be the family of all finite vertex sets S anywhere in Z^3
whose induced nearest-neighbor graph is a simple path, which meet
both nonzero source supports and the queried plane patch. There is
no fixed macroscopic bounding box and no upper bound on the path
length. A path joining the blocks may cross x_1=0 outside the patch;
such a support is omitted from P_R. This causes no loss in estimating
the Q_p likelihood contribution, since Q_p components meet the patch.
The event does not include infinite paths, branched trees, paths with
induced chords, or cyclic induced graphs.

Write ell=|S|-1, t=tanh(beta_c), r=t^(-1)>1.
The source separation implies

    ell >= 4R.                                               (IP3)

## 2. Source sum, boundary factor and count

Order any path S as x_0,...,x_ell. Its induced graph is a tree, so
the exact internal coefficient is

    W_S(x_i,x_j)=W_0 r^|i-j|,
    W_0=sinh(beta_c)^(2ell).

The source locations may interlace in this ordering. Nevertheless
two geometric sums give a bound independent of any power of ell:

    sum_(0<=i<=j<=ell) r^(j-i)
       <= r^ell/(1-r^(-1))^2,
    A_uv(S)/W_0
       <= 2||u||_infinity ||v||_infinity
                                  r^ell/(1-r^(-1))^2.        (IP4)

The first line follows by bounding the inner sum in i by
1/(1-r^(-1)), then summing r^j up to ell. The other triangle
has the same bound; counting the diagonal twice is harmless.
Since S meets the patch, one diagonal plane pair already gives
A_p(S)>=W_0. Extra plane contacts can only improve the resulting
upper bound:

    L_uv(S) <= C_L R^(-2) r^ell.                              (IP5)

Every finite induced path with its full ambient collar has ell
internal edges and

    b(S)=6(ell+1)-2ell=4ell+6

crossing edges, regardless of bends. In a single vacuum partition,
retain arbitrary sourceless currents internally and externally and
arbitrary nonnegative even occupation, including zero, on every
crossing edge. The decomposition is unique and preserves empty
boundary. Consequently

    Z_H >= Z_(H[S]) Z_(H\S) cosh(beta_c)^(4ell+6),
    Z_(H[S])=cosh(beta_c)^ell,
    Z_(H\S)^2/Z_H^2 <= cosh(beta_c)^(-2(5ell+6)).              (IP6)

No current-color or unordered-pair coefficient is added. Combining
IP1, IP4 and IP6 gives exactly the same atom bounds as for straight
supports:

    Q_uv(C=S) <= C R^(-9/2) [t(1-t^2)^4]^ell,
    E_Qp[L_uv^q; C=S]
       <= C_(q,L) R^(-2q-5/2)
                              [t^(2-q)(1-t^2)^4]^ell.        (IP7)

To count all-space supports, select a vertex in the nonzero support
of u_R (at most C_u R^3 choices), specify its index j in an oriented
path (ell+1 choices), and specify a nonbacktracking sequence of ell
nearest-neighbor increments (at most 6*5^(ell-1) choices). The anchor
and increments determine the initial vertex by subtraction of the
first j increments, hence determine the entire path. Every member
of P_R has at least one such encoding. Encodings can overcount, and
can describe walks that are not self-avoiding or induced; both only
enlarge this upper bound. Thus

    # {S in P_R: |S|-1=ell} <= C_u R^3(ell+1)5^ell.           (IP8)

## 3. Scalar criterion and its consequences

Set

    lambda_q(t)=5 t^(2-q)(1-t^2)^4.

For any fixed q>=1 such that lambda_q(t)<1, IP3, IP7 and IP8 imply

    E_Qp[L_uv^q; C in P_R]
       <= C_(q,L) R^(1/2-2q)
                       sum_(ell>=4R) (ell+1)lambda_q(t)^ell
       <= C_(q,L) R^(3/2-2q) lambda_q(t)^(4R) ->0.           (IP9)

The series identity used here is
sum_(ell>=n)(ell+1)z^ell
=z^n[(n+1)/(1-z)+z/(1-z)^2].
The entropy contribution obeys, whenever lambda_1(t)<1,

    E_Qp[L_uv log_+ L_uv; C in P_R]
       <= C_L R^(-3/2)
                        sum_(ell>=4R)(ell+1)^2 lambda_1(t)^ell
       <= C_L R^(1/2)lambda_1(t)^(4R) ->0.                  (IP10)

Indeed IP5 gives log_+L_uv(S)<=C_L+ell log r for R>=1.
The constants in IP9 depend on the strict gap 1-lambda_q(t).
No conclusion at lambda_q=1 follows from this counting argument.

Each fixed support S is first placed with its full collar inside
the genuine free outer boxes. Its closed component record and its
original normalizers then have their known infinite-volume limits.
This proves the pointwise infinite-law IP7. Next use nonnegative
countable summation in that original law, and only then take R along
the selected sequence. Thus the argument never claims that paths
touching finite outer boundaries possess a full collar, and never
interchanges an unbounded-length family with a volume limit by UI.
The estimates concern finite path records whether or not one separately
invokes almost-sure finiteness of critical sourced-current components.

## 4. A primary infrared bound with a rigorous rational constant

The original paper of Fröhlich, Simon and Spencer, *Infrared Bounds,
Phase Transitions and Continuous Symmetry Breaking*, CMP 50 (1976),
uses -J sum_{unordered nearest-neighbor edges} sigma_x sigma_y in
Section 2. Theorem 3.1, equations (3.1)–(3.3), has long-range order
at inverse temperature above N I(d)/2, for unit-length N-component
spins, where

    I(d)=(2pi)^(-d) integral_[-pi,pi]^d
                         [sum_(j=1)^d (1-cos k_j)]^(-1) dk.

For N=1, d=3 and unit coupling this gives

    beta_c <= I(3)/2 = W/6,                                 (IP11)
    W=(2pi)^(-3) integral [1-phi(k)]^(-1) dk,
    phi(k)=(cos k_1+cos k_2+cos k_3)/3.

The Hamiltonian and theorem were checked directly in the primary
paper. Its Ising discussion after Theorem 3.1 applies the same bound
in nonzero field and then passes to spontaneous magnetization; this
justifies the critical-temperature comparison for the prescribed
Ising model. We do not identify an arbitrary periodic limiting state
with the critical free state used for our current laws. The paper's
printed decimal for I(3) is not used below.

Here is an independent rigorous estimate W<39/25. Let
p_(2n)=(2pi)^(-3) integral phi(k)^(2n) dk. Simultaneously translate
all three coordinates by pi modulo 2pi. This reverses phi and
preserves measure. Symmetrizing the integrand for W and applying
Tonelli to (1-phi^2)^(-1) yields

    W=sum_(n>=0) p_(2n).                                    (IP12)

The finiteness will also follow from the next tail bound. On phi>=0,
phi^(2n)<=[exp(-(1-phi))]^(2n).
Using 1-cos theta>=2 theta^2/pi^2 on [-pi,pi], extending a positive
Gaussian integral to R^3, and using the preceding symmetry gives

    p_(2n)
       <= 2/(2pi)^3 integral_R^3
                                 exp[-4n|k|^2/(3pi^2)] dk
       = (3pi)^(3/2)/(32 n^(3/2)),              n>=1,
    sum_(n>N)p_(2n) <= (3pi)^(3/2)/(16 sqrt(N)).              (IP13)

The finite terms have an exact integer formula, from counting return
walks of length 2n and then grouping two of the three coordinates:

    p_(2n)=binom(2n,n)/36^n *
                    sum_(j=0)^n binom(n,j)^2 binom(2j,j).    (IP14)

Equivalently the numerator before dividing by 6^(2n) is
sum_(i+j+k=n)(2n)!/(i!^2 j!^2 k!^2). Vandermonde's identity gives
IP14, so no guessed recurrence is used.

The accompanying exact-integer checker evaluates IP14 for N=1024
and certifies

    sum_(n=0)^1024 p_(2n) < 751/500.

Since pi<22/7 and sqrt(3pi)<31/10, the IP13 tail is at most
1023/17920. Hence

    W < 751/500+1023/17920
      = 698471/448000 < 39/25,
    beta_c < 13/50.                                        (IP15)

All displayed finite comparisons are rational. In particular this
does not use a simulated critical temperature, a numerical Watson
quadrature, or its quoted decimal evaluation.

## 5. Explicit actual-model moment above one

Because tanh b<b for b>0, IP15 implies 0<t<13/50. For
1<=q<=101/100 and 0<t<=13/50 the derivative of lambda_q(t) is
positive: after division by its positive prefactor its sign is that of

    (2-q)-(10-q)t^2
       >= 99/100-(899/100)(13/50)^2
       =95569/250000 >0.

Also lambda_q(t) increases with q for fixed 0<t<1. Finally the
following is an exact rational comparison, again checked by the
certificate:

    [lambda_(101/100)(13/50)]^100
       =5^100(13/50)^99[1-(13/50)^2]^400 <1.                (IP16)

It follows that lambda_q(t)<1 for every 1<=q<=101/100. Thus IP9
holds unconditionally in the actual critical model throughout this
explicit interval, and IP10 holds as well. One can leave lambda_q(t)
in the bounds or replace it by the common strictly subunit constant
lambda_(101/100)(13/50).

This gives a vanishing contribution from every finite induced path
support across all of space, including arbitrary turns, lengths and
multiple queried contacts. It does not bound branched or cyclic
supports and is not global likelihood UI. The earlier straight-family
high-q obstruction is consistent: this theorem uses a small interval
strictly above one and the exponential 5^ell path count.

## 6. Sources and reproducibility

- Primary IR source: https://math.caltech.edu/SimonPapers/65.pdf .
  Directly read Section 2 Hamiltonian and Theorem 3.1 (3.1)–(3.3),
  printed pages 81,85–86 (PDF zero-based pages 2,6,7).
  DOI: https://doi.org/10.1007/BF01608557 .
  No numerical value from that paper is an input.
- Exact current law and selected-scale inputs: the preceding own
  [component-likelihood-low-moment-budget.md](component-likelihood-low-moment-budget.md), author SHA256
  6a658e8b6f2cfc53ad39d115ee8dbe072f2d6bcbbb7eefa1921a2b4aac388b54,
  Git blob 3d4e3dcbf6a0bd1e507e9678f8302e38a5b86555, LM1–2,
  LM4 and LM8. Its pinned peer sources and independent review are
  inherited only for those inputs, not as sources of this extension.
- New constant certificate: check_induced_path_ir_constants.py;
  from this unit run: `uv run --offline python checks/check_induced_path_ir_constants.py`.
  Deterministic exact result: [induced-path-ir-constants.json](../output/induced-path-ir-constants.json).
  It verifies IP14–16 arithmetic; the analytic tail, normalization
  and support-law arguments are mathematical proofs above.
