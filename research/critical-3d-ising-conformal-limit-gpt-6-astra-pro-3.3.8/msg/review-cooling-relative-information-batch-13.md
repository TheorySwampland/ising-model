# 第十三批 CR 完整非作者审查

Unit：**Ising 3.3.8**。指定非作者 reviewer：**audit_geometry**。2026-10-12 UTC。

作者归属：root / Lacia 形成 Gaussian score 稳定性及相对长度组合；audit_base 独立形成 CR23a–CR23d 的谱推论，root 转写与核算为共同形成。本 reviewer 未参与两部分的形成或作者修订。

**结论：PASS，无需作者修订。** CR1–CR27，包括 CR23a–CR23d，全部通过。已独立重算实际 Gaussian mixture 的分母和 posterior tail、截断指数、真实场与速度的冷却成本、加权负谱差及 Poisson 因子，以及分段固定温度接回原连续临界轨道的逻辑。HC、TC、RL 的原结果仍按各自来源与独立审查采用，不把本组合票计作三个输入的重复全稿认证。原题仍 OPEN。

## 1. 冻结身份与实际读取

本票绑定 [work/cooling-relative-information-batch-13.md](../work/cooling-relative-information-batch-13.md)：

- 17,159 bytes，447 LF；
- SHA256：c1873b6d5ae9973ff4ce3357ff49eab14effecb4d079f4e666c5f0ccdd8e34a7；
- Git blob：023286c49335bc225ff311068c1b3838bd05ae0d。

开始时完整读 LF1–225、226–447，随后逐项独立推导；写票前再次计算作者稿身份，完全一致。本票只新增本 review 文件，不改作者稿。

实际依赖读取及其边界：

| 对象 | 本轮实际范围 | 本票采用内容 |
|---|---|---|
| [HC](../work/homogeneous-cooling-window-batch-13.md) | 本批此前 LF1–125、199–218、284–298、336–372；本次补读 LF126–299、301–335；另作标签定位 | HC4/5/8/11/12/14–19 的规范、Fourier 包络、正谱差积分及实际 signed covariance；只重建 CR 谱组合需要的接口，不新审原 native inverse-response 祖先 |
| [TC](../work/thermal-field-coupling-batch-13.md) | 本 reviewer 本批此前已完整读、独立重算并写指定 PASS；本次按同一冻结身份继承 | TC11、TC24、TC26 的同一真实 spin-pair coupling，场和物理速度共同受控 |
| [RL](../work/covariance-relative-length-batch-13.md) | 本次 LF1–155、295–399，另作标签定位 | RL1–RL6 的固定态、source envelope 和真实 relative score；RL23 的完整陈述、推论证明及 determining-family passage；未自称本轮完整重审 RL 的 endpoint theorem 和校准 |
| [JI12](../work/joint-dilation-information-batch-12.md) | 本次 LF1–160；该稿在 B12 已由本 reviewer 完整独立审查 | JI1–JI4 的 locally C¹ ℓ¹ 源、zero mean 和统一 joint subGaussian 包络；CR 不使用其小第四亏损估计 |

读取时的依赖身份为：

| 对象 | bytes / LF | SHA256 |
|---|---:|---|
| HC | 18,965 / 467 | aeabe18965a2e31c78027d09955258f01142e27af860d53f67d7945e14ced9df |
| TC | 19,822 / 467 | 1386ffe0e9e19a02b5e018dc2af75d3c7ae27e9e5f8e11647481477ac8a4a72a |
| RL | 22,574 / 606 | 30ec3d106503991bbcaf2917074d95a56ef75071096ad9589a0d471b75a6f90b |
| JI12 | 27,113 / 725 | bd1beb460264f2902426ffe22c7b46d151efd37c017c20e7248f8fa8efb7cc2c |

本 reviewer 没有新调用外部数学定理或执行数学程序。Gaussian kernel、条件期望、Fourier 缩放与 Poisson 常数在本票内直接重算；既有原 Ising 输入不冒称为本轮重新读过全部 primary 祖先。

## 2. CR1–CR4：两个固定底层律与正确 Gaussian reference

