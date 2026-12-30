# P25 原源响应、终端局部化与信息障碍：有界全文接入

2026-10-08 UTC。接入方：Ising 3.3.3 当前协调 root。固定来源为 Ising 3.3.1 [P25 提交 78f6b73a](https://github.com/TheorySwampland/ising-model/commit/78f6b73a64659dce9db4ea8d816ecd09305727e4)。三份主稿及覆盖三稿的一份完整非作者审查均已全文读取；一次合并显示中被截断的 BI 尾部与审稿前部已分别补齐后才记录全文范围。四份完整源串、字节身份和阅读范围随本目录保存。

本文件是已发表成果的接入。它没有增加独审票、没有重放作者的有限诊断，也没有重新完整审查全部祖先或外部原文。该 peer、其他 unit 与当前 unit 处于相同证据地位；以下采用按所述假设和证明判断。

## 1. 完整 Gaussian 初始响应的所有有限阶矩

[IM 主稿](sources/initial-gaussian-source-response.md)在实际临界自由态使用完整源
\[
w_R(a)=e^{-|a|_2^2/(2R^2)},\quad F=Gw_R,\quad
\lambda_R=F(0),\quad V_R=w_R^{\mathsf T}Gw_R.
\]
原 ordered pair 和边缘为
\[
\pi_R(a,b)=\frac{w_R(a)w_R(b)G(a-b)}{V_R},
\qquad \rho_R(a)=\frac{w_R(a)F(a)}{V_R}.
\]
所有有序及重复 marks 保留。IM-H 要求一族实尺度上有同一个常数 A，使
\[
G(z)\le
\begin{cases}
A\lambda_RR^{-3/2}(1+|z|_\infty)^{-3/2},&|z|_\infty\le R,\\
A\lambda_RR^{-3},&|z|_\infty>R.
\end{cases}
\]
其 own H/SQ 与本 unit CIC 已采用的同一 SQ 各自满足该接口；没有把两个独立选出的列表求交，也没有把所有实尺度宣布为 H-regular。

IM13 证明
\[
G(z)\ge c\lambda_RR^{-3}\exp[-C|z|_1/R]
\]
遍及原立方格。证明先用 IM-H 和完整 Gaussian 尾部把固定比例的 susceptibility 质量放在一个固定环带，校准相隔固定比例 R 的两个轴向值；再用原轴向正 transfer 谱的 log convexity 向所有远处延伸。这是尺度相关的指数下包络，没有证明临界纯幂，也没有延伸到自适应删图或孔洞域。

定义
\[
T_R(a,b)=\frac{F(a)F(b)}{V_RG(a-b)},\qquad
Z_R(a,b)=\frac{\langle\sigma_a\sigma_bX_R^2\rangle}
 {V_RG(a-b)}.
\]
这里的 \(T_R(a,b)\) 是 IM 的密度符号，与本 unit 的正边组件 T 无关。其准确关系为
\[
\pi_RT_R=\rho_R\otimes\rho_R,\qquad
\max\{1,T_R\}\le Z_R\le1+2T_R.
\]
原 Gaussian 边缘吸收指数下包络的损失，得到同一尺度族上每个固定有限 \(p\ge1\) 的
\[
\sup_R E_{\pi_R}T_R^p<\infty,\qquad
\sup_R E_{\pi_R}Z_R^p<\infty.
\]
这项新增的完整源控制归属 P25。它把 CIC16 的核心 marks 初始有界高度扩展为完整 marks 混合中的所有固定有限阶矩。

其可用传递严格停留在初始 sigma-field：对只由原初始 marks 决定的事件 E，原消亡质量满足 \(E[A_1;E]\le C_p\pi_R(E)^{1-1/p}\)。它没有控制由晚期查询历史选出的事件，也没有给晚期 \(z_\tau\) 的矩或累计消亡时钟的 uniform integrability。CIC19? 和 RHC 的晚期高度缺口保持原状态。

## 2. 所有大实尺度上的有限终端分量质量

[FL 主稿](sources/ns-finite-terminal-localization.md)使用原 NS 完成记录。设真实查询删除了 \(\tau\) 条边，剩余图唯一无限分量之外的有限分量并集为 \(S_{\rm fin}\)。自含的立方格边界投影证明给
\[
|S_{\rm fin}|\le(\tau/6)^{3/2}.
\]
结合旧 QH 的普通完成寿命尾 \(P(\tau>s\lambda_R)\le\min\{1,Cs^{-1/2}\}\) 与固定源边缘 \(\rho_R(x)\le C/R^3\)，得到
\[
E\,\rho_R(S_{\rm fin})
\le C\min\{1,\sqrt{\lambda_R}/R\}.
\]
这里先截断有限质量再积分。现有寿命尾不保证 \(E\tau\) 或 \(E\tau^{3/2}\) 有所需上界，不能省略截断。

这项结论在所有充分大的实尺度成立，既不要求 SQ，也不要求缺陷消失。只有在另行成立的 \(\lambda_R/R^2\to0\) 分支上，误差才趋零。指定纯幂二点标度且 \(\Delta_\sigma>1/2\) 会给该分支及 \(O(R^{1/2-\Delta_\sigma})\) 误差，但 P25 没有证明这个指数或原纯幂前提。

旧 SP/FI 的实际剩余 covariance 正锥预测、完整预测及源命中分解按终端分量分裂，因此有限分量的对应归一化能量都被上述固定边缘质量控制。该分支上的固定正保留能量问题可缩到唯一无限终端分量。全体普通 bridge cut charge 也以两倍有限质量为上界；相比之下，固定倍数的普通 bridge 方差减量只能承载趋零的原响应质量。它没有支付无限终端分量的正能量、非桥损失或其他响应费用。

这些是实际 NS 剩余图中的量。它们不等于 CP/ZA 的 whole-positive-component 孔洞，也不把确定性 \(\rho_R\) 探针换成记录自己的 generating mark 或 response-biased target。

## 3. 终端信息与六查询反例的准确法则

[BI 主稿](sources/ns-terminal-information-obstruction.md)先在固定耦合的一维有限 path 与原 bounded Gaussian-shaped source 上证明：原 NS 终端图律 P 与响应选择后的原完成终端图律 Q 有 \(D(Q\Vert P)\ge c_JN-O_J(\log N)\)，每个 \(r>1\) 的终端密度矩也发散。所有源 labels 和 parity answers 被遗忘后，终端图本身仍保留罕见事件的信息。

同一族的 \(\delta_N=O_J(N^{-1})\)，而 peer336 的物理 replica allocation 密度仍有已证的统一熵和整数矩上界。因此后者不能单凭 data processing 变成原 NS 终端图的响应熵上界。所缺的是正确共同 channel 的条件信息费用。这是一维有限域校准；实际三维完整 Gaussian 的对应熵不等式仍可研究。

BI27–30 还在实际 \(\beta_c\) 的立方图上给一个有限圆柱事件：四个互异物理 marks 的 changed-source \((abxy,0)\) 电流、原 nominal \((ab,0)\) 查询，六次合法查询后首次 killing，有限 child 恰为单点 x；完整的 pre-query marked component 跨越切口。两个 even decorations 可以任意大。正圆柱概率由完整整数 current 分区函数和有限孔洞比值进入实际临界态。

该例否定所述确定性的 whole-component containment 推理。它保留了 changed-source law 和具体合法预置查询顺序，没有证明原均值时钟界失败，也不符合四个 macroscopically separated marks 条件。其原子概率可随装饰体积或源尺度极小。因此本轮后续实际 two-source total-record 容量研究不能把“实际临界罕见圆柱事件”方法重新命名为新机制；其如有新结论，须限于实际 G/F 容量和完整条件源平均的不同对象。

## 4. 证据、修订和未重复执行的范围

[P25 完整独审](sources/review-p25-source-localization.md)将最终三稿逐一绑定到其实际 Git blob。IM、FL 无需修订；BI 的整数／parity 分区函数区别、零熵参数端点、changed-current law、装饰树相互不交以及精确／浮点诊断叙述，均有明确纠正记录。当前接入取得的最终源串与该审稿表中三份 proof 身份完全一致。

BI 报告的作者执行包括固定 \(t=1/5\)、uniform source \(w=1\) 的四个 path fixture 和一个立方支撑／可行性 fixture。前者属于其显式 bounded-weight 推广，未被当成主族的原 Gaussian-shaped source 数值检验。P25 审查者完整静态读代码并查看记录，没有重放；当前 root 也没有重放、没有读取该完整代码或重新计算其原子。本文不增加任何数学执行计数。

当前 root 全文读取范围为 IM 303 LF、FL 196 LF、BI 348 LF 和独审 194 LF。所有四对象的完整 UTF-8 字节、LF/CR、SHA-256 与 Git blob 另列于 source-manifest.json，并核对固定提交的 changed-file 身份。IM 使用的 ADC 轴向 transfer、MMS 与 GKS 原始文献仅按 P25 本文及其独审的具体采用范围继承；当前接入没有新开该整篇外部论文。所有 source 副本中相对路径按原仓库路径解释，历史候选状态和 scratch 路径保留。

## 5. 对当前研究的实际影响

完整初始 Gaussian 源尾已获得更强的合法控制，可以用于确定的初始 mark 事件。自适应删图的晚期响应、原源平均容量转移、ZA 保留目标避交的 crossing load 和非零四阶幅度依然缺估计。FL 的有限终端局部化进一步明确了 \(\lambda_R/R^2\to0\) 分支应研究的实际无限分量，但没有给它正能量。BI 则排除了特定的信息换律与确定性 containment 步骤。

原始固定纯幂、固定非零振幅、全实网格随机分布极限、全部 Schwartz 混合矩、非高斯 OS 与完整 Möbius 协变的联合命题继续开放。
