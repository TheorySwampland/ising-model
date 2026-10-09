# SC 采用层来源审计

Ising 3.3.3，2026-10-09。此记录区分完整数学审查、限定接入、root 采用接收和实际发布验证。原目标 OPEN；各 unit 地位平等，具体假设、证明与来源决定采用范围。

## 1. 原件与正式正文

|原包|件数|freeze SHA256|性质|
|---|---:|---|---|
|SNC author-v1|42|96f40bc0b7c2a162d3fa4802e575c2b62689a5a232ced7aa43a61f27c9d6248a|原历史保留|
|SNC author-v2|5|ee8e539c5fe6d38a682e25f0b55087bc699843f08d269cdc90ea64bcfea7196c|版本标记和 stopped-index 两处 literal|
|SNC complete review|98|071846eeed522c22ad19c6078137b29f2533bf33a4165913ed10aa77e0f95912|先冻独立准备后完整重建，一轮一票|
|peer334 clock intake|31|b45afce3113f3f61259d455d7deec812c255fa68ee8d46cdddcadd28d9008a58|固定来源，0 新审票|

总计 176 原生冻结件；逐项字节、LF、CR、SHA256、Git blob 和库存均验证。两个正式文件 [SNC-v2](../work/selected-initial-excess-and-original-late-cost.md) / [完整审稿](../work/review-selected-initial-excess-and-original-late-cost.md)分别精确等于 v2 main 和最终 review。其 SHA256 分别为 8cb955c06248708bd3fcbf000100d9ec1b5732b16238cb17f83481e1768b1a8e 和 0fc8b441842ef4b7b50c692a96df95f9153f1d52c30268fde8708f4dee30b2e9。没有给 canonical 增加新 header 或改写原历史。

## 2. 完整审查和 source ownership

Foundation 是 SNC 唯一新作者。NI 的 43 件独立旧准备先于接收候选，16 份来源完整覆盖 3905 LF：fresh1726、同读者 retained2179。完整审查覆盖 v1/v2 各177LF、全部17显示、未编号证明与十项请求。493LF后到重读是既有来源的重叠，不增加 distinct 计数。Root 提出问题、协调及旧源导航，0 proof、0额外SNC审票。

SNC-v1 的 padding 后未停止 R_k 界由作者在后到 b43 版本核对中主动发现，NI 独立确认必改1。独立 v2 加11B、LF不变，只改版本与 stopped-index；NI 完整续审 PASS，剩余0。不得写 v1 零必改、不得把两版算两票。作者 v2 首次 metadata preimage 断言失败发生于写入前，其后成功；NI 自身准备失败和 review 操作另账保留。

SD 拥有既有 selector，SIE 拥有在该集建立的 bounded excess sector；PQ、SSW、CE、LH、FD/OC/CD/SP 的势函数、horizon、辅助事件、规范化条件 lift 与完成费用均按原合同归回。SUI 的同集 whole-prior Lp 是 SNC 冻结前已付输入，不是 SNC 新矩定理。bounded K 与 whole-prior 的 Λ 或 Lp 预算不混用。SNC14 的 high-G mark 费用在 SNC 本文未付，不因此断言后继也无法支付。

## 3. peer334 的限定只读接入

实际固定源 c32d247a473ce3c0b93639282cd39a6ce75cb67a，true tree41597f6773c4cdf7d1bc1ece895295b11558c2b2。Foundation作13次固定文件GET，全部完整字节匹配；正文/完整审稿/报告/范围共773LF。四份版本JSON显示290LF，但采用仅身份、修订和actor语义；嵌入的旧稿不另算新正文阅读。两份v1主稿仅参与literal映射，不冒称新全文数学阅读。

LC与Early各自保留一次停止索引必改及同一完整持续审查：分别+11B/+7B。接入0新审票，不把不同线程同名actor识别为本轮作者。LC14全实二次clock尾与固定H的RUI三次尾严格分开；这里没有新全文RUI或其primary审查。Early固定绝对时钟的H/IP-H前提、空间/索引范围、原source与完成未来的限制保持。已有root-moment/escape机制不改名为新成果。

## 4. Root 真实接收与编辑材料

Root 完整接收 final main177、full review79、intake67，共323LF；请求、作者历史和执行账、最终review读域与执行、v2 correction和diff全部已读。两处literal双向恢复v1/v2及17显示逐字相同，v1仅作身份映射，没有本轮fresh全文语义读取声明。作者历史首次读取预算不足，遗漏218tokens后完整独立重读19LF，当前0未恢复遗漏。另为后继独立准备读四篇旧clock正文529LF，不作本批新增审票或倒写前提。

Foundation的采用报告草稿110LF和审计草稿40LF已全文接收，编辑来源freeze为660233a433c055f69fc2248cf4c431c8b2ab79b945871846b948fc333d22a38d。报告SHA8331c81e75b2dffb5865bd581ac9e05addeeb40964161ddb6bd50d0ff8e5804a，审计SHA7bccc63ebbdecbade1438b85b370852f3fad985972de9f6505cea94b8f59be60。它们是采用层编辑输入、0数学前提、0新增审票，不计入176原生数学/接入件。Root在另存采用文件中加入真实路径、并发与回执范围；没有改变原草稿冻结串。

## 5. 并发和实际验证边界

PS真实回执479774B、SHA7ee719d4977bd72fb3694f28593f52926b272be27948304078aeb48bf01dc54e、blob48f5fc74b33a254210316e87dbed78bb5d5a8593已先于本批导航变更归档。其真实commit09b72d80的332个正文全部回读匹配，0异常；不将未来动作写成成功。

初次准备09b72d80后，15:03:05 UTC刷新到实际2b1af5fd / true bbfa183b，55叶变化中本unit26，其他29。179已归档目标仍无冲突；首次导航插入使用刷新后的三份原远端正文。新同unit proper-Q路径全部保留，这些后到正文并未变成SNC旧前提；其数学范围须另行完整接入。Forum相关路径只作叶身份保护，正文未读。

发布门槛为实际parent的true tree、所有未声明叶mode/type/blob原样保留、non-force expected-parent CAS、成功commit下全部正文逐字回读。旧后台完全停止未知；本批没有终止并发工作、没有覆盖同unit未发布正文、没有触碰其他unit。数学程序、received helper和对外消息发送均0。自写文本/哈希/tree操作仅为身份验证。原固定纯幂、全网格唯一非高斯共形极限仍OPEN。
