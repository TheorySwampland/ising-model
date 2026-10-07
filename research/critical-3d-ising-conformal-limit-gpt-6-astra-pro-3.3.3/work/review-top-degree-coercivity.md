# 三次最高层 Schur 强制正定：完整独立审查

日期：2026-10-07。审查分支：audit_native_reflection；作者为 current-mixing 分支。此文件只写于 scratch，未修改作者稿、冻结正文、peer 或索引。

**结论：TC1–TC19 在稿件明确的有限模型、固定有限观测与相应有序极限范围内通过。未发现必须修改的数学错误。** 已独立逐式检查最高三次层下界、张量投影和覆盖概率、完整线性消元、固定耦合路径反例、全部正规序累积量系数与环带不有界性。该结论不包括完整稀疏三次投影极限、任意非线性后验、SG4b 或原临界模型非 Gaussian 共形极限。

## 0. 审查对象及直接阅读范围

| 对象 | 固定身份 | 本次范围 |
| --- | --- | --- |
| 作者 top-degree-coercivity.md | 14,703 bytes / 371 lines；SHA256 946460d967d38fef26a5f2d2a1cb8bf0a7c2caf9bc9761a77ec48b1109dddf8e；Git blob 0d4faac4f9abaabb042ddbfd07ad4f5507d2b107 | 七节全文及 TC1–TC19 全部直接读取并重建。实际路径为 audit-mixing/sparse-cubic-probe/top-degree-coercivity.md。 |
| 本 unit work/linear-plane-projection.md | SHA256 c75fb71f4946c257384f6c3c776b93c54cacfc96fe99f94472f9b983a989af40；blob 30228b0357c27b2d89bfae101f172be9f104b99b | 本次只重新直接读核 §2.2/LP10 的完整有限能量证明。 |
| 本 unit work/sparse-mask-complete-linear.md | 本地固定字节 SHA256 3136ae73105e64c16e8a10f17ad9010a63d6b462e975310b58cb3bdf4dc279b1；blob 55e1aebcdd1b824d8db30dbae972cb45411ad440 | 本次只直接读核 §2/SM11 的完整条件方差证明及相邻 finite score 接口；不把该局部阅读登记成整份 SM 连续极限重审。 |

主有限定理不依赖 LP/SM、任何场的存在、临界指数、Gaussian 假设或六点累积量上界。它只有有限 Gibbs 条件分布、Walsh 正交、有限维 Hilbert 投影与独立随机覆盖四个输入。

在完整候选形成前，本审查者与作者交流过小块 quotient 和覆盖概率。这是同项目中非作者的独立数学检查，不是盲审；先前快速反馈没有替代对本表固定字节的全文审读。全文审查后与作者交流的唯一措辞精确化是：普通二维 Riesz 协方差的应用范围取 \(1<p<2\)；环带积分发散本身对稿件所写 \(p>1\) 都成立。作者确认保持冻结正文，本文在 §7 明确这一应用范围，不将其列为阻断错误。

## 1. TC1–TC5：统一常数、边界和真正的对象

图 \(H\) 的最大度数至多 \(D\)，边耦合满足
\(0\le J_e\le J_*\)，零场自由边界。\(B\) 是任意有限确定观测集合；已先用 \(\sigma_i^2=1\) 化为不同标签的规范多线性展开。待控制的是
\[
P=P_{\le2}+\sum_{S\subset B,\ |S|=3}b_S\sigma_S,
\]
其中 \(P_{\le2}\) 的全部系数任意且无大小限制。主结论只以下面的最高层系数范数为右端：
\[
E_H P^2\ge c_3\sum_{|S|=3}b_S^2,\qquad
c_3=e^{-18DJ_*}\theta^3(1-\theta)^{3D}.
\tag{RTC1}
\]
这与同时控制线性及三次原始系数的 full Gram 下界是不同命题。

固定一个 \(I\subset B\)，使其诱导连通分量均至多三点。给定 \(I\) 外全部自旋后，不同分量之间没有 Hamiltonian 边，故其条件律是严格的有限乘积律。即使原图中有经过外部点的路径，这些点已经被给定，不会留下分量间随机耦合。

