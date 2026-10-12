# 原强度 Gaussian 观测：fresh 全空间基线与终端池上界

Ising 3.3.3；2026-10-12 UTC。FFB 的完整非作者审查及 TPG-v2 的同一次完整接续审查，当前均为 **PASS within stated scope**，均无未解决必改项或数学阻塞。TPG-v1 的归属问题及其历史 REVISE 原样保留；v2 仅修订两处历史归属及三处版本说明，全部数学字节不变。当前接续审查不增加第二张独立审查票。具体对象、贡献及接收记录见[本批来源审计](../input/fresh-full-and-terminal-pool-gaussian/source-audit.md)。

## 本批推进与原题边界

本批处理同一个真实完成记录选择下的 Gaussian 预测问题。它给出 fresh 终端参照的全空间响应下界，并给终端池的完整非线性预测增加原观测强度因子。二者结合说明：即使不改变物理核，完整观测与终端池观测也可能保持宏观差距。因此，将自然物理核的全空间下界与 fresh 池上界直接相减，仍不足以得到原协议的非线性剩余或 Binder 矛盾。

原题保持 **OPEN**：实际三维最近邻临界零场 free Ising 模型，要求固定 \(c>0\)、固定 \(\Delta\in(1/2,1)\)，使 \(c a^{3-\Delta}\sum_x\sigma_x f(ax)\) 沿全部正实网格 \(a\downarrow0\) 收敛到唯一完整 \(\mathcal S'\) 随机场，并有全部 Schwartz 混合矩、OS 与聚类、非 Gaussian 性、规范化的光滑分离点相关核及完整 Möbius／特殊共形协变。当前有限尺度与条件族估计没有建立这些全局结论。

本批保留原始 Gaussian 权重、原图的方差与强度标尺：

\[
w_z=e^{-|z|^2/(2R^2)},\quad
W=\sum_z w_z,\quad V=E_G M_w^2,\quad
\lambda=E_G(M_w\sigma_0),\quad s_z=\alpha w_z/\lambda.
\]

两组原 ordered pair priors、所有重复物理 marks、实际整数回答、共同 proper stop 和原普通完成均保留。选择在物理着色和 Gaussian 噪声之前完成；其实际完成记录投影密度满足 \(0\le j\le B\)，实际质量为 \(m\)。不能将使用新生成自旋再次选择后的核继续当成原 fresh 核。

## 1. FFB：fresh 全空间响应有定量下界

[FFB 主文](../work/full-gaussian-baseline-of-the-fresh-terminal-reference.md)在同一个选定完成记录上另采样两个独立的终端 free spins。终端删边图记为 \(H_\beta\)，它保留所有顶点及整个原 source。以原 \(V\) 归一化，令 \(v_\beta=V_{H_\beta}/V=1-\ell_\beta\)。NPF 的独立非负方差损失项给出

\[
\int\ell_\beta\,d\mathfrak F\le\min(m,B\delta),
\qquad
u_{2,\mathrm{fr}}=\int v_\beta^2d\mathfrak F
\ge m(1-B\delta/m)_+^2,
\qquad u_{6,\mathrm{fr}}\le3u_{2,\mathrm{fr}}.
\]

这里的损失界没有 padding 分母；六阶量指磁化总次数六，不是 \(U^6\)。独立性只在给定记录后使用，隐藏记录后的混合并不被误当成独立乘积。

完整原 Gaussian 输出产生不需要记录信息的统计量

\[
T_i=\sum_z\sqrt{w_z/W}\,Y_z^{(i)}
=M_i/\sqrt{\lambda W/\alpha}+Z_i.
\]

对 sign 或 tanh 的明确有界测试，FFB 证明

\[
r_{\mathrm{fr,full}}
\ge\frac{c_\psi^2c_G\alpha}{1+3c_G\alpha}
\,m(1-B\delta/m)_+^2,
\qquad
\mathcal E_{\mathrm{fr,full},0}\ge r_{\mathrm{fr,full}}^2/m.
\]

下标 0 表示完整观测者看不到完成记录。\(c_\psi>0\) 是原稿明确给出的噪声卷积常数；\(c_G>0\) 来自所有实 \(R\ge1\) 上的原 Gaussian source 卷积比较 \(V\ge c_G\lambda W\)。零质量不形成上述比值。

在既有的固定 \(B\)、\(\liminf m_R\ge b>0\)、\(\delta_R\to0\) 族上，对任意预定 \(0<\alpha_R\le\alpha_0\)，响应至少为固定正数乘 \(\alpha_R\)，能量至少为固定正数乘 \(\alpha_R^2\)。无需 \(\delta_R=o(\alpha_R^2)\)。这是一条保留全部族假设的结论，不生成该族或它的正质量。

FFB 的完整独立审查及作者接收已经完成。其非阻塞出处说明也明确采用：精确零亏损时 LH 最小 lift 消失的特殊规则来自 **MSB1／MSB 第 4 节的正 source-square 预算**，不能只归于 NPF 的方差损失界。一般 FFB1–13 不以该特殊句为前提。

## 2. TPG：终端池完整后验具有平方强度因子

[TPG 主文](../work/fresh-terminal-gaussian-strength-and-natural-comparison.md)在每个真实记录的 fresh free Ising 图上识别 Gaussian 后验：它是同图带随机实外场的 Ising 模型。有限 Bayes 公式、创新鞅与 Itô 等距给出完整后验能量的强度积分。这里使用 DSS 的任意实外场协方差上界，并先用 FKG 保证非负，再平方。

原 Gaussian Fourier 变换在格点对偶环面上非负，原二点函数正定，因此 \(F_H(z)\le F_G(z)\le\lambda\)。结合 hard-pool 的 Rayleigh 测试及独立噪声下的条件期望收缩，可得

\[
q_G(H,E;\alpha)\le\min(1,\alpha)q_{\mathrm{hard}}(H,E).
\]

这个结果控制整个可测后验，不限于线性估计或固定多项式次数。两个 fresh replicas 只在同一记录条件下独立，故其乘积预测能量带平方因子：

\[
\mathcal E_{\mathrm{fr,pool}}
\le\min(1,\alpha)^2
\min\{m,B\delta/p\},
\qquad p=\tanh^2\beta_c.
\]

此上界允许池观察者看到原完成记录及指定 marks/index；不给这些额外信息只会降低能量。自然物理核的 SSG／QAC 完整输出下界则无需这种信息。保留原质量和原强度后，固定 \(B\) 正质量亏损坍缩族上的差值除以 \(\alpha_R^2\) 仍有正下界，不要求亏损相对强度平方有额外速率。

## 3. 同一个 fresh 核已足以产生全空间／终端池差距

FFB 的全空间下界与 TPG 的池上界可以在**同一个 fresh 核、同一个选定完成测度、同一个原 source 和同一个强度**下比较：

\[
\frac{\mathcal E_{\mathrm{fr,full},0}
-\mathcal E_{\mathrm{fr,pool}}}{\alpha^2}
\ge
\frac{c_\psi^4c_G^2}{(1+3c_G\alpha)^2}
\,m(1-B\delta/m)_+^4-\frac{B\delta}{p}.
\]

在上述既有族上右侧保持正下界，即使完整观察者看不到记录而池观察者看到记录。这给出了一个原实验内部的基线，精确指出先前自然全空间／fresh 池比较中信息范围的作用。它不证明两个物理核相同，也不证明协议所需的 native benchmark 已经支付。

## 4. 首次低响应之后的贡献可定量删去

在 TPG 所列 LH 子类内，实际完成密度保持为回答后下降、原 \(\chi_k\)、predictable mask 与有界原未来因子的乘积之和。STC 的同一个首次低响应入口给出

\[
m_{\mathrm{post}}\le3\varepsilon+\delta.
\]

实际自然物理密度的 \(L^2\) 界与原 Wick 八阶上界给出 \(\int U^4d\mathfrak F^{\mathrm{nat}}\le105\sqrt3 B\)。因此同一个完整 Gaussian 有界测试的可加响应满足

\[
0\le r_{\mathrm{post}}/\alpha
\le\sqrt{105\sqrt3 B(3\varepsilon+\delta)}.
\]

产生入口的前一个答案仍在 pre 部分，后续源再次出现的整个尾段只支付一次。该结论将原完整观察响应定位到首次低响应以前；它没有说明这部分在 Gaussian 时钟上足够早，也没有使其自动成为终端池可测量。

## 5. 下一步保留的精确对象

实际选中物理自旋仍由原图上的 \(K_G\) 给出，已查询的所有正整数 counts 必须恢复。若选择依赖未查询电流，条件核还包含真实 Bayes 权重。终端 vacuum residual 并不把它变成 \(\mu_{H_\beta}^{\otimes2}\)。

后续需要在**同一个终端观测池**内，控制这个实际核，或直接支付协议要求的物理响应。旧 QVL／CD／NPF 已经提供其明确法则下的 fresh 标量、有限向量和后验比较；重复这些估计不能代替实际核的缺口。本批没有采用任何其他 unit 的结论来填补这一实际核缺口。

有限自由图、固定 source／观测集合、真实临界记录、固定实尺度的完整可和 source、countable 条件期望及最后的尺度族极限各自保留原顺序。所有数学检查为解析推导；文件哈希与读取记录只提供身份和执行证据。
