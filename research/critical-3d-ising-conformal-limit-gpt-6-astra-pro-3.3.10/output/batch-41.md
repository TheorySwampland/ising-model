# 第四十一批：真实响应向无限空分量之并局域化

Unit **Ising 3.3.10**，2026-10-12 UTC。**完整初冻已获唯一非贡献者独审 scoped PASS，零数学 R1；两位形成作者均已实际完整接收并接受。主稿仅两个状态段采用，导航已由 root 整合并实际读回。** Root 已实际全文接收最终报告、范围与交接，并完成来源新字段及全部已读原件的精确合成接收；B41 实际发布仍待远端写入与读回。原题 **OPEN**。

## 1. 本批得到的精确局域化

在原始零场、单位最近邻耦合、临界逆温度 \(\beta_c\) 的自由 Ising 模型中，固定确定性 \(0\ne w\ge0,\ w\in\ell^1(\mathbb Z^3)\)，保持
\[
V=G_E(w,w),\qquad d_w=\frac{\sum_xw_x^2}{V}\in(0,1].
\]
障碍是实际普通随机交织轨迹范围，\(g=G_{\rm srw}/6\)、\(\gamma=g(0,0)\)，本地强度 \(u\) 对应标准强度 \(6u\)。令 \(D^u=(\mathcal O^u)^c\)，\(w_\infty(x)=w_x\mathbf1_{\{x\text{ 位于 }D^u\text{ 的某个无限分量}\}}\)。这里保留**全部无限空分量之并**，不要求它只有一个分量。

定义
\[
\Delta_w=1-\frac{E G_{D^u}(w,w)}V,\quad
L_w^\infty=\frac{E[G_E(w_\infty,w_\infty)-G_{D^u}(w_\infty,w_\infty)]}V,\quad
F_w=1-\frac{E G_E(w_\infty,w_\infty)}V.
\]
主稿 ICRL5–9 证明，在每个 \(u\ge0\)，
\[
0\le\Delta_w-L_w^\infty\le F_w\le
\varepsilon_w:=(2-d_w)q-(1-d_w)q^2,\qquad q\le F_w,
\]
其中 \(q(u)\) 是原点不属于任何无限空分量的概率。额外的 \(q\le F_w\) 只是丢弃原始源的费用下界，不是保留端点真实响应的下界。

## 2. 两个没有改换法则的证明步骤

首先，\(K_D=G_E-G_D\) 只需逐项非负。源分解产生的差恰好是
\[
\sum_{x,y}w_xw_y(1-\mathbf1_{A_x}\mathbf1_{A_y})K_D(x,y),
\]
因此可在这个非负有序对区域内逐项用 \(G_E(x,y)\) 上界。不能对 \(2K_D(b,w)-K_D(b,b)\) 的两个二次项分别代入上界。不同保留分量之间的自由相关为零；剩下的精确减项是有限空分量源的保留方差。这里没有声称核差正半定。

其次，在一个有限窗内按每条完整轨迹的**非空实际迹**分类，分类计数是独立 Poisson 变量，顶点占据变量并不独立。对共同计数系统中的递减空路径事件证明正相关，再令盒尺度增长，得到
\[
P(A_x\cap A_y)\ge\theta^2\ (x\ne y),\qquad P(A_x\cap A_x)=\theta,\quad \theta=1-q.
\]
保留精确对角，便得到上述比 \(2q\) 更小的 \(\varepsilon_w\)。

## 3. 与实际累积响应的差只有消失的费用

沿用 ORM27 的实际相关迹跳跃生成元，先对有限体积的非负保留端点响应积分，再取物理自由极限，得到连续、非减、无原子的 Lebesgue–Stieltjes 响应 \(\mathcal I_w\)。不声称极限响应有密度或绝对连续。ICRL12 给出
\[
0\le\Delta_w-\mathcal I_w/V\le2u/\gamma,\qquad
-2u/\gamma\le\mathcal I_w/V-L_w^\infty\le\varepsilon_w.
\]
固定源的临界删域逼近对全部诱导域和所有 \(0\le r\le w\) 一致，因此可以处理这里规定的障碍依赖源限制；它不是条件 FK 法则的收敛结论。

