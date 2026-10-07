# 当前状态

日期：2026-10-07。完整联合命题未解决，也未得到针对其确切模型与量词的严格否定。下列有限图与求和结果有完整证明并已交叉复核；没有以条件定理、数值值或其他 unit 的结论替代三维格点输入。

## 已确立的本批结果

设 \(G_{ij}=\langle\sigma_i\sigma_j\rangle\)，\(U_4\) 为四阶 Ursell 函数，\(W=G_{13}G_{24}+G_{14}G_{23}\)。

| 结果 | 精确范围与结论 | 证明与复核 |
| --- | --- | --- |
| 双边偶通道融合 | 任意有限零场铁磁图，四点互异，内部两条边耦合 \(K,L\)：\(\operatorname{Cov}(\sigma_1\sigma_2,\sigma_3\sigma_4)\le\operatorname{sech}(2(K+L))W\)，系数尖锐 | [证明](../work/even-fusion.md) §2–3；[复核](../work/review-even-fusion.md) |
| 实际三维微观推论 | 目标临界自由态中的两条不共端点最近邻边：\(-U_4/W\ge1-\operatorname{sech}(4\beta_c)>0\)，与边间距无关 | 同上 §6；由有限相关体积极限直接推出 |
| 局部外场响应 | 非负外场、内部边耦合 \(K\)：\(0\le G_H(a,b)-G_0(a,b)\le(1-\tanh K)m_a(H)m_b(H)\)，系数尖锐；未扩展到任意混号边界的绝对响应 | 同上 Theorem 2；Ding–Song–Sun/GHS 加精确插边代数 |
| 源点移动 | 同一原图上移动一个有标记源越过边 \(e\)：\(Q_{\rm new}\ge\tanh K_e\,Q_{\rm old}\)，\(Q=-U_4\)；对应 \(p=Q/(2G_{12}G_{34})\) 满足 \(p_{\rm new}\ge\tanh^2K_e\,p_{\rm old}\)，两常数尖锐 | [证明](../work/scale-transfer.md) §2；[复核](../work/review-scale-transfer.md) |
| 相关函数种子 | \(Q(a,b,c,d)\ge2G_{ab}G_{ac}G_{ad}\)；非负权重块满足 \(\delta(M)\ge\sum_xw_x(Gw)_x^3/V^2\ge V/(\sum_xw_x)^2\) | 同上 §3；另有 [偶通道下界](../work/even-fusion.md) (5.6) |
| 无指数接触消失 | 平移不变、自旋翻转对称 Ising 状态，边长 \(L\) 块的 \(\delta=-\kappa_4/(2V^2)\)：所有含距不超过 \(r\) 点对的贡献不大于 \(6\,4^d((2r+1)/L)^d\)，所以 \(r=o(L)\) 时消失 | [证明](../work/contact-normalization.md) §2–4；[独立复核](../work/review-contact-normalization.md) |
| 固定分离测试函数提取 | 若某固定非负平滑测试函数沿子序列有 \(\delta\ge\varepsilon>0\)，则可提取四个固定、支持分离的平滑函数及进一步子序列，保有统一混合四点亏损与 \(E\le(1-\eta)W\) | 同上 Proposition 4；独立复核 §7 |
| 非高斯见证传递 | 若四个固定非负测试函数有统一 \(E\le(1-\eta)W\)、\(W\to W_*>0\) 和所需矩收敛，则 \(\kappa_4(\Phi(\sum_i f_i))\le-24\eta W_*<0\) | 同上 §5；完整题面的矩收敛仍未证明 |

上述“已确立”指本单元所附推导经独立检查；没有宣称文献级新颖性或 Lean 形式化认证。

## 已排除的辅助推论

