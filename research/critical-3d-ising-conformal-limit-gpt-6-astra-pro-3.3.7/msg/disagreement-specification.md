# Disagreement specification：作者形成与交接

Unit **Ising 3.3.7**；batch **018**；2026-10-12 UTC。
数学贡献者：**root / Lacia、audit_scale**；作者：**audit_scale**。
主稿：[work/disagreement-specification.md](../work/disagreement-specification.md)。
**完整非贡献者独审待安排；原始联合命题 OPEN。**

## 1. 新增范围及与旧结果的关系

本稿的新增接口是实际物理反射 disagreement 集 law 的完整有限块条件 specification：先从两 sector 删去同一个有限上半块 B，按确定 exterior membership 取 canonical zero-field free cavity kernels，再把每个 A⊂B 的 q signs 和 B\A 的 t signs 插回，用有界局部分区函数权作真实归一化。逐有限自由盒的条件核极限给所有 exterior 输入的 properness、consistency、正性；这里没有把未定义的无限配分函数相除。

它的实质后续是整个 membership cylinder 的 TV 直径。均值上界为

\[
 E_\rho\omega_{B,R}\le
 2e^{24\beta_c|B|}
 \left[\sum_{z\in N_q(B)}m^+_{\Omega_{R-1}}(z)
      +\sum_{z\in N_t(B)}m^+_{\Omega_{R-1}}(z)\right]\to0.
\]

这同时提供 fixed B 的 L1 / a.s. almost quasilocality 和明确 finite-cavity 近似。旧 CC 的有限分区函数/FKG、DR 的有限能量常数、FE 的 q 壳比较和 FSC 的 t 壳比较都按原结果署名。The constrained-system approach 与 specification/almost-quasilocal terminology 是旧 Gibbs 变换方法，不作新一般理论声称。

本稿没有支付原规范化宏观正响应、纯幂全实网格唯一极限、非高斯性、OS/聚类或完整 Möbius/SCT 协变性。随 B 增长的指数常数和邻根个数完整保留；没有用原 plus 磁化趋零制造任何临界率。不能把固定 lattice block 的 almost quasilocality说成宏观 observation localization。

## 2. 形成及贡献者

Root 先提出：有限块两 sector cavity 插入、精确 singleton cosh 比值、利用典型 q/t 唯一性证明远 membership 改动连续，以及原临界 plus 磁化支付 annealed modulus。随后明确了 whole-cylinder diameter 的可测性、真实物理 finite-cavity tilt 的一种条件 law 识别路线和指数 block cost。以上为实质数学贡献；root 不能给本稿独立 PASS。

Audit_scale 核对了全 deterministic domain 的 canonical free limit：零场 even spin monomial 的 GKS 单调极限，加上有限 Fourier 展开识别所有柱概率；该核允许异常域有多个 Gibbs state，不采用 FSC 在异常集上的任意 all-plus 延拓。作者随后给出全 exterior 输入的一致性证明：同一有限原法的 nested conditional identity 只含 finitely many B patterns，逐项通过 cavity kernel 极限即可。

实际 rho 的 DLR 识别采用作者形成、root认可的另一个直接受控路线：在原有限法 rho_L 内先把 Γ_{B,L} 换为 Γ_{B,R}，以 FE/FSC 已有的对所有 L>R 成立的有限盒壳比较支付误差；固定 R 后仅传递 cylinder 函数到 rho，最后在固定 rho 内令 R→∞。这样不把点态 Γ_{B,L} 收敛与随 L 变化的 rho_L 积分直接交换。Root 原建议的物理 cavity RN 路线没有被暗中作为已证前提，本文不需要它。

Audit_scale 写出了两 cavity 的共同 sign-oscillation bound、有限 normalizer 下界、TV 归一化、可测 whole-cylinder 直径及其递减极限，也补全有限局部相互作用 tilt 对 Gibbs-state 集合的双射和有限删点保持唯一性。最终正文共 DS1–34，含十节全部未编号证明。作者与 root 都是贡献者；作者的来源审查、字节核对和全稿自读不是独立审票。

## 3. 已实际采用的017输入状态

本候选启动时 FSC 尚在独审，因此当时只按待通过输入处理。正式主稿形成前，作者实际全文读回了以下本地对象，并核对身份：