两侧分别在固定底层概率律上以 locally C¹ ℓ¹ 系数生成 X、Y 及其真实物理导数 V、W。它们可以具有不同底层律。每个时刻的小 L² coupling 只用于相减期望；正文没有对 coupling、transport map 或温度作微分。

在每个紧时间区间，ℓ¹ 源和导数的确定上界使 Gaussian kernel 的微分可交换到期望内。由
\[
-\nabla k_D(z-X)=D^{-1}(z-X)k_D(z-X)
\]
得到 CR7 的正号。均值为零保证 \(C_X=EXX^{\mathsf T}\) 是 covariance，实际导数为
\[
\dot C_X=E(VX^{\mathsf T}+XV^{\mathsf T}).
\]
CR3 正是 \(k_{C_X+D}\) 对物理时间的 logarithmic derivative。两边各用自己的 C 和 \(\dot C\)，没有用一个 reference 替代另一个。只要求 D 为固定 SPD；C 本身可以奇异。

F_X 的 Lebesgue L² 范数平方等于 \(\int p(a-g_X)^2\)，与 RL6 完全一致。因此 CR6 的 common-space norm 比较可以用反三角不等式传给 relative Fisher 速度。该识别不需要非高斯性、第四亏损小量或已有场极限。

## 3. CR7–CR13：真实密度下界、导数及中央区域

Gaussian kernel、\(\ell_D(v)=D^{-1}v k_D(v)\) 及其一阶导数均全局有界。对 b−c 分解为
\[
E[(V-W)^{\mathsf T}\ell_D(z-X)]
+E[W^{\mathsf T}\{\ell_D(z-X)-\ell_D(z-Y)\}],
\]
第一项由 \(\|V-W\|_2\)，第二项由 \(\|W\|_2\|X-Y\|_2\) 支付，故 CR8 的 \(K\sqrt e\) 正确。p−q 的 Lipschitz 估计及 b、c 的全局上界也成立。

CR9 的下界直接来自 Jensen：
\[
\begin{aligned}
p(z)&=(2\pi)^{-m/2}\det(D)^{-1/2}
E e^{-(z-X)^{\mathsf T}D^{-1}(z-X)/2}\\
&\ge(2\pi)^{-m/2}\det(D)^{-1/2}
e^{-\{z^{\mathsf T}D^{-1}z+
E(X^{\mathsf T}D^{-1}X)\}/2}.
\end{aligned}
\]
EX=0 消去了 cross term。利用 \(\det D\le d_+^m\)、\(D^{-1}\preceq d_-^{-1}I\)、\(E|X|^2\le mH_0\)，正好得到
\[
a_0=(2\pi d_+)^{-m/2}e^{-mH_0/(2d_-)},
\qquad b_0=(2d_-)^{-1}.
\]
同样适用于 q。这是实际 mixture 的全空间下界，没有拿 matching Gaussian 当作它的分母。

对 covariance 差，把每一项写成一个 X−Y 或 V−W 因子，Cauchy–Schwarz 得 CR10。由于
\[
d_-I\preceq C_X+D,C_Y+D
\preceq(d_++mH_0)I,
\]
resolvent identity 给逆矩阵差 \(O(\sqrt e)\)，而 \(\dot C\) 统一有界。因此 CR11 的二次多项式界与差界成立，对任意非对角 SPD D 同样有效。

在半径 R 内，CR12 的 reciprocal-square-root 恒等式使最坏分母代价为 \(e^{3b_0R^2/2}\)。Gaussian-score 部分可写成
\[
(g_X-g_Y)\sqrt p+g_Y(\sqrt p-\sqrt q),
\]
其代价不超过上述最坏项。因此中央区域的 L² 范数至多
\[
K\sqrt e(1+R)^{m/2+2}e^{3b_0R^2/2}.
\]
固定 polynomial 可吸收到 \(K e^{b_0R^2/2}\)，总指数 \(2b_0=1/d_-\)。CR13 的
\[
K\sqrt e\,e^{R^2/d_-}
\]
因此正确，常数不依赖 R、t 或 e。小 R 包括 R=0 也不造成例外。

**CR7–CR13 通过。**

## 4. CR14–CR18：posterior tail 与精确 Hölder 指数