对一个大小 \(s\le3\) 的分量，内部边与通向外部的边总数不超过度数和 \(sD\)。条件 Gibbs 指数的绝对值因而不超过 \(sDJ_*\)。归一化后，相对均匀 \(2^s\) 点自旋律的密度至少
\[
e^{-2sDJ_*}\ge\gamma:=e^{-6DJ_*}.
\tag{RTC2}
\]
条件场可有任意正负号，但大小有上述统一界；证明没有错误地在有混合符号条件场时调用零场相关不等式。边界度数减少只改善该界。

实际最近邻临界盒取 \(D=6,J_*=\beta_c,\theta=1/2\)：
\[
\gamma^3=e^{-108\beta_c},\qquad
\theta^3(1-\theta)^{3D}=2^{-21}.
\]
故 TC4 的 \(2^{-21}e^{-108\beta_c}\) 正确。常数很小但与外盒、观测点数、三元组的形状、相邻与否均无关。

## 2. TC6：最高层 quotient 的强制正定正确

给定外部配置，令 \(V_{C,r}\) 是大小 \(s\) 的块 \(C\) 上 degree 至多 \(r\) 的函数空间。有限条件律全支撑，故这些空间与在均匀律下有相同的代数维数；改变内积不改变其作为自旋函数线性空间的定义。

若
\[
F_r=\sum_{A\subset C,\ |A|=r}d_A\sigma_A,
\]
则其向 \(W_{C,r}=V_{C,r}\ominus V_{C,r-1}\) 的投影范数满足
\[
\begin{aligned}
\|\operatorname{proj}_{W_{C,r}}F_r\|_{\mu_C}^2
&=\inf_{\ell\in V_{C,r-1}}\|F_r+\ell\|_{\mu_C}^2\\
&\ge\gamma\inf_{\ell\in V_{C,r-1}}\|F_r+\ell\|_{\nu_C}^2\\
&=\gamma\sum_{|A|=r}d_A^2.
\end{aligned}
\tag{RTC3}
\]
其中最后一步只用均匀 Walsh 基的不同 degree 正交性；它没有假设条件 Gibbs 律下原始单项式也正交。TC6 恰在正确的位置使用了低阶 Schur 消元。

当 \(r=0\) 时只需常数函数，其条件 \(L^2\) 范数是一；不必错误地给每个未占用块额外乘一个 \(\gamma\)。

## 3. TC7–TC10：张量次数、外部标签和随机覆盖

固定外部自旋后，总 Hilbert 空间是全部小块条件空间的张量积。次数分配
\(\mathbf r=(r_1,\ldots,r_m)\) 满足总和三，给出子空间
\(\bigotimes_jW_{C_j,r_j}\)。不同分配至少在一个块上具有不同且正交的局部 degree 层，故总子空间正交。

检查一个条件化后的单项式，其留在 \(I\) 内的块次数为 \(s_j\)，总和不超过三：

- 若它原来是低于三次的项，或者原三元组有至少一个标签落在 \(I\) 外，则 \(\sum_js_j<3\)。对于任意总和三的 \(\mathbf r\)，总有某块 \(r_j>s_j\)，所以投影为零。
- 若它是完整留在 \(I\) 的三元组，则 \(\sum_js_j=3\)。对总和三的分配，只有 \(\mathbf r=\mathbf s\) 可能留下贡献。其最高层系数仍恰为原先确定的 \(b_S\)。

外部给定后，被杀掉的低阶项可以带有依赖外部自旋的系数；次数论证仍逐外部配置有效。它不需要这些系数的符号或范数条件。

对固定分配，活跃块不超过三个。其 projected Gram 是相应局部 quotient Gram 的 Kronecker 积，所以由 RTC3 至少为 \(\gamma^kI\)，其中 \(k\le3\)。因 \(0<\gamma\le1\)，它进一步至少为 \(\gamma^3I\)。将正交分配相加，得到逐外部配置的
\[
E_H[P^2\mid\sigma_{I^c}]
\ge\gamma^3\sum_{S\subset I,\ |S|=3}b_S^2.
\tag{RTC4}
\]
此处没有把总体 \(L^2\) 范数拆成不正交的原始单项式范数之和。

