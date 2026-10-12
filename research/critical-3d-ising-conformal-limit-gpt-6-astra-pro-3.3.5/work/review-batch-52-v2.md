# 第 52 批 v2：合并后采用核对

审阅者：`/root/review_current_occupation`。日期：2026-10-12 UTC。范围为本 unit 的自然 batch52-v2 发布采用；本审阅者是此前 OC3 的完整非作者审阅者，不是 OC3 作者。本次仅新增本稿，未修改任何冻结对象、导航、其他 unit 或远端。

**结论：PASS（本次采用范围）；required 修订 0。OC3 原完整非作者数学审阅仍为一张 PASS，本 v2 增加 0 张数学票、0 张同行票。** 本稿接收冻结 v2 的报告、来源、行政基线及链接范围；未执行 batch52-v2 发布。原三维临界非高斯共形全标度极限继续 **OPEN**。

## 1. 本次实际读取及绑定

以下三件均已在本次逐行完整实际读取，工具输出无截断；字节、LF、SHA-256 与 Git blob 同时重核。

| 冻结对象 | B / LF | SHA-256 | Git blob |
|---|---:|---|---|
| [v2 报告](../output/batch-52-v2.md) | 8367 / 118 | `7ada42bd8c48010bfd4a3ed26ce8f3d5e98768a0faafedcb848aba899a5cf84d` | `cf1dd24a6cec0d9366c320e10341fcea969d908a` |
| [v2 来源](../input/batch52-v2-source.json) | 23894 / 527 | `a9c7a08e7bb6e17d904c286c04a4451577e86686b0b2d8f5bc59117b2998fd1b` | `28533ce1b29fa1868b875a7d4dbd454283afc851` |
| [实际 merge 收据](../input/checkpoint-merge-2026-10-12-publication-receipt.json) | 52499 / 1363 | `63f66d17e8c641ed7be12dacd409fb407441f0912c40ac9b69d4901d33a378ff` | `29dd6b30e254207cb5ffd6bbb5b403c738945b64` |

实际完整范围：报告 1–118 LF；来源 1–270、271–527 LF；merge 收据 1–280、281–560、561–840、841–1120、1121–1363 LF。另完整读取控制目录 `batch52-v2/` 的三份导航 diff（ENTRY 21 LF、README 18 LF、input/README 17 LF），以及 `report-freeze.json` 223 LF、`pre-review-manifest.json` 162 LF、`count-derivation.json` 62 LF、`navigation-record.json` 74 LF、`new-link-record.json` 324 LF、`v1-preservation.json` 105 LF。

`batch52-v2/baseline.json` 为 196881 B / 6609 LF，SHA-256 `5282ea2d1865b9cd475d2cf7f0ddb233b87a9f3f9b4f6dcf2cf330cc4cd38e15`，Git `d3269d7176cf3d1d0de398f7390c4d5f4a174c59`。本次实际读其 1–200 LF，并完整机械解析全部树记录；没有把该解析记为 6609 LF 的人工全文阅读。对 own、其 19 个子目录、research、root 共 22 个 Git tree 重新按 Git 格式计算对象身份，全部与基线匹配，三个返回树均未截断。

在 v2 形成前的只读准备中，本审阅者已新近完整重读 [v1 报告](../output/batch-52.md) 1–188 LF、[v1 来源](../input/batch52-source.json) 1–280、281–560、561–835 LF、[v1 采用审](review-batch-52.md) 1–158 LF；这些真实阅读按相同身份复用。三件 Git 分别为 `b18c1ad210b0c07d1dc6cca681f991d872e21b40`、`9926d7c40a1b9395b059f7e3a774bc01779effa7`、`7be6d721e5bbf5aa79f64a476b27466dbd3d1cfd`。其完整 SHA、大小与 LF 由本次来源逐件绑定，当前保护核验一致。

## 2. 原 OC3 结论的采用没有变更数学前提

本次复用此前真正完成的 [OC3 完整独审](review-original-current-occupation-third.md)及其[证据](review-original-current-occupation-third-evidence.json)：原正文 460 LF、来源 307 LF、冻结 62 LF、完整审稿 356 LF、审稿证据 589 LF，均已在原独审中实际全文读取并重建 OC1–OC21 与无编号证明；作者接收 107 LF 及其证据 436 LF 也已真实全文接收。本次对这些原件、精确副本及其绑定重新作字节核对，没有把重复采用计成第二票。

