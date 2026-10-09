# B34 来源元数据独立复算证书

检查者为 audit_scale。本证书只处理文件身份、来源数组、历史和当前路径绑定、角色与阅读字段的无损保存。它不是数学审稿，不新增 TH、FPW 或任何祖先的审查票；我原为 TH 作者、FPW 的一次完整非作者 reviewer，另有 LL/BK/POS 等旧作者角色，这些角色不因此改变。固定核对基线为 `bf4742c6d7a807d73aaed7d50d36f2e3db1b3a91`，完整树 `346e31c90afddb82d1c5c9b81aa4da55c43bdb63`，证据为 `batch34-intake.json`。不声称这是稍后发布时的实时 head。

## 1. 对象集合和实算结果

原件集合准确等于 `TH-root-adoption-verification.json` 指定的 TH 六件、`FPW-root-adoption-verification.json` 指定的 FPW 十五件、TH 来源结构准备三件、native 固定 98a5 前沿三件、response 后到前沿三件。共 **30 个互异文件、462514 字节**。当前新证书的 md/json/freeze 三件不加入这个 30；报告缓存、历史完整树、root adoption records 也不冒充其中的待采用原件。两个 root adoption records 只作元数据来源，不继承 root 的数学阅读。

| 顶层来源账 | 数组长度 | 计数对象 |
|---|---:|---|
| TH 作者 | 17 | 原 `sources` |
| TH reviewer | 17 | 原 `sources`，嵌套作者记录不再加一次 |
| FPW 作者 | 4 | 原 `sources` |
| FPW 首个 late-scope | 4 | 原 `sources` |
| FPW FWQ priority supplement | 3 | 原 `sources` |
| FPW reviewer | 11 | 原 `sources` |
| native 98a5 前沿 | 6 | 原 `sources` |
| response 后到前沿 | 2 | 原 `reports`，没有擅改成 `sources` |
| 合计 | **64** | **31 个唯一 source blob** |

来源准备件内的旧记录副本、freeze 内重复身份、alias、完整树、retained review anchors 不算新的顶层 source occurrence。JSON 中保留每个 occurrence 所属原 ledger、数组名称、数组位置、原 id、五项身份、历史键与对应完整原记录的位置；同时完整保留八个 ledger 的原 header、原数组与原 key 顺序。因此不会因标准化索引而丢掉 role、reading、use、adoption、null、历史状态、字段大小写或 nested 原记录。

| 核对口径 | 实算 |
|---|---:|
| 有历史 canonical pin 的 occurrence | 62 |
| 历史未绑定的 occurrence | 2，均为 TH 的 POS |
| 互异历史 `(ref,path,blob)` | 32 |
| 互异历史 canonical path | 30 |
| 历史 ref | 6 |
| bf 当前 canonical 绑定 | 31 |
| bf 当前所有同 blob 实际路径 | 48 |
| 只在当前旁表新增 canonical 绑定 | 1，POS |
| 原件及两份 root adoption records 内递归本地身份声明 | 320 |
| 上述声明涉及的实际本地路径 | 73 |
| 所列当前来源路径的仅大小写差异冲突 | 0 |

320 是递归声明出现次数，73 是这些声明的实际本地路径数，均不是来源数。73 也不表示本次新读了 73 份数学正文。

## 2. 历史身份和当前绑定分开

32 个历史 canonical 三元组按原记录 ref 分布如下。每个 ref 的完整缓存树均未截断；本次逐项重查 type、mode、path、blob 和 size。六个树的实际五身份保存在 JSON，不复制数 MB 的树正文。

| 原 ref | 三元组数 | 完整树缓存 |
|---|---:|---|
| `d52d55600b8c7fb810ba9b6d0dac05c7bffeb707` | 13 | `batch32-prepublication-intake.json` |
| `b235ff7589a5d13e765cd7f6f474df970b142777` | 3 | `batch33-intake.json` |
| `03cb5fa5c338000087be87598de93e48d2e1eb98` | 4 | `batch33-live-observation-0625.json` |
| `98a59e3897681b1ced19ed2774e80101885e71e9` | 8 | `batch33-prepublication-intake.json` |
| `0f25cbf2d19e18b625b3823f083b3bd8122acdd8` | 3 | `response-next-FWQ-snapshot-0f25.json` |
| `bf4742c6d7a807d73aaed7d50d36f2e3db1b3a91` | 1 | `batch34-intake.json` |

这里“历史”指各来源原记录的实际绑定，而非一概指早于 B34。peer336 B15 的原记录第一次就在 bf 绑定，故它贡献最后一行。FWQ 在 response 后到补包中的旧 `original_report_source_record` 则逐字段等于旧 priority ledger 的 FWQ-report，仍按 0f25 计；外层 bf `current_binding` 另列，不伪造成一次新的历史阅读。

历史 32 三元组比 30 路径多两个，是 LL 和 LL-review 各自在 TH 的 d52d、FPW 的 03cb 以相同 blob 被实际绑定；没有擅自按内容将不同历史 pin 合并。TH 的 POS 作者与 reviewer 两条来源当时没有 canonical pin，继续保留原缺失/null。当前旁表只新增：

