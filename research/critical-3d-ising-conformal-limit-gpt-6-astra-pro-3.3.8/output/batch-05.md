# Ising 3.3.8：第五批研究报告

日期：2026-10-09，Asia/Shanghai；研究与发布时段为 2026-10-09 UTC。

**本批在原三维临界 Ising 中建立了固定有限磁源强度下、任意两个充分大实尺度之间的新下界。证明保留了未知参考归一化的精确比值，并从整数平移对称性提取出维数为 3 的体积项和一个非负分离距离响应。完整题面的联合命题仍未证明，也未被严格否定。** 同批还得到二点尺度曲率的双正表示及径向振幅转移、原 FK 界面质量的精度矩阵估计，以及真实磁源压力到保留网格响应的四阶转移。

[ENTRY.md](../ENTRY.md)、[完整题面](../input/problem.md) 与 [input/README.md](../input/README.md) 已再次完整阅读。目标仍是规定的三维临界自由、零外场、单位最近邻耦合 Ising 状态：存在固定 \(\Delta_\sigma\in(1/2,1)\) 和固定 \(c>0\)，使
\[
 \Phi_a(f)=c a^{3-\Delta_\sigma}\sum_{x\in\mathbb Z^3}\sigma_xf(ax)
\]
沿全部实网格 \(a\downarrow0\) 在强 \(\mathcal S'\) 拓扑中全序列依分布收敛，且全部固定实 Schwartz 混合矩收敛；极限非高斯，满足完整 OS 公理及聚类，具有离对角光滑相关核、\(S_2(x,y)=|x-y|^{-2\Delta_\sigma}\)，并在包括特殊共形变换的完整 Möbius 群下协变，适用于任意互异有限点且变换后的像均有限。新得到的磁源平移恒等式不是该共形协变命题的证明。

## 1. 固定参考函数与实际磁源

令 \(L=a^{-1}\)。沿用此前已经固定的非负、径向不增、紧支撑光滑参考函数 \(\psi\)，而不是在本批重新选择参考函数：
\[
 M_L(f)=\sum_x\sigma_xf(x/L),\qquad
 \Gamma_L^2=E_0M_L(\psi)^2,\qquad
 X_L=\Gamma_L^{-1}M_L(g),\quad g(u)=e^{-|u|^2}.
 \tag{B5.1}
\]
记 \(k_L=\partial_{\log L}\log\Gamma_L\)、\(v_L=E_0X_L^2\)、\(\delta_L=-\kappa_4(X_L)>0\)。已有原模型估计给出 \(\Gamma_L^2\asymp L^3\chi_{\lfloor L\rfloor}\)、\(0<v_*\le v_L\le v^*\) 及固定阶数尺度导数预算；\(v_L\) 一般不等于 1。径向不增的原参考函数和二点正性还给出 \(k_L\ge0\)。[参考函数与尺度输入](../work/retained-scale-curvature.md)；[尺度包络和导数预算](../work/fk-transport-batch-02.md)

对实际磁源 \(h_x=\theta g(x/L)/\Gamma_L\)，定义
\[
 p_L(\theta)=\log E_0 e^{\theta X_L},\qquad
 \frac{d\mu_{L,\theta}}{d\mu_0}=e^{\theta X_L-p_L(\theta)},
\]
以及与相同二次响应比较的两个非高斯亏损：
\[
 R_L(\theta)=\frac{\theta^2v_L}{2}-p_L(\theta),\qquad
 E_L(\theta)=\frac{\theta^2v_L}{2}
              -D(\mu_{L,\theta}\Vert\mu_0)
            =\theta R_L'(\theta)-R_L(\theta).
 \tag{B5.2}
\]
这里 \(D\) 是相对熵。\(R_L\) 测量磁源自由能偏离 Gaussian 二次型的量；\(E_L\) 测量实际磁源实验的熵偏离相同二次响应的量。两者均属于原磁源法则，未引入观测噪声或把辅助胞更新时钟当作物理尺度。

## 2. 主要新结果：固定磁源强度下的全实尺度比较

### 2.1 明确保留归一化比值

对每个固定 \(A>0\)，存在只依赖 \(A\) 及已固定参考源的正常数，使得对所有实数 \(M\ge L\ge2\)、\(0<|\theta|\le A\)，分别取 \(F=R\) 与 \(F=E\)，有
\[
 \boxed{
 F_M(\theta)\ge
 \left(\frac ML\right)^3
 \left(\frac{\Gamma_L}{\Gamma_M}\right)^4
 F_L(\theta)\,
 \exp[-C_Ae^{-c_A L}].}
 \tag{B5.3}
\]
这不是仅限固定尺度比例的估计；\(M/L\) 可以任意大，误差不随该比例积累。更精确的单调形式是：存在非负 \(r_A(L)\le C_Ae^{-c_A L}\)，令
\[
 \rho_A(L)=\int_L^\infty r_A(u)\,\frac{du}{u},
\]
则对每个固定 \(0<|\theta|\le A\)，
\[
 \boxed{e^{-\rho_A(L)}\,\Gamma_L^4L^{-3}F_L(\theta)
        \quad\text{随实数 }L\text{ 不减}.}
 \tag{B5.4}
\]
\(\theta=0\) 时是零恒等式。B5.4 的单调量包含未知的 \(\Gamma_L\)，可以无界增长；它既不是 \(E_L\) 或 \(R_L\) 本身的单调性，也未选出纯幂振幅或极限场律。[MC 完整证明，MC4–MC5、MC27–MC32](../work/magnetic-center-virial-batch-05.md)

### 2.2 从整数平移得到指数小的中心误差

证明先把高斯磁源的中心平移到 \(c\in\mathbb R^3\)。原无限体积自由态的整数平移对称性使压力对 \(c\) 具有单位周期。借助正源 Gaussian 矩控制及共同的更宽高斯包络，可以把中心延拓到宽度为 \(\eta_A L\) 的复数条带，同时让复源强留在固定宽度条带内。在该联合邻域中，配分函数始终处于右半平面，故其对数有确定的解析分支。

移动 Fourier 积分轮廓后，所有非零中心 Fourier 模式按 \(e^{-c_A L|n|}\) 衰减。自由能亏损在 \(\theta=0\) 的前三阶系数为零，保留这项消失阶数得到
\[
 \mathcal A_L(\theta):=
 \left.\Delta_bR_L(\theta,Lb)\right|_{b=0},\qquad
 |\mathcal A_L(\theta)|\le C_A\theta^4e^{-c_A L}.
 \tag{B5.5}
\]
这里 \(b=c/L\) 是无量纲中心，\(L^2\) 的 Laplace 因子已计入误差。二点卷积的中心误差能达到 \(e^{-cL^2}\)；本项非线性压力证明给出的速度是 \(e^{-c_A L}\)，两者未混用。解析延拓仅是估计工具，正性仍只用于实际的实磁源；也未假设 \(\Gamma_L\) 或紧支撑 \(\psi\) 对复尺度解析。[MC6–MC17](../work/magnetic-center-virial-batch-05.md)

### 2.3 正的分离距离响应及体积项

设 \(G(x-y)=E_0\sigma_x\sigma_y\)，并定义真实磁化状态中的协方差亏损
\[
 H_{L,\theta}(x,y)=G(x-y)
       -\operatorname{Cov}_{\mu_{L,\theta}}(\sigma_x,\sigma_y).
\]
正场 GHS 给出它逐项非负，并随正磁场坐标增大而增加；这里没有声称整个矩阵为正半定。令 \(a_x=g(x/L)/\Gamma_L\)，定义
\[
 W_L(\theta)=\theta^2\sum_{x,y}a_xa_yH_{L,\theta}(x,y)
                      \left|\frac{x-y}{L}\right|^2,\qquad
 I_L(\theta)=\int_0^{|\theta|}\frac{W_L(s)}s\,ds.
 \tag{B5.6}
\]
这是磁场抑制二点响应时，按两响应位置的分离距离加权的实际非负量。GHS 的场单调性给出
\[
 0\le I_L(\theta)\le\frac12W_L(\theta).
 \tag{B5.7}
\]
记 \(\mathcal D=\partial_{\log L}+k_L\theta\partial_\theta\)。在中心 \(b=0\) 处逐项使用源的平移、尺度与磁强导数，得到
\[
 (\mathcal D-3)R_L=I_L+B_L,\qquad
 (\mathcal D-3)E_L=W_L-I_L+\frac12\mathcal A_L-B_L,
 \tag{B5.8}
\]
其中
\[
 B_L(\theta)=\frac12\int_0^{|\theta|}\frac{\mathcal A_L(s)}s\,ds,
 \qquad |B_L(\theta)|\le C_A\theta^4e^{-c_A L}.
\]
因此体积项 3 之外，还显式保留了非负分离距离响应。\(\theta^4\) 的误差是积分 \(ds/s\) 可用的关键，熵公式则由明确的导数恒等式得到，没有对一个只有数值上界的误差项直接求导。[MC18–MC26](../work/magnetic-center-virial-batch-05.md)

最后，正源 Lee–Yang 表示给出 \(F_L(\theta)\asymp_A\delta_L\theta^4\) 和磁强弹性 \(\theta\partial_\theta F_L\le4F_L\)。原四点正性中的单个重合位置贡献给出 \(\delta_L\ge2\Gamma_L^{-4}\ge cL^{-12}\)。这一很弱的有限尺度下界足以把 B5.5 的绝对误差变成可积相对误差，但它不是临界非高斯正下界。结合原参考函数已有的 \(k_L\ge0\)，得到
\[
 \partial_{\log L}F_L\ge(3-4k_L-r_A(L))F_L,
\]
由此积分出 B5.3–B5.4。

## 3. 二点曲率：已消去中心误差，仍需控制相对距离

### 3.1 空间与频谱的两个正半径法则

令
\[
 V_g(L)=E_0M_L(g)^2,\qquad
 H(L)=\sum_zG(z)e^{-|z|^2/(2L^2)},\qquad c_0=(\pi/2)^{3/2}.
\]
二点正性与正定性允许分别构造空间和周期延拓频谱上的概率法则：
\[
 d\nu_L(z)=H(L)^{-1}G(z)e^{-|z|^2/(2L^2)},\quad
 T=|z|^2/(2L^2),\qquad S=L^2|p|^2/2.
\]
频谱法则以 \(e^{-L^2|p|^2/2}\) 乘原二点谱测度的全周期延拓并归一化。精确关系为
\[
 E T+E S=\frac32,\qquad
 \operatorname{Var}T-ET=\operatorname{Var}S-ES.
 \tag{B5.9}
\]
两个法则还各自满足 \(E e^{qT},E e^{qS}\le(1-q)^{-3/2}\)，\(0\le q<1\)。这些是原二点函数的同一尺度恒等式，跨尺度的空间法则另有精确换密度公式及限定指数范围的 \(L^p\) 比较。[TP4–TP12](../work/two-point-scale-response-batch-05.md)

Poisson 求和把共同平移中心完全分离，并证明
\[
 a(L)=\log\frac{V_g(L)}{c_0L^3H(L)}\ge0,\qquad
 |\partial_{\log L}^{\,j}a(L)|\le C_j e^{-cL^2}
\]
对每个固定 \(j\) 成立。因此，若 \(k_g=\partial_{\log L}\log\sqrt{V_g}\)，则
\[
 k_g=\frac32+ET+\frac12Da=3-ES+\frac12Da,
 \qquad
 Dk_g=2(\operatorname{Var}T-ET)+\frac12D^2a,
 \quad D=\partial_{\log L}.
 \tag{B5.10}
\]
中心误差的加权对数积分已经付清；真正剩下的是有符号半径统计量 \(\operatorname{Var}T-ET\) 的长期积分。空间与谱的双重正性还没有给出所需的可求和性。[TP10–TP19](../work/two-point-scale-response-batch-05.md)

### 3.2 跨尺度协方差与原参考振幅的转移

不同高斯尺度的协方差也归约到同一个二点方差：
\[
 E_0[M_L(g)M_M(g)]
 =\left(\frac{2LM}{L^2+M^2}\right)^3
 V_g\left(\sqrt{\frac{L^2+M^2}{2}}\right)
 [1+O(e^{-c\min(L,M)^2})].
 \tag{B5.11}
\]
数值比较适用于任意尺度比；固定紧比例区间内还控制全部预定有限阶数的混合尺度导数。若对每个固定 \(b>0\) 都有方差比例极限 \(V_g(bL)/V_g(L)\to b^{2\kappa}\)，归一化协方差趋于 \(\operatorname{sech}(\log b)^{3-\kappa}\)，其中慢变振幅相消；所以这一协方差极限本身不固定振幅。[TP25–TP30](../work/two-point-scale-response-batch-05.md)

本批也直接证明了一个可用于固定纯幂目标的振幅桥。原 \(\psi\) 已经径向，因此其自相关 \(F_\psi(v)=f_\psi(|v|)\) 径向。若 \(H\) 正则变化，指数为 \(\rho>0\)，则
\[
 \frac{\Gamma_L^2}{L^3H(L)}\longrightarrow
 A_\psi(\rho)=
 \frac{\rho}{2^{\rho/2}\Gamma(1+\rho/2)}
 \int_0^\infty f_\psi(r)r^{\rho-1}\,dr.
 \tag{B5.12}
\]
特别地，若将来能证明 \(\sqrt{V_g(L)}\sim A_gL^\kappa\)，\(\rho=2\kappa-3>0\)，就得到同一原参考函数的固定振幅
\[
 \Gamma_L\sim A_g\sqrt{A_\psi(\rho)/c_0}\,L^\kappa.
 \tag{B5.13}
\]
证明使用径向测度的 Laplace 唯一性与紧支撑源的均匀求积误差，未预先假设逐方向二点渐近。它不适用于任意非径向源，也没有建立旋转不变的极限相关核。[TP33–TP41](../work/two-point-scale-response-batch-05.md)

### 3.3 一个明确的边界例

稿中构造了径向递减、逐项为正且谱正的平稳 Gaussian 协方差：
\[
 \mathcal G(z)=c_\alpha\int_0^1
 u^{\alpha-1}[1+\eta\cos(\omega\log u)]e^{-u|z|^2}\,du,
 \quad 0<\alpha<3/2,\quad0<\eta<1,\quad\omega>0.
\]
其高斯探针方差具有非恒定正的对数周期主系数，仍满足以上二点正性及中心分离结构。这严格说明这些二点结构本身不足以固定纯幂振幅。该比较场不是原 Ising 模型，也未宣称满足反射正性或全部 Ising 不等式；不能把它当成原题的反例。[TP42–TP44](../work/two-point-scale-response-batch-05.md)

## 4. 原 FK 界面质量：从平方下界到精度矩阵

对非空胞 \(r\ge2\)，在真实网格自旋已经揭示的条件下，\(Q\) 表示胞内自旋协方差，\(K\) 表示未接触已揭示边界的原 FK 内簇颜色协方差，\(J\) 表示接触边界所留下的几何协方差；另令 \(B\) 是固定自旋后、原 Edwards–Sokal 开边随机性产生的几何方差。真实的分解与回归给出
\[
 Q=K+J,\qquad
 B\preceq K-KQ^{-1}K\preceq K,
 \qquad B\preceq Q/4.
 \tag{B5.14}
\]
有限能量的单点内簇使 \(K,Q\) 严格正定；压缩到可能相关的源族时使用 Moore–Penrose 逆并核对值域条件。[PM1–PM11](../work/pivotal-mass-response-batch-05.md)

本批把边界 pivotal 质量推广到全部胞边的真实界面质量。对边 \(e\)，只有该边的一端属于未观察簇、另一端已经连到观察边界时才收费；\(F_r(e)\) 是相应未观察簇质量的原法则期望。固定自旋时先去掉共同颜色符号，再对开边做一阶正交投影，避免平均不同边界符号造成抵消。由此得到全部边的能量下界；特别是边界边给出精确的矩阵精度成本。对网格状态平均后重新做回归，而不是对条件逆矩阵取平均，可得
\[
 \boxed{
 \bar K^{-1}-\bar Q^{-1}\succeq D_r,
 \qquad
 \bar K\preceq(\bar Q^{-1}+D_r)^{-1},}
 \tag{B5.15}
\]
其中
\[
 D_r=\lambda_c\operatorname{diag}d_\partial,
 \qquad \lambda_c=\frac{p}{4(1-p)\pi_c},
 \quad p=1-e^{-2\beta_c},\quad
 \pi_c=\frac{1+G(e_1)}2.
\]
\(d_\partial(x)\) 是格点与已揭示边界相连的边数，角点的多重性保留在式中。若 \(G_C\) 是原无条件胞内二点矩阵，还可进一步使用
\[
 \bar K\preceq(G_C^{-1}+D_r)^{-1}.
 \tag{B5.16}
\]
稿中用原外边界线性预测的 Schur 补进一步加强此上界。所有这些都是原 FK 内簇协方差的上界，没有把它替换成独立自由边界胞的协方差，也未假设逆相关矩阵的非对角元有某种符号。[PM12–PM24、PM27–PM29](../work/pivotal-mass-response-batch-05.md)

写 \(\mathfrak m_r=r^{-3}\mathbf1^T\bar K\mathbf1\)、\(g_r=r^{-3}\mathbf1^T\bar J\mathbf1\)、\(m_r=\mathfrak m_r+g_r\)。全部边的原界面能量满足
\[
 \mathcal E_r^{\rm piv}
 :=\lambda_cr^{-3}\sum_eF_r(e)^2
 \le r^{-3}\mathbf1^T\bar B\mathbf1
 \le\frac{\mathfrak m_rg_r}{\mathfrak m_r+g_r},
 \qquad
 \frac{g_r}{m_r}\ge
 \frac{\mathcal E_r^{\rm piv}}{\mathfrak m_r}.
 \tag{B5.17}
\]
这给出了使边界几何保留量非平凡所需的、定义在原模型中的具体输入。尚未证明右边在临界尺度上保持正值。\(G_C-\bar K\) 同时包含网格预测方差和胞内几何方差，不能把它全计入 \(g_r\)；平均网格相位也不能把相关的边界矩阵自动替换成均匀体积质量。[PM25–PM30 及第 7 节](../work/pivotal-mass-response-batch-05.md)

## 5. 真实磁源与保留场：四阶精度及正缺陷响应

### 5.1 磁化协方差亏损统一控制两个物理量

实际 Fisher 亏损是
\[
 S_L(\theta)=v_L-\operatorname{Var}_{\mu_{L,\theta}}X_L.
\]
正源 Lee–Yang 表示直接给出，对每个固定 \(A\) 和 \(|\theta|\le A\)，
\[
 c_A\delta_L\theta^2\le S_L(\theta)
       \le\frac12\delta_L\theta^2,
 \qquad R_L''=S_L,\quad E_L'=\theta S_L.
 \tag{B5.18}
\]
所以 \(R_L,E_L\asymp_A\delta_L\theta^4\)。有限磁强的非 Gaussian 响应和零磁场四阶缺陷在统一紧强度区间内相互控制，并未据此得到 \(\inf_L\delta_L>0\)。[PF8–PF14](../work/physical-source-drift-batch-05.md)

### 5.2 保留均值与随机方差的联合响应

对任意 \(r\le\lfloor L\rfloor\)，沿用原网格信息 \(\mathcal F_r\)，令
\[
 P=E_0[X_L\mid\mathcal F_r],\quad
 Q=\operatorname{Var}_0(X_L\mid\mathcal F_r),\quad D=v_L-Q,
 \qquad
 \varepsilon_{r,L}=
 \left(\frac{\chi_r}{\chi_{\lfloor L\rfloor}}\right)^{3/2}
 \left(\frac rL\right)^{3/2}.
\]
实际磁源下的网格法则由完整条件压力 \(K_r(\theta)\) 倾斜。比较法则 \(\widehat\nu_\theta\) 则以 \(e^{\theta P+\theta^2Q/2}\) 倾斜，完整保留 \((P,Q)\) 的联合分布。它们不是同一法则。

原条件胞的四阶累积量预算，加上完整四阶对数配分函数微分式、退火后的自旋翻转对称性，给出
\[
 |\partial_\theta^j(p_L-\widehat p_{r,L})|
       \le C_A\varepsilon_{r,L}|\theta|^{4-j},
       \quad 0\le j\le3,
 \qquad
 |p_L^{(4)}-\widehat p_{r,L}^{(4)}|\le C_A\varepsilon_{r,L}.
 \tag{B5.19}
\]
这比旧的路径上立方误差多了一项实际证明：先控制退火压力的四阶导数，再从共同的低阶系数积分。它没有把路径上三阶项错误地宣称为零。[PF10–PF24](../work/physical-source-drift-batch-05.md)

比较法则的保留 Fisher 泛函为
\[
 \mathfrak F_{r,L}(\theta)
 =E_{\widehat\nu_\theta}D
  -\operatorname{Var}_{\widehat\nu_\theta}(P-\theta D).
\]
新估计给出
\[
 |\mathfrak F_{r,L}(\theta)-S_L(\theta)|
       \le C_A\varepsilon_{r,L}\theta^2.
 \tag{B5.20}
\]
因此在 \(\varepsilon_{r,L}\le c_A\delta_L/(2C_A)\) 时，保留场具有统一的正 Fisher 响应。若一条分支已经满足 \(\delta_L\ge\delta_0>0\)，任何次线性网格 \(r/L\to0\) 最终均可用；此前提仍未在原模型中建立。[PF21–PF28](../work/physical-source-drift-batch-05.md)

### 5.3 对固定磁强一致的物理漂移预算

将 \(a_xa_yH_{L,\theta}(x,y)\) 归一化为实际亏损位置对法则，记
\(T=(|x|^2+|y|^2)/L^2\)、\(m_L^{\rm def}(\theta)=ET\)。对更宽的高斯源使用 GHS，并保持同一个 \(\Gamma_L\)，得到
\[
 E e^{T/2}\le C_A/\delta_L,
 \qquad E T^j\le C_{A,j}[1+\log(C_A/\delta_L)]^j,
 \quad 0<|\theta|\le A.
 \tag{B5.21}
\]
右边没有 \(\log(1/|\theta|)\) 损失。由实际源尺度导数可得
\[
 \partial_{\log L}E_L(\theta)
 =\theta^2S_L(\theta)(m_L^{\rm def}(\theta)-k_L),
\]
\[
 |\partial_{\log L}E_L(\theta)|
 \le C_A\theta^4\delta_L[1+\log(C_A/\delta_L)].
 \tag{B5.22}
\]
结合第 2 节的新平移恒等式，剩余项被进一步写成
\[
 \theta^2S_Lm_L^{\rm def}
   =3E_L+W_L-I_L+O_A(\theta^4e^{-c_A L}).
 \tag{B5.23}
\]
现在未闭合的固定磁强漂移是 \(3E_L+W_L-I_L-k_L\theta^2S_L\) 的长期抵消，而不再包含未估计的中心误差。仍没有符号、可求和性或收缩估计。对更高物理导数也没有无条件重复使用 GHS，因为它并未给出所需的三阶磁化响应单调性。[PF31–PF39](../work/physical-source-drift-batch-05.md)；[MC33–MC35](../work/magnetic-center-virial-batch-05.md)

## 6. 对完整题面的推进与仍未解决的量词

| 原题要求 | 本批实际增加的控制 | 仍需证明 |
| --- | --- | --- |
| 固定纯幂、固定常数 | 二点曲率中的中心误差指数可积；高斯探针纯幂振幅可精确转移到原径向参考函数 | 相对半径曲率的长期可求和控制，或另一种足以固定振幅的原模型机制；\(\kappa=3-\Delta_\sigma\in(2,5/2)\) 及固定正振幅 |
| 真正跨物理尺度的一致性 | 固定有限磁强、全部实 \(M\ge L\) 的 B5.3；明确的维数 3 体积项与正分离响应 | 未知 \(\Gamma_L\) 比值和剩余有符号漂移的长期控制 |
| 全序列唯一性及全部混合矩 | 保留真实均值与随机方差的四阶压力转移；前批有小缺陷分支的有符号场与路径控制 | 正缺陷分支的全序列选择、协方差选择及强 \(\mathcal S'\) 的唯一极限 |
| 非高斯性 | 有限磁强亏损与 \(\delta_L\) 统一等价；原 FK 界面能量给出几何保留量的定量入口 | 临界尺度上的非消失缺陷，或足够强的原界面质量增长 |
| OS、离对角核及完整共形协变 | 原模型的整数平移被用于可积中心误差和磁源恒等式 | 全部目标公理、聚类、光滑点核、固定二点标准化、旋转与特殊共形协变仍需完整构造 |

后续优先研究两个原模型量：二点相对半径曲率 \(\operatorname{Var}T-ET\) 的可积性，以及 B5.23 中分离响应与磁强/尺度弹性的长期平衡。原 FK 全边界面能量提供了寻找严格增益的另一条具体入口。单纯重复中心 Poisson 误差估计、重复有限图枚举或把 B5.4 的复合量单调性重新表述为归一化极限，都不会补上这些缺项。

## 7. 证明、复核、来源与有限检查

| 冻结主稿 | 作者与贡献 | 完整非作者复核 |
| --- | --- | --- |
| [TP：二点尺度响应](../work/two-point-scale-response-batch-05.md) | curvature05；root 的范围提醒不构成该证明的共同推导 | [root 完整复核](../msg/review-two-point-scale-response-batch-05.md) |
| [PM：原界面质量及精度](../work/pivotal-mass-response-batch-05.md) | geometry05；root 提供原 \(G_C\) resolvent 推论，按共同贡献记录 | [curvature05 完整复核](../msg/review-pivotal-mass-response-batch-05.md) |
| [PF：真实磁源及保留响应](../work/physical-source-drift-batch-05.md) | flow05；root 提供固定磁强一致的宽源 GHS 改进，按共同贡献记录 | [geometry05 完整复核](../msg/review-physical-source-drift-batch-05.md) |
| [MC：平移中心与有限磁强尺度比较](../work/magnetic-center-virial-batch-05.md) | root 与 flow05 共同推导；另有明确标注的 [协作者全文核对](../msg/magnetic-center-virial-collaborative-check-batch-05.md) | [curvature05 完整复核](../msg/review-magnetic-center-virial-batch-05.md)，披露其 TP 前置结果作者身份，但未参与 MC 推导 |

四份证明均经过完整非作者逐式复核；这些是团队内部的独立推导记录，不是外部同行认证。报告的 [范围复核](../msg/review-batch-05-report.md) 另行检查参数、量词、来源与作者角色，不计为底层证明的额外独立复核。

本批只新增并各运行一次两项必要的精确计算：[原 pivotal 精度检查](../check/check_pivotal_precision.py) 与 [真实磁源四阶压力检查](../check/check_physical_source_drift.py)。保存结果分别有 **2,234** 和 **480** 条精确有理数断言，合计 **2,714**；没有浮点扫描。前者覆盖同质及异质边参数、全部混合边界符号和全部边能量；后者核对实际磁化协方差、独立形式压力展开、四阶对数微分、Fisher/熵及物理导数系数。TP 与 MC 是解析证明，没有为重复验证而另加程序，审稿人也未重跑已经成功且无矛盾的检查。有限图计算没有测试三维临界指数、缺陷下界或全序列极限。[检查说明](../check/README.md)

本批从实际远端提交 `b30254c00b4bf9e5e6e52951ba0e11b69f0fa8d9` 固定只读来源。二点 Gaussian 的基本尺度界已经出现在平等 unit 3.3.7 的 scale-density 与 3.3.5 的 growing-scale 稿中，本批明确归还该优先性，并对实际使用的正性与 Poisson 步骤在 TP 中重建证明。其他 unit 的临界滑动、Gaussian 观测信道、原随机流簇质量及温度窗结果只按实际阅读范围记录，未把未核清的祖先定理导入本批。主来源还复核了适用于一般铁磁图和非负非均匀磁场的 GHS、全实磁场协方差界，以及 Beta/Gamma 积分的具体适用范围；没有借用二维或四维的尺度极限定理。

[第五批来源账本](../input/batch-05-source-ledger.json) 绑定原题、冻结正文、复核与检查的内容哈希；[尝试与来源记录](../msg/batch-05-attempts-and-source-intake.md) 保留具体失败机制、未采用结论及下一批可接续的原模型缺项。发布时另保存实际父提交、逐文件回读、并发非强制更新及单元外零变更记录。
