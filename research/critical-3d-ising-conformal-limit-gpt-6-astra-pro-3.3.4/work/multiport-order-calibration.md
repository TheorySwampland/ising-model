# Three-port conditional ordering can reverse on one boundary edge

Date: 2026-10-08 UTC. Research batch 12. Author: even12. **Status: exact finite proof candidate; independent non-author review pending.** The original three-dimensional critical conformal-limit problem remains open.

This note rules out a specific pointwise route for extending [boundary-covariance-minimum.md](boundary-covariance-minimum.md) to an arbitrary number of boundary ports. On a five-spin zero-field two-body ferromagnet with seven positive finite couplings, changing one boundary spin can increase the conditional pair moment while decreasing the product of conditional magnetizations. The absolute change in the former can also be larger.

The example does **not** refute the averaged inequality
\[
\operatorname{Var}_\nu E[XY\mid B]
\le\operatorname{Var}_\nu\{E[X\mid B]E[Y\mid B]\}.
\tag{MP1}
\]
Its actual zero-field boundary marginal gives a strictly negative left-minus-right difference, computed exactly below. This is a finite three-port calibration, not a critical cubic Ising counterexample.

## 1. Exact graph and physical weights

Take internal vertices \(D=\{X,Y\}\), boundary \(B=\{U,V,W\}\), and no other vertices. The seven edges and their weights are

| Edge | \(v_e=e^{2J_e}\) |
| --- | ---: |
| XY | 3 |
| XU | 4 |
| XV | 2 |
| XW | 3 |
| YU | 4 |
| YV | 4 |
| YW | 6 |

All unlisted couplings are zero. In particular there are no edges among U, V, W. Every listed coupling is the finite positive number \(J_e=\tfrac12\log v_e\). The original zero-field probability is proportional to \(\exp(\sum_eJ_e\sigma_i\sigma_j)\).

Removing the common constant \(\prod_e e^{-J_e}\), the exact physical weight becomes
\[
\mathcal W(\sigma)
=\prod_{e=ij}v_e^{\mathbf1_{\{\sigma_i=\sigma_j\}}}.
\tag{MP2}
\]
This factor removal is independent of every spin and boundary configuration. Thus integer enumeration with MP2 gives both the conditional kernels and the actual original boundary marginal. There is no chosen replacement boundary law.

Write
\[
m_X(\tau)=E[X\mid B=\tau],\qquad
m_Y(\tau)=E[Y\mid B=\tau],
\]
\[
H(\tau)=E[XY\mid B=\tau],\qquad
Y_B(\tau)=m_X(\tau)m_Y(\tau).
\tag{MP3}
\]
The subscript on \(Y_B\) distinguishes this product from the internal spin named Y.

## 2. A single boundary flip gives opposite changes

Consider the adjacent boundary configurations
\[
\tau=(+,-,-),\qquad \tau'=(+,+,-)
\]
in the order \((U,V,W)\). Only V changes.

