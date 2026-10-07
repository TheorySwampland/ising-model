# 实际边界下的偶响应：一般比较与反射半空间

**第五批接续，2026-10-07。** [reflection-deficit.md](reflection-deficit.md) 证明可选单一匹配正反射探针消除选取见证时的 Gram 几何比值，并用固定 \(h_*\) 给全部极限的非高斯量词判据；实际严格亏损仍未证。它另给负第四反射核非正定的完整矩形反例。[boundary-quadratic.md](boundary-quadratic.md) 证明双端可三度消元类别的二次候选及一般合法复制的面积代价；任意多端区域的原始二次强化仍未证明。两份新稿均有独立复核。

日期：2026-10-07。状态：已证有限图比较、混号反例，以及三维临界自由态中实际整平面条件投影的反射恒等式。没有证明宏观四点函数的严格归一化亏损，也不主张下列推导的文献新颖性。

本记录接续 [block-amplitude.md](block-amplitude.md)、[shared-boundary.md](shared-boundary.md) 和 [annulus-transfer.md](annulus-transfer.md)。得到两个不同强度的结果：任意有限切边界有一个由奇响应解释方差控制的 `θ log(1/θ)` 型偶响应界；真实反射几何有精确的二次界。后者的无限体积版本另用 DSS 的混号场比较与临界磁化消失证明，不能只凭有限 DLR 将有限盒条件独立直接传到整个无限半空间。

## 1. 所有条件期望都使用实际边界律

取有限零场二体铁磁 Ising 图，顶点分为 `D∪B∪O`，没有 `D–O` 边。以 `τ=σ_B` 表示切边界。取支持于 `D` 的有限非负加权自旋和
\[
 M_i=\sum_{x\in D}w_{i,x}\sigma_x,\quad w_{i,x}\ge0,
 \qquad V_i=\mathbb EM_i^2>0,\quad C=\mathbb E M_1M_2,
 \quad s=\sqrt{V_1V_2}.
\]
零场给 `EM_i=0`。记
\[
 m_i(\tau)=\mathbb E[M_i\mid\tau],\quad
 c(\tau)=\operatorname{Cov}(M_1,M_2\mid\tau),\quad
 c_0=\mathbb E_{D,0}^{\rm free}[M_1M_2],
\]
\[
 r_i=\mathbb E m_i^2,\quad R=\mathbb E m_1m_2,\quad
 A=M_1M_2-C,\quad u=\mathbb E[A\mid\tau],\quad Q=\mathbb E u^2.
 \tag{1.1}
\]
支持可以相交，重复自旋指标允许。若某个 `V_i=0`，相关变量及结论均按零变量处理。

为明确归一化，设原始权重分解为 `ψ_B(τ)ψ_D(σ,τ)ψ_O(ω,τ)`。实际边界律是
\[
 \nu(\tau)=\frac{\psi_B(\tau)Z_D(\tau)Z_O(\tau)}Z.
 \tag{1.2}
\]
在这个边界下抽两份独立内部、保留一份原始外部，正确联合权重为
\[
 \frac{\psi_B(\tau)\psi_D(\sigma^{(1)},\tau)
 \psi_D(\sigma^{(2)},\tau)\psi_O(\omega,\tau)}{Z Z_D(\tau)}.
 \tag{1.3}
\]
省去 `1/Z_D` 会改变边界律；该因子还可能引入负的边界有效耦合，详见 [shared-boundary.md](shared-boundary.md)。以下一般区域证明直接在 (1.2) 下进行，不将 (1.3) 当作普通铁磁图。

## 2. 协方差损失的准确分解

**定理 1。** 定义
\[
 d(\tau)=c_0-c(\tau),\quad
 \Delta=C-c_0,\quad \delta=\mathbb E d,
 \quad Y=m_1m_2.
\]
则
\[
 0\le d\le c_0,\qquad
 \Delta\ge0,\qquad
 \delta=R-\Delta\in[0,R],\qquad
 0\le R\le\sqrt{r_1r_2},\qquad c_0\le C\le s.
 \tag{2.1}
\]
并有准确恒等式与定量上界
\[
 u=(Y-R)-(d-\delta),
 \tag{2.2}
\]
\[
 Q=\operatorname{Var}Y+\operatorname{Var}d
       -2\operatorname{Cov}(Y,d),
 \tag{2.3}
\]
\[
 \boxed{\sqrt Q\le
 \sqrt{\operatorname{Var}(m_1m_2)}+
 \sqrt{\delta(c_0-\delta)}.}
 \tag{2.4}
\]
这里 `Δ` 是向孤立的内部自由图加入外部与铁磁边后的无条件两点增量；`δ=R−Δ` 将条件协方差的平均损失准确定位，没有把所需的偶投影范数改名为假设。

