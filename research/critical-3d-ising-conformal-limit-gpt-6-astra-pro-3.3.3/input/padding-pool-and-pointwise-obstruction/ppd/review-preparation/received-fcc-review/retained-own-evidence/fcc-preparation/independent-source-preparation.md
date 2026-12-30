# FCC 候选接收前的独立旧来源准备

准备者：/root/main_frontier_audit。日期：2026-10-12 UTC。

## 1. 当前身份与准备边界

本包只处理 root 正式交付的旧来源准备主题：原 augmentation、raw-current 证书与原同池物理响应。至本稿写成时，FCC 正文、公式、证明和 review request 均未交付，也未自行读取。没有访问 next-augmentation-pool-observation 或 root 的 MCE 新稿目录。主题此前已知，因此不宣称盲审。

此前 MPC-v1 的完整非作者审查已经实际冻结并正式交付，之后才开始本准备。MPC 作者正文与本人审查保持原字节；本准备不会改变其结论，也不是新增 MPC 票。Root 正在进行其自己的完整接收和字节核验，不把该行为记成本人的阅读。

本人此前是 MSB、QAC、ACM、MPC 的完整非作者 reviewer。QAC/ACM 的 root 与 selected 共同作者身份仍然明确。本人完整读过 SSG 和 CMS 的正文及另一 reviewer 的完整审查，但不是 SSG/CMS 的独立 reviewer。本轮读取任何旧 review 均只是来源理解，不给该祖先添加新的独立票。

本准备的结果是冻结一组本人理解的精确旧合同，供后续收到完整候选时逐项核对；它没有预设 FCC 成立或不成立，也没有写出新的 FCC 证明。

## 2. 实际来源与去重

本包保留 31 件来源对象，共 6,756 LF：29 件数学主文或 review，另有根 AGENTS 与 SSG 角色 ledger 两件指令/身份文本。逐件字节身份、原位置及真实阅读范围见 retained-source-identities.json 和 source-reading-coverage.json。

本轮首次完整读的是旧 CCS 主文 289 LF 和完整 review 195 LF，共 484 LF。它们此前只在本人的 MPC 包中核过字节，不能回写为本人先前已经全文理解。本次全文读取后，另由本人独立在固定 10ca00b79a25321da9d5e850f9a72963e11e7dde 各作一次完整 UTF-8 GET，实际返回的 Git blobs 与已读副本一致：

| 对象 | LF | 固定 Git blob |
| --- | ---: | --- |
| CCS main | 289 | bc3c46be0a0f7b78f70dd3666a05a0bdec0edad8 |
| CCS complete review | 195 | 3c1af2c1626c00203fc3a792144a357ce8612780 |

此外，本轮完整重读 CFK main350/review211、NFK main246、SSG main421，共 1,228 LF。加上新读 CCS 两篇，本轮完整数学阅读为 1,712 LF。其他 23 件数学对象复用的是本人的既有完整阅读身份，不冒充本轮再次全文读。复用对象的精确 main/review 全文均作为固定字节保留，且逐项链接本人的原范围记录。

新远端仓库读取为 2 次固定正文 GET，0 failure、0 retry；没有为本准备重新遍历 main、其他 unit 或全仓库。身份复制不是语义阅读，metadata 比较也不是数学检查。

本轮另直接打开 HJK arXiv:2506.10765v2 的官方 HTML，核读所需有限图章节、命题和证明范围。实际 URL、返回范围、语义范围及短的本人理解单独记录于 primary-source-provenance.json。没有保存整篇 primary、PDF 或页图，也不把它当成 critical 无限图 completion 的来源。

## 3. 先固定同一个原实验

