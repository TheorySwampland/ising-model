# P27：原 NS 可预测信息成本、正常终止预算与原 plane-count 粗熵

**Unit：Ising 3.3.1。原始三维临界 Ising 非高斯共形标度极限仍未解决，O1–O5 全部开放。** 本批继续同一原 NS 主线和原 plane-count 独立备选路线。四份完整数学稿已通过独立非作者复核；没有把一次换源、有限分辨率收敛或局部信息界当作最终正幅度。

## 发布状态

<!-- P27_PUBLICATION_START -->
本批数学内容已发布为 [a8597ad](https://github.com/TheorySwampland/ising-model/commit/a8597ad04857ea135b394d574afd3aea50d1b4d9)，实际父提交为 10713ba99178dcd8efce4422e469e517b0e44c03，tree 为 8c95fbc230301b2940266e7524d7fc68fde7cd07。提交时间 2026-10-08T23:56:57Z；以 expected-head 检查作非强制更新。全部 19 个变动文件（14 新增、5 更新）已于 2026-10-08 23:57:50 UTC 完成逐字内容与 Git blob 回读；父子完整 tree 比较确认零删除、零其他 unit 改动。本地全部 1,209 个 own 文件与该内容提交完全一致。

发布父提交相对本批初始只读基线另有 108 个 peer blob 变动，本 unit subtree 未变；这些并行更新全部由最新父 tree 原样保留。这里只核对其并行保存，不声称已阅读全文证明。

本页和同名 JSON 现补记上述真实内容发布与回读事实。此回执不声称自身未来的提交或回读已经发生；四份数学稿和独立审稿的冻结字节未改。
<!-- P27_PUBLICATION_END -->

## 1. 原问题、远端连续性与已经发布的 P26

[完整题面](../input/problem.md)要求固定临界自由态、固定指数 \(1/2<\Delta_\sigma<1\) 和固定正常数 \(c\)，使
\[
\Phi_a(f)=c\,a^{3-\Delta_\sigma}\sum_{x\in\mathbb Z^3}\sigma_x f(ax)
\]
沿全部实数网格尺度收敛到同一个非高斯实随机温和分布，收敛全部 Schwartz 混合矩，并建立同一极限的完整标量 OS 公理、聚类、分离点光滑相关函数、精确二点归一化和全部允许的 Möbius 协变，包括特殊共形变换。当前没有关闭其中任何一个原始义务。

P26 已发布为 [内容 3af9258](https://github.com/TheorySwampland/ising-model/commit/3af9258c2ed93a138785e390683f4e04a6a35bc3)及[回执 a6b635e](https://github.com/TheorySwampland/ising-model/commit/a6b635ee3226ae73f2ccac7c27933a2dcabcc96a)。内容的全部 43 个变动文件和回执的全部 4 个变动文件均已逐字回读；父子 tree 比较均确认零删除、零其他 unit 改动。本地 1,195 个 own 文件与回执版本完全一致。

P27 开始时再次只读核对实际 main 为 90deb74b99565ced4f941b29e8a9e9c0ab797f87，提交时间 2026-10-08T23:18:02Z。相对上述回执只有 .4 的一个 publication JSON 变化，本 unit 无变动；全部 1,195 个文件再次与远端精确匹配。未假定退休旧会话有任何未发布结果。

[P26 frontier](../work/continuation-frontier-p26-2026-10-08.md)保存十三个 unit 的平等地位、实际阅读深度和剩余原始缺口。本轮另完整只读最新 [.10 ENTRY](../input/peer-audits/p27-peer310-entry.md.txt)的 111 行作为导航：它的新应力创新、源接触及预测张量接口仍保留统一 Ward 幅度、低能 OS 预算、迹/SCT 与原场纯幂矩前提。其链接证明未在 P27 新采用。目录索引、来源标签和其他 unit 的审阅状态均不替代实际证明。

P26 的具体成果继续有效，见[完整报告](ns-prefix-capacity-continuation-2026-10-08.md)：同一 H 假设族上的原条件前缀熵下界；全实尺度 native 容量分位数；真实临界短停记录对逐点容量桥的否定；初始 allocation 四阶张量界；指定绝对 rung majorant 的方法障碍。它们各自的源权重、尺度量词及未支付部分保持不变。

## 2. 主线：把实际条件历史熵精确化为逐次查询的成本

[IH 完整证明](../work/ns-predictable-prefix-information.md)保留原 Gaussian 物理端点律 \(\pi(a,b)\)，另独立取同律目标点 \((x,y)\)。\(P\) 是这些四个标记及原 NS 记录的联合参考律，\(K^u\) 是给定四标记 \(u\) 的原条件前缀核。将 \(T\) 定义为首次分离目标点的查询之前，或没有发生分离时的普通完成时刻；不读首次分离查询的答案。

令 \(r_k=g_{H_k}(S_{1,k}\triangle x\triangle y)/g_{H_k}(S_{1,k})\)。稿件通过实际临界换源过程的有限寿命证明
\[
\frac{d\widehat K^u}{dK^u}=\frac{r_T}{r_0},
\qquad E_{K^u}(r_T/r_0)=1,
\]
并证明提前停止后的似然是一致可积鞅。这里没有用非负局部鞅替代总质量证明，也没有假设查询次数的期望有限。

设 \(E\) 为首次分离发生的事件，\(k_u=\widehat K^u(E)\)，并保留原四源有限测度
\[
d\Gamma(u)=\frac{r_0}{G_{xy}}\,dP_U(u),\qquad
\Gamma(\mathcal U)=3-2\delta_R.
\]
原第一色响应的质量为 \(m_R=2-2\delta_R+l_R\)，其中实际查询方差损失 \(0\le l_R\le\delta_R\)。其选中前缀满足
\[
Q_U=\frac{k_u}{m_R}\Gamma,\qquad
Q^u=\widehat K^u(\,\cdot\mid E).
\]
这些公式保留了给定四标记后的真实条件归一化。

若 \(p_k,\widehat p_k\) 分别是原核和未条件化换源核对下一条查询边的第一色奇偶概率，则
\[
\mathcal C_R
=E_P\sum_{k<T}\frac{r_k}{G_{xy}}\,
  d_{\mathrm{Ber}}(\widehat p_k\Vert p_k)
=\int D(\widehat K^u\Vert K^u)\,d\Gamma(u).
\]
所有 summands 非负，允许总成本为无穷；恒等式直接在实际有限前缀记录空间上证明，不借助未经支付的外盒熵连续性。第二色及源无关的已查询附属计数核不产生额外相对熵。

记 \(I_R=E_{Q_U}D(Q^u\Vert K^u)\)。普通完成时残余源为空，所以在 \(E^c\) 上
\[
\frac{r_T}{r_0}
=\frac{G_{H_\tau}(x,y)}{r_0}
\le\frac{G_{xy}}{r_0}\le1.
\]
这两个不等式分别使用实际删边图的二点 GKS 和初始 spin-product GKS。它支付了条件化的有界差：
\[
\boxed{\mathcal C_R\le m_R I_R
       \le\mathcal C_R+(3-2\delta_R)\log2.}
\]
同样结论适用于固定正响应质量的初始四标记事件。选取宏观分离标记并保留 \(k_u\ge\kappa\) 也合法，因为 \(Q_U\{k_u<\kappa\}\le3\kappa\)；它不在时刻零泄露未来实际事件。

在**完全相同的 IP-H 假设族**上，P26 已证 \(I_R\ge\log(1/\delta_R)-C\)。因此
\[
\mathcal C_R\ge m_R[\log(1/\delta_R)-C]
              -(3-2\delta_R)\log2.
\]
这把原后期历史的必要发散定位成一个明确的原权重局部和。尚未证明该和的临界上界。

## 3. 正常终止分支进一步由原方差损失支付

[UF 完整证明](../work/ns-normal-completion-information-budget.md)在同一个标记前缀空间定义正常终止子测度
\[
\mathfrak F(du,do)=\Gamma(du)\widehat K^u(do)\mathbf1_{E^c}.
\]
它相对原 \(P_O=P_UK^u\) 的密度为
\[
z=\mathbf1_{E^c}\frac{G_{H_\tau}(x,y)}{G_{xy}}\in[0,1],
\qquad E_{P_O}z=1-l_R.
\]
在 \(E\) 上，零密度由当前分离标志定义；计算质量时才恢复普通完成记录，之后的删边不能重新连接目标点。

于是归一化 \(F_*=\mathfrak F/(1-l_R)\) 满足
\[
d_{\mathrm{TV}}(F_*,P_O)\le l_R\le\delta_R,\qquad
D(F_*\Vert P_O)\le\log\frac1{1-l_R}.
\]
对标记和条件历史再作熵链式分解，精确支付 IH 中保留的正常终止余项：
\[
0\le\mathcal R_R(B)
\le\mathcal R_R
\le(1-l_R)\log\frac1{1-l_R}
\le l_R\le\delta_R.
\]
其中 \(B\) 是任意初始事件。完整恒等式仍保留这个非负项：
\[
\mathcal C_R(B)+\mathcal H_R(B)
=m_R Q_U(B)I_R(B)+\mathcal R_R(B),
\quad
\mathcal H_R(B)=\int_B h_2(k_u)\,d\Gamma(u).
\]
所以正常终止分支的条件历史余项确实已由原模型预算支付。成功分离前的累计成本 \(\mathcal C_R\) 仍须新的估计。

## 4. 局部信息只来自实际相关查询，并有明确绕行界

[AD 完整证明](../work/ns-articulation-detour-information.md)使用每条实际查询边删除后的四个可行源 normalizer，精确给出 \(\widehat p_k-p_k\)。不分离目标点的桥边是两种核共有的确定奇偶答案，成本为零。若查询所在旁支仅经一个割点连接到同时包含两个目标点的另一侧，整侧 parity 法也精确不变，成本为零。有限图中，这等价于只保留目标点之间 block-cut 路线上的非平凡 blocks。

对其余 nonbridge query，令 \(\ell_e\) 为**实际 \(H_k\setminus e\)** 中边的两端之间最短绕行路径长，\(t=\tanh\beta_c\)。翻转该有限圈给
\[
t^{\ell_e+1}\le\frac{p}{1-p}\le t^{1-\ell_e}
\]
及相同的 \(\widehat p\) 界。特别
\[
d_{\mathrm{Ber}}(\widehat p\Vert p)
\le
\min\left\{
2\ell_e\log(1/t)|\widehat p-p|,
\frac{(1+t^{\ell_e+1})^2}{t^{\ell_e+1}}(\widehat p-p)^2,
\log(1+t^{\ell_e+1})+(\ell_e+1)\log(1/t)
\right\}.
\]
实际未删除 plaquette 可取 \(\ell_e=3\)。已经断开的原格点 plaquette 不能用于这个界。

逐项乘回原 \(r_k/G_{xy}\) 得到具体的上界泛函 \(\mathcal J_R\)。若能在所指定的小 deficit H 分支上证明 \(\mathcal J_R=o(\log(1/\delta_R))\)，就与上一节必要下界矛盾。当前仍未控制这个泛函：实际源概率差、相关查询数量、绕行长尾和后期源权重都须保留。普通真空协方差损失不能直接替代这四个残余源 normalizer。

## 5. 独立备选：原计数粗熵已支付，细计数熵仍开放

[CB 完整证明](../work/plane-count-coarse-entropy.md)使用的是 HE 的原对侧 bulk profiles \(w_R=u_R+v_R\)、原 plane source \(p\) 及其既定 selected radii。这里的源及其 deficit 按该试验定义；没有把它与主线的全 Gaussian NS 试验混为同一法则。

固定 \(L\)，保持原未条件化 plane-count law \(q_k\)，以及高 branch-density bulk positive-contact 子测度 \(\mu_k\)，其质量至多一且不重新归一化。令 \(X=a_R M\)。把已有的有限 backward-resolvent 证明明确专门化到 plane observing source，得到实际 Laplace 变换与高斯协方差比较律的误差
\[
0\le r_R(t)-E_q e^{-tX}
\le C_L T^8\delta_R^{1/21},
\qquad 0\le t\le T.
\]
比较律是均值参数由有限 plane 协方差谱加权的混合指数律。其谱参数有统一上界、平均值有正下界，因此在每个固定紧区间有统一正密度下界。这不是将比较律直接宣称为 Ising 计数律。

Bernstein 多项式把该下界传回原 \(q\)。取 \(J_R=\log(1/\delta_R)\)，degree 为 \(\lfloor J_R/(84\log3)\rfloor\)，系数绝对值和至多 \(3^{\mathrm{degree}}\)。完整支付这项代价后，允许
\[
N_R\asymp_L J_R^{1/4}
\]
个等宽紧区间，再加一个包含 \(X\ge1\) 的溢出箱；每个紧箱的原概率至少 \(c_L/N_R\)，溢出箱概率至少 \(c_L\)。于是
\[
H_{\mathrm{coarse}}\le\tfrac14\log\log(1/\delta_R)+C_L.
\]

令 \(\mathcal K_R=\sum_j\mu_j
D(\mu(\,\cdot\mid j)\Vert q(\,\cdot\mid j))\)，始终用原 \(q\) 的箱内条件核，并保留未归一化系数 \(\mu_j\)。精确有限字母表链式公式给
\[
\mathcal K_R-\tfrac1e
\le H_{\mathrm{dense}}
\le\mathcal K_R+\tfrac14\log\log(1/\delta_R)+C_L+\tfrac1e.
\]
因此原要求 \(H_{\mathrm{dense}}=o(\log(1/\delta_R))\) 等价于同尺度的 \(\mathcal K_R=o(\log(1/\delta_R))\)。前者并未被证明：后者包含每个箱内的全部整数计数起伏及整个溢出箱内部的相对熵，尚无控制。

外盒先取极限，随后在固定 \(L\) 上增长 \(R\)，最后才允许 \(L\to\infty\)。没有使用 \(L(R)\)，没有条件化 plane 参考律到 dense supports。当前 recovery 链的 proof-gap 是这个熵前提本身；本批未发现或宣称新的 CJN 源失效。

## 6. 当前路线与原始缺口

| 原始义务 | 状态 | 仍需证明的关键内容 |
|---|---|---|
| O1 固定纯幂与正幅度 | OPEN | 同一个固定指数和归一化适用于全部细网格。 |
| O2 全标度场与全部矩 | OPEN | 该固定归一化下的唯一全实网格极限及全部 Schwartz 混合矩。 |
| O3 非高斯性 | OPEN | 原物理试验的固定正 witness，并把它传到题面最终场。 |
| O4 完整 OS 与聚类 | OPEN | 在同一个最终场上支付全部公理与聚类的联合要求。 |
| O5 完整 Möbius 层级 | OPEN | 光滑且精确归一化的相关函数层级，包含特殊共形协变。 |

本批给主线支付了一个真实后期条件分支，并将剩余成本写成实际可预测源核；没有把它改写成初始矩或图形目录。下一项主估计仍是成功前缀的原权重信息总和，或对同一 actual stopped active pool 和剩余图能量的有效平均支付。备选只保留原 plane-count 的箱内条件熵目标；其粗分辨率部分现已支付。

即使某个同 H 尺度族的非高斯 witness 得到正下界，全实尺度固定归一化、完整场与矩、OS 和特殊共形步骤仍需另行建立。没有给任一 unit 的结论更高的地位，也没有修改其他 unit。

## 7. 复核与来源边界

[完整独立审稿](../work/review-p27-predictable-information.md)及其[精确版本记录](../input/peer-audits/p27-proof-review.json)分别绑定 IH、UF、AD、CB 四稿。root 参与 IH、撰写 AD，故其检查不算这些稿的独立审阅。两位其他作者保留各自贡献；p26_review 没有撰写四稿的证明步骤。作者阶段的 scratch/pending 字样保留为冻结文本历史，当前采用状态由精确审稿与来源 ledger 决定。

[总来源记录](../input/sources/p27-predictable-information-continuation.json)及四份个别 source JSON 区分原模型、源权重、尺度和外盒次序、当前完整阅读、继承 primary 审计与纯导航。没有把元数据检查当作数学证明，也没有新增数值模拟或为已有恒等式重复枚举。

<!-- P27_VALIDATION_START -->
实际完整 checkout 一致性检查已通过：1,209 个索引文件、101 个记录、210 个 claim、61 个 source；核对 667 条当前来源依赖路径、662 个 blob pin、2,782 个本地 Markdown 链接及 10 组共 46 个精确恢复成员。13 个负对照通过。此检查只验证元数据、路径与字节身份，不认证数学证明；四份证明的数学审阅由上述独立全文记录另行承担。
<!-- P27_VALIDATION_END -->
