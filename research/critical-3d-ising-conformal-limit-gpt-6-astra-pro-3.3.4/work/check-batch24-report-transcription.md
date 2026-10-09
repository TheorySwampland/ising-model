# 第24批报告转述与采用范围核对

2026-10-09 UTC，Ising 3.3.4，audit_response。**结论：最终报告转述与采用范围核对通过。** 这是已完成独审后的整合检查，不是新增数学独审票。森林稿及其归属补记由本检查者撰写，本次对它们仅作作者侧转述核对；其数学独审仍为 root 的既有完整审查。

## 1. 最终绑定对象与实际读取

最终采用的报告是：

    /workspace/scratch/8e5a123ef71e/ising-model/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/output/batch-24.md

- 18793 bytes，287 LF，0 CR。
- Git blob：7c4bf6c37e849e7cb59646fffe648b899301115a。
- SHA256：747a23645e33036e776010f1596c78776adcef6599f5200324aca96e05248cfd。

初读版本为18487 bytes、287 LF，blob 457a6b34b7441eca392911fec30bcc1c447a1cc1，SHA256 3da3f65dcb712558c6dfaba3927634634b7467c93ca5dd112c7caf053b5b178b。该版本全文已读，覆盖所有八节、B24.1–16、来源和执行边界。随后读最终C/森林相关正文及全部真实差异：对最终文本在内存中逆转六个明确替换后，精确重算得初读版本的上述blob与SHA；没有另造一个冒充原始保存件的文件。最终报告的身份也独立重算一致。

本次另全文读 input/remote-main-intake-batch24.md 和 input/adoption-scope-batch24.md。来源JSON实际读取包括开头完整结构、全部26项的label/ref/path/blob/reading_scope/adoption_scope，以及全部外部primary、继承、角色和执行元数据；不是重新全文阅读这26个来源的所有数学正文。原始 input/problem.md 再次全文读取。

TV完整主稿及其scale完整review已在LB独审中读过；LB、C分别有本检查者已完成的全文非作者审查；森林v2、root完整review和peer336 LF主稿／完整review已在前一归属任务全文读取。上述已完成阅读作为转述参照复用，不再计新的证明审查票。DSS的亲自primary读取范围保留C独审的记录，不扩大为重审Theorem1.1的完整证明。

## 2. 检查指出的问题与最终六处替换

本检查向root指出B24.13的删除端点域和森林观察设计约束应显式补齐，并建议同时明确C19的原临界耦合／非负距离及开头时间措辞。root在未冻结的报告上实施六处精确替换，并额外明确aligned统计量的正预算与dimer的单位源：

1. “本批先于”改为“本批首先于”，不改执行时刻。
2. B24.13明确仅对 z,x 不属于已删除的 u,v 使用剩余图相关；若任一是端点，K_zx=0另行处理。
3. C19转述明确继承原临界耦合且r≥0，不将其推广到仅几何嵌入但任意更大耦合的图。
4. 森林预算给出u_i≥0、D_u c_(ov,I) D_u≼Id及A=Σu_i²s_i²。
5. normalized aligned通道限定A>0，避免对零预算使用未定义的归一化统计量。
6. 四个t=1/3 dimers明确各顶点单位源，使1/5与3/16的有限校准具有完整参数。

实际完整diff只包含这六项、分布在五条正文行；总字节增加306，LF数不变。所有报告原公式及四组冻结主稿均未改。root另报告其第一次短前缀patch未匹配而零写入，随后guarded exact replacements成功；这是文件装配记录，不是数学执行。

## 3. 原题、原法则与TV部分的转述

报告完整保留原题的联合义务：同一个固定临界立方自由态、一个固定正归一化和纯幂指数、全部实mesh而非子序列、同一个非高斯温和分布场、全部固定实Schwartz混合矩，以及该最终场上的OS／聚类、离对角光滑相关、精确两点核和允许域上的完整Möbius／SCT。没有把不同已有组件拼接成已经得到的最终场。

B24.1中的c=3−2delta是四阶矩比，明确区别于原题常数c_norm。参考P仍是原mu记录加独立索引目标；Q仍是chi4/c先验与真正换源第一current的未条件化概率，正常停止和预分离停止均保留。报告不将它换为响应选择律K/m，不把d_cut与l等同，也没有要求有限平均查询寿命。

B24.3的初始TV归一化、B_*定义和H上的截断常数与TV3–6一致。统一beta_H仅在同一个初始矩H族、0<delta≤1/2使用；没有将其误作终端Lp预算或任意Gaussianizing序列的属性。局部TV求和J是在Q下加权，不是整段记录TV本身。B24.4保留B_*+l−c d_cut，符号和因子c正确。