**证明。** 给定任意边界 `τ` 后，内部仍是二体铁磁 Ising，但其外场可能混号。FKG 在任意外场下给 `c(τ)≥0`。Ding–Song–Sun [DSS, Corollary 1.3] 在**任意符号外场**下给
\[
 \operatorname{Cov}_{h}(\sigma_x,\sigma_y)
 \le\langle\sigma_x\sigma_y\rangle_{D,0}^{\rm free}.
\]
乘非负权重逐项求和，得到 `c(τ)≤c0`。这一步不是在混号场射线上套用 GHS 单调性。

从孤立 `D` 加入其余顶点、非负耦合而保持零场，GKS 给 `C≥c0`。全协方差公式给
\[
 C=\mathbb E c+R=c_0-\delta+R,
\]
故 `δ=R−Δ` 且 `0≤δ≤R`。其余二阶比较来自 Cauchy–Schwarz、条件 Jensen 和 `G≥0`。将上式代入 `u=c+m1m2−C` 得 (2.2)，再取方差得 (2.3)。由于 `0≤d≤c0`，
\[
 \operatorname{Var}d\le c_0\delta-\delta^2.
\]
在 `L²(ν)` 中用三角不等式即得 (2.4)。∎

同一分解还给容易使用的一阶预算
\[
 \mathbb E|u|\le2\mathbb E|m_1m_2|+2\delta
 \le4\sqrt{r_1r_2}.
 \tag{2.5}
\]

## 3. 一般边界的显式奇到偶响应界

记奇通道解释方差比例
\[
 \alpha_i=\frac{r_i}{V_i}\in[0,1],\qquad
 \theta=\sqrt{\alpha_1\alpha_2}.
 \tag{3.1}
\]

**定理 2。** 对所有上述有限模型，若 `0<θ≤1`，则
\[
 \boxed{
 \frac{Q}{V_1V_2}\le
 \min\left\{1+\frac{C^2}{V_1V_2},\quad
 \theta\left[\sqrt{6\log(4/\theta)+8}+1\right]^2\right\}.
 }
 \tag{3.2}
\]
若 `θ=0`，则 `Q=0`。因此两项奇解释方差的几何平均趋零确实使实际偶响应趋零，速度为 `O(θ log(1/θ))`。

**证明。** 原始零场下，GHS 沿非负加权场射线给
\[
 \mathbb E e^{tM_i}\le e^{t^2V_i/2}\qquad(t\in\mathbb R);
\]
完整推导见 [moment-transfer.md](moment-transfer.md) §1。条件 Jensen 因而给
\[
 \mathbb E e^{t m_i}\le e^{t^2V_i/2}.
 \tag{3.3}
\]
这里指数矩平均仍用实际 `ν`；没有声称每个混号条件态拥有相同的 GHS 性质。

令 `U_i=m_i/√V_i`、`Z=|U1U2|`。由 Cauchy–Schwarz 和 (3.3)，
\[
 \mathbb E Z\le\theta,\qquad
 \mathbb P(Z>z)\le
 \mathbb P(|U_1|>\sqrt z)+\mathbb P(|U_2|>\sqrt z)
 \le4e^{-z/2}.
 \tag{3.4}
\]
对任意 `L>0`，分离尾部并积分得
\[
 \begin{aligned}
 \mathbb E Z^2
 &\le L\mathbb E Z+\mathbb E[(Z^2-LZ)\mathbf1_{Z>L}]\\
 &=L\mathbb E Z+\int_L^\infty(2z-L)\mathbb P(Z>z)\,dz\\
 &\le L\theta+(8L+32)e^{-L/2}.
 \end{aligned}
\]
取 `L=2 log(4/θ)`，得到
\[
 \operatorname{Var}Y\le\mathbb E Y^2
 \le V_1V_2\,\theta[6\log(4/\theta)+8].
 \tag{3.5}
\]
而 (2.1) 给
\[
 \operatorname{Var}d\le c_0\delta\le sR
 \le V_1V_2\theta.
 \tag{3.6}
\]
将两项代入 (2.4)，得到 (3.2) 的第二项。第一项由条件 Jensen 与原始 Lebowitz 四点界
\[
 Q\le\operatorname{Var}(M_1M_2)\le V_1V_2+C^2
\]
得到。若 `θ=0`，则 `Y=0` 几乎处处；(2.1) 又给 `R=δ=0`，因 `d≥0` 得 `d=0` 几乎处处，所以 (2.2) 给 `u=0`。∎

