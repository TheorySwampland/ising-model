# 第十四批原生流路线：CO/VC 最新全文接入

2026-10-08 UTC。阅读与比较：native14。固定远端检查点为 324884dcd41e0c99312cc2a5fd0d880ad4154af3，完整树 ad84f0839fc3011415d3e0257cf0e82a8abafd32。本记录只新增本单元输入档；四份 peer 稿及已有 NS 数学稿均未修改。

**判断：两项进展与 NS 兼容。CO 严格证明旧 CK seed-potential 在真实条件记录平均下也会严重过计；VC 用逐个完整真空分量的可预测补偿量消除这种重复计数。VC 的有限真空引理可在 NS 的实际共同剩余图上使用，但其 critical first-moment 和 second-moment 等价仍属于 CK 的原碰撞条件律、原 compact profile。它们没有提供 NS 原始停止律下的正平均，也不消去碰撞因子。**

本次两份 canonical 主稿及各自 review 均实际全文读完。下面重构与接口判断所需的有限论证，不把来源中的审查标签当作重构的替代，也不宣称重新审查其全部历史原论文链。没有运行新的流模拟或数值枚举。

## 1. 精确对象、实际阅读与角色

四个新源都来自同一固定提交下的 3.3.2/work/：

| 稿件 | UTF-8 bytes / LF | Git blob | 实际阅读 |
|---|---:|---|---|
| [stopping-core-overcount.md](https://github.com/TheorySwampland/ising-model/blob/324884dcd41e0c99312cc2a5fd0d880ad4154af3/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/stopping-core-overcount.md)，下称 CO | 15,731 / 192 | a8dd632a920e3303837c0bd06f9b2599b5511135 | 全文，CO1–CO13 和全部范围、角色段。 |
| [review-stopping-core-overcount.md](https://github.com/TheorySwampland/ising-model/blob/324884dcd41e0c99312cc2a5fd0d880ad4154af3/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/review-stopping-core-overcount.md) | 24,745 / 142 | bbb6ea8078357d37ce4540195d18e411da9dd5c5 | 全文，含 raw/canonical 的角色与可逆绑定。 |
| [predictable-vacuum-seed-cost.md](https://github.com/TheorySwampland/ising-model/blob/324884dcd41e0c99312cc2a5fd0d880ad4154af3/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/predictable-vacuum-seed-cost.md)，下称 VC | 21,238 / 240 | efe7657d54822b4c6b62abf35a541e13fc6df355 | 全文，VC1–VC16、固定源极限和全部输入范围。 |
| [review-predictable-vacuum-seed-cost.md](https://github.com/TheorySwampland/ising-model/blob/324884dcd41e0c99312cc2a5fd0d880ad4154af3/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/review-predictable-vacuum-seed-cost.md) | 25,851 / 179 | 90c7bac61e4d8ffa186d6ceb02553ac05f23c8f3 | 全文，特别核查 initial seed filtration、entrywise spectral comparison、first-moment UI 与 square/exponential Fatou 的区别。 |

两项主稿作者均为 peer 的 branch_energy_audit。CO 记录 peer 协调者的 query-geometry 检查和 conditional-mean 观察；其完整审查者为 occupied_proof_review。VC 记录 peer 协调者对固定源 UI/Fatou 的数学贡献；其审查者 frontier_intake 也明确披露较早的 scalar/Gram 输入和有限预检角色。这些是各自单元的角色，不混同为本单元 root 的参与。本次比较者没有参与这四稿的形成，但本人是 NS 的作者，故这里也不构成 NS 的第二次非作者认证。

SHA-256、完整路径、工具取得方式、固定树核对和实际阅读范围另存于 native14-late-intake-sources.json。CO/VC 内的 raw 与 canonical 数学等价已有精确绑定；本次实际读取和校验的是上表 canonical 对象，没有把其较短 raw 对象的身份当成当前文件身份。

## 2. CO 的新失败边界是实际平均过计

CO 用 \(K_{n+1}\)，将顶点写成 \(W\cup\{b\}\)，其中 \(|W|=n\)、\(a\in W\)。所有耦合有限且
\[
\tanh J_n=e^{-1/n^2},\qquad f=1_a+1_b.
\tag{LI1}
\]
律是 CK 的原始两次源对实验在物理四标记相连事件 \(E_4\) 上的条件律
\(\widehat Q_f=Q_f(\,\cdot\,|E_4)\)，再作 CK 的精确 residue lift。这里“原始”限定的是原模型、原源和原 conditioning，不能读成未条件化的 \(Q_f\)。

检查其核心概率不是未知代价的单一稀有配置：对一个固定有序 tuple \((a,a,b,b)\)，两条原流各自无源，连接事件仍为 \(a\leftrightarrow b\)。若 \(g=G(a,b)\)，则
\[
V_f=2+2g,\quad D_f=4(1+g)(1+3g),\quad
\widehat Q_f((a,a,b,b))=\frac{2g^2}{D_f}\ge\frac1{32}.
\tag{LI2}
\]
此式保留了物理重复点和完整碰撞分母。

其平均过计证明中最易出错的三处都成立。第一，带源 \(\mathbb Z/4\mathbb Z\) 流的内部 \(K_n\) 边可自由取均匀 residues，连到 \(b\) 的边由散度唯一确定；这是有限群上的显式双射，不是把 \(\mathbb Z/4\mathbb Z\) 当成域的秩论证。第二，给定一个内部 star 后，其余 \(b\)-边 residues 有一个总和约束；删去一个固定坐标才得到独立均匀变量。由两次 Chernoff 和所有顶点的并集界，先证明一个同时良好的事件，随后才能对依赖探索的首个 \(b\)-边查询起点使用它。第三，全部有限权重的密度相对均匀流至少为 \(e^{-2}\)，所以该事件在实际有限耦合律下仍有固定正概率。

CK 的指定 query order 永不从 \(b\) 发起查询，也不查询 residue 为零的 \(ub\) 边。在首个 \(b\)-边查询前，其起点的内部 star 已读完；因此同时良好事件迫使至少 \(n/32\) 个最终核心顶点仍在删边图 \(H\) 中保有与 \(b\) 的直接强边。对其残余协方差只用正确方向的固定图 GKS 下界，得到
\[
\overline S_f(\alpha)\ge n/64
\]
的 \(\alpha\)-可测事件，其真实条件记录概率至少为 \(e^{-2}/64\)。全 residue 事件本身可以读到未查询边；证明只将其推送为记录事件，没有再条件化剩余真空并保留错误的独立核。

另一方面 \(M_f(K)\le2\)、\(\Lambda_f(H)\le2\)，而在所选 tuple 上每个剩余补全都有 \(M_f=2\)、\(\mu_\alpha=2\)。故
\[
E_{\widehat Q_f}\overline S_f^2\ge c n^2,\qquad
E_{\widehat Q_f}(\overline S_f\mu_\alpha)\ge c n,\qquad
E_{\widehat Q_f}M_f^2\le4.
\tag{LI3}
\]
这严格排除一般有限图上仅用真实质量二阶矩及有界谱参数去反向控制旧 seed-union cost，连把平方成本换成所提 mixed cost 也不能普遍修好。它没有否定 CK 的精确 disintegration。

这里度数为 \(n\)、\(J_n\to\infty\)、源只有两点。它不是固定 \(\beta_c\)、度数六、完整膨胀 Gaussian 源的三维临界反例，也没有否定特定 critical CK25 budget。

## 3. 同一重复 tuple 直接显示 CO 与 NS 停止律不同

在本单元 [NS](../work/native-two-parity-stopping-batch14.md) 的原始两色奇偶停止中，tuple \((a,a,b,b)\) 使两个独立 residual boundaries 一开始就都为空。因而
\[
F=\varnothing,\qquad T_-=\{a\},\qquad T_+=\{b\}.
\tag{LI4}
\]
其原始 tuple 质量为 \(1/V_f^2\)，没有除以 \(\delta_f\)。剩余图就是完整原图，剩余 pair 是原双真空；其命中核恰为 \(G(a,b)^2\)，NS13 的单端口式在这一分支已取到该精确核。

相对地，CK 的 \(\mathbb Z/4\mathbb Z\) charge 将同一物理 tuple 写成 \(p_a=p_b=2\)，需要在 \(E_4\) 条件律的 residue 表示中形成一个连起两物理点的核心。CO 的大核心正利用了这个机制。因此不能把 CO 的高成本记录称为 NS 的同一停止记录，或将其概率直接搬到 NS。两者共享固定残余图上的双真空技术，但原始 disintegration 与初始 charges 不同。

这也说明 CO 并未给出 NS 平均证书趋零的反例。反过来，NS 在 LI4 的简洁表现也不证明其余原始记录的残余协方差或端口成本有良好尺度预算。

## 4. VC 的有限可预测成本确实可以复用

先在任意固定有限自由图 \(H\) 上固定非负 observer \(g\)、一组 distinct geometric seeds \(T\)，取真正的独立双真空。按照事先固定顺序，若一个 seed 已在先前揭示的分量内则跳过；否则揭示它的完整支撑分量，包括零 crossing currents。由边权乘积分解，条件剩余图是删去已知完整分量的诱导顶点补图 \(D_i\)，其两条流仍是独立原真空。

设新分量质量为 \(X_i\)，令
\[
m_i=\sum_{z\in D_i}g_zG_{D_i}(t_i,z)^2
       =E[X_i\mid\mathcal F_{i-1}],\qquad
\mathcal A_T=\sum_i m_i,\qquad M_T=\sum_iX_i.
\tag{LI5}
\]
跳过步骤取零。给定 \(H,T,g\) 后，\(m_i\) 对先前 complete-component 记录可预测；\(\mathcal A_T\) 通常不是初始数据的函数。

令 \(\Lambda=\|\sqrt g\,G_H\sqrt g\|\)。HP/CK 的三点同分量上界给单个分量
\[
E[X_i^2\mid\mathcal F_{i-1}]\le2\Lambda m_i,\qquad
0\le m_i\le\Lambda.
\]
所需 \(\Lambda_g(D_i)\le\Lambda_g(H)\) 由非负矩阵的 entrywise GKS 与绝对值 Rayleigh 向量得到，并不声称协方差在 Loewner 序上随删点单调。\(m_i\le\Lambda_g(D_i)\) 则由协方差的 Gram 表示得到，包括 \(g(t_i)=0\)。

每个新分量只计一次。有限 martingale differences 正交，于是
\[
E\mathcal A_T=EM_T,\qquad
E(M_T-\mathcal A_T)^2
=E\sum_i\{\operatorname{Var}(X_i\mid\mathcal F_{i-1})\}
\le2\Lambda EM_T.
\tag{LI6}
\]
这是 VC 的新有限输入；它比旧 \(EM_T\le S_T\) 的 union bound 多出了真实均值校准和可控误差。\(0\le\mathcal A_T\le S_T\) 路径上也成立。

若 \(\Lambda=0\)，则 \(g=0\)，质量与成本均为零。其一侧指数估计限于 \(\Lambda>0\)，并同样闭合：对 \(0<s<1/\Lambda\)，
\[
E[e^{-sX_i}\mid\mathcal F_{i-1}]
\le1-s(1-s\Lambda)m_i.
\]
乘上 \(e^{s(1-s\Lambda)m_i}\) 构造有限步正 supermartingale。取 \(s=1/(2\Lambda)\)，得到
\[
E e^{\mathcal A_T/(4\Lambda)-M_T/(2\Lambda)}\le1,\qquad
P(\mathcal A_T\ge2M_T+4\Lambda u)\le e^{-u},\qquad u\ge0.
\tag{LI7}
\]
它控制的是成本相对已实现质量的过估计，不是 \(M_T\) 自身的指数上尾，也不直接产生质量下分位数。

若 seed set 在抽取双真空前已知且与它独立，条件于该集合后可使用以上证明，再平均。这正是可迁移到 NS 的有限接口；不要求该引理从一开始就在 \(E_4\) 条件律下陈述。

## 5. 与 NS 的合法有限接续，以及不能提前使用的量

考虑 NS 的尚未合并分支。条件于其原始停止记录及已查询双偶边 padding \((\alpha,\xi)\)，剩余 \(H=G\setminus F\) 上的两条流是真正独立真空。取由 \((\alpha,\xi)\) 决定的有限 seeds \(A_0\subseteq T_-\) 及非负 \(g\)，后者支撑于 \(B_0\subseteq T_+\)。这些数据在剩余真空抽取前已知。因此 LI5–LI7 给
\[
\begin{split}
E[\mathcal A\mid\alpha,\xi]&=\mu_{\alpha,\xi},
   \qquad \mu_{\alpha,\xi}=E_H^{00}M,\\
E[(M-\mathcal A)^2\mid\alpha,\xi]
&\le2\Lambda_{\alpha,\xi}\mu_{\alpha,\xi}.
\end{split}
\tag{LI8}
\]
此式只需先对固定 \((H,A_0,g)\) 用 VC 的有限引理，再按 NS 的精确原核条件化，因而不引入新的 source reweighting 或 \(1/\delta\)。对原始 NS 记录平均也合法，只得到相应原始平均的不等式，不自动得到一个数值尺度上界。

若取 \(A_0=T_-\)，且 \(g\) 在每个 \(T_+\) 顶点严格为正，则 \(\{M>0\}\) 就是 NS 的剩余桥接事件；取较小端口或零权重只给该事件的子事件。这说明新成本有明确的 original-law 使用位置。

但 \(\mathcal A\) 依赖随后观察到的完整真空分量和随机诱导补图。它不能被当成 NS15 的 \((\alpha,\xi)\)-可测端口或权重，不能在看到高收益剩余分量以后再选择 seed/g 并宣称保留原来的条件核。后验计算成本可以用作研究随机量；要把它变为预先可用的平均下界，仍需证明其在**该 NS 记录律**下的波动或二阶矩预算。

NS 的原多端口式已经使用 HP 的 projection lower bound 和 CK 的三点上界。VC 重用后者来校准 sequential cost，未替代 NS 的双 \(\mathbb Z/2\mathbb Z\) 停止柱事件，也未证明 NS 的原始平均有正下界。共同的 scalar 祖先与本次新的 martingale-cost 输入应分别归功。

## 6. VC 的临界部分保留原 conditioning 与源类

VC13–VC16 使用原 compact profile \(f_R(z)=f(z/R)\)，在 CK 的 \(\widehat Q_R=Q_R(\,\cdot\,|E_4)\) 下研究已连通的质量。其临界 first moment \(\mu_R\asymp\chi_R\) 来自所列 WX 原定理和 positive-core 条件；谱界来自同一 compact support 上的 fixed-dilation potential bound。这些来源在主稿和审稿中均有明确身份及阅读深度。本次没有新读 WX 的完整历史源链，因此这里采用其陈述的依赖，不另声称原论文级完整复核。

其固定 \(R\) 传递没有把无界量的全变差收敛误当成矩收敛。有限盒中先有
\[
E\mathcal A_{R,n}^2\le6W_R^2,\qquad W_R=\sum_zf_R(z)<\infty.
\]
它提供一阶 UI；配合有限记录族截断才得到 \(E\mathcal A_R=EM_R\)。更精细的误差二阶矩用非负逐原子 Fatou，指数式也用单独的非负 Fatou。没有平方 UI 或指数 UI 的偷换，也不要求在无限图上重新假定一个条件 exterior-vacuum kernel。

因此其确切结论是
\[
E_{\widehat Q_R}\mathcal A_R=\mu_R,\qquad
\|M_R-\mathcal A_R\|_2\le C_f\chi_R,
\]
从而
\[
\sup_R E_{\widehat Q_R}M_R^2/\chi_R^2<\infty
\quad\Longleftrightarrow\quad
\sup_R E_{\widehat Q_R}\mathcal A_R^2/\chi_R^2<\infty.
\tag{LI9}
\]
两边仍未证明。这个等价取消了 CO 所暴露的不必要过计，因此是有内容的更好目标；它并不使目标自动成立。

即使将来 LI9 获证，并由 WX 的 total-odd mean 与 Paley–Zygmund 得到某个正条件概率 \(p\)，回到未条件化实验仍是
\[
Q_R(E_4\cap E)=\delta_R\,\widehat Q_R(E)\ge p\,\delta_R.
\tag{LI10}
\]
它不是独立于 \(\delta_R\) 的原始 base event。也不能把 total-odd joined component 当成一条原 sourced current 的 native odd component。NS 保持完整 Gaussian 源的原始未条件化停止律；这个不同源类、不同记录及不同 conditioning 的预算不能因都出现 \(\chi_R\) 或真空二点函数而移植。

## 7. 本批采用与接续决定

本批保留 CO 为“实际条件平均也可能过计”的严格失败记录；不再把旧 \(S\)-型充分条件误写成真实质量预算的必要条件。保留 VC1–VC10 为可以在真正共同剩余真空上调用的有限工具，并以 LI8 明确 NS 的合法调用范围。VC13–VC16 作为其原 compact-source、collision-conditioned 目标及未决二阶矩来引用。

后续对 NS 的有意义新任务是分析原始 \((\alpha,\xi)\) 下这些 sequential deleted-domain costs 的波动，或找到无需探索整个后验分量的可预测端口预算。单凭 LI6 的均值校准、LI7 的相对过估计尾和 NS 的精确 disintegration，均不能推出新的非消失振幅。

这四稿不要求修改已冻结 NS1–NS23；没有失效的原始测度转换需要修补。它们给出了更精确的过计边界与一个可用的有限补偿量，尚未给出三维临界原始四点幅度的正下界。固定幂规范、完整实 mesh 唯一极限和非高斯 Möbius 协变等原始联合目标保持开放。
