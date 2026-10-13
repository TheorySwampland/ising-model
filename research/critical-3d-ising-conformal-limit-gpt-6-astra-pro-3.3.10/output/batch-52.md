# 第五十二批：固定耦合诱导梯子上的 FK 上比较障碍

Unit **Ising 3.3.10**。原三维临界非高斯共形标度极限问题仍 **OPEN**。

## 1. 结论及其研究意义

[第50批](batch-50.md)给出有限自由 FK 的精确公式
\[
 D_H(u,v)=2M_H(u,v)+Q_H(u,v),\qquad Q_H(u,v)\ge0,
\]
其中 \(D_H=\operatorname{Cov}_H(U^2,\sigma_u\sigma_v)\)，
\(M_H=\phi_H[Z_{C_u}Z_{C_v}1_{\{u\not\leftrightarrow v\}}]\)，
\(Q_H=\operatorname{Cov}_{\phi_H}(\sum_C Z_C^2,1_{\{u\leftrightarrow v\}})\)。

本批证明：即便微观耦合固定、图为三维格点的有限诱导子图且最大度不超过三、目标两点保持邻近，也不存在对任意非负源统一成立的常数 \(C\)，使 \(D_H\le C M_H\) 或 \(Q_H\le C M_H\)。

因此，非负 FK 余项可能比分离簇质量主项大任意多，不能靠这个统一上比较把第50批的充分下界升级为等价判据。原有下界 \(D_H\ge2M_H\) 完全保留。

这是明确图类和源类上的有限精确结果。**它不构造原完整 Gaussian 源的反例，不否定真实 RI 历史上的宏观响应。**

## 2. 固定微观耦合的真实诱导图

取固定 \(\kappa>0\)，可直接取原 \(\beta_c(\mathbb Z^3)\)。令 \(N\ge1\)，\(\eta\in\{0,1\}\)，顶点为
\[
 \{(j,0,0),(j,2,0):0\le j\le2N\}
 \cup\{(2i,1,0):0\le i\le N-1+\eta\}.
\]
只保留最近邻诱导边。顶点数为 \(5N+2+\eta\)，边数为 \(6N+2\eta\)，最大度三。左端两点各放一个单位源，其他源系数为零；右端两点为目标 \(u_N,v_N\)。

当 \(\eta=0\)，目标是同一被删中点的两个邻点，其剩余图距离为六；当 \(\eta=1\)，中点保留，目标图距离为二。因此发散没有依赖把目标两点越拉越远。

消去所有零源度二中点后，得到有效耦合固定为
\[
 K=\frac12\log\cosh(2\kappa)
   =\operatorname{arctanh}(\tanh^2\kappa)
\]
的粗梯子。Ising 局部求和与 FK 串联约化都逐项证明，FK 约化分别检查外部已经连通和尚未连通两种情形，保留完整端点分簇边际。

## 3. 可精确计算的响应和分离簇质量

记
\[
 c_K=\cosh(2K),\quad
 T=\begin{pmatrix}c_K&1\\1&c_K\end{pmatrix},\quad
 D_K=\operatorname{diag}(e^K,e^{-K}),\quad R_K=D_KT,
\]
\[
 W_N^\eta=\mathbf1^\mathsf T R_K^N D_K^\eta\mathbf1,
 \qquad d=\sinh^2(2K),\qquad w=e^{2K}-1.
\]
端点列自旋乘积的联合概率矩阵正比于 \(R_K^ND_K^\eta\)。二元符号协方差等于联合概率矩阵行列式的四倍，故
\[
 D_N^\eta=\frac{8d^N}{(W_N^\eta)^2}.
\]
另一方面，两种带源端点簇都必须横跨每一个二边割。分离事件迫使粗梯子的所有横边打开、所有竖边关闭，故
\[
 M_N^\eta=
 \frac{4w^{2N}}
 {e^{K(3N+\eta)}2^{N+1}W_N^\eta}.
\]
唯一性在**约化后的粗键配置**上成立，没有误称微观键配置唯一。证明同时核对 normalized-p 与 unnormalized-w 两种 FK 分区函数规范。

取
\[
 A=e^K(c_K+1),\quad q=e^{-2K},\quad
 \rho=\frac{c_K+q}{c_K+1}\in(0,1).
\]
精确除法给
\[
 \frac{D_N^\eta}{2M_N^\eta}
 =\frac{2e^{K\eta}A^N}{W_N^\eta}.
\]
矩阵平方的最大行和为 \(A^2\rho\)，从而
\[
 W_N^\eta\le2e^{K\eta}A^N\rho^{\lfloor N/2\rfloor},\qquad
 \boxed{\frac{D_N^\eta}{2M_N^\eta}
 \ge\rho^{-\lfloor N/2\rfloor}\longrightarrow\infty.}
\]
这是有限矩阵代数结论，不依赖数值拟合或未知临界性质。

## 4. 严格正源扩展及其限度

令原图顶点数为 \(n_N\)，原分离簇质量为 \(M_0\in(0,1]\)。在原微观图每个顶点的源上加
\(\varepsilon_N=M_0/(8n_N)>0\)。
簇质量乘积的增加至多
\(2\varepsilon_Nn_N+\varepsilon_N^2n_N^2\le17M_0/64\)，
所以新 \(M<2M_0\)。GKS 保证 \(D\) 对非负源逐坐标不减，故新比值至少为旧比值的一半，仍发散。

这一步直接在原微观图上证明；中点已有正源后没有再次错误使用零源串联约化。但 \(\min z\) 随 \(N\) 退化，未得到统一可比源、更未得到原完整 Gaussian 源。

## 5. 下一步真正剩余的对象

第51批支付的预增量 leading 事件仍需要转为实际 thermal 响应。本批说明，选择只追踪分离簇质量会丢失可能很大的非负余项；二者不能在任意有限域上被视为等价。可行推进必须直接保留余项，或证明依赖真实源/真实域的额外估计。

完整206行[冻结证明](../work/fk-source-mass-upper-comparison-obstruction.md)、[完整独审](../msg/fk-source-mass-upper-comparison-independent-review.md)、[来源](../input/batch52-source.json)与[采用范围](../msg/review-batch52-scope.md)保持上述边界。未支付实际历史的源分离概率、四点抵消、增量内图变化、宏观正预算或原共形极限。