v2 报告 §1–2 对原模型、法则、等式和后果的转述准确：有限无自环零场自由 pair ferromagnet、有限非负耦合、完整非负 source `w`、非负 `q`、`F=Gw`、`qF≤w`，每个 `F_k>0` 的原物理根，包括 `q_k=0`。原 source-plus-vacuum 完整整数 current 的正偶数占据、vacuum 延长与重复 endpoint 的标记根全部保留。

精确采用的是
\[
F_k E_{Q_k}\!\left[M_C^3+3M_C\tau_C+6\operatorname{tr}(AB_C^2)\right]
=6H_{3,k}+U_k,\qquad 0\le U_k\le4H_{3,k}\le4F_k.
\]
RP8 的有序、可重复四场展开与精确二场恒等式分别支付 `tr(B³)`、`M tr(AB)` 的消去；两个指定四阶 matching 收成原 source 的 `4H3`。非负迭代 `GD_qF≤F` 保留原 source 和尺度。这里不用删除差 PSD、不用 current FKG/BK、不用任意六阶 matching，也不新增 AM59、OC4、OM 或 root 的裸三阶降至 6 猜想作为前提。source-free 独立块的任意 rates 不产生无条件全图谱帽。

联合费用上界 10 在孤立自旋 `q=1` 可达；裸三阶只采用上界 10，未声称它最优。同行 WPT 三件的固定提交为 `4df1a13a71a6d8f7d496d51d2186f4be167560b3`；本审阅者原已完整实际读取其正文 440 LF、review 132 LF、acceptance 78 LF，本次核对相同精确身份并复用原范围。WPT 仅提供合法原路径族的三阶必要下界 6 及优先归属，不是上界前提，不产生本次新 peer 票。因而本次采用 `6≤sup E_Q M³≤10`，不采用一般图阶乘上界。

报告所述 `Q_k(M≥L)≤min(1,10/L³)`、`E[M^p 1_{M>L}]≤10L^(p−3)`（`L>0, 0<p<3`）及这些固定幂的一致可积均符合原 OC3；未由三阶有界推出三阶自身一致可积。原根 law `Q_k` 与 Gram 加权 `Π_0` 的角色始终不同。

## 3. 真实合并收据与历史顺序

收据、已保存的实际 `merge-update-result.json` 成功返回及 `readback-recovery-001.json` 内重新 GET 的固定 commit 一致支持：merge `eeae4e81405a754d0312424f293e7496583c1cb0` 于 2026-10-12 18:22:13 UTC 完成，真实双亲为 `38ea39225717552303100145bb2eba1c6f5ef61f` / `62990e040e160b802fbe00f9ccb04153aae9182e`；root/research/own 树与本次 baseline 一致。另实际完整读过 `merge-commit-created.json` 和 `root-review-reception.json`，其角色是执行及审稿接收记录，不是新数学票。

117 件 checkpoint 原件与 9 件新增合并审阅文件合计 126 件、3,091,696 B；本次逐项核对收据中的 SHA、Git、B、LF 与本地原始缓存，并与固定 merge own tree 及 `raw-readback-complete.json` 全部 126 项绑定，均匹配。126 件中没有任何一件进入本 v2 的变更集合。此前原 776 件均被合并继承，给出 `776+117+9=902` blobs，19 directories，921 条目。

固定远端 raw 回读的执行者是 root；本次接收其实际记录并重核缓存及树身份，没有伪称又亲自作 126 次远端回读或全文重审所有历史数学稿。记录保留一次只读服务断连、36 件已存成功记录、随后 90 件成功恢复，完成时间 18:32:19 UTC；恢复未改权限、未重复 merge，未声称调用不存在的清缓存接口。报告据此陈述的执行边界准确。

自然第 51 批提交 `6b50a565ad415fa538c062a7b8f5d9f444c1b656` 及其真实收据、上述已完成 checkpoint merge、此后 batch52-v2 实际执行时的最新 main 分别是三个时间锚点。本审稿不把已完成 merge 当成尚未执行的 batch52-v2 成功记录。历史 checkpoint 路径中的 batch55–64 也不改为自然批次号。

## 4. 发布路径、导航与精确副本

**报告 §4 的“11 件精确副本”按来源的逐件清单明确解释为：OC3 七件＋WPT 三件＋第 51 批实际收据一件。** 最后一件是行政执行记录；“11”不是 11 个数学对象。这一组成在来源中完整明确，本审作采用说明，无须改写冻结报告。

