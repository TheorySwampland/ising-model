# 第二十四批：原高斯历史法中的一个线性前缀熵规则

Ising **3.3.8**；数学作者及报告者 **/root/remote_intake**；
完整非作者独审 **/root**；2026-10-12 UTC。

**本批在原临界最近邻三维模型、完整 Gaussian 源和原 history 法中，
构造一个同一的合法外部查询规则，使实际前缀熵在明确尺度区间内至少
线性增长。量词是存在这一个规则；它没有否定其他规则的小熵，也不是
响应下界。原非高斯共形场问题仍 OPEN。**

规则在实际终止记录 \(h\) 给出后预定全部查询次序，忽略但保留原独立
seed law，且不依赖 \(N\) 或所需前缀长度 \(m\)，最后公平枚举所有剩余边。
其主结论为
\[
 \boxed{
 \overline H_{N,m}
 \ge\kappa_\beta m\,\nu_N(|x-y|_\infty\ge4m)
 \ge\kappa_\beta m\left[1-\frac{Cm^2}{\Gamma_N}\right]_+
 \ge\kappa_\beta m\left[1-\frac{C'm^2}{N^{4/3}}\right]_+
 }\tag{1}
\]
对每个实 \(N\ge4\) 和整数 \(m\ge1\) 成立，其中
\[
 t=\tanh\beta_c,\quad p=1-e^{-2\beta_c},\quad
 \Gamma_N=\sum_z e^{-|z|^2/N^2}G_c(z),\quad
 \kappa_\beta=
 2\left[\frac{t^4(1-t)}{1+t}(1-p)^{16}\right]^2>0 .
\]
因此同一规则对任何 \(m(N)\to\infty\)、\(m(N)=o(N^{2/3})\) 都有
\[
 \liminf_{N\to\infty}\frac{\overline H_{N,m(N)}}{m(N)}
 \ge\kappa_\beta .
\]
更一般的充分条件是 \(m(N)^2=o(\Gamma_N)\)。

完整推导见 [NG1–NG30 主稿](../work/native-gaussian-prefix-entropy-batch-24.md)。
[完整非作者审查](../msg/review-native-gaussian-prefix-entropy-batch-24.md)
为 **PASS，必修修改零**，覆盖每段证明、来源、极限与范围。
[形成记录](../msg/formation-native-gaussian-prefix-entropy-batch-24.md)第 7 节
已记录作者全文收审接受，主稿无审后修改。
[来源账](../input/batch-24-source-ledger.json)保留准确版本和各自读域。

## 1. 原目标和真正被比较的两个前缀法

[原题](../input/problem.md)要求在固定原临界自由态中，以同一个
\(c>0\) 和 \(\Delta_\sigma\in(1/2,1)\) 的纯幂规范沿全部正实 mesh
得到唯一随机广义场、全部实 Schwartz 混合矩、非高斯性、完整 OS
及聚类、平滑分离点核、规范二点函数，以及所有有限像 Möbius/SCT
协变。本批研究的是通往原响应估计的一项信息费用，没有替代这些要求。

仍取完整源 \(g_N(x)=e^{-|x|^2/N^2}\)，原方差
\[
 A_N^2=\sum_{x,y}g_N(x)g_N(y)G_c(y-x),\qquad w_N=g_N/A_N.
\]
原历史法精确分解为
\[
 \nu_N(x,y,h)=
 \frac{g_N(x)g_N(y)G_c(y-x)}{A_N^2}\,\pi_{x,y}(h),
 \qquad \sum_h\pi_{x,y}(h)=1.
\]
有序源对、对角空历史、原 parity 邻边顺序和每条零查询全部保留。
HC 的原临界完成论证给 \(K_h\) 几乎必然有限，奇边子集
\(k_h\subset K_h\) 的边界为 \(\{x\}\triangle\{y\}\)，无需
\(E_\nu|K_h|\) 或探索尾速率。

固定实际 \(h\) 后，\(P_m^h\) 是 fresh 普通原 FK 样本中的前 \(m\)
个外部标签和 bits；\(Q_m^h\) 是同一规则在真正 \(K_h\)-deleted
自由 FK 模型中的前缀法。上下两法都保留全部顶点与原源权重，定义
\[
 H_{h,m}=D(P_m^h\Vert Q_m^h),\qquad
 \overline H_{N,m}=E_{\nu_N\otimes\rho}H_{h,m}.
\]
本规则不使用 seed，故原 \(\rho\) 平均不改变这个值。
KL 的每步项在真实 upper 前缀概率下平均，且 \(H_{h,m}\le m\log2\)。
没有在 lower 模型重抽 history，也没有使用 source-biased FK law。

## 2. 删除一个方格边可留下统一正的条件概率差

先固定有限自由盒、任意有限 \(K\)，以及一个单位 plaquette 中相对
的平行边 \(g\in K\)、\(f\notin K\)。假设既往查询不接触方格的四个角。
比较真正删去全部 \(K\) 的 lower 法与只删 \(g\) 的中间法 \(Q\)；
在完全相同的 prefix 下，删去更多边只能降低 \(f\) 的开概率。

若 \(I\) 表示在删 \(g\) 图中其两端点仍连通，恢复 \(g\) 后的准确密度为
\[
 \frac{1+tI}{1+tE_QI},\qquad
 s_f-r_f^g=
 \frac{t\,\operatorname{Cov}_Q(\omega_f,I)}{1+tE_QI}.
\]
把全部非内部边作为条件，主稿分别证明内部协方差非负、两个条件期望
对外部配置递增，以及它们的外层协方差非负。因此可以保留一个有利
条件事件，同时乘回该事件的真实概率。

方格的四个角恰有十六条出界边。它们都未被 prefix 查询，在只删 \(g\)
的比较法中全部仍存在，全闭概率至少 \((1-p)^{16}\)。在全闭条件下，
剩余三边为自由路径，bits 独立 Bernoulli \(t\)，精确协方差为
\(t^3(1-t)\)。由此每个这样的 prefix 都满足
\[
 s_f-r_f\ge
 \delta_\beta:=\frac{t^4(1-t)}{1+t}(1-p)^{16}>0,\qquad
 \operatorname{kl}(s_f\Vert r_f)\ge2\delta_\beta^2=\kappa_\beta.
\]
隔离事件仅用于已支付其概率的协方差证明，实际观察法没有被条件化
到该事件上，也没有损失一个取决于 \(|K|\) 的概率因子。

## 3. 每条实际终止历史都提供足够的保护边

对任一 \(x\ne y\) 的实际终止 \(h\)，选达到
\(D_h=|x-y|_\infty\) 的最小坐标 \(i\)。在每个分离两个端点的整数
坐标层 \(q\) 上，有限奇边集 \(k_h\) 的半空间度数求和给奇数条穿越边。
所以全部 \(K_h\) 的穿越边集合有限且非空。

在该集合中沿固定横向坐标取最大位置的边 \(g_q\)，再向外平移一个
格距得到平行边 \(f_q\)。若 \(f_q\) 也在 \(K_h\)，会违背最大性。
**最大值取自全部 \(K_h\)，包括零查询；只对奇边取最大值不够。**

每隔四层选择一个这样的方格，共有
\[
 L_h=\lceil D_h/4\rceil
\]
个。不同保护查询的坐标间隔保证先前查询避开当前方格全部二十条
incident 边，与横向游走幅度无关。先按层序查询这 \(L_h\) 条 \(f_q\)，
再接固定的全部剩余外边枚举，就得到同一、合法且公平的规则。

每个可能 bit-prefix 都可以用上一节局部引理，故逐项 KL chain 给
\[
 H_{h,m}\ge\kappa_\beta\min(m,L_h)
 \ge\kappa_\beta m\,1_{\{D_h\ge4m\}}.
\]
这里不要求保护边相互独立。结论对**每条**实际终止历史有效；
所有探索分支、off-path excursions、零查询及对角空历史都已包括。
对给定端点平均时，原 history 条件概率仍恰好求和为一。

## 4. 原 Gaussian 端点逃逸支付同时尺度区间

令 \(C_N(r)=\sum_xg_N(x)g_N(x+r)\)。平移不变性给
\[
 A_N^2=\sum_r C_N(r)G_c(r),\qquad
 \nu_N(|x-y|_\infty<4m)=
 \frac{\sum_{|r|_\infty<4m}C_N(r)G_c(r)}{A_N^2}.
\]
Cauchy–Schwarz 与离散 Gaussian 积分界给 \(C_N(r)\le c_1N^3\)。
完整平方后，在每个平移区间内保留至少 \(3N/4\) 个格点，得到
\[
 C_N(r)\ge c_0N^3g_N(r),\qquad
 A_N^2\ge c_0N^3\Gamma_N,\quad
 c_0=e^{-3/2}(3/4)^3.
\]
这些界对任意平移和所有实 \(N\ge4\) 成立，未截断源或更换原正规化。
所以原端点质量满足
\[
 \nu_N(|x-y|_\infty<4m)\le C\,\frac{\chi_{4m}}{\Gamma_N}
 \le C'\frac{m^2}{\Gamma_N}.
\]

这里 \(\chi_R=\sum_{|z|_\infty\le R}G_c(z)\) 使用原无限态相关函数。
已完整读取的 [susceptibility 来源](https://github.com/TheorySwampland/ising-model/blob/27f594bc58edea146ca5e5fe31786d3809807ef5/research/critical-3d-ising-conformal-limit/work/susceptibility-bound.md)
给 \(cR^{4/3}\le\chi_R\le CR^2\)；NG25–NG30 自含复述其所需推导，
并明确归属既有结果。作者和审者分别核对
[Duminil-Copin–Panis v2](https://arxiv.org/html/2404.05700v2)的 MMS、
infrared 和 Theorem 1.3 适用范围，没有仅凭“临界”命名猜测发散速率。
在 \(|z|_\infty\le\lfloor N\rfloor\) 上 \(g_N(z)\ge e^{-3}\)，故
\(\Gamma_N\ge cN^{4/3}\)，得到式 (1) 的最后一步。

极限顺序是先固定有限 \(h,m\)，用前缀正有限能量将两个有限 FK
前缀法及其 KL 送到无限自由态；然后在已经完成的原 history 法上
平均；最后才应用对每个 \(N,m\) 成立的不等式于 \(m(N)\)。
没有交换 growing horizon 与 moving-history 体积极限。

## 5. 本批改变了什么，仍需支付什么

[B22](batch-22.md) 的 cactus 反例针对一般有限图、固定耦合及原 history 格式。
本批把“存在一个线性熵规则”的结论落实到原临界 Z³、完整 Gaussian
及原 \(\nu_N\otimes\rho\otimes\varphi_c\)，因此不能再对所有合法
原 observer 自动套用统一 \(o(m)\) 熵费用。

但对某个适当选取的其他规则证明小熵仍是开放且没有被排除的路线。
还可以直接估计真实 response，保留熵昂贵位置的较小源影响因子。
因为
\[
 q_j=(s_j-r_j)(U_{j,1}-U_{j,0}),
\]
本批只给出第一因子的正下界，没有给第二个 source-weighted
posterior 差相应下界。最大横坐标选出的方格可能远离源权重集中的区域。
因此不能把式 (1) 变成响应下界，更不能由它推出正宏观非高斯证据。
[B23](batch-23.md) 的有限尺度响应下界是另一个已证明结果，不是本批证明的前件。

本批唯一完整主定理独审覆盖最终 **732 LF / 30,948 bytes**，
SHA256 78ecdf12466cf6d76677a9dcd28eaf2e3c477e843b6b046acce16d62d7b6e84c；
审查 **305 LF / 16,076 bytes**，SHA256
b7b7893fb128a23ebcbc8455ecee118e0c8b95c20a72bba17885146d80706580。
作者已全文读取审查并接受，数学程序与诊断重跑均为零。
原题要求的固定纯幂与同一常数、唯一全场与全部矩、非高斯性、
完整 OS/聚类、平滑分离核及全部有限像 Möbius/SCT 仍未闭合。