FCR38 的既有一阶结果为
\[
q(u)=\kappa u+O(u^{3/2}),\quad
f(u)=\kappa_f u+O(u^{3/2}),\quad
\kappa=6\theta_0'(0),\quad \kappa_f=\kappa-\gamma^{-1}>0,
\]
其中 \(f\) 是原点空置且位于有限空分量的概率。小强度差商正则性来自原始文献；严格 \(\kappa_f>0\) 使用实际双向入口律下访问六邻点而避开原点的单条轨迹事件。

对任何上述确定性源族、固定 \(\alpha>0\)、所有实数 \(R\to\infty\)，取 \(u_R=\alpha/R\)，误差一致为 \(O_\alpha(R^{-1})\)。于是 \(\mathcal I_{w_R}/V_{w_R}\)、\(L_{w_R}^\infty\)、\(\Delta_{w_R}\) 的 liminf 相等，limsup 也相等。每个固定 \(R,w_R,u_R\) 的物理截断先完成；没有指定共同截断 \(N(R)\)，没有方差幅度假设。完整高斯源及原始方差均在适用范围内。

## 4. 对完整迹窗的跨分量贡献，sup 可以放在期望内

令 \(\mathscr L\) 是所有补集连通的有限顶点窗，删去完整迹 \(O_\Lambda=\mathcal O^u\cap\Lambda\)。有限删域只有一个无限保留分量；它的其他分量位于窗内，全部是真正空置顶点，而且包含于完整障碍的有限空分量。

对任意有限孔 \(S\)，定义
\[
X_S(w)=\sum_{\substack{x,y\notin S\\
\operatorname{comp}_{S^c}(x)\ne\operatorname{comp}_{S^c}(y)}}
w_xw_yG_E(x,y).
\]
这是不同补分量之间真实保留端点损失的精确非负部分。一个路径意义下的共同上界同时支配所有 \(\Lambda\)，从而
\[
E\!\left[\sup_{\Lambda\in\mathscr L}\frac{X_{\mathcal O^u\cap\Lambda}(w)}V\right]
\le2f(u)(1-d_w).
\]
这允许观察整个障碍后选择任意有限的、补集连通的窗口；无需窗口独立性。在 \(u=\alpha/R\) 时，该期望为 \(O_\alpha(R^{-1})\)，超出固定 \(\eta>0\) 的概率至多 \(C_\alpha/(\eta R)\)。

对任意有限部分删除 \(S\subseteq\mathcal O^u\)，有限补分量可能含未删除的占据点，只保留稿中 \(2q(u)(1-d_w)\) 的较弱界。上述 \(f\) 界不能直接搬到不完整迹或任意几何孔。它也不是整个真实响应的上界。

## 5. peer CS1–6 的真实联合恢复落在这个区域内

