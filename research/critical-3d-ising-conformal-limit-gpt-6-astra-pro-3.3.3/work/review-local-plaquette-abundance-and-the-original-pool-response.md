# BLC-v1：完整独立非作者审查

审查人：/root/selected_spin_route，Ising 3.3.3。本稿唯一新证明作者为 /root/main_frontier_audit；root 只协调与交稿。审查对象是 377 LF 的 `local-plaquette-abundance-and-the-original-pool-response.md`，SHA256 `db063f9ce5fbc0d0134ffdde37240fef8272bc5f993780e86fa416a17f5f48e8`，blob `a476f31b810a9d63135a394999a44a6fc8c5e32b`。

作者整包由 `candidate-freeze.json` 固定，SHA256 `ed09cfcc87983b1cc5635f3d162dbfd817b748b8d2e2fcc263a3047d9a007daa`，52 绑定、30 个 resident 文件（含 freeze）。我的独立旧源准备已先于本人的候选接触冻结；其 SHA256 为 `e8e706871a68b35c4d23d8971055bdc56ab88a497bc55f1e437cb5af34924f21`。作者冻结稍早于准备冻结，不等于我较早接触候选。

## 1. 裁决与严格采用范围

**PASS within the explicitly stated scope。必改 0；blocker 0；未解决数学异议 0；候选证明修补 0。** 这是一次完整的非作者独审票，归 selected_spin_route。它不增加任何旧稿、peer B36、root 接收或作者自查的票数。我没有向作者提供修补，也没有修改任何候选或旧冻结对象。

我实际完整阅读正文两轮、所有 BLC1–30、全部未编号证明、十组请求、作者 selfcheck、来源与贡献、形成及失败记录、全部 21 来源字段与冻结记录。详细的逐式、连续正文和请求覆盖见 `formula-body-request-coverage.md`；实际来源范围与角色见 `source-reading-and-scope.md`，执行与显示恢复见 `execution-and-contact.md`。

接受的主要增量是：在原两个 current 的同一生成源律中，完整正支撑根很大却缺乏足够多顶点不交正 elementary plaquettes 的事件有指数上界；原 Gaussian 生成 prior 又控制小根。两者给整个实尺度上的低局部回路密度质量消失，并给其对同一 ordinary pool 混合系数的衰减上界。

这里的「质量」和「系数」不同。BLC18 控制 $E[j1_{\mathcal D}]$，阶为 $B_R\log^2(2+R)R^{-4/3}$；BLC26 控制 $\mathcal J_R(\mathcal D)$，阶为 $B_R\log(2+R)R^{-4/3}$。BLC19 的正几何概率属于未选择原律。BLC29 只有在同一族上已经有 $\mathcal J_R\ge j_*>0$ 时才给必要的响应承载几何。

**本审查不接受任何超出正文的结论：** 没有固定质量 IRM 的 $\mathcal J_R$ 正下界，没有全 $\mathcal J_R\to0$，没有整个最优非线性 Gaussian prediction 的上界，也没有从这个局部几何结论得到 Binder floor 或原共形极限命题。原题继续 **OPEN**。

## 2. 原实验、选择与条件域：BLC1–3

原概率是两个有序原 prior 的乘积，随后生成 $n_1\sim P^{a\triangle b}$、$n_2\sim P^\varnothing$。独立 target pair 不变成 current 的另一个 source。重复物理 marks 保留；只对边界取 symmetric difference。$K=C_a(\operatorname{supp}(n_1+n_2))$ 是完整 raw root，包含 a、b，允许 singleton。

ordinary pool 是原 nominal synchronous NS 的 $E=A_{\bar\beta}\cup V(F)$。原 beta 保留真实整数答案和指定历史，零边端点与 isolates 也保留。proper 的 prospective separating answer 仍被排除；ordinary 完成使用同一未来；live second residual source 未被重置为 vacuum。