以下均是已读旧来源中的对象。有限图上，G 是原自由边界、零场、正有限耦合的图。原非负源 w 给出
\[
M_w(\sigma)=\sum_z w_z\sigma_z,\qquad
V=\mu_G(M_w^2),\qquad
\pi(a,b)=w_aw_bG_G(a,b)/V.
\]
Ordered generating marks 按 \(\pi\) 抽样，两个原 currents 的 sources 为 \((a\triangle b,\varnothing)\)，独立 ordered targets 仍按同一 \(\pi\) 抽样。Repeated physical labels、各自整数 counts、零查询的端点及原耦合不能删去。Proper four-source Q 的 source 与 mark prior 是另一个明确实验。

令 \(N=n_1+n_2\)。旧自然核的顺序是：给每个完整 N 分量独立公平的 q 色；在 agreement graph 上按原参数添加 Bernoulli 边得到 \(\Omega\)；给每个完整 \(\Omega\) 分量独立公平的第一副本符号，并令第二副本等于 q 乘第一副本。Isolated vertices 始终计入分量。

这里至少有四种不同记录：原整数 currents 和 marks、它们的 q 着色、augmentation 后的 \((q,\Omega)\)、最后的两份物理 spins。投影关系不允许把这些记录的密度、熵、信息或条件律互相等同。

## 4. CCS 支付的有限归一化及其限界

[CCS main](../../../../../../moments-and-four-component-response/fcc/review-preparation/retained-sources/CCS-main.md) 与 [完整 review](../../../../../../moments-and-four-component-response/fcc/review-preparation/retained-sources/CCS-review.md) 都已在本轮全文读完。关键的有限推导是：固定 total integer current N 后，对每条边的可区分 copies 作 parity splitting。Incidence rank 为 \(|V|-k(N)\)，source-affine class 非空，故分拆数为 \(2^{|N|-|V|+k(N)}\)。Fair component coloring 的 \(2^{-k(N)}\) 精确消去分量数。

由此得到 conditional total-current law 在 \(H(q)\) 上的 coupling 是 \(2J\)，而不是 J。固定 marks 的颜色密度包含一个 \(G_G(a,b)\) 分母；与原 \(\pi(a,b)\) 相乘后，只消去一个原 two-point factor。对角 marks 的 source 虽为空，其 marked vertex 及分量仍在。

CCS 将 fair、forced-plus、forced-minus 的 q 输出识别为其 m、f、g 密度。它的 likelihood-moment、entropy 和 sign-information 公式均是相应输出空间上的公式。全文明确保留 sign-response 项与共同 even variance 的差，不能只用正 sign information 推出正 fourth deficit。

CCS 的 critical 章节首先通过固定 finitely supported source 和 bounded allocation cylinder 的原局部 spin 表达式识别输出律。它没有单独证明 arbitrary infinite current realization 的完整分量着色能通行，也没有靠 cylinder 收敛通过无限连接事件。CC21–22 在该稿本身先是有限盒概率极限；后续 actual infinite event 的身份由 CFK completion 支付。

本准备采用 CCS 的直接有限 current-count reconstruction 以及以上明确输出范围。其另一个 query-bridge 祖先没有在本轮新增全文阅读或独审；该祖先的更广结果不由一条 review 链自动取得本人票。

## 5. CFK 的 augmentation、密度与 critical completion

[CFK main](../../../../../../moments-and-four-component-response/fcc/review-preparation/retained-sources/CFK-main.md) 350 LF 与 [完整 review](../../../../../../moments-and-four-component-response/fcc/review-preparation/retained-sources/CFK-review.md) 211 LF 已在本轮全部重读。

旧单-current augmentation 合同在 coupling L 上使用独立 Bernoulli 参数 \(1-e^{-L}\)，目标 free FK 参数为 \(1-e^{-2L}\)，并条件化 source-feasibility event。代入前节的 \(L=2J\)，实际参数为
\[
p_{\rm augmentation}=1-e^{-2J},\qquad
p_{\rm conditional\ FK}=1-e^{-4J}.
\]
这个操作不增加一条整数 vacuum current。Coins 可以预先在全部原 edges 上独立产生，再只在 agreement edges 使用；正 current support 已经保留，其 coins 可积分为因子一。

