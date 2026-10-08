# 原临界态反射平面与真实删点观察界：完整非作者独立审稿

Adopted in Ising 3.3.3, batch 61. Root read the complete 234-LF author, 285-LF independent review and full author/reviewer ledgers, freezes and 75-LF intake; root remains an author contributor. Historical no-publication statements below refer to the frozen review stage. [Exact frozen objects](../input/reflection-plane-intake/frozen-manuscripts.json).

2026-10-08 UTC。Unit：Ising 3.3.3。审稿者：current_six_degree_continuation。审稿对象为 plane-deletion-screen/reflection-plane-erasure-deletion-bound.md 的完整冻结 v1，含 PD1–PD21、所有正文、来源与范围段；PD19? 按作者声明是尚未证明的充分条件。

**结论：PASS，无必修数学修订。** 有限反射预测恒等式、非线性正包络、任意固定平面图样下的统一半空间核、原临界自由态的完整微观平面条件乘积律、原完整 erasure/Gaussian 删除上界及同 SQ 的完整 Gaussian 平面校准，均在稿件列明的输入范围内成立。稿件没有证明所剩的 R-first 随机删除速率，也没有把微观平面条件独立升级为极限场的条件独立。

冻结作者主稿为 **21,075 bytes / 234 LF**，SHA256 **21009f2eaedaeb0dfb1f776bfa6b8f773dbf5118d13d4128b0e51cb32be8136a**，Git blob **da63455f3854053f7fbf344552f9f33e4a5aaa62**。作者 retained_profile_continuation；root 参与冻结前的反射、边界、BL、校准与来源核对，属于作者侧。本人未参与该稿冻结前推导；本审查在收到上述冻结身份后独立进行。作者稿、其他 unit、repo 与旧冻结文件均未改。

## 1. 实际读取与依赖层次

本人完整读取主稿 234 LF、作者 intake 75 LF、作者 ledger 192 LF、freeze 161 LF、两份检索路径记录与 root 的原始来源读取报告。21 个由作者 freeze 绑定的输入文件逐个按真实字节重算 bytes、LF、SHA256 与 Git blob，并额外核对 freeze 自身；均吻合。

必要仓库正文的读取覆盖如下；下面的“全文”是本次实际读到正文，不由其他人的 PASS 推定。

| 来源 | 本次实际范围 | PD 中的用途 |
| --- | --- | --- |
| HP，current-hit-prediction.md | 全部 474 LF；局部输出遗漏区另逐行补读 | 有限 signed-field component identity、预测余项、00 clearing；原无限观察限制 |
| reflected-current-screen.md | 全部 375 LF | 有限反射／正包络的既有机制与旧无限半空间保留 |
| QT，sq-plane-trace-and-profile-height.md | 全部 374 LF | 同一 SQ 的 QT10、QT30–31、QT35 |
| QT 的独立 review | 全部 300 LF，含最后范围表 | 读取其实际量词及完整审稿，不代替重算 |
| CS，finite-energy-channel-sandwich.md | 全部 220 LF | 保留随机半差的局部比较及完整记录 passage |
| HG 原冻结作者 | 全部 192 LF | 旧 hard/Gaussian 对象与空间尾限制；不作 PD9 的替代 |
| 作者 intake 中六篇 defect 缓存 | 本次只重新核身份；未重新读六篇正文 | 背景交集不作 PD 证明前提，不能把作者的全文读取算成本人全文读取 |

上述远端缓存的固定快照是 d186c1416c8d4e45e91b3ba1ee0595b9aba3c2bf。本人这次复用并重核其已取得的精确缓存；没有声称又作了一轮 GitHub 原始文件抓取、raw/canonical promotion-map 重放或整棵树审计。完整身份及更细的读取边界见随附 source-identities.json。

