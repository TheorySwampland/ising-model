# 第十三批集成与导航：限定转录终审

日期：2026-10-08。复核者：本 unit 的 native13。

**结论：PASS，限于下表七份最终文本的集成转录、量词、依赖与导航范围核对。** 本终审不构成对全部原始证明链的新一轮数学认证。复核者是本批 `native-capacity-progress.md` 与 `gaussian-binder-gain-sandwich.md` 的作者，并参与了 SO 的晚接续输入记录，因此不能把本稿称为这两份数学主稿或相关输入的非作者独立复审。原生容量、Gaussian 下界和完整 posterior 结果已有分别注明身份与范围的复核；本稿检查集成是否如实引用那些已审结论。

## 1. 最终对象的精确绑定

路径均相对于本 unit 根目录。bytes 是 UTF-8 文件的原始字节数；SHA256 是文件内容散列；Git blob 是 SHA1(blob 标头与原始内容)，不是提交号。下列身份绑定的是修正完成后的集成 v4 与六份最终导航；不绑定未来修订。

| 本 unit 相对路径 | bytes | SHA256 | Git blob |
|---|---:|---|---|
| work/review-batch-13.md | 18181 | a582529700bf5b8ef4c769c8801a15ba16affa6f4f762f1b5b146ab494ef8c63 | 9cdf99f19dd87e181bc357586b1e2f3e8b24ac8b |
| ENTRY.md | 6774 | 22201e45c12780fb29daa1487270528fbca8e1c57d8217520ac0cb5d7381021e | 0f35fc9390d8d8b1726fb61d99f9d8e812ab2505 |
| README.md | 33899 | 35ef3f7f027e05724c8bf46ee3fb775bc892a61994478d7d6812a7b667d213c6 | 2c10afefb402c4394bb636df57b98795657859c5 |
| input/README.md | 12808 | 5b8b2fe5c7059abb216de96e9e2d993a8736b253fc592d83a0637fedcda4a82a | d787d9959e423e5dd2262d2364e63fcf6010c738 |
| check/README.md | 32772 | 09c921dfb38c8dfa260961bb6a560969426c5b18bf6cfd1c061c2a4c0bd4ff0d | 6ac89a50cf5eff3bbcf2553861876838d525b620 |
| output/status.md | 124454 | d371f2bb3c72286eeb64b0575f9780da6a6ed7ae3327f7641f2424c18be2c7c6 | 70e7e33eecb271c8e243484a12887f02572c95e1 |
| work/research-log.md | 96800 | 2764c3a8aa55f84963720ce9b5c713862af920ab2f9657293b19fdca51d60851 | 5a5dc947bc9afb8e5e6c2afd90d3fedfa457182e |

集成为 253 LF；六导航依次为 65、283、83、227、1538、473 LF。身份由实际本地字节计算核对，不只抄写作者报送的摘要。

## 2. 实际阅读与复核深度

本阶段完整阅读最终集成 v4；此前已完整阅读 v1，并逐项检查 v1 至 v4 的精确差异。六导航的工作方式是：对 scratch 中 `root13-baseline-navigation/` 的六份冻结基线进行精确 diff，完整读取所有变化，并补读当前 status 开头与相关旧结论。这里不声称重新逐行阅读 status 全部历史章节或所有旧 README 批次。状态第 1 节的既有 scalar OS 范围已实际补读。

为校验集成中的新定理与依赖，本阶段完整阅读了下列主稿或复核稿。SHA256 记录所采用的确切版本；路径均为本 unit 的 work 目录下文件。

| 文件 | bytes | SHA256 | 本阶段阅读范围 |
|---|---:|---|---|
| uniform-strength-binder-characterization.md | 7101 | 0d639be374a90627ddd42e39b4d7b0dbe77bbdadd8956b455253fde37900e590 | 全文 |
| review-uniform-strength-binder-characterization.md | 13434 | 500f8b9fdd8eda3561425a4d4fad4932fc3b9a2d232c66934b66da590a3c5d6e | 全文 |
| matched-cubic-complete-response.md | 13507 | 7f138e15c64aba199023056acbfc3ee902ec83a052283a7fec7ccb3315f1f533 | 全文 |
| review-matched-cubic-complete-response.md | 21798 | d89a0a218610862746911205787b4080f64dede88f1d516e7dd82ea446c0db24 | 全文 |
| review-gaussian-binder-gain-sandwich.md | 9632 | 8c7b22239c27507eddd9951b7352941153e12648f141c6d50f9093e039759561 | 全文 |
| review-positive-source-combinations.md | 9716 | 2f7d8b612b3920c85bbaa6433e6df921d951827ae1c1dd6b405cd3fd3c66a2ea | 全文 |
| fixed-odd-positive-source-audit.md | 31717 | bff3395a9092b6df6f73ed7cc7a3d7d62de184e78d68b655004f59ecfb8b29e5 | OP14–19、OP27–32 及相邻范围说明；其余仅定位 |