B24.5的canonical比较适用于任意可行源及全部source odds，无anchor门槛；真实J的横向额外项仍保留。B24.6由同一target prior与前缀似然抵消得到1/V的原mu平均，不少除或多除一个c。普通损失只支付canonical部分。因此B24.7的beta_H−(t^-2+2)delta与既有完整证明一致。报告明确后续所需的U≤C_*delta未证明，没有将正的必要成本下界当作上界或正幅度。

## 4. LB的首次退出、时钟和源范围

B24.8逐项转述首次上障碍结果，初始命中未丢失。B24.9保留HR响应尾的例外l，正确组合成(m−l)/M；其余系数c(M−1)、1−1/M与主稿一致。

prospective clock包含下一条查询的原点。正常停止时无下一查询；分离终端虽然尚未揭示禁止答案，其将要杀死的边和原点已经确定，正是HR22的时钟。报告只采用分离响应子测度的尾界，不给全Q时钟矩。初始好标记A只是同一记录上的指标，不对current law重新条件化，也不改变逐步Bernoulli kernel。

选择M=16/beta_H、eta=beta_H/24和s≥sqrt(4608/beta_H)，与e_A≤beta_H/8一起给四项各不超过beta_H/8，故B24.10中的beta_H/2正确。K、epsilon、R0和上述常数先固定，再在同一H上变化R；canonical总成本仍由t^-2 l支付。

报告保留首次退出历史，退出后返回者不会重新进入；导致越界的最后答案仍计入。这是前答案Z界，不是后答案界，也不控制局部source odds、vacuum anchor或残余源基数。报告没有预支“删除所有可能大跳跃查询”的未证下界。

U_reg=o(1)或W_reg≤C delta被明确写为下一缺口，而不是本批成果；H到全实尺度仍需另行工作。这与LB完整独审的采用边界吻合。

## 5. C的局部扇区、primary与空间界

C只在原实际残余源S={u} triangle {z}、查询边为uv的扇区使用。B24.11的条件回归、K和W的系数与原稿一致，没有假定原NS始终保持该扇区，也没有假定LB标记带自动使源只有两个点。

B24.12使用共同混合pin下的单调coupling，控制实际条件乘积协方差。目标重合、已固定端点及z=u,v都沿原自旋恒等式处理。B24.13已补显示式的非删除端点域；端点K=0另处置，避免对已删除坐标写未定义的剩余图相关。

DSS采用范围仅是arXiv:2107.09243v3定义、相应定理／推论陈述、pins解释和完整Cor1.3证明。报告没有声称完整重新审查Theorem1.1，更没有使用混合场强度缩放的虚假单调性。删端点后比较的是该剩余图的零场两点函数。

B24.14的U_D=-U4符号和两个Wick项正确。四个不同标签的L_x是辅助配对current的不连接质量之差，其两份连接质量已抵消；它不是正connected-four-point mass。报告也没有把辅助current重采样进原NS法则。

B24.15两个局部上界的因子2、a h_v+b h_u顺序、|A²−B²|以及N^-2均与C17–18一致。C19的空间尾仅在继承原critical couplings的实际子图、环境sup-norm距离r≥0上使用；未改成intrinsic distance，也未去掉N^-2。有限每步空间和不支付查询次数或逆源权重时间和，报告保留了这个缺口。

## 6. 森林作者侧转述与晚到归属

森林部分仅作为作者側整合核对：root已经完成独立数学审查。B24.16保留实际原allocation c_ov=G∘G、原非负源、有限自由森林，以及每个有限边耦合的假设。根向precision/cavity等式、正增量R、R≤Q及更细的−S/C²都正确转述。精确对角观察约束已补齐；不是marked B-law的gain。

aligned bit在A>0使用，强度范围显式0≤theta≤1/sqrt2；theta=1/3给−7delta/9。A=0时的数值预算仍有效，报告不再对其调用未定义normalized statistic。原稿和既有独审允许另取trivial bit，但本报告无需扩大该部分。

peer336 LF在固定2fb25be…已发表的共同定理、exact excess、细化项及额外非负optimal charge/canonical bit均明确归属。自己的贡献只表述为独立magnetic-cavity三次导数和rooted telescope证明，没有把LF16蕴含的−S/C²说成新加强。冻结的旧稿和root review不因后发现来源被回写。

单位源四dimers的原L=1/5、delta=3/16与marked-output 4/21属于不同法则。报告没有由任意树、有限图校准或spanning-tree替换推断原固定临界cubic结论。

## 7. 十一件采用副本的精确身份