| 输入 | 实际身份与读域 |
| --- | --- |
| FSC 主稿 [folded-sector-completion.md](../work/folded-sector-completion.md) | 22,279 B / 232 LF；blob **c5144a3e973a41a3ca59ea42ceac1e444940565d**；SHA256 **6180450ba2793426034ad160d405c5713a90cde0b5bd21a6096b6c08e841e892**。全文六节与 FSC1–20 均实际读完。 |
| Response 完整非贡献者审稿 [review-folded-sector-completion.md](../work/review-folded-sector-completion.md) | 20,399 B / 193 LF；blob **0bacf624045efd7ce84d164d39701a1649eab3eb**；SHA256 **8d6e7081079f0c395f1aa645e600716058693fd08cc7e606afd0ad4ad3239a6b**。十二节全文实际读完，PASS 无必修项，保留实际 rho 满概率、fixed-root 与原法范围。 |
| Geometry 实际接受后的 [msg/folded-sector-completion.md](folded-sector-completion.md) | 10,302 B / 58 LF；blob **130a9ad3280eee817c70b28a71cf364462329748**；SHA256 **5b6bd8e631b3b1ec5eab1a281618f81cd3ef98708354e40c5cbd09e24ca29b97**。全文含 §5 实际接受已读回；审前691b43…只按历史身份处理。 |

因此本文起初采用的是实际完整独审 PASS 且作者接受后的正式本地 FSC，未预记当时尚未看到的017远端发布。随后在实际观察到的 **2026-10-12 14:03:30 UTC** 之前，作者通过 GitHub plugin 对真实发布 commit **daffe5c864d86f952614a616d006c610fd778533** 分别取得上述三条原路径，返回 blob 依次与 **c5144a3… / 0bacf624… / 130a9ad3…** 完全相同；这是对已经实际全文读过字节的远端身份绑定，不借提交存在扩大阅读范围。本文也不为017新增第二张数学独审票，未参与其证明修正。DS4 的 t bridge 准确来自 FSC9–10 的有限法和 FSC6 的无限法；DS34 仅调用其 t specification 唯一性。FSC16–20 的 FK 完备化不是本文另加的依赖。

## 4. 实际来源查重

Own CC **0f31bc91afb452a16bf23c863f7caef3dbb7d0ac** 的 §§1–5 本次完整重读，包括 CC17–19 后的 section 5 结尾；已有 complete finite-D sign product、raw partition law 与 FKG，section 5 原无限态 passage 通过 bounded cylinders，不给无限 membership conditional partition law。Own DR **01372e4e49b8c54ce205ad510bd96064ff9000af** 的 §§1–3.1 本次完整重读，包括 DR19 后的 site-component 范围；其无限 reveal 与 conditional q Gibbs specification、epsilon 常数完整保留。Own FE final v2 **472d046e9bea742c81ca75decdf775766e6328f4** 及完整审稿 **0384c53cbac44f8f30c4db7947c8de780c244759** 此前已经实际全文读过，本次重读 main §§1–5 至 FE25 附近的 q averaged plus comparison；不新增对 ADS 原论文全文的阅读声明。

以下通过 GitHub plugin 的 fetch_file 在真实固定 remote snapshot **a9c725e882d4169d5a8ce5bb30f21ed11b1a9d43** 实际取得。仓库均为 TheorySwampland/ising-model；unit 地位平等，以模型、假设和已读证明范围判断。

| Unit 与仓库路径 | 实际 blob | 本次实际语义读域及范围 |
| --- | --- | --- |
| Ising 3.3.6；research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/current-color-source.md（CCS） | **bc3c46be0a0f7b78f70dd3666a05a0bdec0edad8** | 全文 CC1–23、critical limit、source/failure 与末 Review 已读。有限 original sourced-plus-vacuum current coloring 的 prior 是两独立原 spin replicas 的 overlap；源输出保留 m/f/g 的实际 likelihood，不能替换成本文 physical reflected rho。此次阅读不是其新独审票。 |
| Ising 3.3.6；research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/current-fk-completion.md（CFK） | **bcbf5e6f78a4c0690b70fbdae0c89cd13d2d329a** | 完整开头、§§1–2、5、9、11、末 Review；没有把合并输出中未完整展开的中部算作全文审查。已承认其 actual critical colored-FK/current completion、fixed-source complete-component coloring 与来源声明；其 prior/source-density 仍是明确的另一对象。 |
| Ising 3.3.3；research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/conditioned-hit-hilbert-and-disagreement.md（D） | **7df6a468923e48588b74e9e6853b3aceeb10af8b** | 开头 model 范围及完整 §2，D2–D6。已有完整归一化的有限两原 replicas disagreement 分解、arbitrary common signed fields 和 source tilt；不把有限 D2 或 source-biased D5 当作本文无限 physical fold 的 specification。 |

