# 研究状态

日期：2026-10-12。当前为第十七批，从已同步的 5bde89b9 开始，起始工作树干净。恢复时已再次完整阅读 [ENTRY](../ENTRY.md)，保留 [固定题面](../input/problem.md) 的完整目标。上一批的均匀能量、增长体观测与局部偶融合构成实质进展。本批将融合行为推进到同一原亏损控制的显式宽度，取得完整体记录在亏损负幂窗口的源预测及其强度趋于无穷的连续极限，还证明 susceptibility 尺度的实际亏损时钟、四荷分量的 connected 局部相遇比较和有限 cylinder 的热矩阵元桥接。**本批未判定 \(A_c\) 的符号；完整联合命题尚未解决，完成一个研究批次不等同于达成目标。**

## 完成条件

| 原题要求 | 当前证据 | 判断 |
| --- | --- | --- |
| 指定 \(\mathbb Z^3\) 最近邻、零场、临界自由无限态 | 本批原模型推导均保持该状态；有限图和改变 Hamiltonian 的结果另行注明 | 模型未替换 |
| 存在固定 \(\Delta_\sigma\in(1/2,1)\) 和固定 \(c>0\) | 已证明 Coulomb 端点振幅 \(A_c\ge0\) 存在；其是否为零及零分支的异常指数、幅度仍未知 | 未完成 |
| 全部实网格 \(a\downarrow0\) 的 \(\mathcal S'\) 场律收敛 | 经典 \(\Delta=1/2\) 归一化已有完整 Gaussian-or-zero 极限；原题允许范围内的非退化场尚未构造 | 未完成 |
| 任意阶实 Schwartz 混合矩收敛 | 经典归一化已有全部矩收敛；原题的固定异常归一化仍未确定 | 未完成 |
| 至少一个非高斯边缘律 | 真实局部插入与原能量已有正全自旋重叠，负 clock 项有原亏损上界；投影后的非二次正下界及原 native 宏观容量下界仍缺失 | 未完成 |
| 完整 OS 性质，包括欧氏不变、反射正性和聚类 | 继承 tangent 与奇偶聚类结果保留其量词；原题的完整场仍未构造 | 未完成 |
| 光滑分离点函数、单位 Riesz 二点和全部 Möbius 协变 | 分离点解析性有继承证明；次二次信息判据仍未支付，优化正包络也有二次代价。固定归一化与全律相似协变仍缺失 | 未完成 |
| 或：严格否定确切模型与存在量词 | 若 \(A_c>0\)，已证明原题全部允许指数均不紧；尚未证明这一前提，故没有实际否定 | 未完成 |

这份逐项判断是完成审计的当前结果：证据不足以将目标标记完成。工作仍在推进，不存在需要 Owner 补充资料才能继续的已确认阻塞。

## 第十七批显式融合与原四阶抵消

[定量融合](../work/quantitative-fusion-response.md) 保持原临界态、原块平均
\[
m_R(x)=R^{-3}\sum_u\rho((u-x)/R)\sigma_u,
\qquad
W_{N,R}=N^{-2}\sum_xh(x/N)
\bigl(m_R(x)^2-E m_R(x)^2\bigr),
\]
以及一个固定正 envelope 的 raw classical deficit
\(d_N=-\kappa_4(N^{-5/2}\sum g(x/N)\sigma_x)\to0\)。新的确定性常宽管只含 \(O(R)\) 个顶点和 incident edges，同时保持二顶点连通性。准确双副本／FK completion 因此将两对源自旋的远距 covariance 交给两条 native 边，代价为 \(e^{CR}\)，而非填满三维盒的 \(e^{CR^3}\)。不同颜色的任意入口都由 Menger 重接，完整簇权重和条件 normalizer 保留。

近处 pairing 方差为 \(O(R^{-2})\)，远处使用前批原能量行和速率，得到
\[
\boxed{
E W_{N,R}^2
\le C\left[\frac RN+e^{C_0R}(N^{-1}+d_N^{1/7})\right].
}
\]
令 \(L_N=\log(1/d_N)\)。Contact 下界 \(d_N\ge cN^{-7}\) 支付全部实数尺度，并给出明确宽度
\[
\boxed{
R_N^-={L_N\over14C_0},\qquad
E W_{N,R_N^-}^2\le C[L_N/N+d_N^{1/14}]\to0.
}
\]
另一端先用完全相同的 lattice covariance 构造 Gaussian comparator。正 Wick 余项与原二次系数的 cap 给每个固定阶数
\[
\left|E W_{N,R}^p-E(W_{N,R}^{\mathrm G})^p\right|
\le C_p d_N(N/R)^{3p}.
\]
实际 centering 的各次幂已显式支付。对任意 \(R\to\infty\)、\(R/N\to0\)，Gaussian comparator 的精确 cell covariance 在 Hilbert–Schmidt 范数中趋于 Coulomb 核；无需原二点收敛速率，也没有变宽 Riemann 误差。故同一明确宽度
\[
\boxed{R_N^+=Ne^{-\sqrt{L_N}}}
\]
使原 \(W_{N,R_N^+}\) 按场边缘律及全部固定阶矩趋于
\(W(h)=\langle:\!\mathsf G_{A_c}^{2}\!:,h\rangle\)。

两种宽度还定位了原四阶张量的一份实际抵消。若 \(a_{uv}\) 是原块平方的二次系数，则
\[
\mathcal H_{N,R}=-\sum_{u,v,s,t}a_{uv}a_{st}U_4(u,v,s,t)
=\operatorname{Var}W_{N,R}^{\mathrm G}-\operatorname{Var}W_{N,R}.
\]
在 \(A_c>0\) 上，它于 \(R_N^-\) 趋于
\(2A_c^2\iint h(z)h(w)|z-w|^{-2}\,dz\,dw>0\)，于 \(R_N^+\) 趋零。这里的权重集中于两对靠近的格点，不能替换成原光滑源的四次张量积，因而不提供原整体亏损的正下极限。两段之间的范围仍未控制。已有更强的 scalar native-capacity 下界 \(\delta_N\gtrsim1/\log N\) 没有被重复报告为新结果。

## 第十七批亏损负幂窗口的完整体源预测

[完整源预测](../work/energy-observation-response.md) 在原 bulk 微观格点以率 \(a=N^{-2}\) 放置独立首次时钟，删除同一双 vacuum current 的完整分量。保留原 classical source \(U_N=N^{-5/2}\sum f(x/N)\sigma_x\)，允许其支撑在观测盒 \(D\) 外。继承的 rooted flow 与 backward ridge 在任意有限 observer 上成立；本批重新支付三维空间常数。

原 profile 的准确平方跳跃和，受
\(T\iint C_N(u,v)\mathcal U_N(u,v)\,du\,dv\) 控制，其中
\(C_N\le C/(|u-v|+N^{-1})\)、\(0\le\mathcal U_N\le C\)、\(\int\mathcal U_N\le Cd_N\)。在 \(\varepsilon=d_N^{1/3}\) 分开近远区域，给 \(CTd_N^{2/3}\)，没有 plane trace 损失。每个实际 remainder 上的
\(\|K\|_{2\to\infty}\le CN^{-3/2}\) 与 covariance block 正性，又将 ridge coefficient 控制为
\(CN^{-3/2}(\eta^{-1}+\eta^{-3/2})\)。在 \(\eta(t)=(T-t)^{-1}\) 下，原 drift 准确取消，取得
\[
\boxed{
0\le\sup_{t\le T}[E\ell_t-q_N(t)]
\le CT^2(1+T)^3d_N^{2/3}.
}
\]
这里的无限态 current gap 明确保留有限自由盒的下述顺序：固定 \(N,T\)，再对准确有限 gap 取上极限。无需假定一个无限自适应 current history。

对实际完整 Gaussian record
\(Y_{N,t,x}=\sqrt t\,\sigma_x/N+\xi_x\)，单个 fair sign 的 Gaussian reliability 满足 \(q'(s)\le1-q(s)\)，故 \(q(s)\le1-e^{-s}\)。准确 binary conditional regression 使其 explained variance 不超过同一首次时钟的 erasure record；这是平方误差比较，不是 Blackwell 比较。因此实际 posterior mean 与全坐标最佳线性预测满足
\[
\boxed{
\sup_{t\le T}
E\left|E[U_N\mid Y_{N,t}]-\widehat U_{N,t}^{G}\right|^2
\le CT^2(1+T)^3d_N^{2/3}.
}
\]
允许 \(T_N=o(d_N^{-2/15})\)，例如 \(T_N=d_N^{-1/15}\) 给误差 \(Cd_N^{1/3}\)。这比完整记录律的前批双对数窗口大，但只控制源预测。所有空间估计都由原 \(G_c\) 和 raw \(d_N\) 支配，故对整条实际冷却路径一致，参照始终使用当前 \(Q_s\) 的 covariance。若源完全在观测盒内，另有初等重建尾 \(C/t\)，合并后给全部 \(t\ge0\) 的统一误差 \(Cd_N^{2/15}\)。

本批还为原平移不变临界态支付了增长精度的连续参照，无需二点收敛速率。在 \(A_c>0\) 上，原 axis atom、离轴下比较和 finite-energy 下界给整个 Brillouin zone 上
\[
\frac c{\mathscr E(k)}\le g_c(k)\le\frac C{\mathscr E(k)}.
\]
精确 cell Fourier alias 恒等式因此使全部微观线性滤波器的 covariance norm 与 \(\dot H^{-1}\) norm 一致可比。最优滤波器在 \(\dot H^{-1}\) 中弱紧；其支撑固定在 \(\overline D\)，使 Fourier transform 在有界频段上一致收敛。结合已经支付的 Schwartz covariance 收敛、原 spectral density 的 vague 极限及频率尾界，得到带边界 charge 的完整变分 passage。Box 内光滑源通过向内缩放和 mollification 稠密，故
\[
q_N(\infty)\to
\operatorname{Var}E[\mathsf G_{A_c}(f)\mid\mathscr F_D^{\mathsf G}],
\qquad
q_N(t_N)\to q_D(f)\quad\text{对任意 }t_N\to\infty.
\]
零振幅分支直接由 \(q_N\le\operatorname{Var}U_N\to0\) 处理。这里的 \(q_N(\infty)\) 仍是全自旋的**线性**预测基准，不是实际全自旋 posterior 的 explained variance。

再将连续最优预测以实际光滑 noisy readout 作均方逼近，得到当 \(t_N\to\infty\)、\(t_N=o(d_N^{-2/15})\) 时，原源、实际后验均值及其残差联合趋于连续 Gaussian 场、域内条件均值及独立于域内场的 Gaussian 残差。Conditional Jensen 和原全阶 moment bound 还支付全部固定阶混合矩。它不证明对任意变化的微观 record statistic 稳定独立，也不证明整个随机条件律或随机条件方差收敛；隐藏的偶信息和特定原能量重建仍未控制。

## 第十七批实际 connected 时钟与四荷分量

[原亏损时钟](../work/connected-clock-response.md) 沿用窄 mixed-sixth 正性和准确 product-cumulant 恒等式。对原源 \(X_a=\sum a_u\sigma_u\)，令 \(F_u=E(X_a\sigma_u)\)、\(H_u=-\kappa_4(X_a,X_a,X_a,\sigma_u)\)。每个 pair 的 connected 导数满足
\[
0\le C_{uv}^{(a)}
\le4(F_vH_u+F_uH_v),\qquad
\sum_u a_uH_u=\Delta_a.
\]
在覆盖全部实际冷却边端点的正 envelope 上，热响应系数逐点不超过 \(C\chi_N a_u\)，原 critical normalizer 在该比率中准确取消。因此整条实际局部冷却 \(0\le\theta\le1\) 满足
\[
\boxed{
0\le-\partial_\theta\log\Delta_g(\theta)\le C\chi_N,
\qquad
D_g e^{-C\chi_N\theta}\le\Delta_g(\theta)\le D_g.
}
\]
这将前批体积量级的时钟降至 \(\chi_N\le CN^2\)，不需要正振幅或改变温度的势下界。原紧支撑 \(f\) 可能在端点为零，故只保留经原整数平移比较支付的
\[
0\le-\Delta_f'\le C\chi_N\Delta_f^{3/4}D_f^{1/4},
\qquad
\Delta_f(\theta)\ge D_f(1-C\chi_N\theta)_+^4.
\]
同一估计控制局部 pair 负项，但不覆盖 quartet 的八标签 covariance。

[四荷分量稿](../work/connected-clock-component.md) 则直接处理 covariance 的均值乘积。准确 \(\mathbb Z_4\) Fourier current 的源律按原非负四源系数和 \(\mathsf Z(m)\) 加权，再以原 \(\Delta_\theta\) 归一化。每个非恒定四正荷项的全部源都在同一非零 current 分量 \(S\) 中；四标签重合的恒定项保留并指定 \(S=\varnothing\)。

若 \(S\) 避开实现局部 charge \(q\) 的 native flow 支撑 \(D\)，外部 current 恰为删去 \(S\) 后的 normalized sourceless law。其 character expectation 不超过原全图的值，所以这部分对 connected covariance 的贡献非正。有限 flow 比率只用于剩余的相遇部分，给
\[
\boxed{
0\le\operatorname{Cov}^{\rm clk}(2\cos(q\cdot\phi),F_X)
\le C_q\Delta_\theta\,\mathbb P_{4,\theta}(S\cap V(D)\ne\varnothing).
}
\]
完整局部负项因而至多为
\(C\Delta_\theta\mathfrak M_{N,\theta}(W_B)\)，热 logarithmic 导数至多为 \(C\mathfrak M_{N,\theta}(Y_B)\)。无限态中的 \(\mathfrak M\) 明确定义为固定 observer 上的有限自由盒占据期望下极限；物理 covariance 先以实际有界冷却密度收敛，没有假定一个未支付的无限分量局部化定理。两个不同上界不会给出 \(\mathfrak M\le C\chi_N\)；所需占据控制和负响应正下界仍缺失。

## 第十七批原 spin excitation 的热矩阵元

[热矩阵元](../work/thermal-matrix-response.md) 保持有限横截面 \(A=L^2\) 上的原 Ising transfer \(T_\beta=e^{\beta B}\)。若 \(v_0\) 是 Euclidean-unit Perron vector，实际 Doob chain 为
\(P(s,t)=T(s,t)v_0(t)/(\lambda_0v_0(s))\)，其 stationary pair law 为 \(\rho\)。令 \(u=v_0'/v_0\)，准确 transition score
\[
S(s,t)=B(s,t)-E_\rho B+u(t)-u(s)
\]
满足 \(E(S\mid s)=0\) 和 \(E_\rho S^2=\partial_\beta^2\log\lambda_0=A p_L''\)。它与 stationary pair score 不同，ground-state 导数不能丢弃。

对归一化 odd eigenfunction \(Pf=rf\)、\(E_\pi f^2=1\)，Feynman–Hellmann 与上述条件均值抵消给
\[
r'=E_\rho[Sf(s)(f(t)-rf(s))],
\]
\[
\boxed{
(r')^2\le A p_L''J_L,
\qquad
J_L=(1-r^2)E_\pi f^4-\operatorname{Dir}(f^2)
\le(1-r^2)E_\pi f^4.
}
\]
新桥接付出了实际质量间隙因子，但仍含面积。对应 \(\tau_L=r+r^{-1}-2\)，右侧再乘 \((1-r^2)^2/r^4\)。独立竖向 Ising 链的准确 benchmark 说明，即使 \(E f^4\le3\)，这一 Cauchy–Schwarz 仍会损失整个面积；投影到其线性能量响应空间后才恢复所需因子。这个非目标 benchmark 只辨认估计的损失，不是否定原模型。

Walsh 表示中，实际 even／odd parity 块均有严格正的 Perron kernel。这证明 leading odd mode 的简单性和 spin 可见性，并保留准确 source residue
\(Z_{w,L}=2\sinh(m_L)|\langle v_o,M_wv_e\rangle|^2\)。在一个横向格点切换 subset parity，将 odd kernel 恰写成 even kernel 的单列对角 Feynman–Kac 倾斜。其一半插值是物理列加热，另一半要求 transmission \(t_x>1\)，不能继续调用原 \(J\le\beta_c\) 真空能量界。

固定源的谱测度可按既有 Hausdorff 机制通过横截面 exhaustion；leading 权重、eigenfunction 和热导数并不因此自动通过。前批 \(m_\beta p''(\beta)\to0\) 没有支付这里的面积或能量投影。新的原公式缩小了所缺矩阵元的范围，仍未给出无限三维 spin mass 的新导数界。

## 第十六批均匀温度的原能量与比热

[原能量谱](../work/native-energy-spectrum.md) 直接在每个 homogeneous \(\beta\in[\beta_0,\beta_c]\)、\(\beta_0>0\)，使用其实际源方差 \(V_{\beta,N}\)、源势和 bubble。对覆盖能量盒的固定正 plateau 源 \(M_N=\sum_xg(x/N)\sigma_x\)，令
\[
d_N=-\kappa_{4,c}(M_N)/N^{10}\to0.
\]
这是原临界经典归一化的 raw deficit，两振幅分支都趋零。新证明保留
\[
V_{\beta,N}\asymp N^3\chi_{\beta,N},\qquad
a=\chi_{\beta,N}/N^2,\quad b=B_{\beta,CN}/N,\quad b\le C\sqrt a.
\]
有限 native response 在准确方差取消后给
\(\mathcal A\le CN^2\sqrt{\delta_\beta b}\)，同一温度的 plateau 则支付 \(\sqrt{V_{\beta,N}}/W_e\le CN^3\)。原 Gram 分散和普通 Lebowitz 分别给 \(N^{-1}+(\delta_\beta b)^{1/4}\) 与 \(b\) 上界。结合 raw \(D_{\beta,N}\le D_{c,N}\)，在 \(b=d_N^{1/7}\) 处分开，得到
\[
\boxed{\sup_{\beta_0\le\beta\le\beta_c}
N^{-4}\operatorname{Var}_\beta(E_N)
\le C[N^{-1}+d_N^{1/7}]\to0.}
\]
这里 \(E_N\) 每条 undirected 边计一次，不带额外 \(\beta_c\)。没有把局部有界倾斜当作整格温度的密度，也没有假设能量 covariance 随温度单调。

前批完整星形的反射矩证明因此也对温度一致，给
\(K_\beta(x)=o(|x|^{-2})\) 和梯度改进。原 spin transfer 的正谱支持于 \(r\le e^{-m_\beta}\)，与 MMS 组合支付
\[
G_\beta(x)\le C(1+|x|)^{-1}e^{-cm_\beta|x|},\qquad
K_\beta(x)\le C(1+|x|)^{-2}e^{-cm_\beta|x|}.
\]
于是原 pressure 的二阶导数满足 \(p''(\beta)=\tfrac14\sum_xK_\beta(x)\) 及
\[
\boxed{m_\beta p''(\beta)\to0.}
\]
保留原整数平移 source cover \(d_M\le C(M/N)^2d_N\)，再取 \(R=L/m_\beta\)，可把它写成一个实际临界尺度的速率：
\[
\boxed{m_\beta p''(\beta)
\le C d_{m_\beta^{-1}}^{1/7}
[1+\log(1/d_{m_\beta^{-1}})]^{9/7}\to0.}
\]
所需 contact 项由 \(d_N\ge cN^{-7}\) 吸收；较大 cutoff 的代价已显式支付。此结论没有给出严格的比热指数不等式。

## 第十六批实际能量 Fourier 与正谱

同一 [原能量谱稿](../work/native-energy-spectrum.md#a-genuine-energy-fourier-axis) 将固定 oriented bond 的 covariance 视为完整局部 observable。允许镜面上的正矩表示给任意固定阶的方向差分
\[
|\Delta_v^a C_\beta(x)|
\le C_a\eta(c|x|)|x|^{-2-a},\qquad \eta(R)\to0,
\]
只在保持完整支撑投影间隔的方向使用。有限角分割同时保留 \(v\cdot x\ge c|x|\) 和 Fourier 相位下界；两次离散分部求和使 dyadic annulus 的尾可和，构造连续离零的实际密度并证明
\[
\boxed{g_{E,\beta}(k)=o(|k|^{-1})}
\]
对 \(\beta\in[\beta_0,\beta_c]\) 一致。其临界值由局部一致热极限确定，不是在零测度动量轴上任意指定代表。

选择 tangential single-layer bond，先在固定次临界温度构造完整 transverse-zero transfer。Lebowitz 与 spin mass 排除 \(r>e^{-2m_\beta}\)，故实际 Stieltjes 支持下端为
\[
\theta_\beta=2(\cosh(2m_\beta)-1)=4\tau_\beta+\tau_\beta^2.
\]
固定物理参考值的正测度 compactness，再由已确定的离零 Fourier 值识别临界测度；未求和可能发散的临界平面 covariance。最后得到
\[
\boxed{\sup_\beta\sqrt\lambda\,S_{E,\beta}(\lambda)\to0,
\qquad
\sup_\beta\frac{\nu_{E,\beta}([0,t])}{\sqrt t}\to0.}
\]
这是实际能量真空涨落谱。它与 spin excitation 中的热插入仍没有已付比较，不能单独改进 spin pole 的导数。

## 第十六批原能量与负 clock 的直接联系

[原能量重叠](../work/crossover-negative-response.md) 将上一批的局部异色路径重接推广到两个固定区域。对任意两个局部偶 monomial，准确事件是两份 overlap colour 的奇数标记均穿过两个区域、每个 FK cluster 的总标记为偶；必有正、负两条互不相交的跨域 cluster。两端有限 completion 保留外部路径，将事件接到两条指定 native 边，因此
\[
|\operatorname{Cov}(U,V)|
\le C_{U,V}\operatorname{Cov}(\sigma_e,\sigma_f)
\]
对任意固定局部偶 polynomial 成立。常数依赖固定局部支撑，和两区间距无关；真实 replica normalizer 和 cluster 因子保留。

应用到完整边界的 \(T_\theta\)，再用准确
\(E_B-\mathcal H_{B,\theta}=\tfrac12K_\theta E_B\) 与局部正响应，得到
\[
\boxed{\begin{aligned}
\operatorname{Var}_\theta T_\theta&\le C[\operatorname{Var}_\theta E_B+N^3],\\
\operatorname{Cov}_\theta(T_\theta,E_B)&\ge c\operatorname{Var}_\theta E_B-CN^3,\\
\operatorname{Var}_\theta E_B&\le C[\operatorname{Var}_\theta T_\theta+N^3].
\end{aligned}}
\]
因此超过足够大 \(N^3\) 误差的原能量方差，有固定正比例被这个特定 \(T_\theta\) 的线性投影保留。原 heat-bath filter \(P_s\mathbf1_{[0,\lambda)}(K_\theta)\) 有同类比较，但误差扩大为 \(CN^3(1+s+\lambda^{-1})\)。真实交叉归一化还乘 \((\theta_N^*)^2\)，该量仍未被控制。

同稿在准确 \(\mathbb Z_4\) Fourier flow 中沿固定 native 路径搬动局部中性 charge。正 edge coefficient 的比值一致有界，实际 character partition sums 因而给
\[
0\le\Lambda_C,C_P\le C\Delta_\theta,
\qquad
\int_0^{\theta_N^*}\mathcal N_T\,d\theta
\le C\min\{1,N^3\theta_N^*D_0\}.
\]
该上界不支付减去 means 后的 covariance 下界，也尚无速率让右侧自动趋零。全自旋正重叠未被转成带噪非二次响应的正下限。

## 第十六批明确增长的完整体观测

[增长的体观测](../work/growing-bulk-response.md) 在固定观测盒使用 \(Y_x=\sqrt\alpha\,\sigma_x/N+\xi_x\)，参照保持当前真实 covariance \(C_{N,\nu}\)。原正 envelope 的 raw deficit \(d_N\) 对每个零场 ferromagnetic weakening 支配第四亏损。全阶 Wick remainder 的 \(L^1\) 由 \(d_N\) 控制，Coulomb kernel 则给一致 \(L^{5/2}\)；插值和全部 chaos 求和取得准确小强度锚点
\[
\sup_\nu\|L_{N,\nu,\alpha_0}-q_{N,\nu,\alpha_0}\|_{L^2(\gamma)}
\le Cd_N^{1/6}.
\]
原白参照似然预算另给 \(p_\alpha-1\asymp(1+\alpha)^{-2}\) 与 \(\|\nabla(L-q)\|_{p_\alpha}\le C\alpha\)。精确 OU 降强度、显式 sector harmonic measure 和短时间梯度界组合，得到
\[
\boxed{\sup_\nu\|P_{N,\nu,\alpha}-N(0,I+\alpha C_{N,\nu})\|_{\rm TV}
\le\frac C{1+\alpha}
+C\exp\{-c e^{-C\alpha\log(2+\alpha)}\log(1/d_N)\}.}
\]
因此 \(\alpha_N\to\infty\)、\(\alpha_N\log(2+\alpha_N)=o(\log\log(1/d_N))\) 支付完整记录比较，包括整条真实冷却交叉路径。一个明确选择是
\(\alpha_N=\sqrt{\log\log(e^e+d_N^{-1})}\)，不是未定的对角选择。换成 continuum covariance 还需单独条件 \(\alpha_N\|C_{N,c}-C\|_{\rm HS}\to0\)。

这仍是端点 TV 控制，不能对温度求导。由于 \(d_N\ge cN^{-7}\)，该窗口远小于 \(\log\log N\)。现有 sufficient energy recovery 上界为 \(C(\theta_N^*)^2N^5/\alpha_N\)，对 \(E_B/N^2\) 则为 \(CN/\alpha_N\)；两者尚未被新窗口支付，没有把这些 sufficient 条件报告成必要门槛。

## 第十六批固定局部偶场与介观融合

[局部偶融合](../work/local-even-fusion.md) 用两区域比较及原 bond-energy little-o，证明每个固定局部偶 observable 都有
\[
|\operatorname{Cov}_c(\Psi,\tau_x\Omega)|=o(|x|^{-2}),\qquad
N^{-2}\sum_xh(x/N)(\tau_x\Psi-E\Psi)\to0\text{ in }L^2.
\]
任意实际 record 的条件投影也趋零。结论不需要其 Walsh 系数同号，且包括局部 heat-bath rate。普通更新率自平均本已由旧 \(O(r^{-2})\) 界支付，未被再次报告成动态极限定理。

若 \(A_c>0\)，取原 block average \(m_R(x)=R^{-3}\sum_y\rho((y-x)/R)\sigma_y\)，构造同一实际量
\[
W_{N,R}(h)=N^{-2}\sum_xh(x/N)[m_R(x)^2-E m_R(x)^2].
\]
每个固定 \(R\) 时它趋零；每个固定 \(\epsilon>0\)、\(R=\epsilon N\) 时，原完整 Gaussian 场定理、明确的 Riemann 误差和高矩给出其平滑 Wick-square 极限。随后 \(\epsilon\downarrow0\) 的 Gaussian \(L^2\) 极限有严格正方差 \(2A_c^2\iint h(x)h(y)|x-y|^{-2}dxdy\)。两次分开的合法对角化给真实宽度
\[
R_N^\pm\to\infty,\quad R_N^\pm/N\to0,
\qquad W_{N,R_N^-}\to0,\quad W_{N,R_N^+}\Longrightarrow:\!\mathsf G^2\!:(h)\ne0.
\]
正振幅分支因此迫使融合不一致。这不是对该分支的矛盾；只有额外支付一个排除这两种序列的 uniform fusion 估计，才能据此选择振幅。

## 第十五批无条件原能量与完整换律

[真实冷却路径的原能量](../work/crossover-energy-response.md) 仍使用
\[
E_B=\beta_c\sum_{e:e\cap B_N\ne\varnothing}\sigma_e,
\qquad dQ_\theta=\frac{e^{-\theta E_B}}{\mu e^{-\theta E_B}}d\mu,
\]
并保留 crossing 边和原临界源 normalizer。在 \(A_c>0\) 上，任意 observer 的原分量质量式取消了源势分母，给出
\[
\mathcal A_\theta^{\rm env}
\le CN^2\sqrt{\Delta_\theta^{\rm env}}
\le CN^2\sqrt{D_N^{\rm env}}
\qquad(0\le\theta\le\theta_0<1).
\]
此处不要求冷却后的 envelope 方差有正下界。标记边的 Gram 分散再用
\(A_e\le CW_e^2\)
消去未知势下界，得到
\[
\operatorname{Var}_{Q_\theta}(E_B)
\le C[N^3+N^{7/2}(\mathcal A_\theta^{\rm env})^{1/4}]
\le C[N^3+N^4(D_N^{\rm env})^{1/8}].
\]
另一分支 \(A_c=0\) 由 \(G_c(x)=o(|x|^{-1})\)、GKS 与 Lebowitz 直接给
\(\operatorname{Var}_{Q_\theta}(E_B)\le CN^3\sum_{|z|\le CN}G_c(z)^2=o(N^4)\)。两支合并后是无条件的
\[
\boxed{\sup_{0\le\theta\le\theta_0}
N^{-4}\operatorname{Var}_{Q_\theta}(E_B)\to0
\quad\text{对每个固定 }\theta_0<1.}
\]

准确完整自旋对称相对熵满足
\[
\mathfrak D_N(\theta)
=\theta\int_0^\theta\operatorname{Var}_{Q_u}(E_B)\,du.
\]
因此固定 \(0\le\theta\le T/N^2\) 的双向相对熵与 TV 一致趋零，现在无需选择振幅分支。正振幅分支中，截断 homogeneous susceptibility 支付
\(W_e\ge cN^{-1/2}\)
于 \(\theta N^2\sqrt{D_N^{\rm env}}\le c\) 内，进一步有
\[
\boxed{\theta_NN^2[N^{-1/2}+(D_N^{\rm env})^{1/8}]\to0
\ \Longrightarrow\
\sup_{0\le\theta\le\theta_N}\mathfrak D_N(\theta)\to0.}
\]
这是原完整自旋律的幂次稳定窗口。真实 \(\theta_N^*\) 尚未被证明处于其中；在其归一化下仍留下未受控的
\((\theta_N^*N^2)^2[N^{-1}+(D_N^{\rm env})^{1/8}]\)。一致 bare-energy 小量没有被改称交叉能量的紧性或上积分性。

## 第十五批点态能量与原热谱

[临界能量与原谱速率](../work/native-critical-rate.md) 对完整中心化六边星形
\[
b_x=\sum_{|u-x|_1=1}(\sigma_x\sigma_u-E_c\sigma_x\sigma_u),
\qquad K(x)=E_cb_0b_x
\]
使用 coordinate 和 diagonal 的原 lattice reflection positivity。完整支撑与镜面有距离 \(c|x|\)，两个 shifted Hankel 形式都保持正性；原矩表示给出
\(|K(x+e_i)-K(x)|\le C|x|^{-3}\)。这个步骤没有假设 composite MMS。

前节的方差和 \(K\ge0\) 给
\(\epsilon_n=n^{-1}\sum_{|z|_\infty\le2n}K(z)\to0\)。在半径 \(hn\) 的小盒平均并优化 \(h\) 后，
\[
\sup_{|x|_\infty=n}n^2K(x)
\le C(\epsilon_n^{1/4}+n^{-1})\to0.
\]
每一项原 bond covariance 都非负并被该星形和支配，故
\[
\boxed{\operatorname{Cov}_c(\sigma_0\sigma_u,\sigma_x\sigma_{x+v})
=o(|x|^{-2}),\qquad |u|_1=|v|_1=1,}
\]
方向一致。将此再放回反射矩界，另得 \(\nabla K(x)=o(|x|^{-3})\)；原分离星形的局部 transfer 谱满足 \(\mu_E([0,s])=o(s^2)\)。这不是 transverse-zero Fourier 轴谱，也未证明一个严格正的能量指数改进。

同稿用正 Poisson 窗口、GKS 与已有实际轴向夹逼证明
\[
S_\beta(\lambda)\le CS_c(\lambda),\qquad
\nu_\beta([0,t])\le CtS_c(t)
\]
在近临界温度和小正参数上一致成立。结合原 moving-pole 不等式，令
\(\tau_\beta=2(\cosh m_\beta-1)\)、
\(\Psi_c(t)=\int_0^tdu/[uS_c(u)]\)，得到
\[
\boxed{\Psi_c(\tau_{\beta_1})-\Psi_c(\tau_{\beta_2})
\le C(\beta_2-\beta_1),\quad
\beta_*\le\beta_1<\beta_2\le\beta_c.}
\]
原微分约束本身支付了该 improper integral 的有限性。此前优化 cutoff 只控制 \(1/S_c(\tau_\beta)\)，这里保留整个质量区间的谱变化。没有确定 \(S_c\) 的纯幂或 \(A_c\)。

## 第十五批不选振幅的原归一化热窗口

同一 [原谱速率稿](../work/native-critical-rate.md#homogeneous-window-with-the-original-critical-normalization) 用已经存在的相对自由盒捕获
\(1-V_{B_{LN}}/V_N\le C/L\)，并保留
\(V_N\asymp N^3\chi_N\)，不使用零振幅分支上不可用的 \(V_N\asymp N^5\)。令
\[
\mathcal B_N=\sum_{|x|_\infty\le N}G_c(x)^2,
\qquad\kappa_N=\sqrt{\delta_N\mathcal B_N/N}.
\]
原 sliding susceptibility 给 \(\mathcal B_R/R\le C\mathcal B_N/N\)；有限 observer 质量式与准确冷却 attenuation 于是给
\[
\boxed{\max\{1-V_N(\beta)/V_N,
\|Q_{N,\beta}-Q_{N,c}\|_{\rm TV}\}
\le C_f\min\{1,\sqrt{(\beta_c-\beta)\chi_N},
[(\beta_c-\beta)N^2\kappa_N]^{1/3}\}.}
\]
正振幅支上 \(\delta_N\to0\)，零振幅支上 \(\mathcal B_N/N\to0\)，故 \(\kappa_N\to0\) 无条件成立。原 FK 包络耦合把该窗口传给保持 \(V_N(f)^{-1/2}\) 的完整场及所有实 Schwartz 矩。它保留每个已存在的 critical subsequential limit，不声称新的纯幂 normalizer、唯一极限或零振幅支上的 Gaussian 性。

## 第十五批完整边界的局部插入预算

[边界局部转移](../work/boundary-local-response.md) 在准确双副本律中取 \(\eta=\sigma\tau\)。条件于 \(\eta\) 的 FK 键只连接同色顶点，原远源 pair／edge covariance 恰为两条异色源连通事件概率的两倍。在固定 \(5^3\) 盒中，保留两条源路径的 first entrance，再以两条互不交的内部路径连接到附近 inward 冷却边；每个合法 completion 的概率下界包含准确 cluster-count 因子及所有外部连通。

原源的宏观 buffer 保证其标记均在手术盒外，重复源标记的 covariance 为零。有限重数求和后，全部额外外壳边满足
\[
\sum_{e\in F_B^+}\operatorname{Cov}_{Q_\theta}(X^2,\sigma_e)
\le C\operatorname{Cov}_{Q_\theta}(X^2,E_B).
\]
因此 [原能量稿的局部插入部分](../work/crossover-energy-response.md#quadratic-response-budget-of-the-all-boundary-insertion) 以准确 source-contracted Gram 三角不等式得到
\[
C_T\le C\mathcal A_N(\theta),\qquad
\int_0^{\theta_N^*}C_T\,d\theta\le C(1-b_*).
\]
此前正第四残差的相对小量现升级为
\[
\boxed{\int_0^{\theta_N^*}(4\mathcal K_T-\mathcal B_T-\rho C_T)_+\,d\theta
\le C_\varepsilon(N^{-1}+D_0)\to0\qquad(A_c>0).}
\]
有限 normalized 二次加热及 ordered Wick 增量另给绝对第四响应的有限积分预算；对固定噪声 \(\varepsilon>1\)，完整 posterior 的 \(L^1\) 时间、\(L^2\) 输出长度也有界。负项有准确的正 clock covariance 表示，但其消失或正下限仍未证明。

## 第十五批任意固定强度的完整体记录

[完整体后验](../work/bulk-posterior-response.md) 沿用全部微观坐标
\(Y_{N,x}=\sqrt\theta\,\sigma_x/N+\xi_x\)。前批已支付的小强度白参照极限，结合已有 matched Sobolev／精确 Mehler 续接，给出每个固定 \(0\le\theta<\infty\) 的完整记录收敛。共同 Gaussian 参照的实际 covariance 是 \(I+\theta C\)，det2 中的 trace correction 保留；其白参照密度通常只在某个 \(L^p\)、\(p>1\)，而非无条件 \(L^2\)。

新增的直接似然预算同时使用真实输出与原白参照。令 \(m_t,\Sigma_t\) 为同一 normalized posterior mean 和 covariance。在真实创新下 \(dm_t=\Sigma_t,dB_t\)；在白参照下必须保留
\(dm_t=\Sigma_t,dW_t-\Sigma_tm_t,dt\)。DSS、FKG 给 \(\|\Sigma_t\|\le c\)、\(\operatorname{tr}\Sigma_t^2\le H^2\)；白参照中的径向漂移非正。两份径向矩预算共同推出
\[
E_\gamma L_T^{1+q},\quad E_\gamma L_T^{-q}
\le[1-2c^2T^2(q+2q^2)]^{-H^2/(4c^2)}
\]
当括号为正。原 cell covariance 的 operator／Hilbert–Schmidt 范数一致有界，所以每个固定 \(\theta\) 都允许一个统一 \(q>0\)。完整记录及原磁倾斜因此满足
\[
\boxed{\sup_{t\in K}\{D(P_{N,\theta,t}\Vert Q_{\theta,t})
+D(Q_{\theta,t}\Vert P_{N,\theta,t})\}\to0}
\]
对任意固定紧参数集 \(K\) 成立。

附加一个固定强度 \(\lambda\) 的独立原 diagonal record 可读出源加有限 Gaussian 噪声；重叠观测通过准确正交旋转保留。完整联合记录的 TV 和高矩先给 conditional noisy-source law，再于 \(N\to\infty\) 后令 \(\lambda\to\infty\)，证明完整随机源 posterior 在每个平均 \(W_p^p\) 中收敛。极限 covariance 为真实 Gaussian resolvent，原磁 normalizer 不变。没有使用任何随 \(N\) 预设增长的 \(\theta_N\) 或 \(\lambda_N\)，也未由记录熵推断未观察自旋律的熵。

## 第十四批原能量的分散与完整换律

[原能量曲率](../work/native-energy-curvature.md) 保留所有与缓冲盒 \(B_N\) 相交的原边，包括 crossing 边：

\[
E_B=\beta_c\sum_{e:e\cap B_N\ne\varnothing}\sigma_e,\qquad
dQ_\theta=\frac{e^{-\theta E_B}}{Ee^{-\theta E_B}}\,d\mu.
\]

在 \(A_c>0\) 上，新证明给出

\[
\boxed{
\operatorname{Var}_\mu(E_B)
\le CN^3\sqrt{1+\mathcal A_N^{\rm env}}
\le C[N^3+N^4(D_N^{\rm env})^{1/4}]
=o(N^4).}
\]

这里 envelope 是覆盖所有边端点的固定正光滑源，使用其原临界方差归一化；\(\mathcal A_N^{\rm env}=\operatorname{Cov}((X_N^{\rm env})^2,E_B)\le CN^2\sqrt{D_N^{\rm env}}\) 是继承的实际热响应。

新步骤使用每条标记边 \(e=\{a,b\}\) 的 DSS 正矩阵 \(Q^e_{uv}=-\kappa_4(u,v,a,b)\)。令 \(H_u=\sqrt{G(u-a)G(u-b)}\)、\(r_u=\sqrt{G(u-a)/G(u-b)}\)，单位 Gram 向量为 \(v_u\)，则准确恒等式为

\[
\operatorname{Cov}(\sigma_e,\sigma_u\sigma_v)
=H_uH_v\left[\|v_u-v_v\|^2+
\frac{(r_u-r_v)^2}{r_ur_v}\right].
\]

最近邻 GKS 保证 \(r_u\) 一致有界。正 envelope 将括号内的加权分散总量交给 \(\mathcal A_N^{\rm env}\)；将另一条能量边按距离 \(R\) 分开，近处用 Lebowitz，远处用加权重心，得到
\(\operatorname{Var}(E_B)\le CN^3[R+\mathcal A_N^{\rm env}/R]\)。
优化 \(R\) 给出上式。这是特定原能量的估计，未以任意慢偶模代替它。

完整冷却路径仍满足 \(\operatorname{Var}_{Q_\theta}(E_B)\le CN^4\)、\(0\le\theta\le1\)。因此对
\[
Y_N=(E_B-EE_B)/N^2,\qquad \epsilon_N=EY_N^2\to0,
\]
准确归一化负指数有
\[
\log Ee^{-sY_N}\le Cs^2/2,\qquad 0\le s\le N^2.
\]
它支付了临界 \(L^2\) 小量到有限指数倾斜的转移，并给出

\[
\boxed{
D_{\rm KL}(\mu\Vert Q_{t/N^2})+
D_{\rm KL}(Q_{t/N^2}\Vert\mu)
\le t\sqrt{\epsilon_N}e^{Ct^2}\to0,\qquad
\|Q_{t/N^2}-\mu\|_{\rm TV}\to0.}
\]

收敛对每个固定 \(0\le t\le T\) 一致，对象是完整无限自旋配置律。还允许
\(t_N^2=o(\log[1/(N^{-1}+(D_N^{\rm env})^{1/4})])\)
的增长窗口。该变化是有界区域内的局部冷却，未声称整格两温度自旋律具有相对熵密度。

同稿还用既有有限 clock 的实字符 covariance 正性，证明局部 Wick 余项
\[
W_C''(0)\le2bW_C'(0)+2\sum_{\{P,Q\}}A_PA_Q.
\]
保留全部边界星形和准确噪声回归后，
\[
\boxed{
(4\mathcal K_T-\mathcal B_T-\rho C_T)_+
\le(C_f/N+C_\varepsilon D_{N,0})C_T}
\]
在真实交叉区间上一致成立。正第四残差相对集成二次响应趋零；负残差、绝对残差下界、分母上界及 \(\theta_N^*\) 归一化能量紧性仍未支付。

## 第十四批均匀热窗口的实际速率

[热谱速率](../work/native-spectral-rate.md) 在 \(A_c>0\) 上保留真实有限自由盒与其原源 normalizer。继承的有限任意 observer 不等式 NB2 给
\[
E_{Q_{B_{LN}}}|S|\le CN^2\min\{L,L^2\sqrt{\delta_N}\}.
\]
与原 free-box 捕获损失 \(C/L\) 及准确冷却衰减合并后，对
\(\lambda=(\beta_c-\beta)N^2\) 有
\[
\boxed{
\max\left\{1-\frac{V_N(\beta)}{V_N},
\|Q_{N,\beta}-Q_{N,\beta_c}\|_{\rm TV}\right\}
\le C_f\min\{1,\sqrt\lambda,(\lambda\sqrt{\delta_N})^{1/3}\}.}
\]

常数对任意大的包围盒半径参数 \(L\) 一致，优化后不再限制 \(\lambda\) 固定。这证明
\[
(\beta_c-\beta)N^2\sqrt{\delta_N}\to0
\]
时完整 homogeneous 场及全部实 Schwartz 矩仍取原 Coulomb 极限，完整 native 记录也在 TV 中稳定。

继承的正源第四根 Minkowski 加整数平移覆盖另给
\[
\delta_M\le C_f(M/N)^2\delta_N\qquad(M\ge N).
\]
它是有明确二次代价的源尺度比较，未声称 normalized deficit 单调。取
\(r=(\beta_c-\beta)^{-1/2}\)、\(M=c\,r\delta_r^{-1/6}\)，得到
\[
\boxed{
(\beta_c-\beta)\chi_\beta\ge c_f\delta_r^{-1/3},\qquad
\frac{m_\beta^2}{\beta_c-\beta}\le C_f\delta_r^{1/3}.}
\]

susceptibility 加权谱在 \(t\ge c(\beta_c-\beta)\) 的概率至多为 \(C_c\delta_r^{1/3}\)，每个固定平方根热尺度坐标条带的端点概率至多为 \(C_R\delta_r^{1/6}\)。所有正阶矩及固定正分位长度至少为 \(c\,r\delta_r^{-1/6}\)。正文还保留可能更强的尾 envelope \(\sup_{s\ge r}\sqrt{\delta_s}\)，并明确质量极点与整份谱概率的区别。没有证明 \(\delta_r\) 的幂次速率或严格热指数不等式。

## 第十四批整个平面的影响与磁记忆

[平面记忆响应](../work/plane-memory-response.md) 将前批紧 patch 的原平面预测估计推广到整个平面。原梯度界 \(|\nabla G_c(x)|\le C(1+|x|)^{-2}\) 在远处给出
\[
a_{N,z}^{\rm f}\le C_F N^{1/2}/|z|,\qquad
J_{N,z}\le C_F N^{1/2}/|z|^2.
\]
结合实际边界翻转的最大值乘平均值，
\[
E_\pi|D_zM_N(f)|^2\le C_FN/|z|^3,\qquad
E_\pi\sum_{|z|>LN}|D_zM_N(f)|^2\le C_F/L.
\]
这正好支付经典指数下原先未控制的二维尾部。

令 \(\rho_N=\sup_{r\ge N}\chi_\partial(r)/r\to0\)。保留 patch 面积并优化半径，得到无条件的定量形式
\[
\boxed{
E_\pi\sum_{z\in\mathbb Z^2}|D_zM_N(f)|^2
\le C_F\rho_N^{1/5}\to0.}
\]
条件半空间的有序耦合使同一结论覆盖每个固定有限体源向量的有界 Lipschitz 函数，右侧乘以其 Lipschitz 常数平方。这里仍是原平面 marginal \(\pi\)，没有转成罕见删域律。

采用已构造的实际平面热浴形式及半群 \(P_s\)，该估计和固定截断给出：当 \(s_N\rho_N^{1/5}\to0\)，原完整平面磁似然满足
\[
\sup_{t\in K}\|P_{s_N}L_{N,t}-L_{N,t}\|_{L^2(\pi)}\to0.
\]
在 \(A_c>0\) 上，继承的有限 Gaussian trace 解码器及准确 trace 能量 \(O(N^{-1})\) 另给每个 \(s_N=o(N)\) 的同一结论。正／逆似然矩通过 Markov Jensen 保留，故包含双向 chi-squared、相对熵和 TV 收敛。热浴时钟并非 Euclidean 法向距离或三维 Glauber 时间，也未给出自由体修正为零。

## 第十四批薄边界与原接缝

[自由内部响应](../work/free-interior-response.md) 证明：每个临界支配的原键图，只要夹在边界相差 \(2k=o(N)\) 的两个自由半空间之间，其固定光滑经典源 normalizer、全部固定矩和 cumulant 与原自由半空间之差至多为 \(Ck/N\)。零源 FK 耦合的条件核在两个方向以 \(C\sqrt{k/N}\) 的 TV 误差恢复完整磁实验。证明通过移动光滑源比较端点，不微分未知的自由 covariance。

一层额外自旋还准确实现任意 boundary matching 的固定增强
\(0\le r_e\le J_*=\operatorname{arctanh}(\tanh^3\beta_c)\)，保留每条长度三路径积分产生的全部 normalizer。对于保持域的切向反射和其一维边界接缝，先删除再恢复原键，并继续增强到 \(\beta_c+J_*\)，整条路径都由薄域比较控制。

对反对称源 \(A_N=U_N-U_N\circ\vartheta\)，准确非线性恒等式为
\[
-\partial_q\log E_qe^{tA_N}
=\sum_{\rm seam}
[G_q(b,\vartheta b)-\operatorname{Cov}_{q,tA_N}(\sigma_b,\sigma_{\vartheta b})
m_{q,tA_N}(b)^2]\ge0.
\]
其整段积分至多为 \(C_Tt^2/N\)。场路径的二次优化还支付原未增强自由态的端点估计
\[
\boxed{
\sum_{\rm seam}\left(E^{\rm f}_{H,tA_N}\sigma_b\right)^2
\le C_Tt^2/(\beta_c N),}
\]
以及整个恢复区间中 \(\sum F_b^2+\tfrac12\sum d(A_N,A_N,b,\vartheta b)\) 的非负积分 \(O(N^{-1})\)。限制仍是这条接缝只有一维；原正修正需要控制的二维 normal interface 不属于该薄域夹逼。

同稿还对实际任意有符号光滑磁源作切向平移，借助任意场 DSS，得到 tilted mean 的相邻差由 \(N^{-1}\) 倍导数源的自由势控制。对每个固定 \(\eta>0\)，经典放大的边界均值轮廓在权重 \((1+|y|)^{-\eta}\) 下强 \(H^1\) 收敛到零。所有平移的反对称接缝均值还满足加权总预算 \(o(t^2/N)\)，因而甚至在 \(|t|\le\sqrt N\) 上一致消失；此增长范围只针对这些均值，没有声称磁实验或 normalizer 的增长窗口。

## 第十四批完整体观测的随机后验

[完整体观测](../work/bulk-observation-response.md) 保留固定有界域 \(D\) 内的全部微观记录
\[
Y_{N,x}=\sqrt\theta\,N^{-1}\sigma_x+\xi_x,\qquad x/N\in D,
\]
并将未观测方向补上独立白噪声，在一个共同的 \(L^2(D)\) isonormal 空间上比较似然。其精确 kernel 包含常数 \(-\theta|D_N|/(2N^2)\)，没有删去这个发散的 trace。

在 \(A_c>0\) 上，域内 Coulomb covariance 算子 \(C\) 为 Hilbert–Schmidt 而非 trace class。对每个固定 \(0\le\theta<\|C\|^{-1}\)，令
\[
K=\theta C(I+\theta C)^{-1}.
\]
完整零源输出的白噪声参照密度为
\[
\boxed{
L^0(W)=\det\nolimits_2(I-K)^{1/2}
\exp\{\tfrac12:WKW:\}.}
\]
改用 \(\det_2(I+\theta C)^{-1/2}\) 时，正文保留必需的额外负 trace 项。原 lattice 似然在白参照 \(L^2\) 中趋于此密度；复本重叠的 \(G^2\) 可积性支付二阶范数，source 向量的原磁 normalizer 也全部保留。

对固定有限原体源 \(U_N\)，在紧实磁参数 \(t\) 上一致有
\[
E_{P_{N,t}}W_p^p\!\left(
\mathcal L(U_N\mid Y_N),
N(m(W)+V_\theta t,V_\theta)\right)\to0
\quad(1\le p<\infty).
\]
这里 \(V_\theta=V-\theta U^*(I+\theta C)^{-1}U\)，域内源时就是 \(C(I+\theta C)^{-1}\) 的 bilinear form。随机条件 covariance 在每个有限 \(L^p\) 中趋于这个确定矩阵，扣除实际后验均值后的残差可与任意有界、随尺度改变的完整记录统计量渐近因子化。

关键分母步骤在实际输出律下消去 Bayes 分母，不假设白噪声参照下逆密度矩。完整记录 Gaussian 化、复本重叠、预测均值和平均条件 covariance 均有明确继承来源；这里新增经典全实尺度端点、共同白参照 \(L^2\) 和随机后验的加强。白参照二阶矩的谱阈值是真实限制，未允许 \(\theta_N\to\infty\)。在 \(A_c=0\) 上，同一构造的 classical 输出和 posterior 退化为纯白噪声与零源，不能选择分支。

## 第十三批自由体的正修正

[自由体响应](../work/boundary-bulk-response.md) 在两反射自由半空间之间逐渐加回原 crossing 键。对任意实系数源 \(U^+\) 及其反射 \(U^-\)，准确归一化律给出

\[
S(q)=\tfrac12 E_q(U^+-U^-)^2,\qquad
-S'(q)=\sum_bF_b(q)^2+
\tfrac12\sum_b d_q(U^+-U^-,U^+-U^-,b+,b-)\ge0.
\]

最后一个符号来自固定标记对的 DSS 第四矩阵，而非任意四阶配对矩阵的正性。因此在实际临界自由半空间上，

\[
\boxed{
R_H(x,y)=G_H^{\mathrm f}(x,y)-G_c(x-y)+G_c(x-\vartheta y)
\succeq0,\qquad
R_H(x,x)=G_c(x-\vartheta x).}
\]

这把原正源像下界加强为所有有符号源的矩阵不等式。余项的二次型等于上述非负导数在 \(q\in[0,\beta_c]\) 上的积分；无限体积极限留在有限图积分外，不交换未控制的极限与求和。

在 \(A_c>0\) 上，继承的自由场 Gaussian tangent 因而具有

\[
\boxed{
X^{\mathrm f}\stackrel{\rm law}=X_D+Z,\quad X_D\perp Z,\quad
Z\in L^2_{\mathrm{loc}}(\{x_1>0\}),\quad
E\|Z\|_{L^2(K)}^2\le\frac{A_c}{2}\int_K\frac{dx}{x_1}.}
\]

局部迹界由格点余项的准确对角得到；没有断言自由 tangent 唯一或 \(Z=0\)。正文还给出 \(-\Delta+(\nu^2-\tfrac14)x_1^{-2}\)、\(0<\nu<1/2\) 的明确 Green 核：它满足 Gaussian、零表面 trace、切向反射正性、尺度性、体恢复与现有比较，却保留非零修正。它不是 Ising 反例，而是说明现有性质不能代替原模型内部无质量方程。

另一项原律后果采用已有 surface-influence 的准确边界翻转平均恒等式。对原平面预测子 \(M_N(f)=E[X_N(f)\mid\sigma_P]\)，新自由势预算 \(\mathcal B_{N,L}=o(N)\) 给出

\[
E_\pi\sum_{|z|\le LN}|D_zM_N(f)|^2
\le C_{f,L}\sqrt{\mathcal B_{N,L}/N}\longrightarrow0.
\]

该结论只针对每个固定紧 patch；没有取得全平面可和性、平面谱隙或向罕见删域边界律的转移。

## 第十三批实际弱界面窗口

[自由边界传播](../work/free-boundary-propagation.md) 保留准确律

\[
d\mu_g=\frac{e^{g\mathcal E}}{E_0e^{g\mathcal E}}\,
d(\mu_I^{\mathrm f}\otimes\mu_E^{\mathrm f}).
\]

Lebowitz 给的是逐项微分比较 \(G_g'\le G_g\mathsf B G_g\)，正文用正 Riccati 方程求和；未误用实际 covariance 的 Loewner 单调性。若界面端点矩阵为 \(C_I,C_E\)、连接矩阵为 \(W\)，令

\[
q=g^2\|W\|_{\rm op}^2\|C_I\|_{\rm op}\|C_E\|_{\rm op}<1.
\]

则任何非负内部源 \(U\) 满足

\[
0\le E_gU^2-E_0U^2\le E_0U^2\,\frac{q}{1-q}.
\]

自由立方体有 \(\|C_I\|\le6\chi_\partial(CN)=o(N)\)，实际外部有 \(\|C_E\|\le CN\)。由此得到稳定窗口

\[
\boxed{g_N\sqrt{N\chi_\partial(CN)}\to0.}
\]

两个反射半空间的相同界面矩阵给出更强窗口 \(g_N\chi_\partial(CN)\to0\)。二者都允许 \(Ng_N\to\infty\)。继承的 ordered Wick 增量与 FK 包络耦合将方差差转成复磁 normalizer 及其导数收敛，并由同一个零源耦合的两个条件核，参数无关地双向恢复完整自旋磁实验。对内部源的 TV 重建误差至多为 \(C_K\sqrt{q/(1-q)}\)。没有声称两个零源自旋律本身在 TV 中接近；尚不能把耦合继续到固定 \(\beta_c\)。

## 第十三批自适应外环与探针律

[自适应外环](../work/native-adaptive-loop.md) 在边不相交的方格族上，暴露方格外边及每个方格的内部奇偶边界，只隐藏具有相邻双边界点的 one-edge／three-edge 位。条件于整份粗记录 \(\mathcal R\)，这些位准确独立且

\[
p=P(\hbox{three-edge}\mid\mathcal R)
=\frac{\tanh^2\beta_c}{1+\tanh^2\beta_c}.
\]

one-edge 参考图的每个完整分量在所有激活中保持连通。缩并参考分量后，原 native 分量恰好是独立超边的根簇；不需要固定 anchor 事件或自适应逆像重数。令 \(B_k\) 为全部可能激活中距根至多 \(k\) 步的参考分量并集。条件逐点命中概率至少为 \(p^k\)，实际正核容量稀疏化给出，在 \(A_c>0\) 上，

\[
E\operatorname{cap}_G(B_k\cap U_N)\le C_fp^{-k}\delta_NN,\qquad
E|B_k\cap I_N|\le C_{f,L}p^{-k}N^2\sqrt{\delta_N}.
\]

取 \(k_N=\lfloor\theta\log(1/\delta_N)/\log(1/p)\rfloor\)，容量结论对 \(\theta<1\)、质量结论对 \(\theta<1/2\) 控制增长的探索代数。这个深度是参考超图距离；已有路径容量下界使该认证深度至多为 \(O(\log\log N)\)，并未给出物理距离。

对真正独立的原 augmented 探针 \(K\)，有

\[
P(K\cap B_k\ne\varnothing)\le p^{-k}(2\delta_N-\delta_N^2).
\]

完整记录因子化把这准确识别为原探针律与正确归一化的 \(H\setminus B_k(\mathcal R)\) 探针律之间的联合 TV 距离，保留整个 \(\mathcal R\) 边缘和原源标记。于是同一增长深度的全部可能探索域也是可忽略的探针删域。所得仍为上界；必须进一步证明实际参考随机几何具有足够快的容量增长，才能排除 Gaussian 分支。

## 第十三批低频偶模与曲率

[低频能量](../work/low-frequency-energy.md) 首先将新自由表面估计用于任意真实外部条件：经典面源在扣除其实际条件均值后，一致满足方差代理 \(C\chi_\partial(CN)/N=o(1)\) 的 sub-Gaussian 界。这个结论没有约束随机条件均值本身。

在 \(A_c>0\) 上，可选非零平面光滑源 \(H_N\)，使其 Gaussian 极限正交于任意预先固定的有限体探针向量。令 \(F_N=H_N^2-EH_N^2\)，实际 heat-bath 算子为 \(K_0\)，则

\[
\operatorname{Var}F_N\to2v^2>0,\qquad
\mathcal D_0(F_N)\le C/N.
\]

每个 \(\lambda_N\downarrow0\)、\(N\lambda_N\to\infty\) 都使 \(R_N=\mathbf1_{\{K_0<\lambda_N\}}F_N\) 保留该非退化极限，而其对任何固定正 Gaussian 噪声体记录的后验 \(L^2\) 范数趋零。真实观测密度通过有界截断及一致矩界支付，未用弱收敛直接交换无界条件期望。新腔体估计还使 \(R_N\) 渐近由原外部记录决定。

缓慢放大这些实际偶模，可同时得到非紧性、消失的前两阶正谱矩、消失的带噪投影与腔体近似误差。因此这些性质不足以控制任意低频插入；正文没有断言它们与特定原能量 \(E_B\) 存在重叠。实际可实现的异号边界 dimer 也说明，DSS 的自旋 covariance 上界不能直接扩展成 bond-energy covariance 上界。

对前批局部偶插入 \(T_\theta\)，准确二次倾斜下的局部 raw Wick 余项 \(W_C(t)\) 给出

\[
\operatorname{Cov}(T_\theta,X^4-6bX^2)
=4\mathcal K_T-\mathcal B_T,\qquad \mathcal B_T\ge0,
\qquad \mathcal K_T=\sum_{\alpha,C}c_{\alpha,C}W_C''(0).
\]

固定噪声后再扣除真实二次回归，分子成为 \(4\mathcal K_T-\mathcal B_T-\rho C_T\)。其绝对值除以 \(\sqrt{105}(b+\varepsilon^2)^2\) 下界真实非二次后验范数。正加权曲率和完整回归代价仍未控制，尚无集成的正形状下界。

## 第十二批真正自由边界的上界

[实际自由边界](../work/deletion-weighted-response.md) 的新结论是

\[
\boxed{\chi_\partial(N):=
\sum_{|z|_\infty\le N}G_H^{\mathrm f}((0,0),(0,z))=o(N),\qquad
H=\{x_1\ge0\}.}
\]

等价地，自由边界的平面自旋场在经典 \(N^{-3/2}\) 归一化下消失。这是实际自由 law 的上界，不是将原态典型边界的条件估计换律所得。

证明先取两独立且反射对应的自由半空间，再在 \(O(N^2)\) 的有限平面 patch 上将对应原键以 \(t/N\) 耦合。准确归一化律为
\[
d\mu_{N,t}=\frac{e^{tE_N}}{E_{N,0}e^{tE_N}}\,d\mu_{N,0},
\qquad E_N=N^{-1}\sum_{z\in P_N}\sigma_{z+}\sigma_{z-}.
\]
当 \(0\le t\le\beta_cN\)，整张图仍受原临界耦合支配。记 \(d_t=-U_{4,t}\ge0\)。全阶源导数给出准确恒等式
\[
\partial_{J_{ab}}U_4
=U_6+\sum_{i=1}^4
[G(x_i,a)U_4(x_{\ne i},b)+G(x_i,b)U_4(x_{\ne i},a)].
\]
采用已有重复标记混合六阶正性，得到四个指标分别由正矩阵传播的上界。实际 infrared 核在平面上给
\[
M_t(x,y)\le C k_N(x,y),\qquad
k_N(x,y)=\frac1{N(1+|z_x-z_y|)},\qquad k_N^2\le Ck_N.
\]
故 \(d_t\le S_t^{\otimes4}d_0\)，其中 \(S_t=I+R_t\)、\(R_t\le Ce^{Ct}k_N\)。初始两半空间独立，\(d_0\) 只支撑于四个指标全在同一侧；界面插入的两个异侧指标必有一个经 \(R_t\) 传播。这支付了逐界面点第四项，不能用一般光滑 Gaussian 收敛直接替代。

令 \(D_N\) 是原完整平面上一个固定正光滑包络的经典 raw 第四亏损。对传播后界面余项作近／远分割，得到
\[
\sup_{0\le t\le T}\mathcal E_N(t)
\le Ce^{CT}(\sqrt{D_N}+N^{-1}).
\]
正 \(A_c\) 分支的完整平面 Gaussian 极限使 \(D_N\to0\)；零分支则由 \(|x|G(x)\to0\) 和配对矩界得到同一结论。

对称正平面源 \(X_N=H_N^++H_N^-\) 的方差满足准确式
\[
V_N'(t)=\frac2N\sum_z E_t[X_N\sigma_{z+}]^2-\mathcal E_N(t)
\ge cV_N(t)^2-\mathcal E_N(t).
\]
若初始方差有固定正下界，固定时间的 Riccati 发散会与每个实际有限图上的有限方差矛盾；因此初始自由平面方差趋零。先固定 patch 取自由外域极限，所有常数保持一致，证明了上述实际半空间结论。正文还给出
\[
\operatorname{Var}_{H}^{\mathrm f}H_N
\le \frac C{1+\log(1/(\sqrt{D_N}+N^{-1}))}.
\]
它没有给出 \(D_N\) 的幂次衰减率或边界临界指数。

对自由立方体内有界方差的正包络源 \(\overline U_N\)，面上的协方差矩阵由半空间表面矩阵支配。协方差 Cauchy–Schwarz 因而进一步给出
\[
\boxed{\mathcal B_N:=
\sum_{s\in\partial I_N}
\big(E_{I_N}^{\mathrm f}[\overline U_N\sigma_s]\big)^2=o(N).}
\]
这严格改进了前批的 \(O(N)\) 预算，但没有达到固定辅助参数所需的 \(o(1)\)。自由域体协方差是否具有 Dirichlet 值仍未证明。

## 第十二批删域律下的完整源响应

[源形状](../work/conditional-shape-response.md) 直接在前批准确删域律 \(Q=(W_S/EW_S)P\) 下工作。其边界通道仍是原有限图 Gaussian 通道
\[
Y=B_{SC}\tau+\xi_S,\qquad
\xi_S\sim N(0,B_{SS}),
\]
其中 retained 自旋 \(\tau\) 具有真正自由删域律。对内域任意实线性源 \(U\)，令 \(q_t\) 是以 \(e^{tU}/z(t)\) 倾斜后记录 \(Y\) 的律。用实际自由势平方 \(\mathcal B\) 及 \(\theta_\lambda=36\beta_c^2/(\lambda-6\beta_c)\)，得到
\[
\boxed{D_p(q_t\Vert q_s)
\le \frac p2(t-s)^2\theta_\lambda\mathcal B
\qquad(p>1,\ s,t\in\mathbb R).}
\]
因此双向 KL 至多 \((t-s)^2\theta_\lambda\mathcal B/2\)，双向 chi-squared 至多 \(e^{(t-s)^2\theta_\lambda\mathcal B}-1\)。证明将相关边界通道写成独立 Gaussian 观测的随机化；完整源似然是 Brownian 揭示中的正 martingale。任意实后验场下的 DSS 自由协方差界控制两个源参数的条件磁化差，从而直接控制似然的任意正阶矩。没有将一个 Fisher 上界当作有限强度熵定理。

保留原磁源归一化 \(Z(t)\)，原边界似然 \(L_t=E_P[e^{tU}\mid Y]/Z(t)\) 满足
\[
a_t=\frac{z(t)}{Z(t)}=E_qL_t,\qquad
E_q|L_t-a_t|^2
\le a_t^2[e^{t^2\theta_\lambda\mathcal B}-1].
\]
这里的中心是实际 free/full 分配函数之比，不能替换成一。所有实源参数下的条件均值 score 还有方差参数 \(\kappa=\theta_\lambda\mathcal B\) 的 subGaussian 界；借助完整似然的整函数插值，条件方差本身在 \(L^2(q)\) 中集中到真实自由方差，误差至多
\[
C\sqrt{\kappa\overline V\log(\overline V/\kappa)}+4\kappa
\]
于 \(\kappa\le\overline V/e\)，退化小方差情形另由配对界覆盖。有限源向量的条件协方差通过极化同样受控。

新的 \(\mathcal B_N=o(N)\) 允许选择 \(1+\mathcal B_N\ll\lambda_N\ll N\)，使这些完整记录与条件曲率误差同时消失。全部物理自旋耦合不变，只有辅助表示参数改变。准确删域律的 source shape 已被支付；剩余的是标量 \(a_t\) 所包含的自由域体协方差。已有 raw Wick 比较使自由域 bulk 场沿协方差子列 Gaussian 化，此项是继承输入，未被重新称为新机制。

## 第十二批整份 susceptibility 的热尺度

[原谱响应](../work/native-spectral-response.md) 的共同估计为
\[
\boxed{K_\beta=
\frac{P_\beta}{\chi_\beta\sqrt{\delta_\beta}}\to0,\qquad
\delta_\beta=\beta_c-\beta.}
\]
若 \(A_c=0\)，前批 \(P_\beta^2/\chi_\beta\to0\) 与 \(\delta_\beta\chi_\beta\ge1/6\) 给出结论；若 \(A_c>0\)，前批整格热窗口使 \(\delta_\beta\chi_\beta\to\infty\)，而 \(P_\beta^2/\chi_\beta\) 有界。同一结论覆盖两条分支。

将实际轴谱按其 susceptibility 贡献归一化为
\[
\pi_\beta(dt)=\frac{\nu_\beta(dt)}{t\chi_\beta}
+\frac{a_\beta}{\chi_\beta}\delta_\infty(dt),
\]
准确核比较给出
\[
\frac{S_\beta(\lambda)}{\chi_\beta}
\le\frac{2P_\beta}{\chi_\beta\sqrt{\lambda(4-\lambda)}}
\quad(0<\lambda\le2).
\]
于是每个固定 \(c>0\) 都有
\[
\boxed{\pi_\beta([c\delta_\beta,\infty])\to0.}
\]
这是整份 susceptibility 加权谱集中到 \(t=o(\delta_\beta)\)，不只是最低极点的位置变小；它没有断言最低极点承载固定比例，也没有给未加权谱测度的同一结论。

原空间端点律 \(P(X_\beta=x)=G_\beta(x)/\chi_\beta\) 的每层相关和至多为 \(P_\beta\)，所以
\[
P(\sqrt{\delta_\beta}|(X_\beta)_j|\le R)
\le(2R+\sqrt{\delta_\beta})K_\beta\to0.
\]
因此所有 \(p>0\) 的矩相关长度 \(\xi_p\)，以及所有固定正 susceptibility 分位长度，都满足 \(\sqrt{\delta_\beta}\,\xi_p\to\infty\)。没有得到发散率或严格的临界指数不等式。

## 第十二批慢能量与外环查询

[集体复合响应](../work/collective-composite-response.md) 在 \(A_c>0\) 分支将同温度 susceptibility 导数、三维 sharp length 下界与真实临界外部的缓冲比较组合，得到
\[
\theta_N^*(b_*)\le C_{f,b_*}(\log N/N)^{2/3},
\qquad \theta_N^*\sqrt N\to0.
\]
这里没有用均匀次临界律替换局部冷却律的临界外部。该上界不足以改进原第四亏损下界；它的作用是支付下面的滤波。

对每个实际冷却律的 heat-bath 非负生成元 \(K_\theta\) 和固定 Gaussian 记录投影 \(\Pi_\theta\)，直接的条件 Hellinger 计算给出
\[
\|\Pi_\theta K_\theta^{1/2}\|_{\rm op}
\le\sqrt{q_N}/\varepsilon,\qquad q_N=\sum_xa_x^2,
\]
对任意固定 \(\varepsilon>0\) 都成立。局部能量的第一、第二生成元谱矩均至多为 \(CN^3\)。取 \(s_N=N^{1/12}\)、\(\lambda_N=2(\log N)N^{-1/12}\)，可在原交叉归一化中以
\[
\theta_N^*e^{-s_NK_\theta}
\mathbf1_{\{K_\theta<\lambda_N\}}
(E_B-E_\theta E_B)
\]
替换原能量的带噪后验，误差一致趋零。高于截止的已滤能量也在完整 \(L^2\) 中消失；低频部分本身的方差仍未受控。这保留前批已付的二次响应，未产生扣除二次回归后的正下界。正文另构造覆盖不均匀边界 star 的局部偶插入，其正集成响应由 \(X^2\) 检出，范围同样明确是二次信息。

[外环查询容量](../work/native-loop-capacity.md) 则限定前批接入机制的实现方式。固定源标记 \(a,b\) 后，一个预设顶点上的未标记偶分量完整记录，相对于 vacuum 记录的因子准确为 \(G_{H\setminus C}(a,b)/G_H(a,b)\le1\)。保留这个未条件化的子概率比较，再用已有单 vacuum arm 上界 \(C/(1+r)\)，得到在 \(A_c>0\) 分支：
\[
\boxed{Q_w(\operatorname{cap}_G(T)\ge h)
\le\min\{1,Cm\log(2m)/h\},}
\]
其中 \(T\) 是从源标记预设的 \(m\) 个顶点所查询的未标记分量并集；不要求这些分量独立。于是有界模板找到阶 \(N\) 外部容量的概率只有 \(O(N^{-1})\)，\(o(N/\log N)\) 个预设查询也不足。绝对格点坐标中的一个非空固定 plaquette 族，其前批合格事件还受首个 anchor 被 native 命中的 \(C/N\) 上界限制。所需路线必须真正读取 native 几何再作自适应选择，或控制增长查询族；这种选择的宏观成功概率尚未证明。

## 第十一批无条件的热质量改进

[原谱热尺度](../work/native-spectral-scaling.md) 与 [整格热窗口](../work/homogeneous-thermal-window.md) 给出本批最强的组合结论。令

\[
m_\beta=-\lim_{n\to\infty}n^{-1}\log G_\beta(ne_1),
\qquad \tau_\beta=2(\cosh m_\beta-1).
\]

每个固定次临界温度的 Ornstein–Zernike 主来源给出实际轴谱的支撑和简单极点：

\[
S_\beta(\lambda)=a_\beta+
\int_{[\tau_\beta,\infty)}\frac{\nu_\beta(dt)}{\lambda+t},
\qquad Z_\beta=\nu_\beta\{\tau_\beta\}>0.
\]

本批没有假设极点对温度解析，也未使用临界邻域内一致的 OZ 渐近。先将原 entrywise Lebowitz 热导数乘以正的 \(e^{sx_1}\) 再求和，得到

\[
0\le F_{\beta_1}(-u)-F_{\beta_2}(-u)
\le(6+u)(\beta_2-\beta_1),
\qquad u<\tau_{\beta_2},\quad F_\beta=S_\beta^{-1}.
\]

随后趋近移动谱阈值。固定参考动量的谱质量上界先支付 \(\tau_\beta\) 的局部 Lipschitz 性，再用固定温度的极点余数，推出

\[
\boxed{0\le-\tau_\beta'\le(6+\tau_\beta)Z_\beta
\quad\text{几乎处处},\qquad
\tau_\beta\le\int_\beta^{\beta_c}(6+\tau_b)Z_b\,db.}
\]

前批实际谱测度的完整热极限给出 \(\limsup Z_\beta\le L_c=4\pi A_c\)。因此

\[
\limsup_{\beta\uparrow\beta_c}
\frac{m_\beta^2}{\beta_c-\beta}\le24\pi A_c,
\]

在 \(A_c=0\) 分支已得到严格小量。

另一分支 \(A_c>0\) 由真正的整格温度扰动支付。对固定大倍数 \(L\) 的自由盒，已有方差捕获使 \(V_{N,L}\ge(1-\rho_L)V_N\)，\(\rho_L=O(L^{-1})\)。采用的第四-only clock 比较使原始四阶亏损 \(K_{N,L}\le K_N\)，所以每个固定 \(L\) 都有标准化 \(\delta_{N,L}\to0\)。原有限图四次根估计只需势的上界，给出

\[
E_{Q_{N,L}}|S|\le C_{f,L}N^2\delta_{N,L}^{1/4}.
\]

这允许冷却盒内**全部**原键，包括边界附近的键。准确原生流衰减式、GKS 和先 \(N\to\infty\) 后 \(L\to\infty\) 的极限次序，证明

\[
N^2(\beta_c-\beta_N)\le\Lambda<\infty
\quad\Longrightarrow\quad
\frac{V_N(\beta_N)}{V_N(\beta_c)}\to1.
\]

原 FK 正包络耦合进一步给出实际均匀次临界场的完整经典 Gaussian 极限及全部 Schwartz 混合矩；完整标记奇分量的原律也在 TV 中趋近临界律。未声称两个完整无限自旋配置律在 TV 中接近。该推导避免了自由边界上尚未证明的源势下界。

令 \(N=\sqrt{\lambda/(\beta_c-\beta)}\)，使用 \(V_N(\beta)\le\|w_N\|_2^2\chi_\beta\)，再在近临界下极限后让任意固定 \(\lambda\) 增大，得到

\[
\boxed{A_c>0\quad\Longrightarrow\quad
(\beta_c-\beta)\chi_\beta\to\infty.}
\]

谱支撑还给 \(\chi_\beta\le2S_\beta(\tau_\beta)\)，实际 infrared 上界使 \(\tau_\beta\chi_\beta\le C\)。故正分支也有 \(m_\beta^2=o(\beta_c-\beta)\)。两条分支合并，获得不要求判定 \(A_c\) 的原模型结论

\[
\boxed{m_\beta^2=o(\beta_c-\beta),\qquad
\xi_{\exp}(\beta)\sqrt{\beta_c-\beta}\longrightarrow\infty.}
\]

这是平方根热尺度的严格**振幅**改进；缓慢变化的发散仍被允许，因此没有证明相关长度指数存在或 \(\nu>1/2\)。它也不构造原题的临界异常归一化。

## 第十一批真实交叉尺度的能量响应

[重整化热响应](../work/renormalized-thermal-response.md) 使用实际局部冷却律 \(dQ_\theta\propto e^{-\theta E_B}d\mu\)，保留原归一化源 \(X\)。记 \(b(\theta)=E_\theta X^2\)、\(\mathcal A=\operatorname{Cov}_\theta(X^2,E_B)>0\)，并让真实方差时钟为 \(\eta=-\log b\)。归一化插入

\[
\mathcal E_\eta=\frac b{\mathcal A}(E_B-E_\eta E_B)
\]

准确满足 \(E_\eta[\mathcal E_\eta X^2]=b\)。在实际记录 \(Z=X+\varepsilon G\)、固定 \(\varepsilon>1\) 下，全阶原 Wick 余项的单调总变差与带分母的 Hermite 展开给出

\[
\int_0^{\log(1/b_*)}
\left\|E_\eta[\mathcal E_\eta\mid Z]
-\frac{b_\eta}{2(b_\eta+\varepsilon^2)^2}
(Z^2-b_\eta-\varepsilon^2)\right\|_2\,d\eta
\le C_\varepsilon D_0.
\]

常数独立于微观时钟速度，也独立于达到的正端点 \(b_*\)。真正与 \(1,Z^2\) 正交的后验分量有同一积分上界；完整热 Fisher 长度则为

\[
\frac1{\sqrt2}\log
\frac{1+\varepsilon^2}{b_*+\varepsilon^2}
+O_\varepsilon(D_0).
\]

所以正响应长度仍由方差变化承载。该结论也适用于真实交叉参数 \(\theta_N^*(b_*)\) 乘以原能量的重参数形式；不是只对人为时钟成立。误差是时间 \(L^1\) 的 \(L^2\) 后验范数，未声称逐点或时间 \(L^2\) 控制。

精确 heat-bath 恒等式另给

\[
J_\theta=E_B-\mathcal H_{B,\theta}
=-\tfrac12\mathcal L_\theta E_B,\qquad
\mathcal H_{B,\theta}
=\frac{\beta_c}{2}\sum_xS_x^B E_\theta[\sigma_x\mid\sigma_{\ne x}],
\]
\[
\|E_\theta[J_\theta\mid X+\varepsilon G]\|_2\le C_\varepsilon b(\theta).
\]

有限阶局部 Walsh 展开与全部源阶数的配对界支付这个真正的带噪投影。因此在 \(\theta_N^*\to0\) 的交叉窗口，\(\theta_N^*E_B\) 可在后验意义下替换为 \(\theta_N^*\mathcal H_{B,\theta}\)。剩余复合量含正二次、负四次、正六次微观项，仍没有连续 Wick-square 识别或扣除二次回归后的正下界。

另一项是实际能量的区间反集中界：

\[
\sup_aQ_\theta\{E_B\in[a,a+\ell]\}
\le C(1+\ell)N^{-3/2}.
\]

证明保留正密度的互不相邻二自旋块，条件后独立，并支付每块的固定有限能量概率。对任意固定维数、固定正 Gaussian 噪声的有界二阶矩记录 \(Z_N\)，若 \(r_NN^{3/2}\to\infty\)，则对任何记录函数 \(h_N\) 和固定 \(R\)，

\[
Q_\theta\{|r_NE_B-h_N(Z_N)|\le R\}\to0.
\]

因此交叉归一化能量的紧性，即使允许任意观测中心化，也要求 \(\theta_N^*N^{3/2}=O(1)\)。这是必要条件；本批没有证明交叉参数满足该上界。交叉到方差 \(1/2\) 的双向熵还强迫积分能量方差至少为 \(1/4\)，但这仍不是余下形状响应的下界。

## 第十一批局部条件方程

[局部 DLR 质量](../work/native-local-mass.md) 对原六邻点条件均值作准确 Walsh 展开，再按包含远端自旋的 cumulant 分块重组。保留原点和邻点的所有重复标记后，得到全格点恒等式

\[
\boxed{(I-\alpha A)G=\kappa\delta_0+R,\qquad
R(x)\ge c_0G(x)^3,\qquad0<\alpha<1/6.}
\]

\(\alpha\) 是明确的局部二／四自旋矩组合，\(\kappa=E\operatorname{sech}^2(\beta_c\sum_{y\sim0}\sigma_y)>0\)。\(R\) 是有明确系数的融合四／六阶 cumulant 通道。正余项使用已采用的 \(\tanh\beta_c<1/4\)、pinned GHS 和重复标记混合六阶正性，不依赖数值拟合的临界温度。

若 \(6\alpha>1\)，正 Neumann 迭代与三维随机游走返回下界矛盾。若 \(6\alpha=1\)，同一迭代先给 \(G\gtrsim|x|^{-1}\)，再由立方余项迫使 \(G\gtrsim\log|x|/|x|\)，违反实际 infrared 上界，所以严格小于一。由已有固定平移比率还得 \(R(x)/G(x)\to1-6\alpha>0\)。这个“局部质量”不是物理相关长度的倒数；它说明临界奇性必须由融合余项承载，没有给出其中心化误差或异常幅度。

## 第十一批自由边界的准确换律

[自由边界响应](../work/free-boundary-response.md) 不假设 \(A_c>0\)。固定任意充分大的辅助参数 \(\lambda>6\beta_c\)，保留原自旋律，并令 \(\phi=B\sigma+\xi\)、\(B=\lambda I+\beta_c A\)、\(\xi\sim N(0,B)\)。对有限分隔集 \(S\)，准确权重

\[
W_S(\phi_S)=\prod_{s\in S}\operatorname{sech}\phi_s
\]

消去这些顶点的自旋求和因子。归一化后的律 \(q=(W_S/EW_S)\nu\) 使剩余自旋具有真正的原耦合自由删域律；有限体积中

\[
EW_S=e^{-\lambda|S|/2}\,2^{|S|}
\frac{\mathcal Z_{V\setminus S}}{\mathcal Z_V}.
\]

固定有限 \(S\) 后取自由无限态，局部性及正分母界支付该结论。没有写下整张无限平面的无穷乘积。

对内域源 \(U\)，其原观测似然仍为 \(L_t^S=E[e^{tU}\mid\phi_S]/Z(t)\)。自由域 MGF 准确满足

\[
\boxed{z_I^{\mathrm f}(t)=Z(t)E_qL_t^S.}
\]

这是所缺边界响应的具体形式。典型原边界下的 \(L^2\) 近似不能自动用于此期望：新推导给出 \(D(q^S\Vert\nu^S)\asymp_\lambda |S|\)、\(\|dq/d\nu\|_2^2\ge e^{c_\lambda|S|}\)，并用同一格点奇偶类中的独立辅助噪声构造事件，得到

\[
\|q^S-\nu^S\|_{\rm TV}\ge1-2e^{-|S|/16}.
\]

这只证明一般观测的转移不能由原 \(L^2\) 误差单独保证；没有声称实际磁似然的特殊余项必定失败。仍需控制 \(E_q(L_t^S-\ell_t)\) 及解码器在 \(q\) 下的期望。

[零外部的非对角控制](../work/off-diagonal-boundary.md) 另支付一种准确但罕见的边界处方。先在有限外盒把内立方体以外的全部辅助坐标设为零，再取外盒极限，内部自旋作用为 \(B_{II}-B_{IS}B_{SS}^{-1}B_{SI}\)。立方体的每个外邻点只接触一个内点，故 Schur 修正的 \(O(\lambda^{-1})\) 项纯对角，是自旋常数；真正的有符号边界作用从 \(O(\lambda^{-2})\) 开始。继承的任意 pair 能量比较保留 incident mass 后给出双向 KL 上界 \(CN^2\log(eN)/\lambda^4\)，在 \(\lambda^2\gg N\sqrt{\log N}\) 时也支付所有有界宏观磁强度下的完整律 TV 比较。这是零记录到自由域的比较，仍没有把典型原边界变成零记录。

## 第十一批原生外环的接入

[原生空间分散响应](../work/native-spreading-response.md) 给出新的实际概率机制。在 native 分量的一条占据边旁选一个暴露 plaquette；若对边属于外部偶分量，翻转四边会以准确权重比 \(1\) 将该整个外分量接入 native 分量。对边为空时，权重比为 \(t^2\)，其中 \(t=\tanh\beta_c\)。旧 native 顶点全部保留；这是接入已有外环，代价不随其长度增长。

对预先指定、顶点不交的 plaquette 族，条件于源标记与族外全部边。在正文的外分量不交或 native 核保持连通条件下，准确条件律是参数至少
\[
p_*=\frac{t^2}{1+t^2}
\]
的独立 Bernoulli 翻转。若 \(B\) 是所有可接入外分量与原核的并集，则以实际 \(G\) 定义的容量满足

\[
\boxed{E[\operatorname{cap}_G(S\cap U)\mid\mathcal R]
\ge p_*\operatorname{cap}_G(B\cap U).}
\]

并以至少 \(p_*/(2-p_*)\) 的条件概率保留其 \(p_*/2\) 比例。证明用平衡电荷的随机稀疏化；即使不同外分量的接入事件相关，该容量步骤也成立。自适应选择的另一版本明确保留逆像负载，没有丢掉重构重数。

因此正振幅分支已有的 \(E\operatorname{cap}_G(S\cap U_N)\le C\delta_NN\) 强迫合格 fibre 中的可接入容量也至多为 \(C\delta_NN/p_*\)。如果能证明一个确定 plaquette 族以固定正原概率具有阶 \(N\) 的可接入并集，就会排除 \(A_c>0\)。本批没有证明这个外部单 parity 分量的宏观概率下界，也未用 augmented 分量替换它。

## 第十批实际谱与热尺度

[原动量响应新增的平面／体估计](../work/native-momentum-response.md#nearcritical-plane-to-bulk-bound) 使用同一实际次临界 Stieltjes 测度。令

\[
P_\beta=\sum_{z\in\mathbb Z^2}G_\beta(0,z),\qquad
\chi_\beta=\sum_{x\in\mathbb Z^3}G_\beta(x).
\]

准确谱式为 \(P_\beta=a_\beta+\int\nu_\beta(dt)/\sqrt{t(t+4)}\) 和 \(\chi_\beta=a_\beta+\int\nu_\beta(dt)/t\)。先固定低谱截止 \(\varepsilon\)，Cauchy–Schwarz 给出低谱项至多 \(\frac12\sqrt{\chi_\beta\nu_\beta([0,\varepsilon])}\)，高谱项由加权测度质量一致控制。再依次取 \(\beta\uparrow\beta_c\) 和 \(\varepsilon\downarrow0\)，保留可能出现的零谱原子，得到

\[
\boxed{4\limsup_{\beta\uparrow\beta_c}\frac{P_\beta^2}{\chi_\beta}
\le L_c=4\pi A_c.}
\]

因此 \(A_c=0\) 必须使 \(P_\beta=o(\sqrt{\chi_\beta})\)。一个严格正的比率上极限会判定正振幅，但本批没有证明这种下界，也没有逆转这个单向关系。

[集体形状响应](../work/collective-shape-response.md) 研究另一分支 \(A_c>0\)。该前提已给出 \(G(x)\asymp(1+|x|)^{-1}\)、\(V_N\asymp N^5\) 和原正源亏损 \(D_{N,0}\to0\)。已有 native–augmented 相遇比较及一／二点访问式在端点 \(p=1\) 的明确计算给出

\[
E_{Q_N}|S\cap\Lambda_{LN}|\le C N^2\sqrt{D_{N,0}}.
\]

结合实际奇分量衰减恒等式，在原归一化下的冷却基底方差满足

\[
0\le1-b_N(\theta)\le C\theta N^2\sqrt{D_{N,0}}.
\]

而固定补偿时间 \(t>0\) 有 \(b_N(\theta_N(t))\to(1+t)^{-1}\)，所以

\[
\boxed{N^2\theta_N(t)\sqrt{D_{N,0}}\gtrsim_{f,t}1,\qquad
N^2\theta_N(t)\to\infty.}
\]

原局部返回仍给 \(\theta_N(t)\to0\)，两者并不矛盾。任何有界宏观剖面的固定 \(\lambda/N^2\) 原键冷却，其经典场律及全部 Schwartz 矩反而保持同一 Gaussian 极限；不能预先把这一裸热尺度识别为非零连续质量扰动。

新的逆协方差后果是准确且正的。对包含全部冷却端点的有限记录，

\[
C_\theta^{-1}=C_0^{-1}+\theta B-\mathcal R_\theta,\qquad
\mathcal R_\theta=\int_0^\theta C_s^{-1}T_sC_s^{-1}\,ds\succeq0,
\]

其中 \(T_s\) 是原最近邻第四矩阵响应。以实际冷却源势 \(u=C_\theta a\) 测试，GKS 邻点比较给
\(u^{\mathsf T}Bu\ge6\beta_c\tanh(\beta_c/2)b^2/q_N\)，其中 \(b=a^{\mathsf T}C_\theta a\)、\(q_N=\|a\|_2^2\asymp N^{-2}\)。因此

\[
\boxed{\|C_{\theta_N(t)}^{1/2}\mathcal R_{\theta_N(t)}
C_{\theta_N(t)}^{1/2}\|_{\rm op}
\ge c_{f,t}D_{N,0}^{-1/2}-1\to\infty.}
\]

原点还有明确的局部四阶极限。写 \(U_f(r)=\int f(y)/|r-y|\,dy\)、\(I_f=\int fU_f\)，且冷却盒为 \(NB_0\)，则

\[
\frac{\beta_c}{N^2}\sum_{\{u,v\}\in F_B}
[-\kappa_4(X,X,\sigma_u,\sigma_v)]
\longrightarrow
\frac{6\beta_cA_c}{I_f}\int_{B_0}U_f(r)^2\,dr>0.
\]

它恰好抵消原协方差响应的领先 Gaussian 二次项。这不反驳光滑自旋场 Gaussian 收敛：这些量包含微观近邻插入，逆流还包含随 \(N,s\) 变化的有符号逆协方差源。把它们直接丢掉会丢掉已证明的正量。

## 第十批增长观测与控制回路

同一[形状响应正文](../work/collective-shape-response.md#a-growing-positive-partition-still-has-small-shape-length) 将前批的固定维数结论推广为维数无关的估计。任意正系数分割 \(\sum_{i=1}^{d_N}Y_i=X\)，即使 \(d_N\to\infty\)，在每个坐标加固定噪声 \(\varepsilon>1\)，再按前批指定矩阵输运至单位协方差后，仍有

\[
\boxed{\int_0^T\sqrt{I_{\rm tr,\varepsilon}(t)}\,dt
\le C_{\varepsilon,T}D_{N,0}.}
\]

全阶 Wick 张量的所有非负元素总和恰好是原单源余项；Hilbert–Schmidt Hermite 等式和对称张量上的输运界避免了维数因子。该结论没有分别放大各个小块的方差，也不覆盖趋零的观测噪声。

对多参数实际 Gibbs 族，若始终保持同一个 \(EH\)，补偿方向
\[
U=\partial_s+\frac{\kappa(H,F)}{\kappa(H,E_B)}\partial_\theta,
\qquad
V=\partial_t+\frac{\kappa(H,G)}{\kappa(H,E_B)}\partial_\theta
\]
准确满足 \([U,V]=0\)。闭合磁参数回路返回完全相同的原律。协方差输运即使不交换，闭合回路也只在单位协方差坐标中留下正交旋转，对标准 Gaussian 不产生形状变化。若两个方向保持不同约束，其交换子只产生热方向，标准化第四亏损的响应仍是未控的
\(-\mathcal C/v^2+2D\mathcal A/v^3\)。因此单靠更多正观测、同约束回路或矩阵不交换都不能供应缺失的正形状下界。

## 第十批宏观条带的实际信息压缩

[辅助边界缩放](../work/auxiliary-boundary-scaling.md) 仍只在 \(A_c>0\) 分支。固定若干严格位于正半空间的实光滑源，在任意整数宽度 \(k_N=o(N)\) 的整条平面条带上，分别保留全部自旋、全部辅助场或二者的联合记录。正文明确继承已有 Coulomb 反射饱和与非线性条件 Dirichlet 机制；新增的是任意增长条带、辅助通道及有限磁强度的信息界。

对实际记录 \(\mathscr A_N\)，源向量 \(U_N\) 的似然始终为
\[
L_{N,t}^{\mathscr A}
=E[e^{t\cdot U_N}\mid\mathscr A_N]/Z_N(t).
\]
用有限个平滑平面观测 \(V_N^m\) 和固定 Gaussian 解码器 \(\ell_{m,t}\)，可得

\[
\limsup_N\sup_{t\in K}
E|L_{N,t}^{\mathscr A}-\ell_{m,t}(V_N^m)|^2
\le\sup_{t\in K}
[e^{t^{\mathsf T}Rt}-e^{t^{\mathsf T}R_mt}]
\longrightarrow0
\]

于 \(m\to\infty\)，其中 \(K\) 是任意固定紧磁参数集，\(R_m\uparrow R\) 为平面 Gaussian 预测协方差。上界来自反射到 \(k_N+1\) 的原有限体积条件估计；下界由平面 trace 逼近饱和。辅助线性 trace 与自旋 trace 的差在 \(L^2\) 消失，其独立 Gaussian 噪声只有 \(O(N^{-1})\) 方差。

所有实际观测似然具有一致正、负阶矩。由此，上述 \(L^2\) 误差进一步给出以原零场条件核重构完整记录的**双向 chi-squared、双向相对熵及 TV 误差趋零**，极限次序为先固定解码维数、取 \(N\to\infty\)，再令维数增加；没有给出任意维数增长率。原自旋条带随后生成辅助条带的固定零场条件核，也有双向相对熵误差趋零。这直接支付实际辅助通道的额外信息，不要求前批粗糙的自由域预算 \(\mathcal B_I\) 自身趋零。

这里没有把全部内部磁实验交给边界：独立 Dirichlet 部分仍保留非零源响应。更关键的是，典型原边界条件与删掉 crossing bonds 的自由边界模型不同。现有比较只有

\[
G_{H_+}^{\mathrm f}(x,y)\ge G(x-y)-G(x-\vartheta y),
\]

即对自由半空间的 Dirichlet **下界**。管域收缩及自由边界识别需要的反向上界仍未证明。完整边界记录的压缩不能改变这个不等式方向。

## 第十批原生容量的几何要求

[Coulomb 原生几何](../work/native-coulomb-geometry.md) 对实际 \(G(x)\asymp(1+|x|)^{-1}\) 的容量证明：任意长度 \(L\) 的近邻路径 \(\gamma\)，包括看过原流后选择的路径，其半径 \(r\) 管满足

\[
\operatorname{cap}_G(T_r(\gamma))
\le C\,\frac{L+r+1}{1+\log(1+L/(r+1))}.
\]

证明将任意概率电荷推到路径索引，再用索引分块和分层积分下界其真实 \(G\)-能量；不以随机游走 Green 函数替换原协方差。单调路径的填满管有匹配的容量量级。因此在长度 \(N\) 的细管内加入任意局部回路与分支，仍可能留下容量中的对数损失。

正文给出一个更强的合法原生记录：长度 \(N\)、横截面宽度约 \(\sqrt N\) 的整个圆柱格点，可以由一条 Hamiltonian 奇路径覆盖。它有 \(N^2\) 顶点、\(N^2\) 内在路径长度、端点距离 \(N\)，却只有 \(N/\log N\) 的实际容量。它也逃出所有半径 \(o(\sqrt N)\) 的端点单调管。该记录在原 \(Q_w\) 下的概率保留为
\[
cN^{-5}e^{-CN^2}\le Q_w(\text{该记录})
\le CN^{-5}e^{-cN^2}.
\]
因此它只排除由“质量大、路径长、已知管域逃逸”直接推断容量下界的确定性捷径，绝非典型性反例。局部偶回路手术另有准确的 \(t^L/B\) 代价，保留插入长度和重构重数。

正振幅分支仍可由一个真正的原律几何下界排除：在固定正 \(Q_w\)-概率的事件上，构造支撑于源区域 native 分量上的概率电荷，其实际 \(G\)-能量至多为 \(C/N\)。本批没有构造这样的电荷，也没有从质量或内在长度推断其存在。

## 第九批经典端点的完整场极限

[原动量响应](../work/native-momentum-response.md) 将前批的原逆协方差流用于每个固定晶格动量。次临界
\(\Sigma_\beta(k)=\widehat G_\beta(k)^{-1}+\beta\widehat A(k)\)
随 \(\beta\) 增加，有限能量下界使其有界，infrared 上界使非零动量的逆极限严格为正。因此实际
\[
g_c(k)=\lim_{\beta\uparrow\beta_c}\widehat G_\beta(k)
\]
在每个非零动量都存在，并由三维可积的 infrared 包络识别为原临界协方差的 Fourier 密度。这支付了前序仅有几乎处处密度时无法指定的轴值。

沿轴令 \(\lambda=2(1-\cos r)\)。正转移谱在临界端点保留 Stieltjes 表示

\[
S_c(\lambda)=g_c(r,0,0)
=a_c+\int_{[0,\infty)}\frac{\nu_c(dt)}{\lambda+t},
\qquad
L_c=\lim_{\lambda\downarrow0}\lambda S_c(\lambda)=\nu_c\{0\}\ge0.
\]

临界平面相关和可能发散；证明没有对它求和，而是先固定实际热极限，再用有界加权谱测度取极限。主来源的系数一 Fourier 夹逼

\[
g_c(\|k\|_1,0,0)-C\le g_c(k)\le g_c(\|k\|_\infty,0,0)
\]

与已采用的“每个 susceptibility 归一化 tangent 的协方差径向”定理组合，唯一确定所有经典 Fourier blowdown 为 \(L_c/|k|_2^2\)。关键步骤是在几乎每个半径上，以趋近轴的满测度方向作夹逼；没有把几乎处处密度直接限制到零测度轴上。接触控制和原加法梯度界进一步给出

\[
\boxed{|x|_2G(x)\longrightarrow A_c:=L_c/(4\pi)\ge0}
\]

且沿晶格方向一致。于是 \(\chi_N/N^2\) 以及全部经典 Schwartz 协方差都有完整极限。径向性是继承的非平凡定理，正文保留采用版本与范围，未以立方对称替代它。

[经典场极限](../work/classical-field-limit.md) 再将它提升为完整原场结论：

\[
\boxed{
N^{-5/2}\sum_x\sigma_x f(x/N)
\Longrightarrow \mathsf G_{A_c}(f),
\qquad
\operatorname{Cov}(\mathsf G_{A_c}(f),\mathsf G_{A_c}(g))
=A_c\iint\frac{f(u)g(v)}{|u-v|}\,du\,dv.}
\]

收敛发生在强 \(\mathcal S'\)，覆盖所有实 \(N\to\infty\)，并包括任意阶实 Schwartz 混合矩。\(A_c=0\) 时极限是确定的零分布。正振幅时，继承的 Coulomb 刚性使用原反射正性中的 null Laplacian、分离点解析性和 Ising 最小配对四点界，消去整个第四累积量；修正后的 Lee–Yang 正包络再支付全阶 Gaussian 识别。没有仅凭第四累积量为零推断任意随机变量 Gaussian，也没有另外假设连续场的 Markov 性。

这仍不是原题的解答。若 \(A_c>0\)，则对任何允许的 \(\Delta_\sigma>1/2\)，原题场等于上述非退化 Gaussian 极限前的变量乘以 \(cN^{\Delta_\sigma-1/2}\)，其正源边缘逃出每个有界区间；这会严格否定原题。但当前没有证明 \(A_c>0\)，也没有证明 \(A_c=0\)。后者正是可能保留异常归一化的分支；其指数、非零幅度、场律唯一性和非高斯性依旧未定。

## 第九批原生流的窄管逃逸

[原生流几何](../work/native-current-geometry.md) 保留原相关加权端点律 \(Q_w\)。对每个端点对预先指定至多 \(M\) 条坐标单调路径，令 \(\mathcal E_r\) 表示完整标记奇分量落在其中某条路径的半径 \(r\) 管内，则

\[
\boxed{
Q_w(\mathcal E_r)\le
C\frac{\|w\|_2^2}{V_w}(r+1)^4[1+\log M]^2.}
\]

新增的几何步骤是原自由管域相关界

\[
G_{T(\gamma,r)}(a,b)
\le\frac{C}{1+|a-b|_1}
\exp[-c|a-b|_1/(r+1)^2].
\]

高度截面只有 \(O(r^2)\) 个顶点；有限图 modified Simon 不等式与原 infrared 界在高度 \(Cr^2\) 的 slab 上产生固定收缩，迭代到半程仍保留终端的 \(1/|a-b|\) 因子。已有奇分量记录支配把管域相关传回原律，原端点相关在源平均时准确抵消；没有重归一化到远端点事件。

对弥散源，右侧为 \(C_f(r+1)^4[1+\log M]^2/\chi_N\)。因此固定数量的预设管在 \(r=o(\chi_N^{1/4})\) 时捕获概率趋零。先看原流再任意挑选路径尚不满足这个预设条件，全部可能轨迹的计数代价未被支付。

正文同时给出探针族的准确首矩上限。若
\(\sum_i k_i v_i(a)v_i(b)/V_i\le\Lambda w_aw_b\)，则对确定目标 \(T\)，

\[
P\{\text{某探针碰到 }T\}
\le\Lambda\sum_{x\in T}(Gw)_x^2.
\]

在已注明的双边幂律前提下，结合已有路径容量下界可见：删域预算趋零的这一类探针族，对一条直线穿越段的命中概率也趋零。因此连通性本身不能供应统一筛查下界。新管域逃逸排除一部分薄形状，但没有控制全部低容量原生集合。此前已证明的 \(\chi_N^{3/2}/[N^3\log\chi_N]\) 下界经完整去重后明确列为继承结果。

## 第九批多源响应与协方差输运

[多源热响应](../work/multisource-thermal-response.md) 选择一个固定正源，由两个远距反射波包组成，并在关于反射对称的原键区域中补偿其和 \(X=Y_1+Y_2\) 的方差。反对称模态 \(Y_-=Y_1-Y_2\) 与 \(X\) 始终正交。DSS 第四矩阵使它的方差在纯二次恢复中不增，所以实际端点满足

\[
\operatorname{Var}_tY_-\le b_t,
\]

其中 \(b_t\) 是实际冷却基底的 \(X\) 方差。原 MMS 与相对 susceptibility 界支付波包初始相关的小性；小亏损时 \(b_1\le16/31\)，而初始奇模态方差至少 \(3/4\)。因此每个充分大实尺度有精确二择：

\[
D_0>\frac1{128\sqrt3}
\quad\text{或}\quad
\int_0^1\sqrt{I_{\rm vec,\varepsilon}(t)}\,dt
\ge\frac1{8\sqrt3(1+2\varepsilon^2)}.
\]

这个正下界尚不排除 Gaussian。对任意固定正探针向量 \(Y_i\)，若其系数由 \(K_iX\) 支配，令 \(\ell^2=\sum_iK_i^2\)、\(A_t=\operatorname{Cov}_tY+\varepsilon^2I\)。保留全阶 Wick 余项的路径预算，再作准确矩阵输运

\[
S_t'=\tfrac12 A_t'A_t^{-1}S_t,\qquad
S_0=A_0^{1/2},\qquad
S_tS_t^{\mathsf T}=A_t,
\]

所得记录 \(S_t^{-1}(Y+\varepsilon G)\) 有常数单位协方差，且

\[
\boxed{\int_0^T\sqrt{I_{\rm tr,\varepsilon}(t)}\,dt
\le C_{\varepsilon,K,d,T}D_0,\qquad\varepsilon>\ell.}
\]

正文支付了移动矩阵的额外空间导数及实际密度分母，并另给减去同协方差 Gaussian 密度导数的 \(O(D_0)\) 界。原始向量的固定正响应来自协方差变化，完全可以与输运后的长度趋零并存。真正能给出原非高斯下界的，仍是上述指定输运后长度的独立正下界。

## 第九批辅助分隔网的实际条件实验

[辅助分隔网](../work/auxiliary-collective-locality.md) 比较同一有限分隔集合 \(S\) 上的原自旋记录 \(\sigma_S\) 与固定 lift 的辅助记录 \(\phi_S\)。源仍为原 \(X=M/\sqrt V\)，分隔网之外的源承载在实际有限内部域 \(I\)。两个零场核

\[
\mathsf K_0(z,d\eta)=\bigotimes_{s\in S}
\frac{e^{\eta_sz_s}}{2\cosh z_s},
\qquad
\mathsf R_0(\eta,dz)=P(\phi_S\in dz\mid\sigma_S=\eta)
\]

均不随磁参数 \(t\) 改变。令 \(\kappa_\lambda=36\beta_c^2/(\lambda-6\beta_c)\)，则两个方向的 TV 误差分别至多为

\[
\frac{|t|}{2}\sqrt{\mathcal A_S},
\qquad
\frac{|t|}{2}\sqrt{\mathcal B_I},
\]

\[
\mathcal A_S=\sum_{s\in S}a_s^2,
\qquad
\mathcal B_I=\kappa_\lambda
\sum_{u\in I:\,u\sim S}
\left(\sum_{x\in I}|a_x|G_I^{\mathrm f}(x,u)\right)^2.
\]

正向使用准确的条件 Bernoulli 参数 \(z_s+ta_s\)，以 \(\ell^2\) 接触预算支付墙上源，未删掉它。反向保留给定自旋分隔网后的实际相关 Gaussian 通道，并以独立边界 Gaussian 观测支配其信息。通道涉及分隔网两侧；外侧观测在给定自旋分隔网后与内部源独立，故其贡献准确为零。对剩余通道，Gaussian 逐步揭示只加入任意符号磁场，DSS 的实际自由内部域比较遂给出 \(\mathcal B_I\)。

反向核的证明先固定每个自旋记录，再积分其条件 Fisher 长度，最后才以端点边缘律平均。没有把一个平均 Fisher 界误当成固定重构核的熵界。

取半径 \(r\) 的内部小盒及一层自旋墙，对所有既有弥散源有

\[
\mathcal A_{N,r}\le\frac C{r\chi_N},\qquad
\mathcal B_{N,r}\le
\frac{C\kappa_\lambda\chi_{Cr}^2}{r\chi_N},\qquad
\mathcal C_{N,r}\le C\frac{\chi_{Cr}}{\chi_N},
\]

其中 \(\mathcal C\) 是原完整自旋重构的条件方差预算。对任何 \(T_N^2=o(\chi_N)\)，可以选 \(r_N\to\infty\)、\(r_N\le\sqrt N\)，使三项乘以 \(T_N^2\) 都趋零。因此两种占源体积比例趋零的有限记录，在整个 \(|t|\le T_N\) 窗口渐近等价；通过同一个原态条件核，它们还可恢复完整原磁实验。这里 \(\lambda\) 固定，无 Gaussian 分支或幂律前提。

尚缺的条件信息也得到具体定位：单个宏观边界上的自由内部域势平方预算未被证明趋零；不断细分的完整分隔网记录也未被压缩为有限个光滑连续场观测。因此不能由本结果推出可能的 Gaussian Riesz 极限具有局部 Markov 性。

## 第八批原协方差与辅助集体响应

[原协方差比较](../work/native-scale-comparison.md) 从继承的 DSS 第四矩阵正半定性，得到有限零场铁磁模型的准确逆矩阵响应。若 pair 耦合矩阵 \(J(t)\) 逐坐标增加，\(G_t\) 是其完整自旋协方差，则

\[
\frac d{dt}(G_t^{-1}+J_t)
=G_t^{-1}\left[\sum_{u<v}\dot J_{uv}
(-\kappa_4(\sigma_x,\sigma_y,\sigma_u,\sigma_v))_{xy}\right]G_t^{-1}
\succeq0.
\]

对原临界态中的任意有限记录 \(D\)，令 \(C_0\) 为其实际协方差，\(B\) 为记录内非负的非对角 pair 增量。保持真正的归一化局部倾斜，有

\[
\boxed{C_B^{-1}+B\succeq C_0^{-1},\qquad
C_0^{-1}-B\succ0\ \Longrightarrow\
C_B\preceq(C_0^{-1}-B)^{-1}.}
\]

若 \(B\) 只冷却原最近邻键且不超过 \(\beta_c\)，则 \(C_0^{-1}+B\) 的正定性自动成立，并有 \(C_{-B}\succeq(C_0^{-1}+B)^{-1}\)。这些界同时适用于所有有符号线性记录，不假设 Gaussian tangent。正文保留准确 Schur 分母，先固定记录取热力学极限，没有使用无限临界协方差的形式逆。

次临界 Fourier 形式为

\[
\partial_\beta[\widehat G_\beta(k)^{-1}+\beta\widehat A(k)]
=\widehat T_\beta(k)/\widehat G_\beta(k)^2\ge0.
\]

这只给每个固定动量的温度单调性。减去零动量后的第四响应差仍无符号控制，不能推出尺度收敛或固定幅度。正文还准确计算了一个常见的有序稀释：保留长度 \(\lambda\) 的细格路径，只得到 \(\operatorname{arctanh}[(\tanh\beta_c)^\lambda]<\beta_c\) 的粗格耦合，并损失原临界源方差的 \(1-o(1)\)。这条稀释路径不能用来提供小的临界尺度增量。

[辅助集体响应](../work/auxiliary-collective-response.md) 继续采用完全相同的原自旋律与固定辅助 lift。对正源 \(M=\sum w_x\sigma_x\)，令 \(F_x=(Gw)_x\)、\(H=\sum w_x^2F_x^2\)、\(L_j=\sum w_x^j(\log\cosh)^{(j)}(\phi_x)\)。其中 \(L_1=E[M\mid\phi]\)。实际一阶、二阶局部 current 连接界给出

\[
|EL_4|+|\operatorname{Cov}(L_1,L_3)|+
\operatorname{Var}L_2+|\kappa(L_1,L_1,L_2)|\le C_{\beta_c}H.
\]

证明先积分真实的有限程 Gaussian 辅助噪声，再用固定自旋星的奇偶 Walsh 展开；接触和相邻噪声项均保留。三阶混合项通过准确关系 \(E[M^2\mid\phi]=L_1^2+L_2\) 化为两个已控制量。因此

\[
|\kappa_4(L_1)-\kappa_4(M)|\le C_{\beta_c}H.
\]

原重复标记恒等式给出 \(2H\le-\kappa_4(M)\)。更强的是，对于所有弥散临界源，\(H_N/V_N^2=O(N^{-3})\)，而本单元的原亏损增强使 \(H_N/[-\kappa_4(M_N)]=o(\chi_N^{-1})\)。于是

\[
\boxed{\frac{-\kappa_4(E[M_N\mid\phi])}{-\kappa_4(M_N)}
=1+o(\chi_N^{-1})\longrightarrow1.}
\]

这是全部弥散尺度的原律结论，不需要 Gaussian 分支、纯幂或场极限。辅助条件均值的方差也满足准确式 \(V_N-q_\lambda\sum w_x^2\)，故各自方差归一化后的第四亏损比值仍趋于一。局部势及其混合修正已被压到可忽略的接触预算；未控制的非高斯幅度位于集体条件均值自身。

## 第八批有限扰动与整族 current 转移

[原 current 转移](../work/native-current-transfer.md) 首先将前批介观匹配推广到有限磁强度。对实际 \(d\mu_t=e^{tX_N-\psi_N(t)}d\mu\)，令 \(q_{uv}(t)=\mu_t(\sigma_u\sigma_v)-\mu(\sigma_u\sigma_v)\)，并保持同一原配对核 \(b_{uv}\) 与势 \(F_u=E[X_N\sigma_u]\)。GHS、DSS 和实际 Lee–Yang 源收缩给出

\[
0\le1-\frac{\sum b_{uv}q_{uv}(t)^2}
{t^4\sum b_{uv}F_u^2F_v^2}
\le C[\delta_Nt^2+\delta_N(N/r)^3].
\]

它覆盖 \(t=O(\delta_N^{-1/2})\) 的窗口，包含真实微观协方差下降项；没有把邻点匹配视为逐点 Gaussian 结论。

对原双副本中心扰动 \(dP_z\propto e^{z\mathcal H_{N,r}}d\mu^{\otimes2}\)，令 \(u=zL_{N,r}\) 为响应归一化强度。使用 \(\mu_t^{\otimes2}\) 的准确磁熵作为 Gibbs 变分试验律，可得

\[
\boxed{D(\mu^{\otimes2}\Vert P_z)=\log E e^{z\mathcal H_{N,r}}
\ge c\frac{u}{\delta_N^2}-\frac C{\delta_N}.}
\]

只需 \(\delta_N(N/r)^3\) 足够小，不需要完整 Gaussian Riesz 场。原亏损趋零时，有限反向熵代价迫使 \(u=O(\delta_N)\)；固定 \(u>0\) 会使 normalizer 发散。正文没有从该发散单独推断 TV 奇异，也没有把非零强度响应替换为一阶近似。

第二个结果保留原 native current 分量 \(S\) 的完整记录律 \(Q_w\)。对有限正源族 \(v_i\)，若 \(\sum_i v_i(x)v_i(y)\le C_0w_xw_y\)，则混合物理亏损满足

\[
\sum_i V_i\delta_i\le C_0\delta_wV_w.
\]

把它与已证明的 native-hole 比较组合，可同时控制整族独立 augmented 探针。令 \(A_{i,H}\) 和 \(A_{i,H\setminus S}\) 分别保留完整域和真实删域的源标记归一化及两条内部整数 current，则

\[
\left\|Q_w\!\bigotimes_i A_{i,H}^{\otimes k}
-Q_w\!\bigotimes_i A_{i,H\setminus S}^{\otimes k}\right\|_{\rm TV}
=P\{\text{至少一个完整域探针碰到 }S\}\le2k\Delta,
\]

其中 \(\Delta=C_0\delta_wV_w/\min_iV_i\)。准确等式来自完整记录在避开 \(S\) 时的逐项支配；实际 \(V_{i,H\setminus S}\)、partition ratio 和偶 crossing 因子全部保留。它支付了先观察原分量再选探针，或对预先抽好的整族探针作适应性查询；不允许无预算地不断刷新 current 或连续删除它们。

取有界重叠的半径 \(r\) 光滑探针格网，用原方差 \(V_i\asymp r^3\chi_r\)，得到

\[
\boxed{\Delta_{N,r}\le C\delta_N
\frac{N^3\chi_N}{r^3\chi_r}\le C\delta_N(N/r)^5.}
\]

指数五使用 [Aizenman–Duminil-Copin 的 sliding-scale infrared 定理 5.6](https://arxiv.org/html/1912.07973v4#S5.SS3) 中覆盖临界端点的相对 susceptibility 界，原文陈述已重新读取；不是从单尺度 infrared 上界推断。没有再乘格网方块总数。

若 \(\delta_N\to0\)，则 \(r_N=\lfloor cN\delta_N^\alpha\rfloor\)、\(0<\alpha<1/5\) 支付全部预算，还允许每个格点探针的独立副本数 \(k_N\to\infty\)，只要 \(k_N\Delta_{N,r_N}\to0\)。剩余目标已经是明确的原律几何陈述：迫使这一族中至少一条 augmented 分量，以正概率碰到原 native 分量。一个穿越方块的连通 native 部分仍可能很薄；已知 augmented–augmented 相遇不能替代这条尚未证明的下界。

本批的固定时间热残差探索仍未取得正下界。条件化于辅助变量和分隔层后，局部条件矩本身不足以控制随机宏观条件均值与条件方差的累积量；临界唯一性对固定局部观测的控制，也不能替代变化尺度源的方差比较。未为这些未闭合尝试新增重复正文。

## 第七批实际路径的全阶变化

[集体热响应](../work/collective-thermal-response.md) 保留原方差归一化源 \(X_N\) 和真实冷却补偿路径，\(E_tX_N^2=1\)、\(D_t=3-E_tX_N^4\)。采用已有 [全阶 Wick 增量比较](../../critical-3d-ising-conformal-limit-defect/work/wick-increment-comparison.md) 的完整证明：每个原自旋 Wick 亏损在非负 pair 耦合下单调，证明使用正的 clock character 递归，**不假设高阶 Ursell 函数都具有耦合单调性**。

令 \(W_m=(2m-1)!!\)、\(E_m(t)=W_m-E_tX_N^{2m}\)。沿方差一的补偿路径，纯二次磁加热对该亏损的响应为

\[
H_m(t)=\tfrac12[E_{m+1}(t)-E_m(t)-mW_mD_t]\ge0,
\]

冷却部分也有非负系数。准确平衡与 \(E_m\le D_t m(m-1)W_m/6\) 给出

\[
\boxed{\operatorname{Var}_{[0,T]}(E_tX_N^{2m})
\le\frac{D_0W_mm}{6}
[(m-1)+(m+1)(2m+1)K_T],}
\qquad K_T=\frac{\sqrt3}{5}[(1+T)^5-1].
\]

这里 \(\operatorname{Var}_{[0,T]}\) 表示时间总变差，不是概率方差。估计在每个可达的固定时间区间成立，无需先假设 \(D_0\to0\)。它直接控制实际路径的振荡，强于两端矩接近。

对固定 \(\varepsilon>1\)，令 \(p_t\) 为 \(X_N+\varepsilon G\) 的密度、\(I_{N,\varepsilon}(t)\) 为其参数 Fisher 信息。Jensen 给出统一分母下界 \(p_t\ge e^{-1/(2\varepsilon^2)}\phi_{\varepsilon^2}\)；Gaussian 导数展开的第 \(2m\) 阶范数正好为 \(\varepsilon^{-2m}\sqrt{(2m)!}\)。将上式逐阶求和，得到

\[
\boxed{\int_0^T\sqrt{I_{N,\varepsilon}(t)}\,dt
\le C_{\varepsilon,T}D_{N,0},\qquad\varepsilon>1.}
\]

这一次确实控制了整条带噪记录的 Fisher 长度，没有把端点熵误作瞬时 Fisher 上界。噪声阈值是本证明的明确范围；没有扩展到 \(\varepsilon\le1\) 或无噪读数。结合前批必需的可见二次热响应，若原亏损趋零，磁项与热项不仅端点抵消，还在上述路径长度意义下抵消。仍需另一个原模型机制迫使这份净响应不消失，才能得到非高斯性。

同文对原最近邻冷却响应 \(C_E=\beta_c\sum_e\partial_{J_e}[-\kappa_4(X_N)]\) 给出两侧控制。源融合多项式的正系数、第四根正源 Minkowski 及固定时间的局部返回，支付了光滑源消失边界的误差，得到

\[
C_E(t)\ge\mathcal Q_E(t)
+[6\beta_c(1-\rho)-o(1)]D_t,
\qquad \rho=G_{\beta_c}^{\mathrm f}(e_1),
\]

其中 \(\mathcal Q_E\ge0\) 为已有平方局部方差响应。误差统一于固定 \([0,T]\)，不通过除以光滑源的最小值来处理边界。另一侧采用经典混合六点正性、平移正源的第四根演化及截断协方差卷积，得到

\[
C_E(t)\le C_{f,T}\chi_N D_t^{3/4}D_0^{1/4},
\qquad C_E(0)\le C_f\chi_ND_0.
\]

这将原始体积型上界改为 susceptibility 型上界，并提供正的集体阻尼项。下界仍只有固定系数乘 \(D_t\)，不控制所需的宏观条件差商，也不使原 \(D_0\) 远离零。

## 第七批原辅助场与未闭合路线

[原辅助场四次项](../work/native-instability.md) 使用精确的 Hubbard–Stratonovich 表示 \(B_\lambda=\lambda I+\beta_c A\)、\(\phi=B_\lambda\sigma+\xi\)、\(\xi\sim N(0,B_\lambda)\)。\(\lambda>6\beta_c\) 只改变辅助表示，原自旋状态始终相同。单点 DLR 给出其准确边缘密度，从而在足够大的固定 \(\lambda\) 下有

\[
a_{4,\lambda}=E_{\nu_\lambda}(\log\cosh)^{(4)}(\phi_0)>0.
\]

于是实际背景平均的局部 action 四次系数为 \(-a_{4,\lambda}/24<0\)，与零点 Taylor 系数 \(+1/12\) 反号。对 \(v_{N,x}=N^{-\Delta}f(x/N)\)、\(p=2\Delta\in(1,3/2)\)，一个在题定场归一化下可见的平移具有准确渐近熵

\[
D((\phi\mapsto\phi+tv_N)_*\nu_\lambda\Vert\nu_\lambda)
=\tfrac12\delta_\lambda t^2N^{3-p}\int f^2
-\tfrac1{24}a_{4,\lambda}t^4N^{3-2p}\int f^4+o(1),
\]

其中 \(\delta_\lambda>0\)，表示参数先固定、随后才取尺度极限。主二次代价严格大于负四次修正。原磁源 normalizer 的四阶导数另有完整的条件累积量公式；Lebowitz 迫使其中四个连通项抵消平均 onsite 正贡献。该计算不证明物理有效四次耦合为负，也不否定 Gaussian 候选；它排除了把零点裸系数直接当作实际宏观正四次成本的推断。

另两条探索没有获得更强控制，因此没有新增重复正文。端点条件第四矩阵之差不提供所需的正半定性：在 \(\sigma_v=\pm\sigma_u\) 的条件律中，令 \(f_\pm=E[M\sigma_u\mid\sigma_u\sigma_v=\pm1]=(F_u\pm F_v)/(1\pm g)\)，重复标记直接给出端点矩阵 \(Q_\pm=2f_\pm^2\left(\begin{smallmatrix}1&\pm1\\\pm1&1\end{smallmatrix}\right)\)。所以 \(Q_+-Q_-\) 的特征值是 \(4f_+^2\) 和 \(-4f_-^2\)，一般不能直接应用 Gram 热核论证。即使额外假设整个冷却区间的源势可比，将已有两个下界积分也只得到 \(\delta_N\gtrsim\chi_N^{3/5}/N^3\)，弱于已有 \(\delta_N\gg\chi_N/N^3\)。共形方向的热核正则化仅强收敛于固定源，对增长截止阶数没有算子范数小量，仍留下特殊共形方向的带符号 connection 响应。没有把这些失败当成原题反例。

## 第六批条件亏损与原热响应

[条件回路响应](../work/cyclic-response.md) 对每个实际恢复前背景，令 \(g_e=E\sigma_u\sigma_v\)、\(A_e=\operatorname{Cov}(M_N^2,\sigma_u\sigma_v)\)，并令 \(K_{e,\pm}\) 是端点乘积等于 \(\pm1\) 的各自归一化条件律中的原源第四亏损。通过明确保留 partition function 的端点融合，继承的四阶 signed clock 比较给出

\[
K_{e,+}\ge|K_{e,-}|,\qquad
C_e=\frac{6g_e}{1-g_e^2}A_e^2
+\frac{1-g_e^2}{2}(K_{e,+}-K_{e,-}).
\]

两项均非负。第一项总量仍受先前平方方差增量上限控制，因此新的非负条件差 \(\mathcal R_e=(1-g_e^2)(K_{e,+}-K_{e,-})/2\) 满足

\[
0\le1-\frac{\sum_e\varepsilon_e\mathcal R_e}{K_N}
\le C\frac{\chi_N}{N^3\delta_N}\longrightarrow0,
\]

统一于所有确定恢复顺序。正文给出 comb 生成树后逐 plaquette 填充的完整顺序，包含全部跨盒边界原键；每个后续回路都满足 \(g_e\ge(\tanh\beta_c)^3\)，并承载几乎全部方差与条件差总量。短回路的正性已经支付，仍需控制

\[
\frac{K_{e,+}-K_{e,-}}{V_{e,+}-V_{e,-}}
\ge cV_N
\]

于一个承载固定比例方差增量的步骤集合。条件律的单源 Gaussian 近似不能控制这个小量之比；正文给出这点的统一定量说明，没有使用全阶六累积量符号。

[Gram 热响应](../work/gram-response.md) 沿用 DSS 的第四矩阵正半定性。令 \(F_u=E[M_N\sigma_u]\)、\(R_{uv}=-\kappa_4(M_N,M_N,\sigma_u,\sigma_v)/(2F_uF_v)\)。它是非负单位向量 Gram 核，且

\[
\delta_N=\left\|\sum_u\frac{w_uF_u}{V_N}v_u\right\|^2,
\qquad A_{uv}=F_uF_v\|v_u-v_v\|^2.
\]

反射立方体热核给出维数无关的有限 Hilbert 向量不等式：若 \(n=m^3\)、\(\eta=n^{-2}\sum R_{uv}\)，则内部边能量至少为 \(cn^{1/3}(\eta^{-2/3}-1)\)。没有丢弃边界能量；使用的是内部 Neumann 链。用于固定正光滑源的一块正平台后，实际局部耦合导数满足

\[
\boxed{\delta_N\le d_f\ \Longrightarrow\
\mathcal T_N:=\sum_{e\subset U_N}A_e
\ge c_fN\chi_N^2\delta_N^{-2/3}.}
\]

这是小原亏损迫使热响应增大的无幂律关系。自动热响应上界仍只给弱的可趋零亏损下界，没有提供 \(C_e/(V_NA_e)\) 的正下界。

同一核的总质量还使介观匹配前提减弱：仅在单个原源 \(\delta_N\to0\) 的分支上，取 \(r_N=N\delta_N^\alpha\)、\(0<\alpha<1/3\)，经整数取整后有 \(r_N\to\infty\)、\(r_N/N\to0\)，且端点匹配缺陷的配对平均至多为 \(C\delta_N(N/r_N)^3\to0\)。无需先假设完整 Gaussian Riesz 场。具有端点负载和配对权重上限的中心双副本扰动于是满足

\[
L_{N,r_N}\asymp\chi_N^2/N^3,
\qquad \mathcal F_{N,r}\le CN^3/r.
\]

第二式由原态 Lebowitz 和 infrared 界按端点近远区分解得到，是零强度 Fisher 上界，不是下界、发散定理或有限强度熵估计。此前介观融合文中的更精细 continuum 渐近和固定正倾斜障碍仍保留其额外前提。

## 第六批带噪源与旋转抵消

[带噪源响应](../work/source-visible-response.md) 在实际方差补偿路径上固定 \(Z=X_N+\varepsilon G\)、\(\varepsilon>0\)。即使后验增加了负的 rank-one 二次耦合，条件 parity 证明仅需有界局部场，仍给出

\[
\boxed{\inf_k E_{t,\theta}\operatorname{Var}(E_B-kX_N^2\mid Z)
\ge c_{\varepsilon,f,M}N^3,\qquad tq_N\le M.}
\]

因此完整配置 Fisher 与带噪标量 Fisher 之差至少为 \(cN^3\theta'(t)^2\)。这证明广延的信息丢失，不声称它占全部热信息的固定比例。原先认证广延热能方差的平衡 parity 观测，其后验投影甚至满足 \(\|E[H\mid Z]\|_2\le Cq_N\to0\)。精确无噪标量可编码有限自旋记录的算术问题被明确隔离，没有将本结论扩大到收缩噪声。

对两个方差一的正源 Lee–Yang 律，正文支付全局 Fock 余项、似然分母与尾部，给出双向比较

\[
D_{\rm KL}(P_\varepsilon\Vert Q_\varepsilon)
=\frac{(D_P-D_Q)^2}{48(1+\varepsilon^2)^4}
+O_\varepsilon((D_P+D_Q)^3).
\]

局部 Hermite/Edgeworth 机制明确继承早期 scalar calibration；本批记录所需全局距离形式并用于实际补偿路径。原亏损趋零时，任意两个有界补偿时间的带噪源熵为 \(O(D_{N,0}^2)\)。另一方面，可见冷却项的二次投影强制为非零，它须与磁项抵消；正文给出实际热响应的积分二次主项及四次修正。端点接近没有被误用为瞬时参数 Fisher 上界。留下的具体量是热坐标下的集体四阶残差 \(dD/d\theta\)，而不是微观热能总方差。

[旋转抵消](../work/angular-cancellation.md) 研究已经去除二次插入后的正 current 包络。假设候选场非高斯、全律相似协变且有 Riesz 协方差，对明确的非负、单位协方差范数、degree \(L_n\asymp n\) 的球面帽源，证明

\[
-\kappa_4(\Psi(|Jh_n|),\Psi(h_n),\Psi(h_n),\Psi(h_n))
\sim c_*n,\qquad c_*>0.
\]

正第四测度的绝对连续性和帽源的缩放轮廓保证严格正性。于是即使在所有 \(r>0\) 和 \(H\ge h_n+r|Jh_n|\) 中优化，已有上界表达式 \(K(H)e^{Q(H)/2}/(24r)\) 仍至少为 \(cL_n\)，平方仍有 \(cL_n^2\) 代价。该结论在场已经共形、实际 score 为零时也成立，因此排除的是这一具体绝对包络策略；没有下界实际旋转信息，也没有否定其它带符号 current 方法。

## 第五批原态回路与中间补偿

[回路恢复](../work/collective-response.md) 进一步区分前批的原键步骤：“桥”连接此前不同的确定交互图分量，“回路”连接此前已连通的端点，两者均不指 sampled current。令 \(t=\tanh\beta_c\)。任意确定恢复顺序都满足

\[
\sum_{e\ {\rm cyclic}}L_e
\ge\frac{t^2(1-t^2)}{1+t^2}
\left(V_N-\sum_xw_x^2\right).
\]

证明为每对源点追踪首次连通的唯一桥，比较其新生相关与最终模型中包含该键的单个 plaquette。两次 GKS 给出严格增益，故有固定正比例的最终临界方差必须来自回路。

更强的明确顺序是：先恢复含源立方体内的一棵生成树，再恢复一条外接键，最后恢复全部剩余原键。嵌入 \(\mathbb Z^3\) 的树在固定有限耦合下有统一可和的二点函数；其带重复标记的准确四点公式也给出树源 \(V_T,K_T=O(N^3)\)。外接第一条键连到无源、spin-flip 对称的外部，源边缘律不变。以后每一步都是回路，于是

\[
\sum_{e\ {\rm cyclic}}L_e=[1-o(1)]V_N,
\qquad
\sum_{e\ {\rm cyclic}}\epsilon_eC_e=[1-o(1)]K_N.
\]

这是指定原模型的无条件结论，仍不控制两份总量之比。回路中的准确响应为

\[
C_e=4(F_vH_u+F_uH_v)
-\kappa_6(M_N,M_N,M_N,M_N,\sigma_u,\sigma_v),
\]

其中 \(F_u=E[M_N\sigma_u]\)、\(H_u=-\kappa_4(M_N,M_N,M_N,\sigma_u)\)。桥上的混合六阶项因独立分量而消失，回路上却未得到所需控制。源平均的桥校准只返回已有块亏损，不能自行提供固定幅度。

[中间补偿](../work/intermediate-compensation.md) 首先把首批分块证书推广到所有耦合不超过 \(\beta_c\) 的零场最近邻冷却基底。若其同一弥散源方差 \(\widehat V_N/s_{2,N}\to\infty\)，则一致地有

\[
\widehat d_NW_N^2/\widehat V_N\longrightarrow\infty.
\]

该推广使用实际条件边界与 critical plus 比较；提高耦合时使用 GKS 的正系数展开，没有错误地假设耦合增大给出自旋随机序。

令 \(L_N=W_N^2/V_N\)、\(q_N=s_{2,N}/V_N\)。若 \(q_NL_N\to0\)，则每个固定 \(c>0\) 的实际补偿时间 \(t_N=cL_N\) 均早于完整冷却，且

\[
\boxed{\liminf_N D_{N,t_N}\ge12/25,
\qquad t_Nq_N\to0,
\qquad\theta_N(t_N)\to0.}
\]

固定光滑源下，该前提等价于 \(\chi_N^2/N^3\to\infty\)，目前没有无条件证明。严格幂律 \(1<p<3/2\) 会支付它，并给出 \(t_N\asymp N^p\ll N^{3/2}\)。正文另给全部有限支撑源的明确增长时间下界，结合 native susceptibility limsup 可得到无幂律前提的补偿正亏损子列，量词没有提升成全部尺度。

在保留宏观源缓冲区时，任意 \(t_Nq_N\to0\) 的补偿序列都满足：每个固定有限自旋集合的平移边缘律，一致返回原临界律。证明先用固定冷却的次临界衰减逼出 \(\theta_N\to0\)，再支付新增集体耦合的行和并应用临界唯一性。局部返回并不等于原归一化场律等价。将上述正亏损倒推原律只得到 \(D_{N,0}\gtrsim L_N^{-4}\)，仍弱于已有 \(D_{N,0}L_N\to\infty\)；固定时间的补偿正下界继续开放。

该文还在真正的正源区域内证明，若 \(tq_N\le M\)，则

\[
\inf_{k\in\mathbb R}\operatorname{Var}_{P_{t,\theta}}(E_B-kX_N^2)
\ge c_{f,M}N^3.
\]

原键热能不能由一个二次集体源完全补偿。条件 parity 插入的 Gram 行和控制给出此界，并可在源区域其余自旋条件下重用，故两个熵方向均至少为 \(cN^3\theta^2/2\)，且正源区域自旋律的 affinity 至多 \(e^{-cN^3\theta^2/8}\)。它仍不下界单个集体源 \(X_N\) 的后验能量残差，也没有证明上述特定补偿时间满足 \(N^{3/2}\theta_N\to\infty\)。

## 第五批定量共形信息

[旋转后验](../work/angular-posterior.md) 保留前批明确的完整场律相似协变、Riesz 协方差与固定 Gaussian 观测噪声前提，证明更强的二择：

\[
\begin{cases}
I_L=0&\text{对每个 }L,\quad\text{若场律共形};\\
I_L\ge cL^2&\text{对所有充分大的 }L,\quad\text{否则}.
\end{cases}
\]

一个固定环状光滑源的非零 Ward 响应，在 outward dilation 下准确放大 \(\lambda\) 倍；Riesz 谐谱表明 \(L\asymp\lambda\) 即可保留固定比例的响应。以有界 characteristic cylinder 对 score 作对偶，得到平方信息下界。它无需遍历性，且没有在格点极限中偷换成未受控的移动源。

所以所需原模型估计可放宽为

\[
\boxed{\liminf_{L\to\infty}L^{-2}
\limsup_{a\to0}I_{a,L}=0.}
\]

实际合并 score 仍只有 \(O(L^5)\) 的自动上界。准确 missing-information 恒等式将差额写为带 \(Z\) 权重的后验协方差；Gaussian 后验加入的二次耦合未必铁磁，不能直接套用 DSS。

同时，本批用非负、degree \(O(n)\)、角宽 \(1/n\) 的明确 Chebyshev 球面多项式，证明局部响应的标量项和输运项**各自**具有 \(\Omega(L^2)\) 的后验平方范数。单点 DLR 的准确二次配对给出标量下界；Riesz 协方差迫使总旋转响应的二次投影为零，因此输运项带相反的同量级投影。这个事实即使在场律已经共形时仍成立，严格排除分开取范数再用三角不等式来证明上述次二次条件。去掉共同二次投影之后的高阶带符号响应仍需控制。

## 第四批补偿与集体响应

[补偿端点](../work/compensated-endpoint.md) 在每个实际补偿时间 \(t\) 冻结热反项，再从冷却基底单独运行二次倾斜。原方差为一，冷却基底方差为 \(b_t\)，当前亏损为 \(D_t\)。Lee–Yang 流的新单调量

\[
F(d)-\log V,\qquad
F(d)=\tfrac12\log d+\tfrac14\log(3-d)
\]

给出更强的转移

\[
\boxed{D_0\ge b_t^4D_t\sqrt{(3-D_t)/3}
\ge(1+t)^{-4}D_t\sqrt{(3-D_t)/3}.}
\]

因此，若原亏损趋零，则在所有可达且满足 \(D_0(1+t_N)^4\to0\) 的增长时间内，补偿后的方差一源仍趋于 Gaussian，且固定矩全部收敛。这里的时间窗由先前的对数量级扩展到 \(o(D_0^{-1/4})\)，没有假设原亏损实际趋零。

补偿曲线实际延续至全部源盒原键完全冷却的唯一时间 \(T_*\)。令 \(s_k=\sum_xw_x^k\)、\(q=s_2/V\)、\(g=V^2s_4/s_2^4\)。对全部实尺度的固定弥散源，\(T_*q\to1\)。端点由同一原归一化下的加权独立自旋 Curie–Weiss 律准确给出：\(g\to0\) 时 Gaussian 且 \(D_*\sim2g\)；\(g\to g_0\in(0,\infty)\) 时为方差一的四次势密度；\(g\to\infty\) 时趋于 \(\pm1\) 等权律且 \(D_*=2-6/g+o(g^{-1})\)。正文控制全局尾部，保留移动归一化，并给出相应时间修正。

对指定模型，\(g_N\asymp\chi_N^2/N^3\)。Duminil-Copin–Panis 的原二点下界与 MMS 可推出 \(\limsup g_N\ge c_f>0\)，只保证某些无界尺度上的**改变后端点**有正亏损。即使这个亏损趋于二，倒推原律也始终满足

\[
q^4D_*\sqrt{(3-D_*)/3}\le 2s_4/V^2.
\]

右侧只是已有独立自旋对角下界，远弱于首批的原态增强。因此端点分类没有被报告为原非高斯性突破；可用的新工具是中间增长时间的多项式转移。

[集体响应分配](../work/collective-boundary.md) 删除全部与源盒相交的原键，再按任意确定顺序逐键恢复。保留最终原态 \(V_N\)、\(K_N=2\delta_NV_N^2\)。在每一步恢复前的实际删键背景，令 \(L_e\) 为方差增量、\(C_e=\partial_{J_e}[-\kappa_4(M_N)]\ge0\)、\(\epsilon_e=\tanh\beta_c/(1+G_e\tanh\beta_c)\)。继承的精确单键恒等式给出

\[
K_N=2\sum_xw_x^4+\sum_e\epsilon_eC_e+3\sum_eL_e^2.
\]

本批新增统一上限 \(\sum_e(L_e/V_N)^2\le C\chi_N/N^3\)。与首批 \(\delta_NN^3/\chi_N\to\infty\) 组合，得到

\[
\boxed{0\le1-\frac{\sum_e\epsilon_eC_e}{K_N}
\le\frac{C\chi_N}{N^3\delta_N}\longrightarrow0.}
\]

结论一致于所有确定恢复顺序，包含每条跨越源盒边界的原键，不假设临界指数。于是改换顺序或按对数空间尺度分组，不能靠平方方差增量解释已有的亏损增强。仍缺的是承载固定比例方差增量的步骤上，集体比率 \(C_e/(V_N\operatorname{Cov}(M_N^2,\sigma_e))\) 的正平均下界。

## 第四批介观融合与旋转响应

[介观融合](../work/mesoscopic-fusion.md) 明确假设原自旋场有全部固定矩收敛的 Gaussian Riesz 极限。取两个距离 \(r_N\) 的正局部平均的乘积作为配对观测，先在固定 \(\eta=r_N/N>0\) 取场极限，再令 \(\eta\downarrow0\)，可以选择实际原格点上的对角族 \(r_N\to\infty\)、\(r_N/N\to0\)。这次取得了该介观观测的正响应，无需假设最近邻能量与连续平方场已经匹配。

对中心双副本扰动，宏观归一化后的第四谐波导数 \(L_N\to L_0>0\)，而原律下的 Fisher 信息满足

\[
F_N\sim A_\rho\eta_N^{3-8\Delta}\int b^2,
\qquad \frac{L_N^2}{F_N}\longrightarrow0.
\]

每个格点的配对端点总权重仍统一有界。这里的 Fisher 二次代价只描述零强度响应，没有被冒充有限强度熵。正文另行证明更强的有限强度结论：在任意固定 \(\eta>0\) 下，每个固定正倾斜的归一化因子都发散，倾斜律与原律的 TV 距离趋于一，并且完整 rescaled 场对逃离 \(\mathcal S'\times\mathcal S'\) 的每个紧集。该非紧性结论没有无条件推广到缩小 \(\eta_N\) 的对角族。介观匹配已经支付；把响应转回原亏损的实际律比较仍未支付。

[局部 Gibbs 旋转响应](../work/angular-response.md) 对每个格点引入实际单点翻转密度

\[
r_x=\exp\{-2\beta_c\sigma_x\sum_{y\sim x}\sigma_y\}.
\]

对紧支撑向量场 \(V\) 与标量 \(m\)，定义不依赖观测源、球谐阶数或噪声的局部响应

\[
\mathcal A_a(V,m)=
\sum_{x,i}\frac{V_i(a(x+e_i/2))}{4a}
\sigma_x\sigma_{x+e_i}(r_{x+e_i}-r_x)
-\tfrac12\sum_xm(ax)(r_x-1).
\]

选择包含球面旋转向量场的紧截断 \((V_R,m_R)\)，完整球谐记录与其 Gaussian 观测 \(Z_{a,L}\) 始终保留。其旋转 score 满足以下 \(L^2\) 比较

\[
\left\|s_{a,L}-E[\mathcal A_a(V_R,m_R)\mid Z_{a,L}]\right\|_2
\le C_{L,\varepsilon}R^{-3+\Delta}
+C_{L,R,\varepsilon}\bigl(a^{3-2\Delta}+a^{5-3\Delta}+a^{2-\Delta}\bigr).
\]

先固定 \(L,R\) 令 \(a\to0\)，再固定 \(L\) 令 \(R\to\infty\)。邻点二阶 Hermite 矩阵的差提供额外一个格距，使格点误差在 \(\Delta<3/2\) 内消失。证明直接使用无限临界态的有限 DLR 变换，没有引入未受控的临界热浴 Poisson 逆。

这把前批的旋转 Fisher 条件接到一个显式原模型对象。仍须证明其后验投影在上述有序极限后随 \(L\) 一致有界。局部平稳性只给 \(E\mathcal A=0\)，短程正交性只给原始范数 \(O_R(a^{-5/2})\)，均不支付所需界。第五批补充来源比对后确认：[早期 projected Ward score](../../critical-3d-ising-conformal-limit/work/projected-ward-score.md) 已证明一般局部公式、Gaussian 后验桥接及更强的格点余项；第四批应记为它对球面全局判据的应用，而非新的通用桥接定理。该补正保留公式与证明的有效性，修正原先过宽的贡献表述。

## 第三批局部磁响应

[局部补偿路径](../work/local-magnetic-response.md) 保留原方差归一化源 \(X=S/\sqrt{V_0}\)，在源盒 \(B\) 中加入二次磁倾斜，同时冷却全部与 \(B\) 相交的原最近邻键：

\[
dP_{t,\theta}\propto e^{tX^2/2-\theta E_B}d\mu_{\beta_c}^{\mathrm f},
\qquad E_B=\beta_c\sum_{e\cap B\ne\varnothing}\sigma_e.
\]

若源在至少一对相邻格点上为正，记 \(q=\sum_xw_x^2/V_0<1\)，则在 \(0\le t<q^{-1}-1\) 上存在唯一递增 \(C^1\) 参数 \(\theta(t)\in[0,1)\)，使 \(E_{t,\theta(t)}X^2=1\)。全部实际 pair 耦合始终铁磁。对每个固定非负紧支撑光滑源，临界 susceptibility 发散使 \(q_N\to0\)，故路径覆盖每个固定 \(t\)，包括 \(t=1\)，一致适用于所有足够大的实尺度。

沿这条实际路径，原亏损 \(D_0=3-EX^4=2\delta\) 和补偿亏损满足

\[
\boxed{\quad
D_t\le\frac{12D_0e^{4t}}{12+5D_0(e^{4t}-1)}\le e^{4t}D_0.
\quad}
\]

证明把 Lee–Yang 的 \(\kappa_6\ge(10/3)D^2\) 与仅四阶的耦合单调性组合。后者通过有限四态 clock 的归一化 character 比较完整写出，并明确沿用 defect unit 的独立证明；没有使用先前存在资格限制的全阶 CJN 推断。该界使另行取得的补偿律正亏损可乘法转移回原律，但目前没有该正下界。

若 \(D_0\to0\)，先冷却、尚未加入二次倾斜的源方差满足 \(b_t=(1+t)^{-1}+O_t(D_0)\)。因此方差补偿在 \(t=1\) 时确实移除了约一半的原方差；相对于这个冷却基底，二次倾斜仍低于 Gaussian 临界阈值。任意方差为一的补偿律，与原未补偿临界倾斜的源律都渐近分离。不能把未补偿倾斜的自动非高斯下界移给补偿律。

正文还给出三个相邻自旋的准确局部例子：沿固定源方差的热反项，第四亏损的变化符号由正权 \(a^2-b^2\) 决定。完整似然是同一源的四次函数，故其熵代价全部在源边缘可见。该有限源机制仍不提供弥散源下界。

## 第三批微观响应的限制

[非线性边界](../work/nonlinear-boundary.md) 从任意有符号场下的严格 DSS 比较

\[
0\le\operatorname{Cov}_h(\sigma_x,\sigma_y)
\le G_D(x,y)\min\{1-m_x^2,1-m_y^2\}
\]

导出 \(K_\eta''(s)\le B-D_\eta^{\max}(s)\)。对半径 \(r_N\to\infty\)、\(r_N\le N\) 的立方体内部和全部弥散正源，证明

\[
\sup_{\eta,|s|\le T}D_\eta^{\max}(s)
\le C\left[\frac{\ell+1}{r_N+1}+m_\ell^2+
\frac{T^2\chi_N}{N^3}\right].
\]

取 \(\ell=\lfloor\sqrt{r_N}\rfloor\)，临界连续性及首批的原亏损增强说明，上界在 \(T=c/\sqrt{\delta_N}\) 的整个强度窗口内仍趋零，统一于每个实际有符号外部。积分后的改进为 \(o(t^2)\)；在固定强度是 \(o(1)\)。这是显式端点磁化修正的消失定理，并不声称剩余集体条件关联亏损 \(B-K_\eta''-D_\eta^{\max}\) 消失。

[Clock 响应](../work/clock-anisotropy.md) 使用原态的两个独立副本和 \(Z=e^{-i\pi/4}(X+iY)/\sqrt2\)。令 \(\epsilon_e=\sigma_u\sigma_v\)、\(m_e=E\epsilon_e\)，向副本积律加入中心 Ashkin–Teller 相互作用 \(g\sum_e(\epsilon_e^\sigma-m_e)(\epsilon_e^\tau-m_e)\)，得到

\[
\left.\partial_g E_g\operatorname{Re}Z^4\right|_{g=0}
=\frac32\sum_e\operatorname{Cov}(X^2,\epsilon_e)^2.
\]

所有单副本期望的一阶响应都为零。这个精确正切向响应涉及改变后的四自旋 Hamiltonian；它不是原 \(g=0\) 第四亏损的正下界。微观匹配缺口可准确写成

\[
\lambda_{N,e}=
\frac{\operatorname{Cov}(X_N^2,\epsilon_e)}{2s_us_v}
=1-\frac{-\kappa_4(X_N,X_N,\sigma_u,\sigma_v)}{2s_us_v}
\in[0,1],\qquad s_u=E[X_N\sigma_u].
\]

需要控制近邻融合区的加权空间平均 \(\lambda_{N,e}^2\)；固定光滑自旋源的 Gaussian 收敛并不支付这一微观能量响应。局部 \(\cos4\theta_x\equiv1\)、接触四元组贡献在题定归一化下消失，以及软钉扎 torque 的发散与延拓依赖，都有直接推导。Gaussian 比较还表明形式相关的 charge-four 复合场其原始平滑版本可没有有限方差极限。这些限制不否定经过额外重整化的路线，更不否定原题。

## 第三批带符号尺度响应

[带符号曲率](../work/signed-scale-response.md) 以原轴向 \(q_n=G(ne_1)\)、\(h_n=n(1-q_{n+1}/q_n)\)、\(K_n=n^2\Delta^2q_n/q_n\) 得到

\[
\begin{aligned}
(2p+1)\log\frac{M^pq_M}{N^pq_N}
={}&-\sum_{n=N}^{M-1}\frac{K_n-p(p+1)}n
+\sum_{n=N}^{M-1}\frac{(h_n-p)^2}n\\
&-h_M+h_N+O_p((1+\log N)^3/N),
\end{aligned}
\]

误差统一于 \(M>N\)。因此更弱的充分判据是

\[
\sum_n\frac{K_n-p(p+1)}n\text{ 带符号收敛},\qquad
\sum_n\frac{(K_n-p(p+1))^2}n<\infty
\quad\Longrightarrow\quad q_n\sim A n^{-p},\ 0<A<\infty.
\]

仅第一个条件已推出正则变化，但幅度可以趋于 \(+\infty\)；在该前提下有限幅度恰等价于 \(\sum(h_n-p)^2/n<\infty\)。正文用明确的正 Laplace 非 Ising 比较实现这份正漂移，不能删去它。另有无条件曲率预算 \(\limsup(\log M)^{-1}\sum_{n\le M}\sqrt{K_n}/n\le\sqrt6\)，以及控制指数稳定的非负饱和缺陷分解。目前没有原 Ising 曲率的实际抵消或所需平方可和估计。

## 第三批共形刚性

[全律刚性](../work/conformal-rigidity.md) 先明确假设已有带 Riesz 协方差的完整球面场律 \(\mu\)，且其整个场律在欧氏运动和尺度变换下协变。令 \(G=SO_0(4,1)\)、\(P\) 为固定极点的相似群、\(K=SO(4)\)。球面旋转平均 \(\bar\mu=\int_K k_*\mu\,dk\) 是 \(G\)-拟不变律。在相对于它的分解 \(\mu=\lambda+\sigma\) 中，绝对连续部分 \(\lambda\) 是 \(\mu\) 内最大的共形不变子测度；对每个移动极点的 \(g\)，

\[
\mu\wedge g_*\mu=\lambda,\qquad
\operatorname{Aff}(\mu,g_*\mu)=\lambda(E),\qquad
\|\mu-g_*\mu\|_{\rm TV}=1-\lambda(E).
\]

论证先在平均律上构造真正的全群半密度酉表示，再用 dilation 的 Mautner 收缩；没有从二点 Riesz 协方差直接假定 \(L^2(\mu)\) 的共形表示。该分解无需遍历性。

给球面场加入固定强度 \(\varepsilon>0\)、相同 Riesz 协方差的独立 Gaussian 噪声，保留共形性的等价性，也保留原场的非高斯性。对次数不超过 \(L\) 的完整球谐记录，用极限协方差白化，记实际格点向量为 \(X_{a,L}\)、噪声记录为 \(Z_{a,L}=X_{a,L}+\varepsilon\xi\)、后验均值为 \(m_{a,L}(z)\)。一个移动极点旋转的反对称生成矩阵为 \(B_L\)，其分布 score 是

\[
s_{a,L}(z)=\varepsilon^{-2}z\cdot B_L
\left(m_{a,L}(z)-\frac{z}{1+\varepsilon^2}\right),
\qquad I_{a,L}=E[s_{a,L}(Z_{a,L})^2].
\]

若 \(\sup_L\limsup_{a\to0}I_{a,L}<\infty\)，则全部共形协变成立。在显式固定阶矩收敛前提下，\(I_L=\lim_{a\to0}I_{a,L}\) 随 \(L\) 单调，且只有两个可能：共形时全部为零；否则趋于无穷。该准则允许旋转不变的非高斯场，不需要把普适第四包络压到零。其 Fourier 分子恰是前批的全阶带符号 current Ward 响应。

自动的协方差估计只给出 \(I_L\le(6\varepsilon^2)^{-1}\sum_{\ell\le L}\ell(\ell+2)(\ell+1)^2=O(L^5)\)。真正缺失的是原 Ising 源的截断一致控制；前提中的全律相似协变和原题的分离点光滑性也没有被本定理构造出来。

## 第二批原态结果

[分隔网信息定理](../work/separator-information.md) 不假设临界指数、幂律或 Gaussian 极限。对原态方差归一化的非负源 \(X=M/\sqrt V\)，观察分隔各块的实际格点自旋，记记录为 \(\mathcal F\)、\(Y=E[X\mid\mathcal F]\)、自由内部方差预算为 \(B\)。对真正的磁扰动 \(dP_t=e^{tX}dP/Ee^{tX}\)，用同一个零场核 \(\mathsf K=P(\cdot\mid\mathcal F)\) 恢复完整配置，证明

\[
D(P_t\Vert P_t^{\mathcal F}\mathsf K),\
D(P_t^{\mathcal F}\mathsf K\Vert P_t)
\le Bt^2/2.
\]

甚至只记录一个非线性标量 \(Y\)，也能用 \(P(\cdot\mid Y)\) 恢复整族磁实验，正、反向熵分别不超过 \(2Bt^2\)、\(Bt^2/2\)。这保留了参数无关的原态恢复核。

对全部弥散紧支撑源和任意 \(T_N\ge1\)、\(T_N^2=o(\chi_N)\)，可以选择一个确定的格点分隔网 \(S_N\)，使 \(|S_N|/N^3\to0\)、\(B_NT_N^2\to0\)。恢复误差在 \(|t|\le T_N\) 上一致趋零。这是原临界模型的无条件结论，涉及完整自旋律而不仅是单个矩。

同时，实际观测磁实验必须保留

\[
\begin{aligned}
D(P_t^{\mathcal F}\Vert P^{\mathcal F})
&\ge(1-B)t^2/2-\delta t^4/4,\\
D(P^{\mathcal F}\Vert P_t^{\mathcal F})
&\ge(1-B)t^2/2-\delta t^4/12.
\end{aligned}
\]

若 \(B_N\to0\)、\(\delta_Nt_N^2\to0\)，两向观测熵均为 \((1+o(1))t_N^2/2\)。正文另给出显式区分事件与原态 \(Y\) 的尾概率下界。微观记录的体积比例小，不意味着它在磁实验中没有信息；它也不自动成为固定光滑的连续边界观测。

[边界响应](../work/boundary-response.md) 说明下一步不能只用条件均值的二阶量。实际外部的精确证书是

\[
\delta\ge\frac{12}{t^4}
\left[(1-B)t^2/2-\log Ee^{tY}\right].
\]

但 \(\operatorname{Var}(Y)\ge1-B\)，所以零强度比较不产生所需严格余量。原临界态中的稀疏双自旋包给出 \(\delta_n\to0\)、\(B_n\to b<1\)、\(E|Y_n|\le1\) 的实际例子，严格排除以 \(E|Y|\) 替代确定 plus 响应的源一致捷径。该稀疏例子不是弥散场极限的反例。

对正权分配，只要固定比例的源质量仍在直径 \(O(N)\) 的块内，控制总 plus 响应就仍强迫原 wired 比率有界。改用大缓冲区的重叠 Hölder 分配时，二次预算反而满足 \(B_{\rm Hol}\ge1-\rho_L\)、\(\rho_L=O(1/L)\)，失去固定方差收缩。这两项限制使下一步转向实际非零磁强度的响应，而不是继续移动确定边界。

## 第二批共形与形变

[完整球面响应](../work/spherical-response.md) 将 Ward 余项精确表示为原双 current 的根分量中“带标记源点数减二”的带符号源级数。正包络第四亏损控制全阶绝对值，但使普适球面包络的第四亏损趋零也会使整个极限场 Gaussian。因此相互作用共形极限需要原空间源的抵消，不能通过抹去这份非高斯幅度实现。

原临界态中另有三个远隔自旋的准确有限源构造：协方差和同一源的四阶 Ward 响应均为零，六阶响应仍非零；可以用一个球面光滑函数的值与导数实现。函数依赖网格且没有一致光滑界，故只排除有限源的四阶封闭，不构成连续极限反例。

[大量局部磁模](../work/spatial-tilt.md) 在实际临界态上给出远处弱最近邻键形变。若键数为 \(m\)、增量为 \(\varepsilon\to0\)，整个自旋律的信息代价为 \(m\varepsilon^2\) 量级，即使相应协方差加权算子范数趋零。把键放得足够远时，完整场的每个固定 Wasserstein 距离和所有固定 Schwartz 矩的差仍趋零。此构造支付了倾斜后的指数误差；它区分全配置代价与源可见代价，没有证明同一宏观源区域内的形变可移除。

## 首批原模型进展

令 \(M_N=\sum_xw_{N,x}\sigma_x\)、\(W_N=\sum_xw_{N,x}\)、\(V_N=\mathbb EM_N^2\)，并统一使用

\[
\delta_N=\frac{3V_N^2-\mathbb EM_N^4}{2V_N^2}.
\]

对非负源支撑于 \(\Lambda_N\)、\(w_{N,x}\le a_0\)、\(W_N\ge\kappa N^3\) 的任意族，[分块定理](../work/current-route.md) 证明

\[
\boxed{\quad \delta_N W_N^2/V_N\longrightarrow\infty.\quad}
\]

包括任意固定非零非负紧支撑光滑源的所有大尺度。证明把原态条件期望逐块由 plus 边界控制，再用 GHS 和 Lee–Yang 产品：

\[
\log\mathbb Ee^{tM/\sqrt V}\le At+\tfrac12Bt^2,\qquad
\log\mathbb Ee^{tM/\sqrt V}\ge\tfrac12t^2-\tfrac1{12}\delta t^4,
\]
\[
\delta\ge\frac29\frac{(1-B)^3}{A^2}\quad(B<1).
\]

\(A\) 是全部块的 plus 平均磁化之和除以 \(\sqrt V\)，\(B\) 是 free 块方差之和除以原态 \(V\)。相邻块允许，所有边界层都保留。临界连续性只提供块平均 plus 磁化趋零；选取缓慢增长的块使 \(B\to0\)，得到无条件增强因子，没有得到其速度或 \(\delta\) 的正极限。

这确实增强了原物理 current 相遇下界；但 \(V_N/W_N^2\) 本身趋零，增强因子不意味着其乘积不趋零。

## 边界接口

仍需控制的具体量是

\[
H_*=\limsup_{r\to\infty}\frac{r^3m_r^2}{\chi_r},
\qquad
m_r=\langle\sigma_0\rangle_{\Lambda_r}^{+},
\quad \chi_r=\sum_{x\in\Lambda_r}G(x).
\]

本批证明以下条件性含义：

* 若 \(H_*<\infty\) 且 \(\chi_r\) 正则变化、指数 \(\alpha>1\)，则全部尺度 \(\liminf\delta_N\ge c/(1+H_*)>0\)。不需要固定纯幂幅度或逐点二点幂律。
* 即使不预设临界指数，[尺度记录组合](../work/boundary-record.md) 也给出同一下界于一个明确的 \(E_\eta\)。当 \(1<\eta<4/3\)，该集合有正下对数密度；当 \(1<\eta<3/2\)，有正上对数密度。因此 \(H_*<\infty\) 足以得到非高斯归一化 tangent。

记录族和密度是继承定理；将其与本批分块证书组合是这里的新推导。\(H_*<\infty\) 尚未证明，它已经蕴含一个未有现成来源支付的三维 wired 一臂多项式上界。正密度族没有被改称全部尺度，tangent 也没有被改称唯一纯幂极限。

## 归一化接口

第二批 [原轴向响应](../work/axial-response.md) 新增了不预设指数的实际约束。令 \(q_n=G(ne_1)\)、\(h_n=n(1-q_{n+1}/q_n)\)、\(K_n=n^2\Delta^2q_n/q_n\)、\(b_n=q_n(1+h_n)\)，证明

\[
0\le \sum_{n=N}^{M}\frac{K_n}{n(1+h_n)}
-\log\frac{b_{N-1}}{b_M}
\le C\frac{(1+\log N)^2}{N}.
\]

其中 \(K_n/(1+h_n)=O(\log n)\)。该量的对数平均与 \(-\log q_M/\log M\) 有相同聚点；原包络使其落在 \([1,2]\)，critical bubble 使下极限不超过 \(3/2\)。定量大曲率频率约束进一步给出 \(\liminf K_n\le15/4\)，另一 Wronskian 比较给出 \(\limsup K_n\ge2\)。这是相反方向的极限包络约束，不是 \(K_n\) 收敛或始终落在一个区间的结论，仍未支付固定幅度的可和误差。

[轴向曲率与 Gaussian 方差](../work/scaling-route.md) 给出两个不同层次：

1. 对 \(\psi(x)=e^{-|x|^2/2}\)、\(V(N)=\mathbb E(\sum_x\psi(x/N)\sigma_x)^2\)，仅 \(V(2N)/V(N)\) 和 \(V(3N)/V(N)\) 的全实尺度极限，就等价于全部 Schwartz 二点协方差在 Gaussian 方差归一化下收敛。证明使用继承的欧氏 tangent 定理与径向 Laplace 变换唯一性。
2. 对原轴向 \(q_n=G(ne_1)\) 和候选 \(p>0\)，定义

\[
e_p(n)=n^2\left(\frac{q_{n+1}-2q_n+q_{n-1}}{q_n}
-\frac{(n+1)^{-p}-2n^{-p}+(n-1)^{-p}}{n^{-p}}\right).
\]

若 \(\sum_n|e_p(n)|/n<\infty\)，精确离散 Wronskian 证明 \(q_n\sim A n^{-p}\)、\(0<A<\infty\)，并控制剩余幅度漂移。原谱表示与已知上下包络目前只给出未中心化曲率 \(O(\log^2n)\)，没有给出所需可和性。

协方差唯一性没有被提升成高阶场律唯一性；正则变化没有被提升成固定幅度。

## 共形接口

[奇偶聚类](../work/conformal-route.md) 在有限零场铁磁图上从 switching 导出带系数的 cross-pairing 上界，包含重复格点。假设极限整个协方差为 \(|x-y|^{-2\Delta}\)，则固定偶多项式或偶 Fourier cylinder 的平移协方差为 \(O(R^{-4\Delta})\)，奇观测为 \(O(R^{-2\Delta})\)。这加强了已有的定性聚类，但没有提供 Kelvin 律比较所需的熵上界。

[球面 Ward](../work/spherical-ward.md) 在显式二点幂律上界和已有场极限前提下，构造实际格点源在 \(S^3\) 上的分布极限。欧氏半径 \(R\) 的源截断误差在 \(L^2\) 中为 \(O(R^{-3+\Delta})\)，一致于网格。若极限场律已欧氏、尺度协变，则可数个球面多项式 \(h\) 的

\[
\mathbb E[\Psi_a(Jh)e^{i\Psi_a(h)}]\longrightarrow0
\]

等价于完整 Möbius 协变。这里 \(J\) 是一个固定球面旋转生成元；完整欧氏源是 \(v\cdot\nabla f-(3-\Delta)x_1f\)，两项的尾部抵消必须保留。二阶 Ward 自动成立，四阶 connected 响应是第一个非自动条件，之后仍需全部阶数。

## 已排除的磁转移捷径

在 [磁形变](../work/magnetic-route.md) 中，\(D=3-\mathbb EX^4=2\delta\)、\(H=\mathbb Ee^{X^2/2}\)、\(dQ=e^{X^2/2}dP/H\)。本批证明

\[
1-\|P-Q\|_{\rm TV}
=\frac{2}{\sqrt\pi}\frac{\sqrt{\log H}}H+O(H^{-1})
=\Theta\!\left(D^{1/4}\sqrt{\log(1/D)}\right).
\]

当原亏损趋零时，原律与临界倾斜律渐近奇异。且 \(D_{\rm KL}(P\Vert Q)=\log H-\tfrac12\)，统一有界的逆向熵与原亏损正下界等价。有限秩正铁磁二次形变在假设原 Gaussian 分支上也有明确阈值：阈值以下仍 Gaussian 且互相 contiguous，达到阈值后两律分离。倾斜产生的非高斯下界因此不支付原题所需的原律非高斯性。

## 来源与推导范围

* 已有 unit 的版本边界采用 [输入说明](../input/README.md) 的提交 8a78e40。本批读取所需正文，没有修改其它 unit 或仓库指引。
* 两点下界、critical bubble、临界连续性、GHS、weighted Lee–Yang 和 smoothing inequality 的主来源及准确使用范围记录在各正文。近期高维 mass scaling 与三维微扰重求和没有被当成指定三维模型的严格极限定理。
* 欧氏 tangent、边界窗口、Lee–Yang 零谱包络和 susceptibility record 等非平凡继承结果明确列为输入；本批没有重新独立认证其全部依赖。第四耦合单调性明确锁定 defect unit 的有限 clock 证明及采用版本；没有扩大到全阶 cumulant 单调性。
* 第六批明确区分继承与新增：第四矩阵 PSD、normalized signed clock 比较、局部 scalar Hermite 展开和 parity 系数抽取均有已读前序正文；新增的是条件差分配、Gram 热核后果、实际后验信息损失与积分热响应，以及优化 current 包络的截止增长障碍。
* 第七批完整阅读并采用全阶 Wick 增量比较，不把其 clock 递归重新报告为新定理。混合零场六点正性有前序三副本 Fourier 的明确证明，且包括重复标记；它只供应指定六阶上界，未被扩大为任意阶耦合单调性。精确辅助场 lift 及条件 action 同样有明确继承来源。
* 第八批沿用已读的 DSS 第四矩阵、局部 current 插入、native-hole 与 native–augmented 记录定理，新增各自的逆矩阵、辅助接触预算和整族转移推导。相对 susceptibility 的指数二明确引用并读取主来源定理 5.6；没有以点态 infrared 上界代替它。外部近期检索未提供本批采用的新固定三维模型极限定理。
* 第九批将继承的全 tangent 径向性明确锁定于已采用版本；新增热极限与谱轴 passage 之后才使用其方向夹逼。Coulomb 场刚性是继承结果，完整经典场收敛是本批的新组合结论；全阶步骤采用已有修正 Lee–Yang 证明。管域收缩直接读取有限图 modified Simon 主来源，辅助条件通道读取 DSS 任意场的自由内部域范围。既有路径容量下界经全文去重后不作为新结果。没有为这些继承输入组织额外独立认证。
* 第十批对继承的 native 衰减、平方根质量和 Coulomb 条件边界机制分别保留适用范围：质量论证在 \(p=1\) 重新支付幂次，未从旧 \(p>1\) 陈述直接外推；边界非线性饱和本身明确归于原单元，新增 strip、辅助通道及双向信息估计。新圆柱记录的原概率及手术重数均保留。近期自由域主来源检查只提供原方向的协方差捕获／下界，未被当成所缺的 Dirichlet 上界。
* 第十一批的热质量组合明确保留两个来源边界：固定次临界的简单极点采用 Campanino–Ioffe–Velenik Theorem 5.1 及其 Ising 推导，未扩大为温度一致的临界 OZ 定理；整格热窗口则采用已读的第四-only clock 比较、自由盒捕获、有限图原生四次根质量式和 FK 转移。本批在 Coulomb 端点直接计算有限式，未直接套用旧文严格 \(p>1\) 的推论。
* 第十一批局部条件方程采用已有严格 transmission 证书与混合六阶符号的原范围；零外部边界比较采用已读的任意 pair 有符号能量与 determinant 证明，保留全部 normalizer。外环接入的分量连通性、准确条件 fibre、临界完整记录 passage 和电荷稀疏化均写入新正文；没有进口超临界 loop 定理作为临界容量输入。
* 第十二批自由表面证明新增准确 \(U_4\) 导数、独立两侧的张量支撑与整条弱界面传播；使用既有 \(U_6\ge0\) 的重复标记范围，没有扩大高阶符号。删域源响应沿用已有 Gaussian 通道随机化与任意场 DSS 范围，新增完整似然 martingale 的矩控制和条件曲率插值。端点概率结果采用前批实际 plane/bulk 与整格热窗口，没有把普通谱概率和 susceptibility 加权谱混同。
* 第十二批慢能量的 sharp-length 输入明确采用 Duminil-Copin–Panis 的三维适用 Theorem 1.3 与 (1.11)，没有使用其仅在 \(d\ge4\) 陈述的相关长度定理。Coulomb 端点的 susceptibility 与长度计算重写在正文。外环查询比较采用已有完整未标记分量交换和单 vacuum arm 上界，保持先固定源标记、后作预设查询、最后原源平均的顺序。
* 第十三批有符号像比较使用已采用的固定标记对 DSS Hessian，新增反射界面的正积分余项及局部迹界。原边界平均翻转恒等式明确继承已全文读取相关推导的 [surface-influence](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/work/surface-influence.md)；这里只采用无额外二点幂律前提的局部恒等式。逆平方例子的 hyperbolic Green 核已对照 Dereziński–Gaß–Ruba 原文 (1.1)、(3.28)，它仅是比较性质不足的例子。
* 第十三批弱界面 normalizer 与磁实验转移采用已存在的 ordered Wick 增量和 FK 包络耦合；新增实际自由表面的窗口及端点重建。自适应方格表示采用原 parity 约束，临界 passage 保留完整分量记录和原源 normalizer。慢偶模全部构造于原临界态，未被替换成特定热能量的反例。
* 本批还全文读取并去重 [real-response](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/work/real-response.md)：其 (7)、(15)–(16) 已直接支付中心 plus 磁化证书。在 \(A_c>0\) 上取固定小 \(\ell=\lfloor\varepsilon N\rfloor\)，立刻有 \(\delta_N N m_\ell^2\ge c_f\)。固定27色缓冲核心给出较弱替代证明，因此没有新增重复稿或将此报告成本批新定理；尚缺的仍是匹配的 wired 磁化上界。
* 第十四批原能量结果采用已有 DSS 固定标记边矩阵，新增加权重心分散和近／远能量求和。完整自旋熵结论单独支付全部冷却路径的负指数预算，没有由临界方差小直接跳到指数换律。局部曲率采用已存在的四状态实字符协方差正性，没有假设八阶 cumulant 符号。
* 第十四批热窗口明确继承并全文读取有限 arbitrary-observer NB2；没有把平方根 native mass 本身列为新定理。新贡献是任意半径常数一致的真实自由盒优化、平移源覆盖和单尺度亏损速率。原谱支持、几何混合端点概率和 FK 场输运仍保留其继承范围。
* 第十四批全平面尾部采用已全文读取的原 additive gradient 证明，平面闭形式采用前序 nonlinear-channel 的原边缘法构造。Gaussian trace 解码本身已有，本批用其准确能量取得有限强度磁似然的增长时间稳定。薄边界和接缝均从有限 normalized law 出发，临界 passage 不交换未控制的无限界面求和。
* 第十四批完整弱 bulk record 明确去重 unit-2 的 bulk-hessian-control、thermal-noisy-record 及原 replica-overlap-channel。新白参照二阶范数含完整 regularized determinant；随机 posterior 的分母只在真实输出律下处理。新完整自旋局部冷却结论也与 fresh 3.3.8 的 homogeneous 场及有限 noisy-record 信息比较区分，没有声明整格温度换律的无限自旋相对熵。
* 第十五批沿用同一个 arbitrary-observer NB2 和固定标记边 DSS Gram 恒等式，新加入实际冷却路径中方差因子的准确消去，以及通过截断 homogeneous susceptibility 支付的势下界。局部外壳转移另给完整 normalized 双副本／FK 推导，不把有限能量或连通性一句话当作宏观下界。有限二次加热的系数抽取只使用左侧 GKS 非负系数，没有把普通函数不等式升格为 coefficientwise 比较。
* 第十五批点态能量结果使用已全文读取的 lattice-higher-point-convergence 矩 Hankel／local-cut 证明，新验证完整中心化星形与 shifted mirrors 的支撑条件；不依赖 composite MMS。原归一化窗口采用已有无振幅前提的相对 free-box capture。热谱积分与已全文读取的 TMI cutoff 结论区分；文中的 scalar Stieltjes 例子仅说明两种估计的差别，不是指定 Ising 反例。
* 第十五批任意固定观测强度明确归功于已全文读取的 matched-sobolev-audit 续接，不将其再报成新方法；新增的是实际经典端点的完整续接与随机 posterior law。原白参照下正、逆密度矩分别保留各自 Bayes 漂移，双向熵 passage 单独支付。有限辅助读出强度在 lattice limit 后才送至无穷，没有隐藏随尺度增长的观测。
* 第十六批均匀能量推导在每个 homogeneous law 中重新保留实际源 normalizer 和势，未把有限局部倾斜搬成整格温度换律。原 \(1/7\) 速率来自 subcritical bubble 的两种实际上界。能量 Fourier 证明以完整局部支撑的高阶镜面差分和 dyadic 求和选定离零代表，再构造 tangential single-layer 正谱，未先假设临界 transverse sum 有限。
* 第十六批两区域局部偶 covariance 只保留一份完整重接证明，供原能量重叠与局部偶场两稿共用。负 clock 上界直接展开有限 \(\mathbb Z_4\) Fourier flow，保留 partition sum normalizer；它不提供 connected covariance 的下界。热浴 filter 的误差留在原谱算子下，没有套入未知谱隙。
* 第十六批增长观测的全 chaos 锚点引用已修正的 Lee–Yang 高斯因子，而非较小的实际 Ising moment。OU contractive sector 已对照 [Carbonaro–Dragičević Proposition 5、41](https://arxiv.org/pdf/1609.03226) 的主文；新增的是显式 slit-sector harmonic measure、强度依赖的 Sobolev 预算及实际增长窗口。常数与衰减率没有从前批固定强度收敛中直接假定。
* 第十六批融合稿保留两个不同的极限次序：固定有限 lattice width 后取尺度极限，以及固定 macroscopic smoothing 后再减小宽度。Riemann 误差、高矩、实际 centering 与两条全实尺度对角序列均写入正文。未从微观 Gibbs locality、已有分离点解析性或固定平滑场矩推断 uniform fusion。
* 第十七批融合使用前批准确双副本／FK 事件，新构造 \(O(R)\) 的确定性二顶点连通细管，支付全部 incident-edge completion。正宽度使用已修正的 Lee–Yang moment bound，实际 centering 由 binomial 展开保留；Gaussian 部分通过精确 cells 和 Hilbert–Schmidt quadratic operator 处理，没有再使用无速率的对角选择。
* 第十七批源预测沿用已读 plane-clearing-covariance-flow 的有限 rooted identity、混合 annealed contraction、backward ridge 和 current-hit posterior sandwich，新增 bulk 的 \(d_N^{2/3}\) bracket、remainder smoothing 及负幂强度窗口。Binary-channel 比较的平方误差范围已给准确公式；它不是记录核之间的 Blackwell 比较。临界连续参照另用原 axis atom、完整 Fourier 上下界和 Schwartz covariance convergence 支付变分极限，boundary charge 与频率尾均保留。没有将其用于未满足平移不变前提的冷却族。
* 第十七批时钟将已有 source-sensitive mixed-sixth 恒等式用于整条实际冷却，并对原紧源和正 envelope 分别支付系数。新的四荷 current connected 比较保留每种重复标签和原 \(\Delta\) normalizer；无限态只取固定 observer 的有限占据下极限，不假设无限 current 分量局部化。
* 第十七批热矩阵元以原有限 Ising transfer 和 Doob law 直接微分，准确区分 transition score、stationary pair score、vacuum even 权重和 odd diagonal 插入。Positive Walsh block 与单列插值完整给出；独立链只用作估计代价的准确 benchmark。固定源谱 passage 未被提升为 leading weight、eigenfunction 或热导数的 passage。
* 分离点光滑性并非另一个完全没有接口的障碍。本批完整阅读并沿用已有 [高阶解析性](../../critical-3d-ising-conformal-limit/work/higher-point-analyticity.md)：在其平稳性、有限镜面多项式反射正性、二点离对角有界性和 Wick 上界前提下，每个已构造 tangent 的所有分离点矩核都有实解析代表。此继承结果不构造原题的固定纯幂、全序列极限，也不证明其共形性；没有为其组织额外独立复核。
* 写入正文的新数学结论均给出解析推导。文件验收检查涉及引用路径、控制字符与基本排版，不构成定理认证。支线曾以小图枚举探索一般单边曲率不等式，但没有取得一般证明，也没有将有限观察用于指定临界模型的结论。按入口要求没有额外组织独立复核。

## 接续方向

原题仍须进一步判定常数 \(A_c\)。若能证明 \(A_c>0\)，已有非退化经典场极限已经给出对原题全部允许指数的严格否定；若证明 \(A_c=0\)，则需控制无限逆刚度分支中的异常尺度与幅度。经典归一化的场唯一性和全阶矩收敛已支付，不应再次当作这条端点路线的未解接口。原归一化热窗口、临界谱积分 \(\Psi_c\)，以及第十六批 temperature-uniform 原比热／能量谱现都提供实际约束；尚缺决定临界分支的估计和原第四亏损或原谱 profile 的绝对速率。第十七批已取得能量真空谱与 spin excitation 热插入的有限 cylinder 桥接；未付的是其横截面面积、线性能量投影和真实 leading mode 的 exhaustion 控制，不能继续笼统称为完全没有原矩阵元公式。单独的局部正质量不能被当作原协方差有谱隙。

平面／体比率给出原次临界可观测量对零振幅分支的必要条件，但没有正下界选择分支。特定 \(E_B/N^2\) 的实际路径方差小量、完整自旋局部稳定幂次窗口及原能量点态 little-o 均已支付。第十六批又将特定 \(T_\theta\) 与原能量的方差、正全自旋重叠及 slow-sector 比较闭合到明确局部误差；不能继续把这一联系本身当作缺失。真正未付的仍是 \(\theta_N^*\) 归一化能量或该局部误差的紧性、上积分性，以及准确负 clock 响应在实际记录下的非零下界。局部二次积分分母、正第四残差趋零、有限负残差和后验长度预算均已存在；新的 \(N^3\int\Delta_\theta d\theta\) 上界也没有提供所需下限。

第十七批将正 envelope 的 deficit clock 改为 \(\chi_N\)，并把完整负 clock 项交给准确四荷分量的局部占据。这个量保留了原 covariance 的均值乘积和 repeated-source normalizer。下一步可直接研究该分量在真实 crossover 的占据、局部 quartet 与 native pair 导数之间的 connected 比较，或所需观测投影下界。两个不同的导数上界不能相除得出分量质量上界；无条件 Fourier current hit 上界也不能提供负响应正下限。

原态非高斯性的具体目标进一步集中到 plaquette 恢复路径的条件差商 \((K_{e,+}-K_{e,-})/(V_{e,+}-V_{e,-})\)。其分子已非负，分配已承载几乎全部原亏损；还需它在承载固定比例方差的步骤上达到 \(V_N\) 量级。新 Gram 热响应关系提供可尝试结合的原二阶导数约束，但本身不下界这个四阶差商。桥的 source-average 校准和短回路平方增益均不足。实际非线性外部的集体条件关联损失和确定 plus 响应仍是其它可用路线，保留未证 wired 上界的范围。

另一条明确的原 current 目标已不再缺适应性源选择：在 \(r_N=N\delta_N^\alpha\)、\(\alpha<1/5\) 的假设分支，必须对保持原 \(Q_w\) 的 native 分量和真正独立的介观 augmented 探针族取得相遇下界。整族转移预算可支付增长的副本数，但连接性本身只给薄路径，不支付所需命中概率。管域定理排除有限复杂度的预设窄管，而没有控制全部随机低容量集合；本批进一步说明，即使有 \(N^2\) 质量、\(N^2\) 内在长度和已知逃逸，容量仍可只有 \(N/\log N\)。所需新输入是带原概率控制的空间分散或直接电荷能量估计。探针首矩上限和确定性管容量均不能替代它。

外环接入机制已经支付局部手术和条件容量转移；第十二批同时证明固定绝对 anchor 与少量源标记预设查询都不足以实现其宏观事件。第十三批已给出无 anchor 事件的准确条件独立超图，控制增长代数内的全部自适应可能探索域，并支付完整 augmented 探针删域转移。下一步需要这份原参考随机几何中的容量增长下界；不能把已完成的适应性表示或探针 normalizer 再列为所缺输入，也不能要求一个已受 \(C/N\) 限制的固定族事件具有正概率。

第十四批尝试了跨代重新 canonicalize 和 source-moving worm，但没有取得空间下界，未另写一篇上界稿。前者对重叠方格产生硬禁集，下一代不能继续套用统一独立激活概率；后者的端点运动保留历史偏置，endpoint 网络的变分比较方向也只能给完整状态空间容量上界。即使轨迹有容量下界，最终奇偶分量仍可能因抵消丢失该容量。需要真正的条件纤维控制和最终分量的空间保留估计。

第十五批的几何尝试也未取得该下界。在 \(A_c>0\) 的已付热稳定窗口中，令 \(z=(\beta_c-\beta)N^2\sqrt{\delta_N}\to0\)，原谱估计反而给 \(m_\beta N\le Cz^{1/3}\to0\)。因此付得起的原记录转移处于相关长度以下，不能据此调用固定次临界的远场 OZ 几何。自由边界支线同样未支付完整二维界面的 fourth-response charge；没有另增重复障碍稿。

第十六批的新能量 little-o 可使相邻移动两源的合并 positive-current support 连通概率趋一，但这份支撑还含 even-current 增广边和未标记外环。它并不等于两个原 native odd 分量的相交或空间变厚，故未被报告成容量下界。桥响应重求和也已与旧 single-copy bridge 恒等式去重，没有新增重复稿。

局部补偿在满足 \(q_NL_N\to0\) 的增长时间已经有正亏损，尚需显著提前到固定时间，或取得更强的同源转移，才能改善原态结论。指定协方差输运后的 \(C_{\varepsilon,T}D_0\) 长度界现覆盖任意增长的正源分割；需要的是这个实际形状记录的独立正下界。反射双源的原始正长度来自协方差变化，同约束控制回路又准确返回原律。不同约束的交换子仍是原热残差。更多坐标和回路本身都不提供缺失的下界；另行重标度观测或能量时必须重新支付噪声与源预算。

辅助场方向已支付稀疏分隔网和正振幅分支典型条带的完整记录压缩，也已给出准确删域权重及零外部到自由域的有符号比较。第十二批取得真正自由表面的 \(\chi_\partial=o(N)\) 与势平方 \(\mathcal B_N=o(N)\)，并直接控制 \(q\) 下的非恒定源似然和条件协方差。第十三批把有符号自由 covariance 写成 \(C_D+R\)、\(R\succeq0\)，其 \(L^2_{\rm loc}\) 修正由原界面正响应积分承载。整张原平面预测能量、一维接缝的完整物理耦合区间、加权切向均值和任意固定强度的完整 bulk posterior 均已支付；第十六批给出完整记录律的明确增长窗口，第十七批进一步将完整源预测推进到亏损负幂窗口，并支付原临界态的无限连续精度预测极限。这些不应再次列为缺失。新的源均值与残差联合 Gaussian 极限没有支付隐藏偶信息、完整随机 posterior、特定能量重建或温度导数，也没有关闭二维界面 \(R=0\)、准确标量 \(z_{\mathrm f}/Z\) 内的自由体协方差及固定 lift 的 \(o(1)\) 势平方预算。全部微观线性滤波器的变分极限不是全部微观自旋条件律的极限；零 trace 与现有比较仍不足以推断自由域内部调和性。

局部偶代数现在提供另一条明确接口：每个固定局部偶 observable 的 \(N^{-2}\) 场为零，但 \(A_c>0\) 下有实际介观 block square 收敛到非零 Gaussian Wick square。第十七批已经付出 \(R_N^-=c\log(1/d_N)\) 和 \(R_N^+=N\exp[-\sqrt{\log(1/d_N)}]\) 两段明确宽度，并定位对应原加权四阶余项的完整抵消与消失。不能继续只要求一条未指定的对角序列，或将此加权余项误写成原整体亏损的正下限。新的工作须约束两段之间的过渡，或者从原局部相互作用或 native current 结构取得一个排除该过渡的机制；fixed-field Gaussianity 与 microscopic Markov 性本身仍未给出它。

二点方向现有精确带符号漂移式；在 \(A_c=0\) 分支，实际中心曲率的条件收敛仍须与正二次漂移的可积控制配合，才能得到原题的固定归一化。本批从逆协方差流取得了经典端点的真实尺度结论，但不同动量之间的温度差仍没有符号，不能直接给出异常幅度。可以寻找同时控制该色散差与幅度漂移的原谱或 current 机制。只证明异常指数稳定，或只控制无符号曲率预算，仍未解决非零异常幅度。

共形方向仍需合并后验响应的平方范数沿某个截止阶数子列为 \(o(L^2)\)。分开取标量、输运范数已被排除；第六批进一步排除了去除二次项后仍对第四 current 插入取正包络的优化策略。应控制真正带符号的高阶响应，或直接下界 missing-information 式中的加权后验协方差。Gaussian 后验未必铁磁。一般局部公式与格点余项有已补正的继承来源，不应重复推导来替代这个估计。先行的全场律唯一性与相似协变仍须单独证明。

第八批曾探索 Gaussian 正源的尺度单调性。所得径向响应重写与既有 magnetic virial、pressure-flow 结果重叠，GKS 与反射正性没有补足空间衰减比率的排序；该尝试没有取得新控制不等式，因此未增加重复文档。第十批对磁压、wired 响应和自由半空间的检查同样没有取得决定 \(A_c\) 的上界，未将继承的条件饱和或一般压力判据重复写成新结果。

第十七批构成实质进展：取得同一原亏损控制的显式融合范围、完整体源预测的亏损负幂窗口及其无限连续精度极限、原冷却的 susceptibility deficit clock、准确四荷分量的 connected 局部相遇界，以及保持面积和 excitation normalizer 的原热矩阵元桥接。没有得到决定 \(A_c\) 的估计；原题异常指数与幅度、非高斯性和全部 Möbius 协变仍开放。目标保持 active；没有作出完成、暂停或阻塞声明。文件验收只涉及链接与排版，不是定理认证；没有新增独立复核流程。
