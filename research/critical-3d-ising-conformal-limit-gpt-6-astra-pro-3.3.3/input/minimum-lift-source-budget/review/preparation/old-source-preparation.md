# 旧 source 准备：source-response 候选正文接触前冻结

准备人：/root/main_frontier_audit。对象为 TheorySwampland/ising-model 的固定 commit **10ca00b79a25321da9d5e850f9a72963e11e7dde**，commit.tree **dce9b31c7e52c37200c94aae4aab04c14392272c**；research tree **9c262d70b2eca293f485fe300b065ab24d3215f1**。本记录是旧前提准备，尚未给本轮新候选作结论。

**准备结论。** 旧源确实给出原始完成记录上的有限加权损失、最小命中 thinning、命中子源相关平方支付、完整终端池预测上界，以及固定 SQ 邻域中的原始输入保留。它们仍未支付同一原始加权 late source-hit mean；CC 明确留下条件完成差额。DSS 的有限图相关不等式可以成为精确局部推理的输入，但不自动消除这些源归一化或选择条件。本轮审查应从候选实际新命题开始，不预设其成立，也不把旧 review 的 PASS 当作证明。

## 1. 实际身份、读取与固定边界

本 agent 在前一轮固定 main 审计中亲自读取根 AGENTS.md 全文，blob 为 0f0b092d419aeb62b1cccce22a8c66929b38e05a；实际 connector 身份 GET 为 yuriever，id 104705457。本次保留该亲自取得的身份记录，没有伪称重新发起身份 GET。原先全部 14 个 unit 的树及审计已交付，不在本次改写。

本次旧源准备从 2026-10-11 22:20:11 UTC 开始。共亲自固定 ref GET **33 个对象，返回 blob SHA 均与已亲自枚举的固定树匹配**：27 个全文读取，4 个正文选读，2 个只作标题导航、未用作前提。逐文件路径、完整 SHA、actual request、read ranges 和源副本见 [source-manifest.json](sandbox:/workspace/scratch/028fc82c1e64/oct11-main-frontier-audit/review-preparation/source-manifest.json)。逐文件时刻未采集，不补造时戳。

本次所有源均从固定仓库 GET。没有使用另一 agent 的源副本代替自己的读取；父 agent 授权的当前 DSS sibling source 路径也未访问。没有读取当前 candidate 文件、AGENTS2 正文、Forum 正文或其他旧本地包。只在当前新 review-preparation 子目录写记录；仓库及前一份固定 main 审计不变。没有执行收到的 helper、数学枚举、模拟或证明程序；源副本与冻结身份的哈希核对仅是文件 bookkeeping。

### 指定五组的实际定位

| 简称 | 固定正文与完整 review | 个人读取 | 核定的旧结论 |
|---|---|---|---|
| LH | [minimal-source-hit-lift-of-the-original-late-chi.md](sandbox:/workspace/scratch/028fc82c1e64/oct11-main-frontier-audit/review-preparation/source-copies/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/minimal-source-hit-lift-of-the-original-late-chi.md)；[完整 review](sandbox:/workspace/scratch/028fc82c1e64/oct11-main-frontier-audit/review-preparation/source-copies/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/review-minimal-source-hit-lift-of-the-original-late-chi.md) | 两者全文 | 保留原完成记录的有限最小 hit lift；最优性仅在指定 dominated thinning 类内 |
| HSA | **3.3.4** 的 [hit-source-anchor-payment-batch29.md](sandbox:/workspace/scratch/028fc82c1e64/oct11-main-frontier-audit/review-preparation/source-copies/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/hit-source-anchor-payment-batch29.md)；[完整 review](sandbox:/workspace/scratch/028fc82c1e64/oct11-main-frontier-audit/review-preparation/source-copies/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/review-hit-source-anchor-payment-batch29.md) | 两者全文 | 实际命中子源的相关平方支付联合 datum 上的放大预算；弱相关部分未付 |
| NPF | [terminal-full-pool-contact-and-prediction.md](sandbox:/workspace/scratch/028fc82c1e64/oct11-main-frontier-audit/review-preparation/source-copies/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/terminal-full-pool-contact-and-prediction.md)；[完整 review](sandbox:/workspace/scratch/028fc82c1e64/oct11-main-frontier-audit/review-preparation/source-copies/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/review-terminal-full-pool-contact-and-prediction.md) | 两者全文 | 原始普通完成时整个 possible pool 的 contact 与新抽取终端自旋预测上界 |
| CC | [conditional-completion-and-unpaid-prediction-contrast.md](sandbox:/workspace/scratch/028fc82c1e64/oct11-main-frontier-audit/review-preparation/source-copies/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/conditional-completion-and-unpaid-prediction-contrast.md)；[完整 review](sandbox:/workspace/scratch/028fc82c1e64/oct11-main-frontier-audit/review-preparation/source-copies/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/review-conditional-completion-and-unpaid-prediction-contrast.md) | 两者全文 | 可支付的终端 martingale 与一个确切但未支付的图/观察集差额；是 unresolved checkpoint |
| IRM | [original-input-retention-on-sq-corridors.md](sandbox:/workspace/scratch/028fc82c1e64/oct11-main-frontier-audit/review-preparation/source-copies/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/original-input-retention-on-sq-corridors.md)；[完整 review](sandbox:/workspace/scratch/028fc82c1e64/oct11-main-frontier-audit/review-preparation/source-copies/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/review-original-input-retention-on-sq-corridors.md) | 两者全文 | 固定 SQ corridor 中同一输入实验的原保留窗和 late hit 正下界；没有任意全实尺度覆盖 |