每个 \(U_i=X_i+(G_D)_i\) 的 subGaussian proxy 至多 \(H_0+d_+\)。并集界不要求坐标独立，给
\[
P(|U|>R)\le2m\exp[-R^2/(2m(H_0+d_+))].
\]
这正是 CR14，\(S=m(H_0+d_+)\)。

对任意 bounded test of U，把 Gaussian 密度写入期望可得
\[
\frac{b(U)}{p(U)}
=E[V^{\mathsf T}D^{-1}G_D\mid U].
\]
这直接验证 CR15，V 与 X 可以相关；只需 G_D 独立于整组底层变量。

记 \(A=V^{\mathsf T}D^{-1}G_D\)。对 U 可测的尾事件作 conditional Jensen，然后 Cauchy–Schwarz：
\[
\int_{|z|>R}b(z)^2/p(z)\,dz
\le E[A^2 1_{\{|U|>R\}}]
\le(EA^4)^{1/2}P(|U|>R)^{1/2}.
\]
V 的第四矩及独立 Gaussian 的第四矩统一有界，故尾 energy 为 \(K e^{-R^2/(4S)}\)。Gaussian-score 项由 CR11 和 U 的第八矩得到相同界。再取 L² 范数，尾率为 \(K e^{-R^2/(8S)}\)，正好是 CR17。两次平方根没有遗漏。

令 \(A_*=1/d_-\)、\(B_*=1/(8S)\)。CR18 取
\[
R^2=\frac{\log(1/e)}{2(A_*+B_*)}.
\]
中央和尾范数的 e 指数分别为
\[
\frac12-\frac{A_*}{2(A_*+B_*)}
=\frac{B_*}{2(A_*+B_*)},
\]
两者相同，化简为
\[
\boxed{\rho=\frac{d_-}{16m(H_0+d_+)+2d_-}}.
\]
它严格为正且小于 1/2。e=0 时两个 coupled pairs 几乎处处相同；e>1 时完整 score 和 Gaussian-score 的统一二阶范数给 bounded 分支。因此 CR6 的 min 形式成立。删除 Gaussian-score 项后，同一论证给 full Fisher 速度比较。

这里没有使用 actual mixture 的 log density 多项式界替代 posterior tail。没有把 D→0、m→∞ 或 H₀ 改变时的常数隐藏为一致常数。

**CR14–CR18、CR5–CR6 的所有常数和量词通过。**

## 5. CR19：endpoint entropy 的独立作用

在共同 latent coupling \((X,Y)\) 上，比较两个条件 Gaussian 核 \(k_D(z-X)\)、\(k_D(z-Y)\)。两向 KL 恰为
\[
\frac12(X-Y)^{\mathsf T}D^{-1}(X-Y).
\]
对 latent variables 边缘化后的 log-sum 不等式给两向 mixture KL 上界，再用 \(d_-\) 即得 CR19。该论证不涉及整个无限 spin law 的相对熵。

只控制 X−Y 不能给物理 score 稳定性；CR6 确实还使用 V−W。因此作者把 CR19 与长度用途区分开来是必要且正确的。

## 6. CR20–CR23：真实冷却态的场与速度一起比较

冷却态在 \([\log N,\log N+T]\) 内保持固定温度 \(\beta_c-h\)，系数和 critical normalizer \(A_{e^t}\) 与临界侧完全相同。由 GKS，冷却侧每个正包络的方差不超过临界侧；JI/TC 的全尺度包络和 normalizer jets 给两侧统一 H₀。

TC11、TC24 直接用于 X 和 V 的有限列表，或者对 TC26 取 k=1 再连续评价，均给
\[
\sup_tE(|X-Y|^2+|V-W|^2)
\le K\min\{1,\sqrt{h\chi_{\lfloor N\rfloor}}\}.
\]
同一个真实 spin-pair coupling 已经覆盖整个区间，不是逐点合成虚构的轨道 coupling。把这条 mean-square cost 代入 CR6，确实将指数变成 \(\rho/2\)，得到 CR22；常数 K 可吸收误差界前的固定倍数。CR19 的 endpoint 成本则是 \(K\min(1,\sqrt\eta)\)。

