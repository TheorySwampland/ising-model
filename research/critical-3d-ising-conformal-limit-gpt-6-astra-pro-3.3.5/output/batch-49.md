# 第四十九批：叶删除的逐项障碍与实际整体范数支付

Ising 3.3.5，2026-10-12 UTC。**原三维临界 Ising 非高斯共形全标度极限仍 OPEN。** 本批采用已完成完整独立非作者 PASS 及作者接收的 LME-author-v1 与 LSN-author-v1；每份各一张新数学票，作者和报告接收零额外票。

[LME 正文](../work/leaf-moving-entry-obstruction.md) · [LME 完整独审](../work/review-leaf-moving-entry-obstruction.md) · [LME 作者接收](../work/leaf-moving-entry-obstruction-author-acceptance.md) · [LSN 正文](../work/leaf-star-actual-norm-payment.md) · [LSN 完整独审](../work/review-leaf-star-actual-norm-payment-v2.md) · [LSN 作者接收](../work/leaf-star-actual-norm-payment-author-acceptance.md)。

[来源](../input/batch49-source.json) · [报告核对](../work/review-batch-49.md) · [第 48 批真实收据](../input/batch48-publication-receipt.json)。

## 1. 原目标与本批处理的缺口

原题仍要求，在指定三维临界自由零场最近邻 Ising 态中，存在 \(c>0\)、\(\Delta_\sigma\in(1/2,1)\)，使
\[
 \Phi_a(f)=c\,a^{3-\Delta_\sigma}
      \sum_{x\in\mathbb Z^3}\sigma_xf(ax)
\]
沿全部实网格 \(a\downarrow0\) 收敛到同一个非高斯随机广义场，不抽子序列。全部实 Schwartz 混合矩、完整 OS/欧氏/反射正性/聚类、分离点光滑相关函数、归一化二点幂律及完整 Möbius/SCT 协变均保留在目标中。既有矩转移、完整记录及固定 \(R\) 结论按其原假设保留；本批没有新增这些极限过渡。

前一批 MCC 在边/三角经单割点连接的有限图上支付固定初始删除矩阵的带标记 score 和梯度费用。完整第四张量还含场变动后的删除协方差，不能直接把固定矩阵的支配代入这一项。本批选择最小叶删除结构，区分三个问题：

1. 一个移动矩阵条目是否能由同一初始条目支付；
2. 整体 Hilbert–Schmidt 范数是否在每个场都能由初始范数支付；
3. 保留原实际观测分布后，整体范数的期望是否有统一支付。

LME 否定第一种普适支付；LSN 在增长星图上同时否定第二种、证明第三种。结果为后续完整平均选择正确估计层级，不宣称已经闭合原第四张量。

## 2. 原分量、矩阵及实际测度

在完整有限零场铁磁先验上保留 \(w,G,F=Gw,q\)，令 \(s_j=\sqrt{q_j}\sigma_j\)。删除一个合法原 current 根分量 \(C\)，在删除点把删除模型的均值和协方差延拓为零。定义
\[
 B_C=\operatorname{Cov}_0(s)
       -\widetilde{\operatorname{Cov}}_{V\setminus C,0}(s),
 \qquad
 d_C=E_hs-\widetilde E_{V\setminus C,h}s,
\]
\[
 \Delta_C(h)=\operatorname{Cov}_h(s)
       -\widetilde{\operatorname{Cov}}_{V\setminus C,h}(s),
 \qquad H_C(h)=\Delta_C(h)-2d_C(h)d_C(h)^{\mathsf T}.
\]
这里 \(\Delta_C(h)\) 是移动协方差差值，和原目标的标度维数 \(\Delta_\sigma\) 无关。

原似然比始终是
\[
 R_C(h)=\frac{\zeta_{V\setminus C}(h)}{\zeta_V(h)}.
\]
原分量 \(Q_k\) 保留完整正源混合；原初始张量及 Gram 分布为
\[
 f_k=\sqrt{q_k}F_k,\qquad
 T_0=4\sum_k f_k^2\|E_{Q_k}B_C\|_{\rm HS}^2,
\]
\[
 \Pi_0(k,C,D)=
 \frac{4f_k^2Q_k(C)Q_k(D)\langle B_C,B_D\rangle}{T_0}.
\]
所有矩阵范数含全部有序条目；重复端点和观察标签没有删去。

两份证明都使用一个原先验样本与同一个实际 Gaussian 输出。在共同速率 \(q\) 的例子中，
\[
 h_j(t)=qt\,\sigma_j+\sqrt{qt}\,Z_j.
\]
各 \(Z_j\) 独立，但物理自旋一般相关；原 \(R_C^4\) 不被重新归一化或省略。

## 3. LME：三点路径上的初始零条目变成非零