LH 先前描述 “hit-optimal-current-thinning-and-source-response” 不是实际 basename；本表以 fixed tree 为准。HSA 正文题为 “The actually hit source set pays a joint root-amplitude budget”。不同 unit 的结果按同一标准核查，没有把 3.3.3 的名字优先于 3.3.4 的证明。

## 2. 必须保留的原始概率空间与归一化

设
\[
 w_R(z)=e^{-|z|_2^2/(2R^2)},\quad
 M_R=\sum_z w_R(z)\sigma_z,\quad
 V_R=E M_R^2,\quad
 \delta_R=\frac{3V_R^2-E M_R^4}{2V_R^2},\quad
 c_R=3-2\delta_R.
\]
这里每个固定实数 R 使用完整 Gaussian。生成 pair 与独立 target pair 均为原始有序 prior
\[
 \pi_R(a,b)=\frac{w_R(a)w_R(b)G(a,b)}{V_R},\qquad
 P_R=\mu_R\otimes\pi_R.
\]
生成 currents 为 \((a\triangle b,\varnothing)\)，并按同一 nominal NS policy 继续到普通完成 \(\tau\)。物理四标记 \((a,b,x,y)\) 即使重合仍保留；只有源边界按对称差化简。

初始 shifted finite measure 为
\[
 d\Gamma_R=\xi\,d(\pi_R\otimes\pi_R),\qquad
 \xi=\frac{g(a\triangle b\triangle x\triangle y)}
 {G(a,b)G(x,y)},\qquad \Gamma_R(1)=c_R\in[1,3].
\]
它不是质量一的 measure。proper shifted law 的总质量系数 c 不能在换尺度或条件化时消失。固定物理 tuple 后，\(\xi\) 与 conditional current/record kernel 不依赖 Gaussian 半径。

