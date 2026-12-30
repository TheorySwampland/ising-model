# A monotone envelope strengthens native variance recurrence

Date: 2026-10-06. Research batch 13. Model: the prescribed infinite-volume free-box, zero-field nearest-neighbor Ising state on Z³ at its fixed critical inverse temperature. Every observation width is real. This is a new scratch manuscript for the independent 3.3.2 unit; no pre-existing repository file is changed.

## 1. Result and its place in the original problem

Write

\[
G(x)=\mathbb E\sigma_0\sigma_x,\qquad
H_N=\sum_{x\in\mathbb Z^3}G(x)e^{-|x|^2/(4N^2)},\qquad
V_N=\mathbb E\left(\sum_xe^{-|x|^2/(2N^2)}\sigma_x\right)^2.
\tag{VE1}
\]

For a measurable set of widths E, its lower logarithmic density is

\[
\underline d_{\log}(E)=\liminf_{T\to\infty}\frac1T
\int_1^{e^T}\mathbf1_E(N)\,\frac{dN}{N}.
\tag{VE2}
\]

**Native recurrence theorem.** For every fixed \(0<\rho<2/3\), there is a constant \(a_\rho>0\), depending only on rho and the fixed model, such that

\[
\boxed{
\underline d_{\log}\{N:V_N\ge a_\rho N^{9/2}\}\ge\rho.
}
\tag{VE3}
\]

This strengthens the same actual-model recurrence in the batch-12 proof, whose density could be any rho below 1/4. The new input to its occupation argument is the already retained all-ratio sliding infrared inequality. A comparable future supremum converts that inequality into a true monotone envelope. Bounding the gain of the envelope's memory over a complete high excursion improves the density again, from the intermediate value 1/2 to 2/3.

The threshold in (VE3) can depend on rho. No single positive threshold with density at least 2/3 is asserted. No all-tail lower bound, regular variation, exponent limit, fixed pure-power amplitude, or field-law convergence is inferred.

## 2. Exact native input

The following inputs concern the same fixed covariance in (VE1).

First, square completion and Poisson summation give

\[
V_N=\pi^{3/2}N^3H_N(1+e_N),\qquad
|e_N|+|\partial_{\log N}e_N|\le Ce^{-cN^2}\quad(N\ge1).
\tag{VE4}
\]

The exact positive real-space sum and its positive covariance Fourier measure give

\[
0\le h_N:=\partial_{\log N}\log H_N\le3
\quad\text{for every }N>0.
\tag{VE5}
\]

For specificity, the Fourier formula retaining every Poisson term is

\[
\frac{H_{\sqrt s}}{(4\pi)^{3/2}s^{3/2}}
=\int_{\mathbb T^3}\sum_{m\in\mathbb Z^3}e^{-s|p+2\pi m|^2}\rho_G(dp).
\tag{VE6}
\]

