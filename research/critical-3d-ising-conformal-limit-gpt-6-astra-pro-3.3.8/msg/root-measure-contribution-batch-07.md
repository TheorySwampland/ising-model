# Gaussian pressure and zero-measure Abel transform

Unit Ising 3.3.8, batch 07, 2026-10-09 UTC. Mathematical contributor:
root. This is a contribution for magnetic07's developing complete
manuscript, not a nonauthor review or an independently certified result.
The author and root independently reached the measure-reconstruction
direction before exchanging it. The explicit Gaussian transform and
inversion below are root's contribution. Complete review remains pending.

The original critical free nearest-neighbor state, the fixed compact
reference, all real meshes and all target quantifiers remain those in
ENTRY.md and input/problem.md. No claim here proves the full target.

## 1. Original input and thermodynamic measure

Write phi(u) for the original uniform-field pressure difference per
vertex. PL06 and the independent FW06 construction give its existence,
continuity, and 0<=phi(u)<=u for u>=0. They also give

\[
 P(u)=\int_{\mathbb R^3}\phi(ue^{-|y|^2})\,dy,
 \qquad 0\le P(u)\le\pi^{3/2}u.                    \tag{A1}
\]

The new general measure-reconstruction lemma in magnetic07's manuscript
is to be applied twice. For a free cube B_N use Y_N=sum_(x in B_N)sigma_x
and its actual Lee--Yang factorization

\[
 E e^{zY_N}=\prod_j(1+\lambda_{N,j}z^2),\qquad
 \nu_N^{\rm th}=|B_N|^{-1}\sum_j\delta_{\lambda_{N,j}}.
                                                               \tag{A2}
\]

The finite source bound |Y_N|<=|B_N| gives the uniform potential bound
|B_N|^{-1}log E exp(uY_N)<=u. The thermodynamic limit therefore identifies
a unique positive measure nu_th on (0,infinity) such that

\[
 \phi(u)=\int_0^\infty\log(1+u^2t)\,\nu_{\rm th}(dt),
 \qquad u>0.                                           \tag{A3}
\]

This application has its own finite free-cube inputs; it does not assert
that a uniform infinite magnetic field is an l1 source tilt. The lemma
also identifies the Gaussian-source volume-density measure nu_g from
the limiting potential P. Its uniqueness is within positive measures
with integral log(1+t) finite and with no artificial endpoint atoms.
The no-escape bounds below pay that endpoint condition.

Indeed every positive measure whose logarithmic potential F obeys
F(u)<=B u satisfies, for a>0,

\[
 \nu([a,\infty))\le\frac{F(a^{-1/2})}{\log2}
 \le\frac{B}{\log2\sqrt a},\qquad
 \int_{(0,a]}t\,\nu(dt)
 \le\frac{a F(a^{-1/2})}{\log2}
 \le\frac{B\sqrt a}{\log2}.                          \tag{A4}
\]

The first bound uses log(1+t/a)>=log2 on t>=a. The second uses
log(1+t/a)>=(log2)t/a on 0<=t<=a. The latter follows from concavity of
log(1+s) and its chord between 0 and 1. Integration of the first tail
also bounds the log-weighted high tail by C B(1+log a)/sqrt(a), a>=1.
Thus both endpoint tightness and all local finiteness statements below
hold without assuming a critical exponent or finite Mellin moment.

## 2. Exact Gaussian transform of the measure

For Borel E contained in (0,infinity), define the positive measure

\[
 \widetilde\nu_g(E)=\int_0^\infty\int_{\mathbb R^3}
 1_{\{t e^{-2|y|^2}\in E\}}\,dy\,\nu_{\rm th}(dt).    \tag{A5}
\]

Tonelli and A3 identify its logarithmic potential with P in A1. In
particular its integral against log(1+lambda) is P(1)<infinity, proving
local finiteness before using measure uniqueness. Therefore

\[
 \nu_g=\widetilde\nu_g.                                \tag{A6}
\]

For a nonnegative compactly supported Borel test f on (0,infinity),
radial coordinates and s=2r^2 give

\[
 \int_{\mathbb R^3}f(te^{-2|y|^2})\,dy
 =\frac\pi{\sqrt2}\int_0^\infty s^{1/2}f(te^{-s})\,ds
 =\frac\pi{\sqrt2}\int_0^t
 \sqrt{\log(t/\lambda)}f(\lambda)\,\frac{d\lambda}{\lambda}.
                                                               \tag{A7}
\]

There is no atom at the upper endpoint: a single radial sphere at r=0
has zero volume. Tonelli now proves that nu_g is absolutely continuous:

\[
 \boxed{\quad
 \frac{d\nu_g}{d\lambda}(\lambda)
 =\frac\pi{\sqrt2\lambda}
 \int_{[\lambda,\infty)}
 \sqrt{\log(t/\lambda)}\,\nu_{\rm th}(dt),\quad\lambda>0.
 \quad}                                                     \tag{A8}
\]

An atom of nu_th at t=lambda makes zero contribution at that endpoint,
so the displayed closed tail is unambiguous. A4 pays the logarithmic
moment at infinity for each positive lambda. No density of nu_th itself
is assumed.

Let mu be the pushforward of nu_th by s=log t and put

