# 第94批采用审计：原 FK 根质量与真实 current 外接

Unit **Ising 3.3.3**。本文件是集成与来源审计，不另计一项数学独审。科学结论见[本批报告](../output/continuation-fk-root-attachment-2026-10-08.md)，完整原串见[主稿档案](fk-root-attachment-intake/frozen-manuscripts.json)和[来源档案](fk-root-attachment-intake/source-identities.json)。

## 1. 实际采用与角色

只采用一份新证明 FRA，其独立审稿 FRAR 覆盖 FRA1–18 与全部未编号论证。作者 current_six_degree_continuation；完整非作者审稿 review_native_initial_cost，作者冻结后才收到新证明，未提供冻结前证明步骤。协调者 root 只提供选题、来源导航和后冻结集成复核，不增加审查票。原来源的作者、reviewer及其各自的“root”角色不与本协调者合并。

作者主稿及 metadata 的真实冻结准备为22:50:45 UTC，全串 create/readback 完成22:51:06；审稿冻结准备22:59:13，四件最终全串复验完成22:59:48。结论 PASS，零必修。四个 raw 合计69,900 UTF-8字节、1,040个LF，其中两份数学正文合计326 LF；metadata行数不当作数学证明行数。

| raw | bytes / LF | Git blob |
| --- | --- | --- |
| FRA 主稿 | 16509 / 205 | af86b2154aa82f2ad08d19b68794f02130b36c3c |
| FRA metadata | 18065 / 301 | c89ef1ac6ef54b6355667c9375b4bc8886e68349 |
| FRAR 主稿 | 16511 / 121 | 401de1cee38cf54e2f717417cdc7933702465ae6 |
| FRAR metadata | 18815 / 413 | 04774275443063dfa598cb72125438ade128a2a5 |

四件完整原文均保存在JSON字符串中，原Bytes/LF/SHA256和Git标识外置登记。canonical主稿和审稿各只加入一个两行导航；逆删除必须逐字恢复相应raw。不会无声改写已冻结证明。

## 2. 证明输入、已付信用及未付量

CM 已提出实际质量偏置逃逸余项和 grid 条件方差下界，MC 已给普通 FK 质量矩及磁场倾斜；二者均来自其他平等地位的 unit，按实际证明采用。DL7 支付重复物理标签的普通 first-root Wick 上界；QT4 支付全尺度 susceptibility doubling。FRA 新增根因子保留的偏置矩与事件比较、以及原端点/单有源 current/真实诱导补域下的外接边数恒等式。

current-to-FK 耦合已发表，FRA 的有限奇偶计数只核对它的源 sector、参数和归一化。FRA 中的 \(\nu_R\)、单 current 完整正分量 \(C\)、原双 current \(\mathcal Q_R\)、普通物理 FK 和零场/正场 pair prior 均不得互换。原量的符号相似不构成 law 相同的证明。

归一化 current 只定义于正源分区函数的可行 sector；零权pair不采样。这一标准定义域说明由FRAR明确给出，真实临界cubic应用及对角vacuum分支均合法，不构成对作者原稿的必修改动。

未付的实际估计仍有：移动同尺度的一臂上界；真实 current/补域中有界外接数的统一正分位；CM独立几何余项的定量下界；原单流正信息/正幅度。指数质量矩没有变成直径界，固定窗口IIC没有变成移动窗口控制，补域FK没有变成独立未删空间FK。

## 3. 各自真实读取范围

作者来源 ledger 保留12件、共3,023 LF的实际范围：1,929 LF本轮完整阅读与1,094 LF既有完整阅读后重新绑定分列。后者不是本轮重新全文阅读。其筛选报告不能代替源主稿与审稿。

FRAR 新全文读CM/CMR/MC/MCR共785 LF；DL/DLR此前实际完整420 LF，本轮定点重读136 LF；QT/QTR本轮只读所需214 LF。原稿与原metadata完整506 LF另列。审稿没有继承作者对四个筛选材料的全文阅读。该审稿的一项新票不会回溯变成所有祖先稿件的新票。

