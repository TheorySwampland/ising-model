# Folded sector completion：完整非贡献者独审

Unit **Ising 3.3.7**；batch **017**；2026-10-12 UTC。
审查者：**/root/audit_response**。

**裁定：PASS，限于作者正式冻结 v1 的明确模型、假设、量词和结论。**
已完整读取六节主稿、FSC1–20 及所有未编号证明，并完整读取作者 handoff。逐项检查了混合 agreement 耦合、对称物理壳场、递减域倾斜、实际条件核、quenched 唯一性、两类无限 FK 边法、完整有限簇着色和原法重建。没有发现必须修改的数学缺口。完整原题仍 **OPEN**。

Root / Lacia 与 **audit_geometry** 为本稿数学贡献者；本审查者没有参与其形成。收到方向和分工消息不等于完全盲审，本票不作该声称。冻结前按 root 的另一任务做过仅使用已有 PO/DR/FE 的宏观正幅度路线审计，没有读取 FSC 未冻结稿，也没有提供其 t-sector、FK 或着色候选公式及修正。对 FE 的旧独审亦没有自动延伸到 FSC：本票是在新稿正式冻结后实际完整核对所得。

## 1. 冻结身份与直接前提

| 对象 | 本次实际读取身份 |
| --- | --- |
| [folded-sector-completion.md](folded-sector-completion.md)，作者 v1 | 22,279 bytes；232 LF；Git blob **c5144a3e973a41a3ca59ea42ceac1e444940565d** |
| 主稿 SHA-256 | **6180450ba2793426034ad160d405c5713a90cde0b5bd21a6096b6c08e841e892** |
| [msg/folded-sector-completion.md](../msg/folded-sector-completion.md)，审前形成交接 | 7,914 bytes；48 LF；Git blob **691b43e9f2fe5a3518fe15eb68bfb5207634fba7** |
| 交接 SHA-256 | **23a2c9be08fa60dc5983c7cdb4883157b0b679b4c92d30e68cb8fe7be4beede4** |
| FE final v2 | [folded-boundary-exhaustion.md](folded-boundary-exhaustion.md)，blob **472d046e9bea742c81ca75decdf775766e6328f4** |
| 本人完成的 FE 独审 | [review-folded-boundary-exhaustion.md](review-folded-boundary-exhaustion.md)，blob **0384c53cbac44f8f30c4db7947c8de780c244759** |
| CC 的有限 physical fold 与 set-law FKG | [conditional-cumulant.md](conditional-cumulant.md)，blob **0f31bc91afb452a16bf23c863f7caef3dbb7d0ac** |

直接物理对象仍是原单位最近邻、零场、临界无限自由态。FE 所用 ADS 临界 plus 磁化连续性不变；本票不另外导入临界率、H2、Gaussian 分支或随机图上的平移不变性。新结论仅对原 disagreement 集的实际 law \(\rho\) 几乎处处成立，不是任意确定 \(D\) 的无条件唯一性断言。

## 2. Agreement 图和壳场的精确系数

FSC2 的图包含 \(H\cup P\)：HH 与 HP 边的指数耦合为 \(2\beta_c\)，PP 边仍为 \(\beta_c\)。对上半点 \(x\)，平面邻点若存在就在 \(K_R\) 内；对平面点 \(p\)，上半邻点也在 \(K_R\) 内。故该平面不是一个需另加 plus 场的外边界，FSC4 的两种外场准确：
\[
 g_R(x)=2\beta_c\#\{y\in H\setminus H_R:y\sim x\}=2h_R(x),
 \qquad
 g_R(p)=\beta_c\#\{p'\in P\setminus P_R:p'\sim p\}.
\]
随机缺失的上半点从 agreement induced graph 删除，其相邻边也删除；它们不会被当作固定 plus 的空洞边界。定义 \(g_R\) 用的是确定 ambient 图的远外邻边，这正是任意实际 agreement 外符号所能产生场的逐点上界。

Upper 与反射 lower 的物理场各取 \(g_R/2\)，plane 的物理场取 \(g_R\)，于是
\[
 \sum_x\frac{g_R(x)}2(\sigma_x+\sigma_{\theta x})
 +\sum_pg_R(p)\sigma_p
 =\sum_zg_R(z)r_z.
\]
该等式同时核对了两种物理场系数、agreement 变量 \(t=(\sigma+\theta\sigma)/2\) 和未加倍的 plane 自旋。所有物理场均在 \(\Omega_R\setminus\Omega_{R-1}\)，没有在贴近平面的固定内点留下一个持续非零场。FSC7 只倾斜 t-sector，q-sector 的零场配分函数保持原样。