It is a decreasing positive Laplace transform in s. Differentiation at positive s is justified using a smaller positive exponential parameter. The nonnegative real-space derivative gives the lower half of (VE5). These arguments, including the differentiated error in (VE4), are written completely in GM9–GM15 of [the radius-memory proof](https://github.com/TheorySwampland/ising-model/blob/e9edc94d1622c33f8b807ad1bb9c20044298184e/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/gaussian-radius-memory.md).

Second, put \(\chi_R=\sum_{|x|_\infty\le R}G(x)\). Aizenman–Duminil-Copin, arXiv:1912.07973v4, Theorem 5.6, equation (5.24), gives

\[
\frac{\chi_L}{L^2}\le C_{\mathrm{IR}}\frac{\chi_K}{K^2}
\qquad(L\ge K\ge1\text{ integers}).
\tag{VE7}
\]

The theorem holds for nearest-neighbor ferromagnets in d>2 and beta at or below criticality. Its factor 1/beta is a fixed constant at the prescribed beta_c. This is an all-ratio statement with one constant, not an iteration of fixed-ratio losses.

Third, the actual smaller-width memory from GM21–GM29 will be used without discarding its ultraviolet head. Set

\[
y(t)=e^{-3t/2}H_{e^t},\qquad
Z(t)=z_0e^{-t/2}+\int_0^t e^{-(t-r)/2}y(r)\,dr\quad(t\ge0),
\tag{VE8}
\]

where z_0 is a sufficiently large fixed positive constant. There exist \(c_0>0\) and \(t_0<\infty\) such that

\[
\boxed{y(t)[y(t)+Z(t)]\ge c_0\quad(t\ge t_0).}
\tag{VE9}
\]

The native origin of (VE9) matters. If

\[
K_N=\sum_x\frac{G(x)e^{-|x|^2/(4N^2)}}{\sqrt{1+|x|^2}},\qquad
I_N=NK_N/H_N,
\]

the d=3 critical specialization of Duminil-Copin–Panis, arXiv:2404.05700v2, Theorem 1.3(1.13), combined with MMS and exact shell counting, gives

\[
H_N^2(1+I_N)\ge cN^3.
\tag{VE10}
\]

The positive gamma integral gives the exact relation

\[
I_N=\frac1{\sqrt\pi}\int_0^1\frac{H_{uN}}{H_N}
\frac{e^{-(u^{-2}-1)/(4N^2)}}{u^2\sqrt{1-u^2}}\,du.
\tag{VE11}
\]

Its widths below one contribute a bounded term to K_N, retained in z_0. For widths between one and N, write u=e^{-s} and use \(-3/2\le(\log y)'\le3/2\) to bound the integrable singularity at s=0 by a constant times y(t). On s≥1 the remaining kernel is bounded by a constant times e^{-s/2}. Thus

\[
K_{e^t}e^{-t/2}\le C[y(t)+Z(t)],
\]

and (VE10) yields (VE9). The complete derivation and its source-partition and off-axis transfer-matrix check are retained in GM16–GM29 and [the independent memory review](https://github.com/TheorySwampland/ising-model/blob/e9edc94d1622c33f8b807ad1bb9c20044298184e/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/review-gaussian-radius-memory.md). No replacement stochastic model is being introduced by the deterministic envelopes below.

## 3. From sliding infrared to an actual future envelope

First pass (VE7) to all positive real Gaussian widths above one. There are fixed constants c,C>0 such that

\[
c\chi_{\lfloor N\rfloor}\le H_N\le C\chi_{\lfloor N\rfloor}
\qquad(N\ge1).
\tag{VE12}
\]

For the lower bound retain the cube of radius floor(N); its Gaussian weight is at least e^{-3/4}. For the upper bound, keep that inner region and partition the remaining lattice into infinity-norm shells with radii comparable to \(2^jN\). Their Gaussian factors are at most \(e^{-c4^j}\). Equation (VE7) bounds the susceptibility of the j-th enlarged cube by \(C4^j\chi_{\lfloor N\rfloor}\), with the same fixed constant before the summation. The resulting positive series converges. Rounding changes only a fixed constant because \(N/\lfloor N\rfloor\le2\). The compact range \(1\le N\le2\) is covered by increasing the constant if necessary.

Consequently there is one \(C_A\ge1\) such that

\[
\frac{H_M}{M^2}\le C_A\frac{H_N}{N^2}
\qquad(M\ge N\ge1\text{ real}).
\tag{VE13}
\]

Put

\[
a(t)=e^{-2t}H_{e^t},\qquad
A(t)=\sup_{u\ge t}a(u),\qquad
Y(t)=e^{t/2}A(t)\quad(t\ge0).
\tag{VE14}
\]

The supremum is finite: (VE13) gives \(a(u)\le C_Aa(t)\) for every u≥t. Positivity and the choice u=t give

\[
\boxed{a(t)\le A(t)\le C_Aa(t),\qquad y(t)\le Y(t)\le C_Ay(t).}
\tag{VE15}
\]

The function A is nonincreasing because its supremum is over a decreasing family of sets. Its regularity can be checked without assuming that the supremum is attained. Equation (VE5) gives

\[
-2\le(\log a)'=h_{e^t}-2\le1.
\tag{VE16}
\]

For \(s\ge0\), every u≥t belongs to one of two classes. If u≥t+s then \(A(t+s)\ge a(u)\). If t≤u<t+s then (VE16) gives

\[
A(t+s)\ge a(t+s)\ge e^{-2(t+s-u)}a(u)\ge e^{-2s}a(u).
\]

Taking the supremum over all such u yields

\[
\boxed{e^{-2s}A(t)\le A(t+s)\le A(t).}
\tag{VE17}
\]

Thus log A is 2-Lipschitz on [0,infinity). In particular A is continuous, measurable, and locally Lipschitz, with derivative almost everywhere. Multiplying (VE17) by the exponential factor in Y proves

\[
\boxed{-\frac32\le(\log Y)'\le\frac12\quad\text{almost everywhere}.}
\tag{VE18}
\]

The future supremum is used only as a deterministic comparison function. All inequalities ultimately return through (VE15) to the same actual covariance H_N. No future limit or extremizing scale is assumed to exist.

## 4. Memory of the envelope

Choose one fixed

\[
w_0\ge\max\{z_0,Y(0),1\},
\]

and define

\[
W(t)=w_0e^{-t/2}+\int_0^t e^{-(t-r)/2}Y(r)\,dr.
\tag{VE19}
\]

Then W is continuously differentiable and

\[
W'=Y-W/2,\qquad W\ge Z.
\tag{VE20}
\]

The comparison W≥Z uses Y≥y and the retained initial head. More strongly, W≥Y. Indeed Q=W-Y is locally absolutely continuous, Q(0)≥0, and (VE18) gives

\[
Q'=Y-W/2-Y'\ge (Y-W)/2=-Q/2
\quad\text{almost everywhere}.
\]

The derivative of e^{t/2}Q is nonnegative almost everywhere, so Q≥0. Therefore

\[
\boxed{W\ge Y,\qquad -1/2<(\log W)'=Y/W-1/2\le1/2.}
\tag{VE21}
\]

By (VE9), (VE15), and W≥Z,

\[
Y(Y+W)\ge c_0\quad(t\ge t_0).
\]

Since Y²≤YW, set \(c_*=c_0/2\) to obtain

\[
\boxed{YW\ge c_*,\qquad W\ge\sqrt{c_*}\quad(t\ge t_0).}
\tag{VE22}
\]

The second lower bound follows from W²≥YW. There is no limiting argument at the lower barrier.

Fix eta>0 so small that

\[
\epsilon_\eta:=\eta^2/c_*<1/2,\qquad
b_\eta:=1/2-\epsilon_\eta>0.
\tag{VE23}
\]

On a low time, defined by Y(t)≤eta, equation (VE22) gives

\[
\boxed{(\log W)'\le\epsilon_\eta-1/2=-b_\eta.}
\tag{VE24}
\]

Combining just (VE21), (VE24), and the lower barrier already gives high-time lower density at least \(b_\eta/(1/2+b_\eta)\), approaching 1/2. The next section keeps both endpoints of each complete high excursion and gives a strictly better bound.

## 5. Exact gain over a complete high excursion

Let (a,b) be any bounded connected component of the open set \(\{t>t_0:Y(t)>\eta\}\) whose two endpoints lie in the tail where (VE22) holds. Suppose Y(a)=Y(b)=eta, and put D=b-a. Absolute continuity of log Y and the two slope bounds in (VE18) give, for 0≤r≤D,

\[
Y(a+r)\le\eta\min\{e^{r/2},e^{3(D-r)/2}\}.
\tag{VE25}
\]

Solve the linear ODE in (VE20) over this interval:

\[
W(b)=e^{-D/2}W(a)+\int_0^D e^{-(D-r)/2}Y(a+r)\,dr.
\tag{VE26}
\]

The two exponentials in (VE25) meet at r=3D/4. Direct integration gives

\[
\begin{aligned}
I(D)&:=\int_0^D e^{-(D-r)/2}\min\{e^{r/2},e^{3(D-r)/2}\}\,dr\\
&=e^{-D/2}\int_0^{3D/4}e^r\,dr+
\int_{3D/4}^De^{D-r}\,dr\\
&=2e^{D/4}-1-e^{-D/2}\\
&\le2(e^{D/4}-e^{-D/2}).
\end{aligned}
\tag{VE27}
\]

The final inequality uses e^{-D/2}≤1. At the left endpoint, (VE22) gives W(a)≥c_*/eta. Hence

\[
\begin{aligned}
\frac{W(b)}{W(a)}
&\le e^{-D/2}+\frac{\eta^2}{c_*}I(D)\\
&\le(1-2\epsilon_\eta)e^{-D/2}+2\epsilon_\eta e^{D/4}\\
&\le e^{D/4}.
\end{aligned}
\tag{VE28}
\]

Here \(0\le2\epsilon_\eta<1\), so the penultimate expression is a convex combination of two numbers at most e^{D/4}. Thus every complete high excursion obeys

\[
\boxed{\log W(b)-\log W(a)\le\frac14(b-a).}
\tag{VE29}
\]

This controls its total gain. It does not assert the false pointwise strengthening \((\log W)'\le1/4\) during the excursion. The nonpositive endpoint-dependent contribution in (VE28) is what prevents a fixed constant loss from accumulating over many short excursions.

## 6. Occupation estimate, including arbitrary final times

Let \(E_\eta=\{t\ge t_0:Y(t)>\eta\}\). If Y(t)>eta on an eventual tail, its density is one and the claim is immediate. Otherwise choose one fixed S≥t_0 with Y(S)≤eta. For any T≥S satisfying Y(T)≤eta, the high set inside (S,T) is a countable disjoint union of bounded open intervals. Continuity ensures Y=eta at each endpoint. Each interval satisfies (VE29).

There is no finite-component assumption in this step. The derivative of log W lies in [-1/2,1/2] by (VE21), so it is absolutely integrable on [S,T]. Countable additivity of the Lebesgue integral permits summing (VE29) over every component. Equation (VE24) applies on the complementary low set, including any positive-measure level set Y=eta. Writing

\[
m_\eta(S,T)=|E_\eta\cap[S,T]|,
\]

gives

\[
\log W(T)-\log W(S)
\le\frac14m_\eta(S,T)-b_\eta[(T-S)-m_\eta(S,T)].
\tag{VE30}
\]

By the lower barrier in (VE22),

\[
\boxed{
m_\eta(S,T)\ge r_\eta(T-S)-C_S,
\qquad
r_\eta=\frac{b_\eta}{1/4+b_\eta},
}
\tag{VE31}
\]

at every such low final time. One may take

\[
C_S=\frac{\max\{0,\log W(S)-\tfrac12\log c_*\}}{1/4+b_\eta}.
\]

For a final time T in the high set, let a be the left endpoint of its current high component after S. The endpoint a has Y(a)=eta, and the entire interval (a,T] is high. Applying (VE31) at a gives

\[
\begin{aligned}
m_\eta(S,T)&=m_\eta(S,a)+(T-a)\\
&\ge r_\eta(a-S)-C_S+(T-a)\\
&\ge r_\eta(T-S)-C_S.
\end{aligned}
\tag{VE32}
\]

The same argument handles a final unbounded high component. Thus (VE31) holds for every T≥S, without an endpoint subsequence. The omitted fixed initial interval has zero density. We have proved

\[
\boxed{
\liminf_{T\to\infty}\frac1T|E_\eta\cap[0,T]|
\ge\frac{1/2-\eta^2/c_*}{3/4-\eta^2/c_*}.
}
\tag{VE33}
\]

As eta decreases to zero the right side tends to 2/3. For example \(\eta^2/c_*=1/8\) gives density at least 3/5. Given rho<2/3, choose one sufficiently small fixed eta so that the right side of (VE33) is at least rho.

Finally, (VE15) gives

\[
\{Y(t)>\eta\}\subseteq\{y(t)>\eta/C_A\}.
\]

For all sufficiently large N, (VE4) gives \(1+e_N\ge1/2\). Therefore the high set is contained, up to a fixed initial interval, in

\[
\left\{N:V_N\ge\frac{\pi^{3/2}\eta}{2C_A}N^{9/2}\right\}.
\tag{VE34}
\]

This proves (VE3), with \(a_\rho=\pi^{3/2}\eta/(2C_A)\). The change N=e^t is exact for all real widths; no discretization of scales is introduced.

## 7. Source audit and mathematical boundary

The manuscript was developed after completely reading AGENTS.md, the own-unit ENTRY.md, the exact target, GM1–GM46, the full positive-radius moment supplement, their complete independent reviews, and the own-unit exact Gaussian variance spectral proof. The current status was inspected for the remaining obligations. The native source-audit was searched for existing envelope or occupation results; the present all-ratio future envelope and complete-excursion estimate were not found as retained statements.

Primary source checks performed for this manuscript:

* [Aizenman–Duminil-Copin, arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4): the critical-state passage, Proposition 5.3, Corollary 5.5, and the complete displayed proof of Theorem 5.6 were reopened. The adopted inequality is (5.24). Its printed intermediate (5.35) has the previously audited Fourier-volume prefactor defect; the correct change of variables, after multiplying by L^d, has factor (L/ell)^2. The already retained `review-fourth-moment-variance.md` records that correction. No d=4 Gaussian-limit theorem is used.
* [Duminil-Copin–Panis, arXiv:2404.05700v2](https://arxiv.org/html/2404.05700v2): the sharp-length definition and L(beta_c)=infinity, Theorem 1.3 with its derivation, the reflected switching argument, and the random-domain source/vacuum partition cancellation were reopened. The adopted memory input remains the complete earlier GM proof. Its independent review supplies the legitimate quadratic transverse transfer-measure proof of the off-axis gradient estimate, so positivity of a single off-axis spectral entry is not assumed here.

This is a theorem about the prescribed covariance. It introduces no alternate covariance, no simulation, and no additional stochastic current limit. The new operations are a deterministic future supremum, an explicitly solved positive memory equation, and an occupation estimate returning to the native variance.

The strengthened density does not imply that the exceptional scales disappear. In particular, it does not establish any of the following missing assertions:

* regular variation of V_N along every positive real scale ratio;
* convergence of the effective exponent \(k_N=\tfrac12\partial_{\log N}\log V_N\);
* a Cauchy bound for \(\int(k_N-\kappa)\,dN/N\), needed for a finite nonzero fixed pure-power amplitude;
* the signed macroscopic surplus-radius identity or an integrable estimate for its actual right side;
* a persistent non-Gaussian anchor or a unique full limiting field law.

The exact fixed-amplitude primitive therefore remains an original open obligation. The gain in (VE3) is an unconditional restriction on how frequently sufficiently low variance can occur, rather than an assumed exponent being renamed as a conclusion.
