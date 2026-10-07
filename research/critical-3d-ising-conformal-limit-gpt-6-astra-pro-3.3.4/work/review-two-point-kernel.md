# 二点核、接触预算与白噪声结论的独立复核

**第五批接续，2026-10-07。** 以下保留第四批审查的证明与当时范围。离零二点 \(C^\infty\) 现已由 [tangent-constraint.md](tangent-constraint.md) 证明并经 [新的独立复核](review-tangent-constraint.md) 核准；旧审查末节的光滑性缺口是当时状态。接触原子未全局排除，宏观第四严格正值和高阶分离光滑性仍未证明。

日期：2026-10-07。复核对象：[two-point-kernel.md](two-point-kernel.md)。同时完整读取其有限 FKG 比较依据 [clustering.md](clustering.md)，并使用本单元已独立复核的 [contact-normalization.md](contact-normalization.md)、[variance-field.md](variance-field.md) 和 [moment-transfer.md](moment-transfer.md)。本记录只新写审查文件，不改其他 unit。

**结论。** 主稿的绝对梯度界、离对角局部 Lipschitz 核、正位移测度及可能的接触原子、同一场子序列上的唯一协方差识别、四阶接触预算，以及“纯接触协方差在此 Ising 极限类中蕴涵 Gaussian 白噪声”均通过。没有发现需要撤回的数学结论。主稿已吸收正谱准确因子二与自由态临界左连续性的审查澄清；新增 §6 (6.1)–(6.4) 也已实际读回，与本审查 §8 一致。指数区间的交叉引用已核准为 [scale-orbit.md](scale-orbit.md) §5.2；本审查记录现冻结。

一级来源的直接核对范围为 ADC [arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4) §5.1 的 (5.2)–(5.4)，§5.3 的 Proposition 5.3、(5.16)–(5.17)，§5.5 的 (5.47)–(5.50)，以及此前已核对的 Theorem 5.6。还检查了 Appendix A.3 开头的质量表述和有限 transfer 公式，但不声称本次重读了整篇论文或所有附录证明。本审查不使用该文四维 Gaussian 主定理。

## 1. 正谱对象是二次 smear，不是单独的离轴项

固定 `β<β_c` 和横向位移 `y∈Z²`。设

\[
 u_n=G_\beta((n,0)),\qquad
 v_n=G_\beta((n,y)),\qquad
 w_n=u_n+v_n.
\]

在 ADC 的正二次谱表达中代入 `v=δ₀+δ_y`。利用横向反射对称，二次和准确为

\[
 \begin{aligned}
 \sum_{a,b}v_a v_b G_\beta((n,a-b))
 &=2G_\beta((n,0))+G_\beta((n,y))+G_\beta((n,-y))\\
 &=2(u_n+v_n).
 \end{aligned}
 \tag{R1}
\]

当 `y=0` 时，向量是 `2δ₀`，二次和为 `4u_n=2w_n`，仍是同一个因子。因此把正谱测度除以二，就得到 `w_n` 的正 Laplace 表达；`u_n` 使用单点向量。单独的 `v_n` 没有在此被断言具有正谱测度。

所需质量是 Proposition 5.3 的准确二次质量：`w₀=u₀+v₀≤2`。本推导不需要 Appendix A.3 中额外的普遍 `ℓ²` 质量上界。对这个有限 smear，质量有限直接可见。

为核对正性来源，还可在有限横向 Ising 截面上重建：跨层 transfer 矩阵是正对角因子夹着 `exp(βΣ_iσ_iσ_i′)`。后者为二阶矩阵 `exp(βσσ′)` 的张量积，其两个特征值 `2coshβ`、`2sinhβ` 均非负。沿轴方向取无限长度后，一个相同 observable 的两次插入给正谱权；在次临界区再取横向体积极限，与所引用的唯一无限态一致。这正说明为什么应该使用 (R1) 的完整二次 observable。