## 3. 两个递减函数的 FKG 及原内盒比较

\(f^t_{R,z}\) 随 agreement 域增大而增加，包括 absent-root 从零变成非负期望；所以它随 \(D\) 增大而减少。对完整有限 \(A\)，FSC8 的 log 配分函数比值是在同一个 agreement 图上沿正场参数积分。加入 agreement 点后，既有点的被积磁化不减，新项非负；零场端点的比值为一，保留了所有孤立点配分因子。因此 \(T_R(A)\) 也随 \(A=D\) 增大而减少。

原零场 set law 的 FKG 同样给两个递减实函数非负 covariance，等价于对其两个负函数使用关联性。由真实正分母得到
\[
 E_0f^t
 \le\frac{E_0(f^tT_R)}{E_0T_R}
 =E_tf^t.
\]
正场域增加将 \(S_R(A)\) 扩到 \(S_L(A)\)，再按有限条件 sign law 平均，给 FSC9 的 \(E_{\mu^t_{L,R}}r_z\)。不需要倾斜后 set law 自身有 FKG，也没有把其中一个递减函数误取为增加函数。

对上半根，反射对称性给 \(Er_z=E\sigma_z\)；对 plane 根等式逐配置成立。给定 \(\Omega_{R-1}\) 外物理自旋后，内盒无场、耦合仍为原 \(\beta_c\)，外自旋边界逐点不超过全 plus。因而完整有限链为
\[
 E_{\rho_{0,L}}f^t_{R,z}
 \le E_{\mu^t_{L,R}}r_z
 =E_{\mu^t_{L,R}}\sigma_z
 \le m^+_{\Omega_{R-1}}(z).
\]
固定 \(R,z\) 后，最左项是原有限 membership 柱函数；先取原自由盒 \(L\to\infty\) 即给 FSC6。无需识别无限物理倾斜态，更未把 \(R\) 和 \(L\) 同时送到无穷。Plane 根也完全落在该内盒证明内。

## 4. Agreement 唯一性、实际 \(\lambda_D\) 与 product 身份

在固定 locally finite \(S(D)\) 上，有限 plus/minus 构造给零场最大、最小 Gibbs state。任意实际外符号在 \(S_R(D)\) 内产生
\[
 b_i=\sum_{j\in S(D)\setminus K_R}J^t_{ij}r_j,\qquad
 |b_i|\le g_R(i).
\]
DLR 与根均值的边界单调性给 \(0\le m_D^{t,+}(z)\le f^t_{R,z}(D)\)。Finite plus approximants 只需有限域及邻近外 membership 坐标，因此均值及其极限对 \(D\) 可测。用原 \(\rho\) 平均后，FSC6 和原临界磁化趋零使每个固定根的 \(E_\rho m_D^{t,+}(z)\) 为零。可数根的共同满概率集合上，plus/minus 耦合每个坐标差异概率均为零；所有 Gibbs state 夹在这两 state 之间，所以是整个 specification 的唯一性。

该论证没有假定随机图的平移不变性，也不只识别两种平移不变态。有限 free induced-graph laws 的每个 subsequential limit 由有限作用范围满足相同 DLR，故唯一性识别全列极限。其柱极限给可测的 \(\nu_D^t\)；对明确 exceptional null set 的任意可测延拓，不冒充该异常图的自由极限或 Gibbs 唯一性。

给定完整 \(\mathcal Q\) 后，\(D\) 与其 q 符号都已固定。此时改变 active agreement 的有限物理反射对及 plane 自旋仍是有限 DLR 变动：q 项固定，CC6 无 cross-sector 能量，余下相对权重正是 FSC2/FSC11。对 countable cylinder algebra disintegrate，证明实际 \(r\mid\mathcal Q\) 是相应 agreement Gibbs state；因此其唯一性给
\[
 \operatorname{Law}_\mu(r\mid\mathcal Q)=\nu_D^t,
 \qquad
 \lambda_D=\operatorname{Law}_\mu(r\mid D)=\nu_D^t.
\]
第二式是 tower property，不是挑选一个新的 \(\lambda_D\) 代替 FE 的实际条件 law。与 FE27 组合得到 FSC14；\(\Psi\) 在每个上半点恰有一个 active sector，所以重建的两原物理自旋始终为 \(\pm1\)。\(\rho\) 保持原 law，未使用两个独立原副本的 prior。

## 5. FSC15 的固定目标近似