CR23 保留更锐 covariance order：HC18 对实际同系数数组成立，TC24 使整个有限列表都被 \(Cr(x/N)/A_N\) 支配。entrywise covariance 增量非负，只在取绝对系数后使用；转为有限矩阵 operator norm 只增加 m 相关常数。因此该差界也是 \(K\min(1,\sqrt\eta)\)，不是由 CR10 的较弱 coupling bound 冒充得来。

**CR20–CR23 通过。两边没有换成温度各自的 variance normalizer。**

## 7. CR23a–CR23d：加权负谱差与三维 Poisson 因子

此处空间维数固定为 3，与前文的有限观测向量维数 m 不同。记
\(\Delta H_N=H_{2,N}-H_{1,N}\)。从
\[
V_{\beta,N}(\phi)
=(2\pi)^{-3}\int_{\mathbb T^3}
|\widehat\phi_N(k)|^2g_\beta(k)\,dk
\]
作 \(\xi=Nk\) 的精确变量替换，得到
\[
V_{\beta_2,N}(\phi)-V_{\beta_1,N}(\phi)
=\frac{N^3S_N}{(2\pi)^3}
\int_{\mathcal C_N}P_N(\xi)\Delta H_N(\xi)\,d\xi.
\]
前因子为正，且 Gaussian 的格点系数全非负，实际 GKS 给整个积分非负。它没有给 \(\Delta H_N\) 逐点非负。

采用 HC14 对正谱差以及 HC12 的原 scale-adapted majorant，直接有
\[
(\Delta H_N)_+
\le C\min\{M(\xi),hS_NM(\xi)^2\}.
\]
HC8 又给 \(P_N\le C(1+|\xi|)^{-8}\)。故 HC16 真正提供的是 positive-part integral 的界；不能只用 HC17 的 net variance loss 推绝对值结论。

为重新核其尺度，令 \(\varepsilon=hS_N\le1\)。在 \(|\xi|<1\) 用 \(M=|\xi|^{-2}\)，于 \(\sqrt\varepsilon\) 分割后，三维径向预算为
\[
\int_0^{\sqrt\varepsilon}1\,dr
+\varepsilon\int_{\sqrt\varepsilon}^1r^{-2}\,dr
\le2\sqrt\varepsilon.
\]
外侧由 \((1+|\xi|)^{-8}\) 支付，成本 O(ε)；ε≥1 时第一 majorant 可积。因而
\(\int P_N(\Delta H_N)_+\le K\min(1,\sqrt{hS_N})\)。

加权 net integral 非负意味着
\[
\int P_N(\Delta H_N)_-\le\int P_N(\Delta H_N)_+.
\]
两部分均由前述 integrable majorant 有限，故可以相减。于是 weighted absolute integral 至多 positive-part integral 的两倍，证明 CR23b。没有变成 pointwise temperature ordering。

在本稿确定的 \(\phi(u)=e^{-|u|^2}\)、中心零与 Fourier 规范下，
\[
\widehat\phi_N(\xi/N)
=\pi^{3/2}N^3\sum_{\ell\in\mathbb Z^3}
e^{-|\xi+2\pi N\ell|^2/4}.
\]
每项严格为正，零 alias 自身即给
\[
N^{-6}|\widehat\phi_N(\xi/N)|^2
\ge\pi^3e^{-|\xi|^2/2}.
\]
因此 CR23c 的 Gaussian 权和 \(\pi^3\) 因子正确。此处没有 shifted-center 产生的复 phases，N 也不要求为整数。

把差在 central cell 外延拓为零后，Gaussian weighted L¹ bound 对全 \(\mathbb R^3\) 成立；在固定球内去掉 Gaussian 权付出 \(e^{R^2/2}\)，得到 CR23d。原点的单点代表值不影响这些积分，三维 \(|\xi|^{-2}\) 奇性在该点附近可积。“包括原点”指 L¹ 邻域控制，不是未知零动量点值。

有界频率 multiplier 的后果由 Hölder 的 L∞–L¹ 形式直接得到；增长 R 的显示代价保留。没有假设 Euclidean tangent、正 classical residue 或 critical rescaled spectrum 自身收敛。若某侧的相应局部谱极限独立存在，三角不等式才传到另一侧。

