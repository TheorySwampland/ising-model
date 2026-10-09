# A testing obstruction for source-independent repair of free blocks

Unit **Ising 3.3.8**, batch 07. Author: **retained07**.
Date: 2026-10-09 UTC. This is a new analytic contribution for review,
kept separate from the frozen RE manuscript until its placement is
settled. It is not a nonauthor review or a completed publication claim.

## 1. The two experiments

Use the original Gaussian source and fixed reference from RE21--RE25:
\[
 X_L=\Gamma_L^{-1}\sum_x e^{-|x|^2/L^2}\sigma_x,
 \qquad v_L=E_0X_L^2\in[v_*,v^*],\quad v_*>0.
\]
Let \(\mu_{L,\theta}\propto e^{\theta X_L}\mu_0\).
Let \(\pi_{L,\theta}\) be either its actual full-grid marginal or the
actual marginal of the nonlinear statistic \(T=P_rX_L\).

Separately, delete every edge between side-\(r\) cubes, as in FW27.
Let \(\lambda_{L,0}\) be the product of those zero-field free Ising
block laws, and set
\(\lambda_{L,\theta}\propto e^{\theta X_L}\lambda_{L,0}\), using
the same deterministic coefficients and the same original \(\Gamma_L\).
This is an explicitly different comparison model. All statements about
its source likelihood are made relative to its own zero-source product
law. The infinite source is summable at each fixed \(L\), so these
likelihoods and the following entropies are well-defined.

Put
\[
 B_{L,r}=\chi_r\Gamma_L^{-2}\sum_x e^{-2|x|^2/L^2}
       \le C\frac{\chi_r}{\chi_{\lfloor L\rfloor}}.
 \tag{FB1}
\]
This bounds RE25's grid residual budget \(b\), since FB1 also includes
the coefficients on observed sites. Assume only \(B_{L,r(L)}\to0\).
For example, every integer \(r(L)=o(L^{2/3})\) qualifies by the already
proved original susceptibility bounds. The scale \(L\) remains real.

## 2. The original experiment distinguishes opposite source signs

Use total variation in the convention
\(\|\nu-\eta\|_{\rm TV}=\sup_A|\nu(A)-\eta(A)|\).
Since the original law is spin-flip invariant, its source partition
function \(F_L(\theta)\) is even. Therefore
\[
 \|\mu_{L,\theta}-\mu_{L,-\theta}\|_{\rm TV}
       =\frac{E_0|\sinh(\theta X_L)|}{F_L(\theta)}.
 \tag{FB2}
\]
The original positive-source Gaussian Laplace bound in RE24 gives
\(F_L(\theta)\le e^{v_L\theta^2/2}\).
Its Chernoff tail implies \(E_0X_L^4\le16v_L^2\).
Hölder interpolation gives
\[
 v_L=E_0|X_L|^2
 \le(E_0|X_L|)^{2/3}(E_0|X_L|^4)^{1/3},
 \quad E_0|X_L|\ge\sqrt{v_L}/4.
\]
Since \(|\sinh z|\ge|z|\), FB2 implies, for each fixed \(A<\infty\),
\[
 \|\mu_{L,\theta}-\mu_{L,-\theta}\|_{\rm TV}
 \ge c_A|\theta|,
 \quad c_A=\frac{\sqrt{v_*}}4 e^{-v^*A^2/2}>0,
 \qquad |\theta|\le A.
 \tag{FB3}
\]
No fourth-defect or non-Gaussian lower bound enters this estimate.

RE19 supplies the same zero-field reconstruction kernel for the two
observed signs, with each total variation error at most
\(|\theta|\sqrt{B_{L,r}}/2\). The triangle inequality and contraction
of total variation under this common kernel give
\[
 \boxed{
 \|\pi_{L,\theta}-\pi_{L,-\theta}\|_{\rm TV}
       \ge |\theta|(c_A-\sqrt{B_{L,r}}),
       \qquad |\theta|\le A.
 }
 \tag{FB4}
\]
The right side may be negative at finite scale; the assertion becomes
informative once the residual budget is small.

## 3. Independent free blocks lose that testing information

For every real source strength \(s\), DSS inside the finite free
blocks, followed by their original-covariance upper bound, gives
\[
 \operatorname{Var}_{\lambda_{L,s}}X_L\le B_{L,r}.
 \tag{FB5}
\]
The covariance vanishes between distinct blocks. Within a block its
sum is bounded by \(\chi_r\) times the source square sum, exactly as
in FW28. Arbitrary signs of \(s\) are covered; no random boundary is
present. The summable source permits passage from finitely many blocks.

The exponential-family entropy formula along the interval between
\(-\theta\) and \(\theta\) yields
\[
 D(\lambda_{L,\theta}\Vert\lambda_{L,-\theta})
       \le2\theta^2B_{L,r},
 \qquad
 \|\lambda_{L,\theta}-\lambda_{L,-\theta}\|_{\rm TV}
       \le |\theta|\sqrt{B_{L,r}}.
 \tag{FB6}
\]
Thus even the entire infinite block configuration carries vanishing
information for this fixed pair of signs. No finite observation of the
product blocks can increase that distinguishability.

## 4. No parameter-independent postprocessing can repair the loss

Let \(Q_L\) be any Markov kernel from the block spin space to the
original grid-record space or to the scalar predictor-record space.
It may depend on \(L,r,\beta_c,g,\Gamma_L\), and on the chosen
positive magnitude \(\theta\), but it must be the same kernel for
the two signs. It need not be local or computationally efficient.
Define
\[
 e_L=\max_{\epsilon\in\{-1,1\}}
   \|Q_L\lambda_{L,\epsilon\theta}
                        -\pi_{L,\epsilon\theta}\|_{\rm TV}.
\]
Two applications of the triangle inequality and data processing give
\[
 \|\pi_{L,\theta}-\pi_{L,-\theta}\|_{\rm TV}
       \le2e_L+
          \|\lambda_{L,\theta}-\lambda_{L,-\theta}\|_{\rm TV}.
\]
Combining FB4 and FB6 proves
\[
 \boxed{
 e_L\ge\frac{|\theta|}{2}
             (c_A-2\sqrt{B_{L,r}}),
 \qquad
 \liminf_{L\to\infty}e_L\ge\frac{|\theta|c_A}{2}>0
 \quad(0<|\theta|\le A).
 }
 \tag{FB7}
\]
The bound is uniform over the chosen kernels. It rules out repairing
the independent-free-block experiment by any source-sign-independent
randomization. A procedure supplied with the unknown sign would be a
different experiment and is not covered by this statement.

The conclusion strengthens the already proved FW pressure loss to a
testing obstruction. It leaves the original interacting grid experiment
intact, and is compatible with either a Gaussian or a non-Gaussian
subsequential field law. It does not settle a physical-scale exponent,
fixed amplitude, or full-sequence convergence.

## 5. Evidence

The source inputs are RE19 and RE21--RE24 in
[retained-magnetic-experiment-batch-07.md](../work/retained-magnetic-experiment-batch-07.md),
and the complete already read FW27--FW31 in
[field-weighted-cut-batch-06.md](../work/field-weighted-cut-batch-06.md).
The new lower bound, entropy comparison, and data-processing argument
are fully derived above. No new external theorem, numerical critical
parameter, mathematical program, or repeated checker is used. The
contribution requires a complete nonauthor check before adoption.