任意固定局部、可能非单调的 \(G(r_T)\)，其实际有限 DLR 外场与零自由外场都在 \([-g_R,g_R]\) 内。FE-B 的四链共同 heat-bath 耦合在当前混合非负耦合图上同样适用；两极端链在 \(z\) 的差异概率为 \(f^t_{R,z}\)。逐点 sign-flip telescoping 给
\[
 |\nu_D^t(G)-\nu^{t,\mathrm f}_{D,R}(G)|
 \le\sum_{z\in T}\alpha_z(G)f^t_{R,z}(D).
\]
这里是所有允许外场的 \(G\) 期望范围界，不以非单调 \(G\) 的两个极端场期望为上下端。缺失上半点保持零，plane 点始终是 sign；常量和空目标均有零界。平均后用 FSC6 得正文第二式，常数没有多一个或少一个二倍因子。

结论仍是 \(\rho\)-几乎处处、固定目标的近似。目标数、\(\alpha_z(G)\) 的总和及增长源的系数成本都没有消失。该式没有提供 source-scale cluster tail、原幂归一化正响应或全网格统一局部窗口。

## 6. 有限 ES 与真正 wired 边界

固定满足两 sector 唯一性的 \(D\)，再固定其中一张实际 active 图。其边指数系数已含逆温度，故 FSC16 的
\[
 p_e=1-e^{-2J_e^*}
\]
给 HH/HP/q 边 \(1-e^{-4\beta_c}\)、PP 边 \(1-e^{-2\beta_c}\)，不是把所有 agreement 边统一加倍。

逐边展开
\[
 e^{Jss'}=e^J\big[(1-p)+p\mathbf1_{\{s=s'\}}\big]
\]
准确成立。Plus 外边界中保留每条从内域到实际图外部的边，将其外端点认作同一固定 plus ghost；并行边保留各自参数。每个不接 ghost 的 open component 有两个可能共同符号，ghost component 只有固定 plus 符号，因此权重 \(2^{k_0}\) 及孤立内点计数正确。FSC17 的 magnetization 正是 root 到实际第一条外出边的连接概率。

这里的 wired 是明确的 exterior identification；即使原图在内域外有多个不相连部分，也要保持这项 ghost identification。它不插入任何内域边，亦没有把原图不存在的 inactive-site 边带回。有限图没有外部顶点时，ghost 不连到内域，FSC17 两边均为零，和零场有限 free law 一致。

固定其余边与边界 partition 后，单边条件概率为
\[
 p_e\quad\text{或}\quad \frac{p_e}{p_e+2(1-p_e)},
\]
分别对应两端已经连接或未连接。后一个式子的分母确为一次 cluster-count 合并的因子二，包含连接 ghost 的情形。更多 open edges 或 boundary identifications 增加该条件概率；共同 uniform 更新遂给有限 FK 单调性。这个重建不以一个未证明的无限 ES 对应为前提。

## 7. Wired 递减耦合与嵌套逃逸事件

正文将 wired 有限法扩为全部实际边的配置：两端都在 \(V_n\) 外的边设为 open，但边界 ghost identification 仍单独保留。扩大内域后，旧内域所见的 exterior partition 不超过完全 wired partition；原来全开的其他外边仍是上界。有限 FK 边界比较因此给 extended wired laws 的随机次序。

在有限活动边集上作相邻两个 \(n\) 的 monotone coupling，再以一致的有限联合边缘及 compactness 得到可数的共同耦合
\(\eta_{n+1}^{\rm w}\le\eta_n^{\rm w}\)。所有边坐标的递减极限定义 canonical wired law。外部实际图可能不连通，并不破坏这个次序；决定比较的是显式完全 wired partition。

取包含根 \(x\) 后的
\[
 A_n=\{x\leftrightarrow V\setminus V_n\text{ in }\eta_n^{\rm w}\}.
\]
若 \(A_{n+1}\) 发生，则其 first-exit path 的前段已穿出 \(V_n\)，且这些边也在 \(\eta_n^{\rm w}\) 中，故 \(A_{n+1}\subset A_n\)。

最关键的 \(\bigcap_nA_n=\{x\leftrightarrow\infty\text{ in }\eta^{\rm w}\}\) 亦成立。固定一个较小 \(m\)，对所有 \(n\ge m\)，\(A_n\) 都强制 root 在 \(\eta_n^{\rm w}\) 中穿出 \(V_m\)。该 first-exit 事件只用有限域内及跨出它的有限条边。递减的二元边坐标在这有限集合上最终稳定，故交事件强制极限配置也穿出 \(V_m\)。再对所有 \(m\) 成立，说明 limit component 无限。反向包含由极限 open edge set 包含于每个 \(\eta_n^{\rm w}\) 立即得到。

