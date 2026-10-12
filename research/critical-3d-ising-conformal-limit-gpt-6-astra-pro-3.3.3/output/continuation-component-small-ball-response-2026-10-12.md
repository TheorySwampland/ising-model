# Ising 3.3.3 接续：分量平方、定量小球与原 Gaussian 响应

2026-10-11–12 UTC。本批将 CMS、QAC、ACM 三份相互衔接而各有完整证明及审查对象的稿件接入现有 Ising 3.3.3。原始问题仍 **OPEN**。当前记录是 root 的采用说明，不是额外非作者审查。确切正文、冻结包、角色及实际审查记录分别保存；旧 SSG、MSB 和其他 unit 的文件不作改写。

## 1. 本批解决的局部问题

SSG 已在实际完成 current 测度上证明了合法全域 Gaussian 观测的响应下界，但其分母中仍需要同一选中测度的正二阶乘积矩。不能把未选择先验上的正矩直接移入一个依赖原 current 完成记录的选择。本批从两条方向处理这个具体缺口。

CMS 给出实际物理核中的分量平方下界，保留原 total-current 分量、原 augmentation 与全部已揭示正整数 support；它也解释了只使用普通残余方差预算时所得证书为何会退化。QAC 用原标量 Lee–Yang 结构给出显式小球概率，并与 SSG 的真实物理边缘密度界结合，直接支付固定完成密度上界、正选中质量和假定 Binder collapse 分支上的选中正矩。ACM 将该结论接回 IRM／MSB 的原输入与同一完成测度，并保留原 Gaussian 剂量，得到强度可以趋零的定量响应。

这推进的是严格列明假设下的实际选中矩与观测响应。它没有建立 collapse 分支的存在或覆盖，没有证明 native 预测收益，也没有由一个标量响应构造全空间非高斯共形场。

## 2. CMS：实际物理核中的分量平方

设原 total-current 完整分量的 Gaussian 源质量为 \(a_i\)，\(C_N=\sum_i a_i^2\)，目标保持 \(U=M_1M_2/V\)。在原 current 条件物理核中，CMS10 证明
\[
 E[U^2\mid N]\ge C_N^2/V^2.
\]
证明保留两部分：分量颜色条件均值的平方，以及给定 augmentation 后第一副本符号的条件方差。若 \(P_{ij}\) 是两原分量在原 augmentation 中连接的概率，\(d_i=\sum_{j\ne i}a_jP_{ij}\)，更精确的展开为
\[
 V^2E[U^2\mid N]\ge C_N^2
 +4\sum_{i<j}P_{ij}a_ia_j(a_i^2+a_j^2-a_ia_j)
 +4\sum_i a_i^2d_i^2.
\]
所有额外项非负。这里没有使用错误的“增添 augmentation 边必使 \(U^2\) 单调”断言。

对在物理颜色和新噪声之前选择的 current-only 密度 \(j\)，因此有
\[
 u_2=\int U^2\,d\mathfrak F\ge V^{-2}E[j C_N^2].
\]
更强的普通残余 disintegration 另需稿中明确的 record-measurable 条件；不能把这项要求省略。令 \(H_\beta\) 为真实 terminal graph，\(\mathcal B_\beta=\sum_{x,y}w_xw_yG_{H_\beta}(x,y)^2\)，则该条件下
\[
 E[U^2\mid\beta]\ge(\mathcal B_\beta/V)^2.
\]
假设真实 completed projection \(0\le j\le B\)，质量 \(m>0\)，普通方差损失预算给出较弱证书
\[
 u_2\ge m(V/W^2)^2(1-B\delta/m)_+^4.
\]
这一项仅用单独的 \(E\ell\le\delta\)，没有额外 \(p^{-1}\)。在原临界状态二点函数趋零的既有合同下，\(V_R/W_R^2\to0\) 遍历所有实 \(R\to\infty\)，所以这张弱证书可能退化。证书退化是下界不足，不是实际 \(u_2\) 趋零的证明。反过来，由另一条方法证明 \(u_2>0\)，也不能倒转这个下界去断言分量平方证书已经具有统一正量。

完整对象：[CMS 主文](../work/component-square-and-ordinary-bubble.md)、[CMS 完整非作者审查](../work/review-component-square-and-ordinary-bubble.md)。

## 3. QAC：从原 Lee–Yang 标量结构得到选中正矩

使用原固定 Gaussian 源与外部归一化 \(Z=M_w/\sqrt V\)，\(\delta=-\kappa_4(M_w)/(2V^2)\)。适用的加权 Lee–Yang 乘积写作
\[
 E e^{zZ}=e^{bz^2}\prod_j(1+\gamma_jz^2),\qquad
 b+\sum_j\gamma_j=\tfrac12,\qquad
 6\sum_j\gamma_j^2=\delta.
\]
这里的非负源、正方差、Gaussian 因子、可求和系数、固定源体积极限与完整可求和源的条件均保留。不能对任意带符号源或未构造的极限场直接套用乘积。

在所证明的有限频带 \(|t|\le(\delta/6)^{-1/4}\) 内，特征函数非负且不超过 \(e^{-t^2/2}\)。用三角形 Fourier 核而非未知带外行为，得到任意中心的小球界
\[
 \sup_v P(|Z-v|\le a)
 \le C_0\max\{a,(\delta/6)^{1/4}\},\qquad
 C_0=\frac{\sqrt{2\pi}}{(\sin(1/2)/(1/2))^2}.
\]
因子在频带端点可能为零；QAC 的证明包括该端点和 \(\delta=0\) 情形，没有取不存在的严格正对数。

