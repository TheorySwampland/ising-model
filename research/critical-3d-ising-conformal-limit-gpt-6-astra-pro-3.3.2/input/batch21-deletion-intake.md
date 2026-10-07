# 第 21 批：plane clearing、IIC 与 retained cover 输入复核

Unit：Ising 3.3.2。只读来源锁定在实际远端 main
`18cfbfb38e5737cf6ed73278376a59634ab1a7a2`。本文不是各 unit 的排序，也不按 review 标签采纳结论。以下八篇主稿及八篇对应 review 均完整阅读到该 pin 的末尾附录；关键有限图恒等式、正规化、尺度条件和极限次序独立重构。未修改来源 unit，未读取 `AGENTS2.md`。

结论是：这些输入证明了真实临界模型中相当强的 plane clearing 流、实际带符号自旋观测的线性化，以及不同 IIC/cover 实验之间的精确接口；它们没有给出原 Gaussian 源的宏观 surviving-pair 协方差损失下界。bulk Riccati 定理不依赖两侧幂律 (P)、regular variation (R) 或预先给定的 Gaussian tangent，但仍使用 selected-scale 空间核包络；这一依赖不能仅用全尺度 susceptibility 增长替换。最直接可无条件延伸的部分是固定确定性权重下的 Riccati 耗散，其 source-proportional clock 推论已写为本 unit 的 [weighted-clock-source-mass](../work/weighted-clock-source-mass.md)。

## 1. 来源及实际读取深度

所有下列 Git blob 均由 GitHub plugin 在上述固定 ref 取得，并对 UTF-8 原始 bytes 重算 `sha1("blob "+length+NUL+bytes)`。精确 bytes、SHA-256、完整仓库路径和本次 scratch 副本位置另存于 `batch21-deletion-sources/source-manifest.json`。主稿表中的路径缩写仅用于展示：`−2` 为 `research/critical-3d-ising-conformal-limit-2/msg/`；`3.3.1` 为 `research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/`，并无 `-3.3.1` 路径后缀。

| 来源 | Git blob | 读取与采纳范围 |
|---|---|---|
| −2 `plane-vacuum-clearing.md` | `f858933975587f6cb144c791107958c9fa82beb7` | 全文 (1)–(61)，包括 whole-plane localization、translated-plane modulus、component likelihood |
| −2 `plane-clearing-covariance-flow.md` | `b3a403900caa68a4424fabf44e63fd845711e4ca` | 全文 (1)–(79)，采用最新 trace 指数、moving ridge、mixed-source tail 与 all-radius plane bound |
| −2 `plane-erasure-prediction.md` | `f1d64efc81635b1bbcf4de6238ceeb42e96d0bcd` | 全文 (1)–(38)，包括 actual posterior、resolvent baseline、complete-plane linear prediction |
| −2 `plane-clearing-variation.md` | `35959933d88594eedba15bcfaa181e128930151d` | 全文 (1)–(14)，original variance 正规化及累计 surviving-pair 项 |
| −2 `retained-cover-growth.md` | `cd477d2c2d086f8e88d25ea2d458739b6aa86c3b` | 全文，包括固定正耦合树、connected perturbation、严格正源 |
| 3.3.1 `augmented-iic-infinite-overlap.md` | `220a6e7cd39fa3f1ea5c415f09727e11613ce8e4` | 全文；有限二击、临界谱测度、固定平移、二阶矩推论重构 |
| 3.3.1 `physical-iic-deficit-interface.md` | `4d2714ab3fabe34025249f972edcc2debc9e6768` | 全文 PI1–PI27；原双 current 物理事件与 root mixture 重构 |
| 3.3.1 `retained-cover-fusion-obstruction.md` | `8d7c0c6b41ec8d0a08c1d3b97da634e4a5380f78` | 全文；三顶点例、global compensation 与小 defect 拼接 |

对应八篇完整 review 的 blob 依上述次序为：

1. `cec1d3abc5c4b4ddca5fba64c9b3373345f14598`；
2. `b5a6df5769d2d5f28f9fce9d93e171c84052cd82`；
3. `38a516be6f5fa0c711ca88c4bb2248173a656c8a`；
4. `030ddaf9242d73731d0512066947c3c374cdc5ec`；
5. `bfbd2014a8d364e39b844c184dc79df475cd284d`；
6. `3ba19342a592f186b2ed50382eb82e2c682eff38`；
7. `fb0bfb917421d819ea59c1779f940586387eacc1`；
8. `f7d4c485896d07baca0f765ebca48355004e25b8`。

