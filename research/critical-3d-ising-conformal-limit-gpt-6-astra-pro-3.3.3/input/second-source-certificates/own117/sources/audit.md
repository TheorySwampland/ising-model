# TGT 与 SEP 来源、冻结和阅读审计

Ising 3.3.3 · 2026-10-09 UTC。本文件是root的来源与整合记录，不增加数学独审票。[第117批报告](../../../../output/continuation-source-tails-and-endpoint-query-payment-2026-10-09.md)采用TGT1–17和SEP1–9，均包括未编号推导、限序、例子及适用范围；两项完整非作者结论都是PASS、零必修。原始联合目标仍OPEN。

## 冻结原件和首次接触

TGT新证明唯一作者为root。retained在冻结前核对了root已提供的计算并做有界查重，没有贡献新证明步骤；native也曾被工具返回的他人摘要被动曝光。两者均不是TGT的新独审者。作者207+263 LF两原件于08:06:53完成远端逐字核同，08:07:01完成全文语义重读；tgt_independent_review以空历史任务随后首次接触，首个实钟08:07:40、原件取回08:07:56。完整审稿207 LF和元数据477 LF于08:16:27/08:18:40创建，08:18:55核同四件，08:19:22重读全部1154 LF，PASS、零必修。

SEP新证明作者为NI；root仅任务与来源导航，无新增证明步骤。作者125+404 LF于07:53:27终核，native于07:56:03首次取得冻结原文。完整审稿135 LF和元数据773 LF于08:08:25/28创建，08:08:38核同四件、08:08:51完成两审件全文重读，PASS、零必修。native为上游QVL作者、NI为上游QVL审者；这不构成SEP共同作者，也不增加任何祖先的独审票。

root已完整读TGT四件1154 LF（08:20:03完成）和SEP四件1437 LF（08:12:14完成），总2591 LF。八件的完整字符串、UTF-8字节、LF、SHA256及Git blob身份保存于[冻结档案](../../../source-tail-endpoint-intake/frozen-manuscripts.json)和[身份账](../../../source-tail-endpoint-intake/source-identities.json)。四个canonical正文只在标题后插入导航；逆删须精确恢复冻结原文，所有显示公式逐字相同。历史candidate说明保留，不改写为后来时态。

## 底层来源与精确读取范围

身份账共有50条按角色分列的路径绑定、35个不同path/ref。root实际取回每个不可变commit及其返回的完整tree，检查truncated=false，再核对path/type/mode/blob/size。SEP来源绑定e5d4fee…返回的b8a25d19…树（10404项）；TGT的LFR/BW正文及审稿绑定7eda925…返回的1343875…树（11253项）；B15来源卡记录绑定8779b971…返回的26343453…树（10521项）。Git commit身份从不冒作tree身份。

TGT审者新全文读LFR243 LF、其完整旧审稿153 LF、BW211 LF、其完整旧审稿100 LF，共707 LF；原冻结LFR正文241及审稿151 LF与canonical逐字逆删对应，不重复计入。TGT审者不以此新增DSS/LOM/NQ/UT等祖先审稿票。root本轮完整读BW211及其完整旧审稿100 LF；LFR旧完整作者/审者原件阅读和本轮主稿重读分别记录。retained的FWQ256 LF全文及WTC/GW明确选段是有界比较，不是root的底层全文阅读。

SEP审者底层全文1855 LF，另明确选读1537 LF；作者来源范围逐条保留在原元数据。审者独立核对原SQ对象与SB/CAP条件，不把另一套bubble选择假设替代原指定尺度。仅fetch而未语义读的对象不算全文。作者与审者的完整、选读、retained和fetch-only范围均原样保存，root不继承底层阅读总数。原孤立QVL冻结blob以其精确原件身份绑定，不伪装成有路径来源。

## 新结果与未付接口

TGT使用原无限齐次临界态中的六个整数平移整源和非负双槽方差比较，给同一分母下的立方体尾界；然后复用LFR无对数四阶矩与BW红外行和。BW已有任意固定A>1的球窗继续归于BW，本批不声称最优窗口或同半径球界。尾和矩界无条件通过所有实尺度；完整后验接口仍只在旧SQ的既定缺陷坍缩假设下引用，不证明该分支存在。

SEP在真正剩余自由图上保留非负端点贡献，借已有精确单边tilt和QVL原proper-Q普通损失预算支付源权乘端点势的实际查询累计费用。平方势仍损失lambda；证书不能趋零不等于实际费用下界。单边有限删图自旋律、原current记录条件场及独立新鲜场没有混同。有限源、有限查询前缀、自由外盒与完整可和源的实际过限范围保留，不新增无限终末孔洞状态结论。

## 未独审卡与发布边界

[NI的B15卡](../../../peer-audits/batch15-magnetic-intake-2026-10-09/b15-magnetic-response-and-actual-query-scope.md)与[来源账](../../../peer-audits/batch15-magnetic-intake-2026-10-09/source-and-freeze.json)原样安装。root只全文读这两件213 LF卡；NI底层MR/LC正文及旧完整审稿1419 LF、来源记录309 LF和ADS选段不转成root阅读。卡§3有限前缀组合明确未独审，既非TGT/SEP前提也无新票；§4上界证书的计算不转写成实际费用下界。

[第116批实际收据](../../../publication-batch116.json)仅记录已发生的提交、完整正文回读和未声明叶保留。新批以最新实际main为父，三个旧索引只插入本批段落；其余同unit与所有peer叶逐项保留。所有冻结作者/审者字符串保持原样。只运行root自写文本身份、路径和Git行政操作，无数学程序、枚举、收到的helper或shell；未读AGENTS2。发布前对象不声称未来CAS或不可变提交正文回读已发生。