$j\le B$ 的使用时序正确：先在原 P 上构造事件和未选择矩，再乘实际的 pre-color 密度。全文没有把一般整数依赖 j 宣称为 coarse-parity measurable，也没有在 j 倾斜后重新应用原 padding 条件独立性。实际 whole-chi/minimum-hit 只是允许的具体 j，不是新的归一化 prior。

有限部分限于含完整 8 顶点立方体的最近邻自由盒和固定 $J>0$。临界应用明确保留 $w_R(z)=\exp[-|z|^2/(2R^2)]$、原 $V_R,\lambda_R$ 和所有实 $R\ge1$。模型、profile 或 observer 均未通过措辞更换。

## 3. 全奇偶给定的真实 product law：BLC4–6

有限图中，固定 marks 与两套完整 parity 后，source 限制全部变成允许 parity 的条件。各整数权 $J^k/k!$ 因而按边及 current 独立归一为 cosh/sinh。原生成 prior 只改变 parity 的混合权，不影响这个条件 factorial kernel。

对 double-even 边，两 current 同时为零的条件概率是 $\cosh(J)^{-2}$。所以 raw union positive bit 的概率是 $p=\tanh^2J$；任一 odd 则强制 positive。各边的这些 support bits 在这个条件域下独立。该 p 与 later physical augmentation 的 $1-e^{-2J}$ 严格分开。

无限图的 passage 采用正确的局部形式。固定 generating marks、有限 H 和 bounded f，先证明对每个 parity cylinder g 的 BLC6。两边都只依赖有限多个离散整数；CFK15–16 的有限边概率收敛至实际概率律，因此在这个可数坐标空间为 TV 收敛。由 bounded monotone class 扩大 g 到完整 parity sigma-field，再用所有有限 H 识别条件 product kernel。

这里可以在 countable generating classes 上统一零集；不需要未经统一处理的不可数族例外集。每个 fixed sector 成立后才按两个原 full priors 混合。全文既没有无限 partition function，也没有让 j 随 finite volume 收敛。

这一证明没有给 $K=D$ 条件下的 product law。真正的 root conditioning 仍带 RPC 的 connectivity tilt。完整 raw/augmented components 的 finiteness 另由 CFK 完整组件合同提供，不能从上述局部 TV 或本稿后面的指数尾中倒推。此处分工明确且正确。

## 4. 自适应立方体试验及指数尾：BLC7–14

候选的 BFS 约定足以保证新 cube 内未暴露的随机 support bits 可供试验。早先 cube 的内部边与新 cube 内部边不重合；crossing edge 也不是新 cube 的内部边。完整 parity 已被条件化，可能强制的内部 bit 不是尚未暴露的随机 bit，不妨碍成功概率下界。

第一个 reached vertex v 由已知的正路径到达，固定选择 cube 内坐标 1、2 的 inward plaquette。四边互异且全部在原 graph 内，即使 finite free box 边界也如此。试验后虽 cache 全 cube 内部 bits，BFS 只把真正沿正路径连接的顶点算 reached；后来进入已 cache 的孤立部分不再获得第二次试验。

在已有有限多个 cube 中，每 cube 至多八个顶点、各顶点有限度，因此两次 trial 间的探索到下一新 cube 或 termination 的过程有限。BLC8 的条件 sigma-field 包括这段探索，故 $T\ge l$ 已在 trial 前确定；它没有预先条件化最终 K 或最终大小。

每次实际 trial 的条件成功率至少 $\vartheta=p^4$。终止后补 $X_l^*=1$ 是适合 lower-tail 的确定性记账，保持相同条件概率下界。tower 得 BLC9；在 $T\ge k$ 时前 k 项是真实试验，指数 Markov 得 BLC10。常数 $1/2-e^{-1}>1/8$ 的解析说明成立。试验之间不需要无条件独立。

每个成功 plaquette 经 entry v 接到 a；不同 cubes 给顶点不交的 plaquettes。由于 $|K|\le8T$，BLC11 的事件包含关系方向正确。该式只控制「大且试验成功数少」，不会错误控制所有大根。

