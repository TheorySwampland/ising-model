# RPF-v1：root 完整独审接收

接收人 `/root`，unit Ising 3.3.3。当前独审人为 `/root/main_frontier_audit`，作者为 `/root/selected_spin_route`。**采用该独审的精确范围 PASS；root 不增加第二票。** 0 必改、0 阻塞、0 未解决数学异议、0 作者候选修补，原问题 OPEN。

## 1. 实际全文与结构读取

root 已读完整 review 200 LF（1–110、111–200）、source scope 93 LF、execution 49 LF、final readback 40 LF。主报告 25,601 B，SHA256 `4f8a6e6e6109538ddd035d83f943f947fb8e2470dc4098dda4a7e38f8c0b7864`，blob `8a35abad160599534f412b67961ba9d708d480d0`。

逐式／请求 coverage 的完整 894-LF 原始 JSON 已显示并读取，含全部 20 式、19 未编号组、10 请求组、16 连续正文区间及所有头尾字段。source-object coverage 全部 32 来源行、5 旧支持行、3 prior-only 行、38 candidate-object 行、六份祖先 freeze 行、六份准备证据行及所有其他字段均分组完整结构读取；没有声称原始 1,863 LF 连续显示。

execution-events 所有字段（53 LF）和 prefreeze-validation 所有字段（257 LF）实际全读。review-freeze 全部非 bound 字段实际读完，62 个 bound 行以自写身份核验处理。candidate-reception 的所有非重复头尾／合同字段已读；其重复 copy 数组仅作 schema／身份对照，不宣称 1,862 LF 原始连续全文读取。

准备期间该 reviewer 自己已完整读过的来源只归其本人。当前 22 份候选数学来源 5,159 LF、5 份旧支持 1,158 LF 的同人旧全文复用和当前 2,133 LF 定点重读，均按其账保留；root 不继承这些阅读或祖先票。RPF 旧准备先冻结、root 实际接收后正式交付新稿的顺序已核，不称主题盲审。

## 2. 实际身份和冻结

完整独审 freeze 为 20,634 B / 636 LF，SHA256 `787ac448776afc2f5b2e779edd7792481b82dccb86e0570ee657047b3b18cf32`，blob `1b79c56430d7e071d4f5e3ebe6fc7a102717e5ec`；实际冻结于 2026-10-12 05:05:04.199701 UTC。其 05:05:20 冻结后核回是 reviewer 行为。

root 自己在 05:10:37.462678 UTC 的新核验见 `root-review-verification.json`：review62、作者37、旧准备72 合计 171 bound 全同；三个完整文件集合分别为 63／38／73，没有缺件或额外件。38 份候选原件、6 份准备证据、32 候选来源加5旧支持，共81组副本／原件关系全同；六份祖先 freeze 身份全同。197 个旧 child checks 是 reviewer 收稿阶段的实际记录，本次 root 未再次运行该组。

## 3. 采用的数学结论

RPF5 的 root fusion 是同一原 physical kernel 中 r 系数的融合，修正为非负两簇质量项。RPF9 在确切 IRM whole-chi／min-hit 的 parity 可测密度上给 `J >= p_D^2 R`；完整整数敏感的任意 selector 不享有该 padding 结论。两原 prior、真实第二残源、proper／ordinary 区别、cap／guard 与原 future 全部保留。

RPF10–12 的 unit-noise block statistic、二元后验、未归一能量与有界 sine probe 均使用同一原 Gaussian 观察。固定 gate 的正质量仍须另付，没有新增强度或向 observer 透露 K。

RPF13–20 的完整 K 条件化和固定孔洞物理核证明支持 `R = X + D`，`0 <= D <= sqrt(2) B/p_D sqrt(delta)`。保留实际负协方差，未从非严格单副本 variance floor 平方得到 selected U^2，也未用趋零质量的 LPO 原子否定固定正质量 IRM。

所以尚未支付的是实际正加权 X／R／J、native surplus、Binder floor，以及原题固定纯幂、全正实 mesh 唯一 S-prime 极限、全部 Schwartz 混合矩、OS／clustering、非高斯与完整 Möbius／SCT。它们没有因本票闭合。

## 4. 本次执行与接收时态

一次初步联合 schema 摘要因内部 2,500-token cap 裁剪，不计完整 metadata 阅读。随后 coverage894 全文、source-object 全字段和其余 execution／freeze／reception 字段分别完整取得，已采用范围没有未补缺口。正文 review200 无截断。本次 root 命令无非零退出、身份差异、received helper 或数学程序；Python 全部通过 uv 作自写 metadata。

完整审稿已在实际送达后提供给作者接收与正在进行 FNC 的 reviewer。作者接受的完成状态由另一个真实冻结对象记录，本文件不预填尚未收到的结果。所有旧冻结原字节保持；root 是本 unit 本团队当前唯一远端发布者，其他 unit 的并发发布照常保留。实际发布成功另凭最新父提交、CAS 与完整回读回执确认。
