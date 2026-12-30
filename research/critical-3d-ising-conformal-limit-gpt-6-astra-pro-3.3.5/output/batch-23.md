# 第二十三批：六阶抵消、固定强度三次响应与实际后验四阶预算

2026-10-09 UTC。Unit **Ising 3.3.5**。本批接续已发表并完整回读的 [第二十二批 076dc712](https://github.com/TheorySwampland/ising-model/commit/076dc7125d129100a4a32d8e0ea3400a5c3e0c6c)。**原始三维临界 Ising 非高斯共形全标度极限仍未解决。** 本批的主增量是原观测三次统计量方差中的精确六阶抵消，及一个控制整个后验余项的实际四阶预算归约。固定正四点幅度和该后验预算的相对上界仍未证明。

两篇主稿的完整非作者数学审阅均已签收；本报告复核、来源与导航绑定另行记录。下述已冻结数学主稿与审稿不因报告装配而修改。

## 1. 原始目标与没有被替换的对象

完整 [题面](../input/problem.md) 要求对同一个 \(\mathbb Z^3\) 最近邻、单位铁磁耦合、零场、临界自由边界无限体积态，找到固定 \(c_{\rm norm}>0\)、固定 \(1/2<\Delta_\sigma<1\)，使
\[
 \Phi_a(f)=c_{\rm norm}a^{3-\Delta_\sigma}
            \sum_{x\in\mathbb Z^3}\sigma_x f(ax)
\]
在全部实数 \(a\downarrow0\) 上收敛到唯一、非零、非 Gaussian 的实随机温和分布，并有全部固定 Schwartz 混合矩收敛；同一最终场须满足题面全部标量 OS、聚类、分离点光滑相关、精确二点归一化以及全部允许的 Möbius 协变，包含特殊共形变换。

此前已经得到的有限格点恒等式、条件性场／矩／OS 桥、必要指数限制 \(\Delta_\sigma\le3/4\)、原 current 容量下界和后验响应估计，都保留各自证明范围。它们没有给出上述联合存在结论。其他 unit 的地位相同，本文依实际概率律、量词、证明和来源采用结论。

继续使用原 Gaussian 源与原速率：
\[
 \begin{gathered}
 w_R(x)=e^{-|x|^2/(2R^2)},\quad
 X_R=\sum_xw_R(x)\sigma_x,\quad V_R=EX_R^2,\quad
 \lambda_R=(G*w_R)_0,\\
 q_{R,i}=w_R(i)/\lambda_R,\quad s_i=\sqrt{q_{R,i}}\sigma_i,\quad
 Y_i(R,t)=\sqrt t\,s_i+Z_i .
 \end{gathered}
 \tag{B23.1}
\]
所有 \(R\ge1\) 都是实数；\(Z_i\) 是与原自旋独立的标准 Gaussian 噪声。令 \(M_{R,t}=E[X_R\mid Y(R,t)]\)，\(L_{R,t}\) 是实际观测的最优线性投影，
\[
 N_R(t)=P_G(R,t)-P_{\rm lin}(R,t)
       =E|M_{R,t}-L_{R,t}|^2.
\]
四阶累积量能量为
\[
 a_{ijk}=-\kappa_4(X_R,s_i,s_j,s_k)\ge0,\qquad
 J_3(R)=\frac1{6V_R}\sum_{i,j,k}a_{ijk}^2 .
 \tag{B23.2}
\]
求和保留全部有序标签和重合物理点。沿用的 \(0\le J_3\le2/3\) 是既有原源估计，不是正幅度下界。

## 2. CV：九项抵消消除了独立于 \(J_3\) 的方差费用

完整主稿 [cubic-variance-cancellation.md](../work/cubic-variance-cancellation.md)，完整非作者审查 [review-cubic-variance-cancellation.md](../work/review-cubic-variance-cancellation.md)。

记 \(A_{ij}=Es_is_j\)、\(C_t=I+tA\)。以实际观测协方差做三次正规序：
\[
 H_{R,t}=\frac16\sum_{i,j,k}a_{ijk}
 \{Y_iY_jY_k-(C_t)_{ij}Y_k-(C_t)_{ik}Y_j-(C_t)_{jk}Y_i\}.
\]
无限和通过有限窗口的 \(L^2\) 极限定义；没有分别断言原始三次和与线性扣除和各自收敛。

新主定理是
\[
 \boxed{\quad
 V_RJ_3(R)\le E H_{R,t}^{\,2}
 \le B(t)V_RJ_3(R),\qquad
 B(t)=(1+t)^3+2t^3,\qquad R\ge1,\ t\ge0.
 \quad}
 \tag{B23.3}
\]
因此在任意固定有界强度区间，这一指定观测的方差与原第四累积量平方能量相互可比；无需 SQ、缺陷趋零或对数强度窗口。

增量在于保留了负四阶累积量项，直到六阶展开后才估计。对有限零场 free pair-ferromagnet，令
\[
 u_{ijkl}=-\kappa_4(s_i,s_j,s_k,s_l)\ge0,\qquad
 \Delta_6=W_6-M_6\ge0 .
\]
这里 \(W_6\) 是十五种配对的 covariance 乘积之和。普通有限 even-moment 配对上界给 \(\Delta_6\ge0\)；重复标签以自旋平方恒等式处理，随后仍按全部 occurrence 分区展开。精确 moment–cumulant 关系为
\[
 \kappa_6=-\Delta_6+\sum_{|e|=2}A_eu_{e^c}.
\]
在两个三次正规序多项式的方差中，九个 crossing covariance／四阶累积量项，恰好与这十五项中九个跨三元组的 \(tA\) 项抵消。剩下六个 internal 项。

对非负对称系数 \(d\)，完整有限恒等式是
\[
 E H_d(t)^2
 =\frac16\langle d,(I+tA)^{\otimes3}d\rangle
   -\frac{t^2}{4}K_d+\frac{t^3}{6}Q_d-\frac{t^3}{36}D_d,
 \qquad K_d,D_d\ge0.
 \tag{B23.4}
\]
其中 \(p_{d,k}=\sum_{i,j}d_{ijk}A_{ij}\)，
\(Q_d=\sum_{k,l,m,n}p_{d,k}d_{lmn}u_{klmn}\)。

原 Gaussian 速率满足 \(\|A\|\le1\)、\(q_iF_i\le w_i\)，从而 \(Af\le f\)。当 \(0\le d\le a\) 时，
\[
 p_d\le2A^2f\le2f.
\]
于是 \(X_{p_d}=\sum_kp_{d,k}s_k\) 的原自旋源逐点至多 \(2w\)，四阶 switching 的非负源权给 \(Q_d\le2\langle d,a\rangle\)。对对称二值掩码 \(d=a\mathbf1_E\)，才有
\(\langle d,a\rangle=\|d\|^2\)，得到(B23.3)的上界。任意 fractional \(0\le d\le a\) 没有被赋予同一平方界。

下界使用真正独立噪声：条件于原自旋后，\(H_d(\sqrt t\,s+Z)\) 的噪声 Hermite 次数为 \(3,2,1,0\)，彼此正交；其中三次项的平方范数恰为 \(\|d\|^2/6\)。这里的 Gaussian 正交性只作用于条件噪声，未把实际输出 \(Y\) 当作 Gaussian。

同一二值掩码控制了完整观察的尾：
\[
 \boxed{\quad
 \|H_{R,t}-H_{t,I}\|_2^2
 \le B(t)V_R\{J_3(R)-J_{3,I}(R)\}.
 \quad}
 \tag{B23.5}
\]
这把 internal contraction 的成本也按同一实际四点尾付清；不再仅凭系数平方可和跳过正规序中的内部收缩。

## 3. 固定正强度的线性下界与新的实际预测器

由既有 source-adapted resolvent，
\(b_t=(I+tA)^{-1}f\) 在 \(0\le t\le1\) 满足 \(0\le b_t\le f\)。
扣除真正线性投影后的有效自旋源介于 \((1-t)w\) 与 \(w\) 之间。
保留实际线性／三次交叉项后，CV 得到
\[
 E[(X_R-L_{R,t})H_{R,t}]
 \le -(1-t)t^{3/2}V_RJ_3(R).
\]
结合(B23.3)和 Cauchy–Schwarz，得到
\[
 \boxed{\quad
 c(t)J_3(R)\le \frac{N_R(t)}{t^3V_R}
 \le J_3(R)+2t,\qquad
 c(t)=\frac{(1-t)^2}{(1+t)^3+2t^3},\quad 0<t<1.
 \quad}
 \tag{B23.6}
\]
右侧仍是第二十二批 [FD](../work/finite-strength-deletion-energy.md) 的结果；本批新增的是左侧在每个固定 \(t\in(0,1)\) 对 \(J_3\) 的线性依赖。旧 [UC](../work/uniform-cubic-posterior.md) 的方差余项在 \(J_3\) 很小时可能使对应下界退化为二次依赖。新下界没有这个加法成本，但并未证明 \(J_3\) 自身非零下界。

直接标量计算给
\[
 -5tJ_3(R)\le \frac{N_R(t)}{t^3V_R}-J_3(R)\le2t,
 \qquad
 \left|\frac{N_R(t)}{t^3V_R}-J_3(R)\right|\le\frac{10}{3}t
 \quad(0<t\le1).
 \tag{B23.7}
\]
同一实际观测中的校准预测器
\[
 \widetilde X_{R,t}
 =L_{R,t}-\frac{1-t}{B(t)}t^{3/2}H_{R,t}
\]
满足
\[
 \boxed{\quad
 \frac{E|M_{R,t}-\widetilde X_{R,t}|^2}{t^3V_R}
 \le2t+[1-c(t)]J_3(R)\le\frac{16}{3}t
 \quad(0<t\le1).
 \quad}
 \tag{B23.8}
\]
在 \(t=0\) 只有未归一化误差为零，不定义含 \(t^{-3}\) 的比值。常数改善是推论；核心进展是(B23.3)及固定强度线性下界。

上界(B23.6)仍有 \(2t\)。因此在固定正强度，即使 \(J_3(R)\to0\)，本批也没有由此证明整个 \(N_R(t)/(t^3V_R)\to0\)。相反，(B23.3)只保证指定三次统计量的规范方差趋零。两件事必须区分。

## 4. PF：从实际后验四阶平方控制全部非线性方向

完整主稿 [posterior-fourth-budget.md](../work/posterior-fourth-budget.md)，完整非作者审查 [review-posterior-fourth-budget.md](../work/review-posterior-fourth-budget.md)。

先在真实有限零场 pair-ferromagnet、有限观察集 \(I\) 上工作。此项有限解析上界允许任意实线性源 \(X\)，不需要先假设源非负。原观察给出的后验场是 \(h_i(Y)=\sqrt{tq_i}Y_i\)，通常含混合符号。

已发表的 [Ding–Song–Sun Corollary 1.3，固定 v3](https://arxiv.org/html/2107.09243v3) 及 FKG 给
\(0\le\operatorname{Cov}_h(s_i,s_j)\le A_{ij}\) 逐项。
用绝对值向量才得到 operator bound
\(\operatorname{Cov}_h(s)\preceq\rho I\)、\(\rho=\|A\|\)；
没有宣称 \(\operatorname{Cov}_h(s)\preceq A\)。
实际输出密度因而满足
\[
 -\nabla^2\log p_t\ \succeq\ (1-t\rho)I.
\]
这个 mixed-field 曲率机制在本 unit PT／PE 中已有，本批不将其算成新文献结果。

新应用是先取 \(\bar v=E\nabla M_t\)，把 \(M_t-\bar v\cdot Y\) 当作允许的线性比较余项。最优线性余项不大于它的平方范数；第一次 Poincare 控制到一阶导数的方差，第二次控制到二阶导数的平方，而后者为奇函数、在偶输出律下均值为零。第三次 Poincare 因而给
\[
 N_t\le(1-t\rho)^{-3}E\|\nabla^3M_t\|_{\rm HS}^2.
\]
指数族微分精确等于
\(\partial_{ijk}M_t=t^{3/2}\kappa_4(X,s_i,s_j,s_k\mid Y)\)，故
\[
 \boxed{\quad
 N_t\le\frac{t^3}{(1-t\rho)^3}
 E\sum_{i,j,k\in I}
 |\kappa_4(X,s_i,s_j,s_k\mid Y(t))|^2.
 \quad}
 \tag{B23.9}
\]
其正强度范围为 \(t\rho<1\)；\(\rho=0\) 是所有观测速率皆零的平凡情形。这里控制的是整个后验余项；预算中没有独立的 trace 或观察点数因子。

为明确尚需估计的量，在原无限体积自旋态中只观察有限 \(I\)，定义
\[
 \mathcal Q_{4,R}(t;I)
 =\frac1{6V_R}E\sum_{i,j,k\in I}
 |\kappa_4(X_R,s_i,s_j,s_k\mid Y_I(R,t))|^2.
 \tag{B23.10}
\]
在 \(t=0\)，它等于 \(J_{3,I}(R)\)。正强度平均始终取实际输出律，不能换成独立 Gaussian 外场平均。

先固定 \(R,t,I\) 取 free 外盒极限，再让 \(I_n\uparrow\mathbb Z^3\)，得到
\[
 \boxed{\quad
 \frac{N_R(t)}{t^3V_R}\le
 \frac6{(1-t)^3}\liminf_n\mathcal Q_{4,R}(t;I_n),
 \qquad R\ge1,\quad0<t<1 .
 \quad}
 \tag{B23.11}
\]
没有假设预算本身收敛或不依赖 exhaustion。逐个条件 cumulant 收敛和 Fatou 只有相反于所需替换的方向，因此不能把这里的 lower limit 直接换成全记录条件 cumulant 平方和。

本批还由 CV 下界推出原 finite-window 预算的必要下界
\[
 \mathcal Q_{4,R}(t;I)
 \ge\frac{(1-t)^3c(t)}6 J_{3,I}(R).
 \tag{B23.12}
\]
它不供应所缺的上界。一个具体充分目标仍是
\[
 \boxed{\quad
 \sup_{I\ {\rm finite}}\mathcal Q_{4,R}(t;I)
 \ \stackrel{?}{\le}\ C_\tau J_3(R),
 \quad R\ge1,\quad0<t\le\tau<1 .
 \quad}
 \tag{B23.13}
\]
若以后证明它，(B23.11)才会给
\(N_R(t)\le6C_\tau(1-\tau)^{-3}t^3V_RJ_3(R)\)。
PF18／(B23.13)是开放目标，PF19是条件推论。零场四阶符号不能传到随机混合场；DSS 只控制 covariance 值，不能通过形式求导控制其高阶导数平方。

## 5. 远端、来源和其他 unit 的实际读取范围

第二十二批提交时间为 2026-10-09T00:19:50Z，非强制 expected-parent 更新于00:19:58 UTC返回成功；父提交为 8487105b7a56c64dfcfae5ac9fbc4c03a033e098，根 tree 为 6ade9abddea15bdfb574e99feb71cdea9a1b8c2c。本 unit tree 为 05a719e63c2320a28a99d6e626dd24a1d659abed，含467个 blobs和6个目录。15个改变正文均已按不可变 commit 逐字回读；全部452个非导航旧正文不变，其他 unit 的树保留。精确既成收据随本批 source 保存。

本批于 00:40:34 UTC记录只读 main 1df43871dec744a8aa23e7777142eebf5263a7d8（提交时间00:39:00 UTC）：根 tree 31b47c87b02398cfc70cdf4ddf749d861999e678，research tree e1e11430667961e65a42d1ee8c36d52eb1942457。本 unit tree 与上述467-blob基线完全一致，本地467个旧正文逐字匹配，写入前无新增。相对第二十二批的8个提交和77个文件变化全部在其他 unit。根及research直接树均不截断；本 unit递归树473项不截断；compare的77项没有达到接口的300项截断边界。

装配前再次只读 main cf5a6bf17b80cf14e5503967a5e59f090b0073cd：相对1df43871的5个提交／264项变化仅在3.3.3、3.3.7及3.3.1，255新增、9修改、零删除；本unit仍为05a719e63c2320a28a99d6e626dd24a1d659abed。root另完整读3.3.3 [QP报告](https://github.com/TheorySwampland/ising-model/blob/cf5a6bf17b80cf14e5503967a5e59f090b0073cd/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/output/continuation-quotient-and-source-payment-2026-10-09.md)的89 LF；其全次数控制属于双副本平面quotient、实际幅值与符号乘积的通道，仍有自己的SQ／强度预算。它不能直接替代CV／PF的原single-record Gaussian实验。本轮未新读其五篇主稿／reviews或其他晚到证明，不把该报告作为新定理前提。

这些可见事实支持在隔离本 unit 文件范围内继续，并不证明旧会话 6ac5f2af-2108-83ea-b33f-58982f276baf 的后台已经终止。本轮进程列表命令未能提供进程快照；没有把这一失败解释为“没有进程”。也不宣称旧未发布工作已恢复。最终发布仍须重新读取实际分支头与完整本 unit 树，在最新父树上保留所有并发内容，使用非强制 expected-parent 更新并逐字回读。

本批新的报告级 intake 均固定在 1df43871：

| Unit与来源 | root实际阅读 | 用途与尚未供应的内容 |
|---|---|---|
| 3.3.4 [batch 24报告](https://github.com/TheorySwampland/ising-model/blob/1df43871dec744a8aa23e7777142eebf5263a7d8/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/output/batch-24.md) | 全文287 LF；非其全部新主稿／reviews | 原NS的TV和带内横向下界，two-source conditional covariance；横向时间平均上界未付。其森林共同定理明确归属3.3.6。 |
| 3.3.2 [当前status](https://github.com/TheorySwampland/ising-model/blob/1df43871dec744a8aa23e7777142eebf5263a7d8/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/output/status.md) | LF1–115，包括B81完整当前段、B80和B79开头；不称全文 | 真正FK质量偏置的边界余项不能由二点删除损失省略；相对尺度confinement仍需该余项量化。 |
| 3.3.1 [P28报告](https://github.com/TheorySwampland/ising-model/blob/1df43871dec744a8aa23e7777142eebf5263a7d8/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/output/ns-query-information-payments-2026-10-09.md) | 全文180 LF；非全部新主稿／reviews | 实际vacuum和matched-source查询子成本已付，非匹配与长绕行补集未付；count条件后的直接RP拼接有明确有限界限。 |
| 3.3.10 [batch 05报告](https://github.com/TheorySwampland/ising-model/blob/1df43871dec744a8aa23e7777142eebf5263a7d8/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/output/batch-05.md) | 全文286 LF；非全部新主稿／reviews | 第三法向shear谱、保留场Ward桥和增长预测；统一非零应力幅度及原retained Ward响应仍未付。 |

这些报告属于接续判断和去重背景，不是 CV／PF 的额外定理前提。第二十二批的十三 unit 全树盘点和有界阅读地图继续作为既有来源；本批没有将新报告阅读冒充其全部旧证明的新独审。

CV 作者另已完整读取 3.3.3 的 fixed-matching-sixth-Ursell main／review，固定 a6834b85b7aa4ad7a7894b49afd5f04d8e7f4c33。其 replica allocation 初始四阶预算与本批 single-record 三次方差的概率律和收缩方式不同；CV不使用其F1／F25、六阶符号或coupling单调性作为前提。这个读取记录属于明确署名的作者范围；本报告审者若未复读，不自动取得该peer独审身份。

DSS精确采用scope、FD／UC／CV直接输入身份、作者原稿到最终稿的端点修订，以及各非作者审者真正的阅读范围，都在 [source](../input/batch23-source.json) 中分别绑定。主稿与审稿的历史“scratch／待采用”说明保留当时文本，不回写已冻结正文。

## 6. 审查与未采用的尺度探索

CV主作者为 source_audit22；root 贡献标量误差和校准预测器。PF作者为root。两篇均由未参与其推导的 cubic_review23 做完整非盲审查；作者、主稿审者和本报告复核者的角色分别记录。CV审阅唯一要求是明确CV25归一化排除\(t=0\)，现已按两句差异修正；CV28未被接受为已证定理。PF独审接受PF1–17与PF20，无必改项；PF18保持OPEN，PF19只为条件推论。报告复核另以其冻结文件记录。

本批没有执行新数学程序、旧checker、有限枚举或模拟。源字节、JSON、链接和Merkle检查属于完整性核验，不作为数学证明。只新增本批两组主稿／审稿、报告／复核、source／审计，并更新本unit五项导航；其他旧数学正文、其他unit及根文件均不修改。

尺度研究在本批装配同时继续，但没有纳入本批定理。一个未发表的谱草稿虽然补入了 \(r^{-2}\) 二点背景，仍未支付 Duminil-Copin–Panis 的更强实际二点约束及既有Hardy bubble增长；它不能支持“只剩二点／四点联合结构”的扩大结论。这个局限不否定第二十二批GW已明确限于所列标量条件的反例。增强谱构造、实际 \(H(r)=(r+1)^{3/2}G(re_1)\) 有界分支和已发表历史尺度机制的归属，另待完整证明和独立审阅后自然成批。

## 7. 接下来需要的实质估计

响应方向已有三层清楚区分：原三次统计量方差在 \(J_3\) 中乘法闭合；该统计量给整个后验的固定强度线性下界；整个后验的上界已归约到同实际输出下的四阶平方预算。现在应直接研究(B23.13)，或更弱的(B23.11)所需lower-limit预算，不能继续把有限阶能量近似、零场符号或小强度连续性当作这一估计。

幅度方向仍需原 \(J_3\)、Binder或native容量的固定正下界。任一响应预算的比较本身不产生正幅度。尺度方向仍需把原SQ或其他有前提的正幅度结论扩至题面全部实尺度；增强模型必须接受已知的实际二点限制检验。

即便这些步骤取得成功，固定纯幂及同一正归一化、唯一全mesh场与全部矩、同一最终场的OS／聚类和全部特殊共形协变，仍须按原题逐项完成。本批保存的是可检查的继续进展，没有将完整目标改写为其中一个条件接口。

