# CMU 接续：固定走廊内的原矩与完整同池系数

Ising **3.3.3**；2026-10-12。本文是 root 的完整接收与采用报告，不增加证明作者或独立审票。数学正文为 [CMU 主文](../work/fixed-corridor-moments-and-uncapped-whole-pool-coefficient.md)，完整非作者审查为 [CMU 独审](../work/review-fixed-corridor-moments-and-uncapped-whole-pool-coefficient.md)，所有冻结包和实际来源在 [完整包](../input/fixed-corridor-moments-and-whole-pool-coefficient/index.md)。**原始问题仍为 OPEN。**

## 1. 本批次采用了什么

本批次采用 CMU-v1 的全部280 LF、27个标号式和所有未编号论证，范围以正文的量词为准。sole new-proof author 是 `/root/main_frontier_audit`；`/root/source_response_route` 已完成一次整篇非作者审查，结论为所声明范围内 PASS，0 required changes、0 optional changes、0 mathematical blockers、0 unresolved objections。作者已完整接收审查并接受其全部十组请求的处理；0候选修补，原冻结正文不变。root 完成来源、范围、身份和发布接收，0新证明、0修补、0新增审票。

新增支付有两个相连部分：第一，在 **同一个固定 IRM 走廊** 上支付 OPRM 根矩和 GRC 原似然积分所需的假设；第二，用这些同律、同尺度族的矩界，把 WPV 的完整原池系数比较延伸到实际选择类 `0≤j≤ξ`，并控制固定似然/池截断的损失。通用 Hölder、不等式分拆、旧查询 padding、旧色场恒等式仍归原来源。本批次没有证明一个正的响应下界。

## 2. 实际概率、归一化和尺度族

始终使用临界、自由、零场、最近邻三维 Ising 原状态。对每个实数 `R≥1`，先固定完整高斯源与原单位：

\[
w_R(z)=e^{-|z|_2^2/(2R^2)},\qquad
\lambda_R=\sum_z w_R(z)G(z),\qquad
V_R=\sum_{u,v}w_R(u)w_R(v)G(u-v).
\]

有旧同质比较 `W_R≈R³`、`V_R≈R³λ_R`，但不能把 `λ_R`、`V_R/W_R` 或选择后方差互相等同。原实验保留两个独立、有序的原先验对及 sourced-plus-vacuum 电流：

\[
\pi_R(a,b)=\frac{w_R(a)w_R(b)G(a-b)}{V_R},\qquad
P_R=\pi_R(a,b)\pi_R(x,y)P^{a\triangle b,\varnothing}.
\]

四个物理标记含重合情形；对称差只作用于电流源。完整原记录与普通继续给出实际池 `E=A∪V(F)`，包含查询零边的端点和孤立点。活前缀的第二残余源保留。设 `X_R=W_E/λ_R`，`Z_R=W_{K_a∪K_b}/λ_R`。原似然是

\[
\xi_R=\frac{g(a\triangle b\triangle x\triangle y)}{G(a-b)G(x-y)}\ge1,
\qquad E_{P_R}\xi_R=3-2\delta_R\le3.
\]

它不是均值为一的密度，也不是改用 proper 四源概率。后续原 CFK/SSG 物理核仍作用于完整原整数电流；完整色场仅用于积分，没有提供给实际高斯观察者。[CMU1–5、8、25–27]

固定一个 `D≥1`，采用 IRM 已构造的同一个走廊 `U_D`。下述一致矩和响应结论只在这一走廊成立。每一个矩阶先固定，常数可以依赖该阶及 D；没有将 D 随尺度增长，没有把 strict-record 集与另一尺度序列取交，也没有声称走廊外的全尺度一致界。

## 3. 已支付的同走廊矩界

IRM 的 3/2 次幂包络可以用于任一分别固定的 `γ∈(3/2,3)`：内区只付常数 `2^(γ−3/2)`，外区不变。OPRM 的严格范围是 `p<2γ/(2γ−3)`。对任一有限固定 p≥1，选定足够接近3/2的 γ 后，就获得原 P 下的该阶根矩。真实 double-even 正边概率是 `p_D=tanh²β_c`，旧 padding 给出 `p_D W_E≤E[W_T|H_par]`。在未选择的原律下先用 Jensen，再处理选择，遂支付同阶实际池矩。[CMU11–13]

