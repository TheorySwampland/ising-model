# 实际局部条件创新与三通道 OS Schur 余量：短探查

日期：2026-10-07，Ising 3.3.3。SP1–SP18 已通过[完整非作者审查](review-local-innovation-schur-gap.md)，承接[已发布的实际 Gram 结果 GR](actual-bond-gram-residual.md)。冻结作者对象、固定来源及采用时的文字调整见审查记录；原临界 Ising 共形极限及 GR 谱余量非零性仍未证明。

## 0. 结论与来源范围

本次得到一个完全在原最近邻临界 Ising 态中的精确结论：**同一个六顶点局部条件投影，其三通道普通条件协方差逐外部配置统一正定，但这三个条件创新在原生 OS 空间及整个联合谱中全为零。** 因而，通常由有限能量提取出的那一项正定性不能在 GR 的 Schur 余量中留下正谱质量。

条件均值仍代表原来的三个 OS 向量。将 seed 向正法向移一格后，条件均值的矩阵谱恰为原矩阵谱乘以 \(\lambda^2\)，Schur 余量也恰乘以 \(\lambda^2\)。在低能窗口 \(\lambda\) 接近一的区域，这既没有损失也没有改善要证明的余量。这里不是一个辅助场反例；所有随机变量及条件分布均为实际 Ising 自旋函数。

这只排除把**所构造的局部条件方差项**直接提升成 OS 正项的步骤。它不证明 \(\mu_*=0\)，不证明原始有限键源证书失败，也不排除将来使用 DLR、有限能量和额外长程估计证明一个正余量。本文的新局部创新一般不是纯最近邻键线性源；不得据此宣称已找到了纯键源空间中的非零 OS 核向量。

固定来源如下。作者取回的 peer 对象均已核对 Git blob 与完整字节；[伴随审查](review-local-innovation-schur-gap.md)保存可定位的固定来源、实际读取范围及 GR 后继发布身份。表中本地冻结 GR 是本次推导的历史起点，其数学内容已原样通过独审。

| 来源 | 固定 commit | Git blob | 本次实际范围 |
| --- | --- | --- | --- |
| 3.3.4 work/contact-law-control.md | 51ea0d8c3636658305fb05c16408190c48a5e922 | ec5d3a76d16888a135f585f53540df350906e17b | 主稿 517 行全文读取；本次新推导直接使用并重建 CL9–CL20 的有限块条件化及 CL33–CL35 的原位 OS null 机制。CL1–CL41/CL38a 的其余结论是已读背景，不用于推出新的原始谱下界。 |
| 3.3.4 work/review-contact-law-control.md | 同上 | 7501820d5ef98b3403c8013460d95665e2ae3671 | review 215 行全文读取；不以其 passed 标签替代主证明。 |
| 3.3.4 input/batch-9-sources.json | 同上 | 862d115b96b94428ba87c957d103c0dba3070c81 | 固定来源清单存档；未逐项追读它列出的其他支线。 |
| 本 unit work/even-sector-spectral-certificate.md | c3f887a7934a827d2c85c051f08d11357a605a7a | ca8a8764cc94f48bd1d0d29e3d53e33605649809 | 沿用已直接审查的实际原生 \(\mathcal H_\theta,T,U\) 与模型约定；三个 centered seed 按 GR 及下文 SP 定义。 |
| 同一任务冻结 GR scratch | 本地冻结对象 | f533bea290cec85c8cbdecc41d42562e21f34a0a | SHA256 c975559f7830f3a968953cb9d65d4311c73ca84284964b65c9738f70fcf88086；只沿用定义，正文不改。 |

CL 关于确定强度白噪声、全实尺度强 Schwartz 对偶收敛、已有磁场 law 的联合独立性及 square-UI 等价，均有明确范围；本文不重新认领这些结果。新证明不需要 HQ、已存在的磁场 law、固定幂次 F、完整 OPE、旋转张量场或高阶 spectator 比较。全局 OS 算子输入沿用前述已审来源，本文也没有再次从头重证整个原生转移构造。

