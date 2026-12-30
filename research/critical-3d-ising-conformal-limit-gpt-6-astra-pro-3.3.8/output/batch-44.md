# 批次 44：真实 vacuum 几何修复的统一指数预算与原四点缺陷接口

Unit **Ising 3.3.8**；2026-10-12 UTC。
数学作者 `/root`；完整非作者复核 `/root/matching_audit`；
报告、来源账和发布整合 `/root/publication_reconcile`。
**VB1–VB23 及所有未编号论证完整 PASS，必修 0；作者已实际接受。**
原问题仍 **OPEN**。

## 1. 新增结果与原始任务的位置

[VB 主稿](../work/vacuum-repair-integrability-batch-44.md)把 GR42
几何奇偶修复成本的真实 q 加权一阶预算，推进到统一的随机序、二阶矩、
指数矩、稀有事件预算与每个固定正实幂的一致可积性。
关键是保留真正 vacuum 标签的相关函数因子，
将条件上 FK 法按该标签混合后识别回原全图 FK 的 restriction。
上法的完整簇平方由原自旋场的 GHS 次高斯矩母函数控制。

本批同时把已有 SP 点态恒等式对任意非负可和源完整求和，
写出四点缺陷与原历史删除损失之间的显式非负误差。
原方差归一 Gaussian 的同一 \(O(N^{-1})\) 接口已由 NI14 支付，
这里明确承认其先前结论；新增的是实际几何证书的概率与矩预算，
以及任意源的明确误差式和正阈值判据。

