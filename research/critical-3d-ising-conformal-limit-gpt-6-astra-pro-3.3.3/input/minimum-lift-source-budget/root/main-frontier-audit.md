# 固定 main 的 research 前沿审计

## 结论和证据身份

在固定提交 `10ca00b79a25321da9d5e850f9a72963e11e7dde` 内，没有发现原始三维 Ising 题面已经闭合的证据。各 unit 的题面一致，仍要求实际临界、零场、单位最近邻耦合、自由态的 Z³ 自旋场，以一个固定正归一化常数及一个固定 Δ∈(1/2,1)，沿全部正实网格尺度收敛为唯一非平凡 S′ 概率律，具有全部实 Schwartz 混合矩、OS 与聚类、至少一个非高斯探针、光滑分离点核及精确二点归一化，以及全部有限像 Möbius 映射的共形协变。分布空间、极限顺序、固定常数和 SCT 量词没有在本审计中降低。

本轮最实质的变化是：Ising3 把实际经典归一化场收敛压到一个未知 Coulomb 振幅 A_c 的 Gaussian-or-zero 分叉；3.3.8 为真实离散观测支付了对数尺度可积的观测误差；3.3.9 构造了保留原始场的周期七 trace/coarse-observable 等价；3.3.10 将实际稀疏耦合改变量对所有固定矩的影响改进到线性剂量。它们各自留下明确的主接口，并非原题完成声明。正文与报告的证明地位在后文分别标明。

实际 GitHub connector 身份为 `yuriever`，用户 ID `104705457`。实际 GET 验证 commit.tree 为 `dce9b31c7e52c37200c94aae4aab04c14392272c`，research tree 为 `9c262d70b2eca293f485fe300b065ab24d3215f1`；父提交为 `56b43ac67bedecb4619685b9d856906b333f6c62`。提交时间是 2026-10-11 21:54:37 UTC，message 为 “Ising 3: constrain Coulomb thermal and boundary responses”。Ising3 文内的 2026-10-12 日期位于这个固定对象之内，不被当作后来 live main 的证据。

完整 GET、文件 blob SHA、各文件完整/选读范围和目录树身份见同目录 `audit-sources.json`。根 AGENTS.md 最先完整读取，blob `0f0b092d419aeb62b1cccce22a8c66929b38e05a`。本轮没有读 AGENTS2 内容或 Forum bodies，没有发外部消息，没有仓库修改，没有执行收到的 helpers，也没有执行 Python。允许的新记录目录在初始检查时不存在，随后为本审计新建；未访问其他本地旧包。

## 14 个平等 unit 的目标、当前可见成果及未付接口

所有 unit 的根题面都已核对。7 个不同 input/problem.md blob 的核心数学题面去除排版空白后相同；不同的是进入路线与额外精度说明。下表中“最新”指固定树中本轮实际定位和读取的现有前沿，非宣称已读每个历史证明。3.3.3 的详细 IC/B135/B136 由 root 及另两路审计负责。