似然矩没有把 GRC 的 strict-record 定理移到别的尺度集。正文在 IRM 原包络下重新完成其环带和轴向机制：从原 `χ_R≥cλ_R` 及小环带上界，取得适当固定比例半径的轴向下界与有界相关比；沿旧轴向对数凸性和 MMS，得到同一个原协方差的

\[
G(z)\ge c_D\frac{\lambda_R}{R^3}e^{-C_D|z|_1/R}.
\]

该式不适用于随机删边图。两原先验的精确四标记求和保留 `V_R²` 及两个原相关分母。负幂由上式支付，线性指数由原高斯吸收；3/2 次幂奇异和可积的条件恰是 `t<2`。原有 GRC/SUI/ADC/MMS 归属保留，未声称本轮重新读完整 ADC 原文。[CMU14–18]

因此，同一 `U_D` 支持每个分别固定的

\[
E_{P_R}(Z_R^p+X_R^p)\le C_{D,p}\quad(1\le p<\infty),\qquad
E_{P_R}\xi_R^t\le C_{D,t}\quad(1<t<2),
\]

以及 `E_{\bar P_R}[ξ_R^a X_R^b ρ_R^c]` 的一致有限界，条件是 `a<2`、b和c为固定有限非负数。最后一个界是同一原扩展律下的 Hölder，不要求 ξ、X、ρ独立。有限半径剩余区间用原正路径下界和固定高斯支配单独支付。没有获得似然二阶端点、所有阶统一常数或池的指数尾。[CMU7、16–18]

## 4. 完整原池系数与定量界

对任意 pre-color、完整原数据可测的 `0≤j_R≤ξ_R`，原系数与质量是

\[
\mathcal J_R(j)=E_{P_R}\frac{j_R\mathcal T_N(E)}{\lambda_RV_RW_E},\qquad
m_R=E_{P_R}j_R\le3.
\]

`T_N(E)` 是完整原物理核平均后的四个磁化乘积。其非负性来自旧 MPC/PPD；固定色场的中间四符号展开可能有负项，不能用其逐点正性替代完整核平均。

令 `υ_R=Var_B ρ_R` 是完整色 FK 场的方差，`s_R=υ_R+δ_R∈[0,1]`。旧 BFV/WPV 给出精确边际 `\bar P_{q,Ω}=ρ_R B_R`、阶乘矩以及 `E_B d_R²=s_R` 和 `E_B T_{4,R}=3υ_R/2+δ_R`。由此首先得到 `E_B exp(ρ_R/2)≤2`，然后按 ρ 的大小分拆其贡献。与已支付的 `j_R X_R` 的任一固定 `L^q` 界（q<2）组合，获得

\[
0\le\mathcal J_R(j)\le
C_{D,\kappa}s_R^\kappa
\bigl[1+\log(A_\kappa/s_R)\bigr]^{1-\kappa},
\qquad 0<\kappa<\tfrac12.
\]

在 `s_R=0` 时右端按0定义。此式统一覆盖上述实际选择类，不要求固定逐点上界 `j≤B`。严格条件 `κ<1/2` 对应似然的严格 `q<2`，不能取端点。该式控制 CMU 所定义的整个同池系数；没有把它改写成最优非线性高斯预测的上界。[CMU8–9、19–22]

同一原测度上的固定截断 `j^{B,L}=j 1_{ξ≤B,X≤L}` 同时满足

\[
0\le m_R-Ej_R^{B,L}\le C_{D,\theta,n}(B^{-\theta}+L^{-n}),\qquad
0\le\mathcal J_R(j)-\mathcal J_R(j^{B,L})
\le C_{D,\theta,n}(B^{-\theta}+L^{-n}),
\]

其中 `0<θ<1`、`n>0` 分别固定。两项都在同一尺度族中统一成立；这不是新电流律、提前停止或免费的归一化。[CMU10、23–24]

## 5. 实际选择的应用和仍缺的正下界

IRM 的 whole-prior χ 与 minimum-hit 选择保留真实回答减量、原 cap/guard、late mask、实际第二残余源和原普通未来，且 `0≤j_all^min≤j_all^χ≤ξ`。正文核对了特定原选择的 parity 可测性；没有推广为任意依赖整数大小的 mask。[CMU25]

**若给定**同一固定走廊内 `R→∞` 且 `δ_R→0` 的序列，IRM 旧成本与 LH 旧规范化命中提升给出两种实际选择的质量下限 `m_*=A_D^(-12)(2−log3)>0`。固定 B、L 可在尺度变化前选定，使截断后的下极限质量至少 `m_*/2`。这里支付的是给定家族上的截断损失；没有证明这样的塌缩家族必然存在。[CMU26]

