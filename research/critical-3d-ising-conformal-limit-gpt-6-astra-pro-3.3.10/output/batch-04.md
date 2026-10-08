# 第四批：同一应力的接触预算、非线性响应桥与低能判别

日期：2026-10-09（Asia/Shanghai；UTC 2026-10-08）。Unit：Ising 3.3.10。研究负责人：Lacia。

## 1. 本批推进的位置

第三批给出了实际环流的明确裸张量 Q⁰，并关闭离散应变到连续应变的 O(√a) 误差。本批进一步处理这个张量及真实耦合响应里的**条件接触**：这些接触在原临界自由态、正确的 raw 应力归一化下，与固定平滑自旋场的混合插入已有可消失的上界。仍可能承担非零 Ward 作用的保留预测源被完整留下。

非线性 RN 余项也有了两种可继续估计的具体形式。一种在真实四点保守轨道上抽除全部高阶源碰撞，准确留下外壳预测与一阶源系数；另一种把它接到精确辅助场中的完整 log cosh 势响应，并支付转换产生的 Gaussian 接触。两者都没有把未知的主项默认为零。

与此同时，两个严格局部障碍排除了无需宏观估计的有限原型；剪切谱分支把第三法向缺口写成同一实际尾谱的必要充分条件，并确认局部热浴接触无法改变相关低能阶数。

**完整题面尚未解决。** 固定纯幂归一化的全实网格非零非高斯场、全部矩和 OS 条件、实际完整应力及 SCT 协变仍未贯通。以下“无条件”只指所列原临界自由态估计不需要额外的目标场矩前提。

令

$$
\Phi_a(f)=b_a\sum_x\sigma_xf(ax),\qquad
b_a=c\,a^{3-\Delta},\quad \tfrac12<\Delta<1,
$$

并设

$$
\epsilon_a=
|b_a|a^{-3/2}\sqrt{\log(2/a)}+b_a^2a^{-3}
=O\!\left(a^{3/2-\Delta}\sqrt{\log(2/a)}+a^{3-2\Delta}\right).
\tag{B4.1}
$$

每一项均趋零。给定这个形式归一化，不意味着已经证明原场的统一矩；使用 (M) 的结论仍明确保留它。

| 本批对象 | 已关闭的预算或新判别 | 保留的主问题 |
|---|---|---|
| 同一个 Q⁰ 的条件创新 | 全部无迹分量、真实采样位置、raw 混合误差 O(ε_a)；特征源版无 M | 预测张量的实际 Ward 响应与非零幅度 |
| 原 NN 无迹耦合源 | 创新项 O(ε_a)；真实线性响应归结为保留预测源 | 改变保留边缘的完整耦合路径 |
| 完整非线性环流 | 高于一阶的保守源接触 O(b_a²a⁻³)；一阶系数显式可算 | 两个主项的宏观有符号抵消 |
| Gaussian 辅助应力 | 实际环流的慢源因子 a²；二、四外腿连通转换无 M | 完整非线性势响应，而非表示变换 |
| 实际剪切低能谱 | 规范零横动量测度、逆矩/低能质量的等价、正确横向预算 | 原模型的逆三次矩、四次轴质量与六次联合质量 |

完整证明与独审按结果一一对应列在文末；前面三批主稿保留。

## 2. 同一个 Q⁰ 的条件接触现在可在场探针下删除

令 O 为奇 checkerboard 子格，E 为偶子格，始终使用原题的 μ=μ^f_(βc)。给定全部 O 自旋，E 上自旋独立，条件均值为

$$
m_x=\tanh\!\left(\beta_c\sum_{y\sim x}\sigma_y\right),
\qquad x\in E.
$$

把第三批的张量按完整对称方式涂抹为 T⁰_a(k)，其中对角分量仍在顶点、非对角分量仍在真实 plaquette 中心，非对角计两次。k 是固定光滑紧支对称源，逐点 tr k=0。定义

$$
\overline T_a^0(k)=E[T_a^0(k)\mid O],
\qquad I_a^T(k)=T_a^0(k)-\overline T_a^0(k).
\tag{B4.2}
$$

这是一个完全明确的局部预测张量：在 Q⁰ 的同一自旋公式里代入

$$
\tau_x=
\begin{cases}
m_x,&x\in E,\\
\sigma_x,&x\in O,
\end{cases}
\tag{B4.3}
$$

即可得到它。原因是 Q⁰ 的每个双自旋项两端属于同一子格；两端都在 E 时是两个不同的条件独立自旋。该代入不是因子化原 Gibbs 态，也没有改变原场法则。

