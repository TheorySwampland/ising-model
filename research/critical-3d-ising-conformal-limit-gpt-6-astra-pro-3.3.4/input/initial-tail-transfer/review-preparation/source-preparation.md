# ICT 前置已发表来源摄取记录

记录人：`/root/frontier_review`。阶段：仅旧来源准备；没有新候选正文读取、公式形成或复核投票。本阶段自 2026-10-12 05:09:57 UTC 开始；六件源正文及既有复核均已在 05:15:30 UTC 的时钟观察前完成全文阅读。最终封存时间与五身份见本目录 `identity-receipt.json`。

## 1. 本阶段的独立性和固定读切片

父线程给出的待审候选在本阶段开始时尚未正式冻结。我未打开 `initial-crossed-pair-tails-and-attachment-transfer.md`，未打开其未冻结来源账，也未参与其形成。期间收到父线程的 ICT-v1 正式冻结通知（作者冻结时间 05:13:05 UTC），只记录了任务消息；约定先封存本旧源准备，再另行读取候选。收到冻结身份本身不是读取候选数学内容。

本阶段固定已发表来源切片为 main `a5744e7b90d11f8c6264ebe5dc76ca064a8a2bc5`；tree 为 `192f6205a1d277135852954a957eae8a91f182fe`。使用父线程保存的 `publication-mwa/parent-snapshot-v2.json` 检查六个实际 canonical `/work/` 叶，另用 GitHub connector 在同一精确 commit 逐件取得全部原文。每件新取得的原文均与父线程允许的 `initial-mass-exploration/sources/` 对应副本全字节相等，并同时匹配字节数、LF、CR、Git blob、SHA256。

这是固定已发表切片的来源准备，不是一次新 HEAD 检查，不是全树正文审计，也不是旧会话未发表成果的推测。目录导航只用于找出被明确允许的六个来源；没有打开其他候选、代码、helper 或数学程序。

特别校正一个文件别名：所给 `SG.md` 实际对应 3.3.3 的 **GRC**，即 `susceptibility-growth-and-completed-clock-powers.md`；它不是 GRC 文内另列为祖先的 baseline `[SG]` susceptibility-bound 正文。下文一律使用 GRC，以免误记读域或优先权。

## 2. 实际新全文读域和身份

以下路径均为仓库 `TheorySwampland/ising-model` 在固定 commit 下的 canonical 工作原件；缩写 `U333/` 和 `U334/` 分别表示 `research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/` 和 `research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/`。正文和已有 review 的身份、URL、固定树叶和当前直接读域另完整保存于 `source-ledger.json`。

| 源 | Canonical 路径 | B / LF / CR | Git blob | 本阶段实际全文显示范围 |
|---|---|---|---|---|
| GRC 正文 | U333/work/susceptibility-growth-and-completed-clock-powers.md | 28323 / 369 / 0 | `cd2c9334925db68b2392f00d050228f206eabfe0` | LF 1–200、201–369 |
| GRC 已有 review | U333/work/review-susceptibility-growth-and-completed-clock-powers.md | 25651 / 137 / 0 | `9a53fd280d1edff7269235f0dac11628ceff798f` | LF 1–137 |
| SUI 正文 | U333/work/initial-gaussian-likelihood-moments-on-positive-density-scales.md | 19246 / 252 / 0 | `b64e3371ef83896c6851a32e173510df3d264090` | LF 1–150、151–252 |
| SUI 已有 review | U333/work/review-initial-gaussian-likelihood-moments-on-positive-density-scales.md | 18872 / 107 / 0 | `c63a98630ed87d276df251c6701fa2b5856da75b` | LF 1–107 |
| SL 正文 | U334/work/source-prior-localization-batch21.md | 22807 / 314 / 0 | `db2694e4501e952f2ca0040b5a9801267053cbd4` | LF 1–170、171–314 |
| SL 已有 review | U334/work/review-source-prior-localization-batch21.md | 14354 / 141 / 0 | `7ca00e9444124ba0230a46c8c49071e2e08c01dd` | LF 1–141 |

合计六件、1320 LF，均为全文、无正文显示截断。GRC 和 SUI 当前已发表正文保留了 formation 时的 pending 历史，前置 publication 信息不应抹去该历史；本次没有把当前 PASS 状态倒写到当时形成阶段。

已有 GRC、SUI、SL 的 review 均报告其各自原候选 PASS。这是读取已经存在的 review，并非我对此三件来源新增独立票。Review 作者列出的祖先全文阅读也不自动成为我的阅读。

## 3. GRC 的已发表合同

GRC 处理同一个三维最近邻、零场临界自由态的原协方差及完整 Gaussian 权重。空间 susceptibility 截断是同一无限态协方差的空间求和，不是改变外盒 Gibbs 态。它保留实际原四标记 prior，物理重复标记不删；只有 spin product/current boundary 取对称差。[GRC 正文 §§1–3；GRC review 全文]

