# Collective allocation result

Full proof: [allocation-collective-lower.md](../work/allocation-collective-lower.md). No commit made.

For a nonnegative smear \(M\), pivots \(B\) outside its support, and
\(g_z=\langle M\sigma_z\rangle\), define
\(s_B=\max_u\sum_{v\ne u}G(u,v)\) and
\(\eta_B=\sum_{u<v}G(u,v)^2\).
The audited finite theorem is

\[
s_B\le1/2,\quad\eta_B\le1/64
\quad\Longrightarrow\quad
-\kappa_4(M)\ge\sum_{z\in B}g_z^4.
\]

The block calculation retains the complement-even conditional numerator, rather than using an invalid covariance projection. Wick/current recursion controls this error explicitly. The pointwise critical infrared bound permits a regular block of \(|B_N|\asymp N\) pivots in a side-\(N\) cube.

Combining with the primary-verified unconditional critical lower bound \(G_c(x)\gtrsim(1+|x|)^{-2}\) yields the actual smooth-field estimate

\[
-\kappa_4\!\left(c_0a^{3-\Delta}\sum_xf(ax)\sigma_x\right)
\ge c_f a^{7-4\Delta}.
\]

This replaces exponential fixed-path control by a polynomial growing-block certificate but still vanishes. It is not claimed optimal compared with all available fourth-cumulant lower bounds.

The certificate is the full allocation block covariance, obtainable from the ordinary spatial fold by sending its auxiliary reflection plane to infinity at fixed mesh. It does not lower-bound the previously retained two-neighbor FK subcertificate \(\mathcal I\). The growing-block theorem uses one repeated smooth profile, with four independently summed legs; no microscopic leg is inserted. A separate one-pivot formula allows four arbitrary nonnegative smooth profiles.

Independent review passed all block identities, constants, pairing estimates, grid packing, and remote-fold passage. Neighboring source-transport and information notes were consulted read-only without importing an unproved comparison. No critical nonvanishing lower bound or bulk non-Gaussian limit is claimed.
