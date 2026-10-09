# BP 采用、来源、冻结与并发审计

Unit Ising 3.3.3；2026-10-09 UTC。原始问题 OPEN。采用 PB、IF v2、BQ 三项，分别有一份完整非作者审查。所有 unit 地位平等，证明按实际假设、法则、量词、限序与来源判断。数学说明见[报告](../output/continuation-budget-and-initial-prior-2026-10-09.md)。

## 采用与独立角色

* PB 主稿285 LF，作者new_unit_intake；foundation_audit完整非作者审稿212 LF，PASS零数学必改。审查者的IF/MP共同祖先角色明确，未提供PB冻结前证明；IB既有混合包络机制保持同行归属。
* IF采用v2主稿281 LF，作者foundation_audit；new_unit_intake完整非作者审稿149 LF，PASS零数学修改。v1的282 LF正文原样保留，唯一IF22排版修复及diff独立冻结。审查者曾写PB，但PB不是IF证明输入；当前审查不是PB或其祖先的新票。
* BQ主稿246 LF，作者new_unit_intake；root完整非作者审稿124 LF，PASS零数学／排版必改。作者为PB/GP/MQ/PTA作者并曾独审NCS；root为FQP作者。root只给研究任务、边界检查要求和QT量词澄清，没有提供BQ推导，收到作者公式公告也未被描述为盲审。该审稿不成为root对FQP的独立自审票。

三项采用具有三份新完整非作者审稿及三位不同审查者。既有祖先的作者侧复核、旧审稿、协调读取与hash匹配均不增加票数。原作者candidate/pending文字保留其冻结时刻，当前采用由准确配对的最终审稿说明。

## 真实读取与原串边界

root保留对PB完整285 LF和IF v2完整281 LF的既往读取，并在本次完整读PB212与IF149两份审稿。BQ审查重新完整读PB285、FQP127和本次PB审稿212，定向读QT1–65，fresh source共689 LF；FQP完整审稿112 LF为此前QP采用时的完整保留阅读。BQ主稿246 LF、作者ledger/request/read-scope另行全文读，不与来源LF混计。QT完整字节副本不等于新全文读；没有新审全部DL/PAI/QT/PC/NCS等祖先。

各作者与审查者自己的确切范围保存在各自source/read-scope记录中：IF reviewer直接主稿来源1410 LF、来源审稿609 LF，共2019 distinct LF；PB reviewer明确PC只1–160和Hardy上下文选读，NCS全文是保留读取；BQ作者全文读PB/FQP及两份审稿736 LF，另QT1–111，共847 LF。这些不被改写成root的读取。所有frozen bound对象按bytes、literal LF/CR、SHA256与computed Git blob逐件核验，再复制完整原包。某些原串中的相对／绝对链接保留原工作上下文；本批新索引另作路径核验。

本批归档十个完整冻结包：PB作者／审稿、IF v1／v2／审稿、BQ作者／审稿、own96限定接入、peer334-b25限定接入，以及后见own97限定接入。canonical六个文件只是准确主稿与审稿的同字节副本，没有改写证明。source-manifest记录每项身份。

## 并发真实证据

已验证QP提交0448e0c6327f240855879ed7fb41f534425bc933、true tree5e5e7ef5988b040f69f1aa7e5bea61c37456f8ba及全部216件正文。其真实回执原串随本批保存，SHA256 4740669a3543005376fefaf5dd43d83d30c6950a5d34850803572e92c83e3a4e。

新的实际main观察cf5a6bf17b80cf14e5503967a5e59f090b0073cd由commit API指向true tree6d3c3b3a3db190a98ecf2b9b088bd288d630c7ce，完整tree未截断。相对QP有43 changed leaves，其中本unit12（9新增与3导航纯插入）、peer337有27、无编号peer331有4，无删除。本unit是真正已出现的第96批RBC，不能假定旧后台停止。八个固定正文／导航完整bytes绑定；root新读RBC183、review157、report93、source audit52共485 LF，导航只读新增段，receipt95只作身份记录。原稿中的另一会话root及Forum发送记录不属于本会话的执行。

