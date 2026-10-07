# 紧支撑四点探测器的独立复核

日期：2026-10-07。复核对象：[compact-detector.md](compact-detector.md)。复核者独立于主稿作者；本次不改其他 unit，不重复旧有限检查，不发布论坛消息或提交。

**结论：Theorem 1、固定紧支撑半空间探测器、实际边界投影恒等式及全部子列量词均通过。** 所有非零非负实 Schwartz 四测试族都能检测本类中每个非高斯极限，关键是分离四点密度的解析性、非负性和全局无接触。该结论不要求选测试函数时预先知道极限，也不要求支撑互不相交。它仍不提供任何实际临界非高斯正下界。

唯一修改是方向性的表述澄清：原文未限定方向的“无普适定量比较”应避免掩盖已有的一侧比较。现在写明
\[
 d_0(P)\le C_0^4d(P)
 \tag{R1}
\]
由 \(h_0\le C_0h_*\) 及正四点测度立即成立；本次解析性论证没有给出 Gaussian 极限附近的统一反向估计 \(d(P)\le Cd_0(P)\)。这不影响任何主定理。

## 1. 分离解析性和去接触的接口

[rotation-audit.md](rotation-audit.md) §5 证明实际同一极限 \(P\) 的全部分离矩有实解析代表，其中包括投影重合处的传播。四点函数在分离区域满足
\[
 q_P(x_1,x_2,x_3,x_4)
   =\sum_{\pi\in\operatorname{Pair}(4)}
      \prod_{\{i,j\}\in\pi}k_P(x_i-x_j)
       -s_{4,P}(x_1,x_2,x_3,x_4).
 \tag{R2}
\]
每项在 \(\operatorname{Conf}_4\) 上实解析，故 \(q_P\) 实解析。[schwinger-measure.md](schwinger-measure.md) 已独立证明
\[
 \mathsf Q_{4,P}=q_P(\mathbf x)\,d\mathbf x\ge0
 \quad\text{在整个 }(\mathbb R^3)^4,
 \tag{R3}
\]
以及
\[
 \mathsf Q_{4,P}=0\quad\Longleftrightarrow\quad P\text{ Gaussian}.
 \tag{R4}
\]
(R4) 的旧 literal ADC 全阶比较依赖在提交前被撤回；现使用 [gaussian-detection-repair.md](gaussian-detection-repair.md) 及其独立复核中的正源 Lee–Yang、正包络混合矩与矩确定性替代。第四检测等价不是一般随机场仅凭四阶矩作出的结论，其余解析几何和尺度论证不变。

全局绝对连续性确实不可省略：若只知道 \(q_P\) 在分离区域为零，原则上仍可能有对角上的连通测度。这里 (R3) 已排除该可能；\(\operatorname{Conf}_4\) 的补集是有限个余维 3 的配对对角，其 Lebesgue 测度为零。因此
\[
 q_P\equiv0\text{ 于 }\operatorname{Conf}_4
 \quad\Longleftrightarrow\quad
 \mathsf Q_{4,P}=0.
 \tag{R5}
\]
非负测度给解析代表的几乎处处非负；若代表在分离点为负，连续性会产生有正 Lebesgue 体积的负邻域，与 (R3) 矛盾。因此 \(q_P\ge0\) 在整个分离区域逐点成立。

本结论只需要既有的第四接触移除，不以新 [contact-removal.md](contact-removal.md) 的所有高阶结果为额外前提。该新稿与接口一致，但不是必须再接受的独立假设。

## 2. 构形空间连通性与固定正测试

\(\operatorname{Conf}_4(\mathbb R^3)\) 是开集且路径连通。一个明确构造如下。给两组标记构形 \(\mathbf a,\mathbf b\)，选择四个互异辅助点，均避开所有 \(a_i,b_i\)。先逐个把 \(a_i\) 移到辅助点，再逐个移到 \(b_i\)。每次只需要在 \(\mathbb R^3\) 去掉有限个固定点后连接两个不同的空闲端点；这仍是路径连通的。因此各阶段均能避免碰撞，标记也未被置换。