1. **微观亏损自动跨尺度。** 等耦合细分矩形周界具有精确比例
   \[
   -U_4/W=\frac{8\tau^{2r}}{1+6\tau^{2r}+\tau^{4r}},\qquad \tau=\tanh\beta.
   \]
   固定 \(r\) 时一致为正，\(r=\lfloor\varepsilon R\rfloor\) 时指数趋零。该图是删边后的模型，不能否定完整三维临界模型，但严格排除仅依赖局部有限能量、铁磁性和格点嵌入的推广。
2. **独立增广簇相遇能统一下推到物理两流相遇。** 链上二者之比精确为 \(1+L(1-p)\)，\(p=\tanh^2 K\)，随间距发散。
3. **绝对 Ursell 单调性意味着归一化单调性。** 五点星图加入两条内部配对边后，\(Q\) 增大，\(Q/(2G_{12}G_{34})\) 严格减小。
4. **直接对裸自旋对应用有界偶算子收缩已保留归一化。** 裸乘积的无穷范数是常数阶；必须先平滑每个插入并控制其尺度振幅。
5. **二维径向谱无需前置结构即可移植。** openai/math 所审源码先使用二维连续相关与共形协变。其谱值、平面对偶分离环路及余项指数不能作为三维已知量。

精确推导与来源分别见 [scale-transfer.md](../work/scale-transfer.md)、[even-fusion.md](../work/even-fusion.md)、[planar-method.md](../work/planar-method.md)；二维部分有 [独立复核](../work/review-planar-method.md)。

## 当前最集中的未证输入

令近对直径为 \(r\)、两对中心距为 \(R\)，用两个无直接边相连的大箱包住两对。原生 Gibbs 条件独立给
\[
\operatorname{Cov}(\sigma_1\sigma_2,\sigma_3\sigma_4)
=\mathbb E[(P_{D_0}A)(P_{D_1}B)],
\quad A=\sigma_1\sigma_2-G_{12},\quad B=\sigma_3\sigma_4-G_{34}.
\]

一个足够且不预设共形性的格点目标是
\[
\|P_D(\sigma_x\sigma_y-G_{xy})\|_2
\le C\omega(r/R)g(R),\qquad\omega(t)\to0,
\]
并同时证明四条跨对二点函数下界 \(G_{ij}\ge c g(R)\)。此时
\[
-U_4/g(R)^2\ge2c^2-C^2\omega(r/R)^2.
\]
必须在四个正体积小盒内一致成立，才能控制固定测试函数。对三维目标模型，目前尚未证明这个条件期望估计。

如从全偶壳层算子入手，需要保持初始平滑振幅，并证明比两点尺度衰减更强的净收缩；\(m(r)^2\lesssim g(r)\) 是额外实质输入，FKG本身给相反方向。下一自然批次检查固定尺度比例的窗口乘积与全序列量词，避免把从微观累计的微弱衰减误当作宏观窗口中的统一裕量。

## 完整目标保留

| 原题要求 | 当前状态 |
| --- | --- |
| 某 \(\Delta_\sigma\in(1/2,1)\) 与固定常数 \(c\) 的纯幂归一化 | 未证明 |
| \(\mathcal S'(\mathbb R^3)\) 中 \(a\downarrow0\) 全序列极限 | 未证明 |
| 全部实 Schwartz 混合矩收敛 | 未证明 |
| 极限非高斯 | 微观与求和机制有进展；宏观非消失幅度未证明 |
| OS 全部公理、特别是连续欧氏对称、正则性与聚类 | 完整构造未完成，本批未替代这些目标 |
| 分离点光滑 Schwinger 函数及完整 Möbius 协变 | 未证明 |

## 可复现检查

从本单元目录运行：

```bash
uv run python check/even_fusion.py
uv run python check/scale_transfer.py
uv run python check/contact_normalization.py
```

检查使用有理高温权重、精确自旋枚举和符号恒等式。有限检查服务于所附证明的代数与极端情形核验，不能证明未来临界尺度上的估计。运行摘要和输入范围见各脚本同目录 JSON；接续先读本状态和对应证明，不必重跑已闭合检查。
