# TMC-author-v1：完整独立非作者审查

Ising 3.3.5。审者：/root/review_sixth_curvature。日期：2026-10-12 UTC。

**结论：PASS，无必须修订项。** 本审票完整覆盖精确冻结的 TMC1–30、全部五行 parity 表、无编号论证、来源身份和采用边界；计一张新的 TMC 完整独立非作者票，不增加 MCC、TG、FC、RP 或其他祖先的数学票。

TMC 作者为 /root/advance_actual_average；root 提供诱导格点坐标及有限场/范围要求，属于已披露的作者侧贡献。本人在冻结前未参与 TMC 的构造、推导、写作或数学反馈。本人是既有 MCC 的独审者、旧 TG/FC 的作者，这些历史角色均不替代或增加本次 TMC 的独立审查。本轮只新增本审查文件，没有修改候选或旧包。

## 1. 精确冻结身份与实际全文读取

三份 TMC 对象均位于 /workspace/scratch/d781838df207/actual_average_research/。

| 对象 | bytes / LF | SHA256 | Git blob SHA1 |
| --- | ---: | --- | --- |
| theta-marked-curvature-obstruction.md | 22,800 / 410 | fdc886542c41eb468285cf73abeec8405fd23c685f2fdfd7c928203c9e472f1f | 760da3ebdddf6b681c59a61b9aecc18e6a667c4e |
| theta-marked-curvature-obstruction-source.json | 13,293 / 194 | a0cf4c9d98cd6ab24b36fa548fce880a54c86047264573b5d755b1ab9cd00ca0 | 6dde96a9f06e021f106232f0b66984e701d4b4bc |
| theta-marked-curvature-obstruction-author-freeze.json | 6,336 / 116 | 31a352e717753168728d8e2f8c30b45ce5a9e33a3045560c38c4dc136afc7a62 | 9125717a31abcc138ff2fe95ba0697c301a317d8 |

冻结时间为作者记录的 2026-10-12 12:04:51 UTC。以上实际字节全部匹配根节点交接。首次合并显示超过总输出预算而发生截断，没有以该截断显示冒充完整阅读；随后正文 1–210、211–410 LF 分别完整显示并亲读，source 1–194 和 freeze 1–116 也分别在完整未截断输出中亲读。包括所有表格、首尾范围说明和来源用途，没有只抽查编号公式。

下列七个旧对象与 source 的全部七个 snapshot、freeze 的全部七个 prior binding 逐项核对，四字段全部一致：

| 绑定对象 | bytes / LF | SHA256 | Git blob SHA1 |
| --- | ---: | --- | --- |
| own work/root-pair-posterior-budget.md（RP） | 15,924 / 267 | 1db743cfe0728db9cf90b8f0cd2cf3f209285f8293bb4f354144a8b7dfab4522 | 27a05bdaafafd6ee72c9e401e6d8c465f30edc1a |
| marked-current-coordinate-concavity.md | 34,611 / 629 | 10f92a7c18e0d88577fe187853f7ee8f339df5696cd9fdd7f6d316a39c09240f | 86d0f16336222865464e8bca02c16ef1ad3c6186 |
| marked-current-coordinate-concavity-source.json | 18,331 / 247 | 9ac5ceb0818b7872b633ae2d6ee02ec1e55c87ca1b55d7fcd4883e588958be88 | a1f2ad1ee26e2fbb693c1a7e78c7e7569b6fff5d |
| marked-current-coordinate-concavity-author-freeze.json | 8,256 / 128 | 9149fb6e07f7f725cf4ba86011535c5e0a2f736fdc4e6cfda8b85809063cf1a7 | ca6e480b30f9ee21d5ca7031cd3376eabf79d67c |
| review-marked-current-coordinate-concavity.md | 36,356 / 480 | ab43ad55552c5fc6533d45bab75e0422f78f4bd5dc56452196c5c333bddddb36 | 8f4618b1271567434bb68284ef9d96503e61be5d |
| marked-current-coordinate-concavity-author-acceptance.md | 8,565 / 76 | 7c79d925b0b68826aeb7a78915e0c634d23275fc3194617e4967a077f8c490f5 | 4d225a51f7df409ea2b803306e0d924458930522 |
| dss_full_proof_research/official-proof-current-transport-notes.md | 17,028 / 285 | beaffd685dd3728a10c71f1d1876a36905f90bdb0bd2b970dc1e99a97820b0bc | ed396bb5405847ca3fef53073ea514653b3bba64 |

