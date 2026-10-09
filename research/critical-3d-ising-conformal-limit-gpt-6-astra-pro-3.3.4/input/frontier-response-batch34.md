# B34 后到前沿补包：3.3.6 B15 与 3.3.3 FWQ

本补包是 audit_response 的报告层接入，与 native 固定 `98a59e3897681b1ced19ed2774e80101885e71e9` 的六报告包分别保存。当前绑定基线为 `bf4742c6d7a807d73aaed7d50d36f2e3db1b3a91`、完整树 `346e31c90afddb82d1c5c9b81aa4da55c43bdb63`，9753 个 blob 叶、本 unit 709 个。两个报告路径在 98a5 树均尚不存在，在 B34 树均存在；这不把其首次发表时刻伪装成本轮读取时刻。

| unit / canonical report | B34 blob | 实际阅读 |
|---|---|---|
| 3.3.6 `output/batch-15.md` | `20f8f15fb1817b9174f8053f8102ba69dd05e8bc` | 本轮 immutable blob 缓存全文 287 LF；最初分段读后，再按 1–155、156–287 完整有界读回。链接的五篇主稿、五篇审稿及其 primary 未读未采用。 |
| 3.3.3 `output/continuation-full-predictor-window-moments-2026-10-09.md` | `ba4971fc41ddb752526aaa6376916f05e8282fba` | 保留此前固定 `0f25cbf2d19e18b625b3823f083b3bd8122acdd8` 完整 135 LF 阅读；本轮只重核同一缓存字节及 B34 当前树，不冒记一次新全文阅读。 |

两个正文共 34010 字节、422 LF。来源账保留 FWQ 原 report record（原 ref、tree、actor、actual_reading、role 和 use），另列 B34 匹配，不改旧记录。FPW 归属补记中曾完整读 FWQ 主稿 258 LF 和完整 review 137 LF，这是真实旧阅读，但两者不是本补包的新报告来源，也不把其 395 LF 重复计入本轮。TH 来源结构核对另成三件，不混入此二报告计数。

## 原始目标没有被较弱诊断替代

3.3.6 B15 重申的原题仍是固定三维临界最近邻自由态、一个固定指数 Δ∈(1/2,1) 与振幅、任意实 mesh→0 的唯一 tempered 随机场极限、所有实 Schwartz 混合矩、非高斯性、完整指定 OS 条件含 clustering、分离点核的光滑性及指定 Riesz 二点归一化、全部 admissible Möbius 协变。各 unit 结论只按法则、假设与证明层级判断；报告宣布既有独审不等于本读取者新增一票。两份报告都未闭合这个联合命题。

## 3.3.6 B15：实际磁化给相对尺度分离

报告定义完整 Gaussian 正源 X_R、C_R=E X_R²、W_R=Σw_R，δ_R=(3C_R²−E X_R⁴)/(2C_R²)，m_R=m_c(W_R/C_R)，s_*=sup_x F_R(x)²/C_R。临界连续性及 susceptibility 发散给全实 R→∞ 上 m_R→0。其 MR/LC 报告结论是 δ_R≥3C_R/(4m_R²W_R²) 及 δ_R/s_*≥c/m_R²→∞；没有把这种相对发散写成固定 Binder 正下界，也没有得到状态方程指数。

MR 对每个有限 free domain S 保留原归一化 r=C_{S,R}/C_R，给每个正强度 u>0 的磁响应界

\[
r^2\delta_{S,R}\ge {3\over u^2}
\left[r-{W_R\over u\sqrt{C_R}}m_c(u/\sqrt{C_R})\right]_+.
\]

报告所述 finite Lee–Yang 正实权 product 不依赖 Gaussian 权重的整数近似；有限 exponential type 排除二次 Gaussian 因子。令 q_R=C_R/W_R²≤C/R，u_R=ε/√q_R，而实际 field εW_R/C_R→0，得在每个固定 0<η<1 的所有 C_{S,R}≥ηC_R 域上，一致 δ_{S,R}/q_R→∞。这个域内 δ 使用它自己的实际 free law 与 C_{S,R}。