| Unit | 初始切入方向 | 当前可见实质成果 | 仍未支付的接口 |
|---|---|---|---|
| 原 critical-3d-ising-conformal-limit | 完整临界非高斯共形场 | own-variance 紧性、条件式 law→全部矩归约、Euclidean tangent 及分离点结构；最新选读保留 source-observation likelihood 和带符号响应障碍 | 固定纯幂振幅、唯一全网格 law、非高斯、SCT；不能把任一 tangent 当原题 field |
| Ising2（-2） | 独立完整题面路线 | adopted normalized tangents 的 Euclidean/RP/clustering；平面源负矩/尾界、全平面线性 erasure、带符号反射范数改进；状态记录必要 Δ<3/4 | 非线性 bulk-plane density/UI、带符号尺度累积与 O(1) 原应力；Δ<3/4 的完整祖先证明本轮未重审 |
| Ising3（-3） | 独立完整题面，当前 native/Coulomb | 实际 covariance 的全族热端点、轴 Stieltjes 原子、全实尺度经典 Coulomb covariance 和 Gaussian-or-zero field；最新条件热/边界约束 | A_c 的正负、原始 native capacity 宏观正概率、自由删图的反向边界比较；A_c=0 不给 anomalous 纯幂 |
| Defect | twist line、signed sheet、defect-to-bulk | 最新全阶 Wick increment 单调比较，真实无限平面加权 majority-root 有限 cost，以及实际 source-law transfer 范围反例 | 宏观 nonlinear response、实际 clipped entropy/attachment 和固定比例正平均；twist 结构不等于 bulk SCT |
| 3.3.1（无版本后缀 gpt-6-astra-pro） | 完整题面，NS/current 与平面信息 | ENTRY 停在 P51；同一现行报告实际追加至 P55。完整同-current 早期 query-count fee 可小，晚 clock 尾 ≤2160/B² | 中段 k≥J_R 且 A_k≤Bλ_R；query count 与 clock 不能交换。P56 候选停止，未变成新定理 |
| 3.3.2 | 完整题面，source/current/response | batch99：真实 physical source 的 regional odd ghost count 零点控制；OIA actual aggregation 上界；ZCC 精确 exterior-normalizer identity | 必須有固定正的 integrated odd aggregation 或 exterior loss；计数非泊松判据尚无正下界，空间点仍依赖 |
| 3.3.3 | 实际 source/current、IIC、meeting 到原题 | ENTRY IC，以及并存 B135/B136 是 root 本轮主审对象 | 本子审计未重审其正文；不得由 IC/PASS 推出 typical physical roots、vacuum 代价、原题唯一/非高斯/SCT |
| 3.3.4 | even fusion、native cross-scale、四阶非消失 | batch44 AC-v2：真实原 prior completion 下，固定绝对早 clock 全实尺度消失；慢增 h_R=o(m_R) 也可 | 目标 Lλ_R clock 的中段仍缺；m_R 无可用速率，根源 λ 定义须用 v2 更正，不能用 V/Σw 替换 |
| 3.3.5 | anisotropic metric、stress/Ward、contact | batch37 NH：actual observation Hessian/time budget 与全四阶 tensor 有绝对预算；AO 精确小图反例排除某种全时间 source-order 单调 | 预算不含目标相对因子 J3(R)；小图反例不反证原 Z³ 临界目标，stress/Ward 正幅度仍缺 |
| 3.3.6 | Defect successor，source cluster 与 critical response | batch18 NR：真实 free retained domains 的联合 source/slope certificate；VA 更好的 double-vacuum completion 与精确两类损失分解 | 真实固定比例 positive average；Q 在删域上可能携 odd sources，不能换 free vacuum。cactus inverse-M 结果未覆盖 cubic |
| 3.3.7 | distant/cross-domain methods | batch010 全配置 Gaussian-detector 比较；近临界有限自由盒在 δ_N N²→0 时向原 normalized field 转移；在 H2 下平面线性 trace 极限/残差 | H2 本身是未付的全实纯幂二点假设；nonlinear plane observation sufficiency 未知，非零残差不单独证明非高斯 |
| 3.3.8 | 固定纯幂、cross-scale 与全族唯一性 | batch11 DI 真实整数查询校正 score 与固定正噪声 physical Fisher 对齐，误差沿 log scale 可积；SB/PF/GD 辅助范围明确 | 实际信息长度积分、带符号 amplitude primitive、联合 Schwartz family；四 current 的 added vacua 与典型宏观根分离仍缺 |
| 3.3.9 | Lee–Yang、complex/real magnetic response、独立 NG | batch12 OSG/SFR 实际奇点、奇约束核；PD 周期七抽稀，真实 trace 显式指数可和 potential，同候选场在 S′/Lp 下等价；LSD 精确编码障碍 | 正非泊松/四阶余量；trace 长程临界性仍在，Ψ 非线性且不自动 Lee–Yang；微观回归大范数不等于宏观 NG |
| 3.3.10 | 原格点到完整共形，尤其 SCT/stress/virial | batch11 MD 全固定矩/特征函数线性稀疏剂量；EX 实际 parity-history free-vacuum completion；SK 改进完整源 SCT shell 到 a^-1/2 R^1/2 | M0 原纯幂方差上界、共同非零 Z_T、signed stress matching 和 SCT 环带相消；a^-1/2 仍发散 |