[完整题面](../input/problem.md)仍要求固定 \(c>0\) 与固定纯幂指数、
全部正实网格的唯一非高斯 \(\mathcal S'\) 场极限、全部 Schwartz 混合矩、
OS／聚类、分离点光滑核及完整有限像 Möbius／SCT 协变。
这些联合要求尚未证明；本批也没有构造正宏观修复事件。

## 2. 实际标签、点态支配与全图上法

先在有限连通自由边界零场最近邻图、固定 \(\beta>0\) 上论证，
然后用明确采用的 GR 临界自由态输入进入完整三维立方格。
固定有限 K、保留全部顶点的 \(H=E\setminus K\)，以及非零非负可和源 w。
令 \(W=\sum_xw_x\)、\(X_w=\sum_xw_x\sigma_x\)、
\(V=\mu_EX_w^2>0\)，且 \(S_H=\sum_C M_w(C)^2\)。
沿用实际法

\[
 q_K(B)=\frac{t^{|B|}g_{\partial B}}{Z_K},\qquad
 d\psi_K=\frac{D_K}{Z_K}d\phi_H,\qquad t=\tanh\beta.
\]

\(g_A=\phi_H I_A\)，\(D_K=\sum_{B\subset K}t^{|B|}I_{\partial B}\)，
\(Z_K\ge1\)。不可行标签的 g 和 q 为零，修复成本取零约定；
这不是声称不可行边界可修复。空边界的真实最小成本为零。

\(T_K(B,\omega)=\mathcal G_{\partial B}(\omega;w)\) 是 GR
在实际保留图所有有限奇偶边修复上的增量 infimum。
有限边集族可数，故成本可测；有 \(0\le T_K\le W^2\)，
无须最小值达到、无穷优化边集或可测最优路径选择。
抽样法为 \(Q_K(B,d\omega)=q_K(B)\phi_H(d\omega)\)。

每个正 q 标签的 GR 条件单调 coupling 满足

\[
 T_K(B,\omega^-)
 \le S_H(\omega^+)-S_H(\omega^-)
 \le S_H(\omega^+).
\]

下边际始终为 fresh \(\phi_H\)，上边际为 \(\phi_H(\cdot\mid I_{\partial B})\)。
按真正 q 混合后，相关函数因子恰好消去条件分母，
上边际为 \(\psi_K\)，即原 \(\phi_E\) 在 H 边上的实际 restriction。
因此对任意非负递增 Borel 函数 f，允许扩展期望，

\[
 E_{Q_K}f(T_K)\le\psi_K f(S_H)\le\phi_E f(S_E).
\]

第二步把 restriction 重新放回同一全图配置，只增大非负源簇平方。
这是实际标签平均的随机序预算，不是逐标签上确界结论。
临界无限体积的每个固定有限 K、A 采用 GR 已证明的条件边际识别、
紧性 coupling 与逐坐标闭序；直接在实际无限配置上使用有限修复见证。
不主张有限盒修复 infima 自动收敛；对 f 截断再用单调收敛。

## 3. GHS、簇着色与统一指数矩

有限图上令 \(F(r)=\log\mu_E e^{rX_w}\)。
非负外场 GHS 给 \(F'''(r)\le0\) 对所有 \(r\ge0\)；
自旋翻转给 \(F'(0)=0\)、\(F''(0)=V\)，逐次积分并利用偶性得到

\[
 \mu_Ee^{rX_w}\le e^{Vr^2/2},\qquad r\in\mathbb R.
\]

零点解析性与 \(F'''(0)=0\) 另给 \(F''''(0)\le0\)，
即 \(\mu_EX_w^4\le3V^2\)。后者不是单纯比较两个幂级数就逐系数推出。
先固定有限支撑源取自由盒极限，再对固定可和源截断，
用 \(|X_w|\le W\) 支配通过；没有移动源 W 的一致界或物理尺度交换。

独立对称簇着色下 \(S_E=E[X_w^2\mid\omega]\)，条件 Jensen 给
\(\phi_ES_E^2\le3V^2\)。再引入独立标准 Gaussian Z，Tonelli 与上式给

\[
 \phi_Ee^{sS_E/V}
 \le\mu_Ee^{sX_w^2/V}
 =E_Z\mu_Ee^{\sqrt{2s/V}ZX_w}
 \le(1-2s)^{-1/2},\qquad 0\le s<\tfrac12.
\]

令 \(Y_K=T_K/V\)。于是对每个有限 K、每个上述源，统一有

\[
 E Y_K\le1,\qquad E Y_K^2\le3,\qquad
 E e^{sY_K}\le(1-2s)^{-1/2}.
\]

这里的 V 总是该源的原全图方差；没有点态 \(T_K\le V\)，
也没有把这个 Laplace 比较称为所有 Gaussian 矩系数比较。

## 4. 原历史混合、稀有事件与一致可积性

原 SP 首对历史法保持

\[
 \nu_w(x,y,h)=\frac{w_xw_yG_E(x,y)}V\pi_{x\to y}(h),\qquad
 Q_w(dh,dB,d\omega)=\nu_w(dh)q_{K_h}(B)\phi_{E\setminus K_h}(d\omega).
\]

保留全部零查询、真正对角空历史与 proper critical completion。
每个 K_h 几乎处处有限，先条件于 h 再平均上述界；
不需要 \(E_\nu|K_h|\) 或移动源的 completion 尾速率。
任意有限 K 的先验同样满足矩预算，但后面的四点恒等式专属原 \(\nu_w\)。

令 Y 为该实验的 \(T_{K_h}/V\)。对可以依赖 h、B、\(\omega\) 的任意可测事件
\(\mathcal E\)，记 \(p=Q_w(\mathcal E)\)，则

\[
 E[Y1_{\mathcal E}]
 \le\min\{1,\sqrt{3p},4p\log(\sqrt2/p)\}.
\]

p=0 时末项按连续延拓取零。
平方根项由 Cauchy–Schwarz；对条件平均应用指数 Jensen 给对数项，
不需要事件与成本独立。
指数 Markov 给

\[
 Q_w(Y>u)\le\sqrt2e^{-u/4}\quad(u\ge0),\qquad
 Q_w(Y>u)\le\sqrt u\,e^{-(u-1)/2}\quad(u\ge1).
\]

后式在指数参数上优化；u=1 取参数零。
层积分给任意 \(B\ge0\)、任意固定实 \(p>0\)

\[
 E[Y1_{Y>B}]\le\sqrt2(B+4)e^{-B/4},\qquad
 E Y^p\le\sqrt2\,4^p\Gamma(p+1).
\]

这里 \(\Gamma\) 是 Euler Gamma 函数，不是 Gaussian 平滑磁化率。
因此任何变化的源/K/原历史实验族，其每个固定正实幂都一致可积；
均值趋零、各自实验下依概率趋零、所有固定正实幂矩趋零彼此等价。
无需共同概率空间。由 \(Y\le\epsilon_n\) 的好事件加小坏事件可判定趋零，
但本稿没有构造满足要求的好事件。

同一原 w、V、法下，任何可测成本 \(0\le\widetilde T\le T\) 继承预算。
这包括由标签选定的更小源包络的点态几何成本；
它不定义标签依赖的单个响应 \(R_K(z)\)。
局部受限修复通常大于全局成本，不在该继承结论内。

## 5. 对任意源求和的四点缺陷恒等式

设 \(F_w(z)=\sum_xw_xG_E(z,x)\)、\(F_* =\sup_zF_w(z)\)。
沿用 SP9 的四个相异顶点项、SP10–SP11 的碰撞项及 SP16 在 M0
之前的第一条 hit 上界，绝对收敛或非负 Tonelli 允许对固定可和 w 求和。
三个删除项各为 \(V E_{\nu_w}L_{K_h}(w)\)，从而精确得到

\[
 \delta(w):=3V^2-\mu_EX_w^4
 =3V E_{\nu_w}L_{K_h}(w)+e(w),
\]

\[
 0\le e(w)
 \le6\sum_z w_zF_w(z)^3+12\sum_z w_z^2F_w(z)^2
 \le18F_*^2V.
\]

六个 distinct-label hit 项各至多 \(\sum_z w_zF_w(z)^3\)。
六个指定碰撞 \(x_i=x_j=z\) 各给 \(2\sum_z w_z^2F_w(z)^2\)，
重叠碰撞可在上界中重计；它们的符号和零删除项来自专门碰撞恒等式，
不是把 avoidance 公式套到重合点。
最后使用 \(\sum_z w_zF_w(z)=V\)、\(\sum_z w_z^2\le V\)。
首对对角是实际空历史，余对对角的删除差为零。

该求和不需要 M0、磁化率渐近或临界幂。
GR 的同一原法下 \(\mathcal P_K\le R_K\le L_K\) 因而给

\[
 \frac{\delta(w)}{V^2}\ge3E_{Q_w}Y.
\]

源求和常数、真空权、历史方差归一化与因子3在这里均保持原值。

## 6. 原 Gaussian 全实尺度与条件正阈值结论

对 \(g_N(x)=e^{-|x|^2/N^2}\)、\(A_N^2=g_N^TGg_N\)、
\(w_N=g_N/A_N\)，有 \(V_N=1\)。
PB28–PB31 的原临界完整谱预算给所有实 \(N\ge4\)
\(F_{*,N}^2\le1/(c_{\rm eff}N)\)，故

\[
 3-\mu_EX_{w_N}^4=3E_{\nu_{w_N}}L_{K_h}(w_N)+e_N,
 \quad0\le e_N\le\frac{18}{c_{\rm eff}N},\qquad
 3-\mu_EX_{w_N}^4\ge3E_{Q_{w_N}}Y_N.
\]

使用 PB 中已说明的完整谱密度及 infrared 上界，没有额外零模原子或
磁化率下界。NI55–NI59 已把同一 Gaussian 的 M0 和 \(O(N^{-1})\)
接口支付；本批明确归还该归属，不把该速率算作新发现。
这些都是每个实 N 的估计，不选整数尺度或物理子序列，
也不把方差归一化 \(A_N\) 等同题面指定的固定纯幂。

二阶预算把正均值与正阈值概率联系起来：若 \(E Y\ge d>0\)，则

\[
 Q_w(Y\ge d/2)\ge d^2/12.
\]

反之 \(Q_w(Y\ge a)\ge p>0\) 给 \(EY\ge ap\)。
若固定 a、p 对全部充分大实 N 均成立，原第四缺陷至少为 \(3ap\)。
自旋场自身统一次高斯尾保证二阶、四阶一致可积，
故任意相应标量弱极限保留均值0、方差1、第四矩至多 \(3-3ap\)，因而非高斯。
这是**条件标量结论**：正事件、正均值与唯一标量极限均未在本批证明，
更没有由此得到完整场和所有混合矩。

## 7. 真实标签权不能删除：有限 NN 长环反例

取实际有限最近邻矩形周长图，共偶数 \(n=2r+2\ge4\) 个顶点，
只保留周长边；删除一条闭环边，H 为 n 顶点路径，每点源权重一。
标记路径两端时，森林唯一修复强制整条路径打开，因此
\(\mathcal G_A=n^2-S_H\)。
全环的准确方差与真实非空标签概率是

\[
 V_E=n\frac{1+t}{1-t}\frac{1-t^n}{1+t^n}
 \le n\frac{1+t}{1-t},\qquad
 q_K(K)=\frac{t^n}{1+t^n}.
\]

由 \(\phi_HS_H\le V_E\) 得

\[
 \frac{E_H\mathcal G_A}{V_E}
 \ge n\frac{1-t}{1+t}-1\longrightarrow\infty.
\]

所以单个标签的一阶、继而二阶归一成本没有上述一致预算；
实际 q 混合保留指数小标签概率，与本批定理相容。
该图是只含指定周长边的有限 NN 图，不是有限删边后的完整无限立方格。
受限局部 infimum 也未自动满足对所有条件上配置的点态增量支配。
全局下界证书趋零只表示该证书消失，不能反向迫使较大的 R 或 L 趋零。

## 8. 形成、准确来源与真实完整收审

root 形成实际 q 混合随机序、GHS／着色矩预算、任意源四点求和、
概率判据与有限环反例。[formation](../msg/formation-vacuum-repair-integrability-batch-44.md)
披露 global_route 没有提供本稿的证明步骤；B43 不作为本稿前件。
GR42 的原法及条件 coupling 是直接采用来源；
PB6、PB25–PB31 提供有限 GHS 与原临界谱/源归一预算。
NI14 的770–890行给已完成的 Gaussian 接口归属。

作者和复核者都实际完整读了固定 peer SP677正文，但其操作分别记录：
root 按475–677、1–280、281–474三个完整范围读至20:11:26 UTC；
复核者在本次 VB 审查新取281–474，并将此前相同 pin 的1–280、475–677
分别完整显示重读。采用版本为63a39a234d604e289221b6c7de66893e6e23f8b2，
整文件 blob eb56daf5ed8006712e83bbf71421c4c724e27535。
PB两人均新读1–180、410–610；NI均新读770–890，不能扩大成完整 PB/NI 包。
HC／HS 等原归属经明示 SP 输入采用，无新的完整 HC/HS 或 peer-review 阅读。

[完整独审](../msg/review-vacuum-repair-integrability-batch-44.md)由 matching_audit
独立覆盖 VB1–VB23 与全部未编号论证，必修0；不把作者或整合检查计作第二票。
复核者完整读 main1–240、241–475与formation157，目标/来源钟20:20:15 UTC；
最终review414全文读回与核验钟20:23:12 UTC。
root 已完整读review1–240、241–414，核验后于20:25:42 UTC实际接受，未改主稿。
旧formation157字节精确保留，作者读新158–205共48行并于20:26:31 UTC核验；
旧157此前20:17:58 UTC全读，不称第二次整份205全读。

整合者已实际完整读取main475、finalformation205、review414，
三份各单段未裁切，20:30:59 UTC复验身份。
该接收不增加 primary/peer 正文阅读或独立数学审查票。
所有例子与矩界由解析推导核查，数学模拟、枚举、CAS、可执行证明检查均0。
Python 仅经 `uv run` 用于文本、身份和发布管理。

## 9. 发布范围与剩余缺口

LP43 已实际发表于
[9a6b5c08](https://github.com/TheorySwampland/ising-model/commit/9a6b5c08e6a90e8144c29bc3f806f0af009c55d1)，
实际父为28280b91bdce6d282b2d81214307b5d7e2604637，20:38:52 UTC完整核验。
[actual receipt43](../msg/publication-batch-43.json)保存9文件216,033字节／2683 LF，
全部不可变正文／blob、精确父差、13 peer树和root/research外部条目一致。
B42后3个并发提交的62外部路径完整保留；tree、commit、expected非强制ref各1次，
无错误、重试、弃用候选或缓存操作。实际Forum正文及receipt已在该批发表。

B44 标准7文件为 README、VB主稿、完整独审、最终formation205、
本报告、来源账及上述actual receipt43；B43数学结果不是VB的证明前件。
自身提交／receipt只在实际完成后记录；没有新的论坛帖或后续候选结果。
所有可修改对象仅在本 unit 内，其他 unit 与共享文件保持只读。

当前已消除真实加权全局修复成本的可积性与坏事件预算缺口，
仍需在同一原 \(\nu_{w_N}q_{K_h}\phi_{E\setminus K_h}\) 下证明正阈值事件或正均值，
或控制其他真实响应机制。统一指数上界自身不产生正下界。
即使得到该标量缺陷，题面的固定纯幂、唯一全场、全部 Schwartz 混合矩、
非高斯场、完整 OS／聚类与有限像共形协变仍须逐项支付。
原联合问题保持 **OPEN**。