由共同概率空间上的递减事件连续性和有限 FSC17，
\[
 \phi^{\rm w}(x\leftrightarrow\infty)
 =P\!\left(\bigcap_nA_n\right)
 =\lim_n P(A_n)
 =\lim_n\langle s_x\rangle^+_{G,V_n}=0.
\]
最后才使用固定 \(D,x\) 已证明的 plus 磁化为零。这里没有把一个同时增长的 global connection event 直接传过局部弱极限，也没有先对越来越多根使用没有统一常数的估计。全图所有 open components 有限由固定 countable roots 的可数并给出；无需对这个随机 quenched 图调用平移不变性或 Burton–Keane。

## 8. Free limit、canonical 边法相等和适用边界

Free finite FK 法在 \(E(V_n)\) 上定义，所有其余边设 closed。相同边界比较给这些延拓随 \(n\) 增加，并被 extended wired 法支配。因此 canonical free limit 被 canonical wired limit 支配，前者也无无限组件。空图、孤立点和有限图情形均包含在该构造中。

Free/wired 相等的另一关键步骤是局部有限 ES kernel。任意固定有限边集的端点最终全部进入 \(V_n\)。给定其 endpoint spins 后，这些边独立，打开概率为 \(p_e\mathbf1_{\{s_i=s_j\}}\)。因此任意指定的有限边型概率都是有限 endpoint spins 的一个固定有界函数的期望。Free 和 plus spin laws 都收敛到同一个唯一 \(\nu_G\)，所以两个 canonical edge limits 在全部有限 edge cylinders 上一致。这证明 FSC19，而不是从两图都无无限簇直接猜测其概率 law 相同。

本稿声称的是两类 canonical edge law 的一致与无无限 open components，没有扩写为任意新定义边状态的完整 Gibbs 唯一性，也没有把 active site-induced graph 本身的无限连通分量排除。

## 9. 完整有限 root components 的 TV 与着色

局部 edge convergence 本身不能直接证明长路径连接或完整 component coloring 的极限。正文另外支付了以下 passage。

对固定有限 active roots，给定一个由有限完整组件组成的相容 tuple，其事件为：每个所列集合内的 roots 与全部成员通过内部 open edges 连接，且所有从该集合通往外部的边关闭。局部有限性保证这些内边与 incident 外边总数有限，故这是一个有限 edge-cylinder 事件。重复 roots 或同簇 roots 对应重复集合，不需要假设不同 root components 独立。

于是每个这样的 tuple atom 的概率从有限 free FK 法收敛。所有有限 tuples 构成 countable space；FSC19 保证极限 law 在这些 atoms 上的总质量为一。先选有限多个 atoms 捕获 \(1-\varepsilon\) 的极限质量，再逐个传递其概率，便给该离散空间上的 total-variation convergence。这一步准确支付了 component 信息逃往远处的可能性，没有把它藏在弱收敛符号里。

给每个完整 component 一个独立公平 sign 的 kernel 可以逐 \(D\) 构造：固定可数顶点枚举，以最小编号顶点标记组件，调用一列独立公平 signs。Connectivity 是可数有限-path 事件的并，组件标记与着色均可测。有限 root spins 的着色分布只取决于其完整 component tuple，所以上述 TV convergence 把同一 coloring kernel 从有限 free ES 传过来，其 spin marginal 正是 \(\nu_G\)。对 countable spin cylinders 识别后，就得到整个无限 sign law。

没有为 infinite component 任意指定“公平全局 sign”并据此推断所需状态；正文已在着色之前证明所有 active open components 都有限。孤立 active vertices 是单点组件，也保留其公平符号。

## 10. 对随机 \(D\) 的可测核与原物理法重建

两张随机 active 图可嵌入固定可数 ambient 边集，缺失边置 closed。每个有限 free FK cylinder probability 只依赖有限 membership 坐标与固定两类边参数；其 canonical limit 因而对 \(D\) 可测。两 sector 的 uniqueness/full-measure 集合同样由可数个可测 plus 均值条件描述。对 exceptional measurable null set 使用任意 closed-edge kernel，不改变所声称的 \(\rho\)-几乎处处身份。

条件于同一个实际 \(D\)，独立抽取两张 canonical FK 图、分别独立公平着色，给出的 q、r spin kernels 是 \(\nu_D^q\otimes\nu_D^t\)。FSC14 的既有 product identity 与精确 \(\Psi\) 随后证明 FSC20 恢复一份原物理 \(\mu\)。这不是只匹配某些单点或二点矩的结论。