## 2. 绝对梯度估计与临界自由态

### 2.1 Laplace 差分

若 `b_n=∫e^{-na}dρ(a)`、`ρ≥0`，令 `k=floor(n/2)`。逐项有

\[
 \begin{aligned}
 0\le b_n-b_{n+1}
 &\le\int e^{-ka}\bigl[a e^{-(n-k)a}\bigr]d\rho(a)\\
 &\le\frac{2}{en}\,b_k.
 \end{aligned}
 \tag{R2}
\]

使用的仅是 `1−e^{-a}≤a` 与 `sup_{a≥0}ae^{-qa}=1/(eq)`；不需要一个与 `β` 无关的谱隙。两个正谱序列之差给

\[
 |v_{n+1}-v_n|
 \le(w_n-w_{n+1})+(u_n-u_{n+1})
 \le\frac{2}{en}(w_k+u_k)
 \le\frac6{en}u_k.
 \tag{R3}
\]

末步的 `v_k≤u_k` 来自 MMS：离轴点的最大坐标至少 `k`，先用其轴上比较，再用轴上单调性。常数统一于横向位移与次临界 `β`。

### 2.2 横向几何与平均

选定最大绝对坐标并反射、置换后，写 `z=(r,y)`、`r=||z||∞`。ADC (5.50) 正好适用于这种坐标选择，给横向单位步长的比较

\[
 |G_\beta(z\pm e_i)-G_\beta(z)|
 \le G_\beta(z-3e_1)-G_\beta(z+3e_1).
 \tag{R4}
\]

把右侧写成六个轴向相邻差，每项按 (R3) 控制；取固定充分大的 `r₀` 后，涉及的轴坐标均与 `r` 可比，且 `u_{floor(n/2)}≤u_{floor(r/4)}`。反向轴步也按相邻的 `n−1` 处理。因此所有方向都得到 `Cr^{-1}u_{floor(r/4)}`。

令 `m=floor(r/4)`。对 `||x||∞≤floor(m/3)`，MMS (5.4) 给 `G_β(x)≥u_m`。该箱有至少 `cr³` 个格点且包含于半径 `r` 的箱，因此

\[
 u_m\le C\chi_r(\beta)/r^3,
 \qquad
 |G_\beta(z\pm e_i)-G_\beta(z)|
 \le C\chi_r(\beta)/r^4.
 \tag{R5}
\]

同样的平均对 `G_β(z)` 本身给 `G_β(z)≤Cχ_r(β)/r³`。这里从未把 `χ_r/r³` 替换为与 `G(z)` 可比的量；没有获得所有尺度的相对 Harnack 界。

### 2.3 仅用自由体积的临界左连续性

这一步可以不追加临界 Gibbs 态唯一性作为证明依赖。固定 `z`，对于包含 `0,z` 的有限自由盒 `Λ`，记两点相关为 `G_{β,Λ}^f(z)`。

GKS 对增加边的单调性给随自由体积增加的相关单调性：先把新增自旋作为孤立自旋加入，再逐条增加连接边。因此

\[
 G_\beta^f(z)=\sup_\Lambda G_{\beta,\Lambda}^f(z).
\]

有限配分函数关于 `β` 连续，且两点相关关于 `β` 单调。因此

\[
 \begin{aligned}
 G_{\beta_c}^f(z)
 &=\sup_\Lambda G_{\beta_c,\Lambda}^f(z)\\
 &=\sup_\Lambda\sup_{\beta<\beta_c}G_{\beta,\Lambda}^f(z)\\
 &=\sup_{\beta<\beta_c}\sup_\Lambda G_{\beta,\Lambda}^f(z)\\
 &=\lim_{\beta\uparrow\beta_c}G_\beta^f(z).
 \end{aligned}
 \tag{R6}
\]

