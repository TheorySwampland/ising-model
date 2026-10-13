# 第五十批：有限 FK 源质量分离与热响应

Unit **Ising 3.3.10**。原非高斯共形标度极限目标仍 **OPEN**。

## 1. 从纯势函数转向源簇几何

[完整推导](../work/fk-source-mass-response.md)对任意有限零场铁磁 Ising 图给出一个精确分解。它保留当前实际图和非负源，不需要平移不变性或临界 bubble 假设。该分解可直接代入已经证明的邻点对响应预算。

所有边耦合 \(\kappa_e\) 有限且非负。固定 \(z_x\ge0,U=\sum_xz_x\sigma_x\)，记 \(D_H(u,v)=\operatorname{Cov}_H(U^2,\sigma_u\sigma_v)\)。在自由 \(q=2\) FK 模型中，设
\[
 Z_C=\sum_{x\in C}z_x,\qquad
 S=\sum_C Z_C^2,\qquad I_{uv}=1_{\{u\leftrightarrow v\}}.
\]
则对任意顶点对
\[
 \operatorname{Cov}_H(U^2,\sigma_u\sigma_v)
 =
 2\phi_H[Z_{C_u}Z_{C_v}(1-I_{uv})]
 +\operatorname{Cov}_{\phi_H}(S,I_{uv}).
 \tag{1}
\]
\(u,v\) 不必是一条实际边。相同端点时两项均为零。

证明只需对 FK 簇赋独立对称自旋：连接时 \(U^2\sigma_u\sigma_v\) 的条件均值为 \(S\)；不连接时只留下两项有序源簇交叉项。减去均值乘积即得(1)。合并两个质量为 \(A,B\) 的簇使 \(S\) 增加 \(2AB\ge0\)，因此 \(S,I_{uv}\) 都递增，FKG 给余项非负：
\[
 D_H(u,v)\ge2\phi_H[Z_{C_u}Z_{C_v}1_{\{u\not\leftrightarrow v\}}].
 \tag{2}
\]
对 signed 源，恒等式仍成立，但这里的正性推理不沿用。

## 2. 真实边的精确删边公式

对真实边 \(e=\{u,v\}\)，令 \(H^-=H\setminus e\)，保留顶点和其他耦合，取
\[
 t=\tanh\kappa_e,\quad g^-=G_{H^-}(u,v),\quad
 a_e=\frac{1-t^2}{(1+t g^-)^2}.
\]
单边 Gibbs 倾斜 \(1+t\sigma_u\sigma_v\) 直接给出
\[
 D_H(e)=a_e D_{H^-}(u,v).
 \tag{3}
\]
把(1)用于 \(H^-\) 得到完整的质量项与协方差余项；它们都属于删去这条边后的真实有限图，不能换成原始未更新晶格。

若 \(e\) 是桥，删边后的两侧独立，令
\[
 A_e=\sum_{x\in H_u}z_xG_{H_u}(x,u),\qquad
 B_e=\sum_{y\in H_v}z_yG_{H_v}(y,v),
\]
便精确得到
\[
 D_H(e)=2(1-\tanh^2\kappa_e)A_eB_e.
\]
即使两侧各自有环，这个公式仍成立。若源只在桥的一侧，另一侧质量为零，响应也为零；单看 \(F_uF_v\) 无法识别这一点。

## 3. 可直接使用的充分概率条件

由 \(0\le g^-\le1\) 得 \(a_e\ge e^{-2\kappa_e}\)。对 \(m,n\ge0\)，
\[
 D_H(e)\ge2e^{-2\kappa_e}mn\,
 \phi_{H^-}\{u\not\leftrightarrow v,\ Z_{C_u}\ge m,\ Z_{C_v}\ge n\}.
 \tag{4}
\]
对任意邻点对，直接用(2)，无需删边因子：
\[
 D_H(u,v)\ge2mn\,
 \phi_H\{u\not\leftrightarrow v,\ Z_{C_u}\ge m,\ Z_{C_v}\ge n\}.
 \tag{5}
\]
非负加权求和和对实际探索历史取期望均保留这些逐图不等式，但不会自动把任意条件自旋律识别为新的自由 FK 律。

这里的联合事件包含“不连接”这个下降条件。不能把两个簇质量事件的边缘概率相乘，也不能由访问边数或与源无关的容量估计直接替代。由于(1)舍去了非负协方差余项，(4)–(5)是**充分条件，未证明为等价条件**。

## 4. 来源范围与已有接口

有限非均匀 FK 表示、簇着色和 FKG 是标准接口，主稿给出 Grimmett 的[原论文](https://arxiv.org/pdf/0901.1625)具体来源；作者、root 和独审各自实际阅读范围分别记录。新的有限推导本身完整写在主稿 §§5–7，不依赖外部四点估计。

主稿 §3 的 KS weighted 收缩明确以尚未证明的任意图点式推广为前提；本批不采用该推广。其前沿外反馈只作为必须保留的条件性项。三叶星计算用于检查边端点规约，不能解读成推翻原论文的 torus 定理。§8 双 current 非连接式是第45—46批已有接口的重构，不包装成新的结果。

本批采用范围、完整独审和真实接收记录见[scope](../msg/review-batch50-scope.md)、[审票](../msg/batch50-fk-source-mass-response-review.md)、[来源索引](../input/batch50-source.json)。冻结235行保持原字节，历史“形成稿”状态由本报告另行记录后续采用。

## 5. 仍需支付的输入

必须在足够多的实际更新邻点对或前沿边上，证明两个不同 FK 簇同时承载足够源质量的加权联合概率下界，或有效控制(1)中的协方差余项。当前没有得到这项宏观估计，也没有第48批的统一正首达证书。

本批没有证明临界指数或振幅、唯一纯幂全网格场极限、非高斯性、全部 Schwartz 联合矩、OS/clustering、分离点光滑性或完整 Möbius/SCT。[第49批真实发布回执](publication-batch-49.json)单独保存。