CFK F7 的精确 fixed-mark output 为
\[
\operatorname{Law}(a,b,q,\Omega)
=\frac{w_aw_b}{V}\,\mathbf1_{\{a\leftrightarrow b\text{ in }\Omega\}}\,
\mathcal B(dq,d\Omega),
\]
其中 \(\mathcal B\) 是两份原物理 spins 的 colored-FK 扩张。隐藏 marks 后
\[
\rho=\frac1V\sum_{D\in\mathcal C(\Omega)}
\left(\sum_{z\in D}w_z\right)^2,\qquad
\operatorname{Law}(q,\Omega)=\rho\,\mathcal B,\qquad
\mathcal B(\rho^2)\le c_4\le3.
\]
这个界发生在隐藏 marks 和整数 currents 之后。它不是每个 conditional current record 下的统一密度界，更不将 sourced integer law 放进 vacuum parity sector。q 输出的较小二阶常数与完整 FK 输出的常数保持区分。

完整 infinite-graph 通行有独立层次。F15–16 先用局部 spin generating functions 和整数 first moments 固定原 finite-edge current limit。F17–18 用同一原 sourced-plus-vacuum law、augmentation containment 和上述 \(L^2\) 界控制固定根的 current exit。固定局部 exit box 时先送外自由盒，再扩大 exit box。

此处 CFK 明示采用其固定 typed colored-FK nonpercolation theorem。本人本轮完整核读 CFK 所陈述的匹配对象、证明链和 review 的具体 finite-energy/typed-root 合同，不把别人的 primary 阅读变成本人的历史，也没有为本准备重开整个 Defect 主文或 Burton–Keane 文献审计。

F19 随后在可数的完整有限根分量空间证明 TV，并包括两份原内部整数 counts、完整零边界、重复 marks、重合分量与额外有限根。F20 由此识别实际 infinite-current 的着色核，之后才附加 local augmentation。完整 base FK root components 的另一次 TV/truncation 步骤支付 \(\rho\mathcal B_c\) 的输出身份，不能只引用 local coins。

F21–23 对固定 summable w 的恢复是同一个 marked-current law 中原 marks 截断的 TV，误差为 \(1-V_{\rm cut}/V\)，再附加共同 kernels。Source scale 只在这个固定 law 构造完成以后增长。这不是 outer volumes 之间整个 infinite-current configuration 的 TV，也没有给 growing source 的统一 cluster-tail rate。

Agreement domains 本身不需要有限；没有采用任意 q 上的新 canonical \(2\beta_c\) current law 或 single-current domain monotonicity。任何后继论证若需要更强的条件化版本，必须自己写出 precise support、原 law 和通行依据。

## 6. SSG 的真实 posterior、j 与自然物理密度

[SSG main](../../../../../../moments-and-four-component-response/fcc/review-preparation/retained-sources/SSG-main.md) 已本轮全文重读；其 [261 LF 完整独审](../../../../../../moments-and-four-component-response/fcc/review-preparation/retained-sources/SSG-review.md) 复用本人更早完整接收身份。历史 author-frozen 正文开头的未审字样保持原字节，不能替代后来精确版本 review 的存在和实际范围。

在一个有正概率的整数 record b 上，删去已查询 edges 得 H。未读两份 currents 的 sources 是原 sources 与已知 parities 的对称差。条件残余 law 的乘积分解来自 factorial current weights 和 deterministic policy；其有限 cylinder denominator 保留全部原 source normalizers。

SSG7 的条件物理 law 在残余 currents 上积分，但使用的仍是原 \(\mathscr C_G\)，其输入含已查询的两份实际整数 counts。Ordinary completion 把两份残余 sources 变为空，却不删除那些已曝光 positive support。另用 \(\mathscr C_H\) 丢掉原曝光 support 的构造才得到 fresh \(\mu_H\otimes\mu_H\)。这两个核不可由“都是 residual vacuum”而等同。