对任意固定、允许重叠的 Schwartz 场乘积 F_a，在实际需要的原场矩前提 (M) 下，

$$
\boxed{\quad
|\langle I_a^T(k)F_a\rangle|\le C_{k,\mathbf f,n,M}\epsilon_a.
\quad}
\tag{B4.4}
$$

对任意 |H_a(O)|≤1 的保留记录乘子，则有完全无 M 的版本

$$
\boxed{\quad
|\langle I_a^T(k)H_a(O)e^{i\Phi_a(f)}\rangle|
\le C_{k,f}\epsilon_a.
\quad}
\tag{B4.5}
$$

H_a 可以随 a 变化。任意固定有限联合特征源由实线性组合 f 覆盖。

### 2.1 真正产生小量的机制

一般有限支撑、全局自旋奇的局域源 g，若在所用的两个正交原生空间反射下都为奇（坐标法向 e_i、e_j，或对角法向 e_i−e_j、e_i+e_j），则有

$$
\operatorname{Var}\sum_x c_x g_x
\le C_g\log(2+R)\sum_x|c_x|^2
\tag{B4.6}
$$

对所有支撑在尺度 R 箱内的有符号系数成立。这里源可以比七点星更宽。反射正性先保证超过一个固定安全距离后的完整切向协方差矩阵为负；有限个短距离矩阵由普通协方差正性控制。Fejér 权重和两次普通方差切片把问题降到一条线。由于 g 为自旋奇，Ising 配对上界在两个远离的奇自旋团之间至少有一条跨团腿，最后只有 C/(1+|n|)，故留下对数。没有把两种 OS 范数相乘，也没有将它误写为可和的平方核。

对偶—偶自旋项，写 η_x=σ_x−m_x，则

$$
\sigma_u\sigma_v-m_um_v
=m_v\eta_u+m_u\eta_v+\eta_u\eta_v.
\tag{B4.7}
$$

第一部分与一个自旋场碰撞后出现的局域奇源，恰带所需的两种反射奇性。非对角分量是四个面对角 m 值的交错和；对角部分利用 tr k=0 化成两个轴向差。更宽支持只增加固定安全距离。实际采样位置与碰撞顶点之间的 O(a) 系数差，由一般奇局域源的 R² 方差预算支付。

η_uη_v 则必须至少碰撞两条外部场腿。双 Bernoulli 条件分部积分给每项 O(b_a²)，raw 体积和为 O(b_a²a⁻³)。B4.6 支付第一部分，得到 B4.4–B4.5。

条件期望还保持已经证明的普通无迹方差界；因此对预测张量，离散到连续应变的 O(√a) 也仍成立。这个投影没有给 OS 范数新的收益；它关闭的是包括重叠外源在内的实际混合接触预算。

完整证明：[tensor-conditional-response.md](../work/tensor-conditional-response.md)。独审：[review-tensor-conditional-response.md](../work/review-tensor-conditional-response.md)。

## 3. 原 NN metric 响应与有限条件形变

对固定光滑紧支 q_i 真正按边中点采样的无迹 NN 源

$$
B_a=\sum_{\{x,x+e_i\}}q_i(a(x+e_i/2))\sigma_x\sigma_{x+e_i},
\qquad \sum_iq_i(z)=0,
$$

记 M_a=E[B_a|O]、I_a=B_a−M_a。本批先在这个原图耦合问题中证明

$$
|\langle I_aF_a\rangle|\le C\epsilon_a,\qquad
\left.\frac{d}{ds}\langle F_a\rangle_{e^{sB_a}\mu}\right|_{s=0}
=\operatorname{Cov}_\mu(M_a,F_a)+O(\epsilon_a).
\tag{B4.8}
$$

多项式保留 (M)，带任意有界 O 记录乘子的联合特征版本不需 (M)。这个定理与 B4.4 的模型相同，但耦合源不同：B4.8 是原 NN 边，B4.4 才是第三批那个包含距离二项的完整 Q⁰；本批另证了后者的双创新与位置因子。

还可以固定原 O 边缘，真正改变条件 E 自旋的作用。令 A_(a,x)=Σ_(y∼x) k_(a,{x,y})σ_y，ℓ(u)=log(2 cosh u)，并设

$$
U_{a,s}(O)=\sum_{x\in E}
[\ell(\beta_c H_x+sA_{a,x})-\ell(\beta_c H_x)],
\qquad
d\widehat\mu_{a,s}=e^{sB_a-U_{a,s}}\,d\mu.
\tag{B4.9}
$$

