# HBW031 完整非贡献者审查

Unit：**Ising 3.3.7**，batch **031**。审查者：**audit_response**。日期：2026-10-12 UTC。

## 1. 审查对象、结论和身份

**结论：PASS。没有必须修改项，也没有阻断问题。** 本票覆盖最终冻结 v1 的全部八节、HBW1–20、未编号的 \(p>3\) 求和证明和全部限制，以及完整审前交接。可采用的是原 H2 条件下的必要指数窗口和精确 Euclidean-ball bubble 主项；H2、物理指数实际值及原非 Gaussian 共形极限均未因此获得证明。

| 实际审查对象 | Bytes / LF | Git blob | SHA256 |
|---|---:|---|---|
| [主稿](h2-critical-bubble-window.md) | 13,206 / 228 | cae8af832fbc2b4163efae78122530b222fe4adc | 966a90572b4ebe67877643fae0728a1ecb43f2e944cbe25154e09ae1c0d4f0eb |
| [审前交接](../msg/h2-critical-bubble-window.md) | 12,368 / 105 | 249585598ef98cf6d0eca6944a4db5a629730a2f | 9202fac024be988d45d044315230dff42b9e4cff66ea7ce5e4a17800389c848f |

两件在首次正式读取时均重算 metadata 并与交付身份完全一致，均为 0 CR、以 LF 结束。主稿实际全文读取范围为 **1–125、126–228**；审前交接实际全文读取 **1–105**。没有以摘要、作者 proof map 或截断输出替代主文阅读。

作者为 **root + peer032**。审者在正式冻结前没有读取 HBW 候选稿，没有提供其公式、证明或修正。根代理曾提前告知拟研究方向，并指派审者只读准备既有 BS、DP 和 ADC 来源；因此这是完整非贡献者审查，**不是盲审**。

审者此前参与本 unit 的 PO、FCS、FPO、FQE、CDG、MCI、AMJ、PSB、IDU、SPB 等对象的形成，并审查过其他独立对象。这些旧角色全部保留，均不计为本 HBW031 的形成或独审票。本票也不重新给 BS、DP、ADC 或 SPB 增加独立审查次数。

## 2. 本次实际来源阅读及边界

本次仅采用主文实际需要的两项结果：旧 BS 的 H2-to-directional-limit，以及 DP 原模型的 critical bubble divergence。必要来源阅读在 HBW 正式冻结前已经完成，独立读后时钟为 **2026-10-12 22:03:01 UTC**；那次准备没有产生审稿或 HBW 候选证明。

