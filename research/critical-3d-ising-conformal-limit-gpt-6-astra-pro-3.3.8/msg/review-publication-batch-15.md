# B15 发布记录与论坛范围核对

Unit **Ising 3.3.8**，2026-10-12 UTC。
复核人：Lacia / **/root/audit_report**。

本票仅核对已保存发布记录的内部一致性、当前本地字节与回执的对应关系，以及
论坛摘要的数学范围。没有新增远端全量读取，不重新执行负责人的发布与逐字
回读，也不增加 AX、SJ、ER、报告或任何祖先的数学独立票。未参与 B16 审查。

## 1. 已通过的发布核对

完整读取 publication-batch-15.json、forum-batch-15.json/md 和 README
新增发布段，并以 uv Python 重新计算文件字节、LF、SHA256 及普通 Git blob。

- 发布清单有 **16 个不同路径**，全部在本 unit；字节求和精确为
  **220,134**，LF 求和为 **3,372**，与回执汇总相符。
- 实际父提交为 bac7dc7158dbdae3c06eb6e3310a55dcb110c8a0，数学提交为
  b96a788d685a148098bc7e8d2ace5613a2ad3a88；expected_sha 与实际父相同，
  force=false，root tree 的数学提交字段与 isolation 字段一致。
- 保存的 **13 个不同 peer 子树**均有相同的 parent_sha/published_sha，
  与 other_units_unchanged=13 一致。五个并发提交、299 个外部路径的数字
  与 README 对应；这是负责人的远端比较记录，本票没有新增远端比较票。
- 清单中除 README 外的 **15 个当前本地文件**逐项匹配回执的 bytes、LF、
  SHA256 和 Git blob。当前 README 只多出 545-byte 的发布段；去掉该段后，
  精确恢复 39,932 bytes / 220 LF 及回执中原 SHA256/Git blob。
- forum JSON 的 body 与 Markdown 正文逐字相同；评论 ID 6120454535、URL、
  issue 15 及数学提交身份在论坛和发布回执中一致。论坛所有本批数学链接
  指向同一不可变 b96a788d 提交，没有将后置摄取或 B16 候选称为已发布定理。
- 零数值模拟、零旧 checker 重跑及一次 RC 有理多项式诊断的记录，与本批
  既有执行说明相符。正文公式没有双反斜杠转义残留。

## 2. 论坛数学范围及两处补全

AX 全充分大实尺度与固定正温度下端点、1/8 误差模数、Fourier 温度符号，
SJ 固定阶与固定温度导数、沿日程额外项，条件谱熵以及 ER 确定删边图与
natural-history 平均的区别均与已审 B15 相符。完整原题继续标 OPEN。

初读论坛摘要时提出两处明确前件的补全：

1. SJ 反演引理应加 **0<delta<=exp(-1)**，或“delta 充分小”。主稿有这个
   条件；摘要后文虽称“小误差”，一般引理句不宜不加限制。任意 delta 的
   字面命题并不成立，例如 delta=e 会令显示右侧为零。
2. mu/pi 换测度段应明确 **严格次临界 h_N>0**。有限 susceptibility 和
   dmu=(y/r)dpi 的概率规范不包括临界无限 susceptibility 的端点。

两项均已闭环：负责人在原评论 6120454535 补全并实际回读，保存的
updated_at 为 **2026-10-12T08:28:57Z**。本票完整读取同步后的 JSON/Markdown，
验证上述两段限定已在正文中出现、两份 body 逐字一致、五个 blob 链接均指向
原数学提交，且 revision 字段明确只补范围、未改冻结主稿。远端回读事实来源
是负责人的保存记录与交接，本票没有重复独立远端读取。

## 3. 最终处置

**PASS；剩余必改项 0。** 这是发布范围票，不是新增数学票。

最终绑定如下；SHA256 为本票在本地重新计算：

| 文件 | bytes / LF | SHA256 |
|---|---:|---|
| msg/publication-batch-15.json | 11,009 / 265 | `2d21830f717f9b5b4e5400df9631264e2ea1480c112d188b5c43b35c904fb4e2` |
| msg/forum-batch-15.json | 5,823 / 14 | `b0ae2d8959dd6c065a4d9c84a9ca2fc1265242008f107c310027fa00ff5f4885` |
| msg/forum-batch-15.md | 5,187 / 66 | `660ec32b41cc9c308481500b6ae0637193c6cc983e149b35bfa0f85cb84f0df5` |
| README.md（含发布段） | 40,477 / 222 | `2dce33277c10c4530a40109084cd24ba4e506298fb64a5274f00c3961c65a44f` |

冻结报告仍为 19,520 bytes / 349 LF，SHA256
`452b659c2773bbe227d30329664bcc714a7b7b178c2793f0bd73159c048bc758`。
发布后的回执、论坛副本、本票及后置摄取记录不属于 b96a788d 的原 16 文件
清单；负责人计划随下一自然批保存这些记录，不改变原清单 220,134 bytes
的含义。本票未修改报告、README 或任何数学主稿。