对 $8k\le|K|<8(k+1)$、$k\ge1$，$L_\square\le\vartheta|K|/32$ 蕴含 $L_\square<\vartheta(k+1)/4\le\vartheta k/2$。按 containing events 作 union bound、再求 geometric series 给 BLC13。实 $h\ge16$ 保证 $\lfloor h/8\rfloor\ge h/16$，对应 $c_\vartheta=\vartheta/128$。所有常数依赖固定 J，不要求 $J\downarrow0$ uniform。

BLC14 仅用 $0\le j\le B$；无需 j 与根事件独立。顶点不交 cycles 的 cycle-space 线性独立性给 raw cycle rank $r\ge L_\square$，故 $r\le a_\square|K|$ 是 $\mathcal D$ 的子事件。任意 branching 的 raw support trees 都包括在内，induced graph 中关闭的 chords 不改变该判断。

## 5. 原 Gaussian prior 的付款及其正性边界：BLC15–19

因为 a、b 在同一个有 n 个顶点的连通根中，n<h 蕴含它们的格点距离小于 h。把此事件忘掉其余 current 条件后，BLC15 直接对原 generating prior 求和。target prior 积分为一，diagonal marks 在 z=0 项。利用 $w_R\le1$ 和 $V_R\ge c_G\lambda_RW_R$ 的方向也正确。

BLC16 的 susceptibility 是原无限临界态的 $\chi_h$，不是 finite-volume box 的 susceptibility。旧 SG 主文与 adopted review 的已读非严格合同给 $\chi_h\le C h^2$ 及 $\chi_h\ge c h^{4/3}$。在 $|z|_\infty\le\lfloor R\rfloor$ 上 Gaussian 至少 $e^{-3/2}$，配合 floorR 与 R 的比较及 on-site 项，得到所有实 R 的 $\lambda_R\ge cR^{4/3}$。IR shell sum 给 $\lambda_R\le CR^2$。未通过 review 单独采用 strict refinement。

小根与 large-low-cycle 分开后 BLC17 成立。$H_R=\max\{16,\lceil8c_\vartheta^{-1}\log(2+\lambda_R)\rceil\}$ 给 exponential 项至多 $(2+\lambda_R)^{-8}$，因此 BLC18 的 log² 率与每个 B_R 的因子都保留。固定正质量同一家族上可说 complement 的质量是 $m_R-o(1)$，但 latent complement 不自动成为实际已允许的 record gate。

BLC19 用的是旧 PPD 原 root mass 的一、二阶矩。令 $A=\{W_K\ge c_G\lambda_R/2\}$，有 $E[W_K1_A]\ge c_G\lambda_R/2$，Cauchy 和 $EW_K^2\le2\lambda_R^2$ 给 $P(A)\ge c_G^2/8$。再用 $W_K\le|K|$ 减去 BLC13 尾，即得到显示式。无虚构独立性，也不需要更高矩。

这里的严格正下界只在未选择 P_R 中。它不说明任意 j 留住该事件，不控制 plaquettes 的 Gaussian 加权位置，也没有推出实际 pool response 正性。正文和请求均保留了这些必要边界。

## 6. 保留自然源偏置的物理矩转移：BLC20–23

对固定全部 pre-color data，pool source $w1_E\ge0$ 确定，仍追加同一个 $K_G(N)$：raw components 的公平 q、原 equal-q augmentation coins、augmented components 的公平 first-spin signs，second-spin 为 q 乘 first-spin。这个条件计算不会让 observer 看见潜在的 q、K、augmentation 或 outside spin。

MPC11 直接给 mixed polynomial $\mathcal T_N(E)\ge0$，包括零权和重复标签。上界用 $|M_E^1M_E^2|\le W_E^2$ 以及两 bulk moments 的均方不等式。固定 q、augmentation 后把 first colors 乘 q 仍是独立公平 signs，故两 replica 二阶矩相同；于是 $\mathcal T_N(E)\le VW_E^2\mathsf y_N$。这不要求 augmentation monotonicity。

