# 第六批：实际删耦合、法向解析与边界预测

日期：2026-10-07。接续第五批已发布提交 `38d25d72b23a54083776415d2c1b7c49863f7d09`。

**完整原题仍未证明。** 本批保持固定最近邻、零场、临界自由态、固定纯幂及常数规范、非零非高斯全序列 \(\mathcal S'\) 极限、全部 Schwartz 矩、OS、离对角光滑与全部有限 admissible Möbius 配置的原始量词。其他 unit 只读，未把其地位或结论自动作为前提。

本批从三条不同方向继续推进：真实 current 的删域作用；格点反射正性可以提供的高阶正则性；以及有限 DLR 的边界条件信息能否用于排除 Gaussian 极限。取得一个实际临界模型上界、两项在固定幂二点控制下的解析升级，以及一个保留明确未证输入的边界非高斯判据。所有重要结论均有独立复核。

## 1. 结果与证据层级

| 结果 | 前提与已证内容 | 尚不能推出 |
| --- | --- | --- |
| 临界块源的删边平均上界 | 对实际 \(\mathbb Z^3\) 的二点加权块源律，确定有限删边集满足 \(\mathbb E\delta(F)\le C|F|/R\)；有全尺度 \(\alpha\) 幂上界时加强为 \(C|F|R^{-\alpha}\) | 四盒随机源簇的正删域幅度、真实 current 宏观相交下界 |
| 全部阶法向差分及解析相关 | 实际反射商构造 \(0\le T\le I\)；在固定幂二点上界下，点组法向差分有 mesh 一致阶乘界，完整光滑包的解析极限沿同一体场子序列唯一 | 全部横向/组内导数、整个 \(\operatorname{Conf}_n\) 光滑、应力范数 (N) |
| 实际平面迹 | 对 \(1<2\Delta<2\)，同一二点前提给薄层均方误差 \(O(\epsilon^{2-2\Delta})\)、强紧性及体场/迹联合全矩收敛 | 微观边界条件期望的自动收敛、连续 Markov 性 |
| 严格边界预测证书 | 有限盒 DLR 误差是精确 Schwinger 矩组合；单位 Riesz Gaussian 场给定完整平面迹后仍有严格正 Schur 残差 | 实际预测误差低于该阈值；这是仍需证明的 (BP) |
| 继承与拼合的失败记录 | 固定铁磁微单元、长环、递归双树及原子扰动均有完整证明或精确枚举 | 这些方法反例均不反驳题面的完整临界三维模型 |

## 2. 真实删耦合：能够严格控制的实际平均

令 \(G_{ab}\) 为原临界自由态的二点函数，\(G_{ab}^{\setminus F}\) 为将有限物理边集 \(F\) 的耦合置零后的相关，
\[
\delta_{ab}(F)=1-G_{ab}^{\setminus F}/G_{ab}.
\]
取 \(Q_R=[-R,R]^3\cap\mathbb Z^3\)，按
\[
\pi_R(a,b)=\frac{1_{a\ne b}G_{ab}}{V_R},
\qquad V_R=\sum_{a\ne b\in Q_R}G_{ab}
\]
选择有序源对。对确定 \(F\)，原源分母精确消去，
\[
\mathbb E_{\pi_R}\delta_{ab}(F)=1-V_R^{\setminus F}/V_R.
\]
沿降耦合路径使用 Lebowitz 交叉配对上界，再用 GKS 提高到原模型二点量，得到
\[
\mathbb E_{\pi_R}\delta_{ab}(F)
\le\frac{2\beta_c}{V_R}\sum_{e=uv\in F}W_R(u)W_R(v),
\quad W_R(u)=\sum_{x\in Q_R}G(x-u).
\]
实际 MMS 坐标单调性给 \(W_R(u)\le\chi_R:=\sum_{x\in Q_R}G(x)\)，对任意块内外边均成立。重叠计数与临界 Simon 下界给
\(V_R\ge\tfrac12(R+1)^3\chi_R\)（充分大 \(R\)），从而
\[
\boxed{
\mathbb E_{\pi_R}\delta_{ab}(F)
\le\min\{1,4\beta_c|F|\chi_R/(R+1)^3\}
\le\min\{1,C|F|/R\}.}
\tag{2.1}
\]
最后一步使用实际临界 IR 上界。若已有第五批所研究的 \(G(x)\le C(1+|x|)^{-\alpha}\)，则 (2.1) 加强为 \(C|F|R^{-\alpha}\)。因此 \(o(R)\) 条确定边的删除，对这种块源律无宏观平均作用；条件幂次版本允许 \(o(R^\alpha)\)。

独立随机有限删集可以先条件化使用；无限 current 簇要留在有限盒或先作有限截断，并保留所需 \(\mathbb E|F|\) 控制。删除集不能依赖当前被平均的目标源对。四个分离宏观源盒也不是这项单块源律，不能把 (2.1) 当作已有四盒正响应。

单边本身已能完全消元。若边 \(e=uv\) 的耦合减去 \(s\in[0,K_e]\)，则
\[
\delta_e(s)=\frac{\tanh s}{1-G_{uv}\tanh s}
\partial_{K_e}\log G_{ab}.
\tag{2.2}
\]
完整删除系数介于 \(\tfrac12\sinh(2K_e)\) 与 \(\tfrac12(e^{2K_e}-1)\) 之间。同一边上的 \(\partial_{K_e}\log G_{ab}\) 随耦合降低而增大，但不同边的响应并无由此推出的共同单调符号。

两种固定耦合反例说明不能把 (2.2) 简单求和。直接边加长度 \(m\) 绕路的环中，总删除损失与基准单边损失和之比为 \(1/m\)。最大度三的递归双树在 \(K=\log3\) 时，底边全部删除使源断连，而各底边基准单边损失和至多 \(\tfrac95(3/5)^m\to0\)。正确替代是保留路径模型的协方差积分或带剩余相关权重的逐边和。

随机簇的选择也必须冻结。若同时改变 current 的选择测度，导数多出
\(\operatorname{Cov}(A(C),\sum_e\dot K_en_e/K_e)\)。一个桥图例中，损失指示本身没有参数导数，但选择项贡献全部的 \(\operatorname{sech}K\tanh K>0\)。这项限制直接关系到后续真实删域证明的积分顺序。

完整证明：[deletion-response.md](../work/deletion-response.md)。独立复核：[review-deletion-response.md](../work/review-deletion-response.md)。

## 3. 实际正转移谱给出的高阶法向解析

关于格点坐标面的 RP 可以由有限盒条件因子化直接证明；中键面 RP 则由跨边 Boltzmann 权重的非负模平方展开得到。在同一个临界自由态上，两者给实际自旋函数反射 Hilbert 商上的
\[
0\le T\le I.
\]
零范数商的平移良定义、dyadic Cauchy–Schwarz 的收缩证明及临界自由体积耗尽均已写全。

假定
\[
G(x)\le C_G(1+|x|_\infty)^{-2\Delta}.
\tag{P}
\]
对正半空间中组内物理点距保持为 \(\rho_F,\rho_G>0\) 的两组归一化点自旋，令
\(C_a(L)=(F_a,T^LG_a)_\vartheta\)、\(s=aL\)、\(L\ge8\)。取整数内移 \(k=\lfloor L/4\rfloor\)，用真实 Wick 界控制两侧反射范数，得到
\[
\boxed{
a^{-m}|\Delta_L^mC_a(L)|
\le\left(\frac{2m}{es}\right)^m
M_p(\min(\rho_F,s/4))M_q(\min(\rho_G,s/4)),}
\tag{3.1}
\]
\[
M_p(d)=\sqrt{(2p-1)!!}(c\sqrt{C_G})^p d^{-p\Delta}.
\]
谱乘子估计与归一化的格距幂精确抵消，右侧是所有阶的 mesh 一致阶乘界。

谱延拓 \((F_a,T^{z/a}G_a)_\vartheta\) 在 \(\operatorname{Re}z>0\) 全纯。对未涂抹点组，当前只证明解析子极限存在；对完整固定光滑多变量包，则用已有体场 law 的全部矩唯一识别正实轴相关，再由恒等定理得到沿同一体场子序列的唯一全纯延拓。包内微观标签碰撞保留在真实矩中，不需要预先构造点复合场。

已有正间隔可以吸收到谱时间，从而在相对位移零点附近也有解析性。这个结果仍是整组法向平移的控制，没有推出组内单点所有导数、横向混合导数或整个离对角区域的光滑代表。近邻 pair 内距为 \(a\) 时范数界仍可能发散，故它没有完成应力证书的 (N)。

完整证明：[normal-regularity.md](../work/normal-regularity.md)。独立复核：[review-normal-regularity.md](../work/review-normal-regularity.md)。

## 4. 从真实平面磁化到同一个体场的迹

在 (P) 及 \(1<2\Delta<2\) 下定义
\[
\Psi_a^m(h)=c a^{2-\Delta}\sum_{z\in\mathbb Z^2}\sigma_{(m,z)}h(az).
\]
第五批的全坐标二点差分给
\[
0\le G(0,z)-G(m,z)
\le C\min\{(1+|z|)^{-2\Delta},
|m|(1+|z|)^{-2\Delta-1}\}.
\]
二维壳层求和直接得到
\[
\mathbb E|\Psi_a^m(h)-\Psi_a^0(h)|^2
\le C_h|am|^{2-2\Delta}.
\tag{4.1}
\]
若 \(\rho_\epsilon\) 是正的法向单位质量 mollifier，体场有精确层和表达
\(\Phi_a(\rho_\epsilon\otimes h)=a\sum_m\rho_\epsilon(am)\Psi_a^m(h)\)，所以
\[
\boxed{
\limsup_{a\downarrow0}
\mathbb E|\Psi_a^0(h)-\Phi_a(\rho_\epsilon\otimes h)|^2
\le C_h\epsilon^{2-2\Delta}.}
\tag{4.2}
\]
这里先固定薄层宽度取格距极限，Riemann 质量误差另行保留，然后才令 \(\epsilon\to0\)。

二维负阶 Hermite 范数的共同二次矩及紧嵌入给平面场强紧性。沿任一实际体场 law 子序列 \(\Phi_{a_j}\Rightarrow\Phi\)，(4.2) 识别同一个可测平面迹
\[
\Psi(h)=L^2\!\!\lim_{\epsilon\to0}\Phi(\rho_\epsilon\otimes h),
\qquad
(\Phi_{a_j},\Psi_{a_j}^0)\Rightarrow(\Phi,\Psi).
\]
实际铁磁矩包络与插值使全部固定体场/迹联合矩也收敛。平面对角质量预算是 \(O((a+\epsilon)^{2-2\Delta})\)，因此若体场二点核是单位 Riesz 核，迹协方差就是二维核 \(|z-w|^{-2\Delta}\)，没有额外平面对角项。

这项定理构造了实际边界场对象，却没有传递条件化映射。平面迹与“应力张量的迹”也是不同概念；后一项及 Ward 接触仍未解决。

完整证明：[plane-trace.md](../work/plane-trace.md)。独立复核：[review-plane-trace.md](../work/review-plane-trace.md)。

## 5. 有限盒 DLR 到严格的边界非高斯证书

取与平面保持正宏观距离的镜像体场包 \(X^+_{a,N},X^-_{a,N}\)。在有限对称自由盒中，令 \(M_{a,N}\) 是给定完整平面自旋后的共同条件均值。对任何固定宏观边界多项式 \(P\)，
\[
\mathbb E|M_{a,N}-P(\Psi_{a,N})|^2
=\mathbb E[X^+_{a,N}X^-_{a,N}]
-2\mathbb E[X^+_{a,N}P(\Psi_{a,N})]
+\mathbb EP(\Psi_{a,N})^2.
\tag{5.1}
\]
右侧只含有限组真实矩，可以先取外盒极限，再沿同一体场子序列传递；不用先构造无限半空间条件期望的 law 极限。

对于候选单位 Riesz Gaussian 场，设 \(\nu=1-\Delta\in(0,1/2)\)，横向频率 \(p>0\) 的法向相关可写成
\[
F_p(t)=F_p(0)\int_1^\infty e^{-p|t|q}\,d\varpi_\nu(q),
\quad
d\varpi_\nu(q)=
\frac{2\sqrt\pi(q^2-1)^{-\nu-1/2}}{\Gamma(\nu)\Gamma(1/2-\nu)}\,dq.
\]
这是非退化概率谱。给定完整平面迹后，两侧正距离 \(t,u>0\) 的条件协方差为
\[
F_p(t+u)-F_p(t)F_p(u)/F_p(0)
=F_p(0)\operatorname{Cov}_{\varpi_\nu}(e^{-ptq},e^{-puq})>0.
\tag{5.2}
\]
对镜像非负光滑包积分后得到有限且严格正的常数 \(\mathfrak d_{\Delta,r,g}\)。在 \(\Delta=1/2\) 的自由场端点，谱退化为单指数，残差为零。

所以，在实际模型上若找到一个固定多项式使
\[
\boxed{
\limsup_j\lim_{N\to\infty}
\mathbb E|M_{a_j,N}-P(\Psi_{a_j,N})|^2
<\mathfrak d_{\Delta,r,g},}
\tag{BP}
\]
便能排除该实际 Riesz 候选极限为 Gaussian。这是已证的**条件判据**；左侧的实际上界本批仍未证明。

线性预测不够：任何具有相同二点核的实际场，其最佳线性平面预测误差在 (5.1) 中都等于 \(\mathfrak d\)。全局翻转又使偶多项式只增加平方误差。因此第一个可能起作用的修正是三次项。固定 \(Y=\Psi(h)\)，令
\[
Q=Y^3-3VY,\quad V=\mathbb EY^2,\quad
b=\kappa_4(X^+-\ell,Y,Y,Y),
\]
\[
v=\mathbb EQ^2=\mathbb EY^6-6V\mathbb EY^4+9V^3.
\]
对于固定有限线性预测器 \(\ell\)，
\[
\mathcal E_\Phi(\ell+uQ)
=\mathfrak d+\delta_\ell^2-2ub+u^2v.
\tag{5.3}
\]
\(\delta_\ell\) 是 \(\ell\) 到最佳线性投影的距离，可由二点核计算。若 \(v>0\) 且 \(b^2>v\delta_\ell^2\)，取 \(u=b/v\) 可越过阈值。非零 \(b\) 本身仍是一项待证的非 Gaussian 四阶见证，这一重写没有生成它的实际下界。

完整证明：[boundary-prediction.md](../work/boundary-prediction.md)。独立复核：[review-boundary-prediction.md](../work/review-boundary-prediction.md)。

## 6. 条件独立性继承为何需要新估计

固定铁磁图 \(K_{2,3}\) 中，两侧自旋 \(L,R\) 分别耦合到全部三个边界自旋，耦合统一为 \(K>0\)。给定边界后它们独立，共同条件均值为
\[
m(B)=\tanh\!\bigl(K(B_1+B_2+B_3)\bigr)=a(B_1+B_2+B_3)+bB_1B_2B_3,
\quad b\ne0.
\]
在均匀二维网格放置独立同样单元，保留完整三色边界原子场；这些场和左右场在固定负阶 Hilbert 拓扑联合收敛，所有固定测试混合矩也收敛到 Gaussian 白噪声。尽管预极限有精确 DLR、FKG、单调且局部影响有界的条件均值，给定极限全部三色边界场后仍留有严格正的左右条件协方差。

在 \(K=\log2\) 时，残差精确为
\[
\kappa=\frac{46656}{2837275}>0.
\tag{6.1}
\]
它来自边界三次统计量的未被线性边界 CLT 捕获的部分。完整边界自旋在每个有限网格上都可恢复，仍不能保证条件期望关于宏观分布拓扑连续。

本例是独立微单元图，不是固定三维临界最近邻图；两侧也没有保持正宏观法向距离。另一个高斯原子扰动例保留目标形式的 Riesz trace 极限，但以发散解码率读取消失的边界原子。这些反例共同限定形式继承推理的有效范围，而非否定原题模型可能具有所需稳定性。

一个充分修复是：微观条件均值能够被固定宏观多项式 cylinders 在 \(L^2\) 中统一逼近。测试、次数及系数只能随目标精度改变，不能随格距在同一次极限中改变。仅说“给定有限个精确实数 smears”不足，因为精确无理权重可能编码全部离散自旋。对于非 Gaussian 排除，较弱的 (BP) 已经足够，不必先完成所有条件误差趋零。

完整审计：[boundary-markov-audit.md](../work/boundary-markov-audit.md)。独立复核：[review-boundary-markov.md](../work/review-boundary-markov.md)。

## 7. 来源与复核

本批原始来源核验集中于以下范围，详情见 [input/literature.md](../input/literature.md) 的 L19–L20、L30–L33。

- Duminil-Copin–Panis 的实际最近邻临界上下界和 Aizenman–Duminil-Copin 的 MMS/RP 几何用于 (2.1) 与实际差分。没有移用四维平凡性或超临界混合。
- Lodhia–Sheffield–Sun–Watson 的 Theorem 7.1 是已有的 Gaussian 限制定理；本文重算实际 Ising 薄层误差及本题规范的 Schur 常数。该文的完整外部条件不能替换成 sharp trace。
- Kallianpur–Mandrekar 的 Lemma 4 给 germ-Markov 的必要 RKHS 局部性。独立分数 Dirichlet 计算在不交正 bump 上给严格负内积，再次排除候选 Riesz Gaussian 的相应 Markov 性，但不证明它从 Ising 继承。
- Barbie–Gupta 的 Theorem 4.5 使用比弱收敛更强的 information topology。Aru–Powell 的 GFF 刻画已经输入 Laplace 调和扩张和经典缩放；两者都没有提供本题未证的边界近似估计。

复核分别重建了反射商的零空间与收缩性、四分之一整数内移的格距幂抵消、二维壳层与 Hermite 紧性、Gaussian Fourier/Bessel/Stieltjes 常数、有限外盒的极限顺序及全部固定预测器的量词。两个来源措辞修订已纳入主稿：Gaussian 降维限制带确定性归一化常数；LSSW 的正整数条件按充分方向表述。

新增精确检查均已通过：

| 检查 | 独立数据与范围 |
| --- | --- |
| [deletion_response.py](../check/deletion_response.py) / [结果](../check/deletion_response.json) | 四个偶环；递归双树三个深度的原始自旋枚举；十二项软边倾斜；有理递推、score 记录及源对自适应路径例 |
| [boundary_markov.py](../check/boundary_markov.py) / [结果](../check/boundary_markov.json) | \(\exp K=1,3/2,2,3\) 四例，每例三十二个原始 Boltzmann 构型；条件因子化、边界协方差逆、回归残差与独立 \(\tanh K\) 闭式 |

两项均使用 `uv run` 与精确有理算术。有限检查用于符号、常数和反例，不替代临界无限体积、迹收敛或解析定理的证明。

## 8. 下一步的具体投入

本批把边界路线中的对象问题与估计问题分开完成：实际 trace 已有条件构造；未证的是正宏观间隔下的非线性条件预测收益。接下来应检验真实边界影响能否控制 (BP)，或为固定三次修正提供非消失的混合四阶量，而不是继续改善一个已知不能越过阈值的线性回归。

真实 current 路线则需要在随机孔洞的正确插值测度下获得正响应，或控制短偶对四点余项的抵消。一般图的单边拼合已经失败，完整临界几何必须进入证明。法向解析结果可供后续局部响应与包参数控制使用，但不替代横向光滑或旋转恢复。

固定纯幂二点上界、正确非零规范、不同子序列的唯一识别及精确单位 Riesz 核仍是整体的共同前提缺口。应力张量的完整源族、混合与局部接触、应力迹/virial、连续旋转和特殊共形尾项也仍需完成。下一批按这些具体估计的实际进展调整投入；本批没有将某个条件证书的成立写成原题已解。