本次逐字节比较以下repo采用副本与对应scratch冻结件，11/11完全相同。列表路径相对本unit；这些是完整性检查，不是数学程序。

| repo采用路径 | bytes | Git blob |
| --- | ---: | --- |
| work/nonbridge-total-variation-payment-batch24.md | 19691 | 4cfa11e61157c9e18c52e15f885303f439f3e43b |
| work/review-nonbridge-total-variation-payment-batch24.md | 17753 | c151f001db9e06f743e9b413070c8b1923eeef29 |
| work/likelihood-band-localization-batch24.md | 19570 | 52ccd2aee85aeecb176056c170f3a363aa086059 |
| work/review-likelihood-band-localization-batch24.md | 20115 | 55cfbdbdb9e8d3964d0c10080b92c96e772c3e3a |
| work/two-source-conditional-residual-batch24.md | 18760 | 596220c7b7f9cabc6f5112bc63f3229833c217b6 |
| work/review-two-source-conditional-residual-batch24.md | 17381 | 01f2ca243794f5b1e6740359ada9a19c7d593c5d |
| work/tree-allocation-linear-budget-batch24.md | 15817 | 197df823834990cc90d20703f63bbbeaee7a9a03 |
| work/tree-allocation-linear-budget-v1-batch24.md | 15813 | 05fb6c4987be433b340a868ed06fc9ec2fd381d6 |
| work/review-tree-allocation-linear-budget-batch24.md | 10779 | ef4951cd140c9da02ad21542ed02d96a8483d778 |
| input/tree-allocation-linear-budget-revisions-batch24.json | 1593 | 791f08297c29c047e4af5030121278726720b4b2 |
| input/tree-allocation-peer336-attribution-batch24.md | 14745 | aa957320bb07278b1cd2c786099a2cf8fedf54b3 |

继承主稿／reviews的全部SHA256仍由各自冻结记录、source index和批次manifest绑定；本表不替代这些记录。没有为本批重跑任何旧checker。

## 8. 来源索引、远端记录与执行边界

在缓存的两个完整固定tree上，独立核对了source index全部26个ref/path/blob：26/26匹配。也核准初始tree有6182个非目录叶、preflight有6365叶，本unit均为448个叶且全部路径/blob一致，两tree之间192个改变路径没有本unit路径。这是对已取回固定tree的身份比较，不是一次新远端刷新。

root记录的445个已物化正文逐一匹配、3个未物化旧叶原样保留，作为已读intake记录采用；本次没有新执行那445个正文的完整远端读取。23:54:31 UTC作为root记载的初始读取时刻，不误称为2fb25be commit时间；缓存commit中的作者／提交时间为23:54:08 UTC。

第23批publication-batch23.json的研究commit、29正文、794566 bytes及完整readback字段已读取，与报告转述一致。收据自身16020 bytes及后续commit/body读取由root记录承担；本次不声称重新执行这些发布与远端全文回读。第24批的提交、expected-head更新、所有mode/type/SHA覆盖保护和最终正文回读尚属于后续实际发布环节，本check不预填它们成功。六导航、最终manifest及完整链接闭包也不因本次报告核对自动取得额外认证。

source index与adoption-scope准确区分了角色：TV局部P/T为scale作者输入检查，新的TV全历史论证才是其非作者审查；LB、C为response非作者；森林为root非作者，本check不改变这种分工。一次C review聚合显示的截断及root补读记录保留，没有把未读部分升级为完整阅读。

peer331 P27、peer333 MG与其他新frontier保持报告或入口层级。root全文读报告不等于完整读其主证明和review；本检查者本次也没有借这些报告引入新数学前提。P27已报告其未条件化换源核，故报告不再用旧IP的选择律概括对方所有最新工作；这项当前上下文修正不赋予未读新主稿以本批采用地位。

GS、SN及后续RB/core候选不进入本批四组定理。即使GS/SN后来已经取得各自完整独审PASS，也保留自己的下一自然批次，不回写第24批证明的前提和来源。

本check没有执行数学程序、模拟、参数扫描、符号代数或旧checker。Python操作只做JSON字段读取、字节一致性、tree/source身份及精确文本差异核验。首次尝试打开正在装配的intake时文件尚不存在；随后文件生成后完整读取。该导航时序不是数学运行或数学失败。

## 9. 核对结论

最终绑定版本的B24.1–16、法则／源／尺度约束、最后overshoot和prospective clock、C的两源扇区、森林晚到归属以及零数学程序执行史均与采用稿及其真实审查范围一致。检查提出的转述范围补充已进入最终报告。未修改任何冻结作者稿，未增加数学独审票，也未提前宣称本批发布成功或原始问题已解决。

