# 第六批模型、接口与量词装配审查

日期：2026-10-09，Asia/Shanghai。Unit Ising 3.3.10。
范围审查者：/root/trace_conformal。

**最终状态：通过。第六批报告、四条已审数学接口、接续索引、open-estimate §12
及来源清单已完成装配读回；没有尚待处理的数学范围修订。**
本次结论是所列成果的范围与接续记录通过审查，不是原题联合命题已经证明。

## 1. 审查对象与独立性范围

本次完整阅读：

- [output/batch-06.md](../output/batch-06.md)；
- SB1–SB26 主稿 [shear-spectral-boundary.md](../work/shear-spectral-boundary.md)
  与 [非作者独审](../work/review-shear-spectral-boundary.md)；
- RT1–RT32 主稿 [retained-transport-response.md](../work/retained-transport-response.md)
  与 [非作者独审](../work/review-retained-transport-response.md)；
- CW1–CW33 主稿及 root 的完整非作者复核，先前已读回；
- FT1–FT29 主稿及修订后的范围，先前已完成
  [非作者独审](../work/review-finite-conformal-transport.md)；
- 装配后的 [README](../README.md)、[ENTRY](../ENTRY.md)、
  [open-estimate](../work/open-estimate.md) 的 §11.1 原句及更正、完整 §12，
  和完整 [batch06-source.json](../input/batch06-source.json)。

本次不重做旧定理证明，不重跑有限检查。其目的在于确认各稿已经批准的
结论在报告、导航和下一步估计中没有被放大或错误组合。

审查者是 CW 作者，因此这份整合记录不构成 CW 的第二次独立证明；
CW 的实质非作者审查是 root 所写的 review。FT 的有限时间与密度证明
由本审查者另行独审，双方共享 M/K stencil 的事实已经明确记录。
SB 与 RT 分别由对方作者完成实质独审；审查角色的交叉不形成证明循环。

## 2. 原模型、归一化和矩前提

四条分支的状态始终是原题指定的零场、单位 NN 耦合、临界自由态 μ，
其实际 odd marginal ν，或由 μ 精确构造的 HS 联合律。没有使用另一种
universality class、不同临界参数、Gaussian-record posterior 或
人为指定的连续固定点替代原模型。

所有源比较继续使用
\[
 b_a=c a^{3-\Delta},\qquad c>0,\qquad \tfrac12<\Delta<1.
\]
这里 c、Delta 的存在与非退化归一化仍是题面结论，不能因为某个误差
在这个窗口消失便说该归一化已经建立。Xi 的系数 2 是 odd 子格密度
补偿，与应力 Z_T 或归一化 c 的选取不同。

报告中的 M 通过前批的一个固定正 bump 二阶矩前提供应全部固定 Schwartz
moments 和连续半范数控制。完整多项式转换仍使用这个实际矩条件。
特征源、有限 Lp **差**、source-energy 与 SB 的 OS 源估计无需 M；
它们均不单独证明原场的目标矩有界。

FT1 的统一 Gaussian-factor 误差以及 retained 原桥的统一比较保留
b_a^2 a^{-3}<=C_0 的条件；原 retained 主稿另有 |b_a|<=1。
目标区间在充分小 mesh 自动满足这些条件。这里没有将任意 fixed Delta
下的 exact matrix construction 与所有 Delta 下同样趋零的误差混为一谈。

## 3. CW 与 FT 的共同 stencil 和不同义务

CW 的 tensor 始终是相同的 Q^0，实际 vertex/plaquette centers 和
完整对称收缩的 off-diagonal 因子二都被保留，没有额外 a^3。

一般紧支 v 对应的 M 是 skew 但通常不是 row-zero。
[M,B] 的局部 diagonal 2 beta M1 与 spin-square 常数配对，不能逐点删除。
CW 的 diagonal O(a^4) 校正使 scalar raw error 直接为 L-infinity O(a)，
其余 pointwise tracefree error 由旧 D11 得 L2 O(sqrt(a))。
报告没有从此推出一般 order-one scalar trace 的方差界。

