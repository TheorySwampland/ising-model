# 独立审查：四点 cumulant 矩阵、双 pin Schur 补和树 Gram 公式

日期：2026-10-06。审查者：normalization 分支。被审稿：`/workspace/scratch/721cd34a7607/batch10-law-flow-matrix-fourth-cumulant-checkpoint.md`，完整读取并核对其 SHA-256 为 `bb70d245c7e3fdfb5383aabde8fb65df0473e9e72497508a80a2411ab15f6b97`。本 review 没有修改被审稿。

## 审查结论

**通过其已经声明的有限图结构结论。** 没有发现 Schur 系数、边界分类、树 attachment 或 disagreement-domain 反例中的错误。不批准把一般有限图矩阵 PSD 当作已证输入；原稿已将其保持为本 checkpoint 未解候选。该稿的矩阵 PSD 和本分支的一腿逐项 cone 是不同命题，不能相互替换。

## 1. 双 pin 恒等式和 Schur 系数

以原稿的 \(g=G_{ab}\)、\(u_i=G_{ia}\)、\(v_i=G_{ib}\) 和 \(M_{ij}=G_{ijab}\) 记号，直接用 pin 指示函数得到全部 (2.1)，包括 \(i=j\)：条件二阶矩此时精确为 1。

源点块和交叉块分别为

\[
A=2g\begin{pmatrix}1&g\\g&1\end{pmatrix},\qquad
B=2g\begin{pmatrix}u&v\end{pmatrix}.
\]

当 \(0<g<1\)，

\[
BA^{-1}B^T=
\frac{2g}{1-g^2}\big(uu^T+vv^T-g(uv^T+vu^T)\big).
\]

独立展开条件协方差之差后，\((1-g^2)(C^--C^+)/2\) 的四类系数为

| 项 | 系数 |
|---|---:|
| \(G_{ij}\) | \(g\) |
| \(M_{ij}\) | \(-1\) |
| \(u_i u_j+v_i v_j\) | \(-2g/(1-g^2)\) |
| \(u_i v_j+v_i u_j\) | \((1+g^2)/(1-g^2)\) |

这与 \(D^{ab}_{WW}-BA^{-1}B^T\) 逐项一致，故 (2.3) 的正系数 \((1-g^2)/2\) 正确，(2.4) 的 Loewner 方向也正确。空集 \(W\) 的情形就是一个空 Schur 补，不例外。

## 2. 边界和“任意场”全称等价

* \(a=b\)：直接的二元自旋代数给 \(D^{aa}=2G_{\cdot a}G_{\cdot a}^T\)，无需 Schur 补。
* \(a\ne b\)、\(g=0\)：在非负有限耦合图上，同一正耦合分量内的两点相关严格为正。因此这里两个 marks 属于不同独立分量。四个参数至少分裂成两个独立非空组，联合四阶 cumulant 为零。原稿正确地在 §1 单独处理，未在 (2.3) 中除以零。
* \(g=1\)：对不同 marks 和全部有限耦合，全支撑保证 \(\mathbb P(\sigma_a\ne\sigma_b)>0\)，所以不会发生。原稿没有声称覆盖无限耦合或硬 pin 作为原图耦合的极限。

全称逆向构造 (3.2) 也正确：给定有限场 \(H_i\ge|h_i|\)，增添边权 \((H_i+h_i)/2\)、\((H_i-h_i)/2\) 都非负；再添任意固定有限 \(J_{ab}>0\) 确保增广零场图满足 \(0<g<1\)。即使所有增添的源到旧顶点耦合都为零，也有标记间正边，故不会退化。边 \(ab\) 在每种 pin 下是常数，删除 pins 后的协方差确为旧模型在 \(h\)、\(H\) 下的协方差。由此得到的是**全图、所有有限场、所有有符号测试向量**的全称等价，而不是单个图在某个源下的局部等价；原稿准确区分了两者。

## 3. 树 Gram 公式覆盖所有指标情形