隐藏原 generating marks 后，自然 spin marginal 为 $h_w\,d(\mu\otimes\mu)$，$E h_w=1$、$\|h_w\|_2\le\sqrt3$。目标 prior 独立归一，先于 j 积分。将这个 joint 误换为未偏置双 spin 会丢掉成本；本稿没有这样做。

对于第一矩，Cauchy 与原 $\mu M_w^4\le3V^2$ 给 $E_P\mathsf y_N\le3$。对于四阶，条件 Jensen 给 $E_P\mathsf y_N^4\le V^{-4}E_{\rm nat}(M_w^1)^8$，再由 $h_w$ 的 L2 和 $\mu M_w^{16}\le15!!V^8$ 得 $\sqrt{3(15!!)}$。这些是非负 summable source 的旧 Wick ceilings，不是关于完整 current law 的 density 界。

同一 P 上 PPD19 的 $E(W_E/\lambda_R)^2\le2/p^2$ 仍适用，因为没有先按 j 改 conditional padding。BLC22 的 zero-W_E 商定义为零；在实际正 Gaussian 的支持记录上原 pool 非空，仍明确保留零安全合同。

从 $\mathcal J_R(A)\le B_R E[1_A(W_E/\lambda_R)\mathsf y_N]$，以 Hölder 指数 2、4、4 得 $C_* B_RP_R(A)^{1/4}$，其中 $C_*=\sqrt2\,p^{-1}[3(15!!)]^{1/8}$。所有因子平均于同一 P，不要求 A 与 E 或 $\mathsf y_N$ 独立，也不使 latent A 自动成为 record measurable 的 selector。

## 7. 同一 pool 的系数、observer 与限序：BLC24–29

原查询每条边触及 charged core $A\subset K$。因此 $E\subset K\cup\{\text{最近邻于 }K\}$，度六且 $w_R\le1$ 给 $W_E\le7|K|$。结合刚证 $E\mathsf y_N\le3$，BLC24 的常数为 21。作者明确说明与其旧 RCE 常数 42 的 small-root 机制重叠，并从旧 BCR/MPC/SSG 重新构造；不是借 pending RCE verdict 付前提。

对 $\mathcal D$ 分小根与 large-low-cycle，再分别应用 BLC24、BLC13 与 BLC23，得到 BLC25。用同一 $H_R$ 时 rare-event term 至多 $C_*B_RC_\vartheta^{1/4}(2+\lambda_R)^{-2}$，故 BLC26 的主项是 $B_R(1+\log(2+\lambda_R))/\lambda_R$。该正系数分解只对 $\mathcal D$ 及其子事件衰减。

BLC27 仍是原强度 $\alpha_Rw_R(z)/\lambda_R$ 下、仅在 E 观察的两个原 Gaussian records。unit-noise 加权 sum 的噪声方差为一；对噪声平均后其与 U 的乘积恰为 $\alpha_R\mathcal J_R$。权重由实际 beta 的 E 可测，不使用 block exploration 作为 side information。

当 $m_R>0$，以 $\mathfrak F/m_R$ 定义 posterior，但 energy 本身对未归一有限测度 $\mathfrak F$ 积分。Cauchy 和旧 PPD24 给分母 $m_R+2B_R\alpha_R/p+2B_R\alpha_R^2/p^2$，没有额外遗漏或多出的 m。$m_R=0$ 不定义 normalized posterior；所有有限测度积分为零。$\alpha_R=0$ 的右边为零，不宣称零强度时 beta 本身没有信息。

将贡献归一需除以同一 m，故保留 $B_R/m_R$。若 B_R 增长，必须保留显示的 log/R 代价；若观察 response product，另乘 $\alpha_R$。正文没有用 qualitative convergence 吞掉这些因子，也没有把此能量 lower bound 倒转为 prediction upper bound。