只采用 Ising 3.3.2 的 [CS129 冻结原稿](https://github.com/TheorySwampland/ising-model/blob/b79dd10d2fb27aa85c3d0ee7203e7c1dc2c58397/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/distinct-complement-components-collective-restoration.md) 中 CS1–6 的有限联合恢复与固定孔构造。对每个不同补分量选一条跨孔边，保留一个共同恢复图。其归一化配分函数比为 \(\prod_i\cosh J_i\)，分量条件密度为 \(1+\tanh J_i\,\sigma_{p_i}\sigma_{a_i}\)。孔内边缘律和每个单独补分量的边缘律保持原始自由律；由同一个联合图得到有序跨分量贡献
\[
c_{S,\mathrm{choice}}(w)=
\sum_{i\ne j}t_it_jG_S(p_i,p_j)F_iF_j.
\]
逐对 GKS 给出 \(c_{S,\mathrm{choice}}\le X_S\)。有限孔的切边端点分区由有限路径稳定，完整可和源与有限个选择的最大值可以通过自由极限，所以这个构造在原始 \(\beta_c\) 成立，不需要亚临界磁化率。

因此其最大恢复证书同样满足
\[
E\sup_{\Lambda\in\mathscr L}
c_{\mathcal O^u\cap\Lambda}(w)/V\le2f(u)(1-d_w).
\]
这里只约束实际普通轨迹窗下的这个不同分量机制。没有采用或反驳 peer 的原始 current \(Q\)、逆行、孔分布、\(\beta_R(s)\) 或 CS7–9；其原始构造归属保留。

## 6. CWC37 原条件预算的费用也相应收紧

对每个有限孔，仍用原始 FK 密度 \(D_K/\phi_HD_K\)、真正正概率的有限修补/饱和事件，以及同一源上的两个条件增量。它们的最小值留在期望内，物理窗的 scalar liminf 留在期望外：
\[
\mathfrak W_w(u)=\liminf_{N\to\infty}
\frac{E\min\{C^P_{K(O_N)}(w\mathbf1_{O_N^c}),
C^J_{K(O_N)}(w\mathbf1_{O_N^c})\}}V.
\]
全部无限空分量的源被每个有限删域的唯一无限分量源包含。对后者应用 CWC37 的同分量比较，保留整个负二次费用，得到
\[
0\le\mathcal I_w(u)/V\le\Delta_w(u)
\le\mathfrak W_w(u)+\varepsilon_w(u).
\]
没有假设两个条件律有序、条件 FK 仍满足 FKG、无限条件事件有正概率，或条件预算本身收敛。这个预算仍未支付。

## 7. 唯一审票、真实读取与未付边界

数学形成者为 **/root** 与 **/root/native_response_continuation**。唯一独审者为 **/root/batch24_integration**，也是本报告文档编辑；文档工作不在同一张 B41 审票之外增加票数。完整初冻 **33,309 B / 412 LF** 已两次全文独立重构；唯一审票 **27,135 B / 138 LF** 覆盖全部 ICRL1–29、所有未编号证明与来源边界。Root 实际完整接收审票和 **466 LF** 交接于 23:36:41 UTC 前完成，写作作者于 23:37:56 UTC 前完成；root 于 23:41:36 UTC 完整读回更正后的作者接收记录。最终数学主稿 **34,249 B / 412 LF** 只有 LF3、411 两段状态变化，精确逆恢复初冻，公式、证明与审票均未改。作者接收记录另有一项来源措辞澄清：曾接触后续批次的简短状态消息，但未将其作为 B41 前提；精确 old/new 单独保存，不重复旧记录或新增票。

新读取与旧读取在来源账中分别归属：独审者新读 ORM255 全文、FCR canonical1–146、CWC1–221、peer CS129 main183/report168 全文；新读同版本原始 HTML 的必要 DRS 模型与定理，以及 Sznitman 完整 Section1。PDF 失败不计读取。ADS 沿用独审者自己已实际核对的临界零磁化定理适用范围，未声称新的整篇审查。没有继承另一位作者或 peer 的阅读。

上一批 B40 已实际发表于 **883f6137339acd35acd89308c608d950ccf146df**，对应 [真实短回执](publication-batch-40.json)；它只提供提交连续性，不是 B41 数学前提。本批主稿、审票、来源与范围分别见 [数学稿](../work/infinite-component-response-localization.md)、[唯一完整独审](../msg/batch41-infinite-component-response-localization-review.md)、[来源记录](../input/batch41-source.json) 和 [采用范围](../msg/review-batch41-scope.md)。

原题仍 **OPEN**。本批把待付的真实宏观响应定位到全部无限空分量之并，既未证明它为正，也未证明整个响应塌陷。原始 native capacity、Binder 余量、标度场收敛、非高斯性、全实尺度纯幂归一化、OS 与 Möbius/SCT 结论均未支付。全部数学证据为解析推导，未使用数值试验、枚举、CAS 或证明助手。没有修改其他 unit。
