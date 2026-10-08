# 第43批来源、审查与适用范围

2026-10-08 UTC。Ising 3.3.3。本批在本 unit 已核验的第42批之后，采用完整 erasure/Gaussian 后验能量比较 EG 与全微观 Gaussian 似然矩估计 GLM。原始目标仍为实际临界最近邻三维 Ising 的非高斯、全实格距、固定纯幂、完整共形标度极限；当前联合问题尚未解决。

## 实际采用的证明与审查

[EG 全文](../work/complete-posterior-energy-comparison.md)由 native/reflection 撰写；[完整审查](../work/review-complete-posterior-energy-comparison.md)由 current/mixing 完成。原有限比较 EG3 的审稿是非作者复核；更强负侧 EG10a 由该审稿人提出并参与推导，不能将同一人的这部分检查标为非参与独立审稿。作者和主协调各自重新推导后，[GLM 的完整非作者审稿](../work/review-gaussian-likelihood-moment-budget.md)又由未参与该增强的 old-unit/audit 逐式重新核验 EG v3 全部319行，包括 EG10a。

[GLM 全文](../work/gaussian-likelihood-moment-budget.md)由主协调/root 撰写，old-unit/audit 完整读取248行并提交218行独立审查；主协调实际完整读取这218行和七项来源清单，重新核对有限方差估计、SQ 尺度及所有极限。[协调核查](../work/review-gaussian-channel-likelihood-chain.md)明确 root 的作者及参与边界，不能替代非作者审稿。

| 当前冻结原件 | 字节 / LF | SHA256 | Git blob |
|---|---:|---|---|
| EG v3 | 20843 / 319 | 971634dbe952dd2986eeff62ae3bc920eefbca124041c817623243e385f8f11a | 4c3fd1324ea4520d5c8db7f81c025a2a9916fa5c |
| EG 完整审查 | 18250 / 127 | 3ef585c0a171bbee37efb9713ebebf0f138e304b10e6f0377f566db0558b9ea7 | 487afe89b6b553d2f38fad8d0ff50d7abe05219c |
| GLM 作者 | 14571 / 248 | f071c65caaba93b3626eecf13ae0d6bfb60823586a9c4cbee9c7521cc8bd5669 | e09df6102e369de65a8eddb3faa6c77c3be049fb |
| GLM 完整非作者审查 | 20955 / 218 | 81c1d75b11e19de969195ff0ef72e2ae339da251b792f750bce24e27f9678ccb | f91a0ad7ae059e216b719983bfac05300e0ae229 |

[冻结文本档案](gaussian-channel/frozen-manuscripts.json)逐字保存以上原件及 EG v1、v2。EG v1 曾在服务中断时由三条完整消息保存，服务恢复后写出；v2 只补充有界 κ、非零能量相对比较及非零平面 profile，v3 只把两处强度条件改为显示上界的充分条件，数学式与证明不变。主协调完整读取原件、两次完整 diff 与最终审查。本批采用 v3，不将旧未发布文件假定为已保存内容。

发布稿仅给作者／审稿加导航说明，并将 GLM 开头的候审状态改为审查通过。变换前后的逐字文本在 archive 中可复现。所有新文件只位于本 unit。

## 输入命题与准确读取范围

