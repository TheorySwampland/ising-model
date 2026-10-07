# 固定幂全族紧性迫使 Δ ≤ 3/4

状态：本 unit 的严格推论；依赖已发表/已接受原论文中的临界 bubble 发散及 MMS 单调性。2026-10-07。证明由 root 提出组合路线，本稿逐步独立复核。没有假设点态幂律、指数 η 存在、非高斯性、应力张量或共形 Ward 恒等式。

## 1. 对原题的实际结论

**第五批接续。** [power-tightness.md](power-tightness.md) 已补足反向推论：固定幂全族紧性、一个正探针紧性、相应块方差上界和全尺度二点幂上界等价。[two-point-upgrade.md](two-point-upgrade.md) 再用实际最近邻差分结构，将分离涂抹二点极限升级为离原点局部一致极限。本稿的必要指数界仍不需要假设精确点态幂律，也不因这些条件接口而成为指数存在性证明。

令 μ 为题面指定的 Z³ 最近邻、单位铁磁耦合、零场、临界自由边界无限体积态。记

\[
G(x)=\mathbb E_\mu[\sigma_0\sigma_x],\qquad
\Lambda_R=[-R,R]^3\cap\mathbb Z^3,
\]

\[
\chi_R=\sum_{x\in\Lambda_R}G(x),\qquad
\Gamma_R^2=\mathbb E_\mu\left(\sum_{x\in\Lambda_R}\sigma_x\right)^2.
\tag{1}
\]

**定理。** 固定 c>0、Δ∈(1/2,1)。若

\[
\Phi_a(f)=c a^{3-\Delta}\sum_x\sigma_x f(ax)
\tag{2}
\]

在 a↓0 的全族中具有紧的一维分布，至少对一个满足 f∈C_c^∞(R³)、f≥0、f≥1 于 [-1,1]³ 的固定 f 成立，则

\[
\boxed{\Delta\leq\frac34.}
\tag{3}
\]

因此原题所要求的 S′ 全族弱收敛若成立，其指数必须落在

\[
\boxed{\Delta_\sigma\in(1/2,3/4].}
\tag{4}
\]

这已经排除了题面原来允许的整个区间 (3/4,1)。定理仅是必要条件；没有证明区间内存在任何固定幂标度极限。极限是否零、是否 Gaussian，在本证明中均不需要预先决定。

## 2. 三个确切输入及其适用范围

**I. 正权磁化的四阶矩界。** 对任何有限支撑 w_x≥0，X=Σ_x w_x σ_x 满足

\[
\mathbb EX=0,\qquad
\mathbb EX^4\leq3(\mathbb EX^2)^2.
\tag{5}
\]

这是零场铁磁 Ising 的 Lebowitz 四点不等式逐项求和。对四个不同点，亦可直接由 random-current switching 得到 U₄≤0；[P] Proposition 4.8、式 (4.17) 给出带明确符号的精确概率表示。重合标签不产生例外：例如

\[
U_4(x,x,y,z)=-2G(x-y)G(x-z)\leq0,
\]

而其余重复模式由 σ_x²=1 立即得到同样符号。将这些逐项乘非负权求和即为 (5)。这里没有使用任意符号权下的四阶矩比较，也没有使用任何有疑点的高阶 Gaussian 余项公式。

**II. MMS 二点单调性。** 对此各向同性最近邻临界态，轴向序列 k↦G(k e₁) 非增，且

\[
G(|x|_1e_1)\leq G(x)\leq G(|x|_\infty e_1).
\tag{6}
\]

[DCP] 式 (1.5) 后脚注 1 明确给出这两个性质，并规定 |x| 为 ℓ∞ 范数；[P] Corollary 3.3 的 (MMS1)–(MMS2) 给出相同结论。适用的是完整 Z³ 模型及其无限体积态，不是任意删边图或带任意边界场的盒。

**III. 临界 bubble 发散。** [DCP] Theorem 1.8 对 d=3、4 的上述最近邻 Ising 模型证明

\[
B(\beta_c):=\sum_{x\in\mathbb Z^3}G(x)^2=\infty.
\tag{7}
\]

该定理不要求 η 存在。文中的有限体积定义只含盒内最近邻边，随后取自由边界无限体积极限，正好覆盖题面的 μ。其 φ⁴/Griffiths–Simon 扩展不是这里所需的假设。