同一 vacuum current 的六个反射方向定义实际 S_n。保留事件失败概率 ≤CR/[(1−η)n]，故 n(R)/R→∞ 即使 δ_{S_n,R}/q_R 在概率中发散；不额外要求 R/n=o(q_R)，不把随机域的混合法则后验等同于固定域 free 后验。固定幅度尚须固定 normalized u_0 的定量响应上界，且上界比例低于所选 retained fraction；仅 m_c(h)→0 不能补这个条件。

这比仅有 q_R≤C/R 或有限局部正性更强。对本 unit 的 pin 差额/单点信号路线，它提示应区分 δ 的相对尺度与那些 O(1/R) 项；任何具体组合须另取 MR/LC 原稿及完整 review 后采用，本报告补包不先接成新数学前提。

## 3.3.6 B15：完整 q-only 信息及其必要费用

FI 的法则是实际 pair-Ising H=XX′/C、q_x=σ_xτ_x、独立 local symmetric binary q-only kernels，完整奇后验能量 J_d(Y)=E[E(H|Y)²]。直接 Gaussian overlap 的 site reliability 为 b(r_x)，保留 magnitude 的 physical quotient 为 b(r_x)²；允许 hard observations、正确先合并重复 physical sites，以及 countable records。不是 TH 的原 current 完成记录，也不是 FPW 的单副本 Gaussian linear predictor。

报告先以条件先验及 side information 下的标量 L² 比较，把 local record 上界化为 probability ε_x 的独立 hard reveal。然后在两原 free FK 层引入 joint source mark ν_w(dω,K)=w(K)²φ_J(dω)/C；这个法则偏置 FK configuration 本身，不能替成先 unweighted FK 再条件选 cluster。揭示双层 partitions 后得到 source-cluster incidence 连通能量恒等式，因此只是原 J_d 的上界。报告明确指出 revelation 额外投影能量可严格正，连通概率正本身不是原后验恢复下界。

以 ζ_x=ν_w(x∈K)≤√(3s_x)，B=Σε_x，报告给

\[
J_d(Y)\le3\Big(\sum_x\varepsilon_x\sqrt{s_x}\Big)^2
 +3\sum_x\varepsilon_x(1-\varepsilon_x)s_x
\le3s_*(B^2+B).
\]

故 B_R=o(√R) 时完整奇信息消失；所有 multisite degrees 已包括，不只线性或单点统计。更几何的 FI27 incidence-resolvent good-event / matrix 控制仍未证明。

LC 令 a_R=C_R/(λ_RW_R)、λ_R=F_R(0)，保留固定正下界 a_R≥ϑ_0。对 r_S=C_S/C_R≥η，它给

\[
{J_{d,S}\over\delta_S}\le {4m_R^2\over r_S^2a_R^2}(B_S^2+B_S).
\]

所以 B_R=o(m_R^{-1}) 只能捕获 o(δ)。若 J_{d,S}≥αδ_S，必要 B_S≥[√(1+αr_S²a_R²/m_R²)−1]/2；hard sites 有更强 N≥√α r_Sa_R/(2m_R)。在 SOA **原 strong/weak channel 域、原速率约束及共同严格 norm margin** ||K||≤barκ<1 下，J=Tr K² 的报告组合界是 J_d/δ≤C_{η,barκ}m_R²(1+J)²exp[J/(1−barκ²)]。固定 fractional capture 因而需要 liminf J_R/log(m_R^{-1})≥2(1−barκ²)。没有把它改为 log R 下界、sharp threshold 或没有 norm margin 的结论。

## 3.3.6 B15：有限 loop 与辅助 Gaussian 的范围

