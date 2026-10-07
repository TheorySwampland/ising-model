# Transverse cancellation result

The completed proof is in [transverse-cancellation.md](../work/transverse-cancellation.md). The independently reviewed component calculations are [transverse-rp-check.md](transverse-rp-check.md) and [gradient-comparison-check.md](gradient-comparison-check.md). No commits were made.

## Actual critical-state obstruction

In the exact infinite critical twist state, let \(L\) and \(R\) be the left and right vertical bonds of the frustrated plaquette. Then

\[
\mu L=a_\beta,\qquad \mu R=-a_\beta,\qquad\mu(LR)=0,
\qquad
a_\beta=(\cosh2\beta-q)/\sinh2\beta>0.
\]

The compensated transverse reflection sends \(L\mapsto-R\). Its centered spin-even half-space observable \(f=L-a_\beta\) therefore obeys

\[
\boxed{\mu(f\Theta_xf)=-a_\beta^2<0,\qquad
V_x=\frac{\sinh2\beta}{2q}(f-\Theta_xf).}
\]

The already proved \(q\le1\) gives a negative form at most \(-\tanh^2\beta\); the strict elementary-cost estimate improves that bound. This is a local counterexample in the actual critical state, and it uses exactly the constituent whose antisymmetric difference forms the vector. It is unaffected by the global sign ambiguity of the gauge lift. The other transverse coordinate reflection also fails on a centered horizontal-bond test.

Thus a transverse reflection-positive Cauchy–Schwarz/MMS step is false even after restricting to even observables or centering. The positive longitudinal spectral channel and undefected bulk reflection positivity remain intact.

## Two distinct comparison failures

* A proposed signed endpoint comparison that preserves the geometric dipole coefficients would bound the signed vector by a ferromagnetic **spin** dipole. It is false on the actual half-plane sign pattern restricted to a four-column free strip. At sufficiently large fixed \(\beta\), no finite coefficient can make it hold for all longitudinal separations. The proof compares its positive transfer spectra, and an exact two-slice coefficient-one counterexample is included. This is not a counterexample restricted to \(\beta_c\).
* The coefficient-one comparison to a ferromagnetic **energy** dipole is already false on the free two-slice cube for **every** \(\beta>0\), hence also in the critical coupling range. With \(F=R+L\), \(D_E=R-L\), exact enumeration and positive polynomial factorization prove \(\langle F_0F_1\rangle_\eta>\langle D_{E,0}D_{E,1}\rangle_+\). The strict difference begins at \(16\beta^4\), so this is not a low-temperature artifact. This second statement does not refute an enlarged coefficient or a theorem specific to infinite full \(\mathbb Z^3\).

The source comparison of Newman is still valid: it takes absolute covariance and absolute influence weights. Subtracting or differentiating that upper bound to manufacture a signed gradient bound is not a valid inference. The calculations above give concrete failures of the proposed replacements, rather than another unverified abstract criterion.

## Remaining scope

This investigation supplies obstructions rather than an improved decay exponent. The separate [spatial-folding proof](../work/replica-localization.md) now gives the actual \(O(n^{-2})\) bound through allocation FKG. That argument does not use either excluded transverse positivity or the coefficient-preserving comparisons. The findings therefore remain compatible with the stronger current estimate and the original continuum target.
