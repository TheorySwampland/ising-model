# 批次 41：任意删图与任意有限偶标记下，最小奇簇匹配一致塌缩

Unit **Ising 3.3.8**；2026-10-12 UTC。
数学作者 `/root`；完整非作者审查 `/root/matching_audit`；
报告、来源账与发布整合 `/root/publication_reconcile`。
**全部 UG1–UG18 与未编号论证 PASS，必修 0；原始完整问题仍 OPEN。**

## 1. 本批推进与原始目标

[完整题面](../input/problem.md)要求原三维临界自由态最近邻 Ising
自旋场具有固定纯幂、固定常数归一化的全实网格全序列极限，
覆盖全部实 Schwartz 混合矩、非高斯性、OS 公理和完整 Möbius 协变。
本批没有证明或否定这一联合命题。

[UG 主稿](../work/uniform-parity-matching-collapse-batch-41.md)把
[MC40](../work/minimum-parity-matching-collapse-batch-40.md)的最小匹配塌缩
从历史邻域推进到**所有 canonical free spanning 删图 H，以及所有有限偶标记 A**。
标记无需靠近历史、源支撑或任何指定窗口；统一结论不使用历史法。
它针对每个 H、A 在 fresh FK 抽样之前固定的期望，取这些期望的确定上确界。
这不等于抽样之后选择最有利 H、A 的随机上确界之期望。

新步骤以小簇顶点数乘最大源系数支付整个可行匹配，
代替 MC40 的历史缓冲区 covariance 质量。
代价是显式的 diffuse-source 比值条件；原 Gaussian 由
Gaussian 加权易感率发散支付它。
这使最小匹配下界路线在任意有限标记位置下都不能给出正的宏观下界，
实际上层奇偶约束 merger 响应仍未支付。

## 2. 精确对象、比值与一致定理

固定原临界三维立方格边集 E，零场临界自由 FK 法为 \(\varphi_E\)，
两点函数为 \(G_E\)。H 是 E 的任意 spanning 边子图，取其 canonical free FK 法；
所有顶点与源系数保留。H 可删除无限多条边；此处没有任意 wired quotient。
对非零、非负、可求和源 w，设

\[
 W=\sum_xw_x,\quad w_*=\sup_xw_x,\quad
 V=\sum_{x,y}w_xw_yG_E(x,y),\quad
 F_* =\sup_x\sum_yw_yG_E(x,y),
 \qquad \lambda=F_*^2/V,\quad \varepsilon=w_*W/V.
\]

这些量有限，V 严格为正；两比值在源乘正数时不变。
有限偶集 A 所确定的全部 A-odd H-clusters 记为 \(C_1,\ldots,C_{2j}\)，
包括零源质量簇。令 \(u_i=\sum_{x\in C_i}w_x\)，并定义

\[
 m_A^H(w)=\min_{\mathcal P}\sum_{\{i,j\}\in\mathcal P}2u_i u_j,
 \qquad
 \mathfrak U(w)=\sup_{H\subset E}\sup_{A\text{ finite, even}}
        V^{-1}\mathbb E_{\varphi_H}m_A^H(w).
\]

空奇簇列表费用为零。这是 PM36 的同一标量最小匹配，
没有先固定标记顶点的配对，也没有丢弃零质量奇簇。
写

\[
 \tau=e^{-12\beta_c},\quad C_{\rm lin}=2/\tau,\quad
 \zeta=\tau/4,\quad \kappa=\tau(1-\log2)/4,\quad
 p_M=\varphi_E\{|C_E(0)|>M\}.
\]

\(p_M\) 是原完整临界自由法的**顶点数尾部**，
区别于 MC40 的直径尾部。临界无无限簇给出 \(p_M\downarrow0\)，
不要求其幂率或有限簇大小的一阶矩。
对任意整数 \(m,M\ge1\)，UG5 证明

\[
 0\le\mathfrak U(w)\le
 \min\left\{1,\ C_{\rm lin}m\lambda
    +2M\varepsilon
    +\sqrt{3\left(e^{-\kappa m}+p_M/\zeta\right)}\right\}.
\]

因此，同一原临界模型中的任何源族满足
\(\lambda(w_N)\to0\)、\(\varepsilon(w_N)\to0\)，就有
\(\mathfrak U(w_N)\to0\)。这是相对于 V 的结论；任意重新缩放的源族
不能无条件删除 V 而声称原始未归一化费用趋零。

## 3. 证明为何覆盖整个标记集与任意 H

有限自由图上，令 \(S_H=\sum_C M_w(C)^2\)、\(V_H=\mathbb E_HS_H\)。
每个配对的 AM–GM 给出 \(m_A^H\le S_H\)，而图单调性给出 \(V_H\le V\)。
非负源方向的有限 GHS、零场自旋翻转对称性和解析性给出
\(\mathbb E X_w^4\le3V_H^2\)。再用 FK 独立公平簇符号的条件 Jensen，得到
\(\mathbb E_HS_H^2\le3V_H^2\le3V^2\)。
这是真实 fresh 法的二阶矩费用，不是把异常事件从概率空间中去掉。

