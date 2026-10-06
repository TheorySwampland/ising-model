# A scoped screen of a 2026 exponent-certificate claim

2026-10-06. Source: Seer Kai, [Certified three-dimensional Ising critical exponents from harmonized bootstrap series and interval Monte Carlo](https://link.springer.com/article/10.1140/epjb/s10051-025-01109-8), published 2026-01-20. Inspection covers the public abstract, Appendix A, the displayed Appendix B remainder assertion, and linked release notes. The subscription body and executable artifacts were not inspected. No exponent interval is adopted.

## Two explicit checks

Appendix A states crossing as

\[
V_0+\sum_j a_jV_j=0,\qquad a_j\ge0,
\]

but calls \(\alpha(V_0)<0\), \(\alpha(V_j)\ge0\) an exclusion test. The scalar example \(V_0=-1,V_1=1,a_1=1,\alpha=\mathrm{id}\) satisfies both crossing and those signs. For this crossing convention, a sufficient exclusion test instead has \(\alpha(V_0)>0\) and nonnegative remaining terms.

Appendix B asserts, with \(M_r=\sup_{|w|=r}|f(w)|\) and degree-\(N\) Taylor polynomial \(P_N\),

\[
\sup_{|w|=r}|f(w)-P_N(w)|
\le\frac{M_r}{1-r}r^{N+1}.
\]

Take \(f(w)=w^2\), \(N=1\), \(r=1/2\). The two sides are \(1/4\) and \(1/8\). The displayed estimate therefore fails as written.

## Linked artifact scope

The author's [linked release notes](https://doi.org/10.13140/RG.2.2.36253.99045) label the bootstrap mode `CB_DEMO=1`, Monte Carlo mode `surrogate`, and `ACCEPT_STRICT=0`; strict bootstrap margins are deferred. These notes do not verify completed strict certificates. No archive was downloaded or executed.

These are local checks of specified public statements, not a review of the complete paper. Actual-lattice exponent existence, finite-size remainders, and lattice-to-CFT identification remain unverified by this source screen.