实际 trace 的平方差矩阵、小源腿和 Gaussian deconvolution 只是在
**原 trace 插入的两个代表之间**支付误差。NN thermal insertion、
distance-two trace Theta 与 flip score W 仍是不同实际算符。
报告没有把其中任何一个单独置零。

\[
 \kappa=\tfrac32-\Delta,\qquad K=M-\kappa D
\]
在 CW 和 FT 中相同。源转置使用
\[
 P_s=B L_s^T C=B e^{-s(M+\kappa D)}C.
\]
CW 的 full-potential/Weyl 组合产生
v.grad+(3-Delta)omega；FT 的有限 source pullback 是这一生成元的负指数。
这两个符号相容，并非把 potential 与完整 density score 混作同一个量。

CW 的任意 compact v Ward 接口包含
\[
 Z T^0({\cal C}(v))+i\Phi(L_v^\Delta f).
\]
FT 对任意 compact v 只证明其有限响应比较。只有在 probe 的全部轨迹邻域
确实实现题面 similarity/SCT 的情况下，FT29 才提出无补偿有限不变性的
待证条件。报告明确保留这个区别，没有新增一般 diffeomorphism
不变性的错误目标。

CW 中 E^a[v] 在真实 SCT stencil 内区精确为零、以及 FT 的两段参数
避极点构造，都只支付几何和源一致性。它们不使 gluing stress 或正
RN 的弱响应自动消失，也没有把点态的 infinitesimal vanishing
直接积分成 finite invariance。

## 4. 三个确定协方差量不能互换

本批使用两类不同的桥，有限辅助输运还改变第一类桥的源：

1. 原 Gaussian lift：
   \(q_a^G(f,f)=b_a^2 f_a^TCf_a\)。
2. 有限输运后的原 Gaussian：
   \(q_{a,s}(f,f)=b_a^2(P_s f_a)^TC(P_s f_a)\)。
3. 原 retained Bernoulli 噪声的确定平均：
   \(\bar q_a(f,f)=b_a^2\sum_E\mu(1-m_x^2)f(ax)^2\)。

报告和主稿均保留相应 exponential factor，未以它们趋零为理由，
乘上一个未知大小的 raw stress response 后直接删除。
q_s 与 q^G 的差只在 FT26 的准确减法之后，利用特征函数模长至多一和
明确的 normalization bound 支付。bar q 不是另选的连续场 covariance。

固定 auxiliary polynomial hierarchy 使用指定的 Gaussian normal product。
RT 对已经线性的 Xi 做实际有限置换时，其直接 polynomial 恒等式无需
额外 Gaussian 正规序；但与 RW 原 hierarchy 接通时原确定 contractions
仍需保留。报告没有通过混用这两个场表示删除未知低阶 raw tensor 响应。

## 5. RT 的实际增量与不能扩大之处

RT 的 r(g) 是原 odd record 中的 spin-odd local residue。其
sub-Gaussian 上界来自原 signed-source energy；严格 L2 下界来自
108 个偶 cosets 中的真实条件独立三点块、唯一三次 Walsh coefficient
及有限能量。这个下界不是临界 spin 或 stress 的 mass gap，也不产生
目标非 Gaussian 场结论。

Psi-Xi、Phi-Xi 的固定 Lp 差趋零，与非零 f 的 Psi-Xi 严格 L2 阶相容。
报告没有把后者写成该误差的 CLT 或尺度极限。
奇子格 indicator 是 rough mask，RT 已补明原 SD11–SD12 的 rough
source envelope；没有把 1_O f 宣布为 uniformly smooth source。

Scalar Ward 外腿的 RT16 对重叠 probes 可用，并允许 bounded retained
multiplier。该范围不能包含一个 raw tensor 当作 bounded multiplier。
真正 raw shear 的 RT19 另要求：