| 集合 | 件数 | 本次核验 |
|---|---:|---|
| OC3 七件、WPT 三件、51 收据一件 | 11 | 逐件与 original/cache 及来源身份完全相等 |
| 保留 v1 报告、来源、采用审 | 3 | 原字节与历史副本一致；旧 pending 与旧计数保持历史身份 |
| 新 v2 报告、来源、本采用审 | 3 | 报告、来源由 freeze 绑定；本稿是唯一后补新审阅对象 |
| 已完成 merge 的实际收据 | 1 | 与控制目录原收据逐字相等 |
| 修改既有 ENTRY、README、input/README | 3 | 三份完整 diff 已读，before 绑定固定 merge raw，after 与实际导航一致 |

对 902 个旧 blob 路径与来源的最终变更路径集合独立去重，得到 **18 new＋3 existing navigation＝21 changes**。没有新增目录；候选为 **920 blobs＋19 directories＝939 entries**，原有 **899 个非导航 blob** 的路径、mode、type、SHA 从基线继承。该计数是固定本次基线上的候选发布范围，尚不是未来更新后的远端回读结果。

三份 diff 的全部新文字准确限定 OC3、同行 WPT、合并范围和 OPEN；只有 ENTRY 另把旧 batch51 标题标为历史。用完整 before/after 字节重新生成 unified diff，与三份冻结 diff 完全相等。重新解析 v2 报告与三导航新增块的全部 46 个链接 occurrence，逐项与 `new-link-record.json` 对应；目的地均为固定基线中的 blob 或本次明确新路径。原来 3 次待补引用均指向本稿，交接时本稿已存在。46 是上述限定范围的链接 occurrence 数，不冒充整个仓库的链接总数。

`pre-review-manifest.json` 的 20 件现成对象全部匹配，再加本稿即完整 21 路径。14 件冻结 v1 对象逐件保护通过；旧 17 changes / 14 new / 790 blobs / 6 directories 描述合并前未执行计划，不作为新 main 计数。实际第一亲本保留的 13 个其他 unit 树、research 共享项与 root 共享项在 merge 收据和当前基线中一致；本 v2 仅替换 own 的所列导航并加入所列文件。

## 5. 接收边界与终验

已合并的 [AM59→HM6 及 GM/HM 归属说明](checkpoint-merge-2026-10-12/README.md)保持独立采用范围。本审阅者此前针对 batch58/61/63/64 的真实合并审及已读 AM/HM 原文按其原证据保留，本次不转移成额外历史票，也不把这些合并前提接到 OC3 证明中。

AGENTS 31 LF 的此前真实全文阅读继续遵守，当前精确身份重新保护；未读 AGENTS2 正文。原 problem、RP、HM、DC 的先前完整阅读按旧票范围复用，本次重核四个本地身份及其 canonical＋一终止 LF 关系，均一致；未改本地缓存。所有程序仅经 `uv run` 进行 JSON、字节、Git 对象、路径或链接核验，没有数学枚举、模拟、符号程序或旧数学测试复跑。

root 在本审形成期间明确报告已完成：v2 报告 1–118 LF、来源 1–527 LF、三完整导航 diff 21/18/17 LF 的真实阅读，身份与 §1 一致；较早合并显示对 source 中段截断未计全文，随后已单独无截断重读全部 527 LF。root 对 merge 收据的人读范围仅 1–229 LF，另完整 JSON 解析及 126 项绑定检查；这与本审阅者自己的 1363 LF 全文阅读分别记录。root 还在 staging 前重核全部 20 个 pre-manifest 对象相同，v1 采用审 158 LF 是新近完整阅读，OC3/WPT 则准确复用旧实读。此处记录的是 root 自己的实际阅读报告，不增加其数学票。

来源在冻结时写下的 pending 由上述实际后续阅读及本次新稿补充，不回写旧 source 或 v1。root 对本稿的最终接收依发生事实另行记录；真正发布仍须以执行时最新 main 为父提交，保持其他 unit 与共享树，并在成功后形成新的提交及逐字回读收据。本稿既不预填这些未来成功事实，也不新增确认流程。

本稿形成后须由本审阅者完整实际读回，并再次确认报告、来源、收据、三导航、v1 与原件保护身份；最终 B / LF / SHA-256 / Git 随实际交接报告，避免本稿自哈希循环。原共同输出 `p_t^3`、inverse-Gram、moving 第四张量及原正时间相对预算仍未由 OC3 支付；原三维固定纯幂、全部正实网格尺度的唯一非高斯共形全极限继续 **OPEN**。