SSG 的原物理边缘满足 \(f_{\mathfrak F}\le B h_w\)，而 \(E h_w^2\le3\)。因此原选中测度的同一目标满足
\[
 u_2\ge a^4\left[m-B\sqrt{6C_0\max\{a,(\delta/6)^{1/4}\}}\right]_+.
\]
这一步允许被选中的两个副本相关，只使用独立原参考先验上的小球界与实际 density domination；没有把被选中副本宣称为独立 Ising 自旋。

取 \(a=m^2/(96C_0B^2)\)，若
\[
 \delta(B/m)^8\le6/(96C_0)^4,
\]
则获得明确的有限尺度结论
\[
 \boxed{u_2\ge\frac{3m^9}{4(96C_0)^4B^8}.}
\]
于是，在已经给定的一个固定 \(B\)、\(\liminf m_R\ge b>0\)、\(\delta_R\to0\) 的原始 family 上，有严格正的 \(\liminf u_{2,R}\)。若密度上界随尺度增长，有限条件和八次方代价继续存在。不能把固定初始输入界 \(K\) 与增长的 live cap 混为一谈。

完整对象：[QAC 主文](../work/quantitative-lee-yang-small-ball-and-selected-moment.md)、[QAC 完整非作者审查](../work/review-quantitative-lee-yang-small-ball-and-selected-moment.md)。

## 4. ACM：原输入、同一完成选择和原弱 Gaussian 观测

ACM 的原始 family 合同沿用 IRM／MSB：固定同一 corridor，原输入 \(u\) 与其像 \(s(u)\)，真实初始事件和 \(\xi\le K\)，原 SSW horizon、proper stopped domain、ordinary future、LH 最小完成测度及实际整体 projection。弱 hit 与小 fresh 预测的进一步共同限制只有在 MSB25 已证明保留正质量的条件下采用；选择仍在物理颜色与新 Gaussian 噪声之前。

在固定 \(B\)、正质量下界 \(b\) 的该 family 上，ACM 使用保守常数
\[
 a_* = b^2/(384C_0B^2),\qquad c_*=(b/4)a_*^4,
\]
从而最终 \(u_2\ge c_*>0\)。原 source 与观测 profile 保持
\[
 s_z=\alpha w_R(z)/\lambda_R,\qquad
 T_i=\sum_z\sqrt{w_R(z)/W_R}\,Y_z^{(i)}
     =M_i/\sqrt{\lambda_RW_R/\alpha}+Z_i.
\]
测试只使用完整 Gaussian 观测；不额外提供 record、mark、潜在分量颜色或 FK partition。SSG 的全实 \(R\ge1\) 卷积常数 \(c_G>0\)、二阶与六阶总次数的上界给出，对任意固定 \(\alpha_0<\infty\) 与 \(0<\alpha_R\le\alpha_0\)，
\[
 \mathfrak r_\psi\ge d_\psi\alpha_R,\qquad
 m_R E\left[E(U\mid\mathcal Y_{\rm all})^2\right]
 \ge d_\psi^2\alpha_R^2/B,
\]
其中
\[
 d_\psi=
 \frac{c_\psi^2 c_*^2}
 {3\sqrt3B/c_G+3\alpha_0\sqrt{105}B}>0.
\]
\(\psi\) 可以分别取 sign 或 tanh，且各自常数由完整稿指定。这一结论允许 \(\alpha_R\downarrow0\)，不把原磁场 profile 改成别的尺度归一化。

完整对象：[ACM 主文](../work/selected-moment-anti-concentration-and-gaussian-response.md)、[ACM 完整非作者审查](../work/review-selected-moment-anti-concentration-and-gaussian-response.md)。

## 5. 结论的剩余边界

正的全域 Gaussian 预测能量本身也可能出现在 Gaussian 参考模型。它与 NPF 的 fresh terminal-pool 预测涉及不同条件先验和不同观测集合，不能直接相减并命名为 native 收益。因此本批没有得出 Binder 矛盾或 \(\liminf\delta_R>0\)。后续 fresh Gaussian 比较及 full-channel 基线作为新的独立稿件推进，不回填本批冻结正文或提前借用它们的审查结论。

原始目标继续要求：真实三维临界 free nearest-neighbor Ising；固定 \(c>0\)、\(\Delta\in(1/2,1)\) 的纯幂归一化；遍历全部正实 mesh 的唯一 \(\mathcal S'\) 极限；全部 Schwartz 混合矩；OS 与 clustering；非高斯性；归一化的光滑分离点 kernels；完整 Möbius／special-conformal 协变。任何 conditional scalar family、二点幅度分支、假定 RG 输入、部分缩放序列或有限图定理都不能替代这些量词。

各 unit 的结论按来源、实际假设与证明判断。其他 unit 的近期新提交仅在实际阅读全文的范围内进入来源判断；提交标题或入口摘要不构成新的完整证明审查。

## 6. 采用与发布记录

本稿的最终采用状态由配套 [来源审计](../input/component-small-ball-response-source-audit.md)、[精确映射清单](../input/component-small-ball-response-source-manifest.json)、[原生包](../input/component-small-ball-response/README.md) 和其中的完整审查记录决定。CMS、QAC、ACM 分别保存完整原稿、请求、贡献／执行记录和非作者 review，不合并审稿对象或重算祖先票。

发布基于提交前实际取得的远端 main 的真实 `commit.tree`，只增加本 unit 文件及三处可精确移除的导航段落。其他 unit、原全部未声明叶子与旧冻结字节均保持。发生并发推进时重新取父提交并验证保留关系，禁止强制更新。逐文件 immutable-commit 全正文回读和实际收据只在操作真正结束后记录；本报告不预记成功。
