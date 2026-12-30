# A positive prediction contrast on a free cubic square

Ising 3.3.3. Root contribution first communicated on 2026-10-11 UTC. This is a finite-graph calibration of the unpaid contrast in the already published CC identity, not a counterexample to the critical scaling-limit problem or to its actual completed-record average. The construction and its extension to all positive weights were supplied by root. The current source-response author subsequently checked the displayed algebra independently; that check is a collaborator check, not an independent publication review. No mathematical program was run.

## Fixed free graphs, observed set and common normalization

Let the four vertices in the cubic lattice be
\[
a=(0,0,0),\quad c=(1,0,0),\quad b=(1,1,0),\quad d=(0,1,0).
\]
Let H consist of the four edges ac, cb, bd, da, each with the same finite coupling J>0, at zero field and free boundary. Delete da and db to obtain H'. Thus d is isolated in H', and both deleted edges have their endpoints in the observed set B={a,b,d}. Put t=tanh J in (0,1).

For M=w_a sigma_a+w_b sigma_b+w_c sigma_c+w_d sigma_d, choose any common normalization V>0 and set
\[
q_H(B)=V^{-1}E_H[E_H(M\mid\sigma_B)^2],\qquad
W_H(B)=V^{-1}E_H\operatorname{Var}_H(M\mid\sigma_B),
\]
with the corresponding definitions on H'. Let
\[
D=[E_HM^2-E_{H'}M^2]/V.
\]
For nonnegative weights, D>=0 by the ordinary ferromagnetic deletion inequality. In particular V=E_HM^2 is an allowed common normalization for every nonzero nonnegative w. All means are zero by spin-flip symmetry. Total variance gives the exact identity
\[
q_H(B)-q_{H'}(B)-D=W_{H'}(B)-W_H(B).
\tag{FC1}
\]

## Direct calculation

Conditioning on B leaves only sigma_c unobserved in either graph. Consequently
\[
E(\sigma_c\mid\sigma_B)
=\tanh[J(\sigma_a+\sigma_b)]
=\frac{t}{1+t^2}(\sigma_a+\sigma_b),
\]
and the conditional variance of M, in either graph, is
\[
v_B=w_c^2\left[1-\frac{2t^2}{(1+t^2)^2}(1+\sigma_a\sigma_b)\right].
\tag{FC2}
\]
The observed weights cancel from this conditional variance, regardless of whether they are zero or strictly positive.

The high-temperature expansion on the length-two path gives G_H'(a,b)=t^2. On the square the only even edge sets are the empty set and the full cycle, while the two edge sets of boundary {a,b} are the two length-two paths. Hence
\[
G_H(a,b)=\frac{2t^2}{1+t^4},\qquad G_{H'}(a,b)=t^2.
\tag{FC3}
\]
Substitution into FC2, then FC1, yields
\[
\boxed{
q_H(B)-q_{H'}(B)-D
=\frac{w_c^2}{V}
\frac{2t^4(1-t^2)}{(1+t^2)(1+t^4)}>0
\quad\text{when }w_c>0.
}
\tag{FC4}
\]
In particular, all four weights can be strictly positive. They can also be the restriction to these four vertices of any positive Gaussian w_z=exp(-|z|^2/(2R^2)), R>0. The latter is a finite-graph statement and does not restore the infinite cubic model or its full Gaussian source.

For the special point source M=sigma_c and V=1, D=0 and the individual scores simplify to
\[
q_{H'}(B)=\frac{2t^2}{1+t^2},\qquad
q_H(B)=\frac{2t^2}{1+t^4}.
\tag{FC5}
\]
Thus a bound for this difference by a constant times D alone cannot hold for all nonnegative sources. FC4 also excludes the coefficient-one comparison q_H(B)<=q_H'(B)+D for arbitrary strictly positive sources.

## Scope of the conclusion

The published CC comparison fixes B=E_tau, H=H_k and H'=H_tau on an actual ordinary completed record and writes
q_H(E_k)-q_H'(B)=D+R-A,
where R=W_H'(B)-W_H(B) and A=q_H(B)-q_H(E_k)>=0. FC4 proves that a general deterministic sign claim R<=0 is false, even on a finite cubic subgraph and with every source weight positive. It does not establish a realization of this square comparison under the nominal NS policy, the equality B=E_k for any such record, a positive original-law frequency, or a positive averaged (R-A)_+. Those are separate requirements.

Nor does FC4 rule out estimates involving q_H'(B), deletion cost with a different coefficient under additional assumptions, a source-dependent geometric cost, or a bound after averaging over the actual critical original prior. It has no implication that the full infinite-volume Gaussian field or the original conformal-limit target is false.

The relevant old identity is CC C5-C8 in
[conditional-completion-and-unpaid-prediction-contrast.md](https://github.com/TheorySwampland/ising-model/blob/10ca00b79a25321da9d5e850f9a72963e11e7dde/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/conditional-completion-and-unpaid-prediction-contrast.md),
Git blob 0c50f52dc5a68506c991ce9db7a8ab6b8adbaaa0. Root personally read its full 91 LF in this continuation. The local calculation above is elementary and imports no new external theorem.