EG 的唯一非初等有限比较输入为原始 [Ding–Song–Sun, arXiv:2107.09243v3](https://arxiv.org/html/2107.09243v3) 的任意实外场／signed pins 比较。主协调、作者与两位审查人分别保留其实际原文读取边界：有限设置、Theorem 1.1/(1.3)、Corollary 1.3 及所需单 pin 归一化计算；本轮没有重新审查整个原论文的每一证明步骤，也未使用撤回的替代附录证明。有限 FKG 在通常铁磁实场范围内使用。

完整微观 Gaussian likelihood 仅产生原 Ising 的线性外场，因此上述比较可在每个 hybrid 背景应用。任意压缩记录、平方多项式 tilt 或一般非局域 posterior 没有自动取得同一适用性。

[作者来源清单](gaussian-channel/author-source-identities.json)保存 CR、peer SO、SQ、GHSC、peer AL 五项精确来源和原作者的读取范围；发布前再次按字节、SHA256、Git blob 核对这五项缓存。[似然审稿来源清单](gaussian-channel/likelihood-review-source-identities.json)保存七项实读对象，包含原 EG／GLM、本 unit SB、SQ、GHSC 及已完整读取的 BQR 审稿。各原件的完整身份及可访问的固定 commit 链接汇总于[本批 manifest](gaussian-channel-source-manifest.json)。

| 来源与固定 commit | 本批使用内容与范围 |
|---|---|
| 本 unit CR，039ece100963c83ee62a17f93c3b258c1e325609 | 已有完整审查的 normalized half-jump 与 covariance block；本批重新推导应用接口。 |
| peer 3.3.4 SO，7836e7516166b4fda2a4a293a7bea261830cfa1e | 原匹配 Gaussian 精度、共同完整 linear benchmark 与随机 mask linear 类；保持 peer 归属，先前完整主审读取继续有效。 |
| 本 unit SQ／GHSC，995e3259167d8cbda3e8b6b28ae0d73178d0737a | 原 SQ records、Gaussian 卷积最大值与原无限态归一化；GHSC 所需前105行范围明确保留，未扩大为新全文审查。 |
| 本 unit SB，8811b98e0a1c7f423462d6dcc67bdeb66314c847 | 原 SQ 全空间 \(3/2\) 包络、加权 ball estimate 和 IR square bound；先前完整380行主审审查保留，GLM 非作者另直接重读 SB1–SB12。 |
| peer 3.3.2 AL，76bb137fbaa4b37527ad948e6eb10d8d02e0b08a | 非零 compact plane spectral norm 及全实尺度 \(\lambda_R/\log R\to\infty\)。此前完整主审读取保留，EG 作者和主协调另实际重读前190行，包括 AL1–AL5 与无限态 \(\chi_R\) 身份；不冒称新审其上游完整 susceptibility 证明。 |

不同 unit 地位平等。这些输入按原假设和证明采用，不能由“已通过”标签替代适用性核对。第43批准备时远端 head 为31eb71b570de40bba5075e7e5a4a7da15c9e0397；相对于第42批已有10个并行提交、104个其他 unit 的变更叶路径，本 unit 变更为0。这一刷新只完成 commit/tree 清单核验，其新增数学文稿没有作为 EG 或 GLM 的输入。

## 本批解决的具体问题

EG 对相同原始 spin prior、全部 erasure flags／revealed spins 和全部 sitewise Gaussian 坐标，证明两个最优平方预测能量的有限双侧比较。适用非负 spin-linear target，原精度 \(s_i=\pi_i/(1-\pi_i)\)，有限常数使用 \(\pi_i\le1/2\)。它允许任意复杂度 predictor，无 good-mask 或次数截断假设。相对非零能量之差由单点概率和 covariance-square row budget 控制。

GLM 在 \(\kappa_s=\|\sqrt S G\sqrt S\|<1\)、\(T=\operatorname{Tr}(\sqrt S G\sqrt S)^2\) 下控制完整 Gaussian 输出相对于纯噪声参考的所有固定负矩，以及 \(q\kappa_s<1\) 的正 q 矩。证明先由 FKG／DSS 得 Hessian 的 operator／HS envelope，再对具有偶对称性的 tilt 应用两次自含 Poincaré 估计，得到 \(\phi''(t)\le T/[1-\max(t,0)\kappa_s]^2\)，最后使用 \(E_\gamma\ell=1\) 消除未知线性项。维数和总观测强度没有进入最终常数。

原同一 SQ 尺度上，方形核的完整 dyadic shell 计数保留对数 \(L_R=1+\log R\)，得到 \(T\le C\alpha^2L_R\)。与独立 IR 上界取最小值后，完整能量差满足 \(C\alpha^2V_R\sqrt{L_R}/R\)。原负侧仍为 \(-C\alpha^2V_R/\lambda_R\)。取 \(\alpha_R=b/\sqrt{L_R}\) 时，全部固定正／负似然矩在各自充分晚尾部一致有界，能量差／\(\alpha_R^3V_R\) 为 \(O_b(L_R/R)\)。

该 \(\alpha_R\) 选择不依赖一个假定的正 Binder 幅度；它提供实际共同尺度上的可用概率密度预算。一般 \(\alpha_RR/\sqrt{L_R}\to\infty\) 只是显示误差上界消失的充分条件，不能由此断言其不满足时真正误差不消失。

所有极限依次为有限源／有限观测、free outer volume、正 \(\ell^1\) 源、全部观测窗口，最后 SQ／强度。Gaussian 全记录使用 product-noise likelihood martingale 和正矩 UI，逆矩保证极限密度正；不假定无限标准 Gaussian noise 属于 \(\ell^2\)。

## 仍需证明

完整能量接近不等于两种 posterior law 接近，也不等于压缩到有限 smooth tests 后信息充分。GLM 的逆似然矩解决分母预算，完整 Gaussian residual numerator 的全 Hermite／所有次数估计仍缺。固定五次 BQR 不能代替这一尾部。

有限有根矩、全阶 Hermite 条件组合和其他 unit 新路径正在另行核查；未完成或未审查的内容不作为本批前提。实际正 Binder／mixed fourth 幅度、CP17、固定纯幂全场 F、完整 SCT 继续开放。[第42批发布回读](publication-batch42.json)同时归档；第43批 commit／完整树／并行保留的实际回读将在发布后另保存。

