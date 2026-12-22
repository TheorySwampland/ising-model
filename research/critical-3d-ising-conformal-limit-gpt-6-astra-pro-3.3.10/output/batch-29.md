# 第二十九批：相关障碍响应的有限奇偶匹配证书

Unit **Ising 3.3.10**，2026-10-12 UTC。主作者 /root；早期 OC 贡献者 /root/native_response_continuation。整理者 /root/batch25_integration 同时是本稿此前的唯一非贡献者 reviewer；本次文档工作不增加票。原题仍为 **OPEN**。

本批采用 [OP 主稿](../work/obstacle-parity-response.md)的两条充分证书：一条在有限观察窗中使用原全格 vacuum，另一条对当前保留有限域的实际相关删除跳跃积分。两条都以有限奇偶匹配下界控制真正的方差响应，均未证明所需固定正比例的期望。有限匹配定理归功于 peer unit 3.3.8 的 [PM36][PM]；本 unit 重建其采用部分，并把它接到原障碍实验与 ORM 累计响应。

[唯一完整独审](../msg/batch29-obstacle-parity-review.md)已 scoped PASS、无 R1，root 已实际全文接收并接受全部限制。root 已实际完整读取并接收本报告全部 191 LF、[来源账](../input/batch29-source.json)全部 264 LF 及[采用范围](../msg/review-batch29-scope.md)全部 63 LF，接受所有已述限定；整合不增加数学票。第 29 批 publication pending。

## 1. 保持原模型、原方差分母与实际 probe

在原三维零场、单位 NN 耦合模型的 \(\beta_c\) 上，固定非负非零 \(w\in\ell^1(\mathbb Z^3)\)。每个保留 induced 域使用自身的 free Ising 律，存活键耦合不变。令
\[
V_w(D)=\sum_{x,y\in D}w_xw_yG_D^{\rm f}(x,y),\qquad
V_w=V_w(\mathbb Z^3)>0 .
\]
归一化始终除以原 \(V_w\)，不除以可能为零的删点域方差。所有实 \(R\ge1\) 的完整 Gaussian \(w_R(x)=e^{-|x|^2/(2R^2)}\) 都允许；有限定理中的 masked 源则允许为零。[OP1](../work/obstacle-parity-response.md)

固定 [ORM](../work/obstacle-response-measure.md) 允许的一个 probe：核 \(k\) 对称、非负、平移不变，有限限制严格正定，\(\gamma=k(0)\in(0,\infty)\)；另须存在独立 probe 的实际障碍边际，对每个有限 \(E\) 与 \(u\ge0\) 满足
\[
P(\mathcal O^u\cap E=\varnothing)
 =e^{-u\operatorname{cap}_k(E)}.
\]
容量为非负概率电荷最小能量的倒数，空集容量为零。核条件本身不替代障碍存在性假设；有限窗仍取同一原无限 probe 的限制。普通与固定 \(1<p<3/2\) 的 fractional probe 保持各自原归一化。[OP2；ORM1](../work/obstacle-response-measure.md)

记
\[
A_w(u)=\frac{E V_w(\mathbb Z^3\setminus\mathcal O^u)}{V_w}.
\]
ORM 的 \(\mathcal I_w\) 是连续、非减、有限的 retained-endpoint 累计响应，允许奇异连续部分；精确接口为
\[
0\le1-A_w(u)-\frac{\mathcal I_w(u)}{V_w}
 \le\frac{2u}{\gamma}.
\]
本批采用累计量，没有假定存在无限体积响应密度。[OP3；ORM3–4](../work/obstacle-response-measure.md)

## 2. 有限奇偶定理：精确 vacuum 混合与完整匹配

在有限 free 原耦合图 \(E\) 上删有限键集 \(K\)，令 \(H=E\setminus K\)、\(t_c=\tanh\beta_c\)。fresh FK 律 \(\varphi_H\) 的 cluster weight 为二、键参数为 \(1-e^{-2\beta_c}\)，顶点仍保留。非负源 \(z\) 的 cluster square
\[
S_z^H=\sum_{C\in\mathcal C(\omega)}
       \left(\sum_{x\in C}z_x\right)^2
\]
保留有序源对及所有对角项，其 FK 期望等于实际 free Ising 方差。

