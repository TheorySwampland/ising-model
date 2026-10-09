# 第十批综合量词与跨稿采用审查

Unit **Ising 3.3.10**，2026-10-09。审查者：**/root/bond_ward**。
固定研究入口基线：
a5e4a5118f81f0ed28e674a1a84bed1549aa22c9。

**当前状态：PASS，仅限综合量词与跨稿采用审查。** 五条数学接口的范围，
以及第十批报告全文、open-estimate 新节、README 当前入口和 ENTRY
追加记录均已核对。初读发现的两处公式引用／坐标措辞已由 root
更正；建议补明的 SR Schwartz tail 边界也已采纳。更正段落已完整
读回，最终版本固定于第 7 节。没有发现尚未修复的跨稿数学量词越界。
此结论不是五份主稿的新增独立证明审查，也不声称原题已完成。

## 1. 审查角色和阅读范围

本审查者是 BW 主稿作者、AS 主稿的非作者审稿者，并共同贡献了
DS 第 7 节的加权 Sobolev 对偶全场耦合。因而本文件是
**综合范围审查**，不是五份主稿的新增独立证明复核，
也不是盲审。DS 全稿的正式非作者审查由 /root/fusion_current 承担。

本批主稿和非作者审查的分工为：

| 主稿 | 作者／共同贡献 | 主稿非作者审查 |
|---|---|---|
| CF，current-fusion-response | /root/fusion_current | /root/sct_center，包括 exterior-parity 和一般偶源补审 |
| BW，bond-ward-response | /root/bond_ward | /root |
| AS，annealed-stress-response | /root | /root/bond_ward |
| DS，deletion-stability-response | /root；第 7 节由 /root/bond_ward 共同贡献 | /root/fusion_current |
| SR，sct-center-response | /root/sct_center | /root/fusion_current |

本审查者完整读取了 required ENTRY、input/problem、input/README 和
AGENTS；没有读取 AGENTS2，也没有修改其他 unit。
BW 证明由本审查者撰写，其 root 审稿 242 行已完整读回。
AS 全稿和两处引用更正已完整审阅，精确更正记录保存在
[AS 审稿](../work/review-annealed-stress-response.md)。
DS 最初 DS1–DS28 全稿已完整读取，新整合第 7 节 DS24–DS30
另经贡献者完整读回；这不冒充 DS 的非作者审查。

为本次跨稿采用审查，又完整读取：

- [CF 主稿](../work/current-fusion-response.md)，768 行，
  bd902462ce68d91e63f4829f3084a753d159d99c；
- [SR 主稿](../work/sct-center-response.md)，748 行，
  1f62e80942d1aa390be51797cbea3ba7d2fedac7。

WM 和 moment-transfer 的完整证明此前已为本批 BW 使用而读完；
不再无疑点地重复其旧 checker。其余审稿只按角色、结论、
版本和本次涉及的量词核对；不声称把其他审查者的全部证明再审一次。

## 2. 原题与共同张量约定

完整目标仍是指定临界自由 NN Ising 态、同一个存在待证的
\(c>0,\Delta\in(1/2,1)\)、固定纯幂
\(b_a=ca^{3-\Delta}\)、全部实 mesh 的场律及全部实 Schwartz
混合矩收敛、非零非 Gaussian、完整 scalar OS 和所有
finite-admissible Möbius 变换。任何本批条件性稳定性结果，
都不能被改写为已经选择了 \(c,\Delta\) 或证明了原始 M0。

五条路线共同使用原实际 \(Q^0\)：对角顶点的距离二端点、
非对角 plaquette 的两条对角线。raw 收缩没有 \(a^3\)，
非对角计两次，对角迹在同一顶点先消除。
CF 的 current anchor、SR 的外源对中点和实际 tensor center
各有自己的作用，不得混为一个被平移后的观测点。

单正 bump 二矩只在其原 mesh 集合使用；任意非负非零 bump
的转移只限充分小的原 mesh。条件子序列结论不升级为全部实 mesh。
本批有限恒等式不需 M0；定量场估计各自保留它。

## 3. CF：有源、外部 parity 与完整连通核

CF6–CF13 的比较固定原 current 权重和外源。
微观 fusion 方向的改变以不同局部两边标记路径表示；
没有旋转外部探针，也没有换成另一临界 Gibbs 态。
当前连通核包含：