在路径 \(0-1-2\) 上取 \(a=\tanh J_{01}>0\)、\(b=\tanh J_{12}>0\)、共同速率 \(q=\gamma\)，删除叶组件 \(C=\{0\}\)。零场求和叶 0 不改变剩余模型，因此
\[
 B_C=\gamma
 \begin{pmatrix}
 1&a&ab\\ a&0&0\\ ab&0&0
 \end{pmatrix},\qquad B_C(1,2)=0.
\]
取 \(\theta=\tanh h_0\ne0\)，\(h_1=-\operatorname{atanh}(a\theta)\)、\(h_2=0\)。完整模型和删除模型在剩余路径上有不同的中心均值，直接条件求和给
\[
 \Delta_C(1,2)=\gamma ba^2\theta^2,\qquad
 H_C(1,2)=-\gamma ba^2\theta^2,\qquad
 R_C^2=\frac{1-\theta^2}{(1-a^2\theta^2)^2}.
\]
场可任意接近零，移动条目仍非零。

显式原适配例取 \(a=b=1/2,w\equiv1,\gamma=1/2\)。此时
\(F=(7/4,2,7/4)\)、\(qF\le w\)、真 operator norm \(\rho\le1\)，原 \(T_0>0\) 且
\[
 Q_0(C)=\frac37,\qquad
 \Pi_0(0,C,C)=\frac{117}{256T_0}>0.
\]
这不是零原权组件造成的伪障碍。

对每个 \(t>0\)，原实际场具有严格正的混合 Gaussian 密度。非零条目的开邻域因此给严格正的实际平方平均。更精确地，LME 证明
\[
 \lim_{t\downarrow0}
 \frac{E_{\rm actual}[R_C^4|H_C(1,2)|^2]}{t^2}
 =\gamma^4a^2b^2(4+27a^2+4b^2),
\]
\[
 \lim_{t\downarrow0}
 \frac{E_{\rm actual}[R_C^4|\Delta_C(1,2)|^2]}{t^2}
 =\gamma^4a^2b^2(4+3a^2+4b^2).
\]
上述显式例两常数分别为 \(47/1024\)、\(23/1024\)。有限维解析余项与 Gaussian 尾控制使这里成为严格 \(L^2\) 极限，不是形式 Taylor 系数。

因此，不存在有限的逐条目系数 \(K(t)\)，能在这类原组件上普遍满足
\[
 E_{\rm actual}[R_C^4|H_C(i,j)|^2]
       \le K(t)|B_C(i,j)|^2
\]
或对应的 \(\Delta_C\) 不等式。这个结论不排除其他条目、整体范数或完整组件平均共同支付。

## 4. LSN：点态整体范数比值也可增长

令中心 \(v\) 与叶 \(0,1,\ldots,N\) 相连，\(N\ge1\)，全部边取
\(J=\operatorname{atanh}(1/2)\)，全部源权取 1。保留原处方
\[
 q=\frac{1}{\max F}=\frac{2}{N+3},\qquad qF\le w,\qquad\rho\le1.
\]
删除同一个叶组件 \(C=\{0\}\)，记 \(S=V\setminus C\)、
\(r_0=(1,1/2,\ldots,1/2)^{\mathsf T}\)。原初始矩阵与范数为
\[
 B_C=q\begin{pmatrix}1&\frac12r_0^{\mathsf T}\\
                       \frac12r_0&0\end{pmatrix},
 \qquad \tau_C=\|B_C\|_{\rm HS}^2=q^2\frac{N+12}{8}.
\]
原完整源仍给 \(Q_0(C)=3/(N+6)>0\) 和
\(\Pi_0(0,C,C)=9q\tau_C/(4T_0)>0\)。

固定任意有限 \(H\ne0\)，令 \(\theta=\tanh H\)，取
\[
 h_0=H,\qquad h_v=-\operatorname{atanh}(\theta/2),\qquad
 h_j=0\quad(1\le j\le N).
\]
场的取值本身不随 \(N\) 增大。对 \(K_C=\Delta_C\) 或 \(H_C\)，LSN 得到
\[
 \frac{R_C^4\|K_C\|_{\rm HS}^2}{\tau_C}
 \ge
 \frac{(1-\theta^2)^2}{(1-\theta^2/4)^4}
 \frac{\theta^4(N+4)^2}{32(N+12)}
 \longrightarrow\infty.
\]
因此即使包含原 \(R_C^4\)、满足谱帽及源适配，逐场统一的整体范数替换仍失败。星图的度随 \(N\) 增长；此结论没有冒充固定三维立方图上的反例。

## 5. LSN：原实际平均支付整个移动矩阵