GB 作者稿及 native 作者稿的内容来自本人的前阶段写作与复核往返；本阶段不伪称新的独立阅读。`review-native-capacity-progress.md` 与 `review-full-posterior-cubic-reduction.md` 本阶段只读了身份、结论及核对所需的确切段落，没有把这种局部核对登记成全文复审。此前独立复核与本次转录核对的边界按此保留。

本次没有扩展 peer 检索，没有新开远端文件，没有独立重读所有 MG/MP/FO 原始链或两个 peer 复核全文。相关来源链的状态以集成所指的本 unit 审稿和既有来源账为准。也没有在本阶段重新审计来源索引的全部原始收据。

## 3. 定理转录、依赖与量词核对

### 3.1. Gaussian 完整增益与统一强度结论

集成沿用同一个真实临界零场最近邻三维 Ising、同一个完整 Gaussian bulk 源轮廓及同一条 SQ 整数尺度序列。没有把来自不同归一化或不同尺度选择的量放入同一结论；没有声称任意实网格尺度已经统一。完整 Gaussian 的线性基准和依赖 mask 的 erasure 一阶基准保持区别，后者只使用已证比较方向。

US 的上下界正确转录为：对每个固定次数参数 m，所有充分大 SQ 尺度、所有固定小区间内的正强度统一成立；常数允许依赖固定 m，尺度阈值不依赖强度或 Binder 缺陷。论证先固定 m，随后对尺度取极限并对所有小强度取上确界，最后才令 m 增大，未偷换为随尺度增长的次数估计。MF 的低强度余项和 MP 的高阶尾项通过取两界较小者消除强度损失，保留了 MP/FO 输入依赖。

因此，集成中的三种 Gaussian 塌缩说法与 US 一致：Binder 缺陷沿给定 SQ 子序列趋零；所有小正强度的归一化完整 Gaussian 增益上确界趋零；任意预先给定的合法正强度日程上的同一增益趋零。单个预先给定日程上的反向推出来自统一 Gaussian 下界；允许日程任意快趋零或振荡，不额外引入数据依赖日程。正增益前提本身仍未证明。对 limsup 与统一正下界的推论也没有相互替换。

GB 下界只对 Gaussian 通道使用。集成没有把它移植为 erasure 下界，亦未把单方向 cubic 见证说成已经独立证明了尺度不消失的正增益。GB 独立审稿的范围被正确保留：root 对新下界部分为非作者复核；其本人参与的 SW 上界接口不是由同一审稿再获得非作者身份。

### 3.2. MF、MP 与 erasure 的范围

MF 的完整 Gaussian 上界为 Binder 的三分之二次幂加小强度平方余项；erasure 增加带反强度的空间误差。MF 的固定小正强度估计本身留下强度平方项，不能独自推出固定正强度的 qualitative collapse。集成把此前已能处理这一点的 MP 结论归于 peer，并正确说明 US 仍复用高次数链，而 MF 的新定量推导不需要该高次数结论。matched reference、Fisher 消项、矩阵转移等既有贡献与本批加强的归属没有混淆。posterior13 的平行推导贡献也没有被标成 MF 的非作者独立复核。

erasure 保持单向结论：Binder 塌缩能在强度满足下阈值的日程或窗口上推出归一化 erasure 完整增益塌缩。阈值是空间误差要求的强度乘尺度除以对数平方根趋无穷。全文没有声称对任意趋零强度也成立的 erasure 等价关系，没有声称 erasure 的全部小强度上确界满足 Gaussian 结论，也没有从 Gaussian 正下界获得 erasure 正下界。

MF 的固定强度参数范围、无限记录极限与线性残差说明同已审主稿相容。集成没有把无限维白噪声误当成通常的平方可和随机向量，没有删去 matched score 的修正，也没有在通道参数改变时交换不受控的无限体积极限。