树上根自旋和独立边变量的表示直接证明路径乘积 (4.3)。对固定标记路径 \(P=[a,b]\)，分支只通过一个 attachment 顶点与 \(P\) 相接，所以条件均值是 \(G_{i,\pi(i)}\sigma_{\pi(i)}\)。

当 \(\pi(i)=\pi(j)=u\)，同一个分支内的两个点不必条件独立，但它们的条件乘积均值对根符号不变，所以仍为常数 \(G_{ij}\)。这足以让 \(G_{ijab}-G_{ij}G_{ab}\) 消失，不需要把 \(G_{ij}\) 错写成 \(G_{iu}G_{ju}\)。原稿没有犯这种错误。

当 attachments 不同，将次序写成 \(a,u,v,b\)，令 \(A=G_{iu},B=G_{jv},r=G_{au},s=G_{uv},t=G_{vb}\)。四项的独立复算是

\[
G_{ij}G_{ab}=ABrt\,s^2,\quad
G_{ia}G_{jb}=ABrt,\quad
G_{ib}G_{ja}=ABrt\,s^2,\quad
G_{ijab}=ABrt.
\]

故 \(D_{ij}^{ab}=2ABrt\,s^2=2G_{ab}ABG_{uv}\)，与原稿相符。

重复 \(i=j\) 属于第一个 attachment 情形，得 \(D_{ii}^{ab}=2G_{ia}G_{ib}\)；\(i=a\)、\(i=b\)、\(j=a\)、\(j=b\) 分别让某些空路径乘积为 1，以上公式仍正确。\(i\) 或 \(j\) 本身就是 attachment 点也不改变证明。零耦合边先删除；标记分量之外的行列由独立性为零，Gram 矩阵在这些行补零即可。标记不同但不连通的情形已由 §1 处理。因此 (4.2) 是对完整有限树问题的证明，不遗漏重复或支路情形。

## 4. replica-domain 反例只否定所指的证明步骤

双副本映射 \((\sigma,\tau)\leftrightarrow(A,s_A,t_{V\setminus A})\) 是双射，所以 (5.2) 的权重没有缺少额外的二次幂因子。独立的 disagreement 自旋是零场，且

\[
\operatorname{Cov}_h(\sigma)=\tfrac12\mathbb E[(\sigma-\tau)(\sigma-\tau)^T]
=2\mathbb E_h[G_{V\setminus A}^{(2J)}].
\]

嵌入为全空间矩阵后，扩大 disagreement 域从 \(\{2\}\) 到 \(\{1,2\}\) 的差为 \(\begin{psmallmatrix}1&r\\r&0\end{psmallmatrix}\)，行列式 \(-r^2<0\)。因此“域的随机包含比较 + 被积核逐域 Loewner 单调”这一直接路线确实失效。原稿没有由此断言真实特殊混合权重的协方差比较为假，scope 正确。

## 5. 与 Gaussian 有符号梯度声明的关系

若一般 \(D^{ab}\succeq0\) 将来得到证明，对非负源权 \(w_a w_b\) 求和后仍 PSD。因此对任意实梯度权 \(r\)，

\[
\operatorname{cum}(r\cdot\sigma,r\cdot\sigma,w\cdot\sigma,w\cdot\sigma)
=-\sum_{a,b}w_aw_b\,r^TD^{ab}r\le0.
\]

将此变为 \(\operatorname{Cov}((r\cdot\sigma)^2,(w\cdot\sigma)^2)\le0\) 还需要 \(\operatorname{Cov}(r\cdot\sigma,w\cdot\sigma)=0\)，否则有额外非负的 \(2\operatorname{Cov}(r\cdot\sigma,w\cdot\sigma)^2\)。伴随热流稿的居中 Gaussian 偶源与奇梯度由坐标反射确实满足这个条件，因此 matrix 稿引用该具体情形是正确的。此论证不支持任意未居中源的同样 covariance 结论。

即使得到该负号，Binder 方程还有正项 \(4c_N B_N\)；原稿明确没有声称得到 Binder 单调性或全序列收敛。审查批准保留这条条件性的后果，不批准把候选前提升级为定理。
