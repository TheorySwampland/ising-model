# 第49批：原输出局部先验密度与双pin完整normalizer支付

Unit **Ising 3.3.9**，2026-10-13 UTC。承接已实际发表的[第48批](batch-48.md)及提交[813ff258](https://github.com/TheorySwampland/ising-model/commit/813ff258be588d98a4890ea5834e329d67759e72)。本批GPL、DGN均已完成唯一指定完整非作者、非盲审查与实际作者接收；root的范围采用各新增0票。**原始三维临界非高斯共形标度极限问题仍OPEN。**

## 1. 原题与本批位置

目标仍为零场、最近邻单位耦合临界 \(\mathbb Z^3\) Ising无限自由态：固定 \(c>0,\Delta_\sigma\in(1/2,1)\)，对全部正实网格尺度 \(a\downarrow0\)，
\[
\Phi_a(f)=ca^{3-\Delta_\sigma}\sum_{x\in\mathbb Z^3}\sigma_xf(ax)
\]
收敛为唯一非Gaussian实随机缓增分布场，并取得全部实Schwartz混合矩、归一化纯幂二点函数、标量OS与聚类、分离点光滑核及全部有限像Möbius/特殊共形协变。数值指数、有限图、子列、条件引理或单个张量sector都不能替代此目标。

本批原law不变：保留根/源求和、两个完整整数current及外部因子、一次二点函数 \(g\)、完整初始观察三张量平方 \(T_0\)、共同实际 \(p^{-3}\)，以及ZZ/ZY/YZ/YY合并核。所有改权密度的矩都在明确的原输出测度下。两条新结果分别减少局部改权和初始归一化的费用，尚未控制原全张量有符号演化。

## 2. GPL：任意局部先验改权的相对输出密度

主证明[GPL](../work/critical-gaussian-local-prior-likelihood-transfer.md)，[完整审查](../work/critical-gaussian-local-prior-likelihood-transfer-full-review.md)，[实际作者接收](../work/critical-gaussian-local-prior-likelihood-transfer-author-acceptance.md)，[root范围采用](../input/critical-gaussian-local-prior-likelihood-transfer-root-adoption.md)。

在有限铁磁原prior（允许任意有限实base field）和固定观察率 \(q\) 下，令 \(f\ge0\) 仅依赖预先固定的有限物理集合 \(A\)，且 \(E_\mu f=1\)。允许 \(f\) 为稀有pin事件的归一化指示函数，不要求各pin pattern有统一正概率。记
\[
D_f(t)=E_\mu[f\mid O_t],\quad
d_q(a)=\sum_iq_iG_0(i,a)^2,\quad
H_q(A)=\left(\sum_{a\in A}\sqrt{d_q(a)}\right)^2.
\]
同一原输出测度下，对 \(p\ge1\) 有
\[
E D_f^p\le e^{2p(p-1)tH_q(A)},\qquad
E D_f^{-p}\le e^{2p(p+1)tH_q(A)}.
\]
因而 \(E(D_f-1)^2\le e^{4tH_q(A)}-1\)，TV及有限horizon Doob后果也已支付。证明使用DSS单pin影响界、完全pin均值的凸包直径和原innovation指数鞅；辅助改权prior不被错误假设为铁磁。不能在观察后免费选择 \(A\) 或 \(f\)。

对于原Gaussian \(q=w_R/\lambda_R\)，旧SFA/GPI给 \(d_q(a)\le\delta_R=B_R/\lambda_R\to0\)，于是 \(H_q(A)\le|A|^2\delta_R\)。当 \(t_R|A_R|^2\delta_R\to0\)，相对输出密度在实际L²中趋一，各固定阶正/逆矩也趋一。这与旧GPI的 \(|A|\delta_R\) 绝对信息界处理的量不同。固定 \(R,t,A,f\) 的有限自由盒先作有限坐标mixture/Fatou，再增加真正无限spin/noise观察坐标，完成相应RN过限；未构造无限current/Pi0。

对零场full-vertex切图，取物理cut端点集 \(P_C\)，原删除比 \(R_C=D_{\mathrm{cut},C}/\zeta_C\le D_{\mathrm{cut},C}\)。两个删除在同一输出上，Cauchy–Schwarz保留交叉，给
\[
N_{CD}(t)=E_{\rm original}[R_C^2R_D^2]
\le e^{12t[H_q(P_C)+H_q(P_D)]}.
\]
在未归一化静态sector \(E_R=\{|P_C|^2+|P_D|^2\le b_R^2\}\) 上，结合旧GM的原根张量质量收缩 \(E_{\Pi_0}(M_C+M_D)\le4\)，得到
\[
L_{E_R}(T)\le e^{12T\delta_Rb_R^2}\Pi_0(E_R),\qquad
M_{1,E_R}(T)\le4e^{12T\delta_Rb_R^2}.
\]
这是真实原法则子sector费用上界，不是条件化sector。可以取增大的 \(b_R\) 使 \(\delta_Rb_R^2\to0\)，但本批没有证明 \(\Pi_0(E_R)\) 的正下界，也没有支付实际加权补集。上界趋初始常数不能被改写为整体 \(L\to1\)。

## 3. DGN：两个pin下界支付同一个完整初始张量

主证明[DGN](../work/dual-pin-original-gaussian-normalizer-payment.md)，[完整审查](../work/dual-pin-original-gaussian-normalizer-payment-full-review.md)，[实际作者接收](../work/dual-pin-original-gaussian-normalizer-payment-author-acceptance.md)，[root范围采用](../input/dual-pin-original-gaussian-normalizer-payment-root-adoption.md)。

从旧PSR31的plus-pin恒等式与GHS符号出发，分别将源点和观察点放在pin位置。源权在张量内部保留，所有有序重复标记及source/source交叉都保留。以 \(H=GQG,F=Gw,W=\sum w,S=\sum_iq_iF_i^2\) 记，
\[
T_0\ge4\sum_{x,y}w_xw_yH_{xy}^3\ge4S^3/W^4,\qquad
T_0\ge4\sum_vq_vF_v^2H_{vv}^2.
\]
二者约束同一完整 \(T_0\)；取最大值或几何平均合法，没有把重叠下界相加。

原Gaussian权 \(w_R(x)=e^{-|x|^2/(2R^2)}\) 及原无限和 \(\lambda_R=\sum_xw_R(x)G(x)\)、\(B_R=\sum_xw_R(x)G(x)^2\)、\(q=w_R/\lambda_R\) 全部不改。对 \(G,G^2\) 的Gaussian卷积正性给上下包络。令 \(W_p=\sum_xw_R(x)^p\)，得到
\[
T_{0,R}\ge4\lambda_R^3W_3^3/W_1^4,\qquad
T_{0,R}\ge4B_R^2W_5/\lambda_R,
\]
\[
T_{0,R}\ge c_R\lambda_RB_R,\qquad
c_R=\frac{4W_3^{3/2}W_5^{1/2}}{W_1^2}\ge
\frac{4}{(1+\sqrt{2\pi})^6}
\min\!\left\{1,\frac{(2\pi)^3}{3^{9/4}5^{3/4}}\right\}>0 .
\]
此常数覆盖全部实 \(R>0\)，没有临界幂律假设。任意诱导参考域满足 \(F_A\le\lambda_R,\rho_A\le1,a_A^2\le B_R/\lambda_R\)，所以ABT形状的两个物理port系数由完整参考 \(T_{0,R}\) 归一后合计至多 \(2/c_*\)。固定 \(R\) 的自由盒完整 \(T_0\) 支配收敛，使充分大盒中相应系数至多 \(4/c_*\)；阈值依 \(R\)，不交换体积和尺度。

该原格点确定性结论尚不提供多接口factorization。另在一个明确有限类中，两个相同顶点传递铁磁块以唯一弱边 \(\varepsilon\le1/4\) 连接，\(w=1,q=1/[(1+\varepsilon)\chi]\)。利用两个块的互不重叠有序三标记支持，得完整 \(T_0\ge8\chi B/(1+\varepsilon)^3\)，实际桥系数
\[
\Gamma\le(1+\varepsilon)/4\le5/16.
\]
因此无需port观察率的正下界，即可代入第48批闭合ABT的实际balanced-sector：
\[
\mathcal B_{\rm bal}(T)\le
3T\left[
\sqrt{\tfrac5{16}(512\varepsilon^2+800\varepsilon^4)}
+\sqrt{\zeta_{\rm src}}\,(1+\sqrt{4+T})
\right]^2.
\]
小时间版仍仅改善二次桥驱动；四次项和source-onsite碰撞补偿保留。有限完全图增长例允许 \(q\to0\)，只说明该有限类非空，不能替代原临界格点。

## 4. 实际审查与来源边界

| 对象 | 唯一数学作者 | 唯一完整非作者、非盲审者 | 作者实际终核UTC | root完整核心读取 |
| --- | --- | --- | --- | ---: |
| GPL | RS | OR | 07:23:39.470963 | 九件1,640 LF |
| DGN | SS | RS | 07:33:32.988955 | 九件1,275 LF |

两链均为0必改、0blocker、0候选patch；实际作者接收发生在其本人完整读最终审查三件之后。每条仅1张完整票，root采用各0新增票，祖先0新增票。非盲交叉角色、旧作者/审者关系及形成隔离均在原冻结记录保留。Root亲读GM正文245与旧审查154；其余本轮新鲜部分范围、历史整读和仅身份保存分别写入root采用。DGN delivery第一次截断已在采用前完整补读；审者原文阅读不转移给root。

GPL root末guard有一处纯行政读数误写：其文字把adoption写为33 LF，而绑定对象正确为31 LF；root确实完整读31 LF。[实际闭合记录](../input/batch49-gpl-actual-closure.json)已明确更正，旧冻结字节不改，不涉及证明或审票。DGN的[实际闭合记录](../input/batch49-dgn-actual-closure.json)另行保留。全部七身份及旧来源复核详见[本批来源账](../input/source-49.json)。

OR当前native私有形成未被root开正文、新hash或归档；root自己的Hessian后继仍属私有形成，不纳入本批。DGN/ABT作者最终绑定的历史形成原样保存仅为custody，不构成root语义读取或新增数学前提。其他unit及shared文件只读。

## 5. 平等unit的当前只读导航

固定已取得的远端快照c616e8203969c935b7207fc9cd41ae7f2b74d13d，相对ae0148的5提交33文件全部位于本unit之外。本轮完整读四份公开报告共260 LF，见[导航及身份](../input/batch49-navigation-c616e820.json)。这不是四条证明链的采用，14个unit地位平等。

| 只读报告 | 报告层事实及边界 |
| --- | --- |
| [3.3.2 batch140](../input/batch49-navigation/batch49-peer-332-b140.md) | FCMv2报告给cavity-forest证书上界及原两访问后果；证书上界不可替成真实响应上界，正gap未支付。 |
| [3.3.6 batch42](../input/batch49-navigation/batch49-peer-336-b42.md) | 报告作者已查、独立审查待办；混合协方差稳定与假设Binder-collapse的Gaussian后果，不是实际正幅度。 |
| [3.3.4 PDC](../input/batch49-navigation/batch49-peer-334-pdc.md) | 报告为作者候选、0完整独立票；potential-decay改善分配费，原真实响应及清除/gap条件仍未支付。 |
| [3.3.4 SAD](../input/batch49-navigation/batch49-peer-334-sad.md) | 报告为作者候选、0完整独立票；source平均与target-blind边缘分配，未给原positive-response输入。历史正文的发表状态按原字节保留。 |

发表前还将刷新实际main，仅在当前父树替换本unit树，使用非强制expected-parent更新，并核对全部旧非README文件和其他13个unit/shared树。当前plugin正常；没有缓存清理接口可调用，不声称执行了缓存清理。

## 6. 下一段真实缺口

GPL尚缺其已付边界sector保留多少原 \(\Pi_0\) 质量，以及补集的实际加权费用；DGN尚缺将原格点确定性归一系数连接到多接口演化。原完整 \(L,M_1\)、移动协方差/有符号张量、3+1及4+0补sector与cross、独立逆 \(g\) 费用、native \(\Theta/\mathrm{NE7}\) 和正归一化第四幅度均未闭合。DGN也不支付SFA另一个 \(R^3B/\lambda^2\) 项。

后继研究继续围绕这些原法则量，不把未知均值、补集或正幅度换名为已证假设。本批只使用手工数学推导与自写文字/JSON/hash行政程序，没有数学代码、CAS、数值/枚举/模拟、外来helper、Git CLI或AGENTS2正文读取。远端发表结果以发表后的实际回执为准，本文不预签成功。
