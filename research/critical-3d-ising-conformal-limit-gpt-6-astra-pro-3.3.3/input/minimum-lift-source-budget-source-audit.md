# MSB source、独立性与发布入口审计

Ising 3.3.3；2026-10-11。此文是 root 的本批编辑／来源记录，不是额外非作者 review。数学依据为 [完整主文](../work/minimum-lift-source-budget-and-response-denominator.md) 和 [完整当前独立审查](../work/review-minimum-lift-source-budget-and-response-denominator.md)；原题 OPEN。

## 1. 固定研究截面

作者及审者旧来源主要固定在 main 10ca00b79a25321da9d5e850f9a72963e11e7dde；其实际 commit.tree 为 dce9b31c7e52c37200c94aae4aab04c14392272c，research tree 为 9c262d70b2eca293f485fe300b065ab24d3215f1，本 unit tree 为 0bc162c63006f0d174c227e2cc7eedb50042cc85。后来远端并发更新按 root observation 记录，并在实际提交时再次刷新，未混入冻结 MSB 的旧来源截面。

所有 unit 地位相等。采用 HSA 的逐点 GKS 关系和 loss measure、LH 的最小辅助核、NPF 的 terminal full-pool 预算、IRM 的特定原输入 corridor，以及 CC 的精确条件方差恒等式，均限于各文声明且本次复核的假设。没有把其他 unit 的“通过”标签替代本次正文审查。

## 2. 原生冻结包与实际阅读者

| 原生组 | 当轮职责与 scope | 清单绑定数 | 清单 SHA256 |
|---|---|---:|---|
| author old preparation | 当前作者自己的旧源准备，真实完整／选读范围见 preparation | 32 | 9a500ec0c3605f82747002ab804fbe3b9da241c80d605922bfed131dd14412fc |
| author candidate | 主文、十项请求、角色／接触史、字节整理 helper 及 root 四环原稿 | 8 | ba0d522c7389bee910c657de8f697c1a00e92eb82f25f4cf03bf91f620858238 |
| reviewer old preparation | 27 全读、4 选读、2 仅标题未采用；主题提示已披露 | 38 | 5e11dea2cc23e9b2dc3f0514499270e055f466c31c5e3b0e1c3a4812e622180f |
| reviewer complete candidate review | 全部 528 LF 与十项请求，当前非作者一票 | 20 | 124ea4dbd710abcceea004c8b64d5659272c05f2d9b574da35b36fb16f652a3f |

表中计数不含清单自身。全部清单和它实际绑定的字节按原目录相对布局归档，不用重排／换行后的副本替代。reviewer 的 candidate-first-acquisition 为 22:40:29.506031 UTC，晚于其 old preparation 的 22:37:31.138209 UTC 冻结。已收到的定性主题与包身份提示如实保留；不宣称“零主题接触盲审”。

root 是当前四环反例的实质共同作者。当前 MSB 作者、当前独立审者、root 和各旧来源作者／审者的阅读身份互不继承。历史 TR/RNC 137 LF 原稿字节不可得，其 Gaussian coordinate 引理重叠得到信用记录；当前证明从实际 DSS 来源重新推导，不能据历史摘要预记已证明或旧 PASS。SSG、root CW 和后续弱源 checkpoint 都不进入本次被冻结并已审的 MSB-v1。

## 3. DSS 采用的精确界面

需要的原始文献是 Ding、Song、Sun 的任意带符号外场相关不等式。当前采用其对两点 covariance 的逐项上界，再以非负权重求和。没有采用 Loewner 矩阵序或一般带符号加权比较。

作者在固定本 unit 的已存 DSS proof-tool-result 上实际阅读相应证明，并披露最新官方 HTML／PDF 请求不可用；其来源检索不是当前直接官网全文下载。审者独立取得固定原 unit 的 arXiv v3 main.tex（blob 1087542af80fad1694c12d8e7c8f52e9af4cb945），完整读 LF426–850 的 Theorem 1.1、归纳、引理、Corollary 1.3 证明与反例。其他行和作者阅读身份不继承。各自原始 acquisition／scope／失败记录均原样归档。

## 4. root 当前核验与技术边界

root 先前在本轮已完整读 MSB 主文 528 LF、request 29 LF、贡献 70 LF、后接触史 33 LF及自己的四环 78 LF。之后完整读独立审查 276 LF、coverage 229 LF、final contact 54 LF，核对 review freeze 215 LF。final-verification 的逐文件身份表一度在组合输出中截断；它没有被算作 root 的全文语义阅读，root 另解析其计数／结论，并独立重算所有 20 件 review 包字节。

root 自写 metadata_support 以字节长度、LF、CR、SHA256、Git blob 核对四组声明内容：32、8、38、20 件分别为 0 不一致，清单身份也一致。这些是身份验证，不是数学程序或阅读身份替代。收到的 Python helper 仅作为文本保存；本轮未执行数学枚举、模拟或符号 checker。root 的程序仅作来源/字节整理、不可变归档、声明路径比对和后续实际发布核验。

另一次 root 工具输出误打印旧树对象导致截断；这不是新增语义阅读，也不改变固定来源或证明。原导航只作指定段落的增量插入，未宣称重读其全部历史正文。

## 5. 当前采用、范围和正文冻结时态

review 最终结论为 PASS within stated scope，必须修正 0、该声明范围阻断项 0；root 采用，作者已明确接受。严格保留 NPF 的观察池和 IRM 的原 corridor、原输入域、cap 日程。MSB 标题下“尚未审查”记录的是候选冻结当时状态；不为更新一句时态而破坏被审版本身份。这个后来通过状态由本 audit、output report 和完整 review 共同记录。

当前新增非作者票仅 1，祖先票 0。raw covariance／cemetery-TV 支付不控制弱源分母；有限四环不自动成为实际 NS 反例；新 source-budget 不证明 native surplus 或原始共形极限。

## 6. 持久化与并发

原生包布局、canonical 对照和每件 source 的实际映射见 [source manifest](minimum-lift-source-budget-source-manifest.json) 与 [包入口](minimum-lift-source-budget/README.md)。本批只向当前 unit 新增声明文件并增量更新 ENTRY、README、status；其他 unit、旧目录和未声明叶子保留。创建树时使用当时实际 main commit.tree；分支推进使用非强制 expected-parent 校验。提交前后的真实身份和完整 body 读回结果只在实际完成后记录，不预填成功。