## 1. 同一实际模型、原生半空间和五条物理边

取零外场、无限体积自由、最近邻临界 Ising 态。法向坐标记作 \(t\)，切向坐标为 \(z=(z_1,z_2)\)，反射为
\[
\theta(t,z)=(-t,z),\qquad
\langle F,H\rangle_\theta
=\mathbb E[(\theta\overline F)H].
\]
所有下文局部代表元均严格支撑于 \(t\ge1\)。在其 OS 完备化内，\(0\le T\le I\) 是向正法向一步转移，\(U_z\) 为可逆切向平移，彼此交换。联合谱记 \(\mathsf E(d\lambda,dp)\)，其中
\((\lambda,p)\in[0,1]\times\mathbb T^2\)。

GR seed 位于 \(o_1=(1,0,0)\)。本节先整体向正法向移一格，记
\[
o=(2,0,0),\qquad v'_i=T v_i,\qquad
v=(q,s,b_0).
\tag{SP1}
\]
在随机变量层面这是实际平移，不是引入另一个 OS 空间。

令 \(g=G(e_0)=G(e_1)=G(e_2)\)。用实际 centered 键定义
\[
k_i'=\frac12\{\sigma_o\sigma_{o+e_i}
                     +\sigma_{o-e_i}\sigma_o\}-g,\quad i=1,2,
\]
\[
q'=k_1'-k_2',\qquad s'=k_1'+k_2',\qquad
b_0'=\sigma_o\sigma_{o+e_0}-g.
\tag{SP2}
\]
三者均 centered，且在全局 spin flip 下为偶。这里 normal 键是从时间二至时间三。

取六顶点集合
\[
S=\{o,\ o+e_1,\ o-e_1,\ o+e_2,\ o-e_2,\ o+e_0\},
\qquad \mathcal F=\sigma(\sigma_x:x\notin S).
\tag{SP3}
\]
这六点及其最近邻外部邻居全部满足 \(t\ge1\)。五条 seed 物理边全部包含于 \(S\)。这里按有限集 DLR 对有限个内部自旋条件化，给定的是其全部外部自旋；没有把有限集 DLR 扩展成未经证明的无限半空间条件独立性。

## 2. 有限能量给出完整三通道普通条件 coercivity

对于任意固定复系数 \((a,b,c)\)，令
\[
F=a q'+b s'+c b_0'.
\]
去掉确定常数后，\(F\) 的五条不同物理边系数为
\[
\frac{a+b}{2},\quad\frac{a+b}{2},\quad
\frac{b-a}{2},\quad\frac{b-a}{2},\quad c.
\]
故精确平方和为
\[
2\left|\frac{a+b}{2}\right|^2+
2\left|\frac{b-a}{2}\right|^2+|c|^2
=|a|^2+|b|^2+|c|^2.
\tag{SP4}
\]
边虽共用中心自旋，但对应的五个不同 Walsh 单项式在 \(S\) 上的均匀自旋律下两两正交，并且各自与常数正交。

有限集 DLR 给出，逐外部配置，
\[
\mu_S^\omega(d\sigma_S)
=\frac{\exp H_S^\omega(\sigma_S)}
       {\mathbb E_{\mathrm{unif}}\exp H_S^\omega}\,
       \mu_{\mathrm{unif}}(d\sigma_S).
\]
至多 \(6|S|=36\) 条 Hamiltonian 边触及 \(S\)，因此
\(|H_S^\omega|\le36\beta_c\)。这个计数保守；精确 touching-edge 数是 31，但无需更好的常数。于是
\[
\frac{d\mu_S^\omega}{d\mu_{\mathrm{unif}}}
\ge\eta,\qquad \eta=e^{-72\beta_c}>0.
\tag{SP5}
\]
条件方差是对常数的最佳平方逼近。对任意复 \(F\)，密度比较与 SP4 给出
\[
\begin{aligned}
\mathbb E[|F-\mathbb E(F\mid\mathcal F)|^2\mid\mathcal F]
&=\inf_{d\in\mathbb C}\mathbb E[|F-d|^2\mid\mathcal F]\\
&\ge\eta\inf_{d\in\mathbb C}\mathbb E_{\mathrm{unif}}|F-d|^2\\
&=\eta(|a|^2+|b|^2+|c|^2).
\end{aligned}
\tag{SP6}
\]