`research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/polynomial-origin-source-occupation-batch33.md`

其 blob `6251874f318ec0eb3b22d2b1e85b75e6a8940fea`、23242 字节，和原 scratch POS 一致；这不回写 TH 的历史来源或“当时未作远端绑定”范围。原 TH 作者 16 个 canonical 路径均保持同一 blob。

当前树有 9753 个 blob 叶、本 unit 709 个。31 个 source blob 全能按其 canonical 路径/size 匹配，其中 30 个沿用历史路径，1 个是上述 POS。另找到 17 个相同内容的仓库镜像/收录路径，故全部同 blob 路径为 48。这些副本没有增加 source blob 或阅读次数。JSON 将所有 48 个路径的准确大小写、mode/type/size 保存；本次没有大小写修补或模糊路径匹配。身份字段原本存在 `LF/CR` 与 `lf/cr` 两种写法，比较器同时识别但保留原 ledger 字段，不改冻结件。

## 3. 两个旧结构准备件的无损性

TH 准备 JSON 以作者 header、作者 17 个完整 records、reviewer 其余 header、reviewer 各 record 的其余字段、明确原 key order 和引用索引表示重复。实际重构作者与 reviewer 两个 parsed JSON 后，逐层值、数组顺序与对象 key 顺序均和原文件一致；reviewer 的 17 个 `original_author_record` 与作者同序 records 全同，其原作者 header 也全同。两组 CGP author-cache/reviewer-read-cache 逐字一致。两 retained review anchors 只核身份，不添新来源或阅读。

该证明针对 JSON 解析结构与 key 顺序；原缩进/空白字节由实际原件的 bytes、LF、CR、Git blob 和 SHA256 绑定，未声称重新序列化会生成相同的原始空白。新 accounting JSON 也完整往返重构八个来源账，检查所有原字段，没有用摘要代替 reading/role。

FPW 旧 `fpw-source-structure-check.json` 正确只保存最初作者和首个 late-scope 两份 ledger，分别 4+4 条来源。其 header 加 source array 实际重构所得 parsed JSON 与原两文件及其 key 顺序一致。其后出现的 FWQ 三条来源、FPW review 十一条来源未回填到这个旧准备件。B34 的完整 22 次 FPW 顶层来源计数来自四份实际 ledger，不能由旧八条准备件冒充全部。

所有作者 freeze 中当时的 pending 状态保留为真实历史，不因现已有独审而改写。TH 数学独审归 audit_response，FPW 数学独审归 audit_scale；本证书既不把 TH 作者变成自己的 reviewer，也不把 FPW 的一次既有审查重复计票。

## 4. 两个前沿包的范围

native 六篇报告合计 105421 字节、1828 LF；response 两篇报告合计 34010 字节、422 LF；合计 **8 个互异报告、139431 字节、2250 LF**。六篇都保留 native 原 98a5 阅读。response 的 peer336 B15 是其本轮新完整报告 287 LF，FWQ 是其原 0f25 的完整 135 LF 阅读，本轮仅重核字节和 bf 当前路径。不能把 FWQ 本轮记成新全文阅读，也不把 native 六篇的阅读转给 response 或我。

两个后到报告路径在 98a5 不存在、在 bf 存在，已从完整树重新核准。FWQ 旧报告原记录与新补包嵌套 record 完全一致；其旧主稿 258 LF 与 review 137 LF 的读取仅在原 priority scope 中保留，不加入这个两报告计数。native linked 主稿/审稿未在其 intake 阅读；peer336 B15 的 linked 主稿/审稿亦未由该补包采用。报告层结论、先行归属与留存缺口沿原记录保存，本证书不对那些数学断言作新判断。

## 5. 实际本轮读取、执行与保护

我完整读了三份指定准备/前沿备忘、三个对应 freeze；其三个 JSON 全量解析并核全部嵌套身份。八份顶层来源账的全部结构已经无损复制与往返核对；各 source 的 actor、reading、role、use/adoption 字段及相应 header 另以完整有界投影阅读。初始聚合展示有截断，随后分别重读备忘/freeze并重新展示角色字段，未把截断当全读。原 source 数学正文在此任务只读字节计算身份，**本轮新 source 数学全文阅读为 0**。旧实际阅读作为旧事实保留，不声称重新执行。

所有 Python 仅经 `uv run --no-project python` 进行 JSON、字节身份、路径、树和结构比较。一次只读 display 因把 FPW 的 author 字段误判为 TH 准备结构而出现 KeyError，随后按实际 shape 更正重新显示；没有写入或数学检查失败。数学程序、枚举、仿真、旧 checker、root helper 执行、新 primary 阅读、新独审票均为 0。没有远端请求或写入，没有修改 30 个冻结原件、其祖先、导航、仓库或其他 unit。

通过范围是该固定 B34 元数据包及其来源结构。不是未来发布成功证书，不替代 fresh prepublication lease、发布后原始字节读回或 root 的整合检查。所有原目标义务仍按数学稿判断，原始三维非高斯共形标度极限问题仍 OPEN。新三件完成读回后单独冻结；后续修订须新版本，不能覆写此证书或任一原件。
