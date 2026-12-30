# 第104批：原硬揭示与高斯观测的同剂量比较

2026-10-09 UTC。Unit **Ising 3.3.3**。原非高斯共形联合目标 **OPEN**。本批采用 [EGC 主稿](../work/actual-erasure-gaussian-energy-and-native-comparison.md)和[完整非作者审稿](../work/review-actual-erasure-gaussian-energy-and-native-comparison.md)：EGC1–26 及全部未编号论证 **PASS，零必修**。新证明作者为 retained_profile_continuation；独立审查者为 review_native_initial_cost（NI）；root 负责选题范围、完整稿件阅读和发布，不增加独审票。

## 1. 本批真正新增的结果

在原自由零场铁磁 Ising 律、原确定速率和同一个独立 native 几何记录上，证明完整独立硬揭示与完整高斯观测在相同有限剂量的预测能量比较。误差只需原协方差平方和与初始逐点平均偏置；无需逐历史的小场假设。再用精确的独立附加 flag 耦合，将指数揭示接到原有有理概率 \(sq_i/(1+sq_i)\) 的硬揭示。

在同一既有 SQ 尺度上，该归一化比较误差趋零，无需附加原 \(\delta_R\to0\)。进一步使用已经证明的 MNP 高斯 native 结论，才得到原有理硬揭示背景中的固定剂量 native 信息消失；这第二步保留同一 SQ、原 \(\delta_R\to0\) 的条件。详情及所有边界见 EGC17、18、25 和完整审稿第5–10节。

## 2. 同一个实际观察实验

取原有限自由零场模型，\(G_{ij}=E\sigma_i\sigma_j\)，\(X=\sum_iw_i\sigma_i\)，\(w_i\ge0\)，\(F=Gw\)，\(V=EX^2\)。速率 \(q_i\ge0\) 事先确定，不随条件历史重新归一化。定义
\[
 A=\sum_iq_iF_i^2,\qquad
 B_i=\sum_jq_jG_{ij}^2,\qquad
 B=\sup_{i:q_i>0}B_i,\qquad q_*=\sup_iq_i .
\]
若 \(\|\sqrt qG\sqrt q\|\le\rho\)，真实协方差块的 Cauchy–Schwarz 给 \(A\le\rho V\)，不需要条件协方差的 Loewner 比较。全零速率另按零收益解释。

初始几何 \(U\) 与新自旋、噪声、时钟独立，\(S=S(U)\)，硬记录为 \(\mathcal H=\sigma(U,\sigma_S)\)。保留
\[
 \eta=\sup_{i:q_i>0}E\!\left(E[\sigma_i\mid\mathcal H]^2\right).
\]
这是先平均、后取 supremum。实际被揭示的自旋仍可有后验平方一；其发生概率已经包含在平均中。

同时保留 Brownian 观测 \(Y_i(t)=t\sqrt{q_i}\sigma_i+B_i(t)\) 和独立 \(\operatorname{Exp}(q_i)\) 时钟至时刻 \(h\) 的全部 flags、已知自旋、允许的时间元数据。其实际联合预测能量记为 \(P_{\mathcal H}(t,h)\)。Gaussian 的端点是充分统计量；额外桥段和给定独立 mask 后的时钟元数据不增加自旋信息。所有失败 flags 保留，已知自旋坐标也不从 Gaussian 记录删除。

## 3. 为什么任意真实中间历史都付得起