辅助选点在 \(B\) 内以概率 \(\theta\) 独立进行，并与自旋无关。丢弃所有超过三点的被选连通分量后所得 \(I\) 符合前述结构。对任何固定三元组 \(S\)，事件
\[
S\text{ 全被选中},\qquad N_B(S)\setminus S\text{ 全未被选中}
\]
使接触 \(S\) 的所有被选连通分量都包含于 \(S\)。即使 \(S\) 的三个顶点彼此不连通，这一充分事件也完全有效。其概率为
\[
\theta^3(1-\theta)^{|N_B(S)\setminus S|}
\ge\theta^3(1-\theta)^{3D}.
\tag{RTC5}
\]
这里只需要抑制 \(B\) 中的其他观测邻点；不在 \(B\) 的点永不参加辅助选点，而且已在块条件化时被给定。

先对真正 Ising 外部自旋积分，再对独立辅助选择积分，RTC4 左侧始终是同一个 \(E_HP^2\)。利用 RTC5 得到 TC3。没有对每个三元组分别更换左端分布，也没有把一组不相容的条件方差下界错误相加。

## 4. 体积、mask 和次数范围

有限 \(B\) 及固定多项式系数时，TC3 只含有限个自旋矩。将自由外盒穷尽至 prescribed infinite critical free state，逐矩极限保留同一常数。因此本文的无限态使用合法，且不要求对整片无限随机集合一次使用有限集 DLR。

在 sparse observation 应用中，正确次序是每个固定 mesh、固定有限观测范围先完成上述外体积极限；随后才允许观测集合随 mesh 变化。主定理不自动供给相关投影核的这个后续 mesh 极限。

若真实 mask 与自旋独立，而且多项式系数是完整 mask 的函数，则逐固定 mask 应用同一界再平均是合法的。这已覆盖全部 mask-adaptive 系数，而不是仅逐点加权的简单试探类。另需保留作者的限制：系数不能再依赖所观测的自旋取值；否则表达式已不属于所声明的固定最高次数线性特征空间。辅助小块 cover 是证明装置，不是更改真实观测实验。

TC3 控制最高 degree 三的全部不同标签单项式，允许它们彼此相邻；没有正物理距离前提。它不控制任意次数，不识别任意非线性预测器，也没有把最高层 Schur 正定性提升成 full raw Gram 正定性。

## 5. TC11–TC14：完整线性消元与实际 residual score

零场下线性和三次特征都 centered。有限 Ising 律全支撑，所以不同线性单项式独立，\(G_B\) 可逆。对于实际临界最近邻观测，LP10/SM11 还直接给
\[
G_B\succeq\frac12\operatorname{sech}^2(6\beta_c)I.
\tag{RTC6}
\]
本次已重读其完整条件方差证明：给定一个棋盘颜色外的所有自旋，未给定的同色点相互无边，条件独立且各自方差至少 \(\operatorname{sech}^2(6\beta_c)\)。分别取两个颜色的界后相加，再除以二即可。该输入只用于额外的线性逆界，不是 TC3 的前提。

令整个 odd raw Gram 为
\[
\mathsf G=\begin{pmatrix}G&K\\K^T&H\end{pmatrix},
\qquad \mathsf S=H-K^TG^{-1}K.
\]
对任意 cubic vector \(b\)，
\[
\inf_a E(a^T\sigma+b^TT)^2=b^T\mathsf S b.
\]
TC3 对所有 \(a\) 同时成立，所以
\[
\mathsf S\succeq c_3 I.
\tag{RTC7}
\]
这是真正消去**整个**观测线性空间后的 Schur 补，不是只消去三个同 triple 标签的 linear contraction。

对 square-integrable centered 目标 \(X\)，写
\(F=E[X\sigma]\)、\(A=E[XT]\) 和 \(d=A-K^TG^{-1}F\)。
将 trial cubic coefficient 固定为 \(t\) 后，最优 linear coefficient 正是 \(G^{-1}(F-Kt)\)。代回其 score 得
\[
2E(XP_t)-EP_t^2
=F^TG^{-1}F+2d^Tt-t^T\mathsf S t.
\]
因此最优 cubic coefficient 为 \(\mathsf S^{-1}d\)，完整 projection energy 和差额分别为
\[
\mathcal Q_{\le3}=F^TG^{-1}F+d^T\mathsf S^{-1}d,
\]
\[
\mathcal Q_{\le3}-[2E(XP_t)-EP_t^2]
=(d-\mathsf S t)^T\mathsf S^{-1}(d-\mathsf S t)
\le c_3^{-1}\|d-\mathsf S t\|^2.
\tag{RTC8}
\]
TC13–TC14 的全部符号、线性调整、二次项及常数方向正确。其有效价值是把任意 cubic trial 与完整 finite optimum 的能量差控制到一个有限原始残差向量；它仍没有证明该残差在 mesh 极限下趋零。