For \(\tau\), the four internal weights in the order
\((X,Y)=(+,+),(+,-),(-,+),(-,-)\) are
\[
(48,96,24,432),\qquad Z_D(\tau)=600.
\tag{MP4}
\]
For \(\tau'\), the corresponding weights are
\[
(384,48,48,54),\qquad Z_D(\tau')=534.
\tag{MP5}
\]
Direct summation therefore gives

| Boundary | \(m_X\) | \(m_Y\) | \(H\) | \(Y_B=m_Xm_Y\) |
| --- | ---: | ---: | ---: | ---: |
| \((+,-,-)\) | \(-13/25\) | \(-19/25\) | \(3/5\) | \(247/625\) |
| \((+,+,-)\) | \(55/89\) | \(55/89\) | \(57/89\) | \(3025/7921\) |

Both conditional magnetizations increase, as ferromagnetic monotonicity requires. Their product decreases because the absolute values change differently. Explicitly,
\[
\Delta H=H(\tau')-H(\tau)=\frac{18}{445}>0,
\]
\[
\Delta Y_B=Y_B(\tau')-Y_B(\tau)
=-\frac{65862}{4950625}<0.
\tag{MP6}
\]
In addition,
\[
|\Delta H|-|\Delta Y_B|
=\frac{134388}{4950625}>0.
\tag{MP7}
\]
Thus H is not a nondecreasing function of \(Y_B\) on these boundary values, and the pointwise unit-increment comparison \(|\Delta H|\le|\Delta Y_B|\) fails even along one edge of the boundary hypercube. Centering either function by its mean does not change this obstruction.

This does not contradict the all-positive covariance minimum. At the two displayed mixed boundaries, the conditional covariances are respectively \(128/625\) and \(2048/7921\); their relative order is not an order asserted by that theorem. The all-positive theorem compares every boundary to the same positive endpoint. It does not compare arbitrary pairs of mixed boundaries.

## 3. The actual boundary marginal and the aggregate sign

The full partition sum after the common factor removal in MP2 is
\[
Z=\sum_\tau Z_D(\tau)=18306.
\tag{MP8}
\]
The following four representatives and their global sign reversals give all eight boundary configurations. A reversal changes the signs of both conditional magnetizations and leaves \(Z_D,\nu,H,Y_B\) unchanged.

| Boundary representative | \(Z_D\) | Actual \(\nu=Z_D/18306\) | \(m_X\) | \(m_Y\) | \(H\) | \(Y_B\) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| \((-,-,-)\) | 7035 | \(2345/6102\) | \(-2279/2345\) | \(-2327/2345\) | \(453/469\) | \(5303233/5499025\) |
| \((+,-,-)\) | 600 | \(100/3051\) | \(-13/25\) | \(-19/25\) | \(3/5\) | \(247/625\) |
| \((-,+,-)\) | 984 | \(164/3051\) | \(-35/41\) | \(-35/41\) | \(33/41\) | \(1225/1681\) |
| \((+,+,-)\) | 534 | \(89/3051\) | \(55/89\) | \(55/89\) | \(57/89\) | \(3025/7921\) |

This gives
\[
C=E_\nu H=\frac{307}{339},\qquad
R=E_\nu Y_B=\frac{12586011799}{14503953975}.
\]
Computing the centered squares with these same eight probabilities yields
\[
Q=\operatorname{Var}_\nu H
=\frac{2774600672}{196673615901},
\]
\[
\operatorname{Var}_\nu Y_B
=\frac{339010654475469205131111392}
       {9000352949464637756047828125},
\]
\[
\boxed{
Q-\operatorname{Var}_\nu Y_B
=-\frac{70678970184160247271870464}
        {3000117649821545918682609375}<0.
}
\tag{MP9}
\]
For orientation, the two variances are approximately \(0.01410764\) and \(0.03766637\). These decimal values are not used to determine the sign. Although the local obstruction has positive original probability, other boundary configurations compensate in the aggregate. A failure on one boundary edge cannot by itself determine the sign of a full variance or a fully averaged Dirichlet form.

## 4. Consequence for the general-boundary proof route

In the notation of [the boundary-minimum note, BC37](boundary-covariance-minimum.md), put \(d=c_0-c(\tau)\) and \(Y_B=m_1m_2\). The exact identity is
\[
Q-\operatorname{Var}_\nu Y_B
=\operatorname{Var}_\nu d
 -2\operatorname{Cov}_\nu(Y_B,d).
\tag{MP10}
\]
The all-positive covariance comparison gives a useful pointwise range for d. It does not provide the particular averaged covariance lower bound needed to make MP10 nonpositive. MP6–MP7 show that one cannot obtain that averaged inequality by asserting either an arbitrary-boundary ordering of H with \(Y_B\) or pointwise domination of their single-spin boundary differences.

The exact two-port argument remains valid: its even function space has one nonconstant mode. With three ports, there are already distinct mixed configurations on which the changes can have opposite signs. Any successful general extension must retain further information about the actual boundary law or the conditional kernel. The present calculation leaves MP1, the separate nonlinear conditional-magnetization fourth-moment question, and the unrestricted bound \(Q\le r_1r_2+R^2\) unresolved.

## 5. Reproducible verification and source boundary

The [minimal Fraction checker](../check/multiport_order_calibration.py) enumerates exactly the 32 physical spin configurations of this one graph, groups them into its eight boundary states, and checks the displayed opposite increments and excess. It also verifies the exact negative aggregate difference to prevent misreporting this as a counterexample to MP1. The [result JSON](../check/multiport_order_calibration_result.json) contains all boundary numerators, probabilities, conditional moments, and aggregate fractions.

There is no numerical coupling estimate, Gaussian proxy, artificial boundary measure, or hidden source normalization. The floating exploration that found a nearby candidate is not used in the proof and remains outside this note. No broader enumeration is needed for the local obstruction. The only conceptual reference is the already independently reviewed own boundary-minimum argument; the calculation itself is self-contained and uses no new external theorem. A separate non-author review must check this new exact calibration before it is adopted.