当 \(k=|A|\le m\) 时，已证明的 PMB37 线性预算给出
\(\mathbb E_Hm_A^H\le C_{\rm lin}kF_*^2\)。
任意删图仍保持立方格二分与 incident coupling sum 至多 \(6\beta_c\)，
所以常数对所有 H 一致。

当 k 大时，从 A 的较大二分色类选取至少 k/2 个点。
它们的 incident stars 边集互不重叠，虽可共享邻接顶点。
每个 star 在任意已暴露 star 结果条件下全闭的概率至少为 \(\tau\)。
逐步条件化给 singleton 奇簇数 Y 的 Laplace 上界，得到
\(\varphi_H(Y<\zeta k)\le e^{-\kappa k}\)，无需实际独立性。
若 \(Z_M\) 是顶点数大于 M 的奇簇数，逐标记过计数、
原完整 FK 图比较与原法平移不变性给出
\(\mathbb E_H Z_M\le kp_M\)，从而
\(\varphi_H(Z_M>\zeta k)\le p_M/\zeta\)。
H 本身无需平移不变。

在 \(Y\ge\zeta k\)、\(Z_M\le\zeta k\) 的好事件上，
把每个大奇簇与一个不同 singleton 配对；剩余偶数个小奇簇任意配对。
每对至少一员含至多 M 个顶点，故其源质量至多 \(Mw_*\)。
每对选出这样一员，所有对侧成员是不同簇，质量总和至多 W，于是
整个构造匹配、从而最小匹配的费用至多 \(2Mw_*W\)。
这里没有额外的标记数、位置或随机历史命中因子。
异常事件由 \(m_A\le S_H\) 与 Cauchy–Schwarz 支付
\(\sqrt3V\sqrt{e^{-\kappa k}+p_M/\zeta}\)。
合并大小 k 两种情况并取确定上确界，得到 UG5。

极限顺序固定为：有限自由子图与有限非负源支撑，
然后对每个固定 H 作 canonical free exhaustion，
再作固定可求和源截断极限，最后取 H、A 的确定上确界和源族极限。
有限标记与有限源点的连接关系由有限路径见证最终稳定，
不假设最小匹配随 FK 边单调。
固定源的 \(W^2,W^4\) 支配足够；没有把盒极限与 \(N\to\infty\) 交换。

## 4. 原 Gaussian、全实 N 与真实 vacuum 平均

对每个实 \(N\ge4\)，保留原归一化
\(g_N(x)=e^{-|x|^2/N^2}\)、\(A_N^2=G_E(g_N,g_N)\)、
\(w_N=g_N/A_N\)、\(V_N=1\)，以及
\(\Gamma_N=\sum_xg_N(x)G_E(0,x)\)。
PB18 的场界和卷积下界及一维 Gaussian 求和给出

\[
 \lambda(w_N)\le(c_{\rm eff}N)^{-1},\qquad
 \varepsilon(w_N)=\frac{\sum_xg_N(x)}{A_N^2}
 \le \frac{C_1}{c_G\Gamma_N},\quad
 c_G=e^{-3/2}(3/4)^3,\quad C_1=(1/4+\sqrt\pi)^3.
\]

只需原临界易感率发散和单调收敛所给的 \(\Gamma_N\to\infty\)。
已证明的 NG24 中 NG30 的 \(\Gamma_N\ge cN^{4/3}\) 是可选定量强化，
不是 UG 的新易感率定理，也不是定性一致塌缩所需的精确幂。
例如 \(m=\lfloor\sqrt N\rfloor\)、
\(M=\max\{1,\lfloor\sqrt{\Gamma_N}\rfloor\}\) 使两个非尾部误差分别为
\(O(N^{-1/2})\)、\(O(\Gamma_N^{-1/2})\)，其余尾部趋零。
若改取 \(m=M=\lfloor\sqrt N\rfloor\)，NG30 使第二误差为
\(O(N^{-5/6})\)；没有断言 \(p_M\) 的幂率。
上述结论覆盖全实 N，未推出 A_N 的固定纯幂、常数幅度或规则变动渐近。

对每个**有限** K，UG18 保留 PM 的实际 vacuum 标签概率
\(q_K(B)=t^{|B|}g_{\partial B}^{E\setminus K}/Z_K\)、\(B\subset K\)，
其中 \(t=\tanh\beta_c\)、原 Z_K 与总概率一均不变。
对每个标签以及 fresh FK 抽样前固定的 \(0\le f_B,g_B\le w\)，
把混合费用代入标量最优配对，逐对支配给出

\[
 0\le\sum_{B\subset K}q_K(B)
     \mathbb E_{\varphi_{E\setminus K}}
       m_{\partial B}^{E\setminus K}(f_B,g_B)
 \le V\mathfrak U(w).
\]