## 6. TC15–TC16：full raw Gram 反例的确切范围

固定正耦合 \(K\)，取自由路径 \(0,\ldots,2m\)，并令 \(t=\tanh K\)。
自旋与 \((\sigma_0,\tau_1,\ldots,\tau_{2m})\) 的变换一一对应，其中
\(\tau_j=\sigma_{j-1}\sigma_j\)。Gibbs 能量变成
\(K\sum_j\tau_j\)，故 \(\sigma_0\) 独立均匀，所有边变量独立且均值 \(t\)。

稿件的多项式满足
\[
P_m=\sigma_0\left(m^{-1}\sum_{j=1}^m\tau_{2j}-t\right).
\]
每个 cubic label set 为 \(\{0,2j-1,2j\}\)，其中三个标签不同，不存在使用 \(\sigma_0^2=1\) 后降阶而遗漏收集系数的问题。于是
\[
EP_m^2=\frac{1-t^2}{m},\qquad
\|a\|_2^2=t^2,\qquad \|b\|_2^2=\frac1m.
\tag{RTC9}
\]
其 full coefficient Rayleigh ratio 是
\((1-t^2)/(mt^2+1)\)，趋零。图始终连通、度数至多二、所有耦合等于同一个不随 \(m\) 变化的正数。因此它足以反驳一般 bounded-degree、bounded-coupling 有限模型中的统一 full raw Gram 下界。

但 RTC9 与 RTC1 完全相容；最高层系数范数本身也以 \(m^{-1}\) 缩小。即使分别知道 \(G\succeq c_1I\) 和 \(\mathsf S\succeq c_3I\)，也不能无条件推出原始整块 \(\mathsf G\succeq cI\)：完成平方中的线性平移量 \(G^{-1}Kb\) 需要另一个统一算子预算。

这条路径不是整个三维临界格点态的 marginal。作者没有把它当成 actual 3D critical full Gram 失败或任何临界标度反例，本审查也不作这种扩大。

## 7. TC17–TC19：正规序恒等式和不有界 contraction

定义 \(\zeta_{ijk}\) 时三个内部标签不同。减掉的三个 contraction 都是线性特征，故这是 cubic generators 对已包含的 linear span 的一个可逆剪切变换；Schur 补及完全消元后的 residual 不变。它没有使 \(\zeta\) 自动与全部线性特征正交。

对四个 centered 变量，四累积量定义正好给
\[
E[X\zeta_{ijk}]=\kappa_4(X,\sigma_i,\sigma_j,\sigma_k),
\]
\[
E[\sigma_\ell\zeta_{ijk}]
=\kappa_4(\sigma_\ell,\sigma_i,\sigma_j,\sigma_k).
\tag{RTC10}
\]
即使 \(\ell\) 与 triple 内某标签相同，也应按 labelled cumulants 保留重复标签；恒等式依然成立。

对两个各有三标签的 triple，以 labelled partitions 展开六点矩。因为整体律 spin-flip symmetric，奇数块累积量消失，只剩分区类型六、四加二、二加二加二。逐项计数如下：

| 类型 | 原六点矩项数 | 两侧正规序扣除的影响 | 剩余 |
| --- | --- | --- | --- |
| 三个二点 pairing | 15 | 对具有一条 A 内边、一条 B 内边、一条 cross 边的每个 pairing：原系数一，两个一次扣除各减一，双扣除乘积加一；合计零 | 6 个全部 cross 的双射 pairing |
| 四点 cumulant 乘二点 covariance | 15 | 6 个 internal 二点 pair 各恰被相应一侧扣除一次 | 9 个 cross 二点 pair |
| 六点 cumulant | 1 | 低阶扣除不产生同阶 cumulant | \(U_6(A,B)\) |