此外只用平移不变性、零场自旋翻转对称性和 G≥0。这些性质由自由盒极限及铁磁相关不等式继承。

## 3. 紧性到方差有界：不偷用矩收敛

下面给出需要的初等概率引理。若一族中心随机变量 X_t 满足

\[
\mathbb EX_t^4\leq3V_t^2,\qquad V_t=\mathbb EX_t^2,
\tag{8}
\]

则该族分布紧，必有 sup_t V_t<∞。

证明：当 V_t>0 时，将 Paley–Zygmund 用于 X_t²，可得

\[
\mathbb P\!\left(|X_t|>\sqrt{V_t/2}\right)
\geq\frac{(V_t/2)^2}{\mathbb EX_t^4}
\geq\frac1{12}.
\tag{9}
\]

若方差无界，则对任何固定 M，都有某 t 使 V_t>2M²，从而 P(|X_t|>M)≥1/12，与紧性矛盾。V_t=0 的成员无需处理。

应用于 X_a=Φ_a(f) 时，f≥0、c>0 确保格点权非负，故 (5) 的常数 3 对所有 a 一致。于是存在 a₀>0、V_*<∞，使

\[
\sup_{0<a\leq a_0}\mathbb E\Phi_a(f)^2\leq V_*.
\tag{10}
\]

S′ 中全族弱收敛蕴含该固定 Schwartz 测试函数的边缘分布紧性，因此完全足以触发 (10)。这个步骤仅用紧性，没有先取 law→moments，也没有要求原题的矩收敛条款。

## 4. 方差到局部 susceptibility

取整数 R≥a₀⁻¹，并令 a=1/R。由 f(x/R)≥1（x∈Λ_R）及 G≥0，

\[
\begin{aligned}
V_*
&\geq c^2R^{2\Delta-6}
 \sum_{x,y} f(x/R)f(y/R)G(x-y)\\
&\geq c^2R^{2\Delta-6}\Gamma_R^2.
\end{aligned}
\tag{11}
\]

故调整常数覆盖有限个小 R 后，

\[
\Gamma_R^2\leq C_1 R^{6-2\Delta},\qquad R\geq1.
\tag{12}
\]

平移不变性给出精确重叠计数公式

\[
\Gamma_R^2=\sum_{u\in\Lambda_{2R}}
  \left[\prod_{j=1}^3(2R+1-|u_j|)\right]G(u).
\tag{13}
\]

对 u∈Λ_R，方括号至少为 (R+1)³。因此

\[
\Gamma_R^2\geq(R+1)^3\chi_R,
\qquad
\boxed{\chi_R\leq C_2 R^{3-2\Delta}.}
\tag{14}
\]

没有在 (14) 中将盒内自由态相关函数与无限体积相关函数混用；Γ_R、χ_R 都在同一个 μ 下定义。

## 5. MMS 将平均上界变成点态上界

固定 x≠0，令 r=|x|∞，k=⌊r/3⌋。对每个 v∈Λ_k，有 |v|₁≤3k≤r。由 (6) 及轴向单调性，

\[
G(v)\geq G(|v|_1 e_1)\geq G(r e_1)\geq G(x).
\tag{15}
\]

于是当 r≥3 时，

\[
\chi_r\geq\sum_{v\in\Lambda_k}G(v)
\geq(2\lfloor r/3\rfloor+1)^3G(x)
\geq c_0r^3G(x).
\tag{16}
\]

结合 (14)，并用 G≤1 处理小距离，得到全尺度点态上界

\[
\boxed{G(x)\leq C_3(1+|x|_\infty)^{-2\Delta}.}
\tag{17}
\]

注意 (17) 是由全族紧性推得的必要上界，不是假定了题面尚未证明的点态标度律，也没有断言相应下界或极限振幅。

## 6. bubble 矛盾与端点

在第 j 个二进壳层 2^j≤|x|∞<2^{j+1} 内，格点数≤C 2^{3j}。由 (17)，

\[
\sum_{2^j\leq|x|_\infty<2^{j+1}}G(x)^2
\leq C_4\,2^{(3-4\Delta)j}.
\tag{18}
\]

