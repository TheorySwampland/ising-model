# Checkpoint: pointwise rooted deficit and original collision occupation

2026-10-08 UTC. Ising 3.3.3. Working checkpoint by current_six_degree_continuation, **not a frozen/adopted manuscript or completed independent review**. Root recalculated the two translation arguments and their occupation consequence as an author-side check. The next active task is the separately assigned complete non-author review of conditional-current-likelihood; this checkpoint preserves the spatial argument until that review permits further work. No existing frozen file was changed.

## Read-only comparison of the four requested sources

OC, MS and PC were each freshly reread in full in two contiguous parts during this checkpoint; SX's complete author and complete review had just been fully read during LQ/AQ, and its entire author was freshly reread for AQ. Their exact identities are already in continuation5/collision-mass-laplace-source-identities.json and continuation6/adaptive-bubble-quantile-source-identities.json.

| Exact source | Statements actually present | Boundary relative to the present argument |
| --- | --- | --- |
| OC, critical-collision-occupation-budget.md, blob c63824888ac55f4063728e43da1e10a592d3295f, 382 LF | OC6--7 original occupation normalization/localization; OC9 pointwise **F** in a core; OC10 scalar source-deficit comparison; OC11--12 integrated conditional occupation liminf; OC13--14 centered bubble split | No separate uniform pointwise q_f(z)/D_f estimate is written; its occupation conclusion is integrated and uses a finite outer liminf. |
| MS, ordinary-fold-mesoscopic-source-separation.md, blob 7561d5417e1bf8fe1140139ada40ab6290694c3d, 314 LF | MS6--8 all-real-scale covariance/dilation estimates; MS9--17 a near-source error for the **ordinary-fold connector**, normalized by V^2 | This is not the present original collision-conditioned mark marginal or its q/D density; a one-mark bound would not by itself control distances between two random marks. |
| PC, positive-source-clock-and-defect-adoption.md, blob 3571a9631fc76917a80bf74ad92fb48e89237c91, 293 LF | PC1 positive-cone norms; PC2 scalar D comparisons of fixed profiles; later pair-plus-vacuum clocks and their plane limitation | No pointwise rooted fourth deficit is given. Its pair-current law is not the four-mark collision law used below. |
| SX, schwartz-self-source-mass-budget.md, blob 037aa29e1b389c023648ee979052c218202579df, 295 LF | SX7 positive-cone Minkowski; SX8 exact actual-law occupation sandwich; SX9--13 global F and exact covers; SX14 mixed directional contraction; SX15 integrated potential/core lower bound | These are the complete inputs. No same-level q_f(z)/D_f two-sided pointwise formula is written in this checked object. This limited intake is not a historical novelty claim about every unit or paper. |

## Actual model and notation

Use the prescribed infinite critical free nearest-neighbor zero-field state in dimension three, only **after fixed-real-R free outer exhaustion**. Fix a nonzero nonnegative Schwartz f and f_R(x)=f(x/R). Set D_R=-kappa_4(X_fR)>0, q_f,R(z)=-kappa_4(X_fR,X_fR,X_fR,sigma_z), F_f,R(z)=E(X_fR sigma_z). All sums have their fixed-R lattice-l1 meaning. Source restriction to an arbitrary random descendant is not translation invariant and is not a hypothesis of the normalized bounds below.

The exact positive-cone contraction, obtained by differentiating SX7 at a nonzero nonnegative summable a, is

    sum_z b_z q_a(z) <= D(a)^(3/4) D(b)^(1/4)       (a,b >= 0).

SX12 applies also to every fixed nonnegative polynomial-envelope observer of exponent greater than three, without smoothness. It compares D of each such fixed observer to D(f_R). In particular D(1_B_(cR)) is comparable to D_R for every fixed c>0, with all integer rounding and translations exact. For the lower comparison D_R <= C D(1_B_(cR)), one can directly cover f_R by integer translates of that cube and use Minkowski; the reference cube need not itself lie in f's core.

## Global upper bound for q alone