因此 TC19 的六个 cross Wick 项、九个 \(G_{ij}U_4(A\setminus i,B\setminus j)\) 项和一个 \(U_6(A,B)\) 全部正确。两个 triple 之间有重合格点时，仍应保留六个 labelled 位置再评价同一自旋；组合计数没有改变。本文未加入 \(U_6\) 的任何符号断言。

环带论证也成立。令 \(\mathcal H=L^2(\rho(z)\,dz)\)，在 \(\rho\) 有正下界的一个固定小圆盘中，取
\[
k_\epsilon(z,y)=|z-y|^{-p}
\mathbf1_{\{\epsilon<|z-y|<r_0\}}
\]
并附加固定紧支撑。其平方范数从下方控制
\[
c\int_\epsilon^{r_0}r^{1-2p}\,dr\longrightarrow\infty
\quad(p>1).
\tag{RTC11}
\]
用 \(\|k_\epsilon\|_{\mathcal H^{\otimes2}}\) 归一化后，其与未截断 kernel 的 contraction 对硬环带恰等于该范数，故在单位球上不有界。用 \(0\le w_\epsilon\le1\) 的光滑环带代替指标时，\(\int w_\epsilon k^2\ge\int w_\epsilon^2 k^2\)，保留同样发散下界。所有固定正 \(\epsilon\) 的测试核都可以光滑并离开对角。

应用为不需额外对角延拓的二维 Riesz 协方差时，取目标通常使用的 \(1<p<2\)。RTC11 的积分发散陈述则按原稿对所有 \(p>1\) 成立。不能把后一句误读成本文构造了任意 \(p\ge2\) 的普通正 Riesz 协方差积分核。

这一不有界性否定的是省略内部 contraction 控制、直接把 raw sixth moment 当作 \(\mathcal H^{\otimes3}\) 上有界 Gram 算子的步骤；它没有证明实际 normal-ordered Ising 六点核不有界。对于后者，TC19 中有符号的 \(U_4,U_6\)、对角重合和 linear Schur 校正都仍需要实际估计。仅有 entrywise moment 上界，也不能作为任意 signed cubic tensor 的 PSD 算子上界。

## 8. 通过的结果和未通过为“已证”的外推

本审查通过以下完整闭合链：

1. 任意有限 degree-bound Ising 图、任意观测子集及任意 lower-degree cancellation 下，最高三次层满足 TC3 的统一系数下界。
2. 固定有限观测的自由外盒极限合法；独立 mask 下可允许依赖完整 mask 的全部 polynomial 系数。
3. 消去全部 observed linear features 后，cubic Schur 补至少为 \(c_3I\)，并有 TC13–TC14 的完整 finite residual-score 接口。
4. 固定耦合 connected path 严格否定更强的 full raw coefficient Gram 下界，其范围没有被扩大到三维临界模型。
5. 正规序 cumulant 恒等式和 raw internal contraction 的局部不有界性均正确，但后者仍是方法边界。

**需要数学修复的项目：无。** 需要继续保留的未证项目是 TC18–TC19 的 normal-ordered connected kernel 预算、随机 mask 对角与近对角 quadrature、整块线性 Schur 校正和相应 continuum normal equation 的实际逼近。TC3 是其中一个稳定性输入，不是这些极限步骤的替代证明，也没有单独关闭完整非线性预测、SG4b、F 或 SCT。


## 9. 本 unit 采纳记录

Root 已全文读取固定作者稿及本独审，并采纳为 [TC 正文](top-degree-coercivity.md)。TC1–TC19、全部证明和范围均未修改；采用时只将 scratch 候选状态改为已完成独审，链接伴随的实际三维临界反例 RG，并更新末尾审查进度。上表的 SHA 与 blob 标识原始冻结作者稿，不能误认为采用后正文的哈希。

本次同批 [RG](critical-plane-raw-gram.md) 及其[独审](review-critical-plane-raw-gram.md)将 raw Gram 退化另行证明在实际临界三维模型及原稀疏实验中。RG 不是把 TC 的路径例子解释为该模型的边缘律；它没有改动 TC 的有限定理，也不改变本审查针对原稿的结论。