[Ding–Song–Sun v3](https://arxiv.org/html/2107.09243v3) 的有限图设置、Theorem 1.1 和 Corollary 1.3 这次独立重开。另从已经绑定的原始 tool-returned capture 完整读取 rendered LF 115–286，逐步核对有限主定理证明、Lemma 2.1 与两种协方差推论证明。采用的是任意有符号背景场下的有限比较；没有采用 β<βc 才有的指数混合推论，也没有假定沿任意 signed field 射线单调。v3 的版本日期为 2022-03-28，渲染页另一日期不当作版本更新。

[Aizenman–Duminil-Copin–Sidoravicius v3](https://arxiv.org/html/1311.1937v3) 的有限 plus/free 定义、三维最近邻应用这次独立重开；从绑定的 PDF 返回记录读取主定理陈述、完整 §1.4 应用范围、Appendix B 的 Proposition B.1 及证明。这里只把临界自发磁化为零用作已建立定理，没有声称重审其全部 33 页主证明。上述 capture 身份也不冒充完整原 HTML/PDF 字节身份。

## 2. PD1–PD5：反射、非中心化与同一有符号后验

在有限图的分解 \(V=D\sqcup P\sqcup\theta D\) 中，无跨两开放半边的边，且反射固定 P 中的每个点。给定全 \(\sigma_P\)，Hamiltonian 恰分解为两份反射对应的有限 Hamiltonian 加一个仅由 P 决定的常数。因此条件核是乘积，而且两份 F 的条件均值相同，均为 \(h_F\)。

若 \(B\subset P\)，由 tower 得
\[
E(F\theta F\mid\sigma_B)=E(h_F^2\mid\sigma_B),\qquad
E(F\mid\sigma_B)=E(\theta F\mid\sigma_B)=E(h_F\mid\sigma_B).
\tag{PDR1}
\]
所以条件 cross covariance 逐 \(\sigma_B\) 等于 \(\operatorname{Var}(h_F\mid\sigma_B)\)。平均即 PD3。特别地，\(P_P(F)=E(F\theta F)\) 是非中心化式；\(\operatorname{Var}(h_F)=\operatorname{Cov}(F,\theta F)\) 才是中心化版本。常数 F 给零 gap；没有把二者混用。若 F 与 θF 还共享未经条件化的随机辅助量，第一步乘积不成立，作者明确排除该情形。

对一个坐标 x 的 \(-1\to+1\) 翻转，Euclidean L-Lipschitz 性给
\[
|\Delta_x F|\le 2L\Big(\sum_a a_{a,x}^2\Big)^{1/2}=2c_x.
\tag{PDR2}
\]
逐个翻转使 \(Z+F\) 和 \(Z-F\) 都递增。反射后的两个函数也递增。

固定实际 pin pattern \(\eta\) 后，未观察顶点上的 pair couplings 仍非负，外场可以正负混合，FKG 仍成立。对 \((Z+F,\theta Z-\theta F)\) 与 \((Z-F,\theta Z+\theta F)\) 分别应用 association，两项相加时两个混合 covariance 精确抵消，留下
\[
2\{\operatorname{Cov}(Z,\theta Z\mid\eta)
-\operatorname{Cov}(F,\theta F\mid\eta)\}\ge0.
\tag{PDR3}
\]
结合 PDR1 即 \(0\le\Delta_B(F)\le\Delta_B(Z)\)。这比较的是两个实际预测 gap；没有将任意非线性 F 的 gap 写成线性二点函数。

真实条件态是诱导图 \(V\setminus B\) 上、场
\(g_j^\eta=\sum_{b\in B}J_{jb}\eta_b\) 的 Ising 态。DSS Corollary 1.3 在这个有限图上比较其 connected covariance 与同图零场自由 covariance。端点都在 \(D\cup\theta D\)，不会被 B 删除；于是对每个 x,y，
\[
0\le\operatorname{Cov}(\sigma_x,\sigma_{\theta y}\mid\eta)
\le G^{\rm f}_{V\setminus B}(x,\theta y).
\tag{PDR4}
\]
正系数求和给 PD5。这里右侧无 pin field，完全是比较态；实际 posterior 没有被替换。J=0、分离的 positive-coupling components 和零 envelope 均由相同非负公式覆盖，不用零 normalizer 相除。

## 3. PD6：有限 00 clearing 的准确方向

HP 使用 \(2^{-|U|}\) 规范的 partition，恰等于无源 current partition。其 signed-ghost grouping 在任意实 field 下给
\[
Z_I(h)^2\operatorname{Cov}_{I,h}(\sigma_x,\sigma_y)
=\sum_{C\ni x,y}W_{xy}(C) Z_{I\setminus C}(h)^2,\qquad W_{xy}(C)\ge0.
\tag{PDR5}
\]
内部正耦合的 complete component 与外部平方分区分开；signed ghost 不被当作概率。当前使用的是有限图上的绝对收敛级数，可逐 total occupation switching；系数是一，没有漏二倍。重复实体标签在 parity 抵消后仍要求属于 C。

给定 B 的真实边缘下，partition ratio 的均值为 \(Z_{V\setminus C}/Z_V\)，所以 HP 的逐 pair 恒等式是
\[
P_{xy}(B)=H_{xy}(B)-S_{xy}(B),\qquad S_{xy}(B)\ge0.
\tag{PDR6}
\]
完整揭露两个独立无源 currents 中所有碰到 B 的 components，剩余域的双无源 partition 乘自由二点函数，恰将一色改为所需 pair source；因此
\[
G_V-H(B)=E_V^{0,0}G^{\rm f}_{D_{00}(B)}.
\tag{PDR7}
\]
已删除端点处自由核延零。此处是完整双无源 component，既不是奇边块，也不是原某一个单色 sourced core。

在反射 B 上，
\(E[E(Z\mid B)E(\theta Z\mid B)]=P_B(Z)\)。
将 PDR6 按 \(c_xc_y\ge0\) 对 x 与 θy 求和，得到
\[
\Delta_B(Z)
=E_V^{0,0}G^{\rm f}_{D_{00}(B)}(Z,\theta Z)+S_{Z,\theta Z}(B).
\tag{PDR8}
\]
余项只需 entrywise 非负，不需要 S 的 Loewner 正性。它证明 PD6 的左不等式；右不等式仍由 PDR4。作者只在有限图陈述这一对比较，没有把 \(D_{00}(B)\) 与 \(V\setminus B\) 当作相同域，也没有借局部 current 收敛推整个 component 的无限极限。

## 4. PD7–PD9：任意整面图样的统一半空间 TV 控制

采用已建立的临界连续性及 finite-plus 体积极限，固定 x 有
\(m^+_{Q_N,\beta_c}(x)\to0\)。原点以外固定 x 可由平移后的盒夹逼得到同一结论；这里不要求速率。

固定任意整面 \(\tau\)，D_N 上的已知 plane field \(g(\tau)\) 是有限实数，outer field b 满足 \(-h_N\le b\le h_N\)。每条接到 P 的边只进入 g，每条接到 \(D\setminus Q_N\) 的边只进入 h；角点处求和正常。没有将缺失边与零 pin 混作自由边界。

重建四核的共同耦合时，不要求两个中间 field \(g+b\) 和 g 本身有序。用同一个 heat-bath 站点与 uniform 更新四个配置，令最低与最高配置分别对应 \(g-h_N,g+h_N\)。条件更新概率对邻居 spins 和 field 单调，所以两中间配置始终夹在两个极端之间。有限联合链取 Cesàro 平稳极限，各边缘是唯一有限 Gibbs 核；这里不涉及随 N 一致的混合时间。

因此任意有限 K 的两中间配置不一致，必有极端配置在 K 不一致。对 \(\pm1\) 自旋，有序极端的单点不一致概率恰为磁化差的一半：
\[
\|\nu_N^{\tau,b}|_K-\nu_N^{\tau,0}|_K\|_{\rm TV}
\le\frac12\sum_{x\in K}\big(m_{g+h_N}(x)-m_{g-h_N}(x)\big).
\tag{PDR9}
\]
DSS Theorem 1.1 的背景是全部 signed g，扰动是非负 \(h_N\)；自旋翻转使比较右端的一半等于 \(m_{h_N}(x)\)。

最后一次图比较必须在已经令 g=0 后作。把 D_N 加上暂时独立的其余 Q_N 顶点；旧 \(h_N\) 恰等于 Q_N 全外部 plus field 在 D_N 的限制。随后恢复其余非负 couplings，并补足其余顶点的非负 outer-plus fields。整个比较过程的 fields 都非负，GKS 使磁化不减，故
\[
m_{h_N}^{D_N}(x)\le m^+_{Q_N}(x).
\tag{PDR10}
\]
这也检查了 \(x_1=1\) 的 plane 邻边仍在 Q_N 内、不会误计入 outer h。PDR9–10 给 PD9 的确定上界 \(d_N(K)\)，并且对所有 \(\tau,b\) 同时成立。主稿没有使用原 signed g 下不成立的 coupling-磁化单调捷径。

## 5. PD10–PD11：先支付外边界误差，再得到原 DLR 乘积律

对 \(M>N\)，\(\nu_M^{\tau,0}\) 条件于 D_N 外 spins 的 D_N 核属于 \(\nu_N^{\tau,b}\) 家族。故对每个固定 K，
\[
\|\nu_M^{\tau,0}|_K-\nu_N^{\tau,0}|_K\|_{\rm TV}\le d_N(K).
\tag{PDR11}
\]
这给整个有限维分布族的 Cauchy 性，且一致于 \(\tau\)。所得概率边缘相容，定义 \(\nu^\tau\)。每个有限 N 核只使用有限多个 τ 坐标，极限核因而可测。局部 finite-range specification 对此局部极限连续，故它确是固定 plane fields 的半空间 Gibbs 核；任意另一个这种 Gibbs 核也是 PDR11 所控制的 mixtures，因此相同。此处“任意 τ 的唯一核”不要求 τ 本身是典型图样。

在原 \(\mu\) 下条件于 \(\sigma_P\) 与 \(\sigma_{Q_N^c}\)，先在有限 Q_N 用 DLR，再 pin 掉 \(P\cap Q_N\)。剩余正、负半盒的核乘积分解，但外部造成的 \(b_+,b_-\) 可能相关。对固定左右 target cylinders，以 PDR9 把这两个有限核分别替换成 \(\nu_N^{\tau,0}\) 的对应边缘；产品 TV 不超过两边误差之和。误差是确定的，故对外部 spins 条件积分不会增大它。

令 N 趋∞，再对可数 cylinder determining algebra 同时识别，得到
\[
\mu(\,\cdot\,\mid\sigma_P=\tau)=\nu^\tau\otimes\theta\nu^\tau
\quad\text{在 }D\cup\theta D\text{ 上，对 }\mu_P\text{-a.e. }\tau.
\tag{PDR12}
\]
作者并未先把 \(b_+\) 与 \(b_-\) 设为独立。所有 τ 上定义的半空间核与只在 \(\mu_P\)-a.e. 上声明的原 conditional identity 也有正确区分。

对局部 F，PDR12 重给 PDR1。对任何 D-measurable \(F\in L^2(\mu)\)，取 D 内 cylinder 的 \(L^2\) 逼近，反射保持 \(L^2\) 范数，Cauchy–Schwarz 与条件期望收缩传递 \(E(F\theta F)\) 及两个投影能量。于是 PD11 和
\(E[F\mid\sigma_{P\cup\theta D}]=E[F\mid\sigma_P]\) 成立。这里是整个微观格子平面的结论，未声称条件于极限宏观 trace 后仍有相同乘积。

## 6. PD12–PD15：真实 pins、全部 flags 与完整 Gaussian 坐标

固定有限 B 与有限 target，有限 symmetric free boxes 的 joint spin probabilities 收敛到原 \(\mu\)。所有有限 pin atoms 由有限能量保持正概率，因此条件于每个 \(\eta\) 的有限 joint law 也收敛。两点 covariance、有限 predictor 的能量均可据此通过。右侧同一删点图的 zero-field free covariance 沿外盒递增并有界，定义 \(G^{\rm f}_{\mathbb Z^3\setminus B}\)。

有限全 plane 投影本身的体积连续性没有被默认：左侧先改写为反射 cross moment 减有限-B predictor，再用已经证明的 PD11 在极限识别。故从有限式到 PD12 不存在全 plane 条件期望的弱收敛跳步。

固定 source scale 时，\(\ell^1\) 系数尾给线性 smears 的一致配置误差；BL 后保持 \(L^2\) 收敛。正包络的 covariance 和由完整 \(G\le1\) 或原二次型控制。先 outer volume，再去 source cutoff，得到同一个原态上的 PD12；没有在这一步同时取 R→∞。

若 \(\sum_{i\in P}q_i<\infty\)，每个有限 \(\alpha\) 的
\(\sum_i\pi_i\le\alpha\sum_iq_i\) 有限，故 \(B_\alpha\) 几乎处处有限。全旗标集合等价于这个有限随机集合，且它独立于 spins。条件于其某个可实现值 B，目标 predictor 正是原 \(\mu\) 的 \(\sigma_B\) predictor。因此
\[
P_{\mathsf E_\alpha}(F)=E_{B_\alpha}P_{\sigma_{B_\alpha}}(F),
\tag{PDR13}
\]
PD14 的平均法则完全确定。所有 failure flags 仍在记录中；没有用 spin-dependent 选点法则代替它。

Gaussian 比较仅需 CS 的下侧。排除当前站点 channel 后的实际 hybrid 背景 A 满足
\[
|E(\sigma_i\mid A)|\le\tanh(6\beta_c),\qquad v_i\ge\nu=\operatorname{sech}^2(6\beta_c).
\tag{PDR14}
\]
这是在给定其余 spins 后再条件平均的局部有限能量界。其他坐标的 Gaussian likelihood 或 hard pins 在固定其 spins 后不再涉及 \(\sigma_i\)，所以不会改变原六条耦合预算。

保留真实随机半差 \(a_i\)，二元回归与线性 trial 给
\[
{\cal J}_{G,i}=a_i^2 M(s_i,m_i),\qquad
M(s_i,m_i)\ge\frac{s_i v_i^2}{1+s_iv_i}
\ge v_i\frac{\nu s_i}{1+\nu s_i}.
\tag{PDR15}
\]
乘以 \(a_i^2\) 后，右侧恰是强度 \(\nu\alpha\) 的原 rational erasure gain。逐 channel hybrid 的共同背景先消去，再平均及 telescope；不拆开相关的 \(a_i,m_i\)。有限式过外盒，随后 \(L^2\) target 逼近与 observation-window martingale，得到完整 countable records 的 \(P_{\mathsf E_{\nu\alpha}}\le P_{\mathsf G_\alpha}\)。

这个 passage 使用每个固定 R 的可和 q，完全不需要所有 R 上共同有界的 bulk profile 高度，也不需要小 \(\alpha q_i\)。它是对有限 CS9–CS11 的实际限序重用，而非抹去已发布 CS14 的假设。噪声只作为 countable product，不假定是 \(\ell^2\) 随机向量。

最后，\(\mathsf G_\alpha\) 和硬 plane 的 sigma-fields 并不直接嵌套。加入 \(\sigma_P\) 后才有投影的包含关系，而独立 Gaussian noises 给
\(E[F\mid\mathsf G_\alpha,\sigma_P]=h_F\)。这证明 Gaussian gap 的非负性；合并 PD14 与下侧 CS 就是 PD15。若 q 只有 patch 支持，未观察的整个 plane 余部仍留在 gap 中。对 Gaussian 记录作额外 smoothing/coarsening 也不能沿用同一个上界，作者均已注明。

## 7. PD16–PD18：完整 Gaussian 平面算子与同一 SQ

此段继承原有 SQ 上 \(W_R\asymp R^3\)、\(V_R\asymp R^3\lambda_R\)、\(\lambda_R\asymp\chi_R\)、\(\lambda_R\ge cR^{3/2}\)，并使用 QT10 的近远二点 envelope 及 QT31 的 MMS 平面比较。本人全文读了 QT 与其审稿并重算以下链；未把整个上游 SQ Hardy/bubble、MMS、spectral/gradient 证明宣称为本次从头审计。QT 的 trace 极限定理并非 PD1–PD15 的前提。

用 \(T e_i=\sqrt{w_R(i)}\sigma_i\) 从有限序列到 \(L^2(\mu)\) 定义映射，
\(\sum_i\|Te_i\|_2^2=\sum_{i\in P}w_R(i)<\infty\)。
所以 \(T\) 是 Hilbert–Schmidt，其 \(T^*T\) 正是 PD16 核，是正 trace-class 算子，trace 为该 plane Gaussian 和。这证明无限矩阵确实定义了所需 operator，不只是逐项有界。

记 \(r=|i-j|_\infty\)。在 \(r\le R\) 中，二维壳层与 QT10 给每个 Schur 行
\[
C\lambda_RR^{-3/2}\sum_{r\le R}(r+1)^{-1/2}
\le C\lambda_R/R.
\tag{PDR16}
\]
包括 \(i=j\) 自相关；\(\sqrt{w_R(i)},\sqrt{w_R(j)}\le1\)。在远区，使用
\[
\sup_i\sum_{j\in P}\frac{\sqrt{w_R(j)}}{1+|i-j|_\infty}\le CR.
\tag{PDR17}
\]
距离不超过 R 的部分按二维壳求和，其余部分由
\(R^{-1}\sum_j\sqrt{w_R(j)}\le CR\) 控制。再乘 QT10 远区系数 \(\lambda_RR^{-2}\)，同样得到 \(C\lambda_R/R\)。对称非负核的 Schur bound 完成上侧。

下侧选一个位于固定物理正方形中的边长 \(\asymp R\) lattice patch，必要时先缩小以取固定 \(0<b<1\)；w 在其上有统一正下界。向量 \(u_i=\mathbf1_{\rm patch}(i)/\sqrt{w_R(i)}\) 的 Rayleigh 分子是
\(\sum_{i,j\in{\rm patch}}G(i,j)\)，分母 \(\asymp R^2\)。小于 patch 半边长的平面位移都有 \(\ge cR^2\) 的重叠，因此商至少 \(c\chi^{\rm pl}_{bR}\)。

QT31 的轴向和 \(H_n=\sum_{k\le n}(k+2)G(ke_1)\) 给
\(\chi_R\le CRH_R\) 及 \(\chi_n^{\rm pl}\ge cH_n\)。轴向单调性使
\(H_R-H_n\le CR^2G(ne_1)\le C_bH_n\)（\(n\asymp_b R\)）。
所以 \(\chi^{\rm pl}_{bR}\ge c_b\chi_R/R\asymp\lambda_R/R\)。
取整只改固定常数与 scale tail，不重选 plane subsequence。

于是
\[
\lambda_R^{\rm pl,G}\asymp\lambda_R/R,\quad
q_R^*=1/\lambda_R^{\rm pl,G}\le CR^{-1/2},\quad
\sum_{i\in P}q_{R,i}\asymp R^2/(\lambda_R/R)=R^3/\lambda_R.
\tag{PDR18}
\]
将同一个 precision 写成 bulk 的 \(\alpha w_Rr_R/\lambda_R\)，必有
\(r_R=(\lambda_R/\lambda_R^{\rm pl,G})\mathbf1_P\)。
它的高度 \(\asymp R\)，但加权质量 \(\asymp1\)。原 bulk 高度一的单层则只有 \(\asymp R^{-1}\) 的加权质量；QT35 对其声明的 Gaussian-envelope normalized bulk BL targets 给 \(C_F\alpha/R\) 的**中心化**完整 posterior 能量上界。它们是不同精度实验。这里没有以小质量实验代替自然 plane channel，也没有把 plane 当成原 strip。

## 8. PD19?–PD21：充分速率、正确限序与无法反向使用的剂量界

每个固定 R 上，可以在原独立 uniform 族上同时耦合所有强度的 mask，使 \(B_\alpha\) 随 \(\alpha\) 递增。对正 Z，zero-field domain monotonicity 使
\(\mathcal D_R(\alpha)\) 非增，且
\[
0\le\mathcal D_R(\alpha)\le G(Z_R,\theta Z_R)\le EZ_R^2.
\tag{PDR19}
\]
最后一项的统一界是本段明确假设。因而若开放的 PD19? 成立，PD14–15 对所有有限 \(\alpha\ge M\) 的右侧分别至多 \(\mathcal D_R(M)\) 与 \(\mathcal D_R(\nu M)\)。依此先同一 SQ/sublist 上取 R 的 limsup，再让 M→∞，才得到两种 hard-minus-full-record 高强度尾为零。

这一结论是充分条件的严格归约，没有证明条件本身，也未称必要等价。假设另有 \(\delta_R\to0\) 的同 SQ 分支只可保留该分支，不能据此自动支付 PD19?。固定强度时由 PDR18 有 \(\alpha q_R^*\to0\)；先在固定 R 上逐点恢复硬记录无法交换成上述 R-first 次序。没有要求用尚缺的定量 \(d_N\) 同时挑选 \(N(R)\)。

对单点删除，零场全局 spin flip 使
\[
E(\sigma_x\mid\sigma_i)=G_V(x,i)\sigma_i,\qquad
E(\sigma_x\sigma_y\mid\sigma_i)=G_V(x,y).
\tag{PDR20}
\]
端点 \(x,y\ne i\) 可允许 \(x=y\)。实际条件 covariance 因而为
\(G_V(x,y)-G_V(x,i)G_V(i,y)\)。
DSS 以上述删 i 后的同图自由核支配它，再用 GKS 得
\[
0\le G_V(x,y)-G^{\rm f}_{V\setminus\{i\}}(x,y)
\le G_V(x,i)G_V(i,y).
\tag{PDR21}
\]
逐点删除时，每个中间域仍是 zero-field induced graph，两个传播因子可分别由完整 G 的非负 entrywise domain 比较控制。正系数求和、固定有限 B 的 outer passage、原 mask 平均后，Tonelli 将删点和变成
\[
0\le G(Z_R,\theta Z_R)-\mathcal D_R(\alpha)
\le\sum_{i\in P}\pi_i(\alpha)F_{Z_R}(i)F_{\theta Z_R}(i)
=\sum_{i\in P}\pi_i(\alpha)F_{Z_R}(i)^2.
\tag{PDR22}
\]
反射固定 i 是最后等号的原因。

只有在额外的 coefficient envelope \(c_{R,x}\le Cw_R(x)/\sqrt{V_R}\) 下，QT2 的原 Gaussian convolution 给
\(F_{Z_R}(i)\le C\lambda_R/\sqrt{V_R}\)。
此时
\[
\sum_i\pi_iF_{Z_R}(i)^2
\le C\alpha\frac{\lambda_R^2}{V_R}\frac{R^3}{\lambda_R}
\le C\alpha.
\tag{PDR23}
\]
这项额外 envelope 没有被悄悄加到 PD14 已声明的更一般带正包络目标上。PDR22–23 给删除损失的上界，而恢复需要剩余 covariance 的小上界；方向不足以推出 PD19?。它也不证明真实 tail 非零。全篇未借入 killed random-walk 核、表面幂律、任意 current 高阶正性或未证下侧删除响应。

## 9. 覆盖结论与冻结边界

| 主稿范围 | 独立核查结论 |
| --- | --- |
| PD1–PD5 | 同一条件 spin law、非中心化反射恒等式、逐 pin signed-field FKG 与 DSS 上界成立 |
| PD6 | 原双无源 complete-component clearing 的有限比较方向正确；S 只用 entrywise 非负 |
| PD7–PD9 | 任意整面 τ、任意 admissible b 的共同耦合、半因子及全盒 plus 比较成立 |
| PD10–PD11 | 外边界可能相关；先支付 uniform TV 再积分，得到原临界态 a.e. 条件乘积及 L² 扩展 |
| PD12–PD15 | 先固定 scale/有限 pins/source 过体积，后去截断与完整 records；原 flags、目标、normalizer 保留 |
| PD16–PD18 | 完整 Gaussian plane 正 trace-class 核、Schur/Rayleigh 双界及高度／质量区分成立 |
| PD19? | 尚未证明的充分尺度速率，保留问号与原限序 |
| PD20–PD21 | 原单 pin 恒等式、删除 telescoping、原 mask 平均与 O(α) 剂量上界成立，方向限制准确 |

此审核不新增数学前提，不改作者 v1，也不参与其后续 plane-deletion-budget 推导。暂停的 peer49 三 pin energy 读取与停止记录二阶矩研究均没有被拿作 PD 前提。作者 intake 对六篇 defect 文件的交集判断仍归作者及其实际读取范围，本次不另作全体 unit 新颖性或优先级裁决。

本次验证是完整解析重构与字节身份核验；没有数值模拟、全图搜索或以有限检验代替无限极限。微观固定 scale 条件结构已经成立；随机平面删除的 R-first rate、完整 strip/retained CP17 恢复、正 Binder 幅度、固定纯幂规范及原非高斯共形标度极限仍未解决。