对有限偶数基数的 \(A\)，令 \(I_A^H\) 表示每个 FK cluster 含偶数个 \(A\) 标记，并置 \(g_A=\varphi_H I_A^H\)；重复标记先模二消去。原 \(\varphi_E\) 的 \(H\)-边际 \(\psi_K\) 精确满足
\[
\frac{d\psi_K}{d\varphi_H}
 =\frac{D_K}{Z_K},\qquad
D_K=\sum_{B\subset K}t_c^{|B|}I_{\partial B}^H,\quad
Z_K=\sum_{B\subset K}t_c^{|B|}\varphi_H I_{\partial B}^H\ge1.
\]
对应混合权重不是任选 parity prior，而是
\[
q_K(B)=\frac{t_c^{|B|}\varphi_H I_{\partial B}^H}{Z_K}
 =P_E^\varnothing(\eta\cap K=B).
\]
右侧是原 sourceless 高温展开 vacuum 的实际边际。这个密度由 FK coloring 与插键展开得到；vacuum 等式由按 \(B=\eta\cap K\) 分解偶子图配分和得到。归一化 \(Z_K\) 没有被粗界替换。[OP7–9；PM1–17](../work/obstacle-parity-response.md)

对全部 \(A\)-odd clusters 的质量 \(a_1,\ldots,a_{2r}\)，包括质量零者，定义
\[
\mathfrak m_A(\omega;z)
 =2\min_{\mathcal P\ {\rm perfect\ matching}}
           \sum_{\{i,j\}\in\mathcal P}a_i a_j ,
\]
没有 odd cluster 时取零。事件 \(I_A^H=1\) 在加边下 increasing，FK association 给出条件律对原律的随机支配；有限单调 coupling 可由 weighted Hall transport 获得。每个上层 cluster 合并偶数个下层 odd clusters，在其中配对后，source square 的增量至少含所选配对的两倍积，故至少为上述最小值。零质量 odd clusters 不能删去。\(g_A=0\) 时不作无定义的条件抽样，协方差与带 \(g_A\) 的项为零，未断言未加权 matching 为零；\(g_A=1\) 时几乎处处没有 odd clusters。空 parity、零源也给零成本。

定义
\[
\mathcal M_K^E(z)
 =E_{\eta\sim P_E^\varnothing}
   E_{\omega\sim\varphi_H}
       \mathfrak m_{\partial(\eta\cap K)}(\omega;z),
\]
在固定 \(E,K,z\) 后两次抽样相互独立。精确混合与 clipping 给出
\[
\boxed{
0\le\mathcal M_K^E(z)
 \le\psi_KS_z^H-\varphi_HS_z^H
 \le V_E(z)-V_H(z).
}
\]
这里只得到下界证书，不保证它等于真实响应。[OP10–13](../work/obstacle-parity-response.md)

## 3. 有限观察窗：原全格 vacuum 的证书

本节 \(E\) 为原全格 NN 键集。给任意有限确定 \(J\)，取 \(O=\mathcal O^u\cap J\)。令 \(K(O)\) 包含所有原格点键中至少一端在 \(O\) 的键，\(z_O=w\mathbf1_{O^c}\)。删键后是 \(O^c\) 的 induced 图与 \(O\) 中的孤立零源自旋。因此
\[
V_E(z_O)-V_{E\setminus K(O)}(z_O)
 =\sum_{x,y\in O^c}w_xw_y
       [G(x-y)-G_{O^c}^{\rm f}(x,y)]
\]
恰是有限删除 \(O\) 的 retained-endpoint 损失。[OP14](../work/obstacle-parity-response.md)

无限空间传递先固定有限 \(K(O)\)，再暂限有限源支撑。在逐盒增加的 free FK coupling 中，源支撑和全部 parity 端点的联合有限 partition 因有限连接路径见证而稳定。有限个 \(B\subset K\) 的密度、vacuum pattern 权重及匹配量均可取极限。最后才恢复可求和源；有限 parity 只产生有限个 odd clusters 和有限个 matching，源质量单调收敛且全部量受固定总源质量平方支配。无限 FK cluster 不造成额外例外，也不需要证明它们不存在。[OP §3；独审 §5](../msg/batch29-obstacle-parity-review.md)