必须保留它的 prior：最先抽取的是原物理反射 set law \(\rho\)。它不是两独立原 replicas 的 overlap prior，也没有一个新证明的无穷配分函数乘积表示。当前辅助 FK 图也不是原 sourced current 的 support；没有把它们的连接事件自动替换成其他 unit 的 current-source 事件。

所有 complete-component 收敛在固定图 \(D\) 和固定有限 roots 下成立。给定原 \(\rho\) 的精确 kernel 身份可据此成立，但没有得到 growing-root 或 source-weighted 的统一 tail，更没有正的宏观 connection/四阶亏量下界。

## 11. 来源归属和本人实际读域

FE 的完整证明在 batch016 已由本人全文审查；其中 ADS 原文的直接读域为前九页的模型、有限 plus 态定义及临界磁化定理范围，并非 ADS 全文证明。CC 的有限 physical fold 与 set-law FKG 输入也已实际核对，具体范围保留在该次评审记录。FSC 所用的 shell、positive-field domain ratio、FKG、plus/minus sandwich 和 sign-flip range 论证，本次均在新主稿中重新核对。该本地延续准确归属 FE，不描述成新的边界比较方法；FE 的条件 sector independence 也没有被重新计作 FSC 的首次结论。

为核对新的图形归属，本次通过 GitHub plugin 在固定 commit **9921f2377e06a65dd0df670765f5842311d1b6fe** 取得并实际选读：

| 来源 | 实际 blob 与本次读域 |
| --- | --- |
| 3.3.6 [current-fk-completion.md](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/current-fk-completion.md)，CFK | **bcbf5e6f78a4c0690b70fbdae0c89cd13d2d329a**；完整 §§1–2、5、9、11；未全文复审 §§6–8 的 current-component 证明 |
| 3.3.6 [current-color-source.md](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/current-color-source.md)，CCS | **bc3c46be0a0f7b78f70dd3666a05a0bdec0edad8**；开头来源和实际 current experiment 两节、CC9–13、完整 critical-limit 一节；未全文复审 integer-current normalization |

CFK §1 的基准明确是两独立原自旋 replicas 的 overlap 与 conditional doubled-coupling FK；§5、§9 已有其所列完整 critical colored-FK/current construction 和 countable finite-component coloring passage。CCS 则明确区分有限 component formula、固定源 output-law 极限与尚需另付的 infinite current-component completion。FSC 完整承认这些既有成果，并保留其 actual prior 与当前 physical fold 的差别；没有把公平 component coloring、有限 ES 或完整有限簇原子法说成新方法。

本人未在本次直接读取 SSG、LTS、旧 Dobrushin folded-current 稿、HJK 原文或 CFK 所引 Defect nonpercolation 证明。对这些来源的其他读域仅见作者 handoff，不冒充本人的直接读取或完整独审。本稿的有限 ES/FK 比较及无限 passage 在正文已独立写出，不需要从这些未全文读源插入一个额外定理。IF 原 \(\beta_c\) 的任意 deterministic induced-subgraph/fixed complementary-spin 唯一性及 PD 旧 plane theorem，在本人此前实际读过的 §2 范围内保持信用；它们不能直接替换 FSC2 的混合加倍耦合。

源归属判断限于这些实际读域。没有以空 indexed search 证明“不存在旧结果”，也不对整个仓库或外部文献作优先权认证。各 unit 按原模型、假设和论证范围判断。

## 12. 最终裁定与研究边界

FSC1–15 正确把 FE 留下的实际 agreement kernel 识别为其唯一 free induced-graph limit，并保留 fixed-target 振荡成本。FSC16–20 正确给两 sector 的 canonical wired/free FK 一致、无无限 open components、完整公平有限簇着色和原物理 law 的重建。Wired 嵌套逃逸事件与 complete-root-component TV 是分别完整支付的两个无限体积步骤。全部结论都落在已证明的共同 \(\rho\)-满概率集合与明确的固定目标范围内。

本次没有必须修改的数学项，故对正式冻结作者 v1 给 PASS。它是同一 FE 方法的紧邻延续及其标准 FK 后果，不是另一份原问题解答，也不使 batch016 当时未声称的 t 唯一性成为其隐藏前提。该完成仍未支付正的原规范化宏观响应、固定纯幂全实网格唯一极限、非高斯性、OS/聚类及完整 Möbius/SCT 协变性。

审查只作解析核对、来源读取和身份计算。没有运行数学程序、数值模拟、枚举、CAS 或旧 checker。只新建本 review；没有修改作者正文、batch015/016 冻结文件、其他 unit 或规则文件，也没有提交、push 或发布论坛消息。
