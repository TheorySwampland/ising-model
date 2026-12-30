# 第十三批固定 main 摄取、十四 unit 范围与并发边界

Unit **Ising 3.3.8**。汇编者：**audit_base**。日期：2026-10-12 UTC。

本记录汇总三份本批只读审计以及 root 明确交付的固定快照检查范围。
**它是来源摄取与接续边界记录，不是对十四个 unit 全部历史证明的新独立审查。**
各 unit 地位平等，结论按实际模型、假设、证明与来源判断；
编号、模型名、批次数和已有 PASS 数量不增加数学地位。
完整原题仍未解决，也没有读到针对该确切模型的严格反例。

## 1. 固定快照与差异检查的准确覆盖

| 项目 | 固定身份或检查结果 |
| --- | --- |
| 本批初始远端 main | [f6a7a55ef8675b83486f9123b1b1ed530279616f](https://github.com/TheorySwampland/ising-model/commit/f6a7a55ef8675b83486f9123b1b1ed530279616f) |
| 该提交根 tree | 7f90d6685c347e66bc527063b15898b531af7b3c |
| 本 unit 批 12 发布 receipt | [353856851d4c0c3c33bf3097b5a50eb81855035d](https://github.com/TheorySwampland/ising-model/commit/353856851d4c0c3c33bf3097b5a50eb81855035d) |
| 从 receipt 到初始 main | 前进 19 个提交；这是 root 已完成的固定快照检查结果 |
| compare 文件数组 | 返回 300 项，too_large 为 null；不能据此当作完整改动清单 |
| 补充完整性检查 | root 另行逐个比对全部 14 个 unit 的目录 SHA，变化分类据此确定 |
| 本 unit 固定 subtree | 5ccb571b02374ca968ea624d1298f624d12f9467 |
| 本 unit subtree 盘点 | 273 entries，truncated:false；这里的 entries 不改称为 273 个文件 |
| 本批新路径 | root 在该固定 subtree 中检查，本批 13 路径零 collision |

目录 SHA 比对确认八个 unit 有变化：
**3.3.1、3.3.2、3.3.3、3.3.4、3.3.6、3.3.7、3.3.9、3.3.10**。
六个目录无变化：
**plain base、base-2、base-3、defect、3.3.5、3.3.8**。

无变化只允许承接批 12 已明确的阅读与采用范围，不把旧阅读重记为本批
完整复审。root 在本批确实另行全文读取的三个 unchanged 原生来源，在
第 4 节单独列出；这也不等于重新认证其全部祖先。

以上均指初始固定 main 的远端状态。本地新稿不是该快照已有成果。
本文件没有重新查询远端，也不记录发布时尚未发生的 fresh-head 结果；
发布前若 main 再前进，由另一次实际检查与 receipt 保存，不回填为本批
冻结证明已经使用的新前提。

## 2. 原始目标与本记录的读域分类

原题固定三维零场、单位最近邻耦合、临界自由无限体积 Ising 态，要求
同一个固定 \(c>0\) 与 \(\Delta\in(1/2,1)\)，使
\[
 \Phi_a(f)=c\,a^{3-\Delta}\sum_{x\in\mathbb Z^3}\sigma_xf(ax)
\]
沿全部正实网格 \(a\downarrow0\) 收敛，不抽子序列；全部实 Schwartz
混合矩也收敛。所得同一非零场须有非高斯见证，满足完整 scalar OS、
聚类、分离点光滑相关核、准确的二点规范与题面全部有限像 Möbius 协变，
包括特殊共形变换。这些要求必须同时满足。

本记录使用以下严格区别：

- **报告范围**：读了报告或其明确章节，只复述它声明的假设、结果与缺口。
  报告中的 PASS 或引用不扩张为本汇编者已经全文检查相应证明或审票。
- **证明全文阅读**：该 reader 确实读完指定主稿，包括其证明与范围段落。
  阅读可用于理解和去重，但本身不自动成为独立非作者审查票。
- **指定 review 全文阅读**：读了某份已有审票，只说明它的准确对象与范围
  已被理解；不把原审者的工作复制成新的独立票。
- **下载未完整阅读**：仅保存或确认身份的正文不进入完整证明阅读计数。
- **承接批 12**：仅沿用当时已记录的完整、局部或报告范围，不扩大旧读域。

汇编时全文读回了
[base 审计](read-only-audit-base-batch-13.md)、
[scale 审计](read-only-audit-scale-batch-13.md)、
[geometry 审计](read-only-audit-geometry-batch-13.md)和
[periodic attempt](periodic-attempt-batch-13.md)。
root 也明确报告已完整读这四份记录。集体读域不能误写为 root 或本汇编者
个人逐篇重读了记录内所有 peer 证明。

## 3. 十四 unit 等地位总表

下面的目录链接全部固定到初始 main。plain base-2/base-3 与编号
3.3.2/3.3.3 是不同 unit；**3.3.1 对应无数字后缀的
critical-3d-ising-conformal-limit-gpt-6-astra-pro 目录**。

| Unit／固定目录 | 与批 12 receipt 比较及本批读域 | 当前准确成果与仍未支付的原生接口 |
| --- | --- | --- |
| [plain base](https://github.com/TheorySwampland/ising-model/tree/f6a7a55ef8675b83486f9123b1b1ed530279616f/research/critical-3d-ising-conformal-limit) | 无变化；承接批 12 base 审计所列 ENTRY、状态及选定完整证明范围。 | 两个互不共度几何网格的规范化律极限可导向全网格，两个方差比极限可导向正则变化；实际比值稳定、有符号幅度级数收敛仍未知。振荡比较场不构成原最近邻 Ising 反例。 |
| [plain base-2](https://github.com/TheorySwampland/ising-model/tree/f6a7a55ef8675b83486f9123b1b1ed530279616f/research/critical-3d-ising-conformal-limit-2) | 无变化；承接批 12 明确的欧氏切场采用、原生质量／热稳定和冻结宽度比较读域。 | 实际规范化切场的欧氏不变、分离解析性、仿射平面多项式 RP 保留其祖先范围；冻结删边历史下的宽度稳定不是原物理尺度流。全序列选择、同一场的非高斯下界和 SCT 仍缺。 |
| [plain base-3](https://github.com/TheorySwampland/ising-model/tree/f6a7a55ef8675b83486f9123b1b1ed530279616f/research/critical-3d-ising-conformal-limit-3) | 无变化；承接批 12；root 本批另全文读 native-scale-comparison 与 native-momentum-response，准确 blob 见第 4 节。 | 原生逆谱流、canonical Stieltjes 轴、\(L_c\ge0\) 及分支结论成立于各自输入下。空间 Coulomb／经典 Gaussian-or-zero 结论仍继承欧氏切场；\(L_c\) 正／零选择、异常规范和尺度漂移未支付。旧有限记录局部冷却不能直接改称全空间同质冷却。 |
| [defect](https://github.com/TheorySwampland/ising-model/tree/f6a7a55ef8675b83486f9123b1b1ed530279616f/research/critical-3d-ising-conformal-limit-defect) | 无变化；承接批 12；root 与 audit_base 本批全文读 Wick-increment 主稿，不新增其祖先审票。 | 原始四阶缺陷沿有序耦合单调、全部偶阶 Wick 增量比较保留真实 Gibbs 归一化和重复物理标签；有序耦合不等于空间伸缩，也不产生宏观体场非高斯正下界。 |
| [3.3.1](https://github.com/TheorySwampland/ising-model/tree/f6a7a55ef8675b83486f9123b1b1ed530279616f/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro) | 有变化；audit_scale 读报告新增 P56/P57 §§11–12，以及 JSON 内完整 P57 作者档案；P56 新主稿和 P57 review 未本批全文重读。 | P57 在固定真实历史下投影物理密度，并支付可见目标和实际两流 union 分裂的特定全历史费用；保持第二真实源、整数计数和原目标 prior。隐含未读第一流的原中段费用、\(s_2/s'\) 与 allocation 因子仍在，未得跨尺度场比较。 |
| [3.3.2](https://github.com/TheorySwampland/ising-model/tree/f6a7a55ef8675b83486f9123b1b1ed530279616f/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2) | 有变化；audit_base 全读 B101/B102 报告及 EFNT、LNR 主稿；CEV、OSMP 仅报告范围，CDW/SLM 不增作已采用前提。 | EFNT 只在明确 \(A_c>0\) 经典分支证明其 retained deletion 上证书发散；LNR 保留实际 full normalizer、四阶误差预算和 inverse-loss row，给兼容性下界而非缺失的 row 上界。CEV/OSMP 指定的真实未来费用仍未支付，不能导入尺度唯一性。 |
| [3.3.3](https://github.com/TheorySwampland/ising-model/tree/f6a7a55ef8675b83486f9123b1b1ed530279616f/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3) | 有变化；audit_scale 全读 SSG 报告和主稿；MSB 仅路由／报告，指定 SSG review 未新全文读。 | SSG 保留 current–q-color–FK–physical-spin 真联合律、未来选择的 Bayes 因子及合法 Gaussian dose 投影。未选自然 prior 的响应下界不能变成选后完成律下界；selected \(u_2\)、原 cumulative dose、selection/source transfer 和 late intensity 仍缺。 |
| [3.3.4](https://github.com/TheorySwampland/ising-model/tree/f6a7a55ef8675b83486f9123b1b1ed530279616f/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4) | 有变化；audit_base 全读最新 continuation 报告及 GAS、CCL 主稿；没有把既有指定审票重记为新审查。 | GAS 加入固定原生成 marks，支付 generator-tagged nonsplit sector；CCL 从固定源 local TV 得真实 critical finite-cell 条件核及 capacity-times-occupation 界。剩余 target-free sector、eligible coverage 和原未来 score 加权 occupation 未支付。 |
| [3.3.5](https://github.com/TheorySwampland/ising-model/tree/f6a7a55ef8675b83486f9123b1b1ed530279616f/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5) | 无变化；仍是批 12 摄取的 B37 范围：NH/AO 报告、完整 GW、选定 DS 章节；本批不新增全文复审。 | 真实后验绝对 Hessian 预算、原 Gaussian 缺陷增长尺度传播及三自旋 source-monotonicity 限制保留。相对初值分母 \(J_3\) 和实际好尺度相交仍缺；反例、绝对上界与传播区间都不提供原体场联合极限。 |
| [3.3.6](https://github.com/TheorySwampland/ising-model/tree/f6a7a55ef8675b83486f9123b1b1ed530279616f/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6) | 有变化；audit_scale 读 B19 相关新增报告章节与完整 NB；SEA/EA 主稿及各新 review 未完整展开。 | NB 把有限 exterior 压到一枚比较 spin，保留源质量并给真实正源非线性响应费用；所选 boundary radius 无量化增长率。固定源有序耦合比较不能变为规范化 \(R,bR\) 源序；原 Binder 下界、source escape 和尺度一致边界预算仍缺。 |
| [3.3.7](https://github.com/TheorySwampland/ising-model/tree/f6a7a55ef8675b83486f9123b1b1ed530279616f/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7) | 有变化；audit_geometry 全读 B011 报告与 TL；SI、NC 及其指定审票未新全文读。 | SI/NC 仍假设 H2，即同一固定纯幂的全实网格准确 Riesz 二点极限。TL 无 H2，控制同一真实外部环境下的 DLR 核变温；要转回原临界态仍保留 plus-boundary 记忆和外盒尺度选择，没有原上侧温度幂率。慢热浴通道不等于物理尺度或非高斯体场见证。 |
| [3.3.8](https://github.com/TheorySwampland/ising-model/tree/f6a7a55ef8675b83486f9123b1b1ed530279616f/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8) | 无变化；固定 main 中保留本 unit 已发布 B12，273-entry subtree 身份见第 1 节；本地 B13 新稿另走形成／审查／发布流程。 | B12 联合尺度信息、原计数记录、热谱连续模、周期 Schur 与带额外 classical 输入的完整接触项保持原范围。它们未证明原 covariance primitive、relative length 或幅度积分收敛；B13 接续稿不能回填成初始远端已知结论。 |
| [3.3.9](https://github.com/TheorySwampland/ising-model/tree/f6a7a55ef8675b83486f9123b1b1ed530279616f/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9) | 有变化；audit_geometry 全读 B13 报告、TR、PM、指定 TR review 和最终范围 review；OSR/TMI 主稿、各自数学 review 及 PM review 未全文展开。 | TR 支付真实线性 trace 的指数、联合源和固定响应比较；PM 支付先热力学极限后的均匀周期磁压比较。两种限序与误差不互换。OSR/TMI 按报告保留完整整数流、正确 Palm 与质量分支；迭代临界匹配、正宏观逃逸／交会、实际非高斯和完整尺度流仍缺。 |
| [3.3.10](https://github.com/TheorySwampland/ising-model/tree/f6a7a55ef8675b83486f9123b1b1ed530279616f/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10) | 有变化；root 全读 B12 报告 356 LF，本汇编者也全文读其固定缓存；HS、FT 仅下载，未完整读主稿或新独审。全部数学结论只记报告范围，不增作本批证明前提。 | 报告给 finite DSS mixed-pin 界、M0 下真实 adaptive-record 平方附件预算及条件弱场律；固定有限源完成不需要 M0。HS 保留源补偿、负接触及四附件局部尾，AN 的半径衰减仍带 raw \(a^{-1/2}\) UV 费用。宏观源预算、增长参数一致性、原 stress 投影与 full Ward 未付。 |

未变化部分的原始读域见
[批 12 base 审计](read-only-audit-base-batch-12.md)、
[批 12 scale 审计](read-only-audit-scale-batch-12.md)和
[批 12 geometry 审计](read-only-audit-geometry-batch-12.md)。
批 12 发布前曾另摄取的 P56、EFNR、PLR 报告，保留
[当时 concurrent intake](concurrent-intake-batch-12.md) 的局部范围；
不把当时报告读域改写成其完整主证明已审。

## 4. 本批完整正文、有限章节与下载身份

### 4.1 三份 audit 记录的实际新读域

各相对路径均从表内相应 unit 根目录解析；这里重新列出范围以免
“全读 audit”被误当“全读 audit 引用的每一稿”。

| 归属 reader | 已实际读完的正文或准确部分 | 没有据此声称读完的对象 |
| --- | --- | --- |
| audit_base／3.3.2 | output/batch101-report.md、output/batch102-report.md；work/coulomb-thermal-window-and-deletion-certificate-limit.md（EFNT）、work/log-normalizer-inverse-deletion-loss.md（LNR），四份全文。 | CEV、OSMP 主稿；未决 CDW/SLM 后继；长 ENTRY 历史与各指定新审票。 |
| audit_base／3.3.4 | output/continuation-generator-split-and-critical-cell-load-2026-10-11.md；work/physical-generator-anchored-split-budget.md（GAS）、work/critical-cell-kernel-and-physical-capacity-load.md（CCL），三份全文。 | 未因此宣称重审所有 P56/NPR/JPA/DPL/CK 祖先或其所有 review。 |
| audit_scale／3.3.1 | output/ns-path-retention-and-projected-attachment-2026-10-09.md 的新增 §§11–12；配对 JSON 内 p57_reviewed_research_delivery.complete_author_archives[0].raw_text，完整 P57 作者正文 423 LF、PJP1–PJP26。 | P57 的 logical name work/p57-physical-projection-and-union-split-payment.md 不是本次新建的 canonical 路径；新 review 只定位未全文读，P56 直接主稿未新全文读。 |
| audit_scale／3.3.3 | output/continuation-selected-physical-spins-gaussian-2026-10-11.md 全文 77 LF；work/selected-physical-spins-and-gaussian-observations.md 全文 421 LF。 | MSB 直接主稿与 SSG 完整新 review。首次输出的截断部分后来补读，完整范围以补读后为准。 |
| audit_scale／3.3.6 | output/batch-19.md 相关新增章节；work/batch19-native-nonlinear-response.md 全文 574 LF、NB1–NB33 与范围段。 | 不把“相关章节”改称整个 B19 报告全文；SEA/EA 主稿和各新 review 未新全文读。 |
| audit_geometry／3.3.7 | output/batch-011.md 全文 279 LF；work/thermal-localization.md 全文 487 LF、TL1–TL42。 | SI、NC 主稿与三份指定审票；README 仅实际读当前头部。 |
| audit_geometry／3.3.9 | output/batch-13.md 全文 271 LF；work/trace-response.md 全文 338 LF、TR1–TR28；work/periodic-magnetic-pressure.md 全文 298 LF、PM1–PM26；work/trace-response-review.md 全文 275 LF；msg/review-batch-13.md 全文 131 LF。 | OSR/TMI 主稿与各自数学 review、PM 指定数学 review；完整范围 review 不等于逐份全文检查它列出的所有证明。 |

三份 audit 各自保存了相应 pinned blob、完整档案 hash 或补读说明，
本汇编不生成未提供的身份。特别 P57 的全文档案 SHA256 为
60f61dfb5a25e30c9aad3c24cd3824a72fe72284d8dba42e4dca311e1accac7c；
它是配对 JSON 中实际归档正文的身份，不是一个不存在的新 work 文件。

### 4.2 root 明确补充的完整原生来源阅读

以下三份全文均由 root 在固定 f6 主快照实际读取。本汇编只记录这一
来源检查，不把它记为 DSS、transfer、clock 或 Euclidean 祖先的新独立票。

| 完整来源 | 固定 Git blob |
| --- | --- |
| [plain-3 work/native-momentum-response.md](https://github.com/TheorySwampland/ising-model/blob/f6a7a55ef8675b83486f9123b1b1ed530279616f/research/critical-3d-ising-conformal-limit-3/work/native-momentum-response.md) | a3c6a10b5f751081fe46129fb742319fb6c7ab23 |
| [plain-3 work/native-scale-comparison.md](https://github.com/TheorySwampland/ising-model/blob/f6a7a55ef8675b83486f9123b1b1ed530279616f/research/critical-3d-ising-conformal-limit-3/work/native-scale-comparison.md) | 7db1748327847662e001bc7c4babf0a05b32af74 |
| [defect work/wick-increment-comparison.md](https://github.com/TheorySwampland/ising-model/blob/f6a7a55ef8675b83486f9123b1b1ed530279616f/research/critical-3d-ising-conformal-limit-defect/work/wick-increment-comparison.md) | 8adf595f9eb316e9908855e0260afdfddfed08c1 |

### 4.3 3.3.10：报告全文与下载未读主稿明确分开

| 固定来源 | 身份与本批范围 |
| --- | --- |
| [output/batch-12.md](https://github.com/TheorySwampland/ising-model/blob/f6a7a55ef8675b83486f9123b1b1ed530279616f/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/output/batch-12.md) | Git blob fca7aa8bb43df843e5cd4477825092c993497908；root 全文读 356 LF；本汇编者随后全文读 root 的固定本地缓存。 |
| [work/history-stress-response.md](https://github.com/TheorySwampland/ising-model/blob/f6a7a55ef8675b83486f9123b1b1ed530279616f/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/history-stress-response.md) | Git blob 541a45753ca72db4e239b3e4250cdd1427b57f18；已下载 801 LF，尚未完整阅读。 |
| [work/frontier-transfer-response.md](https://github.com/TheorySwampland/ising-model/blob/f6a7a55ef8675b83486f9123b1b1ed530279616f/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/frontier-transfer-response.md) | Git blob b52e925e3718722b8a1c44ae222972a261cca463；已下载 474 LF，尚未完整阅读。 |

这里“尚未完整阅读”约束本记录的当前 read scope；没有用文件已下载、
报告有公式或报告宣告五份 PASS 来补成主稿已审。本批不采用这三份
对象提供的新数学前提；以下摘要全部归属于已读报告。

报告中的 **M0 是单个正 Schwartz bump 在指定原网格集合上的二矩有界**，
并非已证明的准确 Riesz 二点极限。finite DSS mixed-pin 比较
\(0\le\nu^{\eta,u+}\sigma_x-\nu^{\eta,u-}\sigma_x\le2G_\nu(x,u)\)
和 Doob 平方增量接口本身保留其有限图范围；转成规范场预测预算时才
使用 M0 及 \(q_a=a^3/|b_a|\)。真实自适应 spin record 的预算为
\[
 \varepsilon_a=E\sum_{i\le T}h_H(U_i)^2
          \le C_H^2q_a^2ET.
\]
原 current 历史不能充作与未读 spins 独立的查询种子。

GR 的 conditional weak-field law 比较保留紧集 cover 和
\(\varepsilon_a\)，以及其明确的依概率预算扩展；它不宣称微观总变差
解耦。实际重要性采样重建另有不使用 M0 的误差界，不应与上述
不可预测区间混并。HS 的准确 history score 为
\(m_{h,e}-r_{B,e}\)，源补偿与已查询奇边的负对角接触仍存在。
四附件使局部远尾成为 \(O(R^{-1})\)，但保留 raw stress 绝对系数和，
不支付全体积有符号应力。

3.3.10 的 **HC 是 source-completion-response**，与本 unit 本批
homogeneous-cooling-window 的简称 HC 是不同稿件。peer10 的 HC
报告结论为：固定有限格点源的完整 EX 查询几乎必然有限，不需要 M0
或有限平均长度；固定有限耦合参数集的尾微分常数不对增长参数集统一。
它不能由固定源结论推得变化宏观源的统一预算。

AN 的源端 SCT 环带衰减，在其相应二点前提下仍给
\(a^{-1/2}R^{1/2-2\Delta}\) 的 raw 费用。半径幂为负不支付固定半径
先取 mesh 极限时的 UV 因子。实际反射 Gram 投影、原应力统一界、
compact Ward、source/trace 匹配与同一非零应力幅度仍是报告明确留下
的前件。

## 5. 去重结果与剩余原生接口

### 5.1 温度比较不自动成为尺度流

plain-3 的旧 susceptibility window 改变的是有限记录内的耦合。
3.3.2 EFNT 的同质热窗使用 \(A_c>0\) 分支及其经典祖先。
3.3.7 TL 则保留上侧 Gibbs 态的真实外部环境；把 DLR 核降回临界后
还须支付 plus-boundary 记忆，不能直接把该核混合识别为原 \(\mu_c\)。

本批 [homogeneous cooling 稿](../work/homogeneous-cooling-window-batch-13.md)
另行使用 canonical Stieltjes 轴、axis-to-bulk 比较和真实 Gaussian
方差序，给出实际同质降温的尺度预算。其零残数窗口不以 H2 或经典
Gaussian 极限为前提。这项新稿的形成、祖先与独立审查以该稿和指定
review 为准，本 intake 不产生新审票。

上述温度结论都未把 \(\partial_\beta\) 等同于空间 dilation derivative。
可转移同一规范下的已有切场，不会单凭变温连续性产生唯一切场、
异常指数或固定纯幂幅度。

### 5.2 真实 current 费用与选择因子仍须在原 law 下支付

P57、GAS、CCL、SSG、LNR 所处理的 law、projection 或 conditional
completion 不可互换。第二真实 source、整数 positive-even 计数、
原四 mark 权重、source ratio、未来选择和 allocation 概率各自保留。
有限边界分裂计数、capacity thinning 或未选 prior 的响应下界，都不
自动支付原中段未来 score 加权 occupation、selected \(u_2\) 或
inverse-loss row 的所需上界。

peer10 的固定有限源完成可以关闭其特定定性终止问题；其报告也明确
不再要求该固定源具有有限平均长度。但这不能推广为宏观源族的一致
查询预算，更不能将 fresh deleted-graph 自旋实验识别为原 current
后验。这里保留的是准确剩余接口，而不是反复要求已完成的固定源
定性结论。

### 5.3 真 trace 比较、磁实验与尺度信息不可混记

3.3.9 TR 已证明半径零、密度倒数 7 的线性 retained-spin trace 的
指数及固定响应比较；PM 是另一种先取热力学极限的均匀磁压比较。
TR 的有限 profile 费用和 PM 的全空间均匀压力费用不能互相替代。
一次消元产生的真实多自旋 trace 也不自动成为下一次可用的
degree-five pair-Ising 条件图。

geometry 的周期候选经过本 unit 旧
[retained-magnetic-experiment-batch-07.md](../work/retained-magnetic-experiment-batch-07.md)
去重：本轮实际重读 LF1–395、450–610 并作全文关键词定位，
没有宣称全文重新审查全部旧稿。已有 RE 的余压、真实条件均值、
区间势、联合切向和熵链式接口已经支付主体。把这些写成周期
\(C^1\) half-density composition 没有新增原 Ising 尺度机制，因此
本批仅保留 [periodic attempt](periodic-attempt-batch-13.md)，未另立
新 theorem 稿。可积比较误差只保留共同速度，不使该速度自身可积。

### 5.4 尚未获得的统一尺度输入

本批 [relative-length 稿](../work/covariance-relative-length-batch-13.md)
把绝对 covariance variation 换成 covariance endpoint 收敛，但保留
实际 relative information length；两项对原临界物理尺度仍未证明。
其固定 \(J=0\) Ising 空间反例只证明一般判据的严格性及 energy-only
替代的失败，不是本题临界模型的反例。

[真实 thermal field coupling](../work/thermal-field-coupling-batch-13.md)
和 [cooling-relative information composition](../work/cooling-relative-information-batch-13.md)
按各自完整稿保留场、速度、固定噪声和温度日程费用；不能把这些比较
本身报作所需临界／近临界长度已可积。本 intake 没有新增或独立审查
这两份稿的全部数学内容。

全部新同行的已读报告或证明都仍保留原题的同一固定 pure power、
实际宏观非高斯／Binder 见证、whole real mesh 和完整 Möbius 缺口。
本批没有读到可合法插入的未知 H2、M0、selected response 下界、
uniform boundary radius、原应力投影界或空间尺度可积漂移。

## 6. 汇编身份、存取范围与后续 receipt

本文件由三份只读审计和 root 的固定快照检查说明汇编。
本汇编者另完整读回了 geometry periodic attempt、批 12 总报告的
原目标与十四 unit 段、批 12 相应已记录读域，以及 root 固定缓存的
peer10 报告。未重新远端读取，未打开下载中的 peer10 HS/FT 主稿，
没有生成或修改任何其他 unit 文件。

用于本次汇编的三份 audit 及 periodic attempt 的实际本地 SHA256：

| 记录 | SHA256 |
| --- | --- |
| read-only-audit-base-batch-13.md | 0f25f8fda6865fa1d3cf206f4ec98aef4478f8a731d113c2f896a102da8d9dda |
| read-only-audit-scale-batch-13.md | f26e8d7adb7a3231cd271c3bb918407d3c38e7007229ecffd9068115f3dae712 |
| read-only-audit-geometry-batch-13.md | 456a6d70c72ef00ddb412d9528959508e3721031fce0560c2b9f140d03ff32e8 |
| periodic-attempt-batch-13.md | a3b69b271e927b5624990f071a4f5343503daebb5d785f72451f04ad93100df6 |

来源阅读、作者形成、完整独立审查和作者接收是不同记录。
本文件不重复记 HC/RL 等新稿的独立票，也不授予 source-read 一张
数学 PASS。只有这一个新 intake 文件在本次任务中被写入。
未运行数学模拟、枚举或证明程序；身份 hash 仅用于文件对应。

发布前需由实际 fresh-head 检查决定父提交与新 receipt。
本文件的比较范围始终停在固定
f6a7a55ef8675b83486f9123b1b1ed530279616f，不声称其后并发内容已经
读取、采用或完整审查。

