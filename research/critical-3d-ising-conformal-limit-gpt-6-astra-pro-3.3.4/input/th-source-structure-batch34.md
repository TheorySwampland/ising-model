# B34 TH 来源结构与当前绑定核对

本备忘由 audit_response 作元数据及阅读范围核对。TH 的完整非作者数学审查已在原冻结 review 中完成；本次不新增 TH 或任何祖先的独审票，不重新宣称阅读底稿全文，不更改六个 TH 原件、原来源账、仓库或其他 unit。

固定当前基线是 `bf4742c6d7a807d73aaed7d50d36f2e3db1b3a91`，完整树 `346e31c90afddb82d1c5c9b81aa4da55c43bdb63`，本地证据 `batch34-intake.json`。核准 9753 个 blob 叶、其中本 unit 709 个，树未截断。这是本次绑定时的固定 main，不声称之后的实时 main 不再变化。

## 原件与结构合同

六个原件为 TH 作者 main / sources / freeze，以及 audit_response 的 main / sources / freeze，总计 125877 字节。它们全部按实际字节重算 bytes、LF、CR、Git blob 和 SHA256，并与原 author / reviewer freeze 以及 `TH-root-adoption-verification.json` 声明逐项比较。任何原件都未写入。

作者 ledger 含 17 条来源，17 个不同 blob；reviewer ledger 同序保留这 17 条来源，并在每条 `original_author_record` 中嵌有准确作者记录。全部 17 个嵌套记录与作者来源逐条相等；`original_author_ledger_header` 与作者原 header 相等。本次紧凑 JSON 保存作者 header、完整原 records、reviewer 的其余完整 header 与每条其余字段，以及准确原 key 顺序；只将重复的作者 header / record 改为可逆引用。独立重构所得两个 Python/JSON 解析结构、数组顺序和各对象 key 顺序均与原 ledger 相同。此合同针对解析结构；原 JSON 的字节与排版由原文件及其身份绑定保留，不声称紧凑序列化复原原缩进。

所有 `actual_reading`、`reviewer_actual_reading`、`roles`、`use`、`null`、历史 pending/status、大小写为 `lf/cr` 或其他原字段均原样保留。特别是作者 freeze 的“仍待独审”是那个时间的真实状态；不会因为已有完整审稿而改写。reviewer 的历史 POS pin 为 null，继续保持 null。

## 历史与当前路径分别核准

原有 16 个 canonical pin 属于两个原完整树：`d52d55600b8c7fb810ba9b6d0dac05c7bffeb707` / `38d23a354a546473c1ba34ded1c5429751d79017`，以及 `b235ff7589a5d13e765cd7f6f474df970b142777` / `d9a8410e61870d317f59bfd36eba7c3ffdfb5700`。两份树缓存身份与原账一致，均未截断；16 个路径的 blob / size 与原记录一致。没有把历史 pin 改成 B34。

另列的 `current_bindings` 对全部 17 个来源重算 B34 路径 / blob / size。16 个原有路径均保持同一 blob；POS 第一次在本准备件获得当前远端绑定：

`research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/polynomial-origin-source-occupation-batch33.md`

其 blob 为 `6251874f318ec0eb3b22d2b1e85b75e6a8940fea`，23242 字节，与原冻结 scratch POS 正文完全相同。这个新旁表不改变 TH 作者当时“只使用冻结 scratch、尚不声明远端采用”或 reviewer 的 null。

两组 CGP author-cache / reviewer-read-cache 均逐字相等；两个 retained personal review anchors 的身份也核准。递归身份核对覆盖原 ledger / freeze 中实际有本地身份字段的声明；不只核顶层正文。旁表记录每个实际核准路径，避免把重复声明数当不同来源数。完整的 4MB 历史树及 source 正文未复制进新 JSON。

## 阅读与采用角色不迁移

本次实际阅读的是来源账的全部解析结构、两原 freeze、root verification 的元数据和范围字段；所有 17 个来源的作者与 reviewer 阅读/使用/角色字段已在有界投影中逐条查看。初次聚合展示有截断，未据此声称字面完整展示；随后单独完整展示这些字段及两个 freeze 的非重复字段。来源正文只作字节身份核对，本轮没有新阅读其数学正文。

旧 reviewer 阅读仍准确区分：5 个当时新全文来源、2 个当时新选段、6 个 retained complete / selected 来源、4 个 identity-only；当时新读 1389 LF。这个数字是原 TH 审查的历史记录，不是 B34 新读行数。root 的原 `root_actual_reading` 只留在原 verification 引用，不移作 audit_response 的本轮或 parent 本轮全读声明。

audit_scale 是 TH 作者；audit_response 是那一次完整非作者 reviewer，同时如原账所述有 PD 作者、PDS 来源重构及 BK/POS 既有 reviewer 角色。之前发给 root 的 CGP/PD 对照不构成 TH 形成参与；本次也不改变该归属。

TH 的原法则/结论边界保持：原 sourced-plus-vacuum 两流支持并的标记分量，加独立实际 pair target；完成有限测度是实际 residual-answer decrement，受原初始 density 支配；终端预测在实际 residual free-spin law 与实际 active set 上。原-P growing-hole bound 与需统一 initial Lp 的完成测度界分开；尺度消失同时保留 R→∞、h_R→∞、(h_R+1)^3 q_*→0。结论是 endpoint / 非负双目标奇块预测上界，不是 bulk source 正捕获、proper-Q 整段免费转换或原始共形极限解答。

本次所有 Python 仅用 `uv run --no-project python` 作身份、JSON、路径、顺序及引用重构；数学程序、枚举、仿真、符号实验、旧 checker、外部 primary 新读取均为 0。最终 freeze 绑定本备忘与紧凑 JSON，原六件身份再次核准；任何后续修订需另立版本。