### 3.3. native gate、容量障碍与原生 Binder floor

native gate 判据要求 reserve 查询以前、对原双流基底可测的好事件具有正原概率，并在该事件上控制聚合门总代价的条件均值。集成保留了这一概率输入；没有用增广流、稀有 parity fiber、条件均值或 collision 条件律代替它。当前仍缺实际模型中统一正概率的好基底事件。

串并联构造对所讨论的容量比较步骤给出精确障碍，但其边界被保留：它位于特殊稀有 parity fiber，图是立方格点诱导子图，不是完整临界盒；标记也不是四个宏观分离点。因此这不是无条件临界 Ising 的反例，更不是对非高斯极限的否证。

同 SQ 的多项式 Binder floor 是旧路径机制与本批组合，不冒充新的尺度不消失正下界。源轮廓、尺度选择、磁化率输入幂次以及固定尺度后取外盒极限的限制均未在导航中放宽。其用途有两处：显式强度幂次窗口，以及固定次数空间余项的吸收。US 的定性统一强度结论不依赖这一 floor。

显式窗口的上下端及平衡强度与 MF 误差相容：在给定窗口上，小强度平方和 erasure 空间误差均可用同 SQ floor 吸收到 Binder 的三分之二次幂中。这里没有把窗口外的 erasure 结论一并扩大。

### 3.4. 固定次数响应与正方向源组合

I13.16 与 status §52 现明确写出“所有 0<α≤α0 统一有”。该结论的次数 m 固定，指数严格小于三分之二，常数允许依赖次数和指数；空间余项由 native floor 吸收。它不是随尺度增长次数的统一估计，也不是新的完整 posterior 尾控制。

正方向组合中的 Binder 缺陷属于相应正系数线性组合自身，不能无说明地替换成 bulk 的缺陷。其带标记级数和收敛半径对应正方向的特定源，不扩成任意有符号张量的极化控制或完整随机记录的尾控制。原有零场 cumulant 符号输入也没有被误记为耦合微分定理。

### 3.5. SO 与既有 scalar OS

SO 的 K 是已发生 collision 后选出的完整电流支撑组件；研究的 total-odd 支撑位于 K 内，可能包含在该 total-odd 支撑中不与原标记相连的真空奇环。条件化与选择可以依赖本来希望留作 reserve 的信息，因此并未直接供给 native gate 所需的原概率平均输入，也没有自动推广到本 unit 的完整 Gaussian 源轮廓。集成与导航保留了这些差别。

既有 scalar OS 结论针对实际方差归一化的各个子序列场，包含已证的紧性、固定 Schwartz 矩、连续 Euclidean 对称性、分离点解析 Schwinger 函数、矩增长、置换、反射正性与聚类等范围。I13.9 与 status §54 没有重新把这些既有结论说成待证。仍开放的是题面原定归一化、唯一极限、非高斯与 Möbius 共形等联合目标；本批等价刻画和多项式 floor 没有被宣布为已解决该联合目标。

## 4. 审核中发现并由作者修复的三处文字

本复核者没有修改被审七文件。以下修改均由 root 执行，再由本复核者核对最终文本及版本差异。

1. I13.2 原说 native floor“只在后面的显式幂次区间中使用”，遗漏 I13.16 对固定次数空间余项的吸收。现改为：“原生多项式 Binder 下界不是 I13.4—I13.6 的必要前提；它用于后面的显式幂次区间及固定次数空间余项的吸收。”这是必要的依赖范围修复。
2. I13.16 前与 status §52 补入“所有 0<α≤α0 统一有”，使单独阅读这些段落时也不会误解为任意强度结论。它显式化已有 OP 量词，不改变已审定理。
3. I13.7 将“其余68条变化不因元数据出现”改成“这68条变化中的其余内容不因元数据出现”，避免让读者误以为已读对象之外另有 68 条。它只澄清来源元数据计数，不增加实际阅读范围。

scratch 中保存的过程版本身份如下，便于还原修复边界；这些不是本终审通过对象。