全障碍至少删除 \(O\)；free-domain GKS 与非负端点贡献给出正确方向
\[
V_w-V_w(\mathbb Z^3\setminus\mathcal O^u)
 \ge V_w-V_w(O^c)
 \ge V_E(z_O)-V_{E\setminus K(O)}(z_O)
 \ge\mathcal M_{K(O)}^E(z_O).
\]
按原实际 probe 边际平均，得到
\[
\boxed{
1-A_w(u)\ge\frac{E\mathcal M_{K(O)}^E(z_O)}{V_w},\qquad
\frac{\mathcal I_w(u)}{V_w}
 \ge\frac{E\mathcal M_{K(O)}^E(z_O)}{V_w}
       -\frac{2u}{\gamma}.
}
\]
原全格 vacuum 可以独立于整片障碍抽样；fresh FK 的图随实现的有限 \(O\) 改变，给定 \(O\) 后与 vacuum 独立。这里没有源偏置 vacuum，也无需令 \(J\to\infty\)。从总损失证书转向 retained mass 时，端点费用是减去 \(2u/\gamma\)。[OP4、15](../work/obstacle-parity-response.md)

## 4. 实际有限跳跃：当前域 vacuum 的积分证书

固定 free 盒 \(J_N\)。ORM 给出同一 probe 的实际 trace rates \(\nu_N(T)\ge0\)，\(T\subseteq J_N\)、\(T\ne\varnothing\)，且
\[
\sum_{T\ne\varnothing}\nu_N(T)=\operatorname{cap}_k(J_N).
\]
它是有限速率测度，不能归一化成另一个抽样概率后丢掉总速率。强度 \(s\) 时取当前 \(D=J_N\setminus\mathcal O^s\)；一次跳跃设
\[
B=D\cap T,\quad C=D\setminus T,\quad
E_D=\{\text{两端都在 }D\text{ 的 NN 键}\},\quad
K_{D,T}=\{e\in E_D:e\cap B\ne\varnothing\},\quad
z_{D,T}=w\mathbf1_C .
\]
有限定理这次必须使用当前 \(E_D\) 的 vacuum，以及独立 fresh FK 律 \(\varphi_{E_D\setminus K_{D,T}}\)。其上界精确等于
\[
\sum_{x,y\in C}w_xw_y[G_D(x,y)-G_C(x,y)].
\]
这两种辅助律均不是原 \(Q_R\) 的 source-marked current；本节的 vacuum 也不能替换成上一节原全格 vacuum。[OP16–17](../work/obstacle-parity-response.md)

于是定义
\[
\mathcal C_{w,N}(s)
 =E_D\sum_{T\ne\varnothing}\nu_N(T)
       \mathcal M_{K_{D,T}}^{E_D}(z_{D,T}),\qquad
\mathcal B_{w,N}(u)=\int_0^u\mathcal C_{w,N}(s)\,ds .
\]
全部状态和求和在有限盒完成，逐跳跃比较后积分，得到
\(0\le\mathcal B_{w,N}(u)\le\mathcal I_{w,J_N}(u)\)。
若跳跃不碰 \(D\)、当前域为空、保留源为零或 parity 为空，匹配成本按相应定义为零；不除以零域方差。[OP18；独审 §7](../msg/batch29-obstacle-parity-review.md)

采用 ORM 的同一固定源误差
\[
E_N(w)=2\|w\|_1\sum_{x\notin J_N}w_x
       +4\|w\|_1\sum_{x\in J_N}w_xm_N^+(x),
\]
其中 \(m_N^+\) 是完整原临界 plus 盒磁化。由原临界零磁化结论，固定 \(w\) 下 \(E_N(w)\to0\)，不带速率。ORM20 的精确累计误差给出
\[
\boxed{
\mathcal I_w(u)\ge
 \mathcal B_{w,N}(u)-(2+2u/\gamma)E_N(w),\qquad
1-A_w(u)\ge
 \frac{[\mathcal B_{w,N}(u)-(2+2u/\gamma)E_N(w)]_+}{V_w}.
}
\]
这里通过 retained cumulative response 本身下界损失，**不再扣一次端点费用**。只比较累计响应；没有取匹配量、最小 matching、trace rate 或响应密度的逐点无限体积极限，也不声称 \(\mathcal B_{w,N}\) 随 \(N\) 单调。[OP5–6、19；ORM20](../work/obstacle-parity-response.md)

## 5. 充分宏观条件与范围阻碍

若对所有充分大的实 \(R\)，存在确定有限 \(N(R)\) 和固定 \(\delta>0\)，满足
\[
\mathcal B_{w_R,N(R)}(u_R)
 \ge\delta V_{w_R}+(2+2u_R/\gamma)E_{N(R)}(w_R),
\]
则 \(A_{w_R}(u_R)\le1-\delta\)。普通应用固定 \(\alpha>0\) 后取 \(u_R=\alpha/R\)；fractional 应用另固定 \(p\in(1,3/2)\)，取 \(u_R=\alpha/R^p\)。有限观察窗中的 \(E\mathcal M\ge\delta V_{w_R}\) 也是充分损失证书。每个固定源可以为给定容差选有限外盒，但这既不证明正的 matching 期望，也不给 \(N(R)\) 的物理或多项式尺度。[OP20](../work/obstacle-parity-response.md)