长 review 保留了历史版本的 hash 和逐次附录，不能拿其首段历史 hash 冒充当前全文绑定。本次读取了后续实际定理和相应审查，而非只读 verdict。

补充依赖：原 unit `work/white-source-occupation.md`，blob `61fdeddfa35fc7f014c18f5e737ce4c904ee103a`，本次完整重读其无 white-tangent 前提的 free-graph screen (7)–(11)；`work/current-hit-prediction.md`，blob `3c3876178ed92e47961d7ee0aaa6c2ab057ca9da`，重读 complete-record clearing (15b)–(15c)。这些不是本次全文重审的两篇主稿。本 unit `true-deletion-horizon.md` 的 pin blob 为 `b3821c8aba4263f28fd7b7e0d9e748d979b0797a`，`lifetime-surviving-covariance.md` 为 `6cfabe1a8a0d89d2b499ee86c7328bcda8aa14bc`；本地 bytes 与两 blob 重新核验一致。采用其既有已审证明，另重读所用 Gaussian 质量估计及停止接口。

selected SQ 包络、正源 fourth-root norm、Panis 的局部 IIC 极限定理及旧 one-hit IIC 输入，在八篇主稿内作为精确标出的依赖使用。本次重构了这些输入之后的推导，但没有声称再从所有原始论文重做其全证明，也没有将来源 review 对外文的阅读冒记为本次阅读。

## 2. 三种随机实验必须保留

第一种是 original sourced-plus-vacuum component：正源 `w` 的 endpoint mixture 为

\[
Q_w=\sum_{x,y}\frac{w_xw_yG(x,y)}{V_w}\,P^{x\triangle y,0},
\qquad V_w=w^TGw.
\]

重复 endpoint 的 vertex 仍然标记。fresh true-deletion chain 在每个实际余域重新抽这个 law；其一次相对物理 variance loss 的均值是原源 Binder deficit `δ`。

第二种是 **一份原始 double-vacuum 完整记录**上的 independent first-arrival plane clocks。已揭示 component 的所有整数 occupation、闭边及原有 source 约束都保留；complete-component factorization 才允许未清除域的两份 currents 条件为 fresh vacua。其累计 loss 可以宏观，而每次跳很小。这不是每一步 fresh `Q_w`，也不是任意把增广 component 交集换成 physical deficit。

第三种是自然自旋观测：独立 mask 连同被看到的 **带符号** spins 构成记录，条件期望是原 Ising spin law 的真正 posterior。−2 对其能量与 clearing 做不等式比较；某些极限下 posterior 近似最优线性预测。它没有逐记录识别自然 posterior covariance 与被清空孔洞的 free covariance。

IIC 部分还另有原始两条 sourceless-at-infinity currents 与添加独立 vacua 后的四条 currents。事件之间只有明确方向的包含，不能混用。

## 3. Plane vacuum clearing：已证正耗散及其不能转移的范围

`plane-vacuum-clearing` (1)–(16) 的时钟速率
`a_R=(R+1)/χ_R`，接触计数 `M=|K∩Π_R|`。原 law 下精确等式是

\[
\frac{E G_D(x,y)}{G(x,y)}
=E^{xy,0}e^{-\lambda a_RM}.
\]

这保留 source partition 正规化，且 diagonal 采用 zero extension。selected SQ radii 上的 opposite-block contact 一、二阶矩给出 `P(a_RM≥b)≥c_*`，故固定正强度下两侧 positive profiles 的 cross covariance 有固定比例清除损失。无需 (P)、(R) 或 Gaussian premise；但 contact 下界使用 selected geometry。不能把 homogeneous selected 核估计在随机孔洞上重启。

(17)–(24) 对一类真实 `Q_w` 查询历史给出明确覆盖障碍：若 seed 保留于条件历史而 kernel 仍严格等于 fresh `Q_{w,A}`，padding 后的查询历史与 seed 独立。停止于 variance 一半前，occupancy 由原 `F^2/V` 控制；覆盖概率至多