条件归一化精确为一；这是带明确多自旋反项的真实有限范围作用。完整 pair 路径却会把 O 边缘乘上 e^(U_(a,s))，两者不能混同。

在 B4.9 中，所有非标量条件均值可按 B4.6 的预算抽除，留下显式四维的立方标量奇自旋扇区。以 S_i=σ_(x+e_i)+σ_(x−e_i)、P_i=σ_(x+e_i)σ_(x−e_i) 表示，其基为

$$
\sum_iS_i,\quad
\sum_{i\ne j}P_iS_j,\quad
S_1S_2S_3,\quad
\sum_iS_i\prod_{j\ne i}P_j.
\tag{B4.10}
$$

这些都是实际保留自旋函数，尚未被匹配成同一个连续标量场。无迹性使标量平均的一阶参数导数准确为零，有限参数的二阶标量项仍保留。对预先固定的有界 s 区间、有界 O 乘子及特征源，常数一致地满足

$$
|\widehat\mu_{a,s}[H_ae^{i\Phi_a(f)}]
-\mu[H_ae^{i\Phi_a(f)}]|
\le C\{|s|\epsilon_a+s^2|b_a|a^{-5/2}\}.
\tag{B4.11}
$$

因此 s_a=o(a^((Δ−1/2)/2)) 是一个充分的收缩参数窗口。固定非零 s 不由此得到场不变性；沿改变 O 边缘的完整 pair 路径，也没有把这些原态临界界自动迁过去。

完整证明与独审：[metric-field-response.md](../work/metric-field-response.md)、[review-metric-field-response.md](../work/review-metric-field-response.md)。

## 4. 非线性环流的高阶碰撞已付，一阶项不能逐外壳删去

沿用真实四点环流 S=e^(Δ⁺)−e^(Δ⁻)、D=Δ⁺−Δ⁻。对任意统一的实幅度 Z，待检验的量是

$$
\mathcal M_a^Z(h)=\frac1{2a^2}\sum_p h_p(S_p-ZD_p)
=\mathcal A_a(h)+ZT_a^0(e^a[h]).
\tag{B4.12}
$$

给定 core 外部，再给定其 C₄ 旋转轨道，得到实际保总自旋的条件热浴。其轨道条件期望 Π 只有至多四项有限求和。设

$$
C_p=\Pi D_p,\qquad K_p^Z=S_p-Z(D_p-C_p),\qquad \Pi K_p^Z=0.
$$

令 m_k=Πσ_k，ℓ_k=m_(k−1)−m_(k+1)。第一接触系数精确为

$$
B_{p,k}^Z=\Pi(K_p^Z\sigma_k)
=(1-Z)\ell_k-\frac Z{\beta_c}\partial_{A_k}C_p,
\qquad \sum_kB_{p,k}^Z=0.
\tag{B4.13}
$$

A 的实延拓只用于这个有限配分函数的解析导数，最终均取可实现的离散外壳。把平滑源拆成轨道不变的常值部分与 O(|b_a|a) 的移动部分后，全部至少二阶的接触为 O(b_a²a⁻³)。准确留下的两项是 C_p 的外壳预测和 B_(p,k)^Z 乘四个真实采样差。多项式版保留 M；联合特征源版不需 M。没有未经预算把那些采样差替换为 Taylor 主项。

### 两个严格退出线

第一条针对微观幅度校准。取恰一个负 core 自旋的轨道，两个真实外场 A=(m,0,0,0)、m=2,4，均有 C_p=0。消去仿射源的一阶接触却分别要求

$$
Z=\rho_m=\frac{1-e^{-2\beta m}}{2\beta m},
\qquad
\rho_2-\rho_4=\frac{(1-e^{-4\beta})^2}{8\beta}>0.
\tag{B4.14}
$$

因此不能调一个 Z，使每个微观外壳只剩已支付的高阶碰撞。它不排除一个统一 Z_T 通过**宏观**有符号配对成立。

第二条针对任何有限支持、平移协变、逐配置的空间原像。全正背景只在 (0,0,0)、(0,1,0)、(1,0,1) 放三个负自旋，完整十行表给

$$
\sum_p S_p=-4\sinh^2(2\beta),\qquad \sum_pD_p=0
\quad(\beta>0).
\tag{B4.15}
$$

有限支持空间散度在这种有限缺陷上总和必为零，故任意 Z 的 S−ZD 均不可能是这类散度。若候选原像半径不超过 R≥2，任意系数及任意 Z 的局部残差 r 还有一致下界

$$
\|r\|_2\ge
\frac{4\sinh^2(2\beta)}{(2R+4)^3}
p_\beta^{(2R+3)^3/2},
\qquad p_\beta=(1+e^{12\beta})^{-1}.
\tag{B4.16}
$$