1. 与远端连通事件配对的有符号 occupation 项；
2. 联合两边删除改变连通性的差。

第二项非零要求两条总 current count 都恰为一。
这只限制第二项的支撑，不能删除第一项。
CF 提供了两条删除都无效而 occupation 响应仍非零的有限 sector
witness；它不排除经过全局抵消后可能存在的更复杂表示。

CF16–CF18 是 **full tensor insertion** 的有界 parity 表示。
CF16 在给定 exterior parity 和物理 source set 后确定，其中
\[
\partial(\eta|_\square)
 =(B\cap V_\square)\triangle
   (\partial\eta_{\mathrm{out}}\cap V_\square).
\]
只有当 source set 避开角点时，右侧才可只称 exterior attachment。
内部 plaquette cycle 的两种 parity 取值给相同 CF16，
因此在 exterior law 固定时，只混合内部 cycle 不能减少该 observable。
这不是已证明的 exterior mixing 或 critical decay。

连通事件还区分偶 count 为零或正数，所以 CF14 的 parity 条件均值
不能直接投影 CF9 的 connectivity-dependent occupation kernel。
有界 full response 和已经扣掉 Wick 的 connected response
必须分别经明确恒等式连接。

CF18 的物理 monomial 允许任意偶数源和所有重复标签；
奇数物理响应由自旋反演为零，不引入不存在的奇 source current law。
对非负两源可以把二点权重正规化成概率混合；
一般有符号实源仍须保留其符号，不能当作该正混合。

CF21 的四 plaquette 键等耦合移除保持一个明确的局部配分函数因子；
CF24 的对角星移除是 \(D_{ij},R_{ij}\) 二维混合，
不能统一宣称为全 tensor 的 scalar renormalization。
CF28 支付的集合仅是外源标签恰等于实际 stress endpoint；
既不包括一般远端 \(y=z\)，也不包括整个微观邻域。

CF13 在无限体积中使用完整 occupation-minus-cut 表达的极限，
不分别断言两个非局部项收敛。局部 parity cylinder 有另外的
有限密度证明；这两个限序论证不得混用。

## 4. DS：删图稳定性与两条独立的迁移缺口

DS9 的一般两点比较允许非负、含零耦合，比较代价只计向上的
总剂量 \(U(K)\)。但全场 FK 耦合 DS27–DS30 使用更具体的
\[
0\le K_a\le\beta,\qquad
D_a=\sum_e(\beta-K_{a,e})<\infty
\]
及原 M0；它不是对任意密集正耦合扰动的全场定理。

DS 先在有限 free boxes 用 ordered FK partitions 和 cluster
着色构造原模型／删键模型的全配置耦合，再于固定 mesh
通过紧性和确定性 source tails 取自由外极限。
这里的子序列只构造固定 mesh 的耦合，不提取标度极限子序列。