这是两个上确界的交换，不是任意极限交换。在每个固定 `r`，`χ_r` 只有有限项，所以 (R5) 直接传到题面临界自由态。次临界正谱使用的无限态就是该自由态；没有把周期边界的某个临界极限未经证明地替换成题面的态。

## 3. 插值的 Lipschitz 常数与位移测度规范

令 `A_L=L⁶/Γ_L²`。箱平铺界 `Γ_L²≥2^{-6}L³χ_L` 给

\[
 A_LG(z)\le C\frac{L^3\chi_r}{r^3\chi_L},
 \qquad
 LA_L|G(z+e_i)-G(z)|
 \le C\frac{L^4\chi_r}{r^4\chi_L}.
 \tag{R7}
\]

当 `r/L` 留在固定紧区间 `[ε,M]` 时，`r≤L` 部分用 `χ_r≤χ_L`；`r≥L` 部分用滑动尺度界 `χ_r/χ_L≤C(r/L)²`。所以两式都统一有界。多线性插值每个偏导是相应格点边差除以 `1/L` 后的凸组合，故不丢额外幂次。边界单元用稍大的环带处理。

如果两点的线段会穿过环带的洞，可对距离小于 `ε/4` 的点用扩大环带中的导数界，对其余点用统一 supremum 界；这仍给整个紧环带上的共同 Lipschitz 常数。因此 Arzelà–Ascoli 的适用不是只在各条格点边上成立。

主稿的位移测度因子正确：

\[
 \mu_L=\frac{L^3}{\Gamma_L^2}\sum_zG(z)\delta_{z/L}.
\]

以 `z=x−y` 换元后，

\[
 \Gamma_L^{-2}\sum_{x,y}f(x/L)g(y/L)G(x-y)
 =\int\left[L^{-3}\sum_y f(y/L+z)g(y/L)\right]d\mu_L(z).
 \tag{R8}
\]

`μ_L` 的 `L³` 与内层 Riemann 和的 `L^{-3}` 恰好抵消。离零处每格质量等于 `L^{-3}K_L(z/L)`，所以插值局部一致极限确实对应密度 `k(z)dz`，而不是再乘一个体积因子。

对物理半径 `R`，

\[
 \mu_L(B_R)\le C\chi_{\lfloor RL\rfloor}/\chi_L
 \le C\max(1,R^2).
 \tag{R9}
\]

半径小于一个 mesh 时，左侧只含原点质量，仍受同一个界控制。这给真正正 Radon 测度的局部紧性和统一的 tempered 增长控制。

## 4. 同一场子序列与接触原子

离零局部一致插值极限识别 `μ` 在 `R³\{0}` 上的密度。局部有限性和非负性继而说明

\[
 \mu=c_{\rm ct}\delta_0+k(z)dz,
 \quad c_{\rm ct}\ge0,
 \quad k\in L^1_{\rm loc}(\mathbb R^3),
 \quad k\in C^{0,1}_{\rm loc}(\mathbb R^3\setminus\{0\}).
 \tag{R10}
\]

特别地，主稿没有用 borderline 的 `|z|^{-3}` 上界来证明原点附近可积性。可积性来自正测度的局部质量上界，这一步必要且正确。正测度也不允许 delta 的导数作为残留。

固定某个已经选定的场律子序列。对紧支撑平滑 `f,g`，(R8) 的内层和一致逼近
`H_{f,g}(z)=∫f(y+z)g(y)dy`；相关位移在固定紧集内。质量控制和二阶矩收敛给

\[
 C(f,g)=\int H_{f,g}\,d\mu.
 \tag{R11}
\]

这个双线性形式唯一决定 `μ`：若两个候选之差 `T` 消去所有 `H_{f,g}`，让 `g` 是趋向原点 delta 的平滑紧支撑近似，则 `H_{f,g}→f` 于 `C_c^∞` 的一个固定支持空间，故 `T(f)=0`。这只在连续极限中的分布空间内取近似，不要求与格点极限交换。