若同一家族上另有 `m_R≥m_0>0`，规范化系数的上界须保留 `1/m_0`。因此 δ 与 **完整**色场方差同时趋零时，这个原系数趋零。反过来，在 δ 趋零且质量有下界的家族上，正的规范化响应下极限要求完整色场方差有正下极限。此必要条件没有证明其任一正下界。`m_R→0` 时不能丢掉 `1/m_R`。[CMU27]

QSR 的有限尺度正证书随尺度衰减，不能提供上述正下极限。原外部连接、inverse-fee 成本、宏观有用池质量、完整色场几何方差下界及与 fresh prediction 的所需比较仍待支付。原目标的固定纯幂/振幅、全部正实网格唯一 S′ 极限、全部 Schwartz 混合矩、同一非高斯场、OS/聚类、分离点光滑核与完整可容许 Möbius/SCT 协变也均未由本批次解决。

## 6. 完整接收、来源和冻结身份

独审实际覆盖全部27式、十组请求与连续论证，记录每一来源的本人既读、当前完整读取或有限范围。作者接受包独立记录其完整收到的审查、覆盖、来源/执行范围和结论。作者在 BPT 冻结后才打开 CMU 审查；不得将这个后来收到的审查反写成 BPT 的前提。root 的 candidate、preparation、review、author acceptance 接收记录全部保留在包内；metadata 检查不是数学测试，某一角色的完整阅读不是另一角色的完整阅读。

| 冻结部分 | SHA256 | 原绑定数 / resident 文件数（含 freeze） |
|---|---|---:|
| author | `701239da61f62792c7fac5063afd94c59cdf39ca6e3fe23a2b484ff63866e2cd` | 66 /17 |
| reviewer preparation | `d12a688118d874cb39c930e2750213ecc8718821952ca1fc0d814cd36c3d8235` | 89 /20 |
| complete review | `cca7bbe6b03f1b0f924f0fb2642798943381bf845e42b60b1038d95b584619d5` | 106 /33 |
| author acceptance | `23e1c7d79fa9c31850df9c09b22afbf2bec44d60599faafded96758707d433bf` | 24 /9 |
| root reception | `7815395fe127bc959bde9403072e52fce8f3b78512331cbd47f373c5e95b882b` | 12 /13 |

主文原 SHA256 为 `20dc507f687c4f4af6f3132ac1b58de68460a3e35dae6be264364dbc12cef2f3`；整篇120-LF审查为 `ec5962c8f04728bdd62c86def02219c51c521018b4bb303136600b65faff6d2c`。五包共297原绑定、92 resident 原文件；85外部原路径由82个按原字节保存的 standalone 文件覆盖。完整逐路径映射保留重复身份和原引用，无删改旧冻结记录。

root 当前采用依据包含完整主文、完整审查与作者回应，以及已记录的来源字段/范围接收；不称所有 metadata 巨型报告逐行全文阅读或全部旧祖先重验。当前直接核对范围与实际失败/恢复写入各接收报告。作者的 prefreeze 分隔符修复、撤回的两条旧想法，独审的显示恢复，root 的路径/metadata 恢复和共用接收工具的首次失败历史都保留，未清除或转记为数学修补。无数学程序、无 received-helper 执行/import/source/adaptation，self-written Python 仅作先全文阅读的 metadata/text 管理并经 UV 执行。

## 7. 发布边界

本批次只向 Ising3.3.3 增加完整冻结包、两份主文/审查精确别名和本报告，并在三个自身导航文件插入本批说明。原作者、审查、准备和回应文件按原字节保存；原相对/绝对引用的迁移关系在映射中呈现，不改写成新历史。所有其他 unit 地位平等且只读。

准备时实际 `main=4286cb6dc07f85934a8f1e381a9a30d622f36933`，是 FEP 回执 `e1ebb8016889b6ac4690df48eb5afc06eb1a4eca` 后的 peer336 提交；五次成功只读 GET 确认本 unit 树仍为 `9838e4e8134ae2a1a2586276100d31a8458e15a9`。发布前仍需读取当前版本，以 nonforce、expected-parent 更新并保留并发变化。树未变不能证明旧后台完全停机；该状态仍 UNKNOWN，未确认的 Oct8 续接不计成果。GitHub plugin 本轮状态一致，没有因未出现的错误清缓存。发布实际结果及完整固定-ref逐文件读回另记回执，不预先宣称成功。
