# 随机无限删图的整数 current 接口：候选前独立旧源准备

Ising 3.3.3。准备者 /root/new_unit_intake。此时只接到 root 的问题与旧源范围，未收到或打开任何后继候选、公式、request、计算或贡献账，未向作者提供新构造或修补。本包不是新候选审稿，不给 PASS，也不增加任何祖先审稿票。原非高斯共形标度极限问题仍 OPEN。

## 1. 实际来源与读取范围

本轮 fresh 全文读取 FE 主215 LF与完整审稿139 LF、ID 主260 LF与完整审稿146 LF，共760 LF。它们都是已冻 canonical 原串。一次把 ADC 检索返回与 ID 合并显示时外层输出截断；ID 随后按1–130、131–260两段重新完整显示并读完。没有把被截断的 locator 输出算成完整正文。

UC 主188 LF与本人的完整审稿85 LF，合273 LF，保留自刚结束的独立完整 UC 审查，不伪称本准备又新读一次全文或新给一票。UC作者是root；本人对UC没有证明贡献。其主稿与审稿原字节及 freeze 身份一并绑定。FE/ID 的真实有限源构造、UC 的新自旋核定理各按自己的范围引用。

新 primary 读取仅为 ADC arXiv:1912.07973v4 官方 HTML 的版本页标与必要段落：renderer78–86、286–341、1404–1425，共87行。相邻返回中的四维主定理、其他附录和图像均不作为本轮采用范围；没有全文论文审查或 PDF 视觉检查。精确 URL、版本、选段、工具返回及选段字符串 hash 另记；这些不是原 PDF 字节 hash。外部解析全文/工具缓存留在包外，不随本准备发布。

## 2. 旧整数法则与归一化

ADC 的有限 current 权为边上 factorial 权重的乘积，源是各顶点次数的奇偶边界；自旋 partition 与零源 current partition 相差明确的顶点数因子，spin-product 相关是有源/零源 current partition 之比。概率法则另除以有源 partition；多色法则为独立乘积。其 §3.2 的无限体积段和脚注是在原整格、有限 sources 的临界及次临界通道下说明 weak current 极限与两流无无限正路径，不是任意随机无限删图的定理。A.1 是满足明确完整组件局部性/避开 sources 条件的有限比较，不能解释成一般 current FKG。

在 FE1/FE15 的记号下，g_H(A) 是 spin-product 相关；A=空集时 g_H(A)=1。非空源则仍保留这一真实分母。FE 先固定源集、物理 marks 与有限 parity paths，利用该组路径给出的 r_A>0 控制 g_H(A)，再做原整格自由外盒极限。这个常数可以随路径长度变差。源奇偶相消与物理标记保留是两回事，不能因 parity source 为空而移除物理根。

ID §2 对有限洞 F 明确区分 compatible 和 incompatible sectors：sources 必须留在实际删图里，并能由该图内固定有限 parity paths 实现；不可实现的 sector 给未归一化混合零质量，不给它一个归一化 current 概率。它的有限洞正概率条件论证不能在不核分母的情况下改成任意随机删图下统一的非空源归一化。这里只记录已有定理的条件，不为后继候选提供新 continuity 推导。

## 3. 有限边集、完整组件与全配置不能混同

FE15 是固定有限边集上的完整非负整数向量概率公式，其余边权仍按原 current 展开；分母是原 g_H(A)，而非一个另选的 residual source normalizer。其 numerator 是一个固定有限 spin observable。FE16 以固定源路径常数控制有限边 count 的一阶矩，由此避免可数空间上的质量流失。FE §4 再将点态概率极限提升为有限 count 向量的 TV 收敛，并保留顶点的局部 parity 约束。有限多个独立颜色的产品也按原独立法则处理。

FE4/17–18 更强的对象是：与固定有限 marks 相交的完整两流组件、内部两色整数记录和 marks 分区。该 TV 通过有限边截断加上另证的 escape tail 获得。它不是所有无限格边 count 的全配置 TV，也不是单凭 local spin 收敛即可获得的任意非局部事件定理。FE 的屏幕与路径系数不自动覆盖任意随机无限缺口，且不能把恰好两色换成更多颜色。

ID4–5 首先把有限 incident-edge counts 全为零作为严格正概率事件；对完整 marks 记录增加这些边的端点后才可作 conditional TV。这里有限洞 F 的大小和 sources 在外盒极限前固定。ID §3 的 exterior factorization 是在实际有限完整组件记录及零 crossing counts 条件下，外部两流恰为真正补域的 vacuum product law；随后以可数记录求和确定 conditional kernels。它不是将某个既有自旋场按 current 记录条件化。

ID8 的完整有限时间 history 仍依赖 summable rates、固定初始有限洞、有限 proposal history 与完整 marks 记录。ID9 的随机 descendant 通过 countable finite-hole state space 和有界性完成。把这些结论迁到无限洞或无穷 observed record，需要后继稿明列自己另外支付的内容；本准备没有作这种迁移。

## 4. UC 已付内容与后继的待核类型

UC1–11 已付原临界耦合下任意保留顶点/边子图的唯一 zero-field free spin law，以及固定有限 spin cylinder 对局部 graph mask 的连续性。它是整张 mask 空间上的 fresh spin kernel，允许无限洞；UC12–15 另用原 AR/GM 的实际 pair-plus-vacuum membership 极限识别随机无限补域平方。UC 没有在正文中声明任意删图 integer current kernel 的相同结论。

因此来源准备将后继必须说明的对象保持分开：零源或固定可行有限 sources、有限边集 counts 或完整组件 records、单个固定图或随机图 law、fresh current 核或原记录条件 exterior、全空间法则或仅局部观察。对非空源还必须明确分母为零时的定义范围。仅陈列这些既有定义边界，不预判新候选成败，也不提供候选 proof seed。

UC 所构造 fresh spin 与 current-selected 原自旋 replica 的条件律不同；ID 的实际 exterior current factorization 也不意味着这个条件 spin 等同。后继若只有 fresh sampling 结论，不得将其写成原采样记录的无条件/条件法则识别。以上是两篇既有来源的明确边界，不能借用本准备的角色把它们算作新结果。

## 5. 封存与角色

本包保留六份 exact 旧正文及其 freeze/身份绑定。没有新远端 GET；FE/ID 来自此前已冻副本，UC 来自刚完成的原作者与审稿包。原件保持不变。旧 AR/GM/UC reviewer、RP intake 与 CP/HC/RM/FUI/SX/RS 等作者角色如实保留；不同后台同名作者不自动合并。没有读取 root 后续目录或候选，也未开展新的数学推导。

本轮数学程序、枚举、模拟与 received-helper 执行均为0。Python 只通过一次自写 `uv run --no-project python` 元数据操作核字节、复制旧源、保存范围并冻结；shell 只作文件定位和正文读取。外部 primary 工具缓存位于 `infinite-deletion-current-primary-read-cache/`，它明确排除在待发布包外。后续只有另行正式交接已冻结候选后，才开始完整非作者审查。