GRC 对固定 `0 < eta < 3/2` 沿 strict-record 规则定义单一尺度族 `E_eta`。其 upper logarithmic density 下界是 `(3/2-eta)/(3-eta)`；对 `eta < 4/3`，lower logarithmic density 下界是 `(4/3-eta)/(3-eta)`。上密度使用已有 susceptibility 增长的 limsup 结论，不能改写成全尺度 `3/2` 幂次下界。原 SUI/SD 的参数权限仅到 `eta < 1`；GRC 才明确扩大规则的可用参数区间。[GRC 定理及其 strict-record 证明]

GRC 在同一个 `E_eta` 上给出原协方差的 `gamma=3-eta` 包络，以及原 lattice 的指数空间下包络。`eta >= 1` 的扩展特别用 `r=1` record 比值恢复 on-site 所需的 `lambda_R >= c_eta R^eta`，不能只引用原先 `lambda_R >= cR`。下包络的 annulus 校准、轴向正谱 log-convex secant 延伸使用同一个原 lattice 的协方差；未证明 adaptively deleted graph、conditioned hole 或 FK history 的逆协方差下界。[GRC9、GRC18–20 与 review 对 on-site 的核对]

GRC 的初始四标记 prior 是 `p_R(a,b,x,y)=pi_R(a,b)pi_R(x,y)`，其中 `pi_R(a,b)=w_a w_b G_ab/V_R`；其四源因子 `xi=g4/(G_ab G_xy)` 的期望为 `c_R`，`1 <= c_R <= 3`，不是 mean-one。正规四源 prior 为 `q_R=p_R xi/c_R`。在同一个 `E_eta`，初始 `E_p xi^p0` 对每个固定 `1 <= p0 < 3/(3-eta)` 一致有限。交叉项计算用的是这一个真实双 pair prior；负分母的原协方差指数下界与完整 Gaussian 吸收后才出现确定性求和的分解，不能称作四个原标记独立。[GRC 的初始 ξ 矩证明，特别 GRC21–24]

GRC 的另一个已有部分是在 proper 四源 law 上的完整 root-mass 矩，以及严格匹配的完成核误差矩。其加权累计余项需要正确 NWA 核、共同 nominal rule/observation 停止、实际 two-spin/coin 输入和 prior-to-proper 的指定 measure identity。它明确区分 full-current 源纤维的奇异性和可比较 prefix 的密度，不宣称完整 `Q << P`。[GRC 完成时钟部分和既有 review]

GRC 的有限幂次结论按固定参数和一个固定尺度族理解：对每个固定有限时钟幂次及内部速率，可以另选固定 `eta,p0,q`；不是同一组参数同时覆盖所有幂次，不是 endpoint 界，也不允许令参数随 `R` 变化而保持原常数。它未支付原 `P` 的 later physical response、native capture 或正 Binder 幅度。[GRC 结尾限制段]

## 4. SUI 的已发表合同

SUI 沿原 SD strict-record 族只使用固定 `0 < eta < 1`，lower logarithmic density 至少 `(1-eta)/(3-eta)`。它的初始正向 pair 因子 `T=F_a F_b/(V G_ab)` 是 `d(rho⊗rho)/d pi`；其倒数 `r=1/T` 的矩必须放在反方向的 reference law。SUI 给出任意固定有限幂次的 `E_pi T^p` 与其初始 Gaussian response 因子矩，并给出 `E_(rho⊗rho) r^p` 及 `E_(pi⊗pi) xi^p` 在 `p < 3/(3-eta)` 的一致界。端点只有它陈述的对数或对数平方上界，不是发散证明或最优性结论。[SUI4–5、SUI 正文证明；SUI review]

其 ξ 的证明保留 `g4 <= G_abG_xy+G_axG_by+G_ayG_bx` 的两个交叉项，并在实际 `pi⊗pi` 下处理相应负分母；on-site 和所有交叉 coincidence 都在完整 Gaussian 求和中。SUI 已有初始尾矩结论、原 field/initial likelihood 结论不等于以后任何一步 `Z_k`、删除图 response 或未归一 attachment density 的一致矩。[SUI16–19 与限制段]

SUI 的 prior comparison 只允许给两种标记 prior **附加完全相同的、给定所有标记的概率核**。此时完整有标记输出的密度才仍为 `xi/c_R`；隐藏标记时应取正确 reference law 下的条件期望。其 bounded-observable Hölder 可允许全 history 测试，前提仍是核真正相同。两源加 vacuum 的原完整 currents 与四源加 vacuum 的 proper currents 不满足“因为标记 prior 相比就自动核相同”；也不能免费乘一个无界 terminal score。[SUI20、SUI review 对共同核的核对]

SUI 没有证明所有 real `R` 上同样一致的初始矩，也没有证明其尺度族与任意一个 hypothetical collapse 子序列必定相交。扩大到 GRC 的参数区间必须明确归于 GRC，不能在 SUI 名下悄悄修改原假设。

## 5. SL 的四标记规范和 law 边界