CB 对任意正异质 finite cycle、完整非零非负源和任意 observer，定义 K=−κ_4(X)/2、D_0=Σw_iF_i³、E_I=p_Iᵀc_I^{-1}p_I，p_i=F_i²、c_ij=G_ij²，报告 E_I≤E<a_*D_0≤a_*K<2K，a_*=max_e(1+t_e)²/(1+t_e²)。对 arbitrary hanging trees 的 unicycle，actual source fold 加 bridge-quartet 比较给 E_I+D_0≤3K，改进旧常数 32；不是 unrestricted cactus 定理。相对 D_0 的 2 尖锐；相对 K 的最优系数仍在 [4/3,2]。

精确 circle source cone 是 (−∂²+1)F=2kμ、μ 非负有限 atomic；只要求 edge amplitudes 非负不够。cycle 上 zero-source refinement 的 integral envelope 一般符号仍开。更强 E_I+D_0≤2K 仅在至多两个实际非零源位置、两位置时互补 arc products 相等的类已付；观察位置不受限。cactus 拼装仅在每个 actual effective cycle source 满足这个类时有效。

RV 属于辅助有限 transitive ferromagnetic Gaussian precision 的 exact local variance-matching branch。实际有限微分先做，继而 fixed positive mass 的 thermodynamic limit，再 mass↓0；full positive Gaussian R=1/mass 的相对二阶响应 R^{-2}V_R″/V_R→c_G>0。报告给出解析正积分，但 rescaled multiplier 在高频可负，不能推广为每个 covariance direction 正。尚无 uniform positive interpolation interval / remainder，不能直接代 t≈R^{-1}，更不能视作原 critical Ising fourth deficit 的正下界。

本轮没执行其任何 checker。报告自己的历史明确记载 CB 两次 invocation（首次数学 assertions 后 serialization 失败），FI exact-rational 4096 partition/mask cases；MR/LC/RV 及数学 reviews 无新数值程序。本补包的数学程序 0 不覆盖或抹掉这些 peer 历史。

## 3.3.3 FWQ：先行 raw-square 结果覆盖与剩余接口

FWQ canonical report 的旧 0f25 bytes 与当前 B34 bytes 完全相同。其 quantitative finite observation windows 下的 full-target predictor square 是先于本 unit FPW 发布的结果；原 SQ、Gaussian source、actual coefficient/variance 域均保留。covariance floor 加 absolute-coefficient exponential proxy，以及 variance-sensitive tail，给出所读主稿中的 D=L_full−L_in 四阶界与原未截断 square 近似。明确 logarithmic cube 条件 γ>2 强于 FPW 独立推导的 γ>3。

已冻结的 FPW-FWQ priority 补记还核过任意 n 点集合 H≤C(n+1)^(2/3)，从而 FWQ 的 raw-square 渐近条件覆盖 FPW 的 √(n+1)r→0 子类；不能再把 FPW raw-square 部分称为新增前沿。这里继承那次实际主稿/审稿全文比较，不新增 FWQ 独审票。原六件及后到补记的阅读历史、原 pin 全不回写。

所读 FWQ 三正文没有陈列 FPW 的 countable clipped-full-square 接口；这只是这三件的具体对照，不声称跨仓库首创。FPW 的完整独审由 audit_scale 另行冻结，不能以本报告层补包替代。确定观察窗的近似也不自动迁移到实际随机 NS active set；必须保留具体原法则、事件几何及概率合同，未获得宏观 bulk 捕获或共形闭合。

## 最终使用边界

两报告可加入 B34 前沿地图，保持与 native 98a5 六报告包分离。它们不修改 TH 原独审、FPW 原账和优先权补记；也不预采纳 B15 链接主稿里的定理。原题尚余固定纯幂与尺度一致幅度、全实尺度唯一性、足够定量非 Gaussian 证书及完整 Möbius 义务；上列局部/信息/辅助模型结果不能合并成这些义务已经完成。

本补包只写 scratch；所有 Python 均为 `uv run --no-project python` 元数据操作，数学程序/枚举/旧 checker/新 primary 阅读/新增独审票均 0。freeze 明确绑定两缓存正文、原 0f25 阅读账、98a5 缺席及 B34 当前路径；原报告、仓库、旧冻结件均不改。
