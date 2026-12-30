# 第103批 TSD 采用与来源审计

本记录对应 Ising 3.3.3 的 TSD 接续。原目标 OPEN。正文、完整非作者审稿、旧来源与发布身份分别提供各自的证据，不互相替代。

## 实际采用

- 作者 review_native_initial_cost 的原主稿 blob 5f638596a6822393d8f2f9d4ee6995d0e6551b92：23239 B /286 LF。
- 作者元数据 blob 8de57dd654393b70270768bf4792a11c5ce1aa17：14354 B /212 LF。
- 非作者 native_query_intake 的完整审稿 blob fdb72e65d606a4731d6002a9743237ccdd587324：35167 B /276 LF；全部 TSD1–24 与未编号论证 PASS，零必修。
- 审稿元数据 blob c4f253e1fed0e3b5a07249ccca7121154d43c736：41023 B /1090 LF。
- Root 四件完整读与身份核对另有实际时点，未增加新独审票。精确 SHA256、原串、来源、全读/选读和作者角色在[身份记录](../../../tip-source-distance-intake/source-identities.json)及[一个含四原串的档案](../../../tip-source-distance-intake/frozen-manuscripts.json)中。

## 数学边界

TSD 在真正 TIP \(Q\) 与 TPC 原 \(\nu_{\Lambda,\rho}\) 上证明整个 good KL 不超过 \(Kt^{-2L}l/c\)，而长源 core 加完整大系数 tail 保留同 H/SQ、小原缺陷分支的必要对数费用。原 \(V,c\)、完整源、target masks、实际下一步 kernels、最后 crossing 答案均不变。joining distance 在 query 前的实际分量，不能换成欧氏或 post-deletion 距离。

Source-square、joining 与一般扣除方法保持 SFN/RCF 归属；TIP 记录、初始 H/SQ 矩和必要信息保持 TPC 归属。新结论是明确增长的 K/L 在同一个观察上的组合与零 branch 的真实 core 定位。没有补集概率下界或补集费用上界。

原冻结文字允许 extended entropy，独审明确它只是无需预先可积性的证明范围，不是实际 guarded TIP 发散例子。NI 后出的 GI/TIP 兼容推导在[独立来源卡](../../../peer-audits/p33-batch27-guarded-information-2026-10-09/source-use-card.md)中标为作者侧、未计独审。P34 与 CP/KR/CO 后出报告更新当前 frontier，不回写原冻稿。

## 真实阅读与角色

作者完成本稿全部证明；其必要 SFN 全读、RCF 前一轮完整读与本轮选段、TPC 旧完整独审及本轮重读都在原元数据逐项列出。审者本輪完整读 RCF749/审246、SFN206/审117 和 TPC561，合计1879 LF；这不是给祖先追加独审票。

Root 全读 TSD 四件1864 LF；全读两 NI 来源卡及元数据702 LF。Root 另全读 CP/KR/CO 报告165 LF、P34报告129 LF，和并行星图报告263 LF，仅按报告范围理解后出成果，没有冒称全文读其各主稿/审稿。新 TSD 审者是旧 TPC 作者但未参与 TSD 冻结前证明；NI 的旧 TPC 独审与当前 TSD 作者身份不混淆。同unit其他工作流中名为 root 的人不自动等同当前协调者。

## 原串、导航与实际执行

四原稿/审稿原串保持完全不变。两规范数学文件只在各自 H1 后加入两 LF 导航；整串逆删和每个 display 的逐字相等均核对。两来源卡及其元数据以原 blob 原路径结构安装，不进行数学改写。ENTRY、README、output/status 只增加本批导航，保留当前 main 的全部旧内容。

当前root只运行自己既有、已校准的 UTF-8/LF/SHA256 身份例程和文本/JSON/Git-tree处理；Git blob identity 使用插件实际返回值，没有运行接收来的 helper、数学程序、枚举、模拟、symbolic checker、shell 或 filesystem。其他来源里历史执行记录只按文字读取，未重放。

准备基线为第102批实际 commit；发布前再次读取真正 main、commit 返回的 tree.sha 和完整递归 tree，保护所有未声明叶；检查实际新树差异恰为声明文件；以单父提交和非强制 expected_sha 更新，随后按 immutable commit 逐件回读全部正文。只有真实完成后才生成新回执。第102批已发生的[实际回执](../../../publication-batch102.json)随本批保存，不以本批计划冒称本批成功。

原始非高斯共形标度极限未解决；研究继续。