SL 原文在其单一 `H` 包络尺度族上工作：内支为 `A lambda R^(-3/2)(1+|z|_infty)^(-3/2)`，外支为 `A lambda R^(-3)`。它继承 PR/P25 的初始 pair 正反矩，不把该 H 假设变成任意尺度族无条件输入。[SL-H、SL3–4]

SL 定义 `chi4=w_a w_b w_x w_y g4/V^2`，质量 `c=3-2 delta` 在 `[1,3]`；与之比较的独立 reference 是 `nu4=rho^⊗4`。这与 `p_R=pi⊗pi` 不同。SL6 的 `D4=d chi4/d nu4`、SL7–8 的两个 RN 方向均保留正规化 `chi4/c`。独立性只在 `nu4` 中每一个固定 pairing 的两 pair 上使用，不是实际 current record 的独立性。[SL5–8；SL review §2]

SL 的原 NS 首次分离 response 是原完成 law `mu` 下的真实 response measure，其质量是 `m=2-2 delta+l`，不是 `c`。目标逐一 predictable 首次 killing cancellation 给出**初始标记边缘** `K_marks=chi4 K_kill <= chi4`，其中改变源 currents 仅用于该边缘 cancellation。它没有把原完成残余图换成 post-kill proper completion。`a=b` 时间零停止、`x=y` 从不分离，其余重复仍保留。[SL9–13；SL review §3]

SL 在这真实 response measure 上作宏观四标记定位，并与同一原 cut 账户的后来 amplification 两个预算合并。定位控制的是 response-selected mass，不是普通 NS 概率；其 reciprocal remaining correlation 或 later source ratio 仍可很大。没有 reverse response density，因为 killing 因子可以为零。[SL14–18]

SL19–24 使用 switching 的是总整数 current 及 marked compatibility sectors。即使三个 pairing 的 prior 都先改成同一个 `nu4`，条件 total-current 核仍可能在小 deficit 分支近乎互斥；common initial prior 不许可 gratis source re-pairing。其信息量结论的 observation 包括标记和完整 total current，不能降格成 q-only 物理符号恢复下界。[SL19–24；SL review §5]

固定源的 genuine free-box passage 在完整 marked component 与有限 prefix 局部化后进行，再恢复固定 `R` 的全部 Gaussian 标记求和。SL 未引入有限期望 query 次数、统一 outer-box/window 比或把 source exhaustion 与 `R→infty` 交换。

## 6. 本阶段未新增阅读的依赖和原目标

我在先前 AD2 独审中亲自全文读过 exact AD2-v1、AGO-v2 及其已有独审、CCL/MCE/CMS 正文和对应既有 review，并在更早 MWA 独审中全文读过 AEV 等直接来源；其具体身份和真实阅读史已封存在本线程既有 `frontier/review-ad2/` 及 MWA review 来源账。本阶段没有重新显示这些正文，也不把旧读写成今日新读。将来若确需调用，须按当时 frozen receipt 逐件检查所用版本；本准备没有采用未核的新版本。

本阶段同样没有直接重读 GRC 文内的 baseline SG、SD、CET、NWA，或 SUI 的 SIE/IM/PR、SL 的 HR/KS/SRB/ES 等祖先原件，亦未新读 ADC 或其他外部论文。这里只报告六个直接已发表对象的实际原假设、数学范围、证明结构与限制；不继承源作者/reviewer 的所有祖先阅读、不增加祖先票。源权限按假设、证明和归属判断，unit 地位平等。

原始目标仍要求三维临界 Ising 以一个固定纯幂且非零常数正规化，在所有 real mesh 趋零而不取子序列的意义下得到非高斯随机分布极限，并具全部 Schwartz mixed moments、相应 OS 性质和完整共形协变等。上述已发表来源均明确保留 later amplification/native capture、正非高斯幅度及 fixed-power/full-real-scale 唯一极限等缺口；来源准备不改变这些状态。

父线程随后即使全文读取本备忘录和来源账，也只取得这里记录的摄取结果；不会自动继承我对六件直接原文的亲自全文阅读。

## 7. 文本工具、来源故障与封存

本阶段只使用 GitHub connector 的固定 ref 只读取文、自写 `uv run --no-project python` 元数据/JSON 处理和普通文本显示。没有 Git CLI、远端写入、数学程序、模拟、枚举、收到 helper 执行或修改其他 unit/冻结包。

初次寻找同 blob 对应叶时，打印了全部 duplicate alias metadata，显示触及输出上限；随后六个实际 canonical `/work/` 叶在单独紧凑结果中完整恢复。该故障只涉及导航 metadata，不涉及任何正文。六件 canonical connector 获取均成功；无字节不匹配、无正文截断未恢复、无缺失源。

`build-source-ledger.py` 是此阶段记录人自行写的纯元数据与账册构建脚本，不包含数学检查。`identity-receipt.json` 绑定本备忘录、来源账及辅助身份记录；源正文保持精确字节。此阶段的新候选票数和祖先票数均为零。