对应直接读取：[原 unit 状态](https://github.com/TheorySwampland/ising-model/blob/10ca00b79a25321da9d5e850f9a72963e11e7dde/research/critical-3d-ising-conformal-limit/output/status.md)、[Ising2 状态](https://github.com/TheorySwampland/ising-model/blob/10ca00b79a25321da9d5e850f9a72963e11e7dde/research/critical-3d-ising-conformal-limit-2/output/status.md)、[Ising3 最新状态](https://github.com/TheorySwampland/ising-model/blob/10ca00b79a25321da9d5e850f9a72963e11e7dde/research/critical-3d-ising-conformal-limit-3/output/status.md)、[Defect 状态](https://github.com/TheorySwampland/ising-model/blob/10ca00b79a25321da9d5e850f9a72963e11e7dde/research/critical-3d-ising-conformal-limit-defect/output/status.md)、[3.3.1 P55 报告](https://github.com/TheorySwampland/ising-model/blob/10ca00b79a25321da9d5e850f9a72963e11e7dde/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/output/ns-path-retention-and-projected-attachment-2026-10-09.md)、[3.3.2 batch99](https://github.com/TheorySwampland/ising-model/blob/10ca00b79a25321da9d5e850f9a72963e11e7dde/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/output/batch99-report.md)、[3.3.4 batch44](https://github.com/TheorySwampland/ising-model/blob/10ca00b79a25321da9d5e850f9a72963e11e7dde/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/output/batch-44.md)、[3.3.5 batch37](https://github.com/TheorySwampland/ising-model/blob/10ca00b79a25321da9d5e850f9a72963e11e7dde/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/output/batch-37.md)、[3.3.6 batch18](https://github.com/TheorySwampland/ising-model/blob/10ca00b79a25321da9d5e850f9a72963e11e7dde/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/output/batch-18.md)、[3.3.7 batch010](https://github.com/TheorySwampland/ising-model/blob/10ca00b79a25321da9d5e850f9a72963e11e7dde/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/output/batch-010.md)、[3.3.8 batch11](https://github.com/TheorySwampland/ising-model/blob/10ca00b79a25321da9d5e850f9a72963e11e7dde/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/output/batch-11.md)、[3.3.9 batch12](https://github.com/TheorySwampland/ising-model/blob/10ca00b79a25321da9d5e850f9a72963e11e7dde/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/output/batch-12.md)、[3.3.10 batch11](https://github.com/TheorySwampland/ising-model/blob/10ca00b79a25321da9d5e850f9a72963e11e7dde/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/output/batch-11.md)。

## Ising3 Coulomb 路线：最重要的新逻辑分叉

### 本轮全文检查的实际证明链

在 [native momentum 正文](https://github.com/TheorySwampland/ising-model/blob/10ca00b79a25321da9d5e850f9a72963e11e7dde/research/critical-3d-ising-conformal-limit-3/work/native-momentum-response.md)、[classical field 正文](https://github.com/TheorySwampland/ising-model/blob/10ca00b79a25321da9d5e850f9a72963e11e7dde/research/critical-3d-ising-conformal-limit-3/work/classical-field-limit.md)、[native scale comparison 正文](https://github.com/TheorySwampland/ising-model/blob/10ca00b79a25321da9d5e850f9a72963e11e7dde/research/critical-3d-ising-conformal-limit-3/work/native-scale-comparison.md) 与 [Coulomb geometry 正文](https://github.com/TheorySwampland/ising-model/blob/10ca00b79a25321da9d5e850f9a72963e11e7dde/research/critical-3d-ising-conformal-limit-3/work/native-coulomb-geometry.md) 中，本轮阅读了完整正文，并逐段检查推导所用的对象和条件。它们不是“因为 review 说 PASS”而被当作结论。

1. DSS 在任意真实 signed field 下给每一对自旋的 covariance 不大于零场。对任意标量方向 h=tr 在 t=0 求二阶，得到矩阵 -κ4(σx,σy,σu,σv) 对标记 (u,v) 的二次型非负。这是协方差最大值的 Hessian 论证，不是把逐项非负误升格为 Loewner。相关 [DSS/四阶矩阵证明](https://github.com/TheorySwampland/ising-model/blob/10ca00b79a25321da9d5e850f9a72963e11e7dde/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/fourth-cumulant-matrix-and-field-comparison.md) 本轮读了第 1–118 行；DSS 外部原论文未独立重新打开。
2. 实际 thermal derivative 具有 ∂β ĝβ(k)=Â(k)ĝβ(k)²−T̂β(k)，其中 T̂≥0。于是 ∂β[1/ĝβ(k)+βÂ(k)]≥0。有限能量下界与三维可积 IR 上界给所有 k≠0 的点值 thermal limit，及 L¹ 极限，而非任意 a.e. representative。
3. site/bond transfer 给轴函数 S_c(λ)=a_c+∫ν_c(dt)/(λ+t)，并由 Stieltjes transform 唯一性获得热端点全族收敛。L_c=lim λS_c(λ)=ν_c({0})≥0。实际 Fourier sandwich 与继承的“每个 covariance tangent 都径向”合用，才把各 tangent 锁为 L_c/|k|²。cubic symmetry 单独不够。
4. 因此 A_c=L_c/(4π)，经典归一化 X_N=N^-5/2 Σσ_x f(x/N) 的全实尺度 covariance 是 A_c/|x−y|。继承 gradient bound 后还有 |x|G(x)→A_c 的方向一致性。
5. 在 field 证明中，Coulomb covariance 使 Δg 给 OS null vector；固定 mirrors 的四点解析性把局部 harmonicity 推到全部 Conf4；min-channel 四点界支付碰撞可去与无穷远衰减，Liouville 消去 U4；更正后的 signed-envelope Lee–Yang characteristic bound 把任意高阶/contact 的余项排除。于是 X_N 的唯一全实 S′/混合矩极限是 A_c>0 的 massless GFF，或 A_c=0 的零场。

第 3、5 步继承的 tangent rotation、finite-mirror analyticity、Lee–Yang repair 是重大祖先输入。本轮完整读了 [Euclidean tangent adoption 范围审查](https://github.com/TheorySwampland/ising-model/blob/10ca00b79a25321da9d5e850f9a72963e11e7dde/research/critical-3d-ising-conformal-limit-2/msg/euclidean-tangent-adoption-review.md) 的范围审查，但未重读它列出的所有主证明。因此这里是正文链与前提的实质核查，不能冒称从外部基本定理开始独立认证整个新 Coulomb theorem。

### 对原题的精确含义

若 A_c>0，则原候选场 Φ_(1/N)=c N^(Δ−1/2) X_N 对任何 Δ>1/2 都不紧，原题在这一分支被否定。若 A_c=0，则经典场退化为零，仍须找更强归一化；这既不给 Δ 的存在，也不给纯幂常数、非高斯或全 Möbius。当前没有证明 A_c>0 或 A_c=0，故不能宣布原题被解出或被否证。

新 near-critical 可检验约束为 4 limsup(P_β²/χ_β)≤L_c=4πA_c；特别 A_c=0 ⇒ P_β=o(√χ_β)。它是单向限制，尚无所需反向下界。inverse Stieltjes concavity 也不给 signed logarithmic scale derivative 的符号或可积 primitive。

最新状态报告还给出 A_c>0 下的 thermal/shape/boundary 约束：有效热补偿必须超出固定 O(N^-2) bare cooling；正源有限噪声 Fisher 路线仍给趋零预算；薄辅助 strip 可以压缩有限平滑平面观测，但 actual conditioned boundary covariance≤free deleted-domain covariance 的方向只提供后者下界，尚不能上界真实 free cylinder。该批这几份新增响应主稿本轮没有全文重审，结论按状态报告范围引用，不与上述四份全文检查混同。

### 几何路线的有效与无效目标

[Coulomb geometry 正文](https://github.com/TheorySwampland/ising-model/blob/10ca00b79a25321da9d5e850f9a72963e11e7dde/research/critical-3d-ising-conformal-limit-3/work/native-coulomb-geometry.md) 用实际 G 定义 capacity，证明 tube 上界 cap_G(T_r(γ))≤C(L+r+1)/(1+log(1+L/(r+1)))。一个 N×√N×√N cylinder 的 Hamiltonian native parity record 有 N² 个顶点及 N² intrinsic path length，cap_G 却只有 N/logN。正文保留其真实概率 cN^-5 exp(−CN²) 至 CN^-5 exp(−cN²)，因此它只反驳“质量/长路径/已知 tube escape 决定性推出宏观 capacity”，不反驳正概率的典型几何定理。

仍有用的充分目标是：在实际原 Q_w 下以固定正概率，给源 plateau 内 native component 构造一个概率 charge，其 G-energy≤C/N。Gaussian branch 已给 E cap=o(N)，这类正概率下界会排除 A_c>0。只加局部 loops、intrinsic length 或额外 vacuum IIC meeting，并未支付这个目标。

## 新增 3.3.8、3.3.9、3.3.10 的正文判断

### 3.3.8：观测误差已可积，真正的尺度长度仍未估计

[DI 正文](https://github.com/TheorySwampland/ising-model/blob/10ca00b79a25321da9d5e850f9a72963e11e7dde/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/work/dilation-information-batch-11.md) 全文核查对象始终是 X_t=S_(w_t)/A_t，A_t 是同一个 Gaussian probe 的实际标准差；它不是题面 cL^(3−Δ)。t=logL，V_t=∂tX_t。Lee–Yang λ_j 的 incoming root velocity 非负，经过自己的归一化后 λ̇_j 可变号，Σλ̇_j=0。正文保留这种抵消，用无分母的 product derivative 在零点也合法。

每个固定噪声 v>0 有 physical Fisher 上界 J_v≤C_v[d log(D/d)]²；普通空间 score 的 excess Fisher 虽可比 d²，却是另一对象，不能推出 J_v≥cd²。原观测是 N 次 iid 查询位置、重复位置读取同一 σ，条件 binomial 只发生在给定完整自旋后。先固定整数 N 求导，再校正输出尺度得到 H；不对 N(t) 的阶梯求导。正文用 local binomial Fourier expansion、中央 denominator、subGaussian tails，得到 |√EH²−√J_v|≤CB^-η，B²≳L，因此误差沿全部 log scale 可积。

条件式 ∫√EH² dt<∞ 会给这个 own-variance scalar law 全实尺度唯一性及全部固定 scalar moments。证明通过 Hellinger Cauchy、Gaussian convolution 的特征函数乘子无零点以及 uniform moments 闭合。积分本身尚未证明；signed amplitude primitive 也未证明；一个 scalar law 不等于所有联合 Schwartz margins。小 d subsequence 的渐长 Gaussian windows 不覆盖全尺度。

路线判断：有价值的下一步应直接估计实际 physical length 或允许 signed cancellation 的跨尺度联合生成函数。再次证明固定噪声近 Gaussian、或在 added-vacuum 的四-current law 内相交，不会自动支付这里的缺口。

### 3.3.9：周期七 trace 转移实际原场，临界困难保留在 trace

[PD 正文](https://github.com/TheorySwampland/ising-model/blob/10ca00b79a25321da9d5e850f9a72963e11e7dde/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/work/periodic-decimation.md) 全文核读。S={x:x1+2x2+3x3=0 mod7} 的闭 7-site stars 划分 Z³，Q=Z³\S 的 degree≤5。density 1/7 的最优性仅针对这个 degree criterion。它继承已审 β_c<51/200、t*=2499/10000、ρ=4t*=2499/2500<1 和 C*=3125；这些 transmission/FSS/Watson 输入本轮未重新验证或运行。

给每个真实 retained configuration τ，Q 的 mixed-field conditional model 唯一且指数局域。真实 trace ν=μ_c|S 仍有关联，不能换独立 retained spins。正文把局部近似误差的“值小”和“pin increment 小”结合成 b_R，再用原 ν 的 association 比较 Var(F)≤Var(Σa_sτ_s)，得到真实 L² 误差，而非体积级 ℓ¹ 误差。非线性 tilt 不假定 FKG；采用四个 heat-bath chains 的 odds bracket 付清。soft-pin logodds 与 lexicographic telescoping 构造显式指数绝对可和、周期、spin-flip even potential，并保留任意 exterior configuration 的规格。

关键的 bounded Ψ_(s,R)=τ_s+Σ m_(s+δ,R) 与试探函数无关。对同一候选 c,Δ 和全正实 a，有
‖Φ_a(f)−Θ_(a,R)(f)‖_p≤C_(p,c) q(f)[a^(3−2Δ)+ε_R²a^(1−2Δ)]^(1/2)。
R=∞ 或 R(a)=ceil(log(1/a)/|logρ|) 均给误差趋零，后者物理范围 aR(a)→0。固定负 Hermite norm 的完整 Schwartz 控制使这个等价落到 S′，不是只比较一个正探针。

这不是 pure-power existence theorem。trace 仍携全部 critical long-distance correlations，Ψ 非线性，不被证明为线性 retained spin 或 Lee–Yang observable；potential 的有限绝对范数不是 contraction norm。新非高斯机制要作用于真实 ν 和 Ψ 的宏观四阶/奇点余量。OSG 的 count factorization 不允许把空间点当独立，SFR 的 odd constraint kernel 也未宣称 PSD。LSD 的无正则化回归大范数只检出越来越细的精确编码，不能升级成 Wasserstein 下界或宏观非高斯结论。

### 3.3.10：固定矩线性剂量是真进展，SCT 仍缺 signed cancellation

[MD 正文](https://github.com/TheorySwampland/ising-model/blob/10ca00b79a25321da9d5e850f9a72963e11e7dde/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/moment-dose-response.md) 全文核读，前提 M0 是在同一候选 c,Δ 原网格上一个正 bump 的有界二阶矩；M0 未证明。有限 switching 的两个真实 attachments 可覆盖重复 source labels；upward endpoint 的 A 仅 entrywise nonnegative，不擅自设 PSD。要求 spr(ΓA)<1，在实际固定端点 resolvent 内精确积分得到 Q_ij=h_i^T A(I−ΓA)^−1h_j。downward 与 upward 部分的 moment response 保留真实 endpoint covariance。

由此全固定混合矩、以及 characteristic function 的差对有效稀疏剂量线性。总改变量 O(a^-1)、uniform resolvent gap 时得到 O(a^(2Δ−1)) 的固定矩差。W2 估计仍只是平方根量级。该结论只适用于真实 deterministic 改耦合自由态或明确抽样的外部混合；endogenous current conditioning 还须使用 EX 支付精确剩余 law。

报告中的 EX 保留完整 parity-query history，偶 queried edge 的实际 current 可非零；完成后虽有 exact free-vacuum remainder，但 physical stress 的 queried-edge record 必须恢复 tanhβ/cothβ 条件值。不能把 source inserted functional 当概率律，也不能消掉 unfinished exploration tail。SK 的全源 SCT bound 改善 R 依赖到 a^-1/2R^1/2，但固定 R 时仍随 a→0 发散；额外 source-center annulus 不能代数抹去。raw stress summation a^-3 q_a²=a^(2Δ−3) 同样不小。

路线判断：最直接未付的是实际完整 source-dependent annular signed profile 与共同非零 stress normalization。稀疏扰动稳定性、局部 even-record decoupling、或固定半径平移兼容，都不能替代该 signed response。

## 跨 unit 路线的共同边界

这里不断出现的三个缺口相互独立：

- 正幅度：真实 physical prior 下、典型源尺度/根分离下的四阶、odd aggregation、attachment 或 capacity 下界。外加 vacuum、rare native record、固定根 IIC 相交或纯计数独立表示均不自动给出它。
- 纯幂与唯一性：跨全部实尺度的 signed normalization primitive 与联合场 Cauchy 控制。subsequence Euclidean tangents、局部 Gaussian windows、单个 own-variance scalar 的条件唯一性不足以支付。
- 完整共形：原网格全源的带符号 stress/annular cancellation 和 SCT 量词。Euclidean/RP/clustering、scale form 或 sparse-coupling stability 不能代替 SCT。

这些判断是本轮对读取正文及显式剩余前提的推断，不是仓库作者的成果等级排序。14 个 unit 都按同一原题审计；存在新 reduction、conditional theorem、finite identity 和有价值的 obstruction，不等于完成同一终极目标。

## 阅读覆盖和未知项

14 个 unit 的 recursive tree 全部 GET，均 nontruncated；14 个 ENTRY 全量 fetch。完整阅读的 ENTRY 为原 unit、-2、-3、Defect、3.3.4、3.3.6、3.3.7、3.3.8、3.3.9、3.3.10；3.3.1 读前 30 行，3.3.2 读前 55 行，3.3.5 读前 78 行，3.3.3 仅标题/入口导航并交由 root 主审。长历史状态采用前沿、结尾和相关节选。不能将 tree inventory、整份 fetch、标题扫描、别人的阅读摘要计作本人的全文阅读。

本轮完整阅读的主要数学正文是 Ising3 的 native-momentum-response、classical-field-limit、native-scale-comparison、native-coulomb-geometry，3.3.8 的 dilation-information-batch-11，3.3.9 的 periodic-decimation，以及 3.3.10 的 moment-dose-response。DSS 矩阵文件只读前 118 行。各新 batch 报告和 3.3.2/4/5/6/7 最新报告完整阅读；原 unit、-2、Defect、3.3.1 采用 manifest 明列的选读范围。所谓“全文正文核查”也不包含对其所有外部及跨 unit 祖先证明的递归认证。

未知项包括：继承 Euclidean rotation/finite-mirror analyticity 全链的独立正确性；β_c transmission certificate 的独立数值/外部认证；未读取历史稿是否有进一步可复用局部估计；3.3.3 由其他并行审计负责的正文细节；现固定 main 以后是否有新提交。以上均不由当前报告补写成已知事实。