表中 MCC 五件位于本文件所在目录；DSS notes 前缀为 /workspace/scratch/d781838df207/；own 前缀为 /workspace/scratch/d781838df207/ising-model/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/。

本轮另完整亲读根 ising-model/AGENTS.md 的 31 LF 和 own input/problem.md 的 20 LF；前者为 818 B、SHA256 146f5a47e93f9dd0211e0f20a4b670cbebf694ac12c00a6583cb0f1156fcb333、Git 2307fb700e652810a5d9f9ca85c3753a826bf24f，后者为 2,305 B、SHA256 8c3ee8807f1bc07ca1e65bb12d6164369ae87946d41243e0ae56a62e9630cd2f、Git 6ea591be991a23159781de1a2ecdda2912ed3514。本轮没有读取 AGENTS2.md。

RP 在紧接此前的 LME 独审中已由本人完整亲读 1–267 LF；本轮复用该精确完整阅读并重新核字节。只在内存去掉 RP 缓存的一个末尾 LF，确实得到 canonical 的 15,923 B、SHA256 58a07c1d99e17b5ab0afa396c79b827fa08987cefa3ac94c9b82f77ca62c5bcf、Git 016dbf0d0bddadbda6910aa0f24852657732f497。没有重写旧缓存，也未重新抓取远端并冒称一次远端树接收。

MCC 正文 629 LF、source 247 LF、freeze 128 LF 和本人最终审票 480 LF 的完整阅读/重建，复用本人已实际完成的 MCC 独审；本轮重新核定身份。本轮另外首次完整亲读 AA 的最终 MCC acceptance 全 76 LF，确认其没有把任意图的精确二次恒等式升级为任意图的所有递增标记符号定理。本轮对 DSS author notes 只核 metadata，不读其正文，不采用其结论；不会把 AA 的阅读记录转移为本人的阅读或审查。

## 2. 来源的采用范围

本稿实际需要的有限数学在正文中自包含：规范自旋求和、原 current 的源/分量分解、连通 edge-copy 着色、有限 parity 穷尽、精确配分函数、单点条件概率、加权 Schur 界和有限 Gaussian 混合支撑。下文分别重建这些步骤，不以任何新外部定理或未审 notes 填补证明。

