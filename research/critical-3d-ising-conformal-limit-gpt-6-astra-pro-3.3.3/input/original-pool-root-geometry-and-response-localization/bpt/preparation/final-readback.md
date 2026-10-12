# BPT 旧来源准备：实际最终读回

本记录由 `/root/source_response_route` 在2026-10-12 16:44:29 UTC 的实际时钟返回之后写成；它记录已经完成的读取与核验，不预记随后 freeze 或 postcheck。

最终 `preparation.md` 94 LF／16,950 B 已全文返回 `dfcbd0`；最终 `execution-and-contact.md` 59 LF／8,161 B 已全文返回 `171729`。opening29 LF 全文 `8b58fc`。FEP 作者回应在本目录开始前已独立冻结、读回、正式交 root，没有混入 BPT 准备或改动旧字节。

最终 `source-scope.json` 全部1,284 LF、20条 canonical记录及所有头尾字段都已读：1–500 `adcc49`，501–750 `556ab2`，751–1000 `85b817`，1001–1284 `ee3dc5`。前8件 provenance 的未冻文字精度编辑之后，相关最终字节也已再次读回；原问题 locator 的空 ref 保留，没有补造 fixed commit。

四条本人既读全文证据的 `personal-reading-projection.json` 294 LF 全文 `4c0410`；peer ledger 的指定18个顶层字段与8个完整 mappings 投影300 LF全文 `ed9654`。后者满足所交局部 reading_requirement，不扩大成原104 LF ledger 及深层 guards 全读。

`initial-intake.json` 947 LF 全文三段 `3b070d`／`0d0191`／`b8683c`，包含所有22旧对象／锚、8直接成员和14副本记录。`final-verification.json` 864 LF 全文 `e0af7e`，实际167项 checks全部相等。此为当前本人直接核验，不继承其他人的程序执行或证明阅读。

20件旧source的实际阅读要求已完成：14件当前全文；BCR／BCO两篇main采用本人原全文并作当前定向复看；其两篇完整review采用本人精确旧全文；ENTRY仅1–40和ledger所指字段范围。源的完整对应正文／review或paper-check／作者后置说明范围逐项见source-scope；没有只凭标题或另一位作者的摘要补记全文。

最终 `build_scope.py` 173 LF 全文 `d2ebef`；其实际较早执行版是全文 `40f17c`，一处静态来源说明后来编辑、没有重跑生成模式。`finalize_metadata.py` 185 LF完整读 `f0389e` 后执行verify，返回 `7866d7`，16:43:16.975085 UTC，167 checks／0 differences。其他现场own metadata均已在各次执行前全文读过；原失败版本保留。

本阶段显示裁剪1次（metadata structure393 tokens），已完整恢复；own schema失败1次，真实five-field说明和v2结果已读，8条映射全等；普通rg无匹配1次，随后按实际源定位解决。final verification和上述最终读回没有新增失败／裁剪；没有任何数学程序或received helper执行、import、source、改编。

来源角色保留：BCR的selected作者／main_frontier旧review、RPC和BCO历史peer334作者／reviewer、ARE的activation作者／occupation后置校准、DE的历史peer root作者／check_excess_budget度量记号发现与作者接受，各自独立；本人的既有作者和reviewer身份没有向这些来源或BPT转移。ARE／DE当前比较context自身formal votes仍为0。

原概率、两ordered priors、完整整数root和真实第二残源、同一physical kernel、同一Gaussian observer、原`j,m,B,alpha,lambda_B,V`及全实限序都按旧来源范围保留。GS refined与coarse成本不混同，DE的selected左期望按后置说明在barP上解释。未付的实际临界选择质量／几何联合费用没有被视为付清。

BPT main／formula／request／roles／formation／candidate freeze尚未打开，未列举候选目录；没有root新证明步骤输入。BPT verdict为null，新证明贡献0，新审票0；原问题OPEN。

下一步仅冻结本准备并作只读绑定／目录集合核回，再正式交root实际接收。冻结与核回的真实时间、计数和SHA由随后工具返回及正式交接消息承担，不在本记录提前宣告。
