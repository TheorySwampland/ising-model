# Conditional quotient-color budget: formation checkpoint

Ising 3.3.3. Actor `/root/p70_source_recovery`. Saved after the 21:18 UTC coordination messages of 2026-10-12. This is an unreviewed author exploration, not a manuscript acceptance or an independent vote. The original problem remains OPEN.

## Formation boundary

The formulas in Sections 1–4 below were manually derived before root's message about the positive-response actor's two-step same-color restoration route. The current conversation records the earlier derivation and the 21:17 UTC bounded duplication check. This file is saved afterwards, so its file creation time is not represented as preceding that message. Root supplied the original surplus/variance question and source navigation, not these proof steps.

Before saving this checkpoint I had fully read the actual original B construction in CCV/P64, the GCV/BFV/WPV/LTS complete mains and reviews, and AV's complete main/review. GCV's original finite Curie–Weiss counterexample and BFV's boundary-fragment variance identity are existing results, not this actor's discoveries. The first 55 LF plus bounded heading/keyword lines of FQP, VIC, IFP and EIV were navigation only. P70/P71 FQE/LQE/Defect/CTP/C4D readings belong to this actor's earlier frozen intake; they are not fresh or independently voted readings here. Full exact source metadata is being materialized separately.

The two received coordination messages described the other actor's idea at fixed residual current m: condition the independently assigned original raw-component colors on agreeing across the actual set T, then restore queried edges. I have not read that actor's checkpoint or QRC body and do not use their claims as premises. In particular this checkpoint's q given complete augmented Omega is a different conditional law. Any subsequent contact will be recorded after this file.

## 1. Finite exact original conditional law

Take a finite loopless zero-field free pair-ferromagnet with finite nonnegative original couplings J_e and true spin sum Z_spin. The original base B has two independent physical replicas sigma,tau, q=sigma*tau, and eligible edges independently open with p_e=1-exp(-4J_e). This is not the current augmentation coin 1-exp(-2J_e).

For a realized open set Omega, q must be constant on each complete open component C. Summing the first-component fair signs in the exact original joint gives

    B(q,Omega) = 2^k / Z_spin^2
                 * 1_{q constant on Omega}
                 * product_{e open} [2 sinh(2J_e)]
                 * product_{e closed} exp[-J_e(1+q_u q_v)].

The per-edge verification is elementary. An open edge forces both replicas to agree and contributes exp(2J)(1-exp(-4J))=2sinh(2J). If a closed edge has equal q, its spin/Bernoulli product is exp(-2J) for either first-spin relative sign; if q differs it is 1. The remaining first-sign count is exactly 2^k. Every zero-weight component is retained. An open zero-coupling edge has probability zero and is excluded from the support.

Collapse the complete open components. For distinct C,D set J^Omega_CD=sum_{e between C,D} J_e. All such edges are closed. The conditional law is exactly

    B(q | Omega) = exp[-sum_{C<D} J^Omega_CD q_C q_D] / Z^-_Omega,
    Z^-_Omega = sum_{q_C=+-1} exp[-sum_{C<D} J^Omega_CD q_C q_D].

Closed edges internal to a component contribute constants and cancel only in this stated conditional ratio. No independent-color replacement has been made.

## 2. The variance is an averaged signed color-loss budget

For the original nonzero nonnegative source w and V=E_mu M_w^2, set r_C=W_C^2/V, rho=sum r_C, d=sum q_C r_C, T4=sum r_C^2, v=Var_B rho and delta=(3V^2-E_mu M_w^4)/(2V^2). Let A_CD(Omega)=E[q_C q_D | Omega], with A_CC=1.

The already paid BFV/WPV identities give E T4=delta+3v/2 and E d^2=delta+v. Therefore the exact conditional law above identifies

    v/2 = E_Omega [T4-r^T A r]
        = -2 E_Omega sum_{C<D} r_C r_D A_CD.

This is an averaged identity; its integrand need not be nonnegative. Define nonnegative a_Omega=2sum r_C r_D(-A_CD)_+ and b_Omega=2sum r_C r_D(A_CD)_+. Then

    v + 2 E b_Omega = 2 E a_Omega,
    delta = E[T4 - 3 a_Omega + 3 b_Omega].

These formulas keep both signs. The known conditional Rademacher fourth expansions independently check the constants: E[M1^4/V^2 | q,Omega]=3rho^2-2T4 and E[M1^2 M2^2/V^2 | q,Omega]=rho^2+2d^2-2T4.

## 3. A genuine finite obstruction to a pointwise sign claim

On a three-vertex path u-v-z with coupling J>0 and Omega empty, q is the antiferromagnetic path law. With t=tanh J, its two edge correlations are -t and its endpoint correlation is t^2. Give the ends source a>0 and the middle a*sqrt(eta). Then r_u=r_z=r=a^2/V and r_v=eta*r, and

    T4-E[d^2 | Omega empty] = 2 t r^2 (2 eta-t).

It is negative when 0<eta<t/2. The empty-edge event has positive probability in the actual original B. This example can use an exact Gaussian restriction: place v=(L,L,0), u=(L-1,L,0), z=(L,L-1,0), take the original unshifted w_R restricted to these three sites, and then eta=exp[-(2L-1)/R^2]. For fixed R and J choose an integer L making eta<t/2. This is a finite free nearest-neighbor corner, not the full infinite critical model or a full-source counterexample.

## 4. A prospective structural comparison, still unreviewed and unpaid at criticality

Use the ferromagnetic correlation G^+ on the same finite quotient with positive couplings J^Omega and its own true partition function. The already read finite signed fourth comparison, with three repeated labels, gives |A_CD|<=G^+_CD. Thus Theta=2sum_{C<D}r_C r_D G^+_CD bounds the signed loss from above, and the trivial bound T4-r^TAr<=T4 also holds.

For 0<=a<1/3 define the source-weighted event G_a={Theta<=a*T4} and e_a=E[T4 1_{G_a^c}]. The preceding two bounds give

    v <= [2a/(1-3a)] delta + [2(1-a)/(1-3a)] e_a,
    s=delta+v <= [(1-a)/(1-3a)] (delta+2e_a).

The event and e_a concern the original B, not a substitute law. They are actual finite geometric quantities, but no vanishing e_a estimate at original critical Z^3 has yet been proved. A candidate must include honest finite-source/free-volume/full-Gaussian passage and any genuinely paid small-component contribution; it must not replace this remaining budget by an assumption of variance collapse. The positive original observer coefficient J is not bounded below by these upper interfaces.

No mathematical program or received helper has been executed for any displayed assertion. This checkpoint is for formation and coordination only and remains unreviewed.