BLC29 的 complement 正好是小根与 large-$\mathcal D$ 两部分，因系数 integrand 已非负可相减。$h_R=\lceil\epsilon\lambda_R\rceil$ 带来的额外 $1/\lambda_R$ 已保留。若固定 B 下已有 $\mathcal J_R\ge j_*>0$，取 $\epsilon=j_*/(84B)$ 后 small-root 主误差为 $j_*/4$，其余趋零，得到至少 $j_*/2$ 的承载下界。该假设自身强制 B>0。

必要的「大且回路丰富」几何只约束这条 mixed coefficient 路线。它不是证明整个最优 Gaussian predictor 正性必须由这个特定 trial 承载的定理，更没有给原 actual j 的正性付款。

## 8. 支持数组、来源比较与未付项：BLC30 及结尾

在固定完整 cube box D 上，内部所有 $n_1(e)=2$，只把固定 adjacent a、b 的边 e0 改为 3，且 $n_2=0$、跨边双零，确有边界 $a\triangle b,\varnothing$。raw support 是全部内部边，故每 cube 取一个正 square 可得 $|D|/8$ packing。forced-odd graph 只有 e0 及其余 isolates，所以组件数恰为 $|D|-1$。

有限图数组权严格正；固定 D 的临界 cylinder 可直接用 RPC7 的 $p_0(D)>0$ 与原 fixed-sector formula。这里是固定有限 incident set 的事件，内部完整正连通和零跨边已经保证 K=D；没有仅从 cylinder convergence 推不受控的 growing nonlocal connection equality。

这个例子精确证明 raw plaquette abundance 不强迫 forced-odd component count 变小，故不自动改善以该数写出的旧 fee exponent。它没有计算真实 connectivity normalizer 的渐近值，没有证明其必然衰减，也不是固定正质量 IRM 的反例。正文 LF346 的最后一句明确把例子限于两个有限几何量的区分，我依此范围接受。

作者对 failed backbone-entropy 分支有明确失败记录，没有拿数值 coupling、connective constant 或模拟来补洞。BPT 仅用作已读未审作者背景；RCE 的旧 pending 时态对应形成时接触，后来 root 的 metadata 通知并不改变当时未读完整审查的事实。

B36 完整 main/review/formation 已在我的候选前准备中实际读取；本轮再次核对作者实际角色字段与 captured fixed-ref leaf 身份。它针对真正 fully deleted FK 与 parity matching，不是本稿的 raw integer-current bit experiment。比较没有把 same name 的 kernel、source-square target 或 peer 的票数挪到 BLC。我的读取不延伸到 B36 未独立采用的深层祖先。

旧 CFK、RPC、BCR、MPC、SSG、PPD、SG 的核心主文和完整对应 review 均有我的实际全读或本人精确既读依据。CFK 的完整组件、SSG 的真实 source-density、MPC 的 mixed positivity、PPD 的原 padding/pool moments 以及 SG 的无限临界 susceptibility 各承担不同前提。我的旧作者身份已披露；它不使我成为 BLC 新证明作者。

## 9. 完整性、执行和最终结论

本人自写并全文读过 `review_metadata.py` 后才以 UV 执行。首次当前核验于 2026-10-12 17:27:37.171050 UTC 完成 169 项直接检查、差异 0：52 个作者绑定、50 个本人准备绑定、各自完整 resident 文件集、21 个 source path/identity joins、captured commit/tree/五 Markdown leaf 与公式/请求标签。标签检查不算数学证明。

这些检查不重跑任何旧 nested helper 或全部深层 ancestry。作者的 47 项、root 的 260 项等是被读到的外部历史，不是我的检查。我的四次显示裁剪均在本阶段恢复，详情及完整输出锚在执行账；没有把缺失显示计作完整阅读。没有数学程序、remote write、peer/旧文件写入或收到 helper 的执行/import/source/adaptation。

我接受 BLC-v1 原字节的有限及原临界结果：原大根的低 plaquette 密度指数尾，原 full Gaussian prior 的小根付款，selected 质量与该事件的 same-pool 系数衰减，以及以已正 J 为前提的必要承载几何。没有要求作者修订或补充证明。所有未付正响应、density/质量成本、临界限序和原题 **OPEN** 的边界保持。
