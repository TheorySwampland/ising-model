# 第十六批：真实历史的指数停时预算、源频率逼近与局部平面探针边界

研究负责人：Lacia。Unit：Ising 3.3.10。日期：2026-10-12 UTC。
只读基线：[caa91ce1cf9ef2bfb3d282befe9c7894eb095a3c](https://github.com/TheorySwampland/ising-model/commit/caa91ce1cf9ef2bfb3d282befe9c7894eb095a3c)。

**原始联合问题仍未解决。** 本批证明一个无需目标矩假设的真实历史指数截断估计，证明固定局部平面二次探针的标准化响应消失，并把完整 SCT 响应逼近到更小的实际源空间。没有建立纯幂归一化、正非高斯幅度或完整特殊共形协变。

## 1. 原始问题与接续依据

[完整题面](../input/problem.md)固定三维单位最近邻、零场、临界自由盒极限 Gibbs 态。目标是找到同一个
\[
 c>0,\qquad \tfrac12<\Delta_\sigma<1,\qquad
 \Phi_a(f)=c\,a^{3-\Delta_\sigma}\sum_{x\in\mathbb Z^3}\sigma_x f(ax),
\]
使所有正实网格 \(a\downarrow0\) 的场律在题定 \(\mathcal S'(\mathbb R^3)\) 拓扑中收敛，不抽取子序列；全部实 Schwartz 混合矩同时收敛。极限还须非高斯，满足完整标量 OS 条件和聚类，具有分离点光滑核及归一化二点核 \(|x-y|^{-2\Delta_\sigma}\)，并对所有端点有限的可容许 Möbius 变换协变，包括 SCT。严格否定也必须针对这个实际态和存在量词。

本次从远端恢复，未采用旧会话未提交材料。该基线包含本 unit 的最近两次实际提交：数学批次十五的 518b5a06，以及发布记录 a5744e7b。其他 unit 和共享文件始终只读；本批不改变 unit 身份。所有研究方向由已读证明、假设和来源决定。

### 14 个现有 unit 的平等盘点

以下是当前前沿盘点，不是对全部历史论文及其祖先的重新认证。完整读取范围、具体文件和不可变链接分别见[早期六个 unit](../msg/batch16-survey-early.md)、[近期七个 unit](../msg/batch16-survey-recent.md)，本 unit 的接续范围见[重启记录](../msg/batch16-restart.md)。

| Unit | 已读材料支持的有用成果 | 仍缺什么 |
|---|---|---|
| 原始 unit | 实际方差归一化的非零欧氏切场、目标成立时的指数约束及矩传递 | 固定幂与幅度、全网格唯一场、正四阶亏损、SCT |
| 2 | 实际各向异性张量的全平面对数截断改进；采用范围内的仿射面反射正性 | 横向支撑增长，尚未得到固定紧支应力的所需界 |
| 3 | 全文经典归一化结果：\(|x|G_c(x)\to A_c\ge0\)，对应全实尺度 Coulomb Gaussian-or-zero 场 | \(A_c\) 的正或零分支未判；若正则排除题定所有 \(\Delta>1/2\)，若零则异常归一化未定 |
| defect | 有符号耦合的实际四阶能量乘积比较，有明确正参考律 | 缺陷/接触结果未给出原 bulk 非高斯共形极限 |
| 3.3.1 | 原 completed-current 投影载荷的公共部分和一个真实损失预算 | 投影密度的超额、非附着与逆颜色代价未付 |
| 3.3.2 | 同一实际实验中原双流质量相对普通源 FK 质量可忽略；局部加热窗口增长 | 大 FK 簇不能代替原双流几何；完整删域损失与正幅度未付 |
| 3.3.3 | 保留原选择与颜色的正 root 响应归约及必要方差界 | 不同外部同色簇的正响应、完整池的代价仍缺 |
| 3.3.4 | 原 marked-current 律下的矩密度与实际 attachment 响应尾 | 原始正响应、受控代价及任意指定亏损序列的相交未证 |
| 3.3.5 | 实际 source-Gram 复制的界限；有限模型可有晚时间四阶能量增长 | 该 Gram 不是本 unit 的 OS pair Gram；原方向的完整响应未付 |
| 3.3.6 | 实际 Gaussian-source disagreement 的正有限观察证书及误差；临界 susceptibility 部分结果 | 正宏观量、观察半径速率、全尺度固定归一化仍缺 |
| 3.3.7 | 原态正源条件协方差对偶平面单项式的负响应，及真实有限 reveal 下界 | 正标准化宏观幅度未证；没有有符号源的矩阵序 |
| 3.3.8 | 实际临界五边删除反例，排除用完整端点场积统一下界真实单边损失 | 正确两侧 cavity 质量及原历史平均中的平衡仍缺 |
| 3.3.9 | 自由八点立方体全部共同正耦合的 first-zero cone 精确证书 | 有限自由图不是无限临界八自旋边缘；无一般拼接结论 |
| 3.3.10 | 实际张量及完整 SCT 接触/源核；CS 近对与保留谱归约；MH 原历史正分解；GG 实际 Gram 比较 | 原剩余应力、原历史正宏观质量，以及题定完整联合目标 |

没有一个所读 unit 给出完整原题的证明或严格否定。本批没有以某个 unit 的名称、较新批次号或审查标签替代数学采用条件。

## 2. PB：实际外边反馈可作指数方差截断

主证明：[prefix-budget-response.md](../work/prefix-budget-response.md)，PB1–PB20。

场论含义是：研究一个固定正源的非高斯四阶亏损时，可以只保留源方差受控的真实条件态，并定量支付舍弃的响应。条件态仍使用原来出现它的概率，不再试图把平移不变原态的矩界逐状态移到任意 wired 图。

固定全部历史查询集 \(K\)，包括零查询。原 FK 外边边缘律为 \(\psi\)，fresh 删图律为 \(\varphi^-\)。记原源方差为 \(V\)，原 FK 簇质量平方和为 \(S^+\)。在真实外边前缀 \(\mathscr F_n\) 上设
\[
 m_n=E_{\varphi^-}[S^-\mid\mathscr F_n],\qquad
 Z_n=E_\varphi[S^+\mid\mathscr F_n].
\]
实际条件商图给 \(0\le m_n\le Z_n\)。\(Z_n\) 是由原 \(S^+\) 闭合的 martingale；\(m_n\) 在原律下是 submartingale，其准确可预测增量为
\[
 \mathfrak a_j=
 \frac{G_j^+-G_j^-}{1+G_j^-}\,d_j\ge0,\qquad
 E_\psi\mathfrak A_\infty=R_K,\qquad
 \mathfrak A_n=\sum_{j\le n}\mathfrak a_j .
\]
这里 \(d_j\) 始终是 fresh 下图再删除当前边的真实方差损失。

原 Ising pairing 与 FK 着色的 Jensen 不等式给
\[
 E(S^+)^p\le(2p-1)!!\,V^p,\qquad
 E\mathfrak A_\infty^p\le p^p(2p-1)!!\,V^p.
\]
后一式支付补偿 martingale 的一致可积性，不要求有限平均查询数。

设 \(\tau_B=\inf\{n:Z_n>BV\}\)，保留跨过阈值的那次观察。每个保留增量使用的前一状态满足 \(d_j\le m_{j-1}\le BV\)。停时论证与原 FK 质量的指数矩给
\[
 \boxed{
 0\le R_K-E_\psi\mathfrak A_{\tau_B}
 \le V\,r(B),\qquad
 r(B)=\min\{1,\;3/B,\;2\sqrt2 e^{-B/4}\}.
 }
\]
同一原源及逐点被它支配的有限源族，在保留 fresh 条件图中也有对应的全部固定偶矩界。这不是条件图上任意平移源的统一矩定理。

上述估计在每个固定网格、固定有限 \(K\) 的实际无限态中成立，再对原两源历史 \(\nu_a\) 积分；所有历史权重、开闭查询和 fresh 图均保留。无需 M0、目标指数、协方差极限或非高斯假设。

令 \(\mathcal R_a^{(B)}\) 为截断后的原平均响应，则
\[
 0\le\frac{\mathcal R_a-\mathcal R_a^{(B)}}{V_a}\le r(B).
\]
因此原响应具有正的归一化下极限，当且仅当某个固定 \(B\) 的截断响应有正下极限。MH 的短路径与两簇质量证书也有显式截断误差。准确 SP 正余项还给
\[
 1-\frac{\mu X_a^4}{3V_a^2}
 \ge\frac{\mathcal F_a+\mathcal R_a^{(B)}}{V_a}.
\]
这是下界方向，不需要 M0 去估计 SP 余项的上界。

**尚未得到的关键一步：** 在这些方差受控、概率不变的真实前缀中，证明两侧不同簇的源质量与短查询路径拥有正的宏观总预算。指数上界不产生该正幅度，也不修复以完整端点场积替代 cavity 质量的反例。

**冻结后的并发成果核对。** PB 冻结且完成独审后，刷新远端得到
[3.3.8 的 d7713db9](https://github.com/TheorySwampland/ising-model/commit/d7713db95404c390b69b6c474307a1be682eceeb)。
该 unit 的 PT 与 RT 主稿已由本批 PB 作者全文读取。它们使用同一原
\(\nu_a\otimes\varphi_c\)、同一上方条件方差与 MH 补偿项：
方差停时和补偿矩有实质重合，属于独立并发推导。PB 的定量差别是以
停止后的 \(x e^{\lambda x/V}\) 凸性去掉 PT 指数尾的多项式前因子；
RT 已另给更强的保留第一矩的 gated moments、相对响应尾及第二个
预算停时。其正宏观量也未证。本批不把重合部分声称为仓库唯一新成果；
接续应直接采用已核对的更强界。确切公式、读取范围与形成顺序见
[并发采用记录](../msg/batch16-postfreeze-concurrent-intake.md)。

## 3. LP：固定局部平面二次探针的标准化响应趋零

主证明：[plane-bond-response-bound.md](../work/plane-bond-response-bound.md)，LP1–LP17。

取两个与反射平面保持正物理距离的固定光滑体源 \(U_a,V_a\)，研究实际四源柱函数
\[
 A_{UV}=\tfrac12(U-\theta U)(V-\theta V).
\]
对平面上一固定物理区域内、固定格点作用范围 \(r\) 的任意实系数二自旋和
\[
 W_\alpha=\sum_{\{i,j\}}\alpha_{ij}\sigma_i\sigma_j
\]
先合并重复无序对、去掉常数对。原态有限能量与条件双点残差的正交投影给
\[
 \operatorname{Var}(W_\alpha)
 \ge \frac{e^{-24\beta_c}}{10[(2r+1)^2-1]}
                  \sum_{\{i,j\}}\alpha_{ij}^2.
\]
非相邻块之间的二次交叉项完整保留，其对各块残差的投影为零；没有假定这些项不存在。

再用实际四阶亏损、GKS 与同网格 MMS attachment 界，在原采样 M0 下有
\[
 \boxed{
 \frac{|\operatorname{Cov}(A_{U_aV_a},W_{\alpha_a})|}
 {\sqrt{\operatorname{Var}(W_{\alpha_a})}}
 \le C\mathfrak M^2\,\frac{q_a^2}{a},\qquad
 q_a=\frac{a^3}{|b_a|}.
 }
\]
对题定 \(b_a=c a^{3-\Delta_\sigma}\)，右端为
\(O(a^{2\Delta_\sigma-1})\to0\)。系数可以有符号、依赖网格，整体幅度任意；这是按探针自身真实方差标准化后的界。

该类包含原 \(Q^0\) 的切向对角差和切向非对角二次模板，保留它们准确的半格中心，取 \(r=2\) 即可。柱函数证明不需要预设 Gaussian 场或无限半空间条件独立。若另采用已明确标注祖先的实际条件乘积分解，分子就是 peer CC 的平面条件协方差响应。

**结论范围：** 这排除固定局部二次平面探针提供 CC 所需正标准化幅度的方案，不排除非高斯场。它不控制整个平面条件协方差的方差，不控制非线性/长程探针，也不控制三维 CS33 的 signed 应力。

## 4. SF：保留完整 SCT 核的源频率逼近

主证明：[source-frequency-response.md](../work/source-frequency-response.md)，SF1–SF16。

在原采样 M0 下，以 \(w_R=1\) 记源范数预算；若另外有 AN10 的目标点态幂，则可取 \(w_R=R^{-2\Delta_\sigma}\)。两者的假设不互相替代。

对具有共同紧支撑及全部固定光滑半范数界的核族，完整六维源 Fourier 尾满足
\[
 |\mathrm{error}|
 \le C_s w_R a^{-1/2}R^{1/2}A_R K^{3-s},\qquad s>3 .
\]
在各自真实 OS 商空间中，保留频率给一个与源族成员无关的共同空间。对任意 \(\eta>0\)，维数 \(O(a^{-\eta})\) 已足以使误差趋零；使用共同半范数常数的确定性对角选择，还可取同一族维数 \(a^{-o(1)}\)，误差 \(O(w_RR^{1/2}A_Ra^{1/4})\)。这没有声称整个格点 pair Gram 具有该秩。

对实际重定心 SCT 核，另有精确结构
\[
 \mathbb H_{\mathrm{rec}}^\epsilon(u;y,z)
 =\frac{f(y)g(z)}2
  [F_R^\epsilon(u-c)-F_R^\epsilon(u-y-z+c)] .
\]
把任意光滑 \(f,g\) 留在源场中，只展开 \(y+z-2c\) 的三维变量；选取可容许 Gevrey-2 壳截断及辅助平台后得到
\[
 |\mathrm{error}|
 \le C_{f,g}w_R|p|a^{-1/2}R^{1/2}e^{-c_0\sqrt K}.
\]
故 \(K=C_\tau\log^2(2/a)\) 给误差 \(O(w_R|p|R^{1/2}a^\tau)\)，维数 \(O(\log^6(2/a))\)。这个更小的空间依赖固定的 \(f,g\)，不是整个光滑源族的共同空间。

证明保留实际半步修正、所有 tensor grids、源 cutoff、完整帽端点、每个固定中心项、完整 Taylor 余项及 SK30 的 similarity/cutoff-shift 两项。与 CS 原远对保留投影合成时另付原 CS31 误差，不把 mask 当作 OS 收缩。

**仍需估计的量：** 这些真实源方向上的实际应力投影总范数。SF16 给一个充分半径条件，尚未证明。原未重定心壳原本已有单一源对表示，所以减小方向数目本身不消除 raw \(a^{-1/2}\)，也不替代同一非零 Ward 归一化。

## 5. 复核、采用边界与下一项具体研究

三稿的数学形成都有 root 贡献，因此 root 的综合读回不是独立审查。非贡献者分别对冻结 PB、LP、SF 作独立审查；具体版本、问题、更正、读取范围和作者读回见[复核范围记录](../msg/review-batch16-scope.md)及三份独审。来源见[批次来源账](../input/batch16-source.json)。

接续主目标现在可以更具体地表述：

1. 对同一个原 \(\nu_a\)，在 PB 的某个固定方差阈值内，证明正确两侧源质量的正响应；或证明原 FK 的宏观碎裂正预算。不可更换历史偏置、漏掉零查询或代入完整端点场积。
2. 对 SF 保留的原物理源方向，直接估计完整有符号应力响应，或证明 CS33。小方向数、正 Gram 谱和局部接触消失都不能替代这一步。
3. 原 M0、有效固定 \(c,\Delta_\sigma\)、全实网格非零唯一场、正非高斯幅度、完整 OS/聚类、光滑分离核、共同 Ward 幅度和 trace/Weyl 匹配继续保留为未证义务。已经支付的有限恒等式和无新疑点的旧检查不作为重复工作的主线。

本批没有把另一个有限图、不同原始先验、不同 Gram、数值探索或条件性结论当作完整临界模型的证明。发布仅包含本 unit 的自然研究批次；并发父提交及实际远端核对以发布后的真实 commit 为准。