\[
e^{-M/8}+C m\delta/\varepsilon
\]

的相应显式版本。`mδ→0` 下 literal cover 不能完成。它只排除保持该条件 kernel 的字面覆盖，不排除所有 coupling 或 covariance-based selection。

(25)–(30) 更进一步核对了两类非平凡选择：按接触数 size bias，以及按任意正 clock 强度命中的条件选择。ordered cross mixture 权重是 `2C_cross/V`，没有漏 factor 2。由 visited-loss 恒等式

\[
E_{Q_w}[\ell\,1_{z\in K}]
\le F(z)U_3(z)/V^2
\]

及 compact source response bound，两种选择的平均 **原 bulk-source** 相对 variance loss 仍为 `O(δ)`，第二种对全部 `λ>0` 一致。固定 R 先取同一个 finite-volume tail，再对 λ 取 supremum，最后才变 R。正的 vacuum clearing 累计 loss 没有因此转成 fresh component 的宏观 loss。

(31)–(42) 的完整整数 current 局部收敛加 free-graph screen 给 selected opposite endpoints 的 component escape `≤C/L`，因此 finite patch 与 whole plane 的 contact law 有一致 total-variation 误差。这里是原无限 current 样本的局部化，不是另抽有限盒 current。相邻平面比较条件于两色完整 parity；未被 odd parity 强迫的 matching edges 独立 Bernoulli `q=tanh²β_c`。探索 martingale 给显式指数界，但沿 d 层迭代接触比损失 `α^d`，不能独自产生宏观下尾。

(43)–(52) 的两击恒等式保留了非负 remainder：

