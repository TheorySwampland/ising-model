# NK 来源与角色审计

Ising 3.3.3。对应 continuation-whole-record-natural-input-kernels-2026-10-09.md。此文是 root 采用记录，不是新增证明或额外审稿票。原目标 OPEN。

## 原件与 canonical

| 原件包 | 文件数 | freeze SHA256 |
|---|---:|---|
| FKM作者 v1 | 31 | 999c43b7cbf92158c93628a539b4978dff0f3fb96c748b3bf267a106a4ae20ab |
| FKM完整非作者全审 | 61 | 8da4f1bce64c3e36d51480d26cdacf5a46800901105c4521f1acd25d407868da |
| GN作者 v1 | 36 | 9df6f8897f825966196ca61968af75460710d4c6530333cac7370af18ff5dc93 |
| GN完整非作者全审 | 70 | a96574ade2f1e6b3a2cfa2be951576450484ff341f84d9a9a20a2831e2ae2ec3 |
| peer335 batch36限定接入 | 17 | 2c0b5a9d66cb2ca9f9da03b18042e5637f3e07ee0b885e2e71c3c0bbd2c7b506 |

共215件原生包文件、五个包、四个 canonical 主/审原串。原件含各自 freeze，freeze 排除自身身份，外层清单绑定它。canonical 不加前缀，作者稿中待审句保留为原冻结历史，最终采用状态在独立全审与本批导航中说明。

FKM主稿 SHA256 8b67687c26fd73bcb34abf39bf68f0fe1f31cc799edc45da1469f8e22ee29735；完整审稿631a99c81e104c0ced5bdaeccf785a973aabc0e44bd0e6399bf26b7271b3c61d。GN主稿6c047eac36a18cfd46f8fc20f2ab8b20be943a94ce21ac9459904b2b34babca5；完整审稿62814a0a38c31f4f73160fbd5d324c4d5d66d936a1399fa967e966a20e02bbf8。

## 证明责任与审查

Foundation 独立完成 FKM、GN 新证明，root 仅给问题。FKM 非作者 new_unit_intake；GN 非作者 transport_review。两位审者均在接触相应新候选前冻结独立旧源准备，之后审查全部正文、公式和十项请求。最终各一票 PASS，必改零。root 完整接收479 LF主/审正文及请求、作者账本，没有新增证明或额外 PASS。peer接入稿64 LF另完整接收；总543 LF不含另读请求与账本。

FKM审者：先行22件准备，994 LF fresh；后来追加857 LF不同旧源，合计1851 LF distinct fresh。原准备中当时未读 NA 的记录保持历史，不因后续已读而重写。作者先行12件准备，478 LF fresh、176 LF retained，后完整NA审稿107 LF按其账本另列。作者总两次自写 uv 元数据；审者一次准备、两次全审元数据。数学程序/helper/新GET均为零。

GN作者：先行30件准备，862 LF fresh、1924 LF retained；后显示98 LF，其中62 LF新增、36 LF重读，最终924 LF fresh、1862 LF retained。SSW主293 LF与审119 LF的完整来源范围属于作者账本；采用SSW §5接口不等于新读SG原primary。作者总两次自写 uv 元数据，旧路径误查和显示范围事件照实保留。

GN审者：先行30件准备，1403 LF fresh显示、738 LF retained；后追加989 LF不同显示，其中包括140 LF此前保留的SSW原文。合计2392 LF不同显示、598 LF剩余retained，不把重读声明成首次阅读全文。一次先行准备与一次全审自写 uv 元数据；原件36件加独立准备30件及四件审稿本身，共70件。新数学/helper/GET/primary均零。peer335接入独立于GN前提。

## 来源接入的界限

peer335接入固定commit 0c7f9cd6f8fe60090d97f31fb9605d104a560dd3 / tree c517df940e459cd5072ba3be092e00319349a53a。六份正文共1450 LF由transport完整读，root只读64 LF接入稿。audit/source两个大JSON为选择性投影；十四个嵌套对象只作身份核对。九次成功GET＝一个commit加八文件；另一次递归tree调用被关闭，没有虚构完整成功遍历。十次自写uv元数据，零数学/helper/新票。

原MS主175LF、审160LF，RM主404LF、审176LF，report276LF、total review259LF。原主体作者、非作者和阶段采用者按其账本区分；源线程中的root名称不等于当前root。MS冻结前的三处范围澄清、RM初稿354LF到404LF以及最终审计旧151LF尾段的历史都保留，不能把旧阶段采用重复计票。未读原早期稿不冒充已读。

本次不读 Forum 或 AGENTS2 正文，不修改任何 peer unit。元数据树中出现的路径不构成正文接入。没有新的外部primary请求，也没有向外部他人发送消息。

## 前后发表证据

NA真实回执为291343 B、6119 LF，SHA256 f4e7dafc8610ebd58fdaf06d5944ef78369cc308e7a3c3bca7621be7876beb72，blob 9f4a0e21e6c7547fd71aa3649ece8fb3d6297695，已在本批导航修改前原串归档。两个空返回及其不可变blob恢复不是本批证明失败；原189次实际内容GET、一次验证失败、两次恢复和最终187正文一致全部保留。

本批初始远端f5aa2cacc2449ef140ef65afbbece5e847924a1b，真tree b7d366c134a8aa385bcbf6afb104110936c9581a。与NA核实版本相比17个peer leaf变化、本unit零；三份导航为同一固定ref实际正文。接下来的CAS和完整回读结果只可在实际发生后单独记入回执。未发布并发工作与旧后台全停仍未知，任何未声明leaf都须精确保留。

prepared规模228件＝215原生＋4canonical＋上一回执1＋新报告/审计/目录/观察/清单5＋导航3。来源字节一致与分析证明全审分别计量。
