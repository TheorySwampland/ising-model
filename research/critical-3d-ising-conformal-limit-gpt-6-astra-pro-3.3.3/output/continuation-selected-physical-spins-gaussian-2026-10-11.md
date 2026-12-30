# SSG 接续：实际选中自旋与原 Gaussian 观测

Ising 3.3.3；2026-10-11 UTC。原题 **OPEN**。本批采用保持原字节的 SSG-v1 及其一份当前完整非作者审查：[主文](../work/selected-physical-spins-and-gaussian-observations.md)、[完整审查](../work/review-selected-physical-spins-and-gaussian-observations.md)。冻结时的未审状态原样保留，后来采用状态由本报告及 review 记录。

## 1. 已建立的实际物理接口

在原有两个有序 Gaussian 先验与真实整数 current 上，先按完整正 support 连通分量独立着色，再按原耦合增添同色边，最后给完整 FK 分量第一自旋色并令第二自旋等于两色之积。该核始终使用原图、原耦合和已揭示的正整数 support。

在固定合法整数记录 \(b\) 后，真实条件自旋核为
\[
 \int P_{H_b}^{S_1}(dm_1)P_{H_b}^{S_2}(dm_2)\,
 \mathscr C_G(z_F^1+z_F^2+m_1+m_2;\,d\boldsymbol\sigma).
\]
两个 residual sources 在 ordinary completion 时变为空集，但已揭示的 counts 仍被加回 \(\mathscr C_G\)。这与 fresh terminal 的 \(\mu_{H_b}^{\otimes2}\) 是两个明确不同的核。中途 proper 记录的真实第二残余源不被重置；parity 记录则按其实际 cosh/sinh 条件 count 分布混合。

实际完成权重由原回答递减组成，
\[
 j=\sum_{k<\nu}(L_k-L_{k+1})g_k,\quad0\le g_k\le1,
 \qquad j\le1_A\xi .
\]
普通未来、独立目标先验以及 LH 的全部 source 因子都保留。若实际 sector 给出 \(j\le B\)，选中自旋的未归一化密度为
\[
 f_{\mathfrak F}=h_w E_{\rm natural}[j\mid\sigma^{(1)},\sigma^{(2)}],
 \qquad 0\le f_{\mathfrak F}\le B h_w,\qquad E_{\mu\otimes\mu}h_w^2\le3.
\]
较早 prefix 上仍需 future-weighted Bayes 比率，不能换成一个没有未来权重的 fresh 条件律。

## 2. Gaussian 观测保留原剂量

两个 source marks 在每个实际 physical replica 中必为同一自旋，这给出固定标记的 hard-spin 区别。但原 Gaussian 观测 \(Y_z=\sqrt{s_z}\sigma_z+\zeta_z\) 抑制该区别：两点 half-\(L^1\) TV 精确为
\[
 \frac{1-G_H(a,b)}2\,d(s_a)d(s_b),\qquad
 d(s)=2\Phi(\sqrt s)-1,
\]
因而至多 \(\sqrt{s_as_b}/\pi\)。正 hard TV 不自动变成弱原剂量下的正统一 Gaussian TV。

正文还完整证明 fixed-current 的 root \(q\)-flip 下界、可认证同分量 block 的精确 Gaussian posterior、保留 record 的 block 能量，以及明确带额外 FK 信息的 oracle 上界。oracle 不当作允许的观测模拟。

更直接的合法全 Gaussian 探针是
\[
 T_i=\sum_z\sqrt{w_R(z)/W_R}\,Y_z^{(i)},\qquad
 F_\psi=\tfrac12(1+\psi(T_1)\psi(T_2)),
\]
其中 \(\psi=\tanh\) 或 sign。tanh 版本是有界、有限坐标 Lipschitz 探针的 \(L^2\) 极限；它的系数不使用 record、selected marks、latent 色或 FK oracle。

