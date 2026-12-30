# Ising 3.3.9：第四批，电流占据尺度与非高斯幅度的几何位置

研究日期：2026-10-09，Asia/Shanghai。上一批实际提交为 [`e72a70bb91f85bfb19c9fd2d4dbda962bb18b5ef`](https://github.com/TheorySwampland/ising-model/commit/e72a70bb91f85bfb19c9fd2d4dbda962bb18b5ef)。本批再次完整阅读 [ENTRY](../ENTRY.md)、[完整题面](../input/problem.md) 和 [输入说明](../input/README.md)，继续研究同一三维临界最近邻 Ising 自由态。

## 1. 本批结论

**本批取得了原模型中的新占据尺度上界，并把可能的非高斯机制进一步定位到删除电流分量后的剩余区域响应。正非高斯幅度与完整共形标度极限仍未证明。**

主要成果有四项。

| 方向 | 已证结论 | 未支付的输入 |
| --- | --- | --- |
| 原双电流分量 | 协方差加权源质量期望为 \(\asymp_f\chi_N/N^3\le C_f/N\)；宽度 \(o(\sqrt N)\) 的管状邻域仍只含趋零质量。 | 删除分量后，剩余源点间协方差或压力的固定正变化。 |
| 物理 FK 簇 | 保留簇投影具有 \(t^2r/2\) 特征函数误差及 \(\Psi(r)\) 四阶误差；给出同盒充分证书和大簇必要条件。 | 真实临界簇质量分布的负相位余量或严格四阶形状估计。 |
| 有限零点转移 | 盒深 \(L\gtrsim_f T^4\log T\) 即可把同盒的 \(y_1^{\mathrm f}\le T\) 转成原态 \(K\ge6/T^4\)。 | 在这一相同增长盒族上证明统一的规范首零点上界。 |
| 真实磁化 | 单边四阶收缩下界、精确热导数、有限森林联合凹性与带符号矩阵比较。 | 从局部热收缩到原立方体非局部双源收缩的尺度比较。 |

零点分支还核对并采用了 Ising 3.3.7 的近临界 Curie–Weiss 物理 FK 补偿例：宏观最大簇甚至可以承担几乎全部源方差，而其绝对高斯质量分布仍产生高斯磁化。本批明确注明采用关系，并给出较弱随机图来源足够支撑的独立重构，没有把同伴结果重新列为新机制。

## 2. 原双电流分量实际只覆盖趋零的源质量

先在有限零场自由图 \(H\) 中固定非负源

\[
M=\sum_xw_x\sigma_x,\qquad G_{xy}=E\sigma_x\sigma_y,
\quad F_z=(Gw)_z,\quad V=w^TGw,
\quad p_z=\frac{w_zF_z}{V}.
\]

按原两点函数权重 \(\pi(a,b)=w_aw_bG_{ab}/V\) 选取两个有序标记，再采样源集为 \(a\triangle b\) 与空集的两条独立整数电流。记 \(Q\) 为这个原实验，\(K\) 为并流中含保留标记 \(a\) 的完整连通分量。重复标记即使消去源奇偶性，物理顶点仍保留。

有限 switching 的完整证明给出

\[
\boxed{Q(z\in K)=\frac{F_z^2}{V},\qquad
J_H:=E_Qp(K)=\frac{\sum_zw_zF_z^3}{V^2}.}
\tag{B4.1}
\]

这里的 \(K\) 属于原双电流实验；它不是物理 FK 簇，也不是改变源配对后采样的另一条路径。

现在取题面的固定非零 \(f\ge0\)、\(f\in C_c^\infty(\mathbb R^3)\)，令 \(w_x=f(x/N)\)，\(n=\lceil N\rceil\)。结合上一批已独立核查的

\[
V_N\asymp_f N^3\chi_n,\qquad
W_N\asymp_f N^3,\qquad \chi_n\le Cn^2,
\]

得到对所有充分大的实数 \(N\) 成立的估计

\[
\boxed{E_Qp(K)\asymp_f\frac{\chi_n}{N^3}\le\frac{C_f}{N},
\qquad
E_Q\frac{\sum_{z\in K}w_z}{\sqrt V}
\asymp_f\sqrt{\frac{\chi_n}{N^3}}\le\frac{C_f}{\sqrt N}.}
\tag{B4.2}
\]

外图必须是原临界最近邻模型的真正有限自由限制，并包含足够深的固定比例源盒。上述常数对所有这样的外图一致，再按规定先取外体积极限。证明没有假设临界指数存在，也没有选取好尺度子序列。

连通性还能改进简单并集上界。若 \(K^{[r]}\) 是格点距离 \(r\) 内的邻域，则

\[
\boxed{E_Qp(K^{[r]})
\le C_f\left(\frac{r^2\chi_n}{N^3}+\frac{r^3}{N^3}\right)
\le C_f\left(\frac{r^2}{N}+\frac{r^3}{N^3}\right).}
\tag{B4.3}
\]

理由是：分量进入半径 \(r\) 球后，或者完全包含在半径 \(2r\) 球内，因而原标记也在其中；或者一条连通路径在大球中贡献至少 \(r\) 个占据顶点。第一项用真实标记边缘律，第二项用 (B4.1)。因此 \(r=o(\sqrt N)\) 的局部加厚仍不能捕获固定比例的原源质量。

完整证明及适用范围见 [deletion-geometry.md](../work/deletion-geometry.md)，独立审查见 [review-deletion-geometry.md](../msg/review-deletion-geometry.md)。

## 3. 四阶与真实磁场响应主要来自剩余区域

对确定集合 \(A\subset H\)，分别定义

\[
\operatorname{Dir}(A)=V_H(w)-V_H(w\mathbf1_{A^c}),
\]

\[
\operatorname{Rem}(A)=V_H(w\mathbf1_{A^c})-V_{H\setminus A}(w)\ge0.
\]

第一项只擦去源权；第二项在保持剩余源权相同的情况下，删除图上的顶点及关联边。由上一批明确采用并独立重构的 Ising 3.3.4 GG8 公式，

\[
\frac{K_4}{2}=E_Q\frac{\operatorname{Dir}(K)}V
             +E_Q\frac{\operatorname{Rem}(K)}V,
\qquad J_H\le E_Q\frac{\operatorname{Dir}(K)}V\le2J_H.
\]

因而

\[
\boxed{2J_H\le K_4-2E_Q\frac{\operatorname{Rem}(K)}V\le4J_H.}
\tag{B4.4}
\]

若原模型有固定正四阶幅度，它在此实验中就几乎全部来自 \(\operatorname{Rem}\)。直接源质量趋零并不意味着这种剩余区域协方差变化也趋零。

真实外场也有对应的精确分解。对 \(h=t/\sqrt V\)，定义

\[
r_A(h)=\frac{L_{H\setminus A}(h;w)}{L_H(h;w\mathbf1_{A^c})},
\qquad \mathcal D_H(t)=E_Q[1-r_K(h)^2].
\]

非负源插值与 GHS 给出源擦除压力成本

\[
0\le\log\frac{L_H(h;w)}{L_H(h;w\mathbf1_{A^c})}
\le\frac{h^2}{2}\operatorname{Dir}(A).
\]

故

\[
\boxed{0\le1-\frac{\operatorname{Var}_{t/\sqrt V}M}{V}
-\mathcal D_H(t)\le2t^2J_H\le C_f t^2/N.}
\tag{B4.5}
\]

该式仅用于真实非负磁场。它没有把可能含零点的复压力比假定为全平面良好函数。外图趋于无限时保留了准确的 liminf/limsup 区间；没有凭区间宽度小便宣称固定 \(N\) 时随机删图本身收敛。

### 3.1 已否决的容量替换

根提出的一个候选比较在审查中被纠正。条件于 \(\sigma_A\) 后，DSS 任意场协方差最大值定理给出

\[
V-V_{H\setminus A}
=\operatorname{Var}(E[M\mid\sigma_A])
-\big[V_{H\setminus A}-E\operatorname{Var}(M\mid\sigma_A)\big],
\]

方括号非负。因此预测方差只能提供此处的上比较。即使线性预测器的下界 \(F_A^TG_A^{-1}F_A\) 很大，也不能省去减项并得出删除损失下界。两自旋精确反例已经否定一般正比例替换。这个失败记录与两点占据上界中不可丢掉的 \(G(z,t)^2\) 项均已保存。

## 4. 物理 FK 簇的相位与四阶形状证书

在实际有限自由盒的零场物理 FK 法则中，以该盒方差规范化每个簇的源质量：

\[
a_C=W_C/\sqrt v,\quad X=\sum_Ca_C\epsilon_C,\quad
E\sum_Ca_C^2=1.
\]

按边配置选择保留簇集合 \(\mathcal R\)，不能使用簇颜色作选择。令

\[
Z=\sum_{C\in\mathcal R}a_C\epsilon_C,
\qquad r=E\sum_{C\notin\mathcal R}a_C^2.
\]

则 \(E[X\mid Z]=Z\)、\(E(X-Z)^2=r\)，从而

\[
\boxed{\left|\varphi_X(t)-E\prod_{C\in\mathcal R}\cos(ta_C)\right|
\le t^2r/2,
\quad 0\le EX^4-EZ^4\le\Psi(r),}
\tag{B4.6}
\]

其中 \(\Psi(u)=12u[1+\log(2/u)]\)、\(\Psi(0)=0\)。辅助量 \(Z\) 不需要 Lee–Yang 性质。

将这一投影与上一批同盒边界预算 \(\delta_{N,R}\le C_fN/R\) 合并，便得到原态的充分条件

\[
E\prod_{C\in\mathcal R}\cos(ta_C)+t^2(\delta+r/2)<0
\quad\Longrightarrow\quad K_N\ge12/t^4,
\tag{B4.7}
\]

以及

\[
K_N\ge[3-EZ^4-\Psi(r)-\Psi(\delta)]_+.
\tag{B4.8}
\]

只保留最大簇时，所需量是 \(E\cos(tA_{\max})\)、\(EA_{\max}^4\) 和 \(r=1-EA_{\max}^2\)。正文还给出把负相位、有利小相位及异常配置概率逐项计入的充分条件。

另一方面，若规范零点位于 \(t\le T\)，则每个 \(0<\alpha<\pi/2\) 都满足必要条件

\[
P(A_{\max}>\alpha/T)
\ge\tfrac12\exp[-c_\alpha T^2],
\qquad c_\alpha=-\log(\cos\alpha)/\alpha^2.
\tag{B4.9}
\]

这个必要条件没有被倒用。经完整核读采用的 3.3.7 Curie–Weiss 家族满足

\[
A_{\max}\Rightarrow |G|,\qquad 1-EA_{\max}^2\to0,
\qquad K\to0,
\quad G\sim N(0,1),
\]

且所有规范零点逃离固定复圆盘。最大簇是否宏观、是否承担方差，还不足以代替质量分布的形状控制。这个反机制属于有增长度数的有限铁磁图，未被外推为题面模型的反例。

完整证明、Bollobás–Riordan 原始来源重构与同伴采用范围见 [zero-geometry.md](../work/zero-geometry.md) 和 [独立审查](../msg/review-zero-geometry.md)。

## 5. 零点证书现在只需多项式盒深预算

令有限自由源与原态分别按各自真实方差规范化，第一正虚零点距离分别为 \(y_1^{\mathrm f}\)、\(y_1\)。固定有限正源的 Lee–Yang 乘积给出

\[
\frac{12}{y_1^4}\le K\le\frac6{y_1^2}.
\]

结合上一批已经通过审查的四阶连续性，

\[
K_N\ge[12/T^4-\Psi(\delta_{N,R})]_+
\quad\text{当 }y_{1,N,R}^{\mathrm f}\le T.
\]

根的推导及零点分支的显式常数核对进一步给出：对 \(T\ge\sqrt2\)，

\[
\delta_{N,R}\le[10T^4\log(4T)]^{-1}
\quad\Longrightarrow\quad\Psi(\delta_{N,R})\le6/T^4.
\]

因此

\[
\boxed{y_{1,N,R}^{\mathrm f}\le T,\quad
R/N\ge\max\{L_f,10C_fT^4\log(4T)\}
\quad\Longrightarrow\quad K_N\ge6/T^4,\quad y_{1,N}\le T^2.}
\tag{B4.10}
\]

这条标量转移不要求简单零点、统一负深度或复轮廓余量。与此相应，固定正耦合连通路径的精确例子表明：有界简单首零点与正四阶亏损可以同时存在，而负特征函数深度仍趋于零。

盒深条件与有限首零点证书必须属于**同一个**增长盒族。浅盒中证明的 \(T\) 不能自动沿用到更深盒；若 \(T=T(L)\)，还需解出 \(L\ge10C_fT(L)^4\log(4T(L))\)。本批未建立这一有限零点输入。完整证明见 [zero-boundary-transfer.md](../work/zero-boundary-transfer.md)；贡献与合作者核对范围见 [批次审查](../msg/review-batch-04.md)。

## 6. 真实磁化：局部正项与森林可解部分

记 \(D_{uv}=-\kappa_4(M,M,\sigma_u,\sigma_v)\)。有限原图每条实际边都有

\[
\boxed{2\tanh^2(\beta j_{uv})F_uF_v\le D_{uv}\le2F_uF_v,}
\]

\[
\partial_\beta V=2\sum_{e=uv}j_eF_uF_v-\sum_{e=uv}j_eD_{uv},
\qquad
0\le\partial_\beta V\le2\sum_{e=uv}j_e\operatorname{sech}^2(\beta j_e)F_uF_v.
\tag{B4.11}
\]

给定其余电流后，每条电流在这条边上的计数只有奇偶约束；偶计数取零的概率为 \(\operatorname{sech}(\beta j_e)\)。两电流同时为空的概率至多为其平方，给出下界中的常数。

在固定比例临界自由盒中，\(\sum_eD_{uv}/V^2\le C_{f,L}N^{-3}\)。所求四阶亏损却涉及全部 \(\sum_{u,v}w_uw_vD_{uv}/V^2\)。因此已经取得的局部正项不能直接产生宏观幅度；热积分路线仍需新的非局部或尺度比较。

有限森林可以完整闭合另一项结构问题。精确消息

\[
A_r(x)=\operatorname{arctanh}(r\tanh x),\qquad 0\le r<1,
\]

在非负半轴递增且凹，递推给出每个单点磁化对全部非负场联合凹。故对任意带符号测试 \(q\) 及非负场方向 \(w\)，

\[
\frac d{dt}q^TC_{h+tw}q
=\sum_ow_o q^T(\operatorname{Hess}m_o)(h+tw)q\le0.
\]

由此得 \(0\preceq C_h\preceq C_0\) 及正源收缩矩阵 \(D\succeq0\)，均明确限于有限森林。逐项 GHS 与浮点 PSD 探索没有被当成含环图上这一结论的证明。

此外，完整高温路径展开与四步方格计数给出 \(\tanh\beta_c\ge605^{-1/4}>1/5\)。六正则树在此耦合的无限体积磁化已有正零场右截距，乘源总质量再除以 \(\sqrt{V_N}\) 至少按 \(\sqrt N\) 增长。因此这个特定无限树比较不能提供目标所需的有界归一化截距。没有假定普适图到树比较，也没有排除不同的有限深度比较。

证明与来源范围见 [magnetic-amplitude.md](../work/magnetic-amplitude.md)、[交接记录](../msg/magnetic-amplitude.md) 和 [非作者审查](../msg/review-magnetic-amplitude.md)。

## 7. 审查、保存与下一步

三个主分支分别交由非作者审查。根完整阅读新稿并独立核查双电流删除稿；零点稿由删除分支完整审查；磁化稿由零点分支审查。根提出的多项式边界推论由零点分支完成常数核对和写作，根的后续检查明确记为合作者核对。

新精确校准实际运行一次，覆盖 dimer、四点 path、四点 square 的八条边，检查森林矩阵的全部主子式，并记录带符号收缩与单点第六累积量。实际脚本 [magnetic_amplitude.py](../check/magnetic_amplitude.py) 与 [原始输出](magnetic-amplitude-check.txt) 均保留；根另作完整静态审核，未复跑已通过的旧测试。有限校准不构成临界幅度证书。

原始来源、全文与局部阅读范围、未取得的文献、同伴采用与未采用结论，统一记录在 [intake-04.md](../msg/intake-04.md) 和 [source-04.json](../input/source-04.json)。本批保存了错误容量方向、未消去的两点占据项、有限零点负深度退化、物理簇高斯补偿、一般 PSD 猜想与正场第六符号失败等接续记录。

下一项有价值的工作应落在以下两处之一：在原 \(Q\) 法则下控制删除分量对剩余源的非局部协方差或压力损失；或者在实际临界自由盒中控制保留物理 FK 簇的质量形状或相位，使严格余量同时支付投影和边界成本。已有上界、接触正项和大簇必要概率不能替代这些输入。

完整题面的固定纯幂归一化、全实网格随机场与所有实 Schwartz 混合矩收敛、正非高斯幅度、OS 与聚类、分离点平滑核、精确二点归一化及完整 Möbius 协变均继续保留为未完成目标。