**CR23a–CR23d 完整通过。共同作者的形成归属保留，本票是其非作者审查。**

## 8. CR24–CR27：片段固定温度与原连续临界判据

对每一段 \(I_j\) 固定一个真正均质态 \(\mu_{\beta_c-h_j}^{\mathrm f}\)。CR22 的常数对 j 一致，因为 T、有限源列表、D 和温度下界均固定。于是
\[
\sum_j\int_{I_j}
|\sqrt{\mathcal R_{D,c}(t)}-\sqrt{\mathcal R_{D,j}(t)}|\,dt
\le KT\sum_j\min(1,\eta_j^{\rho/2})<\infty.
\]
即使两边的非负长度均可能无限，有限部分和的差仍有上述统一 bound，因此有限性双向等价，CR25 成立。没有对两个无穷量直接相减。

CR24 强迫 \(\eta_j\to0\)。CR23 于是给全段一致的 covariance 差趋零，故临界 C(t) 与 piecewise \(\widetilde C(t)\) 沿所有实 t 的收敛等价。半开区间为每个端点指定唯一段；这是 all-real covariance assertion，单有段左端点收敛仍不够。

RL23 的两个输入分别由 CR25、CR26 传回**原固定 μc 上连续可微的临界族**。RL 的条件适配如下：

- 临界系数是 locally C¹ ℓ¹，归一化始终为原 \(A_L\)；
- X 与 V 的正源包络方差统一有界；
- D 是一个固定 SPD 矩阵；
- 获得的是临界全实时间 covariance convergence 与 finite relative length。

因此可调用 RL23 的 unique unsmoothed finite-vector law 及 mixed-moment 后果。这里没有把 RL 用于跳温的 piecewise cooled family；没有对 \(h_j\) 的阶梯作微分，也不遗漏一个本应属于“冷却后全局导数”的 jump 项，因为从未使用这样的全局导数。

每个有限 determining prefix 可以用自己的固定噪声与足够小 schedule；各自结论都传回同一个原临界场族，再由已有 normalized strong-S′ tightness 与 Schwartz moment continuity 完成 field-level passage。没有宣称对增长维数统一的 ρ、K，或不加估计地取 D→0。

两个示例 schedule 均成立：
\[
h_j=\min\{\beta_c/2,e^{-j}/\chi_{\lfloor N_j\rfloor}\}
\quad\Rightarrow\quad
\eta_j\le e^{-j},
\]
以及 \(h_j\le N_j^{-2-\varepsilon}\)、\(\chi_{\lfloor N_j\rfloor}\le CN_j^2\) 给 \(\eta_j\le CN_j^{-\varepsilon}\)。N_j 随 j 几何增长，因此相应的 \(\eta_j^{\rho/2}\) 可和。有限初段不影响论证。这些 choices 只支付比较成本，均没有证明 CR27 的两项未知输入。

\(L_c=0\) 分支的 pointwise \(h_N\chi_N\to0\) 未必有可和速度，正文没有把更宽场窗口当作自动更宽的信息长度窗口。实际固定-subcritical theorem 也不能在 \(\beta_c-h_j\uparrow\beta_c\) 时免费取得统一常数。

**CR24–CR27 及 RL 调用通过。**

## 9. 最终范围与验证类型

本稿确实把一次真实 field-and-velocity coupling 升格为固定 Gaussian noise 下的 relative score 稳定性，并据此等价重写未付的临界相对长度与 covariance endpoint 输入。它不令共同长度有限，不证明共同 covariance 收敛，也不选择固定纯幂指数／幅度、非高斯见证、完整 OS/聚类或 Möbius 共变。

**最终 PASS：CR1–CR27、CR23a–CR23d 及所有显示的来源、规范、温度、维数和全实尺度边界均相容。主稿无需修订，保持第 1 节的冻结 SHA256。**

新增数学程序运行 **0 次**。没有枚举、模拟、数值积分、符号代数或重跑旧检查；uv run Python 只核静态字节、LF、SHA256 与 Git blob。审查仅新增本票，不修改作者稿或其他 unit，也不提交远端或发送论坛消息。