因此，每一个进一步测度子序列有相同 `μ`。紧性排除不收敛的剩余子序列；局部一致的候选 `k` 又由其连续密度唯一确定，故整条既定场子序列上的 `μ_L` 与插值都收敛。没有对不同场律子序列作协方差相同的断言。

尖箱重叠的规范也已独立核算：

\[
 \theta(z)=\prod_{i=1}^3(1-|z_i|)_+,
 \qquad
 \frac{L^3}{\Gamma_L^2}\sum_zG(z)\theta(z/L)=1.
\]

因为 `L³θ(z/L)=∏_i(L−|z_i|)_+`。连续紧支撑的 `θ` 可直接用于 vague 极限，所以

\[
 c_{\rm ct}+\int\theta(z)k(z)dz=1.
 \tag{R12}
\]

原点单个格点的质量即使趋零，也不能排除越来越多的 `o(L)` 位移集中成接触原子。主稿正确保留了这种可能。

## 5. 四阶接触预算的极限次序

先取固定非零非负 `f∈C_c^∞`，令 `w_x=f(x/L)`。所用 current 上界是

\[
 0\le Q(x_1,x_2,x_3,x_4):=-U_4
 \le2G_{12}G_{34}.
 \tag{R13}
\]

它包括有重复的标记位置；本单元此前的标记约定已复核。有限源和的四阶 cumulant 展开也必须包括这些重复项，主稿没有删去它们。

对于所有六个点对距离都大于 `εL` 的项，先用 (R13)，再只保留 12、34 两个距离限制。其加权和准确被

\[
 2\left[
  \Gamma_L^{-2}\sum_{x,y}w_xw_yG(x-y)
       \mathbf1_{\{\|x-y\|_\infty>\varepsilon L\}}
 \right]^2
 \tag{R14}
\]

控制。这是放大求和集合后的上界，不是虚设两个随机流的独立性。

余下的 near-contact 项由已复核的端点原子界控制：其在 `−κ₄/(2V_L²)` 中的贡献至多 `C_f(ε+L^{-1})³`。这里 `V_L=Var Ψ_L(f)` 一致有界，故实际四阶 cumulant 的 near-contact 贡献同样为 `O_f((ε+L^{-1})³)`。这控制的是整个真实求和贡献，不能只替换成一个小的四阶下界。

接下来的正确顺序为：

1. 固定 `ε>0`，沿已经选择的场子序列令 `L→∞`。
2. 截断集合的边界 `||z||∞=ε` 离开原点，而 `μ` 在此有 Lebesgue 密度，所以边界的极限质量为零。由 (R8) 的统一 Riemann 误差和 vague 收敛，(R14) 的方括号收敛到 `∫_{||z||∞>ε}H_{f,f}(z)k(z)dz`。
3. 混合矩收敛处理左侧 cumulant，然后才令 `ε↓0`。`H_{f,f}k≥0`，单调收敛给 `V_reg(f)`，而 near-contact 误差趋零。

因此常数准确为

\[
 0\le-\kappa_4(\Psi(f))\le2V_{\rm reg}(f)^2.
 \tag{R15}
\]

非负 Schwartz 情形由单调平滑空间截断完成。截断收敛于 Schwartz 空间，共同矩界给场评价的 `L⁴` 收敛，故 cumulant 也收敛；正的非接触积分用单调收敛即可。方差非退化来自此前对所有固定非零非负探针的证明。因此除以 `2V(f)²` 得到主稿的归一化形式，符号、平方及因子二全部正确。

`V_reg(f)≥0` 在这里只用于非负探针。这个结论既没有证明 `k` 对任意有符号测试构成正定协方差，也没有把 (R10) 升级为随机场的独立分量分解。

## 6. 纯接触协方差首先给独立不交区域

现在假设 `k=0`，记 `c=c_ct`，所以

\[
 C(f,g)=c\langle f,g\rangle_{L^2}.
\]