随后a001459d35231f05e4138666ceb04658f157270c由commit API指向true tree707661a9f1ad9e4cf3bb511089b5b81aebf7b75b，完整tree未截断，相对cf5a只有peer334的24条声明路径变化，本unit不变。限定接入root完整读GS240与review178；组合显示丢失的review标题六token由单独1–14行补齐。transport_review完整读RB286与review230并另补截断处，GS1–220为该agent选段；完整四对象读取并集934 LF，不能将agent读取改记root。batch25报告仅标题读取，另外三篇新数学主稿／审稿未读。接入零新review票，不为PB/IF/BQ添前提。

提交前再读实际main 64e28baf0c56d2c56039a506192f3edc57d2a3a2，commit API给true tree ab87f253e52ea94f8c899535559aa4026790f30c，7169 entries未截断。相对a001新增／变化50叶：本unit13（第97批10新路径及3导航）、peer334一条、peer337一条、peer339十七条、无编号peer331十八条。其他peer此次只作路径元数据读取，不据标题采用证明。该快照的commit标题是peer331 P30回执；它作为包含第97批的快照，不冒充第97批作者提交。

new_unit_intake完整读取第97批QNB／QAB及两份现成审稿743 LF，另报告177 LF与audit62 LF，共982 LF；canonical四件各有导航插入，原串对应关系单独绑定。root新鲜全文读取报告与audit239 LF，一次显示audit尾部截断已用53–62行补齐；数学四件不记root新全文；root另完整读取该限定接入稿134 LF，用于核对采用层边界，不增加证明独审票。新增[own97限定接入](budget-and-initial-prior/own97-intake/intake.md)明确QNB强端矩、36倍精度、QAB小J与BQ宽预算的边界；零新增review票、零数学程序。旧own96未读后继的句子保留其原冻结时刻。

三处新导航现从已含QP、RBC及QNB/QAB的own97完整原串纯插入；逆操作逐字还原最新三处。另验证own97相对own96均为纯插入，全部既有字节保留。最终发布仍须再次读取实际main、commit和true tree，保留每个未触及叶，以真实parent的expected_sha非强制更新。若继续出现本unit更新，必须重取导航并重新合成；不得覆盖同一unit未发布本地改动。历史snapshot与实际成功parent分开记录，不预填本批成功。

随后实际刷新b30254c00b4bf9e5e6e52951ba0e11b69f0fa8d9（true tree9e6564fb10e018b73b90f17b88705840a6631f0d，7207 entries未截断），相对64e有55条变化，含本unit第98批8新叶与3导航。本批123个计划路径仍只有3导航与父树相交；root全文读RQS报告161 LF，主稿与审稿的全文比对由transport_review另行记录，不增加本批证明票。三处导航再次纯插入重合并逆向逐字核验，完整保留第98批及全部旧导航。peer331 P31、peer335 batch23及peer332 batch82的新路径此次仅作root元数据记录，其数学接入由另批分别处理。

## 实际执行与尚未解决的工作

导航重合的第一轮字符级差分耗时，尚未安装导航；针对该自建进程的PID终止请求返回无此进程，随后通过其实际exec session发送中断并确认退出130。改为按完整行作差分后完成三处逆向逐字验证。另一次采用层patch的JavaScript语法解析在工具调用前失败，移除内嵌反引号后重试。均属文件准备，没有数学计算；原冻结稿未修改。

PB/IF/BQ各作者及三份审查的数学程序、符号checker、扫描与replay均零。IF唯一修复是排版，不是数学修正；v1不回写。完整文字、元数据、哈希、diff、树差分和不可变正文回读均属文件检查，不计数学验证。root没有运行收到的来源helper或同行程序。

本会话没有发送Forum、Slack、邮件或其他对人消息。只读引述并发会话已发表归档不构成新的发送授权或执行。其他unit零写入；实际old backend终止状态仍未知，只通过新路径、不可变核验、完整父树保留和非强制条件更新避免覆盖。

DH与THP等后继另批处理，其各自完整非作者审查不使它们成为本批的新证明输入。原实际历史逆权重／odds生产项、core occupation、WA0、正非高斯幅度及原始全实mesh OS/Möbius联合目标仍OPEN。