**这些固定正期望均未支付。** 原 native 接口
\[
E_{Q_R}e^{-u\operatorname{cap}_k(S)}\le A_{w_R}(u)
\]
仍保留原完整 Gaussian、有序 mark normalizer、重合物理标记和完整 marked odd component。即便取得正 probe-capacity 分位界，转向正的原 weighted capacity 仍需 NCO/FOC 的独立源幅度与 pointwise/comparison 输入；本批不递归声称重审这些祖先。[ORM23](../work/obstacle-response-measure.md)

两项精确范围检查说明证书可能丢失真实响应。三点 induced 路径 \(a-b-c\) 在同一 \(\beta_c\) 上的 tree vacuum 恒空，删去 \(b\) 后匹配成本为零，端点正源的真实 retained 损失却是 \(2w_aw_c(\tanh\beta_c)^2>0\)。这排除了对所有 induced 图统一反向恢复损失的说法，不是原无限立方模型的反例。

另一方面，若存在可数无穷个 odd clusters 且质量 \(a_i\ge0\) 可求和，则 unrestricted perfect matching 的成本下确界为零：把有限重质量头部与任意小的不同尾部质量配对，再任意配对剩余尾部，可把成本压至 \(2\epsilon+\epsilon^2\)。这是 infimum，未必有最小者；它没有证明实际障碍产生无穷 odd clusters，也没有证明随窗口改变的有限匹配成本趋零。[OP21 与 §5](../work/obstacle-parity-response.md)

## 6. 审查、来源与发布状态

root 作者已实际全文读完唯一审票 LF1–123、124–244，Sections 1–11，接受全部实际 law、normalizer、retained source、有限 matching、来源读深、限序、充分性与未付正质量限制。主稿只有 LF3、LF230 两处状态改变：初冻 18,393 bytes / 235 LF，canonical 19,394 bytes / 235 LF，增加 1,001 bytes。整理者全文读 canonical、完整审票及 35 LF author diff，并按完整两行反向恢复初冻全部字节；精确 old/new 与完整身份永久保存在[来源账](../input/batch29-source.json)。

PM36 的有限定理由 peer 3.3.8 提供；root 和唯一 reviewer 在本 OP 审查期间均实际完整读过 524 LF，并分别核对固定 GitHub 内容。OC 的 116 LF 是 native 的形成贡献，root 和 reviewer 均实际全读。ORM 的 255 LF 与旧 314 LF 独审有各自既成阅读记录；本次整理又完整读回 ORM canonical 255 LF，不把它升级成 NCO/FOC/ADS 新整篇审查。PM 的 history 应用及 HC/SP/MH 祖先没有进入本批前提。各人的阅读归属分别记账，旧独审不增加 OP 票。[采用范围](../msg/review-batch29-scope.md)

已全文读取[第 28 批真实 receipt](publication-batch-28.json)的全部 18 LF：commit ebf4cedc367189b9a986ad778e154d7a9c007c38，parent 7220bf3cedfac6e52659bc33f41284e209591866；提交 2026-10-12 19:00:16 UTC，main 回读 19:00:22 UTC。该批 9 个变更文件共 445,199 bytes，owned tree 含 406 文件，13 个其他 unit 子树保留。整理者核对的是 root 已完成的正式回执，没有声称本人重新作远端验证。完整回执内容与身份已永久入来源账。

root 对三份新文档全部 518 LF 的实际全文采用已完成；第 29 批 publication 仍为 **pending**。本次整理只写本 unit 的报告、来源账和采用范围，不改任何主稿、审票、导航、其他 unit 或远端，也没有预填第 29 批未来 commit/main/Forum 事实。

原目标的固定纯幂归一化、所有实网格的无子列 tempered-field 收敛与 Schwartz 混合矩、非高斯性、完整 scalar OS/clustering、离对角正则性、规定两点归一化及全有限像 Möbius/SCT 联合要求仍为 **OPEN**。

[PM]: https://github.com/TheorySwampland/ising-model/blob/ac74e3002f425b522a0f48041e188390f34f3bf0/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/work/parity-cluster-matching-response-batch-36.md