例如 `α1=α2=ε` 时，本定理给 `Q/(V1V2)=O(ε log(1/ε))`，没有给反射情形将出现的 `O(ε²)`。常数可优化，但这里并未证明能去掉这一阶数差别。已知 `Q≤2V1V2` 时，小 `θ` 的第二项才提供新的衰减。

**固定有限区域的无限体积传递。** 在自由体积极限中保持 `D`、`B` 与两个有限权重支持固定，条件核只由有限内部 Hamiltonian 和固定边界自旋决定。因此 `ν`、所有有界条件函数的均值及上述公式均随局部分布收敛，(2.1)–(3.2) 原样传到目标无限体积自由态。这里既不交换增长的条件 sigma 代数，也不声称对增长区域自动得到一致衰减率。

## 4. 混号边界下一个正概率的点态反例

常见但错误的强化是
\[
 c_0-c(\tau)\stackrel{?}{\le}|m_1(\tau)m_2(\tau)|.
 \tag{4.1}
\]
它并不由 DSS 或非负场响应结论推出。

考虑五点自由链 `u–a–b–c–v`，`D={a,b,c}`、`B={u,v}`。两条内部边的 `tanh` 耦合均为 `t∈(0,1)`，两条外侧边均为 `s∈(0,1)`。条件于实际边界 `(σu,σv)=(+1,−1)`，取 `M1=σa`、`M2=σb`。直接求和，或用链的高温展开，得到
\[
 m_a=\frac{s(1-t^2)}{1-t^2s^2},\qquad m_b=0,
 \qquad
 c(\tau)=\frac{t(1-s^2)}{1-t^2s^2},\qquad c_0=t.
\]
所以
\[
 d(\tau)=\frac{ts^2(1-t^2)}{1-t^2s^2}>0
 \quad\text{而}\quad |m_am_b|=0.
 \tag{4.2}
\]
取 `t=s=1/2`，这些值为
\[
 m_a=2/5,\quad m_b=0,\quad c=2/5,\quad c_0=1/2,
 \quad d=1/10.
\]
该边界在原始自由链下的概率为
\[
 \nu(+,-)=\frac{1-t^2s^2}{4}=\frac{15}{64}>0.
 \tag{4.3}
\]
因此它不是零概率的任意外部钉扎。反例否定点态损失比较 (4.1)，不否定定理 1 的平均损失界 `δ≤R`，也不否定下节中有真实反射结构时的二次比较。

## 5. 有限反射图：一般候选在此严格成立

设整个有限图为 `D∪B∪ϑD`，反射 involution `ϑ` 固定 `B` 中每一点，交换两个半图，保持全部耦合；没有 `D–ϑD` 边。仍为零场铁磁自由模型。给定 `σ_B`，两个半图条件独立且相互反射。因此对支持在 `D` 的任意有界 `F,G`，
\[
 \boxed{\mathbb E[F\,\vartheta G]
 =\mathbb E[\mathbb E(F\mid B)\mathbb E(G\mid B)].}
 \tag{5.1}
\]
边界律准确为 `ν∝ψ_B Z_D²`。这里 (5.1) 使用的是原始图本来拥有的两个半图；没有在原图之外增加一份内部后省掉 (1.3) 的校正。