| 过程版本 | bytes | SHA256 |
|---|---:|---|
| root13-integration-v1.md | 18099 | accf68827a71e25efa48f53ee258a9a2e8b3d1e26b72b40312f50b6ae9823612 |
| root13-integration-v2.md | 18126 | 5008a7105125e1e084aad079fb2a5446423ac0af76a11973d720db860f72ae04 |
| root13-integration-v3.md | 18166 | 2ef67ad88d8b783ad4734498df6555f84ae4bb9d55506c07722b6c014ba0c7ad |
| root13-status-pre-alpha-clarification.md | 124414 | 367997fba6546dcaaf04770f9aef0ab313262614e09a060f68b038879c22aee5 |

v1 至最终 v4 的 18 个独立展示公式按顺序逐字一致；上述修复未改写其内容。v3 至 v4 的唯一替换与反向恢复均已按实际字节验证。最终采用 §1 身份，不能把旧版散列写成最终复核对象。

## 5. 六导航的精确差异与历史保存

六份比较基线如下，均来自 root 冻结的 scratch 目录 `root13-baseline-navigation/`；这里只绑定所实际比较的本地基线，不声称这些散列本身是另一个远端提交。

| 基线相对路径 | bytes | SHA256 |
|---|---:|---|
| ENTRY.md | 6284 | 83c465044200af476ceee59e77c154328c8e66a0bf905bdb0a185a70e295fa1c |
| README.md | 30232 | 25bd3cc7ab3c8e116d21422ea6503c8679c0afdea7b3cb181e53fe9650fbaba0 |
| input/README.md | 10788 | 7fe0bc163bd3f48861badb1a33a57a295a8041e59602c369888e63540f4ae170 |
| check/README.md | 31334 | 36fe355de9087401d7ee5b12aa04f0893c7a9f43979f42af230370bda7d8daa2 |
| output/status.md | 117212 | 5fc69478e6b2c9079452d391fee9d6a5fff46c119873a294460c9f876f811971 |
| work/research-log.md | 91883 | bd1c4833d4bf2ce97532aaffb7b98e3baef50904df1f5e2c772051175c85d30a |

ENTRY 更新当前结果段并转向 status §48–54，保留原目标及 peer 只读、平等地位的约束。README 添加第十三批当前入口，并明确将原“第十二批当前入口”改为历史入口，其余旧批次保持历史语境。input/README、check/README 与 research-log 相对各自基线仅追加本批段落。

status 只替换顶部当前日期与摘要，并追加 §48–54；历史 §1–47 的原始字节已经由程序逐字比较确认保留。当前顶部日期是 2026-10-08，最后编号是 54。旧批次曾称完整 posterior 的相应缺口仍空白，作为历史记录保留；本批当前导航已经转向 US/MF 的准确新结论，不能把保留的旧时间截面当成当前自相矛盾。

各入口对于原生正概率输入、完整 Gaussian 统一刻画、erasure 限定方向、同 SQ floor 及原题未解状态的叙述与集成一致。没有从状态摘要扩张至全文不支持的全尺度、正增益或非高斯结论。

## 6. 机械校验与本终审的止点

七文件均按实际原始字节核对身份、UTF-8 解码与异常控制字符。inline 与 display 数学分隔符计数匹配；集成 I13.1–I13.17 的公式标签各一次，章节 I13.1–I13.9 保持一致。此项是文本完整性校验，不等同于渲染后的数学排版审查或公式的形式化证明。

七文件的本地 Markdown 链接目标检查，在本稿创建前仅发现本终审稿与计划中的 `check/batch-13-manifest.json` 尚未生成。本稿创建解决前一个目标；后一个清单将由 root 在纳入本终审后组装。本 PASS 不预先认证尚未生成的 manifest，不认证未来提交或论坛发布。其余所检本地目标均已存在。

集成引用的有限 checker 枚举范围仍只是既有 parity toggles 与条件 Bernoulli supports，不是全体整数流或实际临界模型的证明。本阶段未重跑该 checker、未进行数值实验，也没有把此前作者运行或 root 分别运行的结果冒充本次独立实验。

本次复核者只新增本文件；未修改被审七文件、旧数学稿、其他 unit 或外部资料。没有 Git 写入、提交或论坛操作。发布清单组装及其后最终仓库范围检查另属 root 的发布步骤。

**最终判定：上述七个精确最终对象在本稿限定的转录、量词、依赖与导航范围内 PASS；已发现的必要范围问题均已修复。原始三维临界 Ising 非高斯共形标度极限联合目标仍开放。**