实解析函数在连通开集上的恒等定理给：若 \(q_P\) 在一个非空开子集上为零，则它在整个 \(\operatorname{Conf}_4\) 为零。由 (R3)—(R5)，若 \(P\) 非 Gaussian，\(q_P\) 在任何非空分离开集内都有严格正点。

现固定四个非零、非负实 Schwartz 函数 \(f_i\)。连续性给各自的严格正开球 \(B_i\)。可以逐次选 \(x_i\in B_i\)，使它们互异，因为每一步只排除有限个点；再缩小各球，得到互相分离的小球 \(B'_i\Subset B_i\)。因此
\[
 \prod_i B_i\cap\operatorname{Conf}_4
\]
是非空开集，即使原支撑完全相同也如此。

若 \(P\) 非 Gaussian，选其中一个 \(q_P>0\) 的点。连续性进一步给一个小产品邻域，其中 \(q_P\ge\varepsilon>0\)、各 \(f_i\ge a_i>0\)。所以
\[
 \begin{split}
 -\kappa_{4,P}(X(f_1),X(f_2),X(f_3),X(f_4))
 &=\int q_P(\mathbf x)\prod_i f_i(x_i)\,d\mathbf x\\
 &>0.
 \end{split}
 \tag{R6}
\]
正测试张量是 Schwartz 函数，正温和测度 (R3) 的配对有限；也可直接用已证 Schwartz 矩界。没有可疑的非绝对收敛或无穷远取消。Gaussian 反方向直接由第四累积量为零。

此证明逐个适用于每个 \(P\)，但同一测试族从头到尾固定，所以量词为
\[
 \forall(f_1,\ldots,f_4)\ 
 \forall P\in\mathcal K:\quad
 [P\text{ 非 Gaussian}\Longleftrightarrow (R6)>0].
 \tag{R7}
\]
它不是先选 \(P\) 再寻找适配探测器。非负性必须保留；任意带符号测试有积分抵消，不能继承此等价。

更不能把 (R6) 限制成某个低维点构形上的结论。平滑重复测试 \(h,h,\theta h,\theta h\) 仍在四个独立积分变量上取值；它没有强制 \(x_1=x_2\)、\(x_3=x_4\) 或 \(x_3=\theta x_1\)。所以主稿对称点构形的保留说明是必要且准确的。

## 3. 紧支撑半空间函数与实际投影

主稿的
\[
 h_0(x)=\exp[-(1-16|x-e_0|^2)^{-1}]
 \quad\text{在 }|x-e_0|<1/4,
\]
并在闭球外置零，是标准平坦边界 bump。其零延拓属于 \(C_c^\infty\)，非负且非零；闭支撑上 \(x_0\ge3/4\)，与镜面有严格距离。反射函数 \(\theta h_0\) 具有同样性质。因此 (R7) 准确适用于两个重复半空间函数。

对每个固定 \(L\)，
\[
 M_{0,L}=\Gamma_L^{-1}\sum_xh_0(x/L)\sigma_x
\]
是原临界态中的有限正权自旋和，支持在原生正半空间。其支撑随 \(L\) 增长，但每个投影公式均是在该固定 \(L\) 上使用。令 \(B=\{x_0=0\}\)、\(H_L=\mathbb E[M_{0,L}^2\mid\sigma_B]\)、\(V_L=\mathbb E M_{0,L}^2\)。已核准的整个半空间条件因子化给
\[
 \mathbb E[M_{0,L}^2(\theta M_{0,L})^2]
       =\mathbb E H_L^2.
\]
零场自旋反演使 \(M_{0,L}\) 中心化，反射使两侧二阶矩同为 \(V_L\)。直接减去三个 Wick 项得到
\[
 \begin{split}
 -\kappa_4(M_{0,L},M_{0,L},\theta M_{0,L},\theta M_{0,L})
 &=2r_{0,L}^2-
       \bigl(\mathbb EH_L^2-V_L^2\bigr)\\
 &=2r_{0,L}^2-Q_{0,L}.
 \end{split}
 \tag{R8}
\]
非负性来自正系数展开的 Lebowitz 四点不等式；一般条件期望的 Jensen 不等式本身不提供这个方向。没有定义任何连续场边界迹或连续条件自旋。

在与 \(h_*\) 一致的坐标记法下，\(h_*\) 在 \(\operatorname{supp}h_0\) 上严格正且连续。故
\[
 C_0=\sup_{x\in\operatorname{supp}h_0}{h_0(x)\over h_*(x)}<\infty,
\]
并有 \(h_0\le C_0h_*\)、\(\theta h_0\le C_0\theta h_*\)。用 (R3) 的正性逐槽比较即得 (R1)。此处不需要旋转或解析性。反向比较因 \(h_0\) 的紧支撑并不能由点态支配获得，本次审查也没有证明其 Gaussian 附近的统一常数。

## 4. 全部子列量词

记 \(d_{0,L}\) 为 (R8)，\(d_0(P)\) 为四个固定测试的极限累积量。统一高阶矩界使这些第四混合矩一致可积；二阶乘积同样连续。因此任何场律子列收敛都满足
\[
 \Psi_{L_j}\Rightarrow P
 \quad\Longrightarrow\quad d_{0,L_j}\to d_0(P).
 \tag{R9}
\]
同样，\(P\mapsto d_0(P)\) 在已建立的紧极限类 \(\mathcal K\) 上连续。其非负性和由固定测试矩界给出的有限统一上界，也适用于整个实际序列。

可以不用抽象“连续像”简写而直接验证主稿的极值等式：任何实现 \(P\in\mathcal K\) 的子列在 (R9) 下给一个标量聚点 \(d_0(P)\)。反过来，对实现标量 \(\liminf\) 或 \(\limsup\) 的尺度子列，场紧性给进一步律收敛子列，而已有的标量极限不变；故它等于某个实际 \(d_0(P)\)。所以
\[
 \liminf_L d_{0,L}=\min_{\mathcal K}d_0,\qquad
 \limsup_L d_{0,L}=\max_{\mathcal K}d_0.
 \tag{R10}
\]
配合逐个极限的严格判据 (R7)，准确得到：

* \(\limsup d_{0,L}>0\) 当且仅当至少一个极限非 Gaussian；
* \(\liminf d_{0,L}>0\) 当且仅当所有极限非 Gaussian；
* \(d_{0,L}\to0\) 当且仅当所有极限 Gaussian。

第二项的正统一下界使用紧性：一族处处正但不紧的连续函数值不保证其下确界正。这里 \(\mathcal K\) 的紧性以及 (R9) 已满足所需条件。也可等价说 \(\liminf d_{0,L}=0\) 当且仅当至少一个 Gaussian 极限存在。不存在把“某个极限”和“全部极限”混用的问题。

这些等式对任何一个预先固定的正四测试族同样成立，因而主稿的推广量词也通过。公式中没有 \(r_{0,L}^{-1}\)，白噪声极限无任何分母障碍。

## 5. 六项计数和正则尺度兼容性

令 \(T_{0,L}=M_{0,L}+\theta M_{0,L}\)。第四累积量的多线性展开有 \(2^4\) 项；每项的负号版本都非负。选取两个槽用 \(M_{0,L}\)、另外两个用其反射，共有 \(\binom42=6\) 项，每项相同，故
\[
 -\kappa_4(T_{0,L})\ge6d_{0,L}.
 \tag{R11}
\]
该计数正确，也未使用虚假的第四亏损 Gram 正半定性。

[block-correlation.md](block-correlation.md) 的既有定理允许预先固定的任意有限非零正 Schwartz 测试族，包括 \(h_0,\theta h_0\)。它在一个共同无界正则尺度集上给 \(r_{0,L}\ge b>0\)。若新估计
\[
 Q_{0,L}\le2(1-\eta)r_{0,L}^2,\qquad\eta>0
\]
在该集合的无界子集成立，则
\[
 d_{0,L}\ge2\eta b^2>0
\]
在同一无界子集成立，场紧性与 (R9) 确实给一个非 Gaussian 极限。估计若只在另一个未知是否相交的尺度集上成立，不能这样组合；主稿写的是原共同正则尺度序列的无界子集，因而兼容性没有丢失。

上述严格投影亏损依旧未证。审查通过的是固定几何的检测定理和尺度归约，不能把它写成已经产生非 Gaussian 极限。