定义实际局部条件均值与创新
\[
m_i=\mathbb E[v_i'\mid\mathcal F],\qquad
\xi_i=v_i'-m_i,\qquad i=q,s,0.
\tag{SP7}
\]
有限集 DLR 使 \(m_i\) 只依赖 \(S\) 的有限最近邻外边界。由于零场条件核具有同时翻转内部和外部自旋的协变性，\(m_i,\xi_i\) 都是偶函数。它们还都 centered、有界、支撑在正半空间的固定有限集合内。

SP6 等价于逐外部配置的完整矩阵下界
\[
\Gamma^\xi(\omega)_{ij}
=\mathbb E[\overline{\xi_i}\xi_j\mid\mathcal F],
\qquad
\Gamma^\xi(\omega)\succeq\eta I_3.
\tag{SP8}
\]
普通 \(L^2\) 条件正交还给出
\[
\mathbb E[\overline m_i\xi_j]=0,\qquad
\Gamma^{\mathrm{ord}}(v')
=\Gamma^{\mathrm{ord}}(m)+\mathbb E\Gamma^\xi
\succeq\Gamma^{\mathrm{ord}}(m)+\eta I_3.
\tag{SP9}
\]
这是实模型中完整的局部三通道正定性，并非独立自旋或辅助 Gaussian 校准。

## 3. 同一正矩阵的创新在整个 OS 谱中恰为零

条件中心化意味着，对每个在 \(S^c\) 上可测的可积 \(H\)，
\[
\mathbb E[H\xi_i]=0.
\tag{SP10}
\]
若 \(H=\theta\overline A\)，其中 \(A\) 为任意正半空间 cylinder，则 \(H\) 的所有自旋时间都不超过负一，故特别在 \(S^c\) 上可测。于是
\[
\langle A,\xi_i\rangle_\theta=0
\quad\text{对全部正半空间 cylinder }A.
\]
取 \(A=\xi_i\)，并按 OS 完备化延拓，得到
\[
[\xi_i]_\theta=0,\qquad [m_i]_\theta=[v_i']_\theta=T[v_i]_\theta.
\tag{SP11}
\]

这一点使用了 SP3 的一格内缩。若在时间一直接对整个 seed 六点集条件化，局部条件均值会触及时间零；本文没有把这个支持问题略去，也没有改变 GR 的正半空间代数。

所有未来法向平移 \(T^n\)（仅 \(n\ge0\)）和所有切向平移 \(U_z\) 都保持 SP11。因此对任意两个这样的平移以及任意两个通道，
\[
\big\langle T^nU_z\xi_i,T^mU_w\xi_j\big\rangle_\theta=0.
\]
创新的整个联合矩阵谱是零测度。这里不只是在某一对测试函数上得到一次协方差抵消。

对条件均值三个向量的联合矩阵谱记为 \(M^m\)，对 GR 原 seed 记为 \(M\)。因同一原生空间内 \(m_i=T v_i\)，
\[
M^m_{ij}(A)=\langle T v_i,\mathsf E(A)T v_j\rangle_\theta
=\int_A\lambda^2\,dM_{ij},
\qquad
\boxed{dM^m=\lambda^2\,dM.}
\tag{SP12}
\]
构造条件均值时并不需要某个周期条件集与所有平移同时相容；SP11 已是在同一 Hilbert 空间中的向量恒等式，足以推出所有谱函数配对。

这把普通空间的 SP8–SP9 与 OS 空间的 SP11–SP12 严格分开：SP8 中至少 \(\eta I_3\) 的整块正定创新，在 OS 谱中贡献严格为零。CL33–CL35 已证明了其分离源版本；这里的六顶点选择仅把该机制落实到 GR 的三个具体 seed，并算出了完整矩阵的统一局部下界。

## 4. Schur 余量没有被这一步改善

沿用 GR 的共同支配测度 \(\tau=\operatorname{tr}M\)，写
\[
\frac{dM}{d\tau}=
\begin{pmatrix}d&c^*\\c&D\end{pmatrix},
\qquad
d\mu_*=(d-c^*D^\dagger c)\,d\tau.
\tag{SP13}
\]
其中辅助通道为 \((s,b_0)\)，\(D\) 可奇异；正定性保证
\(c\in\operatorname{Ran}D\) 且 \(0\le c^*D^\dagger c\le d\)。

使用同一 \(\tau\)，条件均值矩阵密度为 \(\lambda^2\) 乘以 SP13 的矩阵。当 \(\lambda>0\) 时，
\((\lambda^2D)^\dagger=\lambda^{-2}D^\dagger\)；当 \(\lambda=0\) 时该矩阵及残余均为零。因此
\[
\boxed{d\mu_*^m=\lambda^2\,d\mu_*.}
\tag{SP14}
\]
例如对任意 Borel 窗口 \(W\subset\{\lambda\ge1/2\}\)，
\[
\frac14\mu_*(W)\le\mu_*^m(W)\le\mu_*(W).
\]
但两边目前都没有已证正下界。SP8 不能加到 SP14 的右边，因为它属于已在 SP11 中恰为零的另一种 Gram 形式。

同理，这个构造不会改善 GR 的低能 primitive 质量预算、有限键源的逼近误差，或 raw OS 上界。条件均值通常是多个局部自旋乘积组成的函数，也没有自动给出更便宜的纯键有限系数表示。

## 5. 余量的精确实际含义：两个辅助通道的闭包

为了明确短探查后还缺什么，令
\[
\mathcal S_{\mathrm{aux}}
=\overline{\operatorname{span}
 \{T^nU_zs,\ T^nU_zb_0:n\ge0,\ z\in\mathbb Z^2\}}
\subset\mathcal H_\theta,
\qquad \Pi_{\mathrm{aux}}
=\text{其正交投影}.
\tag{SP15}
\]
该闭子空间在有界自伴 \(T\) 及所有 \(U_z,U_z^*\) 下不变，因而是共同 reducing 子空间；\(\Pi_{\mathrm{aux}}\) 与它们的联合谱投影交换。特别地，只允许非负法向次数并不妨碍形成这个 reducing 闭包；没有使用不可定义的 \(T^{-1}\)。

置 \(r=(I-\Pi_{\mathrm{aux}})q\)。则
\[
\boxed{
\mu_*(A)=\|\mathsf E(A)r\|_\theta^2
=\inf_{P_1,P_2}
 \|\mathsf E(A)\{q-P_1(T,U)s-P_2(T,U)b_0\}\|_\theta^2,
}
\tag{SP16}
\]
其中 \(P_i\) 遍历有限和 \(\sum_{n\ge0,z}c_{n,z}\lambda^ne^{ip\cdot z}\)。此处系数和不受限制。

证明可直接在 SP13 上完成，包含奇异 \(D\)。取
\(f_\varepsilon=(D+\varepsilon I)^{-1}c\)。因为矩阵密度的 trace 是一，\(f_\varepsilon\) 是有界可测二列向量。点态的回归误差为
\[
d-2c^*(D+\varepsilon I)^{-1}c+
c^*(D+\varepsilon I)^{-1}D(D+\varepsilon I)^{-1}c.
\]
在 \(D\) 的每个正特征值 \(t\) 上，超出 Schur 余量的项为
\(\varepsilon^2|c_t|^2/[t(t+\varepsilon)^2]\)；它由
\(|c_t|^2/t\) 控制并趋零。核空间中 \(c_t=0\)。
整个误差介于 Schur 余量和 \(d\) 之间，故可支配收敛。下界则是 GR 已给出的 PSD 配方。对任意 \(A\) 插入其指标得到局部版本。

最后，在紧联合谱空间上，非负次数的 \(\lambda\) 多项式及切向 Laurent 多项式包含常数、共轭封闭并分离点。它们在连续函数中一致稠密，连续函数又在有限正则测度 \(\tau\) 的 \(L^2\) 中稠密。矩阵密度的算子范数不超过一，因此可将每个上述有界可测回归系数在实际向量范数中用这样的有限多项式逼近。这证明 SP16 中有限和的 inf 与谱回归一致。没有断言这些逼近的物理系数质量统一有界。

因此，证明 \(\mu_*\ne0\) 需要证明 \(q\) 不属于 SP15 的闭包；证明窗口下界需要定量控制相应带限投影的距离。局部三变量普通 Gram 严格正定，甚至任意某个固定有限系数集上的严格正定，都不能替代这个无限闭包距离。

## 6. 真正仍缺的窗口角度式

在 \(d>0\) 上定义
\[
\mathfrak a(\lambda,p)=\frac{c^*D^\dagger c}{d}\in[0,1].
\]
在 \(d=0\) 上任意置零不影响以下测度。精确地，
\[
d\mu_*=(1-\mathfrak a)\,d\mu_q.
\tag{SP17}
\]
因此，若要在某个实际低能窗口 \(W_\epsilon\) 上得到
\(\mu_*(W_\epsilon)\ge\delta\,\mu_q(W_\epsilon)\)，需要的是
\[
\int_{W_\epsilon}\mathfrak a\,d\mu_q
\le(1-\delta)\mu_q(W_\epsilon).
\tag{SP18}
\]
要让这一比较给出非零质量，还必须另外知道
\(\mu_q(W_\epsilon)>0\)。既有 HQ/原生谱质量结果只给上界；本次局部条件投影不补充这两个输入中的任意一个。

若目标是 GR 加权窗口
\(\Phi_X(\epsilon)=\int_{h_X\le\epsilon}h_X^{-4}\,d\mu_*\)，
则同样应将 SP18 的积分统一换成
\(h_X^{-4}\mathbf1_{\{h_X\le\epsilon\}}\,d\mu_q\)，保留同一谱变量与窗口。不能用普通场协方差下界代替，也不能把若干总配对中的符号抵消当成点态的谱相关系数间隙。

当前 finite-energy 输入能控制的是
\[
\mathbb E[\overline{\xi_i}\xi_j\mid\mathcal F],
\]
而 SP18 的 \(d,c,D\) 全由条件均值代表元决定。SP8 与 SP14 明确展示了这两个矩阵之间没有可添加的正创新项。若改在有限对称盒的中平面上使用 Markov 条件期望，OS 形式同样是两个半盒条件均值的普通 \(L^2\) 内积；内部条件方差仍不是该形式的正项。后一个有限盒事实不需要也不被升级为未经证明的无限半空间条件独立性。

## 7. 本次边界

本次新增的是实际六顶点三通道的 SP4–SP14 计算，及其与现有 GR Schur 接口的 SP15–SP18 精确衔接。它直接检查了 Owner 要求的实际偶自旋乘积结构和有限能量机制，而没有回到 GP 的 Dirichlet majorant 方法下界。

目前没有证明 \(\mu_*\) 非零，没有获得相对 \(\mu_q\) 的非零低能窗口比例，也没有获得更便宜的原始有限键源证书。继续此路线需要针对条件均值的长程谱角度或实际带限预测距离的新估计；局部条件创新提供的正普通方差已经被严格证明全部留在 OS 核中。由此也没有新的 F、SG4b、非 Gaussian 正缺陷或 SCT 输入。
