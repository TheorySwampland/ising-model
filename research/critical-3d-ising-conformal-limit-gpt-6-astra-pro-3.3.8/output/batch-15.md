# 第十五批：实际轴谱的降温稳定、固定阶尺度导数与逐边响应障碍

Unit：**Ising 3.3.8**。日期：2026-10-12 UTC。
本次接续的初始远端 main 为
[`e2b23524f92a8807ac1993f75d6ca8f174e81fa8`](https://github.com/TheorySwampland/ising-model/commit/e2b23524f92a8807ac1993f75d6ca8f174e81fa8)。
本 unit 在该快照下最后的发布记录仍为 `a8dfbdf5`；旧会话未提交内容不作为输入。

**原始联合命题保持 OPEN。本批获得实际临界／次临界模型之间的定量谱比较，
没有获得临界谱形状的选择、固定幂次、非零振幅或全序列场律。**
与已支付的 Gaussian 源方差比较相比，新 AX 结论落实到 canonical Fourier
轴值本身；新 SJ 把这种比较传递到任意固定阶谱矩和固定温度尺度对数导数。
另一条 ER 路线证明一个原临界耦合上的障碍，排除以完整端点源场乘积为统一
逐边响应下界的尝试。各结论的原模型范围、继承前件和条件分支分别保留。

## 1. 原始问题与当前缺口

[完整题面](../input/problem.md)指定零外场、单位最近邻耦合、三维整数格点上
由自由有限盒取得的临界无限 Gibbs 态。需证明存在同一固定
\(\Delta\in(1/2,1)\)、\(c>0\)，使

\[
 \Phi_a(f)=c\,a^{3-\Delta}\sum_{x\in\mathbb Z^3}\sigma_x f(ax)
 \tag{B15.1}
\]

在**所有正实网格** \(a\downarrow0\) 上，不抽子序列，收敛为一个随机温和分布，
并满足题面规定的强 \(\mathcal S'\) 场律和全部实 Schwartz 混合矩收敛。
同一个极限还必须非高斯，满足完整标量 OS 条件及聚类，具有分离点处光滑的
Schwinger 核、\(S_2(x,y)=|x-y|^{-2\Delta}\)，并对全部允许的有限像 Möbius
变换协变，包括特殊共形变换。方差规范下的紧性、某些 tangent 的性质、
某个标量的极限或条件性 Ward 归约都不能取代这个合取命题。

本次首先完成全部十四个现有 unit 的只读摄取。各 unit 平等，以下表格表示
在固定快照中实际读取到的证明范围，不是以 unit 名称或 PASS 标签排序。
完整阅读范围和来源路径分别保存在
[尺度审计](../msg/audit-scale-batch-15.txt)、
[响应审计](../msg/audit-response-batch-15.txt)、
[几何及基线审计](../msg/audit-geometry-batch-15.txt)。
这些摄取记录没有把全部旧祖先重新认证。

| unit | 固定初始 main 中的有效前沿 | 对原题仍未支付的部分 |
| --- | --- | --- |
| bare 基线 | 方差规范的紧性／矩传递、尺度归约和正源零点比较；弱公理范围内存在规范化周期轨道及慢变振幅障碍。 | 原最近邻 DLR 模型中的有符号尺度漂移原函数；辅助比较场不是原模型反例。 |
| bare-2 | 当前状态已采纳必要条件 \(1/2<\Delta<3/4\)，严格端点排除比其他旧导航中的 \(\le3/4\) 更强；另有规范化 tangent 的若干 OS／Euclidean 性质。 | 必要条件不证明指数存在；全尺度端点上界、固定幂次及完整最终场仍无。 |
| bare-3 | canonical 轴 Stieltjes 谱、原逆协方差热响应；其完整经典场稿在继承径向性等前件下给 Gaussian-or-zero 分支，残数符号未定。 | 本批只采用 HC 已列明的窄谱接口，不把未新审的完整径向性／经典场祖先偷作 AX 前提；零残数分支不选择反常幂次。 |
| defect | 有序铁磁耦合间全部偶阶 labeled Wick remainder 增量，包括重复标签；另有能量／接触场结构。 | 耦合次序不等于物理尺度次序；四个光滑外腿的宏观非接触质量仍无下界。 |
| 3.3.1 | 其自身 ENTRY／计划／output 在本 pin 确为 P51。PRJ 保留原第一流完成、第二流和全部计数，把被截断的真实密度支付到原参考测度。 | 超额 \(E_K\) 未控，局部 clipping 不能推出正捕获或载体消失。其他文件中的 P61 提及不替代此 pin 的实际文件。 |
| 3.3.2 | B104 支付 \(R^{-2}\) 局部有符号能量的增长 heating 窗口；同一原 FK／双流实验的源质量分离；精确尺度漂移的尾 Cauchy 接口。 | 没有原能量衰减率、宏观源质量下界或源伸缩收缩；有界原函数不能代替尾 Cauchy。 |
| 3.3.3 | 实际完整根条件下把响应分到根质量、外部附着及同色不同外簇对；严格记录尺度上的高阶矩有明确选择条件。 | 原四分量／selected posterior 余项仍须控制；衰减的下界证书不能反向上界完整响应。 |
| 3.3.4 | 最新 ENTRY 的 PRT 比旧 README/status 新。原 P 双源 open-path 规范有独立矩证明，继而在同一严格记录集上支付实际附着密度尾。 | 正对数密度不保证有界空隙，亦不保证与指定 Binder-collapse family 相交；不把 Q 规范替换 P。 |
| 3.3.5 | B39 支付实际完整 Gaussian 记录的初始四张量曲率：\(-8T_0\le E'_0\le0\)、\(0\le E''_0\le148T_0\)，六张量平方范数 \(\le64T_0\)。 | Taylor 余项只对固定尺度有效，不是相对 \(T_0(R)\) 的全尺度正时间控制。三次投影下界 CV 已经存在，不能重复声称新支付。 |
| 3.3.6 | B22 的真实正场 susceptibility 加权 current 流给精确非负响应及发散的积分预算。 | 移动 law 不能换作终点 law；仅符号的上界证书在归一化窗口发散，不能给临界振幅上界。发布前新增进展另记摄取。 |
| 3.3.7 | B014 的真正弱 Gaussian plane channel 保留完整 posterior 分母，给 \(I\le t\sum b_z^2\) 和参数 TV 控制。 | 纯幂 plane 阈值另依赖未证 \(E_\Delta/H2\)；普通预测的正量兼容 Gaussian。观测绝对值是 ancillary，能分辨噪声不等于非高斯信息。 |
| **3.3.8** | B14 的正噪声 KL／四阶缺陷／原历史损失接口、能量平方响应预算、可数温度链和 susceptibility 质量逃逸。 | 实际宏观 history 损失与有符号物理尺度响应未闭合；协方差端点和相对信息长度条件仍未支付。 |
| 3.3.9 | B16 的所有正源 first-zero covariance cone 已在自由八顶点均匀立方体、全部 \(J>0\) 上有精确证书；B15 有真实根中心定位。 | 有限自由 cube 不是原临界边缘，也不等于增长尺度的锥估计；中心定位不支付根形状或 Binder 正下界。既有 susceptibility-bias 逃逸不重计。 |
| 3.3.10 | B15 把 SCT 缺口落实到保留的有符号 Gram stress；MH/HV 保留真实 FK prefix、两簇质量与外部反馈。 | M0、固定幂次、非零 Ward 系数及 signed stress 仍无；不能在删去 prefix 概率后把原态估计搬到 wired 条件图。 |

三份审计都区分实际正文、导航报告、审查范围与外部祖先。本批的直接数学前件
主要仍来自本 unit 已保存的 HC/OE；其他 unit 的状态用于去重和选路。

发布前另在 [`2a9b9ecd`](https://github.com/TheorySwampland/ising-model/commit/2a9b9ecdc6beac08f1381fe39676c4357a057a30)
完整摄取 3.3.6 B23 的 SL、HS 及两份独立审查，见
[并发振幅摄取](../msg/concurrent-amplitude-intake-batch-15.md)。原模型新增正
susceptibility amplitude limsup；只有再假设该 limsup 有限，才得到全尺度
两侧 \(R^{3/2}\) 常数界，仍没有 amplitude limit。HS 的固定标量峰谷构造
不具有空间 Ising 实现。该增量与 AX/SJ 互补，不替代其实际冷却条件。
摄取记录中的条件性后置演算仍单独标为待复核，不作为本批新定理或冻结稿前提。

## 2. AX：实际 canonical 轴谱在 HC 窗口内稳定

完整证明：[AX1–AX30](../work/axis-cooling-batch-15.md)。
记 \(\beta=\beta_c-h\)、\(\lambda_N=N^{-2}\)，并固定已付的 canonical 轴代表

\[
 S_\beta(\lambda)=a_\beta+
       \int_{[0,\infty)}\frac{\nu_\beta(dt)}{\lambda+t},
 \qquad S_N=S_c(N^{-2})\longrightarrow\infty.
 \tag{B15.2}
\]

其中 \(a_\beta\ge0\)，正谱的积分条件、factor-one 轴夹逼、bulk infrared
包络及正 Gaussian 方差冷却估计均采用
[HC 的明确输入与结论](../work/homogeneous-cooling-window-batch-13.md)。
主稿和独立复核均不主张新证明这些 primary 祖先。

**B15.A（原模型，全充分大实尺度）。** 存在与 \(N,h\) 无关的常数，使

\[
 \boxed{\left|
  \frac{S_{\beta_c-h}(N^{-2})}{S_c(N^{-2})}-1
       \right|
 \le C\left[(hS_N)^{1/8}+S_N^{-1}\right].}
 \tag{B15.3}
\]

温度在主稿给定的固定正下端点以上。故对任意日程 \(h_N\ge0\)，只要
\(h_NS_N\to0\)，两个实际轴值的比趋于一。该结论在
\(q\in[a,b]\Subset(0,\infty)\) 上对 \(qN^{-2}\) 一致。
不要求日程可微或单调，也不选 dyadic 子序列。

证明的关键是把只在实空间成立的 GKS 顺序，与轴处的谱解析性分开使用。
取真实动量 \(k_N=2\arcsin(1/(2N))e_1\)，以宽度 \(M=N/\eta\) 的格点
Gaussian 源在此动量作调制。归一化 Fourier 包含全部 Poisson aliases，
积分为一。轴夹逼和 Stieltjes 的 \(0\le-\lambda S'/S\le1\) 支付

\[
 |I_\beta-S_\beta(N^{-2})|
     \le C\eta S_\beta(N^{-2})+C.
 \tag{B15.4}
\]

靠近零动量的尾部不能用谱密度上确界；正文直接积分三维可积的
\(|Nk|^{-2}\) 奇性。实空间对 \(G_c-G_\beta\ge0\) 取绝对值，则调制源的
温度差由正 Gaussian 方差差控制，得到

\[
 |I_\beta-I_c|/S_N\le
 C\sqrt{hS_N}\,\eta^{-3}.
 \tag{B15.5}
\]

平衡 \(\eta\) 与 \(\sqrt{hS_N}\eta^{-3}\) 给出 \(\eta=(hS_N)^{1/8}\)。
\(1/8\) 是此比较法的误差模数，**不是临界指数**。加性常数产生的
\(S_N^{-1}\) 明确保留。原逆协方差响应另给单侧更精细的
\(S_{\beta_c-h}/S_c\ge(1+6hS_N)^{-1}\)；整个证明没有断言 Fourier 值随温度单调。

## 3. SJ：固定阶谱矩和尺度对数导数一起转移

完整证明：[SJ1–SJ20](../work/spectral-jet-transfer-batch-15.md)。
令 \(x=\lambda/(\lambda+t)\)，用
\(\nu_\beta(dt)/[S_\beta(\lambda)(\lambda+t)]\) 作概率权重，并把常数项
\(a_\beta/S_\beta(\lambda)\) 放在 \(x=0\)。所得 \(\rho_{\beta,\lambda}\)
满足

\[
 \frac{S_\beta(q\lambda)}{S_\beta(\lambda)}
   =\int_0^1\frac{\rho_{\beta,\lambda}(dx)}{1+(q-1)x},
 \quad
 m_n=\int x^n\,d\rho
   =\frac{(-1)^n\lambda^n S_\beta^{(n)}(\lambda)}{n!S_\beta(\lambda)}.
 \tag{B15.6}
\]

最后一个等式用于 \(n\ge1\)，\(m_0=1\)。潜在的 \(t=0\) 原子放在 \(x=1\)，
没有丢弃任一端点。

**B15.B（定量反演引理）。** 若两个此类概率的 resolvent 在 \([1,2]\) 上
相差至多 \(0<\delta\le e^{-1}\)，那么对每个固定 \(n\ge1\)，

\[
 |m_n-\widetilde m_n|
       \le C_n\delta(1+\log(1/\delta))^{2n}.
 \tag{B15.7}
\]

证明只用实区间的小误差和单独的解析核控制。在 \(q=3/2\) 展开并截断至
\(K\) 阶，值尾为 \(3^{-K}\)，导数尾也逐项支付；Chebyshev 端点插值给
\(K^{2n}\) 的导数成本，最后取 \(K\) 为 \(\log(1/\delta)\) 阶。
没有把实轴上的小误差擅自延伸到复邻域，也没有对一个未控制的误差直接求导。

**B15.C（原模型，全实尺度、固定阶）。** 定义

\[
 \zeta_N=(h_NS_N)^{1/8}+S_N^{-1}\longrightarrow0,
 \qquad D=\lambda\partial_\lambda
       \quad\hbox{（温度固定）}.
\]

AX 在 \([1,2]\) 上的归一化比较与 B15.B 给

\[
 |m_n(\beta_c-h_N,N^{-2})-m_n(c,N^{-2})|
   \le C_n\zeta_N(1+\log(1/\zeta_N))^{2n}.
 \tag{B15.8}
\]

精确递推

\[
 Dm_n=(n+m_1)m_n-(n+1)m_{n+1},
 \qquad D\log S=-m_1
 \tag{B15.9}
\]

因此支付每个固定 \(k\ge1\) 的

\[
 |D^k\log S_{\beta_c-h_N}(N^{-2})-D^k\log S_c(N^{-2})|
  \le C_k\zeta_N(1+\log(1/\zeta_N))^{2k}\longrightarrow0.
 \tag{B15.10}
\]

这也给完整观察尺度谱概率律的弱距离趋零与共同 cluster set。
例如谱弹性 \(\theta=-D\log S=m_1\) 及
\(D\theta=\theta+\theta^2-2m_2\) 都可转移。但没有证明 \(\theta_c\) 自身趋于
某个常数，更没有证明对应的有符号振幅原函数收敛。

须固定 \(n,k\) 后取尺度极限；本文没有证明随阶数增长的一致常数。若
\(N=e^s\)、日程可微且 \(h(s)>0\)（端点严格次临界），实际沿日程的全导数仍为

\[
 \frac{d}{ds}\log S_{\beta_c-h(s)}(e^{-2s})
    =2m_1-h'(s)\partial_\beta\log S_{\beta_c-h(s)}(e^{-2s}).
 \tag{B15.11}
\]

第二项不由 B15.10 支付。轴谱与正 Gaussian 方差仅可比；本批没有将两者的
对数导数当作相等。

## 4. 两种谱偏置：保持的观察谱与逃逸的 susceptibility 谱

把上节 \(x\) 换成 \(y=1-x=t/(\lambda+t)\)，记观察概率为 \(\mu\)。严格
次临界时 \(\chi_\beta=S_\beta(0)<\infty\)，另一概率 \(\pi\) 由
\(\nu_\beta(dt)/(\chi_\beta t)\) 及相应常数项组成。两者满足精确关系

\[
 r=\frac{S_\beta(\lambda)}{\chi_\beta}=\int y\,d\pi,
 \qquad d\mu=\frac{y}{r}\,d\pi.
 \tag{B15.12}
\]

常数项在 \(y=1\) 的质量也满足该式。设

\[
 b_N=2\frac{S_c(2N^{-2})}{S_c(N^{-2})}-1
       =\int\frac{y}{2-y}\,d\mu_c\in[0,1],
 \quad b_u=\frac{u}{2-u},
 \quad q_N=\left[\frac{b_N-C\zeta_N-b_u}{1-b_u}\right]_+.
\]

对固定 \(u\in(0,1)\)，AX 得

\[
 \mu_{\beta_c-h_N}(y\ge u)\ge q_N,
 \qquad r q_N\le\pi_{\beta_c-h_N}(y\ge u)\le r/u.
 \tag{B15.13}
\]

已付的 \(\chi_{\beta_c-h}\ge1/(6h)\) 给
\(r\le6h_NS_N(1+O(\zeta_N))\to0\)。这与既有 susceptibility-bias
逃逸相容；本批新增的是实际观察谱的定量保留、精确换测度关系和下述条件性
稀有尾／熵约束，不重新声称旧逃逸结论。

\[
 D(\mu\Vert\pi)=-\log r+\int\log y\,d\mu\le\log(1/r),
 \qquad
 D(\mu\Vert\pi)\ge q_N\log(u/r)-\log2\quad(r<u).
 \tag{B15.14}
\]

固定次临界参数下这是真正有限 KL；\(y|\log y|\le1/e\) 支付负部。
只有当实际临界形状指标 \(b_N\) 在相应无界尺度族上有正下界时，才可固定
\(u\) 取得 \(q_N\) 正下界，以及 \(\log(1/(h_NS_N))\) 阶的熵下界。
这个谱形状输入仍未对原全尺度族证明。不能把条件性稀有尾下界写成无条件。

## 5. ER：完整端点场乘积不能提供统一逐边下界

完整证明：[ER1–ER19](../work/edge-response-obstruction-batch-15.md)。
从两个原本分离的零场图，用耦合 \(J\) 的一条桥相连。令 \(a,b>0\) 为
两侧在删桥状态中的源响应，\(t=\tanh J\)。真实源方差恢复量和全图端点响应为

\[
 \Delta V=2tab,\quad F_u=a+tb,\quad F_v=ta+b,
 \quad \partial_JV=2(1-t^2)ab.
 \tag{B15.15}
\]

因此

\[
 \frac{\Delta V}{F_uF_v}
   =\frac{2t}{t(a/b+b/a)+1+t^2}.
 \tag{B15.16}
\]

两侧 cavity 源质量失衡时，这个比值可趋零。正文进一步把失衡落实到原临界
立方格点和原正 Gaussian 源 \(w_N(x)=e^{-|x|^2/N^2}\)：取 \(u=e_1\)、
\(v=0\)，只删掉 \(u\) 除 \(uv\) 外的五条近邻键，使它成为 leaf。
删掉第六条桥后 \(a=w_N(u)\to1\)，而另一侧响应 \(b_N\to\infty\)。

后一个事实没有假定删点模型仍临界。证明在固定盒
\(\{-2,\ldots,2\}^3\setminus\{u\}\) 上选 123 条边的树，用 FK 的条件开边
概率下界 \(\tanh\beta_c\) 得到

\[
 G_D(v,x)\ge(\tanh\beta_c)^{123}G_c(v,x)
 \quad\text{（固定盒外）}.
 \tag{B15.17}
\]

原临界 susceptibility 发散遂支付 \(b_N\to\infty\)，继而
\(\Delta V/(F_uF_v)\to0\) 和同样的耦合导数比值趋零。
有限自由立方盒中的一列真实反例也由正文支付；任何共同标量场规范都不改变比值。

另一个有限近邻路径证明：长 \(n\) 的链上删除连接的方差损失为
\(\tanh^n\beta_c\) 阶，而普通一致椭圆电导为 \(1/n\) 阶，因此该电导的
任何固定正幂都不能给这种损失的统一正下界。该结果针对普通电导替代，
没有否定其他 unit 已保留连接重叠结构的 reliability 公式。

场论含义是：两个完整端点的线性响应可能由同一大侧馈入，它们的乘积并不
表示两个相互独立的大侧都被桥耦合。本批保留的正确对象是两侧 cavity
响应乘积及其实际 history 权重。

**范围界限：**上述五条删边是确定图构型。正文没有证明它在原查询 history
prior 中具有宏观概率，没有断言正确 history 平均后的响应下界失败，也没有
由这个反例证明 Binder collapse 或否定非高斯目标。

## 6. 停止的相对曲率尝试

[RC 记录](../msg/relative-curvature-attempt-batch-15.md)先去重：3.3.5 的 CV
已经支付真正三次投影下界，初始源适配和单自旋生成元障碍也不是本批新成果。
随后构造八自旋、八体相互作用的辅助模型：源边缘仍是标量 Lee–Yang 的
Rademacher，某些初始四／六张量全为零，但观察其他七个自旋后实际四张量能量
在正时间严格为正，首项为 \(210r^2t^4\)。

这说明只用一源 Lee–Yang 性、初始张量与简单观测算子上界，不能支付一般
后验四张量能量的相对持续控制。辅助模型不是 pair Ising，失败的正是需要的
mixed signed-field DSS 控制；观测权重也不是原问题的 \(q=w/\lambda\)。
所以它是限定推理所需前件的失败记录，不是三维最近邻 Ising 的反例，亦不
作为 AX、SJ 或 ER 的前提。

## 7. 证明形成、独立检查与接续

| 稿件 | 形成身份 | 完整非作者检查 | 接受范围 |
| --- | --- | --- | --- |
| AX | audit_geometry 提出轴分辨及两种谱偏置路线；其后形成线程中断。Lacia/root 完成冻结证明。 | [audit_response 的 AX1–AX30 全文审查](../msg/review-axis-cooling-batch-15.md)；PASS，无修改要求。 | 原实际模型的 AX 新推导；HC/OE 及其 primary 祖先仍按明确继承范围。 |
| SJ | Lacia/root。 | [audit_scale 的 SJ 全文审查](../msg/review-spectral-jet-transfer-batch-15.md)；PASS，无修改要求。 | 固定阶实区间反演及采用 AX 后的实际谱导数转移；不增加 AX 审查票。 |
| ER | audit_scale；root 只给路线问题，未形成其 leaf／固定树证明。 | [Lacia/root 的 ER 全文审查](../msg/review-edge-response-obstruction-batch-15.md)；PASS，无修改要求。 | 桥公式、原临界耦合的删边图障碍和有限路径；不扩展到 natural-history 概率。 |

Lacia/root 完整读取 AX、SJ 的非作者审查后接受两份冻结稿；ER 作者完整读取
其审查后接受，并重新核对冻结哈希。作者接收不新增独立票。
[来源账本](../input/batch-15-source-ledger.json)保存精确正文／审查身份与读取边界。
数值模拟和旧数学 checker 重跑均为零；RC 路线有一次单自旋有理多项式诊断，
只用于已知生成元障碍的去重，不作为原模型新定理证据。
解析证明检查与发布路径／blob 核对分开。

接续的两个实际问题更明确了：

1. **尺度选择。** AX/SJ 支付了在可控冷却窗口中观察谱及其固定阶导数的转移。
   下一步需原模型的机制使临界 \(\theta\) 稳定，并进一步支付固定振幅所需的
   有符号尾积分。单独的 \(\theta\) 有界、有限阶导数有界或谱紧性都不够。
2. **宏观非高斯响应。** ER 排除了完整端点响应乘积的图上一致下界。
   有希望的对象是原 history prior 下、保留 prefix 概率的两侧 cavity
   质量和平衡事件，或其等价的真实四点响应。计数大、单侧质量大和普通电导
   都不能自行支付这一步。

即使完成其中一项，仍须分别支付归一化、全场跨尺度唯一性、非高斯见证及
完整 OS／SCT／有限 Möbius 的剩余条件。本批没有把这些任务压缩为一个已经
解决的“谱极限”结论。