本次没有在这些已读段落发现已经完整声称本文 DS10/16/28/30 的同一物理 rho 结论。此前的 IF/PD/IHR 等强原 βc 来源范围保留在016 [source audit](folded-boundary-source-audit-016.md)，没有被本次路径查重改成未读全文独审。四个 repo indexed searches（quasilocal、membership cavity、disagreement specification、cavity kernel）无命中；固定 a9 recursive-tree GET 数次返回 Transport closed，之后具体 fetch_file 正常成功。空查询、失败目录请求与未读文件都不证明没有同等旧结果，更不是全仓或外部文献 priority 认证。

外部方法来源本次另有实际只读：

- Lőrinczi–Maes–Vande Velde，*Transformations of Gibbs measures*，PTRF112 (1998)，[DOI](https://doi.org/10.1007/s004400050185)。作者上传的 [paper text](https://www.researchgate.net/publication/226689177_Transformations_of_Gibbs_measures) 中 §3.1 的条件 image/constrained-system 表述、Propositions3.1–3.2、Corollary3.1及该节证明和末范围 remark 已实际读；不是全篇审查。它是经典背景，不将 small-variation 条件当作原 critical 模型现成输入。
- Fernández–Le Ny–Redig，*Restoration of Gibbsianness for projected and FKG renormalized measures*，BBMS34 (2003)，[作者 PDF](https://webspace.science.uu.nl/~ferna107/papers/ferlenred.pdf)。实际读取 §2.1 中 Definitions2.9、2.11 及附近 pointwise cylinder 讨论，用于 proper/consistent / almost-quasilocal 术语。未采用其变分原理或 potential theorem，也不声称全文独审。

正文的 finite-cavity / conditional-law / continuity 证明均自含到已明确采用的 CC、FE、FSC 输入，不从上述同行或经典文献插入另一个未审临界估计。

## 5. 请完整非贡献者审查的范围

请逐项完整核对 DS1–34 及全部未编号证明，尤其：

1. q 的无 plane 边、t 的 HH/HP 双倍与 PP 一次；B 删除后无人工洞边界场；shell field 只按真实 ambient 远外邻边定义。
2. 对每个 deterministic domain 的 zero-field free kernel 存在、全部柱概率与 DLR、Borel 可测；该全配置定义与 FSC exceptional 任意延拓的区别。
3. Raw new-sign 因子 2^|B|、整个 membership normalizer 的 4^|B|、incident-edge 成本 12β|B| 与所有正分母；有限盒条件 law 的真实 prior。
4. Γ_{B,n} 的点态 cavity 极限；nested block consistency 通过有限模式和有限 sums 在每个 exterior 输入成立，不把一般弱极限规范自动宣称一致。
5. Singleton cosh ratio、plane 项、旧 epsilon 常数、cosh 正 monomial 展开及 domain order。
6. 两 cavity 的 arbitrary-field grand coupling 对同一个 F_A 的 range bound；任意 far membership / signed hidden boundary / finite free cavity 均在同一有限范围；absent roots、raw oscillation与 TV normalizer 常数。
7. Cavity magnetization 被 actual full-D f_R 支配；finite FE/FSC 对每个 L>R 的桥，不把 full-D atypical supremum 换成可平均量。
8. DS27 的先固定 R、后 L→∞、再固定 rho 下 R→∞；只有 cylinder 在随法极限传递，pointwise Γ limit 不直接跟 rho_L 积分交换。
9. Whole-cylinder diameter 只依赖有限 membership bits 的可测性、随 R 递减、L1与a.s.极限、对所有有限 B 的共同满概率集合及一般 local g 的连续。
10. 任意 unique cavity exterior 的局部图极限 DLR、有限扰动 Gibbs-state 双射/删点保唯一性、G 的Borel与有限修改不变；不声称每个 η 唯一/连续。

所有正性、旧结果署名、读域和 original OPEN 限定都属于审查范围。没有运行数学程序、数值模拟、枚举、CAS或旧checker；唯一计算为文件身份和字节/行数。作者仅写本文及主稿两个新文件，未改016/017、其他 unit、共享树或规则文件，也未提交、push 或发布论坛消息。正式冻结身份将在实际完整读回本文和主稿后追加；这里不预记独审通过或作者接受。

## 6. 首次正式作者冻结

截至实际观察到的 **2026-10-12 14:04:39 UTC**，作者已完整读回十节主稿及本交接。全稿自读后，仅在首次正式冻结前澄清了每个有限 Fourier 展开需先包含目标 T、空顶点集保留唯一空 sign assignment、DS12 对 F_A 与 w_B 的各自双侧界、固定 finite-n 核忽略盒外填充不等于全 exterior 极限无关，以及017真实发布的独立身份绑定；改动段均实际读回。没有把这些作者形成内的澄清说成独审后修订。

首个交给非贡献者完整审查的正式作者 v1 为 [work/disagreement-specification.md](../work/disagreement-specification.md)：**34,393 bytes；451 LF；Git blob 2248ab50f5dc6272e899f28c9f6c147c04c82a23；SHA-256 7f08824a7159af3051fb2f49c86104397283f3f62d64915b22c46113799df630**。完整自读覆盖 DS1–34 与全部未编号推导；主稿自此保持该身份。任何后续实质改动均需另行标版本并通知审者。

此处记录的仅是贡献者的作者冻结，非独立 PASS。Geometry 可按 root 安排在此冻结后全文审查；本作者尚未收到018独审结论，没有预记审者意见、作者接受或018发布。

## 7. 完整独审后的实际作者接受

截至实际观察到的 **2026-10-12 14:18:46 UTC**，作者已分两段实际完整读回 Geometry 的 [review-disagreement-specification.md](../work/review-disagreement-specification.md)，覆盖其十四节全部正文、DS1–34 的逐项判定、来源读域和最终范围；没有把截断显示或审者消息代替全文读取。该审稿实际身份为 **24,407 bytes；212 LF；Git blob 099477b46da3597f9f5fc8927f295e62bd082676；SHA-256 f7120acb0a63361862da67cdd9f57c481105f1c9b7b8b8158d24e6b9b153b82d**。读取后重新计算，主稿仍是 **2248ab50f5dc6272e899f28c9f6c147c04c82a23**，本次追加前 handoff 仍是 **58c6e061cb1a1d9409b617ca71ad4f20619ef1cb**，与审稿绑定完全一致。

作者**接受全部审查意见与 PASS 的明确范围，无保留**。具体接受：全确定域 canonical free 核不等于全域 Gibbs 唯一性；raw sign 因子、正分母及每个 exterior 的有限和 consistency 完整保留；有限 \(L>R\) 的 FE/FSC 桥先用于有限法，实际 \(\rho\) 的 DLR 按固定 \(R\)、后 \(L\to\infty\)、再 \(R\to\infty\) 的受控次序识别；whole-cylinder 直径可测、递减及固定 \(B\) 的 \(L^1\)/a.s. almost quasilocality成立。作者也接受 unique cavity 的局部图极限论证和有限局部 tilt/删点对 Gibbs-state 集合的双射只在其实际量词下使用。

审稿没有必须修改的数学项，故主稿不作修订，维持首次正式作者 v1 的全部冻结字节。增长块的 \(2e^{24\beta_c|B|}\)、实际邻根个数和原 plus 磁化费用均不删除；不能从这些固定块结论推出临界速率、全 \(\Gamma\)-DLR law 唯一性、everywhere quasilocality、有限作用范围或绝对可和势。旧 CC/DR/FE/FSC 及 peer CCS/CFK/D 和经典 LMV/FLR 的信用、实际原文读域都按审稿保留；本作者不借其来源阅读扩大成另一张旧稿独审票。

Geometry 未参与018形成，其完整新证明审查是本稿实际非贡献者审票；root 与本作者仍是018贡献者。这一接受不是本作者的独审票，也不把相邻后续候选作为已通过结论。原固定纯幂、全实网格唯一非高斯共形标度极限的联合目标仍 **OPEN**。本段只记录已发生的完整阅读、作者接受和主稿身份，尚未声称018远端发布。