- 只含原 Q^0 的 off-diagonal 分量；
- 一个 coordinate plane 将全部 stress 与全部 scalar probes 分离，
  留固定正物理 gap；
- 以完整四端点及 Psi 的 NN collar 检查支撑；
- H 只依赖 probe 同侧的 odd spins。

报告 B6.15 保留了这些限定，没有用它替换完整重叠 CW30/RW30 的相位，
也没有附加未证明的 diagonal OS contraction。
使用的是原 μ 的一个 OS Hilbert 空间；保留态 ν 没有被赋予未经证明的
新反射正性。

真实 odd square 的步长是 2a，循环涉及二十个偶 log-cosh stars 和
五十三点 odd halo。分母 8a^2=2(2a)^2、完整正 RN 的两个方向、
四个 odd cosets 及 Xi 的因子二均保持。它与原两色 loop 相等的是
宏观 scalar characteristic transport，不是逐配置相同得分，
更不是与 -Z_T times predicted tensor 已经匹配。

Flat Psi 的两缺陷变化是真实 local O(|b|) obstruction。
报告只用它排除逐循环 O(|b|a) 的错误 conservative shortcut，没有把
局部 witness 外推成宏观 Ward 消失的反例。

## 6. SB 的新结论准确修正了旧导航要求

SB 使用同一个 q12、同一个 ordinary transverse cross-form 和已经
在原态证明的 cubic axis mass。正侧 reflected form 的距离是
n+m-tau，其中 site tau=0、bond tau=1。全部短 lag、边界初跳和
有限源终跳都保留；c0 因严格正侧分离不进入。

Hankel–Schur 再加零边界 Hardy 界给出全有限 signed/complex profile
的实际 coordinate OS Dirichlet 与边界权重估计。报告没有将它扩大成：

- ordinary Fourier multiplier 的无 logarithm 二次模；
- 对角 E_g sector 的同级 OS 界；
- raw smooth body 的 O(1) 平方范数；
- 未在普通 L2 中定义的无限自旋和；
- sharp p=0 的实际 OS 向量。

SB 的 converse 先固定 normal R、再令横向宽度无穷，并在安全正尾
起点以上使用正测度；报告据此称 cubic mass 与该全 profile
OS 接口等价，保留 cross-form 和规范正尾的背景假设。
这没有把一个任意 RP 模型自动纳入同一谱框架。

同一固定 coordinate OS 空间内的三项 Cauchy-Schwarz 合并整个
off-diagonal sector是有效的；它不补足对角 sector。
RT18 原先只需要第五批 ST 的 fixed smooth positive-gap bound，
所以 RT 的证明不依赖 SB。SB 与 RT 可以组合扩大可使用的源形状，
但不存在相互前提。

报告准确承认旧 open-estimate §11.1 把 finite inverse-third moment
列作一般 OS Dirichlet 必要前置的判断过强。更正的证据是 SB 的新
Hankel–Hardy 证明和 converse，不是否认旧 C12 的 ordinary modulus
等价。正 Poisson mixture 仅为 scalar 校准，不是原 Ising 全 tensor
谱的构造或原题反例。Raw body 预算仍然 O(R)。

## 7. 统一未闭合估计与全题边界

报告始终将同一个有限非零 Z_T 对全部 v、h 和 probes 统一，视为
尚未证明的实际结论。没有逐源拟合 Z、用 conditional projection
宣告应力消失、或把保概率归一化当成 weak conformal neutrality。

一般 compressible Ward、canonical divergence、trace/contact 的同一
代表匹配、signed SCT gluing，以及适当 changed-law/integration
控制仍有独立义务。SB 的源范数界和 RT 的分离 phase 替换没有提供
包围探针的整个 shell 的自动消失因子。

四条分支均未改变原题完整量词：同一个固定 c、Delta；全实 a->0 的
S' 法律与全部 Schwartz 混合矩；非零非 Gaussian；scalar OS 含聚类；
分离点光滑核；规范 S2；所有 finite-admissible Möbius 尤其 SCT。
报告导语、分支表与结尾均保留未解决状态。