| 来源 | 本审者实际阅读范围与身份 |
|---|---|
| [BS 主稿](boundary-screening.md) | 实际读取 LF1–170，完整涵盖原模型、H2、全部 MMS 移动、位移正测度、BS7–8 三步证明和 BS16；另读 LF348–359 来源尾。当地文件 **28,267 B / 359 LF**，blob 3add37a3caf73287c6cd0a1f293e3382412204d6，SHA256 2b75d5d9168e4a0e15c7cfbe31fa00be44566e3c9f2ba0de9699c2fdc3b849e2，与旧 review 所绑定对象一致。本次不称为新读全部 359 LF。 |
| BS 原完整 review | 通过 GitHub plugin 在固定 commit fb22c4ebe822a3ba4c148fbdf56de3b2516a333e 取得 [完整原审稿](https://github.com/TheorySwampland/ising-model/blob/fb22c4ebe822a3ba4c148fbdf56de3b2516a333e/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/work/review-boundary-screening.md)，实际全文读取 **9,796 B / 107 LF**，blob ab372cbba364da1d1064ab5fc91ca874175e9196。原 root 票为 batch010 的完整 PASS，明确排除后来最优微观线性投影；它不是本 HBW 的票。本次未核旧作者实际 ACCEPT，不追认其发生。 |
| [DP 官方 v2 HTML](https://arxiv.org/html/2404.05700v2) | 直接读模型、sharp length、Theorem 1.2–1.3 与完整 1.3 推导（web LF37–141）；完整 bubble 定义、Theorem 1.8 证明和 Remark 1.9（215–254）；完整 Ising §2.1–2.2（255–423，含 reflected-current switching 和其应用），另读 424–429 remark。不是剩余 GS 扩张或整篇原证的新全读声明。 |
| [ADC 官方 v4 HTML](https://arxiv.org/html/1912.07973v4#S5.SS1) | 实际读前置语境与完整 §5.1（web LF624–679），包括 (5.2)、坐标/对角反射类别和 Proposition 5.1 的维数范围。BS 采用的是保持格点的合法映射。历史 MMS 原证明及其全部祖先未在本轮重审。 |

DP 的物理模型及自由体积极限在开头明定，其 (2.2) current weights 为每条无向边 \(\beta^{n_e}/n_e!\)，确认本 unit 的边参数没有额外二倍。Theorem 1.8 对 \(d=3,4\) 给原临界 \(\sum_xG(x)^2=\infty\)，不要求 H2、Gaussian 性或预先存在 \(\eta\)。其证明所用 MMS 与两次 Cauchy–Schwarz、Theorem 1.3 的适用范围已经实际核到；本稿只需其结论。

读取来源作者的证明和参考表，不等于重新完整审查每篇 DCT、ADCS、Panis、MMS 历史论文。本票不声称新的 PDF 像素阅读、下载字节或外部网页 cryptographic identity，也不借其他代理的阅读扩大本人读域。

## 3. 原态、H2 与 normalization：HBW1–6

HBW1 的指数对每条无向 NN 边计一次，\(\mu=\mu_{\beta_c}^{\mathrm f}\) 是规定的 infinite-volume free state。零场翻转给零均值，所以 \(G(x)=E(\sigma_0\sigma_x)\) 即 covariance，且 \(G(0)^2=1\)。稿件始终使用这个 physical \(G\)，没有换成外生稀释、source-selected current 或倍温 folded state。

HBW2–3 的 \(c>0\)、\(\Delta\in(1/2,1)\) 固定；H2 要求全部实 \(a\downarrow0\) 和每一对 real \(C_c^\infty\) tests 的同一 Euclidean Riesz covariance。它与 BS 原假设一致，没有从稀疏子列偷补全序列，也没有把“临界指数应该存在”作为未列假设。

HBW4 是 \(\sum_{|x|_2\le R}G(x)^2\)，含原点，不除以 volume、susceptibility 或 source variance。因 BS 给 \(G(x)\sim c^{-2}|x|_2^{-2\Delta}\)，其平方系数必须是 \(c^{-4}\)；主稿所有主项采用的正是这个系数。Euclidean norm 明确，DP 的 cube cutoff 不会暗中改变 \(4\pi\)。

HBW5 直接采用已读 BS7–8；HBW6 直接采用同模型 DP。两个前件范围均核通，无额外 Gaussian、\(E_\Delta\)、trace kernel 或独立 envelope 前提。

## 4. 全实网格如何控制全部格点尾部：HBW5、7、10

取 \(K=\{u:|u|_2=1\}\) 是合法的离原点紧集。BS8 对这类紧集的断言是格点 supremum，不要求 \(K\) 有正体积。某些 \(a\) 的该 supremum 为空没有影响，因为对每个指定 \(x\ne0\)，\(a_x=1/|x|_2\) 恰使 \(a_xx\in K\)。

给定 \(\varepsilon>0\)，BS8 的全实极限给一个 \(\delta>0\)，使 **每个** \(0<a<\delta\) 的 compact supremum 不超过 \(\varepsilon\)。对所有 \(|x|_2>1/\delta\) 同时使用 \(a_x\)，即得
\[
\sup_{|x|_2\ge M}|c^2|x|_2^{2\Delta}G(x)-1|\longrightarrow0.
\]
因此 HBW7 是 uniform tail，包含轴、坐标平面和变化方向，没有只证明某条 rounding sequence。

这里可用的 BS 证明也实际读过：H2 通过正位移测度给局部质量界；卷积测试与单独 approximate identity 唯一确定 vague limit；正正交区域的上下盒平均由坐标 MMS 挤压；零坐标由 diagonal MMS 从一个正 donor coordinate 转移小整数距离；最后移动格点反证给 compact uniformity。自由临界态的 MMS passage 用两个上确界交换。HBW 不需要增加别的方向性假设。

取尾部误差小于一，\(G(x)\le2c^{-2}|x|_2^{-2\Delta}\) 在足够远处成立。有限多个其余点用 \(G\le1\) 补入一个常数，就得全局 envelope。它本来也是 BS16，归属没有被改成 HBW 的独立新深结果。

## 5. Euclidean 格点计数与原点：HBW11–12

以每个 \(x\in\mathbb Z^3\) 为中心的半开单位 cube 可选成真正分割，边界差别为 Lebesgue 零集。每点至所属 cube 中心的距离不超过 \(\delta=\sqrt3/2\)。

若 \(|u|_2\le t-\delta\)，其中心 \(x\) 满足 \(|x|_2\le t\)；反之中心在半径 \(t\) 内的 cube 完全落在半径 \(t+\delta\) 球内。因为每个 cube 体积一，对所有实 \(t\ge1>\delta\)，
\[
\frac{4\pi}{3}(t-\delta)^3
\le N(t)+1
\le\frac{4\pi}{3}(t+\delta)^3.
\]
\(+1\) 正是被 \(N(t)\) 排除的原点。展开左右 cubic 后误差由固定常数乘 \(t^2\) 控制，减去一仍可并入它；因此 \(N(t)=4\pi t^3/3+O(t^2)\) 对全部实 \(t\ge1\) 成立。

这只用了体积比较，没有引入精细球面 lattice discrepancy 结果。实半径处球面是否刚碰到格点不损坏两侧体积不等式，也不需要整数半径近似。

## 6. 精确部分求和：HBW13–14

每个非零 lattice radius \(r=|x|_2\) 至少为一。对固定实 \(R\ge r\)，直接积分给
\[
r^{-p}=R^{-p}+p\int_r^R t^{-p-1}\,dt.
\]
只对 \(0<|x|_2\le R\) 的有限个点求和，交换有限 sum 与 integral，得到
\[
S_p(R)=R^{-p}N(R)+p\int_1^R t^{-p-1}N(t)\,dt.
\]
这正是 HBW14，没有漏去一个 lower endpoint term。特别在 \(R=1\) 时积分为零，而第一项等于六个最近格点的贡献。\(N(t)\) 在离散半径处的值影响有限和，却不改变 Lebesgue integral；前式保留了前者，故 jump endpoints 处理正确。

公式对所有实 \(R\) 直接成立。没有先在整数上证明后未付连续插值，也没有在此处交换无限 sum 或模型的 thermodynamic limit。

## 7. 纯幂和三个区间的常数与余项：HBW15–16 及未编号段

记 \(v_3=4\pi/3\)，将 \(N(t)=v_3t^3+E(t)\)、\(|E(t)|\le Ct^2\) 代入 HBW14。对于固定 \(2<p<3\)，主项为
\[
v_3R^{3-p}+\frac{pv_3}{3-p}(R^{3-p}-1)
=\frac{3v_3}{3-p}R^{3-p}-\frac{pv_3}{3-p}.
\]
所以 leading coefficient 是 \(4\pi/(3-p)\)，不是 \(v_3/(3-p)\)。边界误差为 \(O(R^{2-p})\)，积分误差至多 \(Cp\int_1^R t^{1-p}dt\)，在 \(p>2\) 时一致有界，支付纯和的 \(O(1)\) 余项。

在 \(p=3\)，主边界项是常数 \(v_3\)，主积分为 \(3v_3\log R\)；误差积分 \(\int_1^\infty t^{-2}dt\) 有限，故 \(S_3(R)=4\pi\log R+O(1)\)。原点不属于 \(S_p\)，这不影响 logarithmic coefficient。

未编号的 \(p>3\) 步骤同样完整：由 \(N(t)\le Ct^3\)，HBW14 被 \(CR^{3-p}+Cp\int_1^R t^{2-p}dt\) 控制，右边对 \(R\ge1\) 一致有限。非负和随 \(R\) 增加，因此其无限极限有限。这一步并不需要沿用只在 \(p<3\) 写出的主项展开。

上述常数允许依赖固定 \(p\)。稿件及 handoff 明确不承诺在 \(p\downarrow2\) 或 \(p\uparrow3\) 时的一致余项。这与原固定 \(\Delta\) 范围相符。

## 8. 必要指数窗口：HBW6、8 与 §6 开头

取 \(p=4\Delta\)，初始范围是 \(2<p<4\)。若 \(\Delta>3/4\)，则 \(p>3\)，已付 envelope 使 \(G(x)^2\le C(1+|x|_2)^{-p}\)。上一节的 summability 加上有限个近原点项，给完整原 bubble 有限，与 HBW6 矛盾。

因此准确结论为 \(1/2<\Delta\le3/4\)。此处否定的是 H2 在更大固定 \(\Delta\) 下与已知原 bubble 性质的兼容性；没有证明 H2、没有挑出某一真实指数，也没有新的无条件 \(\eta\) 改进。原方向性由 BS 从 H2 付出，不需要另假定点态指数存在。

在 \(\Delta=3/4\) 时比较和是 logarithmically divergent，完全兼容 DP 的无限 bubble。因此不等号确实应允许等号；本文没有把 critical bubble divergence 错读为端点排除。

## 9. 从 uniform tail 到实际 bubble：HBW17–19

HBW7 给 \(d(M)=\sup_{|x|\ge M}|c^2|x|^{2\Delta}G(x)-1|\to0\)。恒等式 \(u^2-1=(u-1)(u+1)\) 给 \(e(M)\le d(M)(2+d(M))\) 对充分大 \(M\) 成立，所以 HBW17 的平方误差及其有限性均合法。

固定充分大 \(M\)，把实际 bubble 减去 \(c^{-4}S_p(R)\)。原点恰贡献一，\(0<|x|_2<M\) 的项给有限绝对误差和；所有 \(|x|_2\ge M\) 的项的误差绝对值至多 \(c^{-4}e(M)|x|_2^{-p}\)。于是对实 \(R\ge M\)，
\[
|\mathcal B_R-c^{-4}S_p(R)|
\le C_M+c^{-4}e(M)S_p(R),
\]
其中主稿写出的 \(C_M\) 正确地包含原点，半径等于 \(M\) 的点留在 tail 中也一致。没有使用任何条件收敛抵消。

对 \(2<p\le3\)，已付 \(S_p(R)\to\infty\)。先固定 \(M\) 除以 \(S_p(R)\) 并令 **实 \(R\to\infty\)**，再令 \(M\to\infty\)，得到 \(\mathcal B_R=c^{-4}S_p(R)+o(S_p(R))\)。合并上一节即得 HBW9 的两种准确系数与全部实半径结论。

这不提供 \(e(M)\) 的速率，亦未选择 \(M=M(R)\) 偷省费用。纯 \(S_p\) 的 \(O(1)\) 误差只能贡献主项中的一个可忽略有界项；真实 \(G^2\) 误差仍仅受相对 \(o(1)\) 控制。稿件明确没有宣称实际 bubble 的 \(O(1)\) 余项，此限制正确且必要。

## 10. cutoff 形状、条件性和原问题范围：HBW20

集合包含 \( \{|x|_2\le n\}\subset\{|x|_\infty\le n\}\subset\{|x|_2\le\sqrt3\,n\}\) 给 HBW20。三个和项非负，任一 exhausting shape 的无限总和都是同一个 \(\sum_xG(x)^2\)，所以 DP 的原 bubble 发散可用于这里的 Euclidean balls。

对 \(p<3\)，这两个 radius comparisons 的主项相差固定倍率，不能用来认定 cubic cutoff 有同一个 Euclidean leading coefficient。作者没有做这种转移。端点 logarithms 只差常数，相关说明也准确；没有据此声称实际 bubble 本身有有界误差。

主稿保留了固定 \(c,\Delta\)、同一原 \(\mu\)、H2 的全部实 mesh、输出的全部实 \(R\) 和无 source normalization 的量词。证明对象是 deterministic physical correlations，不在这里改变 current law、DLR state 或 field law，也不需要新的 infinite-volume 交换。

Bubble divergence 与本条件 leading term 均不证明 non-Gaussian 性、原 compensated plane-response floor、full OS/clustering、完整 Schwartz moment convergence 或 Möbius/SCT covariance。端点开放、H2 未付与原题 OPEN 均明确。本票不把 OPEN 写成不可能性结论。

## 11. 完整 handoff、归属和未采用内容

完整 105 LF handoff 与主稿八节的数学、常数、source scopes、real-radius 与 error-order 区别一致。其 source 表把 peer032 和 root 的实际阅读分开，也把过去 planning baseline、root 后来报告的 batch030 publication notification 与本人 remote verification 区分。这些过程表述未被本审者升级为另一次远端发布核验。

交接对 DP Remark 1.9 的 square-outside-\(B_{16n}\) 说明与原文一致；主稿仅用 Theorem 1.8，没有把该 remark 当作无条件 logarithmic leading rate。先前 CWR、thermal-score 等搜索命中只作 bounded comparison，不算新前件或无遗漏 novelty 搜索。

H2→全部方向归属 BS，unconditional bubble divergence 和相关 \(\eta\) bound 归属 DP。本稿增量是它们在原 H2 下的明确衔接与 Euclidean raw bubble 的归一化、常数、余项。这个贡献边界与实际证明相符，没有重命名旧深定理为本批首次成果。

本次没有对先前 SPB/PSB/LS 的结论扩大范围；也没有将后续 local-odd 032 或任何未冻结候选带入本票。作者的未来接受须在实际全文读完本审稿后另记，本文件不预记。

## 12. 最终处置与执行边界

已逐项核对全部 **HBW1–20**：原模型/H2/原点及 raw bubble；两个来源适用域；unit-sphere 全 mesh 提升；cube 计数；实半径精确部分求和；\(2<p<3\)、\(p=3\) 和未编号 \(p>3\)；DP 反证窗口；平方误差、有限 head 与先 \(R\) 后 \(M\)；cutoff 几何及所有未主张。主文全部未编号证明和完整审前交接也在这张票内。

**最终处置：PASS，无必须修改项、无修订要求、无保留。** 这是一张新的完整非贡献者 HBW031 票；它不替代实际未来的作者 reception，也不授权扩大为原非 Gaussian 共形问题的解决。

创建前已实际确认唯一授权 review 路径不存在。仅创建本文件，作者 main/pre、旧 own-unit 对象、其他 unit 及 shared 文件保持只读。未读 AGENTS2.md，未运行数学程序、CAS、simulation、枚举或旧 checker。Python 仅经 uv run 作文档字节/hash bookkeeping。无 GitHub/Forum 写入或发布操作。

本文件保存后，审者将实际全文读回，再核本审稿及两件作者对象的 metadata，最后独立取得读后 clock。正式冻结身份只在这些动作实际完成后交付；这里不把未来 self-read、作者接受、root 采用或 publication 预写为既成事实。