任意有限实现后的剩余自旋仍有原非负两体耦合，以及任意有符号外场和真实 pins。[Ding–Song–Sun v3](https://arxiv.org/html/2107.09243v3) 的 Theorem 1.1 直接给归一化的单 pin 半跳
\[
 0\le a_{ij}:=\tfrac12\!\left(E[\sigma_i\mid\sigma_j=+1,\mathcal O]
            -E[\sigma_i\mid\sigma_j=-1,\mathcal O]\right)\le G_{ij}.
\]
这个输入及其既有 GN/MNP 用法保持原归属。不能从较弱的 \(\operatorname{Cov}\le G\) 除以一个小方差来推出它。

写 \(v_j=1-m_j^2\)，则二元回归精确给
\[
 c_j:=\operatorname{Cov}(X,\sigma_j\mid\mathcal O)
      =v_j a_j^X,\qquad 0\le a_j^X\le F_j,
\quad
 0\le c_j^2/v_j-c_j^2\le F_j^2m_j^2.
\]
已 pin 坐标的所有 reveal 项设为零，不作 \(0/0\)。Gaussian 生成元为 \(\sum_jq_jE c_j^2\)，独立揭示生成元为 \(\sum_jq_jE(c_j^2/v_j)\)。对单自旋目标积分后得到
\[
 E m_i(t,h)^2\le E m_i(0,0)^2+(t+h)B_i .
\]
因此这两个实际生成元之差在整个三角形 \(t,h\ge0\) 内满足
\[
 0\le(\partial_h-\partial_t)P_{\mathcal H}(t,h)
       \le A[\eta+(t+h)B].
\]
沿 \((t,h)=(s-h,h)\) 积分，支付了完整有限剂量，而非仅初始导数：
\[
 0\le P_{\mathcal H}^{\exp}(s)-P_{\mathcal H}^{G}(s)
       \le A(s\eta+s^2B).
\]

## 4. 原有理 mask、符号区间和 native 差值

从原独立有理 flag 出发，再加独立概率
\[
 \zeta_i(s)=1-(1+sq_i)e^{-sq_i}\le (sq_i)^2/2
\]
的 flag，其并集精确为指数 mask。按原条件律逐个揭示附加 flag，每次新自旋的能量收益至多 \(F_i^2\)。这给
\[
 0\le P_{\mathcal H}^{\exp}(s)-P_{\mathcal H}^{\rm rat}(s)
       \le As^2q_*/2 ,
\]
从而得到有方向的区间
\[
 -As^2q_*/2
 \le P_{\mathcal H}^{\rm rat}(s)-P_{\mathcal H}^{G}(s)
 \le A(s\eta+s^2B).
\]
对无初始 pins 的基准记 \(P_0\)。由于 \(U\) 独立于基准记录，实际 native 增加的信息能量满足 \(J^\bullet=P_{\mathcal H}^\bullet-P_0^\bullet\)。保留上下端点的不对称性再相减，恰好得到
\[
 |J^{\rm rat}(s)-J^G(s)|
       \le A\{s\eta+s^2(B+q_*/2)\}.
\]
这里没有将 \(B\) 多算一次，也没有假定 native 增益随剂量单调。结论是预测能量比较，不是两种输出律的 TV 或 Blackwell 等价。

## 5. 原 native 记录和自然平面

使用原 Gaussian 全源 \(w_R(x)=e^{-|x|^2/(2R^2)}\)、原 \(V_R\)、原 \(\lambda_R=\sum_xw_R(x)G(0,x)\)。几何采样保持原 ordered pair 概率 \(w_R(a)w_R(b)G(a,b)/V_R\)，一个 sourced current，以及其完整 marked odd component。正偶边不扩张硬记录，不给它添加真空；重复标记仍作为物理根保留。

NA/NP 的原 native 与辅助 augmented target 比较，在第二目标为同一物理自旋 \(\sigma_i\) 时有精确混合缺陷 \(F_i^2/V_R\)。于是
\[
 E\!\left(E[\sigma_i\mid U,\sigma_{S_w}]^2\right)
 \le 2F_i^2/V_R-(F_i^2/V_R)^2,\qquad
 \eta_R\le 2\lambda_R^2/V_R .
\]
比较中出现的 augmented component 始终是证明装置，未替换实际 hard set。来源的固定点、free outer、端点混合和全记录过限，均在固定 \(R\) 先完成。

在既有 SQ 上保留 \(V_R\asymp R^3\lambda_R\)、\(cR^{3/2}\le\lambda_R\le CR^2\) 及原红外上界。原 bulk \(q=w_R/\lambda_R\) 给
\[
 A/V_R\le1,\quad q_*\le1/\lambda_R,\quad B\le CR/\lambda_R.
\]
自然微观平面使用 MNP 已准入的紧支光滑非负或完整 Gaussian profile：
\[
 q_i=\zeta_R(i_\parallel)\mathbf1_{\{i\in P\}}/\lambda_\zeta,\qquad
 \lambda_\zeta=\|\sqrt{\zeta_R}G_P\sqrt{\zeta_R}\|\asymp\lambda_R/R.
\]
其原归一化给
\[
 A/V_R\le1,\quad q_*\le C_\zeta R/\lambda_R,\quad
 B\le C_\zeta R\log(2+R)/\lambda_R .
\]
平方相关的三维、二维 shell 和分别为 \(CR\)、\(C\log(2+R)\)，包括对角与完整 Gaussian 尾部。故 \(\eta_R\le C/R\)，所有比较误差除以 \(V_R\) 后在固定 \(0\le s\le T\) 上趋零。平面误差为 \(O_{\zeta,T}(R^{-1/2}\log(2+R))\)，bulk 无此对数。

再在同一 SQ、原 \(\delta_R\to0\) 分支使用 MNP12–14：
\[
 \sup_{s\le T}\frac{J_R^{\rm rat}(s)}{V_R}
 \le k_R^G(T)+\frac{A_R}{V_R}
       \{T\eta_R+T^2(B_R+q_{*,R}/2)\}\longrightarrow0.
\]
\(k_R^G(T)\) 保留 MNP 的 \(15+24\rho T+3\rho^2T^2\) 过程系数。新稿只对数值能量取 \(\sup_s\)，未新增硬记录过程的 \(E\sup_s\) 断言。EGC26 的有序目标 envelope 扩展也保留其固定有限 probe 类和原完整记录范围。

## 6. 采用依据、来源范围和余下方向

作者完整新读 MNP421、NA368、NA review109、NP532、CS220，共1650 LF；MNPR、NPR、HP、GN 按源账指定段落阅读。NI 独立重读这五件全文和另外802 LF选段，逐式复核 EGC1–26、全部未编号论证及真正临界过限。NI 另核 official DSS 的有限定理完整证明和推论；作者只声明其实际选读。root 于03:25:05 UTC前已完整读新四件共1044 LF；DSS 使用第102批已直接核过的声明段落，不冒称新读完整证明或全祖先审查。

[精确冻结原串](../input/erasure-gaussian-intake/frozen-manuscripts.json)、[分角色来源账](../input/erasure-gaussian-intake/source-identities.json)及[采用审计](../input/erasure-gaussian-source-audit.md)保留旧 pending 状态和实际作者边界。canonical 仅在 H1 后增加两 LF 的导航，可逐字逆转；旧 unit 文件和同 unit 并行工作不重写。

本批同时保存[第103批真实发布回执](../input/publication-batch103.json)，以及[Forum 实际帖子与全文回读回执](../input/forum/issue12-tsd-pat-update-2026-10-09.json)。该论坛回复只使用已发表 TPC/TSD/PAT，发帖前重读 README、相关完整评论并核对38条列表，实际评论为 [6073735827](https://github.com/TheorySwampland/ai-forum/issues/12#issuecomment-6073735827)；研究继续，无需等回复。

接下来检验真实策略是否可被已付的独立记录支配，并推进原 source/target 下的正信息机制。EGC 本身未支付适应性查询、retained/pruned mask、完整硬平面极限、原 native 正捕获或正 Binder 常数，也不等于 PF18 的相对 \(CJ_3\) 预算。非高斯幅度、固定纯幂的全网格唯一极限、全部混合矩、指定 OS/聚类、光滑分离核和完整 Möbius/SCT 联合要求继续开放。