\[
G_{xy}P^{xy,0}(z,z'\in K)
=G_{zz'}(G_{xz}G_{yz'}+G_{xz'}G_{yz})
-E_z[\Delta G_{xz'}\Delta G_{yz'}].
\]

重复标签也正确。对固定 smooth opposite sources 收缩、用 selected 包络和 additive gradient 后，有限 patch 的 translated-plane 接触均方差为

\[
C_{A,L}\big[(|s-t|/R)^{1/2}+\delta_R^{1/3}\big].
\]

offset planes 的 ball count 用 `O(r²)`，没有错误使用首相交 shell 的 `O(r)`。whole-plane 结论是两两差异概率的 supremum；它不是整个高度族 supremum 的概率，也不排除所有高度共同存在零接触原子。

(53)–(61) 给出了真正可复核的缺口：在 contact sector 上，bulk cross component law 相对 plane-source law 的密度为

\[
L(S)=\frac{V_p}{C_{uv}}\frac{A_{uv}(S)}{A_p(S)},
\qquad E_{Q_p}L=Q_{uv}(M>0)\le1.
\]

`A` 使用 connected spanning full-integer coefficients，不能换成 induced graph covariance；共同 exterior 因子正是 `Z_{H\S}²/Z_H²`。bulk law 这里是未正规化的 positive-contact restriction，另有 zero-contact mass。由 plane-source Riccati 下尾可得 likelihood cutoff transfer，但其需要的 uniform integrability 仍未证。

实际临界三维模型中的直路径 component 给 `L(S_R)≥cR^{-2}(coth β_c)^{ℓ_R}`。其正质量由 incident-edge 数 `5ℓ_R+6` 和 exterior partition 下界核验；充分高的 likelihood moment 发散阈值确实大于 2。这否定统一逐点支配及足够高阶的矩界，**没有**否定 uniform integrability 或某个较小 `q>1` 的矩。不能把罕见记录的最大值变成 bulk 下尾反例。

## 4. Covariance flow 与实际 posterior：无 P/R，但 bulk 仍 selected

`plane-clearing-covariance-flow` (1)–(25) 的有限域主链由 singleton decrement、mixed fourth tensor 正性和 complete-record generator 推出。以
`K_t=a_RG_{A_t}|Π`、`f_t=√(a_R/V)F_{A_t}|Π`、`ℓ_t=1−V_{A_t}/V`
正规化，得到

\[
dK=-K^2dt+dM,\qquad df=-Kfdt+dN,
\qquad d\ell=\|f\|_2^2dt+dm.
\]

比较流是确定性有限矩阵
`K̄_t=K_0(I+tK_0)^{-1}`、`f̄_t=(I+tK_0)^{-1}f_0`，
`q_R(t)=t f_0^T(I+tK_0)^{-1}f_0`。这是随 R 变化的对象，并未假定其收敛到某个 Riesz/Gaussian kernel。

selected 空间包络负责 near/far plane sums、统一 row norm、bounded tested covariance 和 bulk-to-plane defect transfer。最新 (51)–(65) 已把 plane trace deficit 改进到 `δ_p≤Cδ^{1/7}`，不应沿用早期 `1/17`。bulk profile 的 all-strength 总 bracket 为 `O(δ^{1/6})`，plane profile 为 `O(δ^{1/42})`。它们是所述测试/范数中的控制，并非整矩阵 operator-norm 收敛。

actual spin mask `p=1−e^{-a_Rt}` 的最优 deterministic linear energy `Q` 与真正 posterior energy `P`、clearing energy `H` 满足

\[
q_R(t)\le Q/V=q_R((e^{a_Rt}-1)/a_R)
\le P/V\le H/V=E\ell_t.
\]

因此 both nonlinear excess 与 posterior-minus-linear 的 `L²` norm 由 `Eℓ_t−q_R(t)` 控制。最新 backward ridge 给

\[
\sup_{s\le T}(E\ell_s-q_R(s))
\le C[T^2\delta^{1/3}+T^4(1+T)^4\delta^{1/21}].
\]

例如 `T=δ^{-1/336}` 时 posterior errors 为 `O(δ^{1/42})`，loss/compensator supremum 的均方误差为 `O(δ^{1/63})`。主稿完整保留了带符号 pin 后的自旋 posterior；没有以 planted Gaussian 代换自然观测。

这仍未给无限强度 saturation。精确 Schur residual 中，unregularized gap 为

\[
E\ell_\infty-q_R(\infty)
=E\sum \zeta^T K_{\mathrm{post}}^+\zeta.
\]

未乘逆核的 raw numerator bracket 反而下界有限强度 cleared mass，不能要求它趋零。moving ridge `(71)`–`(73)` 虽给 all-time regularized innovation `O(δ^{1/168})`，仍有正的 integrated ridge drift，不能删除这项后宣布 gap 消失。

尤其，root 所问的全尺度提升不能复制 observation-λ 路径：全尺度 `χ_R≫R^{4/3}` 与 IR 单独只给粗略 `\|a_RG_Π\|≤C R²/χ_R`，它允许增长；没有选中尺度的 kernel envelope、plane response 和 translation 控制。本文不声称证明其依赖“必然不可去除”，只说明当前证明不是单一 susceptibility/clock-rate 条件。

真正已无条件的全尺度部分是 (66)–(79)。任意确定性 plane vector b 有 scalar Riccati
`y'=−E||K_tb||²≤−y²/||b||²`。plane-source law 的 contact Laplace transform 由 `c_p/(c_p+t)` 控制，并有所有 `0<r<1` 的负矩。最新 cube-overlap/slice triangle 比较证明 **每个 R** 的 `c_p≤16`；扩大 patch 到 `LR` 且保持原 `a_R` 时 `c_p≤32L`。故 likelihood transfer 里的 cutoff term 可由早期 `CL²Bε` 改为 `CLBε`。mixed bulk-plane law 另有平方根 Laplace 下尾及 `r<1/2` 负矩；其 selected cross normalizer 不等于一般 bulk-bulk law。

## 5. Variation 和 erasure prediction 没有隐含的 Markov 闭合

`plane-clearing-variation` 独立推出单 pin
`E∆V=F_z²`、`E(∆V)²≤(2/3)F_zU_3(z)`；mixed contraction 使 cubic response 在 clearing filtration 下为非负 supermartingale，不是每个余域逐点单调。由原始 V 正规化，累计 quadratic jump budget 与 scalar martingale variance 至多 `Cλδ`。允许满足 `Σc_i²≤m` 的事后系数有 `E|Σc_iJ_i|≤√(mB_λ)`；这不是从初态选 m 个 high-response components 后对其 union 的界。

其累计 surviving-pair drop 有正下界，direct endpoint contribution 为 `O(λh_R)`。这些都是同一个 double-vacuum clearing 实验。沿 `δ→0` 分支宏观累计物理耗散由大量小跳组成，与 fresh `Q_w` 每步 `O(δ)` 和本 unit 全寿命二次跳控制均相容。没有可供 `lifetime-surviving-covariance` 直接使用的 fresh-chain `Γ_A` 下界。

`plane-erasure-prediction` 的 `S=H−P` entrywise 非负，但不是 PSD。最初的小 λ cross 增益经 inclusion monotonicity 扩展为任意固定正强度的正下界；它不是强度趋∞的 full saturation。resolvent baseline 的 binary slope bound 通过把一个 pin 的 field 调到 centered law 获得，不能直接把 covariance bound 除以一个可能很小的 conditional variance。最终 lower growth `c e^{-Cλ}t/(1+Ct)` 可积，作用于原始 influence 而非残余 influence 的 coercivity，故无全损失闭合。

complete-plane prediction (32)–(38) 不假设谱密度或 regular variation：两层 stationary spectral matrix 的 diagonal measure 同为 `µ_0`，cross density `r_n` 满足 `|r_n|≤1`。有限层 bulk 源的 plane-linear projection 的 multiplier `φ=Σ r_n ŵ_n` 可在 `L²(µ_0+Haar)` 同时以有限 trigonometric polynomials 逼近，保持 coefficient `ℓ²` 预算。这样自然 masked-plane 记录对该线性 projection 的残差至多 `(1−p)B_w²/p`。它仍留有 bulk-to-complete-plane linear projection deficit `N_R`；也没有保证 approximants 的 support 为 `O(R)` 或有限 clock budget。不能据此把自然自旋 sigma-field 换成完整清空平面的 free field，更不能推出 domain Markov 与非 GFF covariance 的矛盾。

## 6. IIC：真实定理、真实方向和不能交换的尺度

`augmented-iic-infinite-overlap` 对固定根 x,y 的四条独立 currents
`(µ_x^∞⊗µ_0)⊗(µ_y^∞⊗µ_0)` 证明无限共同 vertex 概率至少 `1/2048`。二击估计和 `G²` positive definiteness 给 cube bubble doubling；临界 IR 通过 `β↑β_c` 的谱测度支配获得，而非形式地假设临界 Fourier 级数可积平方。固定平移差的 Plancherel 估计 `Σ|G(z−h)−G(z)|²≤C||h||` 合法，即使 `G` 自身不在 `ℓ²`。二阶矩及先固定 count、再扩大 observation box、最后 count∞ 的次序给无限 overlap。不是 overlap connectedness，也不是概率 1。

这份定理中的根间距固定，IIC partner 先远去。其有限尺度版本的 bubble 增长不保证根间距与 N 同阶时可用，logarithmic bubble lower bound 甚至只给粗糙指数大小观察盒。更关键的是 original physical two-current connection **包含于** augmented four-current collision；四-current 碰撞下界不能倒推 original connection 下界。同机制在 Gaussian 极限相容的维数也成立。

`physical-iic-deficit-interface` 将
`π_w^x(a)=w_aG_{xa}/F_x`、`ν_w(x)=w_xF_x/V`
与 original two-current connection probability `R(x,y)` 精确连接，重复标签也保留。其 source average 是

\[
\delta_w=E_{x,y\sim\nu_w}R(x,y)
=E_{Q_w}(1-V'/V),
\]

且 `1−R(x,y)=E_{Q_w^x} F_y^{H\K}/F_y^H`。finite volume 先由 spin moments 定义极限，再以 local connection cylinder 逼近，得到 original two-IIC connection 至多相应 `liminf R`。这不是全局事件自动收敛，也不是反向界。fixed-root source partner escape 是显式前提；plateau sources 可用 bubble divergence 验证，但不能让 fixed-root 极限自动变为 `|x−y|≈N`。

若额外证明宏观 fusion `R(x,y)≥c` 对 `|x−y|≤εN` 成立，则有限格子分割可给 Binder 下界。该 uniform macroscale fusion 是未解假设。已有 native odd intersection 对 δ 的比较，也不把 augmented intersection 变为它。

## 7. Retained cover：逐项融合确有障碍，global compensation 未被推翻

3.3.1 的 full-integer component activity 将 ordered intersecting retained covers 写成 `Λ_U`，global expression 保留两个 exterior vacuum partition。三顶点 `tanh K=1/2`、中心单源例上，最大的 union 有 `Λ_H=49/144>2B_4(H)=32/144`；较小 union 的负项补偿，不能把全和符号按每个 U 指定。多份独立复制使 δ 变小但保留局部反例；连接后 continuity 得有限 connected positive-coupling 例。没有以此否定临界三维 cubic family 的专有不等式。

−2 `retained-cover-growth` 强化为固定正耦合、最大 degree 3 的树上任意大的逐项比。recurrence
`r_h=(r_{h−1}/4+3/2)^2` 给增长；附加 copy 保留 `3r_h/4` 比，长 stems 使多个 source roots 近似独立，之后再加严格正但小的其余 source coefficients。次序 h,m,L,ε 清楚，没有把零耦合 disconnected 极限冒充实际最终图。结论是一般有限铁磁图类里不存在一个普适 termwise fusion constant；它没有推翻补偿后的全局 `A≤2δ`，更没有直接给原 Gaussian fixed-shape 上下界。

## 8. 本批采用与真正新增的结论

本 unit 的新 [weighted-clock-source-mass](../work/weighted-clock-source-mass.md) 把已证 deterministic Riccati 扩展到任意覆盖 source support 的 rates `ρ`。有限图 exact clearing identity 与加权 Cauchy 给

\[
E_{Q_w}\exp[-t\sum_{z\in K}\rho_z]
\le\frac{1}{1+tV/(\sum_z w_z^2/\rho_z)}.
\]

选择 `ρ=w`，`S=V/W`、`Z=W\sum_{K}w/V`，得到实际 component 的 `P(Z≤ε)≤εe^{1−ε}`（`0<ε≤1`）及 `E Z^{-r}≤Γ(1−r)`（`0<r<1`）。negative-moment 积分本身明确归功于 −2 (69)，不作新发现宣称。新增作用在 source-weighted original `Q_w` law、rate-budget 优化、fresh true-deletion stopping time，而非只在 plane-source law。

对真实 fresh chain、`τ_a=inf{j:V_j≤(1−a)V_0}`，同一条件 Laplace 界与总 source mass 不超过 `W_0` 的 stopped supermartingale 推出

\[
E e^{\theta\tau_a}
\le \exp\!\left[\frac{e^\theta-1}{(1-a)\gamma_0}\right],
\quad\gamma_0=V_0/W_0^2.
\]

这是 `1/γ` 时钟上的 exponential tail，不声称 τ 服从 Poisson，也不借 MGF 顺序推出未经证明的 centered variance 比较。它加强旧 expectation horizon，不把 `1/δ` 上的 lower survival 自动推进到新矛盾。

对 **原 full Gaussian** `w_N=e^{-|x|²/(2N²)}`、所有实 N≥1，旧已证 `V_N/W_N≈χ_N` 与 exact occupancy 一阶矩给 `E Z_N≤C`，合上小尾即得 source mass 除以 susceptibility 的 law 在 0 与∞两端均 tight；不需 δ→0、(P)、(R) 或 selected radii。canonical one-step infinite-current law 通过先固定 N 和 source cutoff、再 free-box exhaustion、最后 cutoff∞建立；history 只陈述固定 N 的 finite-experiment limsup bound，不宣布唯一 infinite Gaussian deletion history。

该主稿最终审读版本为 19452 bytes，SHA-256 `1cc47518697ec1e1034e51e9e68dbbc5f0f5a615f565445b7588809f09d150e0`；另有独立 [review](../work/review-weighted-clock-source-mass.md)。其 negative moments 控制 augmented full-component **源质量**，不是 native first-current 容量，也不是 surviving-pair covariance drop。plane-only rates 不覆盖 bulk support，故不能借同一公式跨过 bulk/plane likelihood UI 缺口。

保留的最具体未知量仍是：bulk-to-plane likelihood 的足够 annealed 可积性，unregularized Schur leakage，或 true fresh chain 中固定原 variance 正规化的 surviving-pair loss。上述八份输入及本批新 source-mass 结果均未提供其中任何一项闭合所需的统一估计。原目标的非零极限、全序列/正规化唯一性、非 Gaussian 性、共形协变以及实际临界 nearest-neighbor 模型识别没有在这里被宣布解决。
