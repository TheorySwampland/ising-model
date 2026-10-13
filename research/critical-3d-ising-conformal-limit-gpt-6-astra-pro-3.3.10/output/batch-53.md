# 第五十三批：整组删点的 FK 精确分解与 RI 切断下界

Unit **Ising 3.3.10**。原非高斯共形标度极限问题仍 **OPEN**。

## 1. 新增接口

本批[完整证明](../work/whole-cut-fk-severing-capacity.md)直接处理一整组删点。固定真实有限图 H、删点集 C、在 C 上为零的非负源 z，令
\[
 d_C^H(z)=G_H(z,z)-G_{H-C}(z,z).
\]
对 H 的自由 FK 配置，A 为原簇源质量平方和，T_C 为删除 C 后该同一配置的簇源质量平方和，B_C 为所有与 C 相接的边闭合的事件。有限权重直接给条件于 B_C 的剩余配置恰为 H−C 上的自由 FK，故
\[
 \boxed{d_C^H(z)=\phi_H(A-T_C)
 -\frac{\operatorname{Cov}_{\phi_H}(T_C,1_{B_C})}{\phi_H(B_C)}.}
 \tag{1}
\]
有限耦合保证分母正。第一项逐配置非负：原簇被分为质量 a_i 的小簇时，差额为 2Σ_(i<j)a_i a_j。第二项非负，因为 T_C 随开边增加、B_C 随开边减少，由 FK 正相关得协方差非正。

特别地，真实保留源响应至少为
\[
 \sum_{x,y\notin C}z_xz_y\,
 \phi_H(x\leftrightarrow y\text{，但同一配置删除 }C\text{ 后不再连通}).
 \tag{2}
\]
这是整组删点的下界，不需要沿删点顺序比较局部热响应，也不丢弃一个符号未明的四点修正。它保留了输入的真实域。

## 2. 独立 RI 与精确端点费用

给定整个过去所确定的 H，引入独立的环境全格 RI 增量 I，level u。先对每个固定 C=I∩H 使用(1)，源为 z_C=w1_(H−I)，然后平均。FK 配置与新增量条件独立。

对已连通的不同 x,y，令 P_xy 是配置中所有内部顶点枢轴：删除其中任何一个点都会断开 x,y。若 RI 避开 x,y 且命中 P_xy，则它确实切断这对端点。该事件的概率精确为
\[
 e^{-u\operatorname{cap}_g\{x,y\}}
 -e^{-u\operatorname{cap}_g(\{x,y\}\cup P_{xy})}.
\]
因此
\[
 \mathbb E_I d_C^H(w1_{H-I})\ge
 \sum_{x\ne y}w_xw_y\phi_H\!\left[
 1_{\{x\leftrightarrow y\}}
 \left(e^{-u\operatorname{cap}_g\{x,y\}}
 -e^{-u\operatorname{cap}_g(\{x,y\}\cup P_{xy})}\right)
 \right]=:{\cal B}_H.
 \tag{3}
\]
所有容量均为原环境全格、原跳率规约下的有限集容量。没有把端点存活与内部命中当独立事件，也没有把已经探索过的 RI 条件律当新 RI。

单点枢轴只给充分事件：全开四环的对角端点没有内部单点枢轴，但同时删除另外两个点仍可断开。故(3)不等于完整切断质量，命中某个簇或高势集合更不自动等于切断。

## 3. 真实无限域的受控极限

取任意真实存活域 D 的自由诱导盒 H_N=D∩J_N，保留完整 Gaussian 权重，在各盒使用同一个 RI 增量。两项二次型分别按 GKS 与非负求和单调收敛，因此差 d_N 收敛到真实域保留源响应 d_∞；不要求差本身单调。

原临界域比较给 0≤d_N≤V_R，故可对 RI 和随机过去取期望极限：
\[
 \mathbb E_I d_\infty\ge\limsup_N{\cal B}_{H_N},\qquad
 \mathbb E_{\mathrm{past},I}d_\infty
 \ge\limsup_N\mathbb E_{\mathrm{past}}{\cal B}_{H_N}.
 \tag{4}
\]
这里保持有限 FK 配置与有限枢轴集直到最后；没有交换期望与 limsup，没有构造未经证明的无限体积枢轴极限，也没有条件化于无限多条边全闭合。

若 D 是第一段 RI 后的域，原总删点响应逐配置支配 d_∞：两者最终保留源相同，原域两点函数支配 D 的两点函数。因此未来若能支付(3)–(4)的原方差尺度下界，可转回原问题的响应。

## 4. 已绕开的步骤与仍未解决的估计

(1)–(4)提供整组删点的另一条严格下界机制，允许避免逐点背景响应比较。它们**尚未**证明正宏观响应：第51批付出的预增量主项事件没有被转化为源对加权的枢轴容量或同时分割事件。高势点数、访问点数、命中容量都不足以单独支付这一点。

有限精确恒等式、独立 RI 下界与受控自由盒极限为本批已证内容。所需的临界 FK 切断几何仍是实质缺口；没有采用数值临界指数或未证缩放关系。完整[独审](../msg/whole-cut-fk-severing-capacity-independent-review.md)、[来源](../input/batch53-source.json)、[scope](../msg/review-batch53-scope.md)逐项限定采用范围。