## 8. 接续索引与来源清单的最终读回

README 的当前第六批入口、ENTRY 的最新导航以及 open-estimate §12
都使用同一原模型和固定纯幂量词，清楚保留同一个有限非零 Z_T 未证、
一般微分同胚有应力响应、仅实际共形作用的无补偿弱中性待证。
完整应变的一致性没有被扩大成 scalar susceptibility，
正确 finite RN 没有被写成保律或密度趋一，两个原始确定噪声因子也未合并。

README 的第五批明确标为历史，后附第六批和 §12 优先的说明。
历史逆三次 logarithm 的任务条目因此不覆盖最新已证全 profile OS 范围。
root 还依本次建议把历史链接的“最新未闭合估计第 11 节”改成
“第五批未闭合估计第 11 节”，把该段“现在最具体”改成
“第五批当时最具体”；两处已读回。这是导航时态的澄清，不改变旧公式。
open-estimate §11.1 保留原过强句，并在原句之后明确撤回其必要前置判断；
§12.1 又说明旧 ordinary Fourier 等价仍正确。这里记录了真实失败与
新证据，没有把原文字错误改写成读者误解。

特别核对了新增整合式 (12.8)。令 S 为任意有限 off-diagonal coefficient
arrays 在 Q^0 实际各分量中心的收缩，完整自旋端点在负侧；全部 probes、
Psi 的 NN collar 和 H 所用 odd record 在正侧，并满足 (12.7) 的固定正
物理间隙。由于相位及 H 是 odd-record 可测，条件期望先给
\[
 \nu[\widehat S H(e^{i\Psi(f)}-e^{i\Xi(f)})]
 =\mu[S H(e^{i\Psi(f)}-e^{i\Xi(f)})].
\]
在原 μ 的同一个 OS 空间中，SB 的整个 off-diagonal 范数界与
RT 的 ordinary L2 相位差相乘，恰给
\[
 \left|\nu[\widehat S H(e^{i\Psi(f)}-e^{i\Xi(f)})]\right|
 \le C_f |b_a|a^{-3/2}
       \left(\sum_{i<j}D(E^a_{ij})\right)^{1/2}.
\]
H 的模长上界为一；没有把 raw S 放进这个 bounded multiplier。
这里也不需要 Π 的 OS 收缩性，且不能删掉两侧完整支撑条件。
(12.8) 没有覆盖 overlap、diagonal tensor 或任意两侧记录。
RT 的原证明只用先前 ST smooth-body 界；这项推广在 SB 与 RT 各自通过后
才作装配，不造成证明循环。

来源 JSON 已逐项读回。它区分本批全文审查、指定完整命题/证明段落读取、
仅初节筛查和前批完整审计链，未把 3.3.9/3.3.7 的初节筛查写成采用。
旧 instruction 的 ENTRY blob 是开始读取的 baseline 记录，与本批后来追加
接续导航的 ENTRY 不是同一版本；输入完整题面及 input/README 保持不变。
CW/FT 共享 stencil 的 nonblind nonauthor 范围、RT/SB 的非循环依赖、
本记录不构成 CW 第二次独立证明，均与实际分工一致。

清单保存四份新主稿、四份非作者独审、四份 handoff 和两组新增 checker
及其结果的固定 Git blobs。root 已一次完成该 16 份证据与 21 份旧来源
的本地装配核对；本范围审查读取清单和成果，不重复运行数学 checker，
也不把 root 的装配核对记作本审查者另一次独立数学验证。
发表父提交、远端并发保全和最终推送由 root 的发布记录另行负责。

最终接续允许采用本批明确已证的 CW、FT、RT、SB 接口；需要继续研究的
是同一个实际 Ward 整项的有符号消失与统一非零幅度，或真实共形轨迹上
有限 RN 的弱响应中性。完整原题仍未证明，也没有得到针对其确切模型的
严格反例。