若 Δ>3/4，右侧可对 j≥0 求和，故 B(β_c)<∞，与 (7) 矛盾。定理证毕。

当 Δ=3/4 时，(18) 仅给出 B_R≤C log(2+R)，与发散相容。[DCP] Remark 1.9 的定量下界 B_{16R}²≥c log R 也不排除此端点。因此本方法不能将 ≤3/4 擅自加强成 <3/4。

## 7. 量词边界与可复核检查

1. **固定 c、固定幂、全尺度。** c 不能随 a 任意变化。通过逐尺度方差归一化构造子序列场，不触发本定理。
2. **不是任意稀疏子序列障碍。** 如果只知道 a_j↓0 上的紧性，(12) 初始只控制 R_j=a_j⁻¹；当相邻尺度比无上界时，无法推出全距离 (17)，所以不能据此排除那样的稀疏子序列。
3. **有界尺度比的子序列仍受限制。** 在本稿 Δ∈(1/2,1) 范围内，若 R_j↑∞ 且 sup_j R_{j+1}/R_j<∞，则 Γ_R² 的非减性把 Γ_{R_j}²≤CR_j^{6−2Δ} 插值到所有 R，后续证明成立。非整数 R_j 可先用 ⌊R_j⌋，其与 R_j 在大尺度可比，且 f(x/R_j)≥1 仍覆盖 Λ_⌊R_j⌋。取 a_j=2^{-j} 已足够。此处是可选加强，原题本身要求全族。
4. **无需定义 η。** [DCP] Theorem 1.5 的 η≤1/2 要求其点态衰减指数存在。本稿依赖的是无条件 Theorem 1.8；从紧性到 (17) 的论证负责填上逻辑桥梁。
5. **不能外推到各向异性或任意子图。** 这里的轴向 MMS 比较与 [DCP] 的具体模型假设均逐项匹配固定各向同性最近邻模型。别的耦合若要使用，应另验相应二点单调性和 bubble 定理。
6. **不存在 signed 权偷换。** 全部概率矩估计只施于一个正测试函数；这与张量 Eg 通道的 signed 二次源上界是不同命题。

本证明的每一步为精确不等式；没有需要数值拟合或有限格点测试才能决定的常数/符号。

## 8. 已核验一手来源

**[DCP]** Hugo Duminil-Copin, Romain Panis, *New lower bounds for the (near) critical Ising and φ⁴ models’ two-point functions*, arXiv:2404.05700v2，2025-01-10（首版 2024-04-08，v2 为 CMP 接受版本）。

- 版本：[arXiv v2](https://arxiv.org/abs/2404.05700v2)。
- 全文：[arXiv HTML v2](https://arxiv.org/html/2404.05700v2)、[PDF v2](https://arxiv.org/pdf/2404.05700v2)。
- 已逐式核验：模型 (1.1)–(1.3)、范数 (1.5) 后说明、脚注 1 的 MMS、Theorem 1.8 的证明、Remark 1.9。**版本载体的编号差异**：HTML 中证明的末式是 (1.41)，Remark 1.9 的定量式是 (1.42)；成功读取的 PDF v2 对应末式标为 (1.40)、Remark 标为 (1.41)。内容一致，宜同时用定理/Remark 名称与具体公式定位，不能混用载体编号。
- 本稿使用最近邻 Ising 特例的 bubble 发散；η 的存在和论文的高维结论未作为前提。

**[P]** Romain Panis, *Triviality of the scaling limits of critical Ising and φ⁴ models with effective dimension at least four*, arXiv:2309.05797v2，2025-04-30。

- 全文：[arXiv HTML v2](https://arxiv.org/html/2309.05797v2)。
- 已核验 Corollary 3.3 (MMS1)–(MMS2)、Proposition 4.8 / (4.17)。后者是任意有限零场铁磁 Ising 图的精确四点 current 恒等式，经自由无限体积极限适用本题；不是将本文的 d_eff≥4 Gaussian 定理移用于三维最近邻模型。

**来源失败记录。** 为补 Lebowitz 原始纸本曾尝试 Rutgers 扫描链接 jll.pub_101.pdf（返回 404）及 Grenoble 同论文扫描（检索工具超时）。本证明不依赖未读取扫描：四点符号已由成功读取的 [P] 精确 switching 表示及重复标签代数独立核验。