应用于上面的非负 `Mi`，有
\[
 r_i=\mathbb E[M_i\vartheta M_i],\qquad
 R=\mathbb E[M_1\vartheta M_2]
   =\mathbb E[M_2\vartheta M_1],
\]
\[
 Q=\mathbb E[M_1M_2\vartheta M_1\vartheta M_2]-C^2.
 \tag{5.2}
\]
在**原始**铁磁图上展开非负权重并使用 Lebowitz，便得到
\[
 \boxed{Q\le r_1r_2+R^2\le2r_1r_2.}
 \tag{5.3}
\]
因此
\[
 \frac{Q}{V_1V_2}\le2\alpha_1\alpha_2=2\theta^2.
 \tag{5.4}
\]
该论证不要求先控制全偶谱，也不要求固定边界场同号。

## 6. 三维临界自由态中的实际整平面投影

这一节证明 (5.1)–(5.4) 对目标最近邻三维临界自由态 `μ`、平面 `B={x1=0}` 及 `H+={x1≥1}` 仍然成立；条件期望确实针对**实际整平面**。这里使用一个已知、无需指数的临界输入：
\[
 m^+(\beta_c)=0.
 \tag{6.1}
\]
最近邻三维模型的 (6.1) 见 Aizenman–Duminil-Copin–Sidoravicius [ADS]，Corollaries 1.4–1.5 及其最近邻应用。下面的方法也适用于满足 (6.1) 的其他最近邻维数；并不声称仅有有限 DLR 就足够。

### 6.1 对所有平面钉扎一致的远端边界消失

令 `ΛN=[−N,N]^d`、`DN=ΛN∩H+`、`BN=ΛN∩B`。对固定有限支持 `S⊂H+` 上的有界 `F`，在足够大 `N` 时定义
\[
 p_N^F(\tau)=\mathbb E_{D_N}^{\text{plane }\tau,\ \text{outer free}}F.
 \tag{6.2}
\]
平面相邻边造成一个任意混号内部场 `g=g(τ)`。将半盒的其他外边界全部固定为 `+` 所造成的非负场记作 `h_N`。任意其他外边界，包括部分钉扎和自由部分，给出一个逐点处于 `−hN` 与 `hN` 之间的场。

FKG 将所有这些条件态夹在场 `g−hN`、`g+hN` 的两态之间。DSS [DSS, Theorem 1.1, equation (1.3)] 给
\[
 m_x(g+h_N)-m_x(g-h_N)
 \le m_x(h_N)-m_x(-h_N)=2m_x(h_N).
 \tag{6.3}
\]
右侧是去掉平面混号场后的半盒磁化。向该半图加入缺少的平面、另一个半盒、非负耦合及全盒外部 `+` 场，GKS 单调性给
\[
 m_x(h_N)\le a_N(x):=\mathbb E_{\Lambda_N}^{+}\sigma_x.
 \tag{6.4}
\]
对固定 `x`，全盒 `+` 态局部收敛于无限 `+` 态，(6.1) 给 `aN(x)→0`。