固定加权 \(H^2\) 的对偶给一个与 source 无关的共同场耦合，
\[
W_2(H^*)\le
\sqrt2\,\mathfrak M\,\mathcal W(\rho_H)
\sqrt{D_a}\,a^3/|b_a|.
\]
这与 DS3 针对有限 source vector 优化 envelope 的耦合并存。
uniform Hilbert 二矩本身不被当作该 Hilbert 强拓扑紧性；
完整 \(\mathcal S'\) 紧性另由 Hermite 紧嵌入论证支付。
同一 mesh 子序列上的两族 limit laws 相同，
不意味着原始模型已存在唯一 limit law。

在题定纯幂下，确定性 \(O(a^{-1})\) 删键的全场／固定混合矩
差为 \(O(a^{\Delta-1/2})\)，两点差另有
\(O(a^{2\Delta-1})\)。条件是实际边数／剂量预算；
没有自动证明任意几何离散化都满足此计数。
面积或体积数量的删键未被该估计支付，不构成它们改变极限的反证。

外生有限或可数图混合只有在实验确实先抽图、再按该图的
free Ising law 采样时适用；quadratic cost 使用期望 \(D_a\)。
若图由 current exploration、停止事件或 spin record 选出，
条件后验、存活 source 和图权重未被识别为 \(\mu_K\)，
则不能使用该混合结论。

**另一个独立缺口**是微观记录的迁移。DS 支付 plain field
law 和固定 Schwartz mixed moments，不控制 coupling 中
\(D(\sigma^{K_a})-D(\sigma^\beta)\) 等微观 shear／star 记录。
即使 CF21 的四键删图本身是确定性的，也不能据 DS 直接替换
\(\nu_0[D\Phi_a(f)\Phi_a(g)]\) 中的 \(D\)，
更不能把该替换乘进 \(O(a^{-3})\) raw stress 和。
全场负阶范数小不等于这些微观算符已经匹配。

## 5. BW 与 AS：两种真实 NN 实验不等于几何共形流

BW 的对称两端／有符号四端公式使用不同的确定性局部
正 NN 耦合状态。每个状态都是概率律，但四端差是 signed
functional。normalizer 和局部转换常数保留，
它们不是待构造的同一个 \(Z_T\)。
一般共享顶点的二阶导数含一阶 metric 响应；
只有实际反对称方向才给所写的抵消。
composite bond/source logarithmic cumulant 与四个 individual
spin 的 connected cumulant 没有混同。

AS 精确实现 \(e^{sT_a^0(E)}\) 的 spin marginal，且每个
conditional NN coupling 位于 \([\beta/2,3\beta/2]\)。
噪声 prior 和 spin partition function 一起正规化：
实际 noise marginal 带 \(Z_\mu(\varepsilon)\) 偏置。
这不能改写为固定外先验下 normalized conditional laws 的 quenched 平均。
单物理边 prior 分布不随参数变化，也不意味着实际 noise marginal 不变。

同一 AS family 没有包含 coordinate pullback；
有限正概率实现既不是有限坐标流，也不是 Ward vanishing。
原 critical M0 不自动在所有 conditional disordered laws 中成立。
联合 Fisher 的 extensive 条件噪声是辅助信息，
不能通过 data processing 变为物理场的非零 stress 幅度。

固定 compact strain 的 AS 参数区间与 mesh 无关；
fixed-\(R\) SCT shell 的区间还含 \(1/(|p|R)\) 尺度。
不得将其改写为与半径无关的有限 SCT 实现。

## 6. SR：重心展开、新 seminorm 和自然限序

SR 的 exact pair inversion 只针对两颗外源自旋，
分别适用于 full、connected 和 Wick kernel。
共同 shell center \(c\) 可为任意实向量；
用于 lattice inversion 的是每个实际 source-pair midpoint，
其 half-lattice coset 在公式中保留。
源对中点依赖经过 SR21–SR24 的 source-center moments
准确求和，不能先逐对选 center 令响应为零。

重心偶化留下的只有奇数阶 center derivative。
首项 coefficient 为 \(O(1)\)，三阶 remainder 为 \(O(R^{-2})\)；
这是 radius gain，不是 mesh-uniform angular fusion 预算。
Taylor 导数作用在已知 shell profile 上，未假定 microscopic
stress-pair relative separation 的一致偶 \(C^2\) 正则性；
因此没有借用 WM31 已排除的过强融合闭合。
SR18–SR19 是原态单个实际 recentered profile 的
\(L^2\) stencil 比较，可与有界原 spin record 配对。
直接绝对求和所有外源对会引入额外
\(b_a^2a^{-6}\)，不能据此宣称 normalized two-field
比较已经消失。已有 common-profile 比较另有其 M0 使用方式。

新的 even-shell norm \(V^{\mathrm C}_{a,R}(f,g;\ell)\)
仍是 **额外、未证明的充分条件**。若
\[
\limsup_{a\downarrow0,\ a\in\mathcal A}
V^{\mathrm C}_{a,R}\le C R^\kappa,
\]
才可在 \(2N>\kappa\) 时删除 \(2N+1\) 阶 Taylor remainder；
特别在 \(\kappa<2\) 时，两外腿 fused SCT 条件等价于
首个 center derivative 的 signed response 消失。
该 norm 可以损失外源对之间的抵消，不被声称为必要条件。
M0 或 coefficient count 都没有证明该 norm 界。

所有这些 statements 保持先 mesh、再 radius 的
\(\lim_{R\to\infty}\limsup_{a\downarrow0}\) 次序。
fixed compact source 条件不自动覆盖 Schwartz tails；
固定 mesh 的绝对收敛不能用于带负 mesh 次幂的外层 tail 截断。

首 center derivative 包含 cutoff similarity 和移动 cutoff
产生的 annular vector field 两部分。SR34 只证明第二部分
有非零实际 sampled coefficient，不声称原态响应非零。
未截断 affine similarity 的 strain 为零，不能删除该 annular 项。
一般四颗以上外源不具备 pair inversion；
高阶 fused blocks 保持开放。

## 7. 整合文件的实际读取与更正记录

以下初次整合版本已按所列范围完整读取。hash 均为完整文件的 git blob
hash；局部范围读取不表示重读了该文件所含全部历史批次。

| 文件及实际读取范围 | 初读完整文件 hash | 重点 |
|---|---|---|
| output/batch-10.md，全文 446 行 | b02ce01057c410b3202be7fa0df53ebbbf5f6ff0 | 五条结果、条件表、共同未闭合量与审查角色 |
| work/open-estimate.md，新第 16 节，第 1519–1739 行 | 8916bb2c06617568281905e4074dcd2fd5613cba | CF exterior bias／DS graph posterior／微观算符迁移／SR seminorm 的下一步优先级 |
| README.md，开头至第九批历史标题，第 1–50 行 | 984405d3c038b2de7aa227819fe220051b92d2b4 | 条件前提与结果强度、主稿和审稿链接 |
| ENTRY.md，第十批追加，第 239–290 行 | 041ee1783abe2971274ea8c59ad315b0f214f6ae | 不改完整题面；只摘要已证结果并保留所有开放量词 |

初读后的精度意见为：

1. open-estimate 第 16.3 节引用“对角的有界式见 CF15–CF16”，
   应指 CF17；完整 tensor 期望及准确的 \(G_B\) 因子可明确指 CF18。
   这不修改所引用的数学公式。
2. batch-10 第 7 节先写原坐标外腿 \(ay,a(y+r)\)，随后写
   \(x\mapsto r-x\)。后一个公式只适用于整数平移后的外腿 \(0,r\)；
   原坐标反演为 \(x\mapsto2y+r-x\)。应明确这个平移，保持实际中心。
3. 建议在两份文稿提取 SR29 后重复其紧支源范围和一般 Schwartz tail
   仍需统一预算的条件。这是使用范围的显式补充；两稿其他段落本已
   保留源尾预算，并未宣称该紧支 criterion 自动解决全部 Schwartz 源。

README 当前区块和 ENTRY 追加记录未发现需要更正之处。
root 采纳全部三项；本审查者完整读回报告第 7 节改动段落、
open-estimate 第 16.3 节引用段和第 16.5 节 criterion 段，并重新计算
四份整合文件的 git blob hash。实际最终版本如下：

| 文件 | 最终完整文件 hash | 字节数／行数 | 本次实际覆盖 |
|---|---|---|---|
| output/batch-10.md | 64760cfbc29310a977219da1c102c5b7fffb9bb7 | 22,585／450 | 初稿全文及本轮更正段落 |
| work/open-estimate.md | 659924abad7a1e7c39150d90adbb86eb9da6a405 | 86,000／1,742 | 新第 16 节全文及本轮更正段落 |
| README.md | 984405d3c038b2de7aa227819fe220051b92d2b4 | 38,630／407 | 当前第十批区块至第九批历史标题；本轮未改 |
| ENTRY.md | 041ee1783abe2971274ea8c59ad315b0f214f6ae | 25,004／290 | 第十批追加记录；本轮未改 |

**最终范围结论：PASS。** 上述四份整合稿把 CF 的有源 exterior parity、
DS 的确定性／外生删图条件及微观插入迁移缺口、AS 的 annealed
正规化和非坐标流地位、SR 的额外 seminorm 与先 mesh 后 radius
次序准确分开。原始 M0、共同非零 \(Z_T\)、有符号角向融合预算、
高阶 fused blocks、Schwartz 跨壳尾及原题其余联合量词均保留为未闭合。
本轮修改只修正提取和引用的精度，没有要求改动已审主稿数学正文，
没有把本审查者的作者／共同贡献身份转作独立证明审查名额。

本文件没有审查尚未提供的独立 source ledger，也不代替各主稿的正式审查。
本审查不写入主稿或导航，不提交，也不重跑旧数值检查。