这个下界随 R 增大迅速衰减，也不控制宏观混合极限。它排除固定半径的纯空间原型，要求后续保留真正的 Gibbs 接触或受控扩大支持。

完整证明与独审：[nonlinear-loop-contact.md](../work/nonlinear-loop-contact.md)、[review-nonlinear-loop-contact.md](../work/review-nonlinear-loop-contact.md)。

## 5. 精确 Gaussian 辅助场接到同一个物理残差

同伴 unit 3.3.5 已建立原 Ising 的精确辅助表示及一般 Ward/metric 恒等式，本批完整读取并独立核查后直接复用，没有再把 Hubbard–Stratonovich 表示列为新发现。取 λ>6β_c，

$$
B=\lambda I+\beta_c N,\quad C=B^{-1},\quad
\phi=B\sigma+\zeta,\quad
\psi=C\phi=\sigma+\eta,
$$

其中 η 独立且为 Gaussian(0,C)。实际环流矩阵 M=A_h/(2a²) 给 H=[M,B]，并满足

$$
\tfrac12\sigma^{\mathsf T}H\sigma=T_a^0(e^a[h]).
\tag{B4.17}
$$

新的一步是严格的慢源因子

$$
HCf_a=a^2(g_a)_a,
\tag{B4.18}
$$

g_a 在所有固定 Schwartz 半范数中一致有界。它来自 B_a=αI+β_ca²Δ_a 和精确源矩阵的行和零；没有对随机辅助场作平滑性假设。

设

$$
\mathcal Q_a=\tfrac12(\psi^{\mathsf T}H\psi-\operatorname{tr}CH),
\quad Y_a(f)=b_a\psi(f_a),\quad q_a(f,f)=b_a^2f_a^{\mathsf T}Cf_a.
$$

Gaussian 条件积分使额外接触完全显式，并给无 M 的界

$$
\left|e^{q_a/2}\langle\mathcal Q_a e^{iY_a(f)}\rangle
-\langle T_a^0(e^a[h])e^{i\Phi_a(f)}\rangle\right|
\le C(|b_a|a^{-1/2}+b_a^2a^{-1}).
\tag{B4.19}
$$

纯外腿 Gaussian 配对在连通插入中准确抵消，因此二、四条外部自旋场腿的连通转换误差分别为

$$
O(a^{3-2\Delta}),\qquad O(a^{4-4\Delta}),
\tag{B4.20}
$$

均不需 M。全部固定阶则在 M 下为 O(a²+b_a²a⁻¹)。对普通乘积必须保留明确的 Gaussian 正常积，不能把未知的低阶 raw stress 响应乘上小协方差后直接删除。B4.19 的确定性去卷积因子也完整保留。

更直接地，取完整势响应

$$
\mathscr V_a(h)=\sum_x(M\phi)_x\tanh\phi_x.
$$

先按 φ 条件把 tanh φ_x 替换为 σ_x，再按 σ 做 Gaussian 积分，得到准确物理源作用。与有限环流的特征源碰撞比较后，

$$
\left|e^{q_a/2}\langle\mathscr V_a(h)e^{iY_a(f)}\rangle
-\langle\mathcal N_a(h)e^{i\Phi_a(f)}\rangle\right|
\le C b_a^2a^{-3}.
\tag{B4.21}
$$

这给同一个非线性未知量的第二种实际表示。统一幅度目标对应
V_a−(1−Z_T)Q_a；高斯接触已付，完整非线性势的混合小量仍未证明。把 log cosh 截成 φ⁴ 或省略格点链式法则余项不在本批结论内。

完整证明与独审：[gaussian-loop-bridge.md](../work/gaussian-loop-bridge.md)、[review-gaussian-loop-bridge.md](../work/review-gaussian-loop-bridge.md)。

## 6. 剪切谱明确还差什么

第三批已知的实际谱是
F(p,t)=κ(t)+O(|p|²)，p=(k₁,k₂)、t=k₃。本批用该误差的统一性，把第三法向的正 Hausdorff 尾合法推到 p=0，构造由全部 Fourier 矩唯一确定的规范测度 σ₀。没有把一个任意坏纤维或无限平面波当 OS 向量。

对这一**同一个实际测度**，本批证明

$$
|\kappa(t)-\kappa(0)|\le C(1-\cos t)
\ \Longleftrightarrow\
\int_{1/2}^1(1-\lambda)^{-3}\,d\sigma_0(\lambda)<\infty.
\tag{B4.22}
$$