Choose a fixed N>3 and fixed nonnegative polynomial envelope H such that f(v-theta)<=H(v) whenever ||theta||_infinity<=1. For example a sufficiently large multiple of (1+||v||_infinity)^(-N) works by Schwartz decay. Then tau_u f_R<=H_R for every integer u in B_R. Translation invariance gives

    q_f,R(z) = q_(tau_u f_R)(z+u) <= q_H,R(z+u).

Average over u in B_R, and apply the contraction to b=1_(z+B_R):

    |B_R| q_f,R(z)
      <= sum_(w in z+B_R) q_H,R(w)
      <= D(H_R)^(3/4) D(1_(z+B_R))^(1/4)
      <= C_f D_R.

The box deficit is independent of z by integer translation. Thus q_f,R(z)/D_R <= C_f R^(-3), **uniformly for every lattice z**, for all sufficiently large real R. This statement involves q and D alone; the later susceptibility factor enters only through F.

## Uniform lower bound inside a buffered positive core

Choose z_0,r,m with f>=m on z_0+[-4r,4r]^3 and let Omega_R=(Rz_0+[-rR,rR]^3) intersect Z3. For z in Omega_R put k=floor(rR), psi_z=1_(z+B_k), phi_z=1_(z+B_(2k)); then f_R>=m phi_z for all sufficiently large real R.

For every w in z+B_k, the translate tau_(z-w) psi_z has support in z+B_(2k). Hence

    q_(psi_z)(w)=q_(tau_(z-w)psi_z)(z)
                  <=q_(phi_z)(z)<=m^(-3) q_f,R(z).

Sum w in z+B_k. The left side sums to D(psi_z)=D(1_B_k)>=c_f D_R. Since |B_k| is comparable to R^3, this proves q_f,R(z)/D_R >= c_f R^(-3) uniformly on Omega_R. Neither Rz_0 nor rR is assumed integral.

## Original occupation and first physical-mark marginal

SX8 with the singleton observer, retaining every ordered physical repetition and the original Qhat_fR, is

    F_f,R(z) q_f,R(z)/D_R
      <= Qhat_fR(z in K)
      <= 4 F_f,R(z) q_f,R(z)/D_R.

SX13 gives global F<=C_f chi_R. On Omega_R, the positive source contains z+B_(rR) and therefore F>=m chi_(rR)>=c_f chi_R. Consequently

    Qhat_fR(z in K) <= C_f chi_R/R^3                 (all z),
    Qhat_fR(z in K) >= c_f chi_R/R^3                 (z in Omega_R).

The finer global upper expression C_f F_f,R(z)/R^3 also holds. The source law was not changed to H or to a cube: those are deterministic spin-functional comparisons only.

The first ordered physical mark a has exact marginal

    Qhat_fR(a=z)= f_R(z) q_f,R(z)/D_R.

Indeed its joined unnormalized source coefficient is f_R(z) q_f,R(z)/2, and the common joined normalizer is D_R/2. Thus no additional factor two or four occurs; the diagonal physical marks remain present. This yields a global upper marginal C_f f_R(z)/R^3, and a lower c_f/R^3 on Omega_R. Each other fixed physical occurrence has the same marginal by symmetry of the fourth kernel.

For any deterministic finite S, Tonelli gives E|K intersect S| <= C_f chi_R |S|/R^3, with the matching lower bound when S is contained in Omega_R. More generally E M_g <= C_f R^(-3) sum_z g_z F_f,R(z) for any nonnegative summable observer. A coordinate plane section of area comparable to R^2 inside Omega_R therefore has expected occupation comparable to chi_R/R. A bounded-window slab of lattice thickness l_R has upper expected occupation C chi_R(l_R+1)/R. Markov pays a deterministic small region swallowing order-chi_R mass by its volume fraction.

These are one-point/first-moment bounds. They do not bound mass in a set chosen from the current, a distance between two random marks, the second moment, native first-color occupation, a macroscopic crossing, or the density/atomicity of an individual limiting random occupation measure. Returning to the unconditioned original four-mark law still retains delta_R. The original spin-field non-Gaussian conformal-limit problem remains open.