仅保留 parity record 时，实际已查询整数的 even/odd 条件律也必须积分进去。原 ancillary magnitudes 没有被重新选择成更方便的 support。

选择的层次必须写清：

- 若 j 是 precolor 的 current-only 非负权，给定完整原 current/marks 后，附加的自然 coloring/augmentation 核仍是原核。
- 若要在一个较粗 record b 上取消 j，须有该 record 的可测性；否则 selected conditional physical law 必须保留 \(E[j\,\mathscr C_G(N;\cdot)\mid b]/E[j\mid b]\)。
- 原 answered mismatch completion 使用原重的一侧 decrements、实际 ordinary future 和其真实 source factors。Predictable compensator 不能替代一个依赖未来的 terminal score。

原 target marks 也进入真实 j 的条件期望。隐藏 generating marks 后的 natural physical marginal 是 \(h_w\eta\)，其中 \(\eta=\mu_G\otimes\mu_G\)，且 \(E_\eta h_w^2\le3\)。Actual \(j\le B\) 给出未归一化 \(h_{\mathfrak F}\le B h_w\)。不能将这个 density 删去后直接采用一个只对 \(\eta\) 成立的 Gaussian comparison。

同池 possible endpoint pool 包含 zero-query endpoints，未必全部单色。SSG 的 certified monochromatic block 必须由实际 positive paths 等证书支持。揭示 q、\(\Omega\) 的 oracle 是上界工具，不是免费提供给物理 observer 的信息。

## 7. 既有 raw-current 证书与物理响应的差别

[CMS main](../../../../../../moments-and-four-component-response/fcc/review-preparation/retained-sources/CMS-main.md) 和 [完整 review](../../../../../../moments-and-four-component-response/fcc/review-preparation/retained-sources/CMS-review.md) 保留两层合同：full actual N 的 component-square 下界适用于 current-only 非负 j；进一步调用 ordinary residual-vacuum bubble/loss 证书，才需要 record-measurable j。不能把前一级的权范围随手带入后一级。

[MPC main](../../../../../../moments-and-four-component-response/fcc/review-preparation/retained-sources/MPC-main.md) 与 [本人完整 review](../../../../../../moments-and-four-component-response/fcc/review-preparation/retained-sources/MPC-review.md) 是当前已完整审过的旧来源。其 mixed-source proof 保留 actual N、原 ordered generating/target laws、相同 precolor weight 和同池可见 observation。它的完整连接通行还用 CFK F19 的联合 marks/root records 与正概率 fixed generating-sector extraction，不仅是 finite cylinders。

MPC 支付的是它定义的 raw-current square certificate 在实际 critical free state 的 all-real 衰减。对于其 \(d_R\) 与 \(g_R\)，旧结论为
\[
d_R\le C R^{-1/3},\qquad
g_R\le B(105\sqrt3)^{1/3}d_R^{2/3}
\le C B R^{-2/9},\qquad R\ge1.
\]
固定 B 时该证书趋零；增长 B 的一般要求仍是 \(B d_R^{2/3}\to0\)，显示的充分条件为 \(B=o(R^{2/9})\)。底层 SG 弱 all-integer critical susceptibility 和 IR 范围保持不变，没有读取或采用 strict refinement。

该量是物理矩或响应的一个下界证书。这个下界趋零并不是实际 physical moment、augmentation contribution 或最优同池预测能量的趋零上界。MPC 没有支付这种反向结论，本准备也不制造这种结论。

SSG33 已在 unselected natural prior 下给出所述二阶矩下界及固定正强度的源信号。它与 raw-current 证书衰减相容；不能由此忽略 selected j，也不构成 native/Binder surplus。后续稿件若比较这几种量，必须逐个保留其测度、information field、source、选择以及归一化。

## 8. 原 Gaussian 强度与旧条件性 selected-moment 接口