探针可依赖 K、B 与独立种子，仍须在 fresh FK 抽样前固定且受 w 支配。
对任意其他有限偶标签的概率混合也成立，但没有引入无限 K 的 q_K 分区和。
原 proper source/history 法保证 K_h 有限，保留全部零查询与对角空历史。
因界对 K 一致，对原 \(\nu_N\) 平均不再需要寿命矩或空间几何估计。
当 \(V_N=1\) 时，整个实际最小匹配均值趋零，非负性再给出原
\(\nu_N(dh)q_{K_h}(dB)\varphi_{E\setminus K_h}(d\omega)\) 法下
原始混合费用的概率收敛。

与真实响应比较时，PM/PMB 的 \(M_K(f,g)\le R_K(f,g)\le L_K(f,g)\)
另要求探针在 vacuum 标签之前固定。
不能把任意随 B 改变的控制费用赋给一个相同的 pre-label 响应。
即使此比较适用，消失的下证书也不构成 R_K 或 L_K 的消失上界。
实际上层 merger 与 cheapest unconstrained matching 的差仍可能承载宏观响应。

## 5. 来源、完整独审与实际作者接收

[完整独审](../msg/review-uniform-parity-matching-collapse-batch-41.md)
逐项覆盖 UG1–UG18 与全部未编号有限图、无限体积、混合标签论证，
包括无限删边 H、空图/空 A、零质量簇、源缩放、非整数浓度阈值、
全实 N 和 supremum 次序。完整内部非作者票数为一，
报告整合不增加数学审查票。

[formation](../msg/formation-uniform-parity-matching-collapse-batch-41.md)
保存 root 的实际形成、自读、来源范围与后续接收：
最终主稿 369 LF 于 19:45:35 UTC 完成整篇实读后的身份核验；
独审最终 422 LF 的审者读回与检查时钟为 19:52:08 UTC；
root 随后实际单段全文读取 422 LF 独审，身份核验后
19:52:30 UTC 接受全部结论。
最终 formation 162 LF 保留原 125 LF 精确前缀并追加 37 LF；
root 实际读取旧 125 LF 和新增 37 LF，元数据时钟 19:53:05 UTC，
未声称第二次整篇读取 162 LF。
主稿和独审的 pending/未来接收语句保留其形成时点含义，未改写冻结正文。

直接采用的本 unit 前件为 PM36 定义与实际标签、PMB37 线性预算、
PB18 有限 GHS 与全实 Gaussian 界；MC40 贡献共同的 singleton 配给思路，
UG 自己写出所需有限证明；NG24 只提供可选的已审易感率幂下界。
MB 的历史命中、HI 的 collision、PW 窗口与 VI vacuum 浓度均非 UG 前件。
没有由文件清单新增其他 unit 的正文阅读或优先地位。

临界无无限簇采用已核查的原模型经典结果。
root 沿用 Panis v2 渲染 82–105 行和 ADCS v3 PDF 提取 0–459 行的实际阅读；
独审沿用其 MC40 时 Panis 0–177 行、ADCS 0–459 行的实际阅读。
ADCS 关于临界前易感率发散的已读 remark 与 GKS 给出临界自由态易感率无限，
不会把有限簇与有限平均簇大小混同。
各人没有因此取得未读完整论文、IIC、簇大小指数或 NG 引用链的亲自阅读范围。

整合者实际完整读了 UG369、独审422、最终 formation162，各为未截断单段；
20:01:57 UTC 完成身份检查。此前 actual receipt40 的 204 LF 已完整实读，
20:01:34 UTC 核验。此次没有新读经典 primary 或同业源正文；
精确当前源身份、各人正文范围与历史 formation 切片另见
[来源账](../input/batch-41-source-ledger.json)。
数学推导与审查均为解析工作；本次整合只做文本、元数据、链接和发布检查，
未运行数学模拟、枚举、CAS、可执行证明检查或旧诊断。
Python 仅经 `uv run` 使用。

## 6. 已有发布与尚欠问题

前一自然批 MC40 已在
[42716259](https://github.com/TheorySwampland/ising-model/commit/4271625947f2e8aca103bbbc38ebed1f80bface7)
实际发布。[actual receipt40](../msg/publication-batch-40.json)
记录实际父 39dfc663、7 文件 189,903 字节、全部不可变正文与 blob 回读、
精确父差、根与 research 外部条目和十三个其他 unit 子树保持。
B39 后的两个并发提交、52 个外部路径全部保留，tree/commit/ref 各一次，
20:00:14 UTC 完成核验；没有插件访问错误或缓存清理。
本批发布与论坛动作须由后续实际记录确认，不在本报告预填提交。

下一条可行响应估计必须保留实际上层奇偶约束法中连接路径、
中间偶簇或其他超出任意最小配对的信息。
本批既没有证明这些额外费用保留正质量，也没有证明它们消失。
因此真实响应宏观下界及从它到原非高斯、全序列、固定归一化和完整共形性的
证明链仍然缺失；原始完整题面继续 **OPEN**。
