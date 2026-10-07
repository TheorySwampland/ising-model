# 非零固定幂全极限的标量结论

日期：2026-10-07，第八批。接触分支独立整理与证明，root 已逐式独立复核通过，见 [review-scalar-limit-reduction.md](review-scalar-limit-reduction.md)。模型仍是题面的三维最近邻、单位铁磁耦合、零场、临界自由态。本文没有证明固定幂全极限存在。

已全文重读 [正式题面](../input/problem.md) 和 [上游完整题档](../input/upstream/problem.md)。Möbius 条款要求所有插入点及其像有限，明确包含特殊共形变换；以下没有把它缩成相似变换。新增输入为本批独立重建的 [rotation-transfer.md](rotation-transfer.md) 定理 R2，其余接口均在本单元先前证明中已有独立复核。

## 1. 单一条件与完整结论

固定与格距无关的 \(c_0>0\)、\(\Delta\in(1/2,1)\)，令
\[
 \Phi_a(f)=c_0a^{3-\Delta}\sum_{z\in\mathbb Z^3}\sigma_zf(az).
 \tag{S1}
\]
唯一的未证输入是
\[
 \boxed{\Phi_a\Rightarrow\Phi\text{ 于强 }\mathcal S'(\mathbb R^3),
 \text{ 沿全部实 }a\downarrow0,\qquad
 \mathcal L(\Phi)\ne\delta_0.}
 \tag{F}
\]
非零指 law 不恒等于零分布。(F) 不预先包含矩收敛、Riesz 核、连续旋转、dilation 或非 Gaussian 性。

**条件定理。** 在 (F) 下，全部 Schwartz 混合矩及完整 Schwinger 分布沿全序列收敛；极限真实 law Euclidean 不变并精确尺度协变；完整 Schwinger 核满足题面列出的 scalar OS 条件，且在完整 \(\operatorname{Conf}_n\) 上实解析。存在有限 \(A>0\)，使
\[
 \mathsf S_2(dx\,dy)=A|x-y|^{-2\Delta}\,dx\,dy.
 \tag{S2}
\]
一次固定归一化
\[
 c=c_0/\sqrt A,\qquad
 \widehat\Phi_a=\Phi_a/\sqrt A,\quad
 \widehat\Phi=\Phi/\sqrt A
 \tag{S3}
\]
保留这些结论，并给题面的单位二点核。非 Gaussian 性和高阶 Möbius 协变没有自动得到。