原 all-real Gaussian profile 是
\[
w_R(z)=e^{-|z|^2/(2R^2)},\quad
W_R=\sum_z w_R(z),\quad
\lambda_R=\sum_z w_R(z)G(0,z),\quad
s_z=\alpha w_R(z)/\lambda_R.
\]
V 与 \(\lambda_R\) 均属于先构造好的原 infinite critical free state，不能在 sampled terminal graph 或 finite boxes 中重新调参。Profile 在 marks、currents、pool 之前固定。原 \(\alpha\)、特别是可能趋零的 \(\alpha_R\)，不能通过对 selected vertices 固定剂量而消去。

SSG31 的显式下界 \(V_R\ge c_G W_R\lambda_R\) 对全部实数 \(R\ge1\) 成立。上界所需 \(F_x\le\lambda_R\) 保留此前 GM 的正谱合同；这是本人在 MPC 中已解决的来源定位细化，不新增证明或修改该冻结稿。

SSG 的 Gaussian-only probe、record-visible block probe、MPC 的 same-pool mixed-source probe 具有不同的信息字段。全空间的一个合法 probe 不自动满足只读 E 的限制；oracle upper bound 也不能替代可实现的 lower-bound observation。

QAC 与 ACM 的完整候选和本人完整独审均已重新核回固定字节，复用其真实旧身份。它们关于 selected moment 的结论保留各自的 quantitative small-ball 条件、实际 natural-density \(L^2\)、原 completed j、正质量、fixed 或 growing B 条件及其限序。没有用定性 CLT 代替有限尺度不等式，也没有仅从 completion mass 推出无条件 selected moment lower bound。

未归一化 completion 的 \(m=\mathfrak F(1)\)、response 和 \(u_2,u_6\) 与归一化 law \(\mathfrak F/m\) 必须分开。零质量不形成除法。Gaussian response algebra 仍保留原 \(\alpha\) 和实际 sixth-moment 或 B 分母。正 Gaussian 源信号不是 native surplus。

NPF 的 fresh-terminal full-pool budget、SWQ 的固定源原 prior、PT 的 single-current 加 independent original-spin experiment、LH 的实际 source-hit intensity 都只按其原合同使用。它们没有因为同样出现 current 或 Gaussian 字样而变成这里的 natural same-pool law。

## 9. 准备完成后仍未知的事项

FCC 的具体 theorem、公式、证明、候选冻结身份、作者贡献和 review request 尚未知。这些只能在本准备冻结后正式接收。当前没有 FCC verdict，也没有从主题推断其打算使用的 lemma。

旧来源没有给出一个可以不经证明就使用的“raw certificate 与所有 augmentation 物理响应等价”合同。是否能作某个方向的比较，取决于后继稿件写出的实际 quantity、kernel 和条件，不由本准备提前判定。

同样，原题的固定纯幂全实 mesh 唯一 \(\mathcal S'\) 极限、全部 Schwartz 混合矩、OS/clustering、非 Gaussian 性与全 Möbius 共形性仍未闭合。本包只准备 sources，不开展新的长期推导、新渠道构造或仓库修改。

## 10. 执行、错误及冻结说明

所有新增写入仅发生在新的 fcc-preparation 目录。创建前实测不存在；随后先核回本人 MPC review freeze 和 67 bound 对象，0 差异。All Python 使用 uv run，只有自己写的 UTF-8/hash/path metadata；没有执行数学程序或 received helpers。

本轮两次本地只读命令遇到路径拼写/猜名错误：一次猜错旧 same-pool metadata basename，一次把 main-frontier-audit 错写为下划线形式。两次均返回不存在，随后用精确原路径恢复实际读取；没有把失败输出记成正文阅读。两次固定正文 GET 和 HJK web 请求均成功。完整读数没有依赖被截断的输出。

Root 是唯一远端发布者。本轮没有仓库 mutation、外部联系人消息、AGENTS2 或 Forum body 读取。旧 MPC、QAC、ACM 和其他 frozen 包未修改。接触、操作以及最终身份保全记录另见 contact-and-execution.md、pre-freeze-integrity.json 和最终 freeze。