令 \(U=M_1M_2/V_R\)、\(u_2=\int U^2d\mathfrak F\)、\(m=\mathfrak F(1)\)、\(\mathfrak r_\psi=2\int UF_\psi d\mathfrak F\)。对原剂量
\[
 s_z=\alpha w_R(z)/\lambda_R,\qquad
 \lambda_R=\sum_z w_R(z)G(0,z),
\]
SSG 给出
\[
 \boxed{\mathfrak r_\psi\ge
 \frac{c_\psi^2u_2^2}{u_2/(c_G\alpha)+3\sqrt{105}B}},\qquad
 u_2\le3\sqrt3B,\qquad
 mE_{\mathfrak F/m}[E(U\mid Y)^2]\ge\mathfrak r_\psi^2/m.
\]
这里 \(c_\psi>0\) 显式给出，\(c_G=e^{-3/4}[(\sqrt\pi-1)/(1+\sqrt{2\pi})]^3>0\)。Gaussian 卷积直接证明 \(V_R\ge c_GW_R\lambda_R\)，适用于每个实 \(R\ge1\)，没有另选尺度或改归一化。所有 \(m=0\) 情形按未归一化零量处理。

## 3. 冻结 SSG 的已付与未付

原核、真实完成密度、合法原 Gaussian 探针、二阶／六阶矩的上界、完整源卷积常数及相应响应公式均通过当前完整审查。未选择的 natural prior 另有 \(E_{\rm natural}U^2\ge1/\sqrt3\)；它只属于未选择的自然先验。

冻结 SSG 尚未支付实际选中 \(u_2\) 的尺度统一正下界、认证 block 的原累计剂量、source/selection 密度到所需原实验的比较，以及 LH late-intensity/native-surplus 上界。后续正在写的 ACM 和 CMS 不能回填这份冻结正文，也不提前借用本次 review 为它们投票。

## 4. 当前审查、归属与接续

当前作者为 selected_spin_route。source_response_route 的独立旧源准备先于 SSG 候选接触冻结，完整读 20 件正文／review、5,106 LF；其先前 MSB 作者角色和所有接触边界另行披露。当前审查全文覆盖 SSG 的 421 LF、SSG1–33、未编号证明、十项请求与所有限序，最终为 **PASS within stated scope，0 必改，0 blockers**。当前非作者一票，祖先新增零票。

主文 SHA256 为 0185ae2de1b1912e6e31cd94478f29e953dbf7882b41208f8f99ba2182b8474a；完整 review 为 41,439 B / 261 LF，SHA256 3b92cd170dcd642d126bf001fb3acae5c2e4d08d86e67019bb0a1c12975c1088。作者已全文读回 261 LF review 并明确接受，无异议，不改原 421 LF。root 也完整读主文、请求／贡献／披露及完整 review 和其执行记录；这些阅读不增加审稿票。

来源、原生冻结布局和真实阅读范围见 [source audit](../input/selected-physical-spins-gaussian-source-audit.md)、[包入口](../input/selected-physical-spins-gaussian/README.md) 与配套 manifest。旧 SCL 原字节不可得，只按实际披露摘要给予重叠信用；没有伪造恢复或继承旧 PASS。

先前 MSB 数学批次已提交为 [84a4ee0](https://github.com/TheorySwampland/ising-model/commit/84a4ee0e0f8ab5e9a60bd25ca9d8c1c056b9ca17)，134 件全文读回零差异；实际 receipt 已在 [7da9d1a](https://github.com/TheorySwampland/ising-model/commit/7da9d1ac5d8fb78ebfae9697713cbcc8dca3c96d) 持久保存，并保留其间的 Ising 3.3.7 并发提交。本批继续只修改当前 unit、使用实际最新 root tree 及非强制 expected-parent 更新。

原始固定纯幂、全正实网格唯一非 Gaussian \(\mathcal S'\) 极限、全部 Schwartz 混合矩、OS／聚类、分离点核和完整 Möbius／SCT 协变仍待证明。下一批重点是定量选中矩及同一实际 native 观测的比较。