让 \(m,n\) 分别为完整与删除模型的中心后验均值，\(\delta=m-n\)。星图条件求和在所有场上给
\[
 |\delta|\le|\tanh h_0|,\qquad R_C^4\le\frac{16}{9}.
\]
零场先验下 \(\sigma_0\) 无偏，实际单坐标边缘正是
\(h_0=qt\,\mathcal S+\sqrt{qt}\,Z\)。已知的一自旋过滤恒等式在 LSN 中重新推导并归源至 ALB，给
\[
 E_{\rm actual}\delta^2
 \le E\tanh^2(qt\,\mathcal S+\sqrt{qt}\,Z)\le qt.
\]
这一步没有假设不同物理自旋独立，也没有更换实际输出的条件分布。

完整范数分成叶 0 的行列和剩余 \(SS\) 块，行列中的两个方向各计一次。精确条件协方差公式分别给
\[
 \|\Delta_C\|_{\mathrm{row}\,0}^2\le\tau_C,\qquad
 \|H_C\|_{\mathrm{row}\,0}^2\le25\tau_C,
\]
\[
 E_{\rm actual}\|(\Delta_C)_{SS}\|_{\rm HS}^2\le8t\tau_C,
 \qquad
 E_{\rm actual}\|(H_C)_{SS}\|_{\rm HS}^2\le32t\tau_C.
\]
因此，对每个 \(N\ge1,t\ge0\)，同一个原实际实验满足
\[
 \boxed{
 E_{\rm actual}[R_C^4\|\Delta_C\|_{\rm HS}^2]
       \le\frac{16}{9}(1+8t)\tau_C,}
\]
\[
 \boxed{
 E_{\rm actual}[R_C^4\|H_C\|_{\rm HS}^2]
       \le\frac{16}{9}(25+32t)\tau_C.}
\]
常数不依赖 \(N\)，也不宣称最优。点态增长由原速率 \(q=2/(N+3)\) 下的实际标量响应支付；这是实际平均起作用的具体机制。

## 6. 已解决的局部问题与仍未支付的原平均

| 问题 | 本批结论 | 精确范围 |
|---|---|---|
| 同一初始条目支付移动条目的实际平方 | 普适命题失败 | 三点路径、原正权叶组件、任意 \(t>0\) |
| 原初始整体范数逐场统一支付移动整体范数 | 普适命题失败 | 增长星图、有限且不随 \(N\) 增长的场 |
| 原实际单组件整体范数支付 | 上述两个显式界成立 | 该星图族、删除一个叶、全部 \(N\ge1,t\ge0\) |
| 完整原 \(Q_k\) 平均及 current Gram 逆费用 | 未支付 | 单组件 \(\tau_C\) 不能替换原 \(g(C,D)\) |
| 原完整第四张量的尺度一致相对上界 | 未支付 | 完整源、全部组件对、实际同一输出仍须共同估计 |
| 原三维非高斯共形全极限 | OPEN | 原全部量词保持 |

两份结论均为有限解析证明。没有使用模拟、CAS、数值扫描或多项式诊断作为证明；文件哈希及采用检查属于机械核对。LME 与 LSN 由 root 著作，独立非作者审查分别由 review_sixth_curvature 与 review_leaf_norm_final 承担。作者接收及报告接收均不增加独审票。

正权单组件不等于完整张量的正下界，\(\tau_C\) 上界也不自动消除组件对的 \(g(C,D)\) 分母。下一步仍须保留完整 \(Q_k\) 均值先求和再平方、原 \(\Pi_0\)、同一实际输出及其似然因子，处理移动 \(H_C\) 的交叉收缩。既有有限森林等完整平均结果不被本批局部障碍撤销。

## 7. 保存与并发边界

两份原作者正文、来源、冻结、完整独审及作者接收各按精确字节保存；原冻结时的 pending 文字由后来独审与接收记录补充，不回写历史。另保存第 48 批实际发布后的真实收据、本报告、来源和采用核对。

另精确归档 [LSN 最终交接中断的旧审稿](../input/batch49-interrupted-lsn-review.md)。旧文件虽写有 PASS，但审阅会话两次中断，最终全文读回与身份交接未获确认，因此不计本批采用票。新 v2 审阅者对冻结候选自行全文重建，形成自己的完整审查；没有沿用旧审稿的票数。

基线为第 48 批提交 d3ed66b5ab9f5fe5c5f0a5b5e4f31d2943701db2，自有树 5dd01b7487670ff01cfb5a25cc59f4bc500ff2b5，共 730 项、724 个 blob、6 个目录。本批计划 15 个新文件及 3 个导航变更，保护 721 个既有非导航文件。其他 13 个 unit 与根级共享文件只读；提交以实际最新父树覆盖本 unit 的明确路径，使用非强制 expected-parent 更新，完成全部变更在不可变提交上的逐字读回后才记录发布成功。