TMC 所引 [Hansen–Jiang–Klausen, A General Coupling for Ising Models and Beyond, arXiv:2506.10765v2](https://arxiv.org/html/2506.10765v2) 的出处已另行核实：本轮针对性打开官方 HTML，实际完整读到 536–678 行，包含 Appendix B.2 全部 612–625 行及式 (19) 的上下文。该范围确有带源双 current 与 doubled-coupling 表示的既有关系；TMC 的致谢不冒称该一般计数原理为新结果。本文精确的原始连通系数仍由第 4 节的独立计数证明，不从外部“正比”公式猜归一化。

初次官方导览的长表显示有省略，未将其称为完整论文阅读。没有阅读全文 951 行，没有新读 Klausen 论文或 DSS 官方全文，也没有借助其推测得到 component domination、关联性失败、任意 signed-field 标记符号或实际平均结论。AA 在 source 中所列外部历史阅读域是其作者记录；与本人的这次阅读严格分开。

source/freeze 的历史 pending、零 TMC 独立票和作者侧 0 票状态均按冻结时刻理解。本人此票新增于该冻结之后；不回写历史对象、不增加旧 MCC 的票。

## 3. TMC1–4：九点图、递增事件和全部诱导邻接

J_0=arsinh(1/2)>0 为有限实数；令 s=sinh J_0=1/2，则 cosh J_0=√5/2、tanh J_0=1/√5。没有把 J_0 认作原三维临界耦合。

三条 a–b 路径长度为 4、4、2，内部顶点两两不交。前两条形成八环 K，第三条为 a–i–b，因此 V 有 9 点、10 边；a,b 的度为 3，其余 7 点的度为 2。按 TMC4 的坐标直接计算 ℓ¹ 距离，所有距离 1 的邻接如下：

| 点 | 全部距离 1 的邻点 |
| --- | --- |
| a | u_1、v_1、i |
| b | u_3、v_3、i |
| i | a、b |
| u_1 | a、u_2 |
| u_2 | u_1、u_3 |
| u_3 | u_2、b |
| v_1 | a、v_2 |
| v_2 | v_1、v_3 |
| v_3 | v_2、b |

同一长路径的非邻点距离至少 2；上下两组内部点的第三坐标差为 2；i 到六个长路径内部点的距离依次为 2、3、2 及 2、3、2；a 到 b 的距离为 2，a、b 与长路径内部点的其余距离也至少 2。该表因此穷尽全部邻接，确为诱导最近邻子图，没有暗中删掉多余格点边。

根 r=a 即使重复端点抵消 parity 仍作为物理根保留。固定事件 φ(A)=1_{K⊆A} 对顶点集合包含关系非负、递增，且不依赖物理场、源权或观测输出。在 V=K∪{i} 中，仅 A=K,V 满足这个事件；两者在正耦合的原 repeated-root current 下都有正原始权。TMC1–4 和 §1–2 的图/mark 量词通过。

该 theta 图有两条六环沿整个两边路径 a–i–b 重叠，属于单个较大二连通块，超出 MCC 已证的边/三角单割点拼接类。几何为诱导 Z³ 子图不意味着其有限自由先验等于无限临界自由态。

## 4. TMC5–9：规范化、原根分量和连通着色系数

用 TMC5 的 2^{−|D|} 自旋计数，逐边指数展开直接给
\[
Z_D(0)=\sum_{\partial n=\varnothing}w_J(n),\qquad
Z_V(0)G_{xr}=\sum_{\partial n=\{x\}\triangle\{r\}}w_J(n).
\]
因此原 source-plus-vacuum 两 current 的总原始权为 G_{xr}Z_V(0)²。其根 union 分量 A 必须同时包含 x,r；跨越 A 边界的两 current 占有都为零，外部为两 vacuum currents，贡献 Z_{V\setminus A}(0)²。重复端点则保留选定根，singleton 的内部权为 1。分解后恰得 TMC6 的 \(\widehat Q\) 及 \(\sum_A\widehat Q_{xr}=G_{xr}\)。

本图连接且所有 J_e>0。任选 x–r 路径在第一 current 上放奇占有、其余边为零，给正源权项，故所有 G_{xr}>0；G_{rr}=1。形成 Q_{xr} 的除法没有零源通道问题。将 TMC6 的 Q 与原 R_A² 相乘，两个零场配分函数平方精确消去，只剩
\[
Q_{xr}(A)R_A(h)^2
=\frac{W_{xr}(A)Z_{V\setminus A}(h)^2}{G_{xr}Z_V(h)^2}.
\]
这核对了 TMC7 的外部平方和完整全图分母，没有把外部场补偿、删除坐标或源权换成辅助 law。

为核 TMC8，固定一个在全部 A 上连通的 total current m，令 M=Σ_e m_e。把每个边副本暂时编号。指定 red boundary 为偶集合 \(\mathsf A\) 的着色数为 2^{M−|A|+1}：任取一棵 spanning tree，非树的 M−(|A|−1) 个副本颜色自由；沿树逐叶解 parity，全部树边颜色唯一，最后根的一条条件由 |𝔄| 偶数自动满足。blue boundary 随即为 ∂m△𝔄=𝔅。

当 red 在每条边用了 n_{1,e} 个副本时，实际 current 对权为
\[
w_J(n_1)w_J(m-n_1)
=w_J(m)\prod_e\binom{m_e}{n_{1,e}}.
\]
所以对满足边界条件的 red/blue current 对求和，等于 w_J(m) 乘上述编号副本着色数，即
\[
2^{M-|A|+1}w_J(m)=2^{1-|A|}w_{2J}(m).
\]
再对 total m 求和得到 TMC8；非负项且总和≤exp(2Σ_e J_e)，重排合法。singleton 的空树、M=0 情形也给系数 1，没有例外。

这个常数依赖全支持连通。若支持不连通，还需各连通块的源兼容条件，不能直接只用整个源集合偶数；TMC 明确没有进行这种推广。在同一连通 K 上，(\{a,b\},\{a,b\}) 与 (∅,∅) 有同一 total source，故 TMC9 的原始权精确相等。TMC5–9 全部通过。

## 5. TMC10–13：八环支持、源 parity 和十六种分割

八环的全顶点连通 support 只能是全部八边，或恰缺一边的七边路径。记 O=sinh(2J)、E=cosh(2J)−1：O 汇总正奇占有，E 汇总正偶占有，不能把 E 换成允许零占有的 cosh(2J)。

对 empty total source，完整八边上的 parity 沿环一致，所以只有全奇或全偶；七边路径的占有全为正偶。将全部情形和其数目列出如下：

| total source | support / parity | 数目 | 每种原 one-current 权 |
| --- | --- | ---: | --- |
| ∅ | 全八边全奇 | 1 | O⁸ |
| ∅ | 全八边正偶 | 1 | E⁸ |
| ∅ | 缺一边，其余正偶 | 8 | E⁷ |
| {a,b} | 一条四边弧奇、另一条正偶，完整八边 | 2 | O⁴E⁴ |
| {a,b} | 奇弧完整，偶弧恰缺一边 | 2×4=8 | O⁴E³ |

在第二种 source 下，内部度 2 点使每条 a–b 弧上的 parity 恒定；a,b 的源要求两弧 parity 不同。缺边只能在偶弧上，否则 a、b 源条件不成立。表格因此穷尽 TMC10–11 的 total-current 情形。

乘 TMC8 的 2^{−7}，再用 O=2sc、E=2s²，得到
\[
W_0=2s^8c^8+2s^{16}+8s^{14},\qquad
W_1=4s^{12}c^4+8s^{10}c^4.
\]
路径项中的 8 不能丢失，且这里始终比较 raw complete-connected 权，不比较分别规范化的 source/vacuum 概率。

再核 D_{ab}。循环 support 恰有两个连通块且把 a、b 分开的必要充分条件，是从每条四边弧各切一边，共 4×4=16 个选择。每个分割的两侧都是 induced path，可含 singleton；其内部边合计六条。树上的每个 vacuum current 在每边均为偶数，两 vacuum 的 union 在该边非零的权为 cosh²J−1=sinh²J。故每个分割的原双 current 权为 s¹²，D_{ab}=16s¹²。以 a 所在块为第一块，未把同一分割再除二或重复数两次。多于两条切边会有多于两块，不能进入此定义。

在 s=1/2、c=√5/2 时，独立统一到分母 65,536：
\[
W_0=\frac{1250+2+32}{65536}=\frac{321}{16384},
\quad
W_1=\frac{100+800}{65536}=\frac{225}{16384},
\quad
D_{ab}=\frac{16}{4096}=\frac1{256}.
\]
差 W_0−W_1=96/16384=3/512>0。TMC10–13 通过。

## 6. TMC14–16：新增顶点的五类穷尽及完整正补项

在第 j 个 vacuum current 中，i 处度 2 的偶边界迫使 ia、ib 两边有相同 parity p_j。若 p_j=1，该 current 限制到 K 上有源 {a,b}，其 support 本身连接 a,b。若完整 V 的 union 连通，此时旧 union 必须在全部 K 上连通：旧 union 的任何不含 a,b 的分量，都不能通过只连接 a,b 的 i 得到连接。

若 p_1=p_2=0，旧 union 是 double vacuum，可在 K 上连通，也可恰有两块分别包含 a,b；更多块或含一块不触及 a,b 都不能被两条新边连成 V。因而以下五类与作者表逐行对应，互不相交并穷尽：

| 旧 support / (p_1,p_2) | 旧权 | 两条新边的精确因子及条件 |
| --- | --- | --- |
| 连接 K / (0,0) | W_0 | cosh²u cosh²v−1；排除两边的两个 current 全零，使 i 至少接一次 |
| 连接 K / (1,0) | W_1 | sinh u cosh u sinh v cosh v；第一 current 两边奇、第二两边偶 |
| 连接 K / (0,1) | W_1 | 同上；交换两 current |
| 连接 K / (1,1) | W_0，由 TMC9 | sinh²u sinh²v；两 current 在两边都奇 |
| a/b 两旧块 / (0,0) | D_{ab} | (cosh²u−1)(cosh²v−1)=sinh²u sinh²v；两边都须有非零 union |

TMC9 只在已证明连通的第四行使用，没有把 disconnected 的双 sourced 权换成 W_0。第五行是额外的正补项；它不能省略。本审查保留该项后求和，恰得
\[
W_V=W_0(s_u^2+s_v^2+2s_u^2s_v^2)
       +2W_1s_uc_us_vc_v+D_{ab}s_u^2s_v^2.
\]
在 u=v=ε 时即为 TMC15 的 \(2\sinh^2\varepsilon\cosh^2\varepsilon(W_0+W_1)+D_{ab}\sinh^4\varepsilon\)。

取 ε=J=J_0，第一部分为 1365/65536，最后的两旧块补项为 16/65536，因此 W_V=1381/65536。另一方面 sinh²(2J_0)=5/4，故 W_0 sinh²(2J_0)=1605/65536，差为 −224/65536=−7/2048。TMC14–16、五行表及其所有无编号解释通过。

## 7. TMC17–20：完整配分函数与精确坐标曲率

先固定全部八个旧场 H，令 Z_±=Z_K(H1±ε(1_a+1_b))。规范地对 σ_i 求和给
\[
Z_V(h)=\tfrac12(e^{h_i}Z_++e^{-h_i}Z_-)
=\alpha\cosh(h_i+\eta),\quad
\alpha=\sqrt{Z_+Z_-},\quad
\eta=\tfrac12\log(Z_+/Z_-).
\]
α>0、η 有限，均独立于 h_i，且 m_i=tanh(h_i+η)。删 K 后是原场 h_i 下的孤立自旋，配分函数 cosh h_i、均值 tanh h_i；删 V 后配分函数 1、补零均值 0。没有 retune 删除模型。

以 r=a 重复端点取 G_rr=1，原 φ 只有 K、V 两个原子，因此 TMC7 直接给
\[
U^\phi_{rr}(h)
=\frac{W_0\cosh^2h_i+W_V}{\alpha^2\cosh^2(h_i+\eta)}.
\]
这是原 Q_{rr} 与原 R_A² 的等式，并非另外规范化到两个原子的条件律。

令 S=h_i+η、m=tanh S，使用 cosh(h_i)/cosh S=coshη−m sinhη 和 sech²S=1−m²，得到 TMC19 的精确二次式
\[
U^\phi_{rr}
=\alpha^{-2}\{W_V(1-m^2)+W_0(\cosh\eta-m\sinh\eta)^2\}.
\]
其 m² 系数为 α^{−2}(W_0 sinh²η−W_V)。随 h_i 遍历有限实数，m 遍历 (−1,1)，所以正二次系数确实表示关于后验单点均值的严格凸性。该恒等式没有小时间或小场余项。

也直接重算定义中的曲率。对 K 原子，
\[
m_i-\tanh h_i=\frac{\sinh\eta}{\cosh S\cosh h_i},
\]
其指标为 0，故加权贡献是 \(-W_0\sinh^2\eta/(\alpha^2\cosh^4S)\)。对 V 原子，指标为 1、删除均值为 0，其加权贡献是 \(W_V(1-m_i^2)/(\alpha^2\cosh^2S)=W_V/(\alpha^2\cosh^4S)\)。相加即
\[
\mathcal G^\phi_{rr,i}
=\frac{W_V-W_0\sinh^2\eta}{\alpha^2\cosh^4(h_i+\eta)}
=-(1-m_i^2)^2[m_i^2]U^\phi_{rr}.
\]
分母严格正、源质量为 1、cosh 的四次幂及负号都正确。TMC17–20 通过，且不需要把 MCC 的符号定理扩到本图。

## 8. TMC21–23：不用无限场的严格有限证书

现在 J=ε=J_0、H_0=3J_0+log8。对 Z_- 对应的真实八自旋 Gibbs law，a 或 b 的外场是 H_0−J_0，各有两条旧边，条件邻居最坏为两个负自旋。因此单点条件场≥H_0−3J_0=log8，负自旋的条件概率≤exp(−2log8)=1/64；这里使用的上界比精确 logistic 概率略松，方向正确。

平均该条件界，再对 a、b 做 union bound，得到 P_-(σ_a=σ_b=+1)≥31/32。改变这两个物理场各 2J_0 的似然比给
\[
\frac{Z_+}{Z_-}=E_-\exp\{2J_0(\sigma_a+\sigma_b)\}
\ge\frac{31}{32}e^{4J_0}.
\]
其余自旋配置的因子均非负，丢弃它们是合法下界；未把端点钉为 +，也未改变该八自旋 law。

令 η_0=2J_0+(1/2)log(31/32)。由 e^{J_0}=(1+√5)/2，e^{4J_0}=(7+3√5)/2，故 L=e^{2η_0}=(31/64)(7+3√5)>1，η_0>0。其倒数为 (16/31)(7−3√5)，共同分母 1984 给
\[
L+L^{-1}
=\frac{(961+1024)7+(961-1024)3\sqrt5}{1984}
=\frac{13895-189\sqrt5}{1984}.
\]
由于 √5<3，分子>13328，而 (13/2)1984=12896，故该和>13/2。由 η≥η_0>0 及 sinh² 在正半轴递增，
\[
\sinh^2\eta\ge\sinh^2\eta_0
>\frac98>\frac{1381}{1284}=\frac{W_V}{W_0}.
\]
最后的比较是 9×1284=11556>11048=8×1381。于是原分子严格满足
\[
W_V-W_0\sinh^2\eta
<\frac{2762-2889}{131072}
=-\frac{127}{131072}<0.
\]
这核清了 TMC21–23 中全部根式、整数及不等号。由于 α、η 与 h_i 无关，负号对每个有限 h_i 成立；h_i=0 时全部实际物理场非负。证明只使用显示的有限 H_0，没有用 TMC16 的饱和值代替有限证书。

## 9. TMC24–26：原全正源混合及精确余量

固定上述图、先验和八个场，取 w_r=1、其余八个 w_x=2^{−17}。这是完整的九点正源，包含新增点 i；没有先把坏端点通道截取为新 source law。

在每个原端点通道中，φ 仍只有 K,V；若 x=i，则 K 不含源 x，合法原权 W_{xr}(K)=0。其余情形的 TMC20 分子换为 W_{xr}(V)−W_{xr}(K)sinh²η，同时多一个原 G_{xr} 分母。所有通道共享同一完整场均值、α、η，删除模型也相同。

乘以原 source mixing 权 w_xG_{xr}/F_r 后，G_{xr} 正好消去，从而
\[
\mathcal G^{X,\phi}_{r,i}(h)
=\frac{\sum_xw_x\{W_{xr}(V)-W_{xr}(K)\sinh^2\eta\}}
{F_r\alpha^2\cosh^4(h_i+\eta)}.
\]
这就是 TMC25，没有把任何依赖场的因子放进 φ 或 w。F_r 为原零场 Gw 的对应项，严格正。

对另外八个通道，由完整 V 原子只是原 source-plus-vacuum 全和的一部分，W_{xr}(V)≤G_{xr}Z_V(0)²≤Z_V(0)²。第二步仅用 0<G_{xr}≤1。丢弃每个其他通道的非正项 −W_{xr}(K)sinh²η，是合法上界，包含 x=i 的零项情形。

为核 Z_V(0)，degree-2 内部点使每条 a–b 路径的 even-subgraph parity 恒定，a、b 处则要求三条路径中选零条或两条。因此恰有四个 even subgraphs：空集、4+4 八环、两条 4+2 六环；不是任意选择三条路径。由规范高温展开，
\[
Z_V(0)=c^{10}(1+\tau^8+2\tau^6),\quad
c=\sqrt5/2,\quad\tau=1/\sqrt5.
\]
于是 \(c^{10}=3125/1024\)、括号为 636/625，Z_V(0)=795/256，其平方为 632025/2^{16}。

保留 r 通道的 TMC23 严格负界，对全部其余八通道统一支付后，
\[
\sum_x w_x\{W_{xr}(V)-W_{xr}(K)\sinh^2\eta\}
<-\frac{127}{2^{17}}+
\frac{8\cdot632025}{2^{33}}
=\frac{-1040384+632025}{2^{30}}
=-\frac{408359}{2^{30}}<0.
\]
因此这不是仅靠“足够小正权的连续性”表述：显示的全部九个正源权有严格有理证书。TMC24–26 通过。

## 10. TMC27–28：原率、真实谱帽与重合观察标签

本图全部 G_{jk}>0，w>0，故 F=Gw>0、Λ=max_j F_j>0。定义 q_j=w_j/Λ 保留指定原率形式，没有加额外压缩因子；直接 q_jF_j≤w_j，且九个 q_j 均正。

这里 Q 明确定义为 diag(q)，与原 component law Q_r 不混用。A_{jk}=√w_j G_{jk}√w_k/Λ 对称且逐项非负。令 v_j=√w_j，则 (Av)_j=√w_j F_j/Λ≤v_j。对任意实 z，
\[
2|z_jz_k|\le(v_k/v_j)z_j^2+(v_j/v_k)z_k^2.
\]
乘 A_{jk} 求和，再用对称性，给
\[
|z^{\mathsf T}Az|
\le\sum_j z_j^2 (Av)_j/v_j
\le\|z\|^2.
\]
所以真实 \(\rho=\|\sqrt{\operatorname{diag}(q)}G\sqrt{\operatorname{diag}(q)}\|_{\rm op}\le1\)。这不使用 w 的下界，不把逐项序错误当成一般 PSD 乘积序，也不移除小率坐标。

零场 spin flip 使 X、σ_r 均值为零。κ_4(X,σ_r,σ_r,σ_r)=E Xσ_r³−3(E Xσ_r)(E σ_r²)=F_r−3F_r=−2F_r。乘三个 √q_r 得 TMC28 的 −2q_r^{3/2}F_r，故完整有序张量能量 T_0 至少为其平方 4q_r³F_r²>0。没有通过只数不重合标签排除这个实际条目。

本例的曲率使用未加权自旋均值差；乘以正 q_i 后该单坐标符号仍负。但本稿不由此判定所有坐标求和、原 Gram 加权求和或实际平均的符号。TMC27–28 及全部无编号率证明通过。

## 11. TMC29–30：完整参数残差和有限场配方

令 x=sinh²J，则由第 5 节的原始权，
\[
W_0=2x^4(1+x)^4+2x^8+8x^7,\quad
W_1=4x^6(1+x)^2+8x^5(1+x)^2,
\]
相减精确化为 W_0−W_1=2x⁴(1−4x²)，且 D_{ab}=16x⁶。记 y=sinh²ε，cosh²ε=1+y，TMC15 给
\[
\begin{aligned}
W_V-W_0\sinh^2(2\varepsilon)
&=2y(1+y)(W_1-W_0)+D_{ab}y^2\\
&=4x^4y(1+y)\{-1+4x^2[1+y/(1+y)]\}.
\end{aligned}
\]
由于 y/(1+y)=tanh²ε，恰为 TMC29。对正有限 J、ε，外部因子严格正，所以显示的括号条件确实足够并精确决定此残差的负号。

若 0<J≤arsinh(1/2)，则 x≤1/4，4x²(1+tanh²ε)<1/2<1，故作者给出的整个区间确实适用。这只是一个充分区间，不是对临界耦合的断言。

在严格残差为负的参数域内，W_V,W_0 都正且有限，故 β_*=arsinh√(W_V/W_0) 满足 0<β_*<2ε，Δ=2ε−β_*>0。TMC30 的 H 有限且满足
\[
e^{-2(H-2J-\varepsilon)}=(1-e^{-\Delta})/2.
\]
在 Z_- 模型中，a,b 的条件场各≥H−ε−2J，同一单点概率界及 union bound 得 P_-(σ_a=σ_b=+1)≥e^{−Δ}。因此 Z_+/Z_-≥e^{4ε−Δ}，
\[
\eta\ge2\varepsilon-\Delta/2=\beta_*+\Delta/2>\beta_*.
\]
η 为正，sinh²η>W_V/W_0，TMC20 因而仍在显示的有限场给严格负号。β_* 是 finite cavity threshold，符号不表示 β_c。TMC29–30 及其前后说明全部通过。

此参数区间延伸的是两原子端点证书 TMC20；作者第 8 节固定的 2^{−17} 全源数值证书明确用于 J=ε=J_0、H=H_0，没有把同一数值余量自动推广到整个参数区间。

## 12. 实际输出、受限标记与原目标边界

对本有限全正源/率，原一次观测满足 O_t=t s+B_t，h=√q O_t=tqσ+√q B_t。条件于同一个原零场样本 σ，h 是均值 tqσ、协方差 t diag(q) 的高斯向量；t>0 时该协方差正定。有限混合密度在 R⁹ 处处正。

原曲率是有限配分函数、正分母和有限分量和构成的连续函数。在显示场严格负，就有一个完整九维开邻域严格负，该邻域在每个 t>0 的实际输出下有正概率。这仅是支撑论证。没有证明其负部压过正部，也没有计算 actual 期望；小率坐标下该事件概率可以很小，不影响支撑事实，更不据此得出平均失败。

已否定的命题是：对任意有限铁磁图、任意固定非负递增的原 component mark、任意原场和任意单点坐标，都具有非负 coordinate curvature / 关于后验单点均值的凹性。一个合法 φ、一个合法有限场已经足以否定这组全称量词；本稿进一步保留全正原源与 qF≤w、ρ≤1。

该 φ 是 all-K event，未被证明属于原 B_A(j,k)、g(A,D) 或其质量/删除产品所生成的受限锥。因此不由本例推出这些受限 mark 的失败，也不推出全坐标 score 和的失败，不推出原 Π_0 同输出加权量的失败，不推出实际 posterior fourth tensor 的上界失败。若后续使用 pair likelihood，原 N_CD、共同输出和完整 posterior inverse powers 仍必须保留；TMC 没有赋予删除它们的依据。

原题的固定临界自由态、原高斯源相关接口、所有实空间尺度的全极限、全部混合矩、scalar OS 公理、非高斯性及规定域上的 Möbius 协变保持原要求。这个有限诱导子图及其显示的正权 w 并未被识别为原无限临界先验或原 w_R；没有调用任何外部 β_c 数值界。

MCC 已证边/三角块结论不变；TG、FC、AC、MC 及此前完整记录/fixed-R/原相对下界只保留各自原先假设与已审范围。本票不重新证明它们、不撤销它们、不把 TMC 的一张票附加到它们，也不宣称完成原三维目标。作者 §10 的全部采用边界准确。

## 13. 覆盖表、审查状态与写入边界

| 作者内容 | 本审查完整重建位置 | 判定 |
| --- | --- | --- |
| TMC1–4、§1–2 全部无编号图/mark/范围 | §§2–3，九个邻接表和全部非邻接类别 | 通过 |
| TMC5–9、全部分量/源/删除定义、致谢 | §§2、4，规范配分、原总质量、精确着色数 | 通过 |
| TMC10–13、D_{ab} 未编号分割式 | §5，全部 support/parity、十六分割和三组有理权 | 通过 |
| TMC14–16、五行表和所有穷尽说明 | §6，连通/两旧块判定、完整正补项和精确余量 | 通过 |
| TMC17–20、全部 cavity/均值说明 | §7，原 exterior square、完整分母、二次系数和曲率 | 通过 |
| TMC21–23、根式与整数不等式 | §8，实际条件场、union bound、有限严格证书 | 通过 |
| TMC24–28、未编号 Z_V 和 Schur 证明 | §§9–10，完整 source mixing、有理余量、原谱帽、重复标签 | 通过 |
| TMC29–30、整个参数/有限 H 段 | §11，精确残差、区间与阈值配方、数值证书的适用域 | 通过 |
| §10 全部 actual-law 与 adoption 边界 | §12，支撑与期望区别、受限 mark 和原目标仍 OPEN | 通过 |
| source 194 LF、freeze 116 LF | §§1–2、13，全部描述符、角色、实际阅读域和旧票范围 | 通过 |

没有发现必须要求作者另版修订的错误。本审查的补充计算只是展开正文已给的有限论证，没有悄然改变候选命题、改换原场、重规范化 Q、修补某个漏掉的正项或引入新的未明前提。

本轮没有运行数学程序、CAS、数值/多项式扫描、模拟或检查器。全部图、parity、整数及有限不等式均按上述解析计算重建；uv run Python 只用于读取字节、JSON 和哈希/末尾 LF 关系的机械核对。未读其他 unit 数学文件，也未写论坛或远端。

**最终数学判定：PASS，一张新的 TMC 完整独立非作者票；旧票数不变，原问题 OPEN。** 写入本文件后将实际全文读回，并重核三份 TMC 对象、全部七个旧绑定、根指南和原题共十二个保护文件及 source/freeze 内的绑定关系。读回范围和本文件最终 bytes/LF/SHA256/Git blob 由最终交接报告；不在这里预先冒称尚未执行的读回。

本轮唯一新增文件为本审票。所有已冻结 TMC/MCC/LME/TG/FC 对象、既有审票、RP 缓存、仓库和其他 unit 均保持原字节；任何未来新修订必须另版及按实际新字节重新完整审查。
