# Gaussian hypercontractivity: exact CH Section 4 extraction

Ising 3.3.3, batch 46. The text below is the complete, mathematically unchanged Section 4 of the CH author, including RH18–RH19. Only this unconditional analytical section is used by MP. The full exact author and its complete independent review are preserved in the [source archive](hypercontractivity-frozen.json); their unproved labelled RH10 is not adopted. See the [source audit](../matched-reference-source-audit.md) for complete roles and reading scope.

## 4. A self-contained Gaussian hypercontractive step

The Ornstein–Uhlenbeck semigroup is
`P_t f(y)=E f(e^{-t}y+sqrt(1-e^{-2t})Z)`, and multiplies degree n Hermite chaos by `e^{-nt}`. The dimension-independent estimate needed below is

\[
 \|P_t f\|_{1+e^{2t}}\le\|f\|_2.
 \tag{RH18}
\]

Here is a derivation to specify its use. For a positive smooth function g bounded above and below, Gaussian integration by parts and the semigroup give

\[
 \operatorname{Ent}_\gamma g
 =\int_0^\infty E\frac{|\nabla P_tg|^2}{P_tg}\,dt.
\]

The entropy limit at infinity is zero for this bounded class. The exact gradient commutation and conditional Cauchy–Schwarz bound the integrand by `e^{-2t} E(|grad g|^2/g)`. Integration yields `Ent f^2<=2E|grad f|^2` after setting `g=f^2` and using positive regularization/truncation. Now set `u=P_t f`, `p(t)=1+e^{2t}`. Differentiation and Gaussian integration by parts give

\[
 \frac d{dt}\log\|u\|_{p}
 =\frac{p'}{p^2}\frac{\operatorname{Ent}|u|^p}{E|u|^p}
 -(p-1)\frac{E[|u|^{p-2}|\nabla u|^2]}{E|u|^p}
 \le0,
\]

because the log-Sobolev inequality on `|u|^(p/2)` gives the factor `p^2/2`, and `p'=2(p-1)`. Positive smoothing of absolute values, followed by approximation in L2, covers signed f. This proves RH18. Thus for any finite chaos polynomial `F=sum F_n:H_n/n!` and `p>=2`,

\[
 \|F\|_p^2
 \le\sum_n(p-1)^n\frac{\|F_n\|_{\rm HS}^2}{n!}.
 \tag{RH19}
\]

Apply RH18 to the polynomial whose n-th tensor is `(p-1)^(n/2)F_n`, and use exact Hermite orthogonality. This argument needs no comparison of noninteger moments by entrywise tensor signs.