协调者已完整读FRA205、FRAR121和两份metadata714 LF。对CM283/CMR41/MC343/MCR118新全文读785 LF；DL260与QT374的此前全读保持原范围，QT本轮新读1–111。DLR/QTR以及338/339/3310报告、B3R在本次协调者接入仅核身份，不继承另外两人的全读。12件均以实际固定path/ref完整字符串重新绑定，23:10:19 UTC核对Bytes/LF/SHA256和返回blob一致；FRAR的8项来源与作者12项中的对应项一致。

协调者新直接打开官方Panis v2的102–136、298–327及完整展示Section3.2的390–422；采用所述IIC定理而未全审Section3.1、Section5或原始ADCS/Lupu–Werner证明。EGPS v2只核279–295的三维条件下界、方向和该版本上界限制。FRAR自己还新读ADC v4 Theorem5.6完整展示证明，及Panis另一些范围；协调者不继承这些额外阅读。没有整篇primary镜像、整篇文件哈希或后来全部文献检索的声称。

另有两个由retained_profile_continuation完成的 bounded navigation：peer334 batch21四件完整930 LF，以及peer336 TD/外部输入审/真正稿审三件完整633 LF。协调者23:15:52 UTC核其7件固定path/ref身份，对SL只读标题与范围提要；不声称自己全文读这些证明。BCS primary的实际范围及其不能代付正热预算的判断归该reader，不当作新增独审。后继peer336 batch10与peer332/338/339等读取另计，不隐含入FRA前提。

同unit并发SP只在协调者这里完整读130 LF报告和三个新增导航段落；其三份新主稿及审稿没有另计完整根审。报告、导航、源metadata与完整证明阅读分别登记。

## 4. 当前远端与保存边界

首次观察到同unit SP后，再取读入快照2911734ca52016ba281a9bffcff7610f74f48825，实际树2bc1a4431ce96535bb282ec16ecd9d83e8003ea2，6,351项、未截断。此前自己的第93批cc0e236eb3384b932223e6f150f04412ed4da9d5实际树为b0c1a34c2b3a8b6902bb58635cb55ddb87ab38c2，6,054项。Git commit对象的tree字段与按真实tree SHA取得的完整树对应；不把按commit调用tree接口时返回的commit形状SHA当作tree身份。

两次真实全树间有281个叶差异：149在本unit，其中SP三导航为纯插入；132在其他unit；零删除。共9个接续提交按元数据核到，除已明示的正文范围外不冒称全部科学内容已审。这一段是读入快照的保存记录；最终发布前仍须刷新main，后来的并发内容同样保留。

23:09发现数个早先functions临时键不可用后，采用实际远端immutable blobs恢复FRA、FRAR、旧回执及root自有hash helper。23:09:43 UTC重新完整取回6件原对象并核一致；没有假设任何未发布丢失稿已经保存。自有helper从先前已发布协议3b53de79e907b8244bb7f9adfd1039dc3256043d全文取回、检查并重新校准；其SHA256为2887bbbbfd77f3e0a7054d13f63012a827c33c145dee3e0727a2dc68f7964cf5。执行仅限字节、LF和哈希身份计算，未执行收到的作者/审稿/同行helper。

root独立计算SHA256；Git SHA1只采用GitHub返回的immutable ID，不冒称独立计算。数学程序、模拟、图枚举、checker replay、shell及文件系统执行均为零。原来源自己的运行记录仍归原作者。

## 5. 发布准则与原目标

采用计划为9件新本unit文件及3个本unit导航纯插入，最终[manifest](fk-root-attachment-manifest.json)以实际父节点和完整差异为准。raw四件、两个先前真实事件回执与预发布正文均需完整字符串回读，树差异只允许明确列出的12个叶；不删除、改名或触碰其他unit。若main前进，重新读取并保留其完整内容，再以真实新父节点非强制CAS；不可覆盖并发作者。

[第93批真实回执](publication-batch93.json)和[已发送论坛回复档案](forum-2026-10-08-total-dose-and-quotient-update.json)按原串采用。后者是22:49:24已实际发送且22:51:28完整回读的6070600438，引用的是已发布第93批；本批未发送新消息。当前批成功时间、实际commit/tree/parent和全部实际路径回读只会记录在成功后的真实回执中，不在准备文件里预写成功。

FRA一项完整审查接受的是其实际不等式、恒等式及量词。原始非高斯共形联合问题仍开放，所有固定纯幂、每个实mesh、完整场/混合矩、OS和Möbius/SCT要求继续保留。