主稿没有仅凭“零协方差”就宣布独立；它实际使用了更强的有限 FKG 比较。这个比较可以完整重建如下。对于有限 Ising 自旋函数 `F`，令 `a_i(F)` 为翻转第 `i` 个自旋的最大变化的一半，并写 `H_F=Σ_i a_i(F)σ_i`。则 `H_F±F` 均递增。把两组同号和异号的 FKG 不等式分别相加，交叉项消去，得到

\[
 |\operatorname{Cov}(F,K)|
 \le\sum_{i,j}a_i(F)a_j(K)\operatorname{Cov}(\sigma_i,\sigma_j).
 \tag{R16}
\]

对复数 characters 分成实虚部，至多多一个常数四。`e^{iΨ_L(f)}` 的每个实虚部有 `a_x≤Γ_L^{-1}|f(x/L)|`。

给定两个具有正距离的紧支撑区域，在各自的小邻域内选非负平滑包络，控制每组任意固定实线性组合的绝对系数。两个包络的极限交叉协方差为 `c∫fg=0`。将 (R16) 先用于格点，再沿场子序列取极限，characteristic function 遂准确分解。

对有限多个区域可逐组归纳：比较第 `m` 组与前 `m−1` 组之和，用前组包络之和作一侧 majorant。交叉协方差仍为零。因此得到联合独立性，而不只是两两独立性。

这里需要的极限次序仍是先固定有限个平滑探针，再取格点极限。没有在格点上同时增加独立小块数。

## 7. 指标延拓与 Lyapunov 中心极限定理

纯接触协方差给等距关系

\[
 \|\Psi(f)-\Psi(g)\|_2^2=c\|f-g\|_{L^2}^2.
\]

所以评价从实 Schwartz 空间唯一线性延拓到 `L²(R³)`。对有限组不交有界箱，把各指标用非负平滑内部函数在 `L²` 中逼近。对每个固定逼近级别，紧支持之间有正距离，所以 §6 给独立性；评价向量在 `L²` 中收敛，characteristic functions 说明指标评价仍联合独立。相邻箱的共同边界是 Lebesgue 零集，无需在该边界定义一个额外场值。

Lebowitz 对非负平滑探针给 `EΨ(f)^4≤3c²||f||₂⁴`。指标逼近有 `L²` 收敛，可抽几乎处处收敛子序列；Fatou 得

\[
 \mathbb E\Psi(1_A)^2=c|A|,
 \qquad
 \mathbb E\Psi(1_A)^4\le3c^2|A|^2.
 \tag{R17}
\]

只需要这个第四矩上界，不必预先证明指标逼近的 `L⁴` 收敛。

对固定实紧支撑平滑 `f`，取边长 `1/N` 的有限步函数逼近

\[
 f_N=\sum_j b_{N,j}1_{A_{N,j}},
 \qquad |b_{N,j}|\le\|f\|_\infty,
 \qquad \#\{j\}=O(N^3).
\]

一行中的随机变量 `Y_{N,j}=b_{N,j}Ψ(1_{A_{N,j}})` 相互独立且中心化。总方差趋于 `c||f||₂²`。由 (R17)，

\[
 \sum_j\mathbb E|Y_{N,j}|^4
 \le3c^2N^{-6}\sum_j|b_{N,j}|^4
 =O(N^{-3})\longrightarrow0.
 \tag{R18}
\]

当极限方差正时，除以总方差的平方即得到四阶 Lyapunov 条件；零方差时结论平凡。不同 `N` 行之间不必独立，中心极限定理只要求每行内部独立。

另一方面 `Σ_jY_{N,j}=Ψ(f_N)→Ψ(f)` 于 `L²`，所以中心极限定理的 Gaussian 极限就是 `Ψ(f)` 本身。任意 Schwartz 探针由 `L²` 逼近延拓；任意有限实线性组合仍为一个探针，因此全部有限维评价联合 Gaussian。最后 (R12) 在 `k=0` 时给 `c=1`。