| 原题要求 | 在 (F) 下的结论 | 依赖 |
|---|---|---|
| 非零强 \(\mathcal S'\) 全 law 极限 | 仍是输入，未证明 | (F) |
| 所有 Schwartz 混合矩、完整核 | 自动全序列收敛 | 正源矩桥及 §3 |
| 实性、\(S_0=1\)、标签对称 | 自动成立 | 实际自旋 law |
| OS regularity，含线性增长 | 共同阶数参数的 factorial 界 | §3 |
| 完整 Euclidean 不变 | law 与全部矩成立 | 本批旋转 R2 |
| 所有仿射平面完整 RP | 多项式及 OS 测试序列成立 | §6 |
| 聚类 | 完整 Schwartz 形式成立 | §7 |
| 分离点光滑 | 实际得到 \(C^\omega(\operatorname{Conf}_n)\) | 第七批解析定理 |
| 单位二点规范 | 一次固定调整 \(c\) 后成立 | §5 |
| 非 Gaussian | 未证明 | 仍需严格第四缺陷 |
| 全部合法 Möbius 高阶协变 | 未证明 | 仍需 inversion／特殊共形输入 |

## 2. 从全尺度 law 到幂上界和无接触

取固定非负 \(f_0\in C_c^\infty\)，在 \([-1,1]^3\) 上至少为一。强分布求值连续，故 (F) 先给一维族 \(\Phi_a(f_0)\) 的全尺度紧性。这里只用实数上的紧性，不对非度量分布空间调用未经说明的 Prokhorov 逆命题。

零场 Lebowitz 界及 Paley–Zygmund 给
\[
 \mathbb E\Phi_a(f_0)^4\le3V_a^2,\qquad
 \mathbb P\{|\Phi_a(f_0)|\ge\sqrt{V_a/2}\}\ge1/12
 \quad(V_a>0),
 \tag{S4}
\]
其中 \(V_a=\mathbb E\Phi_a(f_0)^2\)。于是 \(\sup_{a\le a_0}V_a<\infty\)。这一步不把普通 weak convergence 误当成方差有界。

写
\[
 Q_R=[-R,R]^3\cap\mathbb Z^3,\quad
 \Gamma_R^2=\sum_{x,y\in Q_R}G(x-y),\quad
 \chi_R=\sum_{z\in Q_R}G(z).
\]
每个大整数 \(R\) 都可取 \(a=1/R\)，所以
\[
 \Gamma_R^2\le CR^{6-2\Delta},\qquad
 (R+1)^3\chi_R\le\Gamma_R^2,\qquad
 \chi_R\le CR^{3-2\Delta}.
 \tag{S5}
\]
第二式是实际无限态的精确重叠计数下界。MMS 给轴向单调性和
\(G(|z|_1e_1)\le G(z)\le G(|z|_\infty e_1)\)。
若 \(r=|z|_\infty\)，则所有 \(|u|_\infty\le\lfloor r/3\rfloor\) 都有 \(G(u)\ge G(z)\)。求和并覆盖有限小距离，得到
\[
 \boxed{G(z)\le C(1+|z|_\infty)^{-2\Delta}.}
 \tag{P}
\]
这一步的全尺度量词不可替成任意稀疏子列。

[power-tightness.md](power-tightness.md) 及 [复核](review-power-tightness.md) 已证明反向与强紧性：把格点质量分到半开单元，有
\[
 a^{-2\Delta}(1+|x-y|_\infty)^{-2\Delta}
       \le C|u-v|^{-2\Delta}
\]
对 \(u\in a(x+[0,1)^3)\)、\(v\in a(y+[0,1)^3)\) 几乎处处成立，包含 \(x=y\)。由于 \(0<2\Delta<3\)，
\[
 \sup_{0<a\le1}\mathbb E\Phi_a(f)^2\le Cp_4(f)^2,\qquad
 p_4(f)=\sup_x(1+|x|)^4|f(x)|.
 \tag{S6}
\]
Hermite 系数给共同 \(H^{-5}\) 二阶矩；其球在 \(H^{-6}\) 中相对紧，而 \(H^{-6}\) 连续嵌入强 \(\mathcal S'\)，故有实际共同强紧容纳集。远离零的 mesh 区间由 Schwartz 采样的确定性界覆盖。

同样的单元估计与二点矩传递给
\[
 0\le\mathsf S_2(dx\,dy)\le C|x-y|^{-2\Delta}\,dx\,dy,
 \tag{S7}
\]
\[
 \mathsf S_{2,a}
 (B_R^2\cap\{|x-y|<\varepsilon\})
       \le C_R(a+\varepsilon)^{3-2\Delta}.
 \tag{S8}
\]
故所有亚宏观二点接触都消失，不能只核对字面同点项。逐标签 Wick 上界包含重复标记，其不交变量配对同样给全部 \(S_{2m}\) 的 locally integrable Riesz–Wick 支配，因而每阶完整标量核无额外对角质量。这不涉及应力插入的 Ward 接触。

已有必要指数结论还给
\[
 \frac12<\Delta\le\frac34.
 \tag{S9}
\]
确实，若 \(4\Delta>3\)，(P) 使 \(\sum_zG(z)^2<\infty\)，与三维临界 bubble 发散矛盾。完整推导见 [exponent-obstruction.md](exponent-obstruction.md)，原始输入为 [Duminil-Copin–Panis, arXiv:2404.05700v2, Theorem 1.8](https://arxiv.org/html/2404.05700v2#S1.SS2)。不需预设点态临界指数存在，也没有证明剩余区间内可行指数存在。

## 3. 全矩与 OS 线性增长的明确估计

[review-neighbor-moment.md](review-neighbor-moment.md) 的实际正源证明适用全族：对每个有限 Schwartz 族取非负 Schwartz 包络，GHS／Wick 和 (S4) 给共同指数矩；GKS 非负性将有符号偶矩控制在正包络之下。Hölder 因而给所有固定混合单项式的一致可积性。结合 (F) 的有限维 law 收敛，
\[
 \mathbb E\prod_{i=1}^n\Phi_a(f_i)\longrightarrow
       \mathbb E\prod_{i=1}^n\Phi(f_i)
 \tag{S10}
\]
沿全部 \(a\downarrow0\)，对每个固定 \(n\) 和每组实 Schwartz 探针成立。

由 (S6) 的正系数版本和普通 Wick 上界，存在同一个 \(B<\infty\)，使
\[
 \sup_{0<a\le1}
 \mathbb E\left|\prod_{i=1}^n\Phi_a(f_i)\right|
       \le B^n\sqrt{n!}\prod_i p_4(f_i).
 \tag{S11}
\]
极限保留此界。绝对值采样系数可先有限截断用于 Wick 求和，不把不光滑 \(|f|\) 误称为 Schwartz。任意实线性组合均有全实轴指数矩，因此有限维矩确定原 law。

还须验证完整测试函数及重构所需的跨阶增长。取三维 Hermite 算子
\[
 H=-\Delta_x+|x|^2+1,\qquad Hh_\nu=\lambda_\nu h_\nu,\qquad
 \lambda_\nu=2|\nu|+4.
\]
三维 \(H^2\) Sobolev 与升降公式给 \(p_4(h_\nu)\le C\lambda_\nu^3\)。对完整
\(F\in\mathcal S(\mathbb R^{3n})\)，Hermite 张量展开与 Cauchy–Schwarz 给
\[
 \begin{aligned}
 |\mathsf S_n(F)|
 &\le B_1^n\sqrt{n!}
       \sum_{\nu_1,\ldots,\nu_n}|F_{\nu_1,\ldots,\nu_n}|
                  \prod_i\lambda_{\nu_i}^3\\
 &\le D^n\sqrt{n!}\left\|\prod_{i=1}^nH_i^5F\right\|_2.
 \end{aligned}
 \tag{S12}
\]
这里 \(\sum_\nu\lambda_\nu^{-4}<\infty\)，其 \(n/2\) 次幂吸入 \(D^n\)。相同估计对预极限共同成立，因此有限张量上的 (S10) 升级为完整 Schwinger 分布收敛。

令标准 Schwartz 半范数为
\[
 |F|_p=\max_{|\gamma|\le p}\sup_X
          (1+|X|^2)^{p/2}|\partial^\gamma F(X)|.
\]
每个 \(H_i^5\) 的微分阶及多项式次数至多十，乘积展开的项数和系数至多某个固定数的 \(n\) 次幂。用
\[
 (1+|X|)^{-12n}\le\prod_i(1+|x_i|)^{-12}
\]
吸收每块最多十次的坐标多项式，剩下 \(\prod_i(1+|x_i|)^{-2}\) 的平方可积，故
\[
 \left\|\prod_iH_i^5F\right\|_2\le D_1^n|F|_{12n}.
 \tag{S13}
\]
具体地，单块 \(H^5\) 展开系数绝对值总和为一个固定数 \(C_*\)；展开 \(n\) 块后的总和为 \(C_*^n\)，而剩余平方积分恰分成 \(n\) 个相同的有限三维积分。两种径向权 \((1+|X|)\)、\((1+|X|^2)^{1/2}\) 的差至多贡献 \(2^{6n}\)。因此常数确为 \(D_1^n\)。于是
\[
 \boxed{|\mathsf S_n(F)|
      \le D_2^n\sqrt{n!}|F|_{12n}
      \le C_1(n!)^{3/2}|F|_{12n}.}
 \tag{S14}
\]
最后使用 \(D_2^n\le e^{D_2}n!\)。整数阶数参数十二与 \(n\) 无关。这是 OS II 的 factorial 线性增长 regularity，不只有每个固定 \(n\) 单独 tempered。它在全部 Schwartz 测试上成立，故也覆盖通常的离对角平坦和正有序时间测试空间。

## 4. Euclidean 群与精确 dilation

[rotation-transfer.md](rotation-transfer.md) 定理 R2 的结论是任意指定实际 law 子列的完整 law Euclidean 不变，不只二点径向或分离矩不变。任选 \(a_j\to0\)，(F) 的极限总是同一个 \(\Phi\)，故
\[
 \mathcal L(A\cdot\Phi)=\mathcal L(\Phi),
 \qquad A(x)=b+Rx,\quad R\in O(3).
 \tag{S15}
\]
这一结论使用本批新证明；固定立方群本身不够。

对每个 \(\lambda>0\)，逐配置精确有
\[
 \Phi_{\lambda a}(f)
       =\lambda^{3-\Delta}\Phi_a(f(\lambda\,\cdot)).
 \tag{S16}
\]
定义
\[
 (\mathfrak d_\lambda X)(f)
       =\lambda^{3-\Delta}X(f(\lambda\,\cdot)).
\]
Schwartz dilation 是连续自同构且保持有界集，故其对偶对强 \(\mathcal S'\) 连续。(F) 使 (S16) 左右分别趋向 \(\Phi\)、\(\mathfrak d_\lambda\Phi\)，因而
\[
 \boxed{\mathfrak d_\lambda\Phi\overset d=\Phi
       \quad\text{对每个 }\lambda>0.}
 \tag{S17}
\]
这不要求样本逐点尺度不变。只有稀疏子列时，(S16) 通常只给另一个尺度轨道极限，不能推 (S17)。

完整多线性矩连续性还给全局恒等式
\[
 \sum_i \mathsf S_n
 (f_1,\ldots,(3-\Delta)f_i+x\cdot\nabla f_i,\ldots,f_n)=0.
 \tag{S18}
\]
它不构造局部 dilation 电流、应力张量或特殊共形生成元。

## 5. 分离解析、严格正振幅和一次归一化

第七批 [normal-extension.md](normal-extension.md) 对任意既有 law 子列给唯一的
\(C^\omega(\operatorname{Conf}_n)\) 代表和同子列的原格点点核局部一致极限。由 (F)，任意 \(a_j\to0\) 都有同一个极限及相同 Schwinger 分布。若局部一致点核收敛在全族上失败，选择失败序列即可与该定理矛盾。因此该结论也沿全部 \(a\downarrow0\) 成立。

(S7) 排除接触后，完整二点为 \(k(y-x)\,dx\,dy\)。平移、旋转及 dilation 给
\[
 k(Ru)=k(u),\qquad
 k(\lambda u)=\lambda^{-2\Delta}k(u)\quad(u\ne0).
 \tag{S19}
\]
分布等式由连续代表变为处处等式。因此
\[
 k(u)=A|u|^{-2\Delta},\qquad A=k(e_1)\ge0,
\]
且 \(A\) 有限。

若 \(A=0\)，完整协方差为零，故 \(\mathbb E\Phi(f)^2=0\) 对每个实 Schwartz \(f\) 成立。在可数实 Hermite 基上取共同满概率事件，\(\Phi(h_\nu)=0\) 对所有 \(\nu\) 同时成立；每条这样的 tempered 分布由连续性在其稠密张成空间的闭包也为零。因此 \(\mathcal L(\Phi)=\delta_0\)，与 (F) 矛盾。于是
\[
 \boxed{A>0.}
 \tag{S20}
\]
(S3) 的 \(c\) 是一次选定的有限正数，全部格距共用，不改变 \(\Delta\)。所有 law、矩、OS 和解析结论均由固定线性缩放保留。以下可将归一化场重新记为 \(\Phi\)。

一个更强的格点推论是
\[
 \lim_{R\to\infty}\sup_{|z|_2\ge R}
       |c^2|z|_2^{2\Delta}G(z)-1|=0.
 \tag{S21}
\]
在每个大格点 \(z\) 处取 \(a=|z|_2^{-1}\)，则 \(az\) 落在同一个紧单位球面，全 mesh 二点局部一致极限直接给此式。任意稀疏子列一般不能作这种选择。

## 6. 实性、对称性与所有平面的完整 RP

原始 law 实且自旋翻转不变，故 \(S_0=1\)、全部奇阶为零、
\(\mathsf S_n(\overline F)=\overline{\mathsf S_n(F)}\)。乘积可交换，故每个完整核在全部标签置换下不变。

坐标平面的 RP 在有限反射对称自由图中是给定平面自旋后的条件绝对平方，再经自由体积及场矩极限传递。对仿射平面
\(H=\{x:\nu\cdot x=s\}\)，选 Euclidean 等距变换 \(A\) 将坐标平面送至 \(H\)，则
\(\theta_H=A\theta_0A^{-1}\)。
将正侧紧支撑 smeared 多项式拉回，应用坐标 RP 和 (S15)，得到
\[
 \mathbb E[(\Theta_HP)P]\ge0.
 \tag{S22}
\]
\(\Theta_H\) 包含复系数共轭，所以是复多项式正性。

一般 OS 测试序列 \(F=(F_0,\ldots,F_N)\) 还可完整处理，其中 \(F_0\in\mathbb C\)，\(F_n\in\mathcal S(\mathbb R^{3n})\) 支撑在 \((\overline{H_+})^n\)。先截去空间尾部，再将每个正侧测试向内移一个趋零距离。紧支撑函数可以用一个仍在正侧的大乘积盒上的 Fourier 张量级数、乘逐坐标紧支 cutoff，作 Schwartz 拓扑中的有限纯张量逼近。由完整矩连续性 (S14)，所有交叉项共同收敛，故
\[
 \boxed{\sum_{m,n=0}^N
 \mathsf S_{m+n}((\mathcal R_HF_m)\otimes F_n)\ge0,}
 \qquad
 (\mathcal R_HF_m)(x_1,\ldots,x_m)
 =\overline{F_m(\theta_Hx_m,\ldots,\theta_Hx_1)}.
 \tag{S23}
\]
\(\mathcal R_H\) 恰含一次复共轭，另含几何反射与标签逆序；标量对称性使逆序无害。正有序时间的平坦子空间包含在此范围。若测试在平面边界平坦，尾截断和向内平移仍在 Schwartz 拓扑收敛，不需无界支撑测试有统一正 gap。因此这是完整 RP，不只一次场正性。

## 7. 完整 Schwartz 聚类

对非负 Schwartz \(h,k\)，(S7) 已给
\[
 0\le\mathbb E\Phi(h)\Phi(\tau_tk)
       \le C_{h,k}(1+|t|)^{-2\Delta},
 \quad(\tau_tk)(x)=k(x-t).
 \tag{S24}
\]
Riesz 核与 Schwartz 卷积的积分在近奇点处局部可积，在其余尾部快速衰减；不必等到精确 Riesz 识别才得到此式。

有限铁磁 FKG 的四个协方差组合说明：若 \(F,G\) 的单自旋差分别受非负线性源 \(u,v\) 控制，则
\[
 |\operatorname{Cov}(F,G)|\le\operatorname{Cov}(u,v).
\]
对有界 Lipschitz 场柱函数取绝对系数的正 Schwartz 包络，先取场极限，再用 (S24)，得到聚类。固定多项式的幅度截断由 (S11) 的共同亚 Gaussian 尾控制 \(L^2\) 误差；law 平移不变性使误差与远隔参数无关，故固定多项式也聚类。[cluster-transfer.md](cluster-transfer.md) 保留完整有限 FKG 与截断证明。

最后对任意
\(F\in\mathcal S(\mathbb R^{3m})\)、\(G\in\mathcal S(\mathbb R^{3n})\)
作有限 Hermite 张量和逼近。完整 \(\mathsf S_{2m},\mathsf S_{2n}\) 连续性保证相应随机多项式在 \(L^2\) 收敛；平移在 \(L^2\) 上酉，误差对 \(t\) 一致。先对有限和聚类，再去近似，得到
\[
 \boxed{\mathsf S_{m+n}(F\otimes\tau_t^{\otimes n}G)
       \longrightarrow \mathsf S_m(F)\mathsf S_n(G),
       \qquad |t|\to\infty.}
 \tag{S25}
\]
这是完整 Schwartz 测试形式的 scalar OS 聚类，覆盖通常正时间子空间。没有另外声称任意点核的统一点态聚类速率。

(S14)、(S15)、(S23)、(S25) 连同实性、归一化和标签对称，给题面列明的全部 scalar OS 条件，没有把某项藏进 (F)。

## 8. 相似协变与剩余三项工作

尺度、Euclidean 不变和解析代表给
\[
 S_n(b+\lambda Rx_1,\ldots,b+\lambda Rx_n)
       =\lambda^{-n\Delta}S_n(x_1,\ldots,x_n)
 \tag{S26}
\]
对全部阶数、全部相似变换及所有不同有限点成立。

单位二点核还自动满足 inversion：
\[
 I(x)=x/|x|^2,\qquad
 |Ix-Iy|=\frac{|x-y|}{|x||y|},\qquad
 \Omega_I(x)=|x|^{-2}.
\]
与相似变换组合即给全部合法 Möbius 二点协变；若生成元分解遇到中间无穷点，先在中间均有限的稠密域使用恒等式，再以最终有限定义域中的连续性延拓。奇阶核恒零同样自动协变。

但 (S26) 没有给高阶偶数核的
\[
 S_n(Ix_1,\ldots,Ix_n)
       =\prod_i|x_i|^{2\Delta}S_n(x_1,\ldots,x_n).
 \tag{S27}
\]
特殊共形局部 Ward、应力存在及其融合／混合估计也没有由该全局相似对称得到。

本批 [contact-transfer.md](contact-transfer.md) 和 [Lee–Yang 证书](lee-yang-certificate.md) 使非 Gaussian 要求等价于任意预先固定非零非负 \(h\in C_c^\infty\) 的
\[
 D_h=-\kappa_4(\Phi(h))>0.
 \tag{S28}
\]
这只给等价检测，未证明严格不等式。

因此，原始目标仍须完成：

1. 在题面开区间找到固定 \(\Delta,c_0\)，证明非零强全极限 (F)。
2. 对该同一个全极限证明 (S28) 或等价非 Gaussian law。
3. 对该同一个全极限证明所有合法有限点构型的高阶 Möbius 协变，特别是 (S27)／特殊共形变换。

这三项完成后，题面其余条款由本稿链条和一次固定归一化补齐。不存在“只建立任意方差规范子列，便已经满足 (F)”的替换。

## 9. 来源和读取范围

- 正式题面与上游题档全文已读。上游 commit 为 d0c8131eb9f51453042d264498160cf9bb410486，题档 blob 为 fcdaff762bb0100658f5d7a1c56352918544b9c5；本地 manifest 保留字节校验。
- [power-tightness.md](power-tightness.md)、[其复核](review-power-tightness.md)、[review-neighbor-moment.md](review-neighbor-moment.md) 全文重读。本文 §3 另明确给出五次 Hermite 算子和固定线性阶数十二的 regularity。
- [translation-restoration.md](translation-restoration.md) §5 与 [cluster-transfer.md](cluster-transfer.md) 完整聚类链重读。不存在本 unit 的 limit-transfer.md；实际使用的是上述已发表矩／平移／聚类接口，未引用未读文件。
- 第七批 [normal-extension.md](normal-extension.md) 已完整独审；本稿调用其定理。对本批 [rotation-transfer.md](rotation-transfer.md)，本次核对了主陈述、实际规范输入、角频结论及 §10 的 law／任意平面 RP 量词；完整谱重建由旋转分支和 root 独审，本文不重复宣称一项新的谱证明。
- 为核对 regularity 术语，直接读取 [Adamo–Moriwaki–Tanimoto, arXiv:2407.18222v2 PDF](https://arxiv.org/pdf/2407.18222v2) §2.5 和 Remark 2.17，并复开 [同版 HTML](https://arxiv.org/html/2407.18222v2#S2.SS5)。两种呈现的式号相差一：OS0′ 线性增长在 PDF 印刷页 18 为式 (22)，HTML 为式 (23)；所用均为固定 \(s\)、factorial 常数及 \(|f|_{sn}\) 的同一条件。只用该处准确条件，不移植其二维 VOA／共形结论；三维估计 (S12)—(S14) 自含。
- [Osterwalder–Schrader II 出版页面](https://doi.org/10.1007/BF01608978) 核对书目和纠正旧重构条件的范围。Project Euclid 原 PDF 返回安全检查，出版方 PDF 返回访问页面；未记作原文全文读取。本稿提供明确 (S14) 与全部题面公理，不以未读原文的标签代替估计。
- [Duminil-Copin–Panis, arXiv:2404.05700v2](https://arxiv.org/html/2404.05700v2) 重新核对实际模型、MMS 脚注 1、红外 (1.6) 和 bubble Theorem 1.8；必要指数推论此前已独审。

所有结论针对 (F) 的同一实际全族和同一个极限。没有改变温度、边界态、测试空间或目标 Möbius 定义域，也没有把非零 law 存在性当成规范选择。