\[
 H(x)=\frac{\sqrt2}{\pi}e^x\frac{d\nu_g}{d\lambda}(e^x)
     =\int_{[x,\infty)}\sqrt{s-x}\,\mu(ds).             \tag{A9}
\]

For x,y>=a the elementary inequality
|sqrt((s-x)_+)-sqrt((s-y)_+)|<=sqrt(|x-y|), and finite mu([a,infinity)),
give

\[
 |H(x)-H(y)|\le\mu([a,\infty))\sqrt{|x-y|}.            \tag{A10}
\]

Thus the Gaussian density has a canonical locally Holder-1/2 continuous
version on (0,infinity), even when the uniform-field measure has atoms.
This is a statement about the auxiliary zero-density measure, not the
smooth separated-point Schwinger kernels required by the original task.

## 3. Inversion without an unproved fractional-derivative rule

Define

\[
 I(x)=\int_x^\infty\frac{H(y)}{\sqrt{y-x}}\,dy.         \tag{A11}
\]

A4 gives H(y)<=C e^{-y/2}; hence A11 is finite. Applying Tonelli to
A9 and using y=x+(s-x)sin^2(theta) yields

\[
 \int_x^s\frac{\sqrt{s-y}}{\sqrt{y-x}}\,dy
 =\frac\pi2(s-x),\qquad
 I(x)=\frac\pi2\int(s-x)_+\,\mu(ds).                 \tag{A12}
\]

The right and left derivatives follow by dominated difference quotients
on any compact x interval. The tails there have finite mass and finite
first logarithmic moment by A4. Consequently

\[
 \boxed{\quad
 \nu_{\rm th}((t,\infty))=-\frac2\pi I'_+(\log t),
 \qquad
 \nu_{\rm th}([t,\infty))=-\frac2\pi I'_-(\log t).
 \quad}                                                     \tag{A13}
\]

The one-sided convention retains any original atom. It also proves that
the Gaussian transform is injective: its continuous density determines
all open and closed tails of nu_th.

As a consistency consequence, for every p>0, with both sides allowed
to be infinite, Tonelli in A5 gives

\[
 \int\lambda^{p/2}\,\nu_g(d\lambda)
 =\left(\frac\pi p\right)^{3/2}
   \int t^{p/2}\,\nu_{\rm th}(dt).                    \tag{A14}
\]

For the range 1<p<2, composing this with the elementary logarithmic
Mellin integral reproduces the factor from PL06. A14 adds no assertion
that these moments are finite in the thermodynamic limit.

## 4. Direct pressure inversion

There is also an inversion stated entirely in physical source pressure.
Put f(x)=phi(e^x). Radial coordinates s=|y|^2 in A1 give

\[
 P(e^x)=2\pi\int_{-\infty}^x\sqrt{x-y}\,f(y)\,dy.    \tag{A15}
\]

The bound f(y)<=e^y pays all integrals at minus infinity. Apply another
half-order integral and the same elementary sine substitution:

\[
 \int_{-\infty}^x\frac{P(e^y)}{\sqrt{x-y}}\,dy
 =\pi^2\int_{-\infty}^x(x-z)f(z)\,dz.                \tag{A16}
\]

Since phi is continuous for positive real arguments, twice differentiating
the final ordinary integral is justified, giving

\[
 \boxed{\quad
 \phi(e^x)=\frac1{\pi^2}\frac{d^2}{dx^2}
 \int_{-\infty}^x\frac{P(e^y)}{\sqrt{x-y}}\,dy.
 \quad}                                                     \tag{A17}
\]

This proves that the limiting Gaussian pressure retains the full
uniform-field equation of state. It does not supply a modulus of
continuity for the inverse under finite-scale errors or as u tends to
zero. Differentiating an uncontrolled error in A17 is not allowed.

## 5. Exact critical-tail boundary

For a fixed center and Q=L^2 Id write
nu_(L,c)=L^(-3) sum_j delta_(lambda_j^bare). At the fixed reference
normalization, lambda_j^norm=lambda_j^bare/Gamma_L^2. Hence the normalized
root count on a Borel set E away from zero is exactly

\[
 \sum_j1_{\{\lambda_j^{\rm norm}\in E\}}
 =L^3\nu_{L,c}(\Gamma_L^2 E).                         \tag{A18}
\]

Weak or vague convergence of nu_(L,c) on fixed root scales does not
control the right side on these moving sets. Its prefactor L^3 is also
essential. Neither the injectivity of A8 nor the unique thermodynamic
measure selects the normalized critical root law without a uniform tail
estimate at lambda of order Gamma_L^2. This is the precise missing
finite-scale estimate, not an assumed interchange of limits.

## 6. Role and source record

All calculations A4--A18 were derived directly here; no mathematical
program was run. PL06 and FW06 are existing original-state inputs with
complete nonauthor reviews. The positive fixed-source Lee--Yang product
retains the Newman ancestry already checked in PL06; no new claim is
made about the novelty of thermodynamic zero representations or classical
integral transforms. The new measure-reconstruction lemma and the present
contribution must both be checked in the final combined manuscript.

Root's targeted search returned DLMF transform entries and several
Lee--Yang density papers, mainly different-dimensional or numerical
models; no theorem from an unread abstract was adopted. The transforms
above use explicit positive integrals and elementary substitutions, so
no borrowed Tauberian or fractional inversion theorem is needed.