这证明了主稿 Proposition 5。所有步骤的顺序是：格点子序列极限 → 固定有限组区域的独立性 → 指标逼近 → continuum 小块 CLT。没有把 covariance decomposition 当独立分解，也没有用 Gaussian 零协方差判据去循环证明 Gaussianity。

## 8. 与尺度轨道的直接相容性检查

这一节是审查时得到的补充推论；它不是前面主证明成立所需的假设。使用已复核的 [scale-orbit.md](scale-orbit.md) 的记号 `R_tP=Law[r_P(t)^{-1}D_tX]`。其尖箱 `L²` 延拓与本稿的正位移测度相容，给

\[
 r_P(t)^2=t^3\left[c_P+
           \int\theta(z/t)k_P(z)\,dz\right].
 \tag{R19}
\]

因为 `H_{q_t,q_t}(z)=∏_i(t−|z_i|)_+=t³θ(z/t)`。

对 Schwartz 测试，有 `H_{f(·/t),g(·/t)}(z)=t³H_{f,g}(z/t)`。唯一位移测度的识别因此给

\[
 \mu_{R_tP}
 =\frac{t^3}{r_P(t)^2}(z\mapsto z/t)_*\mu_P,
\]

即

\[
 \boxed{
 c_{R_tP}=\frac{t^3}{r_P(t)^2}c_P,
 \qquad
 k_{R_tP}(x)=\frac{t^6}{r_P(t)^2}k_P(tx).
 }
 \tag{R20}
\]

这同时核对了两篇稿件的伸缩方向与体积幂。

若一个协方差不动点具有 `r_P(t)=t^h` 且 `h>3/2`，(R20) 强迫 `c_P=0`。因此，当全协方差唯一性另证后，轨道稿得到的 `h≥2` 会条件性地排除接触；当前不能省略唯一性前提。

还可精确描述正接触场的反向尺度极限。若 `c_P>0`，则由局部可积性，(R19) 给

\[
 r_P(t)^2/t^3\longrightarrow c_P\qquad(t\downarrow0).
\]

于是 `c_{R_tP}→1`，且对每个固定 `R<∞`，正则部分在 `B_R` 的质量至多

\[
 \frac{t^3}{r_P(t)^2}\int_{\|z\|_\infty\le Rt}k_P(z)\,dz
 \longrightarrow0.
\]

所以这些 covariance measures vague 收敛到 `δ₀`。尺度轨道留在同一紧场极限集合中；其任意场子序列极限都有纯接触协方差，按 Proposition 5 必为单位 Gaussian 白噪声。因此 `R_tP` 在 `t↓0` 时全序列趋向该白噪声律。该极限集合继承同一个 Schwartz 指数矩界，故所有固定实 Schwartz 混合矩也随同收敛。

这没有排除原始尺度极限中的正接触，也没有把一个有限尺度的非 Gaussian 场拆成两个独立分量。接触质量作为极限律的函数一般不连续，不能把 (R20) 沿任意律极限直接逐原子取极限；以上反向尺度结论另用了 `k_P` 的局部可积性和完整测度收敛。

## 9. 最终范围

审查通过的是每个已有方差规范场极限的二点结构与非 Gaussian 振幅上限。当前推导没有证明 `c_ct=0` 对全部极限无条件成立，没有证明离对角 `C^∞`，也没有证明更高点核平滑性或四阶严格下界。

纯接触 covariance 在**本 Ising 极限类**中只能对应 Gaussian 白噪声，是有限 FKG、Lebowitz 与 continuum 独立小块共同作用的结论；对任意随机 tempered distribution，单独的接触协方差并不够。原稿保留了这一模型界线。

所有核查均为解析和代数推导。本次没有用有限数值试验替代谱、测度或 CLT 的无限量词。