在实际前缀的剩余图 \(H_k\) 上，
\[
 s=g_{H_k}(S_{1,k}),\quad s'=g_{H_k}(S_{1,k}\triangle X),
 \quad s_2=g_{H_k}(S_{2,k}),\quad X=x\triangle y,
\]
\[
 R_k=\frac{s'}{G_0(x,y)s},\qquad
 \kappa_k=\frac{G_{H_k}(x,y)}{G_0(x,y)}.
\]
实际 original 残余 currents 的源是 \((S_{1,k},S_{2,k})\)，proper first shift 是 \((S_{1,k}\triangle X,S_{2,k})\)。CE 的 test pair 则另为 \((S_{1,k}\triangle X,\varnothing)\)。第二色源一般不空，不能因其 answer kernel 在 likelihood quotient 中抵消就把它改成 vacuum。

proper observation \(\nu\le T\) 在目标分离 query **被回答前**停止。CR 的 crossing-first 优先级保留造成 crossing 的实际回答，只给 pre-answer likelihood cap。普通 P 后续仍照原规则走到 \(\tau\)，不能把 proper Q 无条件延长经过分离回答。

共同 alive density 和实际回答损失为
\[
 L_0=1_A\xi,\quad L_{k+1}=L_k\min(1,q_k/p_k),\qquad
 \bar h_k=1_{\{k<\nu\}}(L_k-L_{k+1}),
\]
\[
 0\le L_k\le1_A\min(\xi,R_k),\qquad
 \sum_k\bar h_k\le1_A\xi.
\]
这一路径 telescope 使完成记录投影密度受控。只有前缀可测系数才能直接用
\(E[\bar h_k\mid\mathcal F_k]=1_{\{k<\nu\}}L_k\operatorname{TV}(p_k,q_k)\)。
未来终端分数必须保留在实际回答后、原始 P 继续的 measure 中。完整核读依据为 [OC](sandbox:/workspace/scratch/028fc82c1e64/oct11-main-frontier-audit/review-preparation/source-copies/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/ns-original-completion-energy-audit.md)、[CD](sandbox:/workspace/scratch/028fc82c1e64/oct11-main-frontier-audit/review-preparation/source-copies/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/capped-original-completion-and-terminal-variance.md)及[CD review](sandbox:/workspace/scratch/028fc82c1e64/oct11-main-frontier-audit/review-preparation/source-copies/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/review-capped-original-completion-and-terminal-variance.md)。

CD 还提供真实路径界：在原 crossing cap \(\Lambda\) 下选取 \(0\le g_k\le1\) 的回答损失，\(\sum g_k\bar h_k\le1_A\min(\xi,\Lambda)\)。它不是对路径上的 compensator \(\sum g_kL_k\operatorname{TV}\) 的同一上界。CD 的 proper-Q 换 measure 恒等式要求该变量对 proper stopped record 可测；任意未来 P 选择没有这个资格。

## 3. LH / HSA / SG / QP 的局部代数与未付源因子

固定真实 nonbridge query \(e=uv\)，先在其原剩余 component \(C\) 上工作，令 \(D=C-e\)。\(S\) 是实际任意有限偶 residual source，不假设仍是 pair。写
\[
 a_0=g_D(S),\ a_1=g_D(S\triangle uv),\
 b_0=g_D(S\triangle X),\ b_1=g_D(S\triangle uv\triangle X),
\]
\[
 d=1+tG_D(u,v),\quad N=a_0+ta_1=ds,\quad
 N'=b_0+tb_1=ds',\quad t=\tanh\beta_c.
\]
局部 TV 含 \(|a_0b_1-a_1b_0|/(NN')\)，不能先把任意源相关改成 pair 相关。

另附的 normalized auxiliary law 为
\(\mathbb A=P_D^{uv\triangle X,\varnothing}\)。在 \(u\not\leftrightarrow v\) 上，完整物理 root components \(K_u,K_v\) 各包含恰好一个 target occurrence；这个 parity 论证保留重合标签、singleton 和空源情形。令
\[
 U=K_u\cup K_v,\quad
 F=1_{\{u\not\leftrightarrow v\}}\,
        g_{D\setminus U}(S\setminus U)^2,\quad
 \epsilon=(-1)^{|S\cap K_u|}.
\]
完整 root datum 包括两色所有 incident integer counts 和零 crossing boundary。给定正概率 datum 后，外部确为归一化的 double vacuum；因此
\[
 a_0b_1-a_1b_0=g_D(uv\triangle X)\,E_{\mathbb A}[\epsilon F].
\]
奇数次源命中使外部源相关为零。这不是任意选出的子图条件化，也不是实际 NS 残余 currents 的条件 law。已全文重构 [SG](sandbox:/workspace/scratch/028fc82c1e64/oct11-main-frontier-audit/review-preparation/source-copies/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/ns-source-hit-genealogy-and-prefix-cost.md) 与 [DRC](sandbox:/workspace/scratch/028fc82c1e64/oct11-main-frontier-audit/review-preparation/source-copies/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/double-root-source-hit-payment-batch29.md) 的 factorial allocation、完整 exterior law、source genealogy 和 critical passage。

### LH 的确切增益

令 \(F_0=F1_{\{S\cap U=\varnothing\}}\)、\(F_1=F-F_0\)，
\(M_i=E F_i\)、\(m=|E(\epsilon F)|\)。在 \(0\le\psi\le1,\ E(\psi F)=m\) 这一明确类中，最少 hit mass 是
\[
 (m-M_0)_+,
\]
由 no-hit 层先装填、hit 层再装填的两个常系数实现。零分母按正文约定处理；m=0 的局部原损失本来为零。这个结果不优化所有可能 coupling、所有源输运或所有 auxiliary representation。

normalized thinning kernel 附在原本已经完成的 \(\bar h_k\gamma_k\chi_k P\) 上；每个 k 的 kernel 独立定义，并无跨 k 的同一全局 current。由真实 no-hit GKS 支付得到
\[
 \mathcal I_R=N_{\rm nohit}+X_{\min},\qquad
 0\le N_{\rm nohit}\le\ell_R\le\delta_R,
\quad
 (\mathcal I_R-\delta_R)_+\le X_{\min}\le\mathcal I_R\le3.
\]
因此有限性来自保留已回答损失与 signed cancellation，而非断言 unsigned 正 majorant 自动有限。若 query root 本身属于 S，no-hit 层可能完全空，命中不能视为额外稀有事件。

### HSA 的确切支付对象

在非零外部可行权重上，令 \(W=S\cap U\) 为**实际命中子源**，
\[
 \chi_{\rm hit}=g_C(W),\qquad B=\frac{g_{D\setminus U}(S\setminus U)^2}{g_C(S)^2}.
\]
GKS 在 query 边尚未删去的 C 上给出
\[
 g_C(S)\ge g_C(W)\,g_{D\setminus U}(S\setminus U),
 \qquad \chi_{\rm hit}^{\,2}B\le1.
\]
与全 history 只支付一次的普通-loss finite measure \(\nu\) 合成，
\[
 \nu(1)\le\delta_R,\qquad
 \int\chi_{\rm hit}^{\,2}B\,d\nu\le\delta_R,\qquad
 \int1_{\{\chi_{\rm hit}\ge\kappa\}}B\,d\nu\le\kappa^{-2}\delta_R.
\]
\(\chi_{\rm hit}\) 依赖新附的 root datum，不能从 integral 中抽成原 NS 可预测 scalar。它也不是 CE 的 target-disconnection probability，符号相同不构成同一对象。

W 的可用 T-join 必须在 **C 的剩余边**内，可使用即将查询的 e，可离开 U，不能使用已查询删去的 genealogy 边。长的最小 T-join 不自动表示两个宏观分离源。HSA 留下的是弱 \(\chi_{\rm hit}\) 的放大权重或逆平方可积性；小的 \(\nu(1)\) 本身不够。

### 全 Gaussian resummation 不移除的因子

[QP](sandbox:/workspace/scratch/028fc82c1e64/oct11-main-frontier-audit/review-preparation/source-copies/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/ns-gaussian-query-root-source-hit-resummation.md) 已全文读。原始 prefix mass 是
\[
 \mu_k(\beta_k)=\frac{w_aw_b}{V}\,t^{n_k}\zeta_{F_k}^2\,s\,s_2,
 \qquad \zeta_{F_k}=d\,\zeta_{F_k+e}.
\]
\(\zeta_F\) 是有限 vacuum parity cylinder 的概率，不能写成无定义的无限 partition ratio。全 target sum 可以改写为 rooted Gaussian partner laws
\[
 \mathbb Q^w_{D,q}(z,dn)=
 \frac{w_zG_D(q,z)}{F_{D,w}(q)}P_D^{q\triangle z}(dn),
 \qquad F_{D,w}(q)=\sum_z w_zG_D(q,z).
\]
这里是一对独立的**单个 sourced currents**，没有再给每根附一份 vacuum。两个有序 target coefficients 都保留；query roots 不交换，ordered coefficient 也不能未经证明写成两倍一个。

辅助四源 normalizer 的 cancellation 并未消除原系数 \(G_0L s_2/s'\)、hit exterior square 或原 prefix 求和。每个固定前缀可用 \(c_k\le1/s\) 说明 target 求和有限，却不能把该常数对整条 history 或 R 取统一上界。QP 的 unsigned remainder 可以为无穷；LH 的有限最小 lift 没有这个问题，但也未被支付。

## 4. 终端预测、条件完成与 DSS 的分界

### SP / HP / NPF 支付哪一种 spin 量

[SP](sandbox:/workspace/scratch/028fc82c1e64/oct11-main-frontier-audit/review-preparation/source-copies/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/single-stop-prediction-budget.md) 和原 unit 的 [HP](sandbox:/workspace/scratch/028fc82c1e64/oct11-main-frontier-audit/review-preparation/source-copies/research/critical-3d-ising-conformal-limit/work/current-hit-prediction.md) 均全文读。给定**原始普通完成** record \(\beta\)，\(H_\beta\) 上剩余两色 currents 才都为 vacuum。double-even support padding 的真实独立概率为
\[
 p=t^2.
\]
完整 possible pool
\(E_\beta=A_\beta\cup V(F_\beta)\) 保留所有被查询边的端点和孤立观察点；不能用真实 positive seed support 替代它。

NPF 对一个独立终端 test component 的完整池命中给出精确 padding 平均，因而
\[
 E_\mu[\ell_\beta+p\,h_\beta]\le\delta_R,\qquad
 q_\beta^{\rm full}\le h_\beta,\qquad
 E_\mu[\ell_\beta+q_\beta^{\rm full}]\le\delta_R/p.
\]
其中
\[
 q_\beta^{\rm full}
 =V^{-1}E_{H_\beta}\!\left[E_{H_\beta}(M_R\mid\sigma_{E_\beta})^2\right]
\]
是 record 固定后**新抽取零场终端自旋**的 predictor。HP 的含 signed boundary fields 的 finite partition identity、非线性 coordinate-Lipschitz envelope，以及 positivity/entrywise 与 PSD 的区别已核读。一般 observed-set hit bound 是单向上界；不能倒过来把 current hit 当成正 predictor。

对投影到完整原始 P 的密度 \(j\le K\) 的选择 measure，质量为 m 时有
\[
 \int(\ell_\tau+q_\tau^{\rm full})\,d\mathfrak F
 \le\min\{m,K\delta_R/p\}.
\]
旧 bounded-\(\xi\) LH lift 满足这类密度控制。若选择还使用新终端 spin 或 test current，必须在扩大后的空间给出密度，不可仍声称它在条件上是 fresh law。

NPF 的 binary flag TV 下界只反对把一个恒为 hit 的所选辅助 flag **直接重抽**为低概率终端 flag。它不证明所有 physical experiment 的 deficiency 下界，也不排除所有 transport。

### CC 明确留下的项

设 \(Q_H(B)=V^{-1}E_H[E_H(M\mid\sigma_B)^2]\)，
\(W_H(B)=V^{-1}E_H\operatorname{Var}_H(M\mid\sigma_B)\)。
\(Z_k=E_P[q_\tau\mid\mathcal F_k,U]\) 是终端预测的 martingale；其最大值可由终端小期望得到对数支付。对初始 \(\xi\le K\) 和真实已回答权重 \(0\le a_k\le\bar h_k\)，
\[
 E_P\sum_k a_kZ_k\le K\Phi(\min\{1,\delta_R/p\}),
 \qquad \Phi(z)=z(1+\log(1/z)).
\]
这不等于 \(Q_{H_k}(E_k)\)。

固定一份实际完整 record，取 \(B=E_\tau,\ H=H_k,\ H'=H_\tau\)。令
\[
 A=Q_H(B)-Q_H(E_k)\ge0,\quad
 D=(V_H-V_{H'})/V\ge0,\quad
 R=W_{H'}(B)-W_H(B).
\]
有确切恒等式
\[
 Q_H(E_k)-q_\tau=D+R-A.
\]
普通 covariance loss 支付 D，未付的是 \(\rho=(R-A)_+\)。CC 得到的上界仍含
\(E_P\sum a_k\rho\)；它有限，但没有趋零估计。

有限图上补回 \(F_\tau\setminus F_k\) 的边时，端点都在固定 B 内，故
\(v_B(\eta)=\operatorname{Var}(M\mid\sigma_B=\eta)\) 的条件内部模型不随这些耦合变化，只有 B 的 marginal 变。于是
\[
 R=-V^{-1}\int_0^1
 \sum_eJ_e\,\operatorname{Cov}_{H(s)}
        (v_B(\sigma_B),\sigma_{e_-}\sigma_{e_+})\,ds.
\]
这是一条 finite-record 恒等式，没有已得 GKS 符号。即使能支付这一 contrast，仍需另证 LH hit 与 prefix fresh prediction 的比较，且仍未识别 physical selected-spin posterior。

### DSS 的实际原文范围与可用结论

本次独立取得原 unit 保存的 [DSS v3 main.tex](sandbox:/workspace/scratch/028fc82c1e64/oct11-main-frontier-audit/review-preparation/source-copies/research/critical-3d-ising-conformal-limit/input/arxiv/2107.09243v3/source/main.tex)，blob **1087542af80fad1694c12d8e7c8f52e9af4cb945**；同时全文读取 [归档 metadata](sandbox:/workspace/scratch/028fc82c1e64/oct11-main-frontier-audit/review-preparation/source-copies/research/critical-3d-ising-conformal-limit/input/arxiv/2107.09243v3/metadata.json)。个人阅读 main.tex LF426–850，包括 finite-graph model、所有定理/推论声明、Theorem 1.1 的完整双归纳证明与辅助引理证明、Corollary 1.3 的两个证明、subcritical mixing 的证明及两个 mixed-field 反例。未读导言前的多数 TeX 宏/作者块和 bibliography。

Theorem 1.1 对任意有限铁磁图、\(J_e\ge0\)、任意符号背景场 g、非负 increment h（含适当的无穷固定边界值）给出
\[
 \langle\sigma_o\rangle_{g+h}-\langle\sigma_o\rangle_{g-h}
 \le\langle\sigma_o\rangle_h-\langle\sigma_o\rangle_{-h}.
\]
归纳先减非零 h 顶点数或顶点总数；辅助引理用 single-spin 有效场及混合系数完成代数比较。Corollary 1.3 由局部对称差商或固定 \(\sigma_v=\pm1\) 的两个条件均值得到
\[
 \operatorname{Cov}_g(\sigma_u,\sigma_v)\le
 \langle\sigma_u\sigma_v\rangle_0.
\]
这是 **entrywise** 结论。对非负权重可求和为 variance 上界；对任意 signed coefficients 不能仅从该 statement 推出同一 RHS 的 Loewner 比较。固定 B 后必须在正确的未观察内部图上应用，以诱导外场表示已知边界。它不直接陈述任意源 insertion ratio 的 edge-energy derivative 界，更没有把 CC 中 \(v_B(\sigma_B)\) 对 B 内边能量的 covariance 赋号。

附录明确说明，沿 mixed-sign field \(\lambda g\) 的相关或边界影响不必随 \(\lambda\) 单调；零场极大不能改写成该单调性。Corollary 1.8 的 exponential mixing 只在 \(\beta<\beta_c\)，不提供本题 critical mixing rate。

原先保存的 §3 HTML 摘录也独立从 fixed blob **50601d57406f3ef73cabed3b30268a6a745d7344** 取得并全文读取；其中 embedded renderer LF197–336，LF263–286 是 Cor. 1.3 两个证明。本轮自己直开官方 HTML 返回 DisabledError。当前 source/primary 获取边界另记于 [dss-retrieval-boundary.json](sandbox:/workspace/scratch/028fc82c1e64/oct11-main-frontier-audit/review-preparation/dss-retrieval-boundary.json)：归档 primary 内容不冒充当前成功直连；旧 tool ref 不冒充本人的当前 web citation。

## 5. SSW、Gaussian 归一化及 IRM 的量词

[SSW](sandbox:/workspace/scratch/028fc82c1e64/oct11-main-frontier-audit/review-preparation/source-copies/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/separated-source-windows-and-original-prefix-loss.md) 与[完整 SSW review](sandbox:/workspace/scratch/028fc82c1e64/oct11-main-frontier-audit/review-preparation/source-copies/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/review-separated-source-windows-and-original-prefix-loss.md)均全文读。它使用既有 LOC 的 fixed-window 多奇簇因子化，先控制一个实际多源 current 的两个/四个完整整数 window；实际 vacuum 的多个 windows 不要求相互独立。原 Γ 的 collision mass 由三配对上界控制。固定 m 的共同前缀损失在全部实 R 趋零，随后 diagonal 选择得到一个既定 \(m_R\to\infty\) 和 \(e_R\to0\)。

该 horizon 没有定量增长率，不能插入任意预定增长的 m。SSW 是原始 exact Gaussian law 上的 early payment；late \(\chi\) 未付。LOC 及其 Panis 原始论文 ancestry 不是本次完整重审，SSW 的具体有限窗口到原始源平均推理和完整 review 已亲自读。

Gaussian 用
\(\lambda_R=\sum_z w_R(z)G(z)\)，不能把它与不同宽度的 selector
\(\Xi(r)=\lambda_{\sqrt2r}\) 混同。所用 homogeneous 原始图事实是
\[
 V_R\asymp R^3\lambda_R,\quad
 \lambda_r\le\lambda_{br}\le b^3\lambda_r,\quad
 V_r\le V_{br}\le b^6V_r,
\]
以及 \(\varrho_R(z)\le CR^{-3}w_R(z)\)。GW 的 constant-one dilation 来自 positive-definite covariance 的谱表示及 lattice Gaussian Poisson 和，不是对任意删边图的平移不变结论。HC 重构的 bounded Lee–Yang magnetic saturation 给
\[
 \delta_R\ge c\,\lambda_R/R^3>0
\]
这一幅度依赖的有限尺度下界，没有正的 uniform deficit floor。HC 的 Γ target marginal 是
\(\Gamma_{R,xy}\le\pi_R+2\varrho_R\otimes\varrho_R\)，质量系数与物理碰撞都保留。相应 [HC 选读](sandbox:/workspace/scratch/028fc82c1e64/oct11-main-frontier-audit/review-preparation/source-copies/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/ns-high-covariance-target-information.md)、[GW 选读](sandbox:/workspace/scratch/028fc82c1e64/oct11-main-frontier-audit/review-preparation/source-copies/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/growing-scale-defect-propagation.md) 的具体范围见 manifest。GW 的 stronger power-seven backwards bound 保留其 CT sliding-susceptibility primary input；本次没有新增完整 ADC-paper 审核。

[IRI](sandbox:/workspace/scratch/028fc82c1e64/oct11-main-frontier-audit/review-preparation/source-copies/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/whole-record-gaussian-scale-transfer.md) 与 [SQE](sandbox:/workspace/scratch/028fc82c1e64/oct11-main-frontier-audit/review-preparation/source-copies/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/original-sq-neighborhoods-and-existing-record-scales.md) 均全文读。它们固定原来的 SQ anchor list 和一个固定 \(D\) 的 corridor \(\mathcal U_D\)。只对每个足够大、**已在该 corridor 内**的输入 u，构造同一个旧 selector 中的 image s，满足
\[
 u/A_D<s\le u,\qquad \delta_s\le B_D\delta_u.
\]
精确 whole-record change of prior 是
\[
 dP_s=a_{s,u}\,dP_u,\quad dN_s=a_{s,u}\,dN_u,\quad
 dQ_s=(c_u/c_s)a_{s,u}\,dQ_u,
\]
\[
 a_{s,u}
 =(V_u/V_s)^2
 \exp[-(s^{-2}-u^{-2})(|a|^2+|b|^2+|x|^2+|y|^2)/2].
\]
同一 tuple 的 current kernel、ordinary policy、数值 cap/guard、初始事件与 score 必须相同。先把**完整 lifetime**函数转到输入 law，再减输入 \(m_u,e_u\) 的 early cost；不比较或混同 image/input clocks。resummed auxiliary law 则须在 input 处重新用 \(w_u\)，不能直接搬 \(\mathbb Q^{w_s}\)。

IRM 的新增部分把同一输入的旧 FD window 保留住：对 bounded separated sector，足够大时其 high-\(G_0\) mark discard 为空；whole-prior 版本则支付其小 Γ 质量。FD 的 prospective source-square moment 支付另一 discard。相应 [FD 选读](sandbox:/workspace/scratch/028fc82c1e64/oct11-main-frontier-audit/review-preparation/source-copies/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/ns-common-prefix-source-disagreement.md)已核到该 second-moment 与原 retained 条件。

因此，对**每一条给定的** \(u_n\in\mathcal U_D,\ u_n\to\infty,\delta_{u_n}\to0\) family，IRM 给出同一输入 retained late response / LH hit 的正 liminf，并保留小的 fresh-terminal-energy upper budget。它不宣称存在这样的 collapse family，不把所有实尺度都放进 corridor，也没有在 image law 的正结论之外私自改 prior。

## 6. 有限图与 critical 自由态：可通行的具体层级

本次全文读取 [KS](sandbox:/workspace/scratch/028fc82c1e64/oct11-main-frontier-audit/review-preparation/source-copies/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/killed-source-critical-passage.md) 和 [critical-rooted-exhaustion](sandbox:/workspace/scratch/028fc82c1e64/oct11-main-frontier-audit/review-preparation/source-copies/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/critical-rooted-exhaustion.md)，并回核 SG / DRC / LH 的 integer-root-data 扩展。可用链条如下。

1. **固定有限删边集合。** 两个原 critical free vacuum currents 同时在有限 F 上为零的概率有严格正的、依赖 F 的下界。此 finite cylinder conditioning 构造实际删边 double-vacuum law。spin 侧用有限局部耦合 tilt 给固定删边 graph 的实际 free-box limit。
2. **固定可行有限源。** 在每个剩余 connected component 内选有限 T-join，使用有界正 parity likelihood，再 toggle 有限边，并保留相同的 independent double-even decoration。这给源 law 的正确 normalizer。裸 toggle 没有该 law。
3. **complete finite root datum。** critical vacuum 的各 component 有限；固定源 tilt 和有限边改动保留该性质。完整有限 roots 及两色 incident integer counts、零边界组成可数 cylinder 空间。极限总质量为一，故 atomwise convergence 升为该 datum 的 TV convergence；bounded root observables 与每一固定 datum 的 exterior correlation 因此通行。
4. **实际 critical 原始完成。** 原 policy 只探索原根可到的有限 odd core 周边，ordinary/killed lifetime a.s. 有限。KS 的 killed-source tail 另行证明无预期 response 流到无穷晚时刻；不以 \(E\tau<\infty\) 或未证 UI 代替。
5. **固定实半径恢复 Gaussian。** 固定源/固定前缀先过 free exhaustion，随后以完整固定 R 的可和四源权重、\(\xi\) 的总质量 \(c_R\le3\)、实际回答 telescope 或非负 Tonelli 恢复 targets、generating marks 与 history。需要的 strict stop/threshold 直接在已构造的 critical law 中定义。
6. **最后才讨论 R 增大。** 不由上述步骤得到随 source distance、source cardinality、query count、T-join 长度或 root radius 的 uniform 常数；也不把 extended unsigned remainder 的 finite-box expectation 自动等同于 critical infinite-history expectation。

这里 ADS 的 Cor. 1.4–1.5、相关 uniqueness/LRO 输入与 Theorems 2.3/3.1 是已指明的既有 primary ancestry。Theorem 3.1 原文对象是 free × plus；旧本地证明依赖 critical spin-state equality，再用局部 spin-to-current 识别变成 free × free。本次重构本地通行证明，不宣称重新完整阅读或证明 ADS。类似地，SSW 的 LOC/Panis、magnetic saturation 的 Lee–Yang、GW 的 sliding theorem 保持明确继承边界。

## 7. 收到候选后应逐条判定的接口

本节只是审查问题，不是本轮候选的描述或预判。

- 新 response 是否在正确的 C/H/D、实际 arbitrary residual source 和完整 original Gaussian 上定义？分母为零、空源、物理碰撞、forced bridge、separating stop 的分支是否明确？
- 若使用 HSA，权重是否仍在同一 joint root datum 内？是否误把 \(g_C(S\cap U)\) 当 predictable source scalar，或者使用已删 genealogy 边支付 T-join？
- 若从 DSS 进入 raw energy response，是否给出逐式推导、正确外场/边界 graph 和符号范围？是否把 entrywise covariance、signed quadratic form、条件方差和 spin-product insertion response 混为同一对象？
- 若积分/求和得到预算，完整 \(s_2/s'\)、\(G_0\)、V、c、ordered target coefficients 与 completed-record density 是否全保留？是否误用 predictable compensation 处理未来终端选择？
- 是否明确何种结论是 finite-graph uniform、何种只在 fixed-prefix critical passage、何种还需 growing-scale control？有限校准只能支持其真实范围，不能直接变成 critical frequency 或 all-real claim。
- 是否支付同一个 retained late \(\chi\)/LH hit，或 CC 的明确 contrast？若只是更细表示、上界或新的未估残差，应按该有限增益定位。
- 本轮 author/root/auditor 接触史是否与署名一致？若新 proof 包含 root 的实质四环校准，root 是作者侧贡献者，不作为该候选独立非作者审稿者。我目前没有参与新候选构造、证明或修补。

## 8. 接触史、冻结与尚未完成事项

本 agent 在先前 fixed-main 全 unit 审计中读过自己的固定源与报告；这是既有 source exposure，不是本轮候选作者身份。父 agent 说已全文读该报告，之后委托本次 independent preparation。它后来确认 LH/HSA 旧 basename，告知自己也读了旧 HSA/CC；这些均是旧源导航和其个人接触史，不能算成本人的读取。

**冻结前确实收到过新候选相关的有限主题提示**：候选可能包含 DSS raw-energy-response 小引理；root 的四环 finite calibration 若进入候选，会作为实质 coauthor 贡献明示。本 agent 没有收到该 calibration 的公式、计算、结果、证明或新 candidate 的准确命题。因此可声明“候选正文/实际数学内容接触前准备”，不可声称“此前从未收到任何 candidate 相关主题提示”。

父 agent 还在冻结前报告一个 concurrent main 36dd5e1c01205d9a62dc71c9704ccd316e4aabaa 的背景摘要，包括另外 Ising3 unit 的新增结果及其未付前提。本 agent 未读取这些新文件，未将它们加入本准备前提；固定 10ca 的结论和读取身份不因此更新。

冻结前最后收到的 candidate 包元数据是：作者标签 MSB、正文 528 LF、8 件 author 包与 10 项 review request；父 agent 明示尚未发送路径或公式。本 agent 没有收到这些对象的实际内容，也不从行数推断命题。

本准备至此结束，只冻结以上旧 sources、实际阅读范围与审查问题。尚无新候选对象可评审，故没有本轮 candidate PASS、FAIL、mandatory correction 数或 completed reviewer count。下一步只在冻结后接收父 agent 指定的具体 candidate 与 author ledger，再据实际命题开展完整非作者审查。
