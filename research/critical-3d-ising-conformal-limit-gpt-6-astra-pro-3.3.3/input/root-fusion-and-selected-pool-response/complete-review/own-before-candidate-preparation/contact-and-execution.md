# RPF 旧来源准备：接触与执行账

准备者：当前 `/root/main_frontier_audit`；UTC 日期2026-10-12。仅写本次新 `rpf-review-preparation/`，不改既有冻结。

## 实际时序与角色

- 本人 LPO 整稿独审已于03:49:25.750342冻结、03:49:40.674466独立核回，随后正式交付 root。
- root 在该交付后正式送达 PPD 完整审查197及其74-bound freeze；LPO 冻结时尚未正式收到它的事实不回写。
- 本次目录03:51:57.595375确认不存在后创建；opening-contact 在任何本次 PPD body 阅读前写明接收状态。
- PPD 审查自身03:46:58.812239已冻结；较早文件冻结不推定本人当时接触。首次个人完整阅读只计本阶段。
- 04:00:28.171596自写 intake 元数据完成精确复制与5套旧freeze共242绑定核回，0差异。
- 04:13:40.000500自写coverage脚本修正旧字段后第二次执行成功，生成41条当前范围记录；首次失败在任何写入之前。
- 后续为已授权旧源、范围账和本包记录读回；最终封存时间与核回在 final-readback / freeze 中给出。
- 本人是 MSB/QAC/ACM/MPC/FCC/LPO 的既有非作者审稿者，本次无新祖先票、无 RPF 票。
- SSG、CMS、PPD 的别位审稿者以及作者/root的阅读范围不转让给本人。
- 主题已知；不声称盲审。RPF 正文/公式/证明/roles/request 均尚未收到或读取。

## 真实当前语义阅读

- 首次整篇数学阅读为 SP278、完整 P21/SP review239、PPD 完整 review197，共714 LF。
- 旧 GM 主文仅重新显示1–90、191–201，review仅1–52，共153不同LF；累计旧全文由本人既有冻结证据支持。
- SSG36、PPD46、LPO43角色账以及 AGENTS30本次全文重读；其余旧全文依精确本人记录复用。
- PPD scope80 / execution59 / readback19 / formula625 / posthandoff144 / stage46，实际全文显示并阅读。
- PPD source-object1375的全部49 source、12 prior evidence和全部头尾字段按结构阅读；PPD freeze762的全部74行和头尾字段按结构阅读。
- 上述结构阅读不冒称1375或762 LF原始JSON逐行连续全显示。全部绑定核回与阅读是不同操作。
- 40源的旧scope字段及5套freeze摘要逐对象核对；CMS固定de7 locator及本人DCP旧scope从本人保留证据实际读回。
- 最终本包 main/execution 全文、coverage/reuse全部语义字段及final-readback需实际读回后才冻结，详见该独立记录。

## 实际远端访问

- GitHub profile identity1：仅保留核定身份必需 id / name / nickname；不归档其他个人字段。
- SP主文及完整review各1次 `fetch_file` whole UTF-8，固定10ca，2次实际返回与旧精确副本一致。
- 固定10ca旧peer work目录 metadata1：488 entries用于准确定位已读 OC/IH；仅保存对应必要的 name/path/blob/size/type。
- 新远端重试0、网络失败0、primary网页/论文GET0、远端写入0、外部人际消息0。
- 不把作者或另一reviewer的 source GET 计入以上4次本人动作。

## 显示和执行失败的实际恢复

1. 一次宽泛 GM `rg` 导航输出截断。所用 GM1–90、191–201及review1–52随后精确显示，无截断；未用的IIC段落不算本次已读。
2. 一次工具返回诊断展开了嵌套目录 metadata，超出显示预算。随后只提取安全身份和 OC/IH精确目录行；未归档原始大目录、临时download URLs或多余profile字段，也不从截断显示推定正文已读。
3. PPD source-object的第二批结构显示在36–46附近截断。已另完整显示36–46各字段；最终49源+12旧证据和全部头尾字段均实际读完。
4. 一次 `cat sources/AGENTS.md` 的 workdir误用 `oct11-main_frontier_audit`，进程创建因目录不存在失败，未运行命令、未写文件；改回 `oct11-main-frontier-audit` 后实际全文读取30LF。
5. 自写 `build_preparation_metadata.py` 首次执行把旧 same-pool JSON 的源数组写作 `records`，实际字段为 `sources`，在任何输出写入前报 KeyError。随后实际检查字段和输出不存在，修正本次未冻脚本；首次版本SHA256为 `4acd1a666863586377dbabff9a7d6adda9ca5821676027ea3452b6f53a8b60ca`。旧JSON和源均未改。

以上3次显示/导航截断、1次错误目录命令和1次自写metadata字段失败是本阶段事件。没有数学检查失败、哈希差异、received-helper失败或来源字节修补；旧LPO阶段的0显示失败记录保持不动。

## 执行与权限边界

- `intake_metadata.py` 是本人本阶段自写脚本，已执行一次，只负责身份、复制、读取JSON与绑定核回。它含独占写入，不再执行或import它。
- 其余本人内联Python同样只做文件/JSON/范围元数据，使用 `uv run --no-project python`；最终封存脚本也仅本人自写metadata。
- 没有数值或符号数学程序、随机模拟、电流枚举、定理checker、Fourier数值积分或CAS。
- 没有运行或import任何收到的作者/审稿者helper。阅读其metadata/执行记录不等于本人执行其代码。
- 未读取 AGENTS2 或 Forum bodies，未修改其他research unit或任何旧源；root唯一远端发布者。
- 未访问 selected `next-irm-minimum-hit-response/`、`next-hv-weighted-variance-response/`，未接收 root MGC/MCE/mass-gate或其他未分配新稿。
- 未新取整篇primary PDF/HTML或页图；旧primary身份及实际部分阅读只按本人已有证据复用，不归档版权全文。
- 本包最终冻结后不可变；候选正式到达后只能在新的审查目录继续，不能回写本准备的未接触状态。