进一步，存在有限 A 使

$$
|\kappa(t)-\kappa(0)-A(1-\cos t)|=O(|t|^3)
\ \Longleftrightarrow\
\sigma_0([1-\varepsilon,1])=O(\varepsilon^4).
\tag{B4.23}
$$

必要性与充分性均来自正 Poisson 混合核的精确减法。这两个临界估计的成立本身尚未证明。

即使 B4.23 兑现，带真实正法向间隙的探针比较也只能从已有横向误差得到

$$
\sigma_p([1-\varepsilon,1])
\le C\varepsilon^4+C\varepsilon |p|^2.
$$

在 |p|≤ε 的二维横动量盘积分，只是联合低能质量 O(ε⁵)。raw 光滑体源的平方 OS 范数预算仍为 O(R)；全部这类源的一致 O(1) 预算需要 O(ε⁶)。五次**上界**不是发散下界；它准确定位现有推导没有支付的横向一阶。

有限局部 heat-bath score subtraction 只改有限距离协方差。保留反射字符并延迟到安全偶尾起点 N′ 后，尾测度变为 λ^(N′−4)σ。它不能改变上述近一条件。对半径 L_R=o(R) 的增长局部反项，该因子在 λ≥1−R⁻¹ 上趋于一，同样不能改变宏观窗口的低能阶。

一个实际 NN Ising tube 的平面总剪切在每个法向距离都有严格正协方差，进一步排除了“单靠局部几何就精确只剩 contact”的普遍推理。tube 不是原无限三维临界态；没有用它否定该态的 κ 或共形性。

完整证明与独审：[shear-contact-spectrum.md](../work/shear-contact-spectrum.md)、[review-shear-contact-spectrum.md](../work/review-shear-contact-spectrum.md)。

## 7. 证据、复核与来源

所有主要新结论都有非作者完整复核。原 NN 接触与同 Q⁰ 延伸由 exchange 分支复核；非线性轨道与新增无 M 特征源版本由 weyl 分支复核；Gaussian 桥由 reflection 分支复核；第三法向谱由 root 独立重建并要求补严反射字符和谱质量必要性。

新有限检查只针对本批新增代数、支持和系数。轨道分支检查六个实际轨道的 3750 个条件 law、45000 个第一源系数及三缺陷全参数表；NN 接触检查反射不变空间的 13/4/9 维分解、重叠源碰撞和真实条件核；同 Q⁰ 延伸检查六个完整支持几何、486 个真实位置 pair 系数、1024 个条件投影、4096 个创新分解及 128 个双接触展开；Gaussian 分支检查每个自旋配置下的正常积、潜势转换及连通接触。最后者明确只是普遍 Gaussian 代数的有理校准，原 Ising 条件公式由解析证明承担。谱分支通过正转移、核减法和独立证明完成，不重复旧有限枚举。

[第四批综合范围审查](../msg/review-batch04-scope.md) 另核对报告与五份独审的对应、连续应变的精确系数、原 NN 源与同 Q⁰ 的区别、局部原像的平移协变前提、谱上界及全部未闭合条件。

[第四批来源清单](../input/batch04-source.json) 固定了实际读取的 commit、blob、全文或局部范围、采用的命题与未采用的条件结论。标准 Gaussian 表示、原态反射/红外界、前批有符号源界以及同伴已有 contact 结果均保留归属。其他 unit 和共享规则没有修改。

## 8. 下一步应集中到保留的真实预测源

对同一 Q⁰，B4.4 将统一幅度检验缩到

$$
\langle[\mathcal A_a(h)+Z_T\overline T_a^0(e^a[h])]F_a\rangle
\longrightarrow0,
\tag{B4.24}
$$

并明确支付与裸张量之间的 O(ε_a) 混合差。可以同时用 B4.13 的有限轨道主项，或 B4.21 的完整辅助势，检验这个同一物理义务。Z_T 必须有限、非零，且对 h、外腿数与全部测试函数统一；仅在一个微观外壳或一个探针上拟合不够。

最值得继续的投入是预测张量的实际有符号响应，及其与完整非线性势的统一混合；若继续谱路线，应证明 B4.22/B4.23 的实际低能输入或更强横向余项。重复局部接触抽除、调整固定半径的纯空间原像，均不会自行支付这些缺口。

无迹性是本批小量的关键。标量/迹部分的一阶条件源没有相同反射抵消，有限形变也明确留下四维标量预测。故迹/Weyl、SCT 连接区域和原题的纯幂场前提继续独立保留，不能由本批的无散度或无迹响应结果替代。