用 FKG 的单调耦合比较上下两个夹逼态。支持 `S` 中发生任一自旋不一致的概率至多 `Σ_{x∈S}aN(x)`。于是对任意两个外边界选择 `η,η′`，固定同一平面钉扎时
\[
 \left|\mathbb E_{D_N}^{\tau,\eta}F-
             \mathbb E_{D_N}^{\tau,\eta'}F\right|
 \le\epsilon_N(F):=2\|F\|_\infty\sum_{x\in S}a_N(x)
 \longrightarrow0.
 \tag{6.5}
\]
该界对**所有平面配置**一致。对一般 `F`，共同夹逼耦合可由有限铁磁图的热浴更新直接构造：上下两个场及所比较的中间场使用同一更新顶点和同一均匀随机数，从上下全负、全正初态及其间的初态出发，单调性保持逐点夹逼；取联合链的平稳子序列极限即可。若上下在 `S` 一致，则两个中间态在 `S` 也一致。因此 (6.5) 不要求 `F` 本身递增，也没有把两次独立耦合的误差相加而遗漏常数。

固定较小 `k`，在 `DN` 的条件测度中再条件于 `Dk` 外部。内部所见的远端外场处于同一夹逼范围，故对所有 `N≥k` 及整平面配置 `τ`，
\[
 |p_N^F(\tau)-p_k^F(\tau)|\le\epsilon_k(F).
 \tag{6.6}
\]
所以 `pN^F` 作为整平面配置的柱函数一致 Cauchy，存在一致极限 `p∞^F`。

### 6.2 由有限 DLR 识别实际条件核

令 `Fout,k` 为 `Dk` 外部 sigma 代数。目标无限态的有限 DLR 与 (6.5) 给
\[
 \left|\mathbb E_\mu[F\mid\mathcal F_{{\rm out},k}]
       -p_k^F(\sigma_B)\right|\le\epsilon_k(F)
 \quad\mu\text{-a.s.}
 \tag{6.7}
\]
整平面 sigma 代数包含在 `Fout,k` 中。先用 tower，再取 `k→∞` 的一致极限，得到
\[
 \boxed{\mathbb E_\mu[F\mid\sigma_B]=p_\infty^F(\sigma_B).}
 \tag{6.8}
\]

实际上还可得到所需的全半空间 Markov 结论。若 `H` 是 `H+` 外部自旋的任意有界可测函数，则它对每个 `Fout,k` 可测；由 (6.7)，
\[
 \mathbb E_\mu[FH]
 =\lim_k\mathbb E_\mu[p_k^F H]
 =\mathbb E_\mu[p_\infty^F H].
 \tag{6.9}
\]
因此 `E[F|σ_{H+^c}]=p∞^F`，而这个函数只依赖整平面。这是经一致边界控制证明的结论，未假定它由局部 DLR 自动成立。

### 6.3 反射恒等式与二次界的无限体积版本

目标自由态关于 `ϑ(x1,x′)=(−x1,x′)` 不变。对任意两个固定局部有界 `F,G` 支持在 `H+`，在 (6.9) 中取 `H=ϑG`，再使用 (6.8) 及反射对称性，得到
\[
 \boxed{\mathbb E_\mu[F\,\vartheta G]
 =\mathbb E_\mu[
   \mathbb E_\mu(F\mid\sigma_B)
   \mathbb E_\mu(G\mid\sigma_B)] .}
 \tag{6.10}
\]
这也可由有限反射自由盒等式推出，但必须先固定 `k` 用 (6.6) 替换增长的核，然后才取体积极限；(6.9) 直接避免了该交换问题。

有限支持 `Mi` 的 Lebowitz 相关不等式由自由盒局部分布极限传递。于是 (5.2)–(5.4) 对
\[
 r_i=\mathbb E_\mu[\mathbb E_\mu(M_i\mid\sigma_B)^2],\quad
 Q=\mathbb E_\mu[\mathbb E_\mu(M_1M_2-C\mid\sigma_B)^2]
\]
全部成立。每次证明中支持固定；定理成立后可对任意给定的大但有限块应用，不需要误称 (6.5) 对同时增长的支持已有定量速率。

若另一个论证给某些块 `r_i/Vi≤ε_i(r/R)`，则直接推出
\[
 Q/(V_1V_2)\le2\epsilon_1(r/R)\epsilon_2(r/R).
 \tag{6.11}
\]
下一段在固定形状块上给出具体速度。整平面投影不能直接替代整个包围盒边界的投影：后者包含不同的信息。

### 6.4 固定形状平滑块的全尺度二次衰减

取两个固定非零非负 `f_i∈C_c^∞(R³)`，整数尺度 `ℓ` 与整数中心 `a_i`，令
\[
 M_i=\sum_{x\in\mathbb Z^3}
 f_i((x-a_i)/\ell)\sigma_x.
\]
设 `a_{i,1}≥R`、`R≥C_f ℓ`，其中固定 `C_f` 大到保证两个支持均在 `H+`。存在只依赖这些固定形状和目标模型的 `ℓ0,C<∞`，使所有整数 `ℓ≥ℓ0` 及上述中心和 `R` 满足
\[
 \boxed{\quad \frac{r_i}{V_i}\le C\frac\ell R,
 \qquad
 \frac{Q}{V_1V_2}\le C\left(\frac\ell R\right)^2.\quad}
 \tag{6.12}
\]
`ℓ0` 仅排除固定非零平滑函数尚未被稀疏格点采到的退化小尺度；没有选取临界子序列。

**证明。** 使用 [clustering.md](clustering.md) §2 的实际全尺度界
\[
 B_\ell(f,g;v)\le
 \frac{C q_5(f)q_5(g)}{1+\|v\|_\infty},
 \quad
 q_5(f)=\sup_u(1+\|u\|_\infty)^5|f(u)|,
\]
其中 `Bℓ` 是以 `Γℓ²` 归一化的两块绝对权重协方差；`Γℓ²` 为边长 `ℓ` 的立方块总自旋方差。该估计已由 ADC 的三维可用滑动尺度 infrared bound 与 MMS 比较推导，没有假设幂律。

由 (6.10)，`r_i=E[M_i ϑM_i]`。先平移 `a_i` 到原点，反射块的固定形状为 `f_i^ϑ(u)=f_i(ϑu)`，中心位移为 `v_i=(ϑa_i−a_i)/ℓ`，其无穷范数为 `2a_{i,1}/ℓ≥2R/ℓ`。所以
\[
 r_i/\Gamma_\ell^2
 \le C_{f_i}\frac\ell R.
\]
[variance-field.md](variance-field.md) §3 对每个固定非零非负探针给 `V_i/Γℓ²≥c_{f_i}>0`，对所有充分大 `ℓ` 一致；整数平移不改变这个方差。相除得到第一式，再用 (5.4) 得第二式。∎

此处即使允许 `ℓ/R→0` 也只是响应上界；固定比例下有一个相应的统一常数。下一节的 Gram 分母障碍仍然存在，(6.12) 没有自动产生非消失的归一化四点亏损。

## 7. 单平面反射比较本身不能制造严格四点裕量

取 `M1,M2` 在一个半空间、`N1,N2` 在另一半空间，均为非负有限块；令
\[
 A=M_1M_2-\mathbb EM_1M_2,\quad
 B'=N_1N_2-\mathbb EN_1N_2,
\]
\[
 W_{AB}=\mathbb E(M_1N_1)\mathbb E(M_2N_2)
       +\mathbb E(M_1N_2)\mathbb E(M_2N_1).
\]
条件独立给 `E[A B′]=E[u_A u_B]`，从而
\[
 \mathbb E[A B']\le\sqrt{Q_AQ_B}
 \le\sqrt{W_A^\vartheta W_B^\vartheta},
 \tag{7.1}
\]
其中
\[
 W_A^\vartheta=r_1r_2+R_{12}^2
\]
是 (5.3) 的反射 Wick 项，`W_B^ϑ` 类似。

然而实际存在反向的分母比较
\[
 \boxed{W_{AB}^2\le W_A^\vartheta W_B^\vartheta.}
 \tag{7.2}
\]
**证明。** 在同一侧的线性自旋观测量上定义正半定形式
`K(F,G)=E[F ϑG]=E[m_F m_G]`，其正性由 (5.1) 或 (6.10) 得到。取 `F1=M1,F2=M2,F3=ϑN1,F4=ϑN2`，将它们看作该半内积空间商去零空间后的向量 `vi`。在 Hilbert 张量平方中，令
\[
 T_{ij}=(v_i\otimes v_j+v_j\otimes v_i)/\sqrt2.
\]
则 `||T12||²=W_A^ϑ`、`||T34||²=W_B^ϑ`、`〈T12,T34〉=W_AB`。张量空间 Cauchy–Schwarz 即得 (7.2)。∎

所以仅把真实条件投影 Cauchy–Schwarz 与反射 Lebowitz 上界相接，所得右侧位于目标 `W_AB` 的上方，不能产生 `E[A B′]≤(1−η)W_AB` 的严格裕量。

若各分母正，定义实际反射亏损
\[
 d_A=1-Q_A/W_A^\vartheta,\qquad
 d_B=1-Q_B/W_B^\vartheta\quad\in[0,1].
\]
这条方法还需要定量证明
\[
 \sqrt{(1-d_A)(1-d_B)}\,
 \frac{\sqrt{W_A^\vartheta W_B^\vartheta}}{W_{AB}}
 \le1-\eta.
 \tag{7.3}
\]
式 (7.3) 是此次方法的明确终点，不作为一个新名字来宣称缺口已解决。它还显示：即使奇响应在几何分离下衰减，若对应的跨块 Wick 分母同步衰减，单靠衰减阶数仍不够。

## 8. 一般区域的未证强化与精确等号校准

对任意 `D,B,O`，自然但本文**未证**的强化是
\[
Q\stackrel{?}{\le}r_1r_2+R^2,
 \qquad\text{另一个候选是}\qquad
 Q\stackrel{?}{\le}\operatorname{Var}(m_1m_2).
 \tag{8.1}
\]
前者已在真实反射结构中证明；把一般区域的正确复制律 (1.3) 当普通铁磁图，不能证明它。初步有限枚举未找到 (8.1) 的反例，但这既不是证明，也不是三维尺度证据。定理 1 的准确损失分解保留了目前没有控制符号的 `Cov(Y,d)`。

任何一般图版本即使成立，也不能有一个统一严格乘子。取两条互不相连的边 `a–u`、`b–v`，内部 `{a,b}`、边界 `{u,v}`，边的 `tanh` 耦合为 `t,s`。实际边界是两个独立公平自旋，故
\[
 m_a=t\tau_u,\quad m_b=s\tau_v,\quad R=C=0,
 \quad r_a=t^2,\quad r_b=s^2,
 \quad Q=t^2s^2=r_ar_b.
 \tag{8.2}
\]
用互不相连的长路径替换边也保持此结构，只改变有效相关。

另取 `N` 个互不相连的内部—边界自旋对，耦合 `tanh K=t`，并取 `M1=M2=Σ_{j=1}^N σ_{a_j}`。则
\[
 r=Nt^2,\quad Q=2N(N-1)t^4,
 \quad \frac{Q}{2r^2}=1-\frac1N\longrightarrow1.
 \tag{8.3}
\]
因此一般加权图类别中二次 Gaussian 阈值的常数 `2` 也是渐近尖锐的。这些删边有限模型不否定完整三维临界格点的严格增益。

## 9. 来源、验证与原始目标的位置

- **[DSS]** Jian Ding, Jian Song, Rongfeng Sun, *A New Correlation Inequality for Ising Models with External Fields*, [arXiv:2107.09243v3](https://arxiv.org/html/2107.09243v3)。本文使用 Theorem 1.1 的任意混号背景场 `g` 与非负扰动 `h`，以及 Corollary 1.3 的任意外场协方差上界。Remark 1.4 区分混号场与非负场射线的单调性；Remark 1.5 允许非负线性组合。
- **[ADS]** Michael Aizenman, Hugo Duminil-Copin, Vladas Sidoravicius, *Random Currents and Continuity of Ising Model's Spontaneous Magnetization*, Comm. Math. Phys. 334 (2015), 719–742，[arXiv:1311.1937](https://arxiv.org/abs/1311.1937)，[作者 PDF](https://www.unige.ch/~duminil/publi/Ising3d.pdf)，[DOI](https://doi.org/10.1007/s00220-014-2093-y)。Corollaries 1.4–1.5 与其最近邻应用提供三维临界磁化消失。本文不从该文推断临界指数。
- GHS 的任意有限图、非均匀非负场版本与推导来源已在 [moment-transfer.md](moment-transfer.md) §1、来源 [S0] 定位；Lebowitz 加权四点预算在 [block-amplitude.md](block-amplitude.md) §2 已完整展开。

专用 [checker](../check/even_response.py) 使用 `Fraction` 与有限自旋求和，按原始边界分组计算所有条件量；核查定理 1 的恒等式和有理不等式、混号链反例、有限反射图恒等式与 (5.3)、(8.2)–(8.3)。保存的 [结果](../check/even_response_result.json) 将已证断言与未证候选的有限样本观察分开。它不检验无限体积极限或临界尺度。

此次结果实质上减少了实际边界响应的缺口：一般区域不再需要独立假设偶响应会随奇解释方差趋零；反射半空间的正确实际投影可完全转为原始两点、四点相关，并得到二次上界。但是严格的非消失归一化连通四点振幅仍缺少超越 Gaussian 阈值的收益，(7.2) 明确阻止将已有反射上界直接当作该收益。纯幂规范、全序列唯一极限、非高斯性与完整共形性均未在本文证明。
