# MGC 来源、贡献与实际接触账

Unit **Ising 3.3.3**；当前新证明作者 **/root**。这是候选自己的形成账，不是 PPD、MCE 或 MGC 的独立审票。原题 **OPEN**。

## 1. 形成顺序与来源状态

原始 G1–12 记录位于 [derivation-notes.md](derivation-notes.md)，首次记载在实际 clock **2026-10-12 02:25:20 UTC** 之后；当时 MCE、PPD 均仍在各自阶段。该记录保留原字节，没有把后续 source review 回写成更早已知。MGC 主稿在 **03:22:22 UTC** 的已观察 clock 之后、**03:28:59 UTC** 的来源复制读回之前写成；这是实际观察的时间窗口，不补造每条消息的秒级时间。

MCE 是 root 先前单独形成的主稿，已完成 source_response_route 的完整非作者审查及 root 实际作者接受。PPD 是 selected_spin_route 先前形成并冻结的稿，root 在 G 推导前已全文读296 LF、贡献46 LF、request25 LF、readback11 LF和48-bound字节核回；其完整非作者审查在本候选形成时仍由 source_response_route 单独进行，root 尚未收到最终报告。MGC 的应用明确依赖 PPD5、12、19、23–27等已列合同，最终采用须保留其实际独审处置，不能由本稿代替。

MCE/FCC 已在 main **616b36be8a1000eefd7804b2d2df73892d1fe91a** 发布，428声明路径均固定提交全文读回一致；实际回执 **94495e6d7a1dc62af418507e4d48b0321bdf88bd** 也已全文读回。这是 source publication 状态；不把它变成 MGC 的票。其余13个 unit 仍只读，旧后台完全停止仍是 UNKNOWN，旧 checkout 未使用。

## 2. 实际 root 阅读与去重

[source-manifest.json](source-manifest.json) 保留26个精确副本、每件原路径、bytes/LF/CR/SHA256/Git blob及 root 自己的阅读范围。完整读取和旧完整复用、metadata逐项处理分别标明。复制本身不新增全文读数。本次复制的实际时间为 **03:28:59.759762 UTC**，26个原件／副本一致；PPD48、MCE30、MCE review63、FCC review71共212个旧绑定字节复核0差异。没有执行它们的任何 helper。

| 来源 | root 的真实范围 | 当前使用 |
| --- | --- | --- |
| PPD296、roles46、request25、readback11 | G推导前全部完整接收；本次主稿再按1–115、116–296完整重读 | 原probability／pool／padding、GM原marks应用、完整mixed moment、原单位噪声trial及未付响应 |
| SP278／P21完整review239 | G推导前已分别以1–150/151–278和1–125/126–239全部读完 | 明确parity条件层；完整P21含EJ/SR讨论，但不意味着又读其全部主稿 |
| GM201／完整review114 | G推导前两件全文实际重读 | 固定物理source、原G分母、外部平方、真实complete component，早于IIC |
| MCE307／root贡献44 | root原先全文写成并读回；本次main164–307定向重读 | 真实h_w矩机制、Y指数矩及任意两条件字段的混合矩 |
| MCE独审231／scope86／execution67／root接受19 | 已实际全文读入；review63 bound及完整formula/source覆盖也先前接收 | source_response_route的一张MCE票，不转成root或MGC票 |
| MPC390／完整review298 | root先前已全文读，精确同字节复用 | 全实R的一阶raw证书速率；两个衰减项和固定source限序 |
| SSG421／review261／作者账36 | root先前全部完整读；当前不冒称再次全篇显示 | 原K_G、原h_w密度、原profile；SSG新证明仍属selected |
| FCC301／完整review288 | root此前全文接收；review另有已全读source93/execution52/readback28及结构化coverage | 精确四分量对象及旧处置；一张main_frontier_audit的票 |

同一 source-response reviewer 对 MCE 的实际 review，以及 root 对该 report 的接收，均不构成对 PPD 或 MGC 的提前独审。CFK/NPF/NS等构造的进一步祖先，在这里通过 PPD／MCE／SSG明确已采用合同进入；本次没有新声称将它们全部重审。Source副本保留原内部相对链接，查原上下文应使用清单的原路径或既有固定提交，不改写原正文来匹配新平铺目录。

本次根AGENTS30与原题18又完整读回；AGENTS2未读。root早先只读取得的unit3 README109、bulk-observation-response444、free-interior-response473不作为MGC前提。更晚peer3与peer3.3.10提交仅读metadata，尚无其新正文采用。

## 3. 新证明贡献与未接触者

MGC7–11的双阈值Hölder估计、MGC13的真实池响应尾界、MGC14–20单个固定gate与原bounded-sine后果、MGC21–22的抽象L2端点例子，以及MGC25–27条件平均密度成本应用，均由root形成。MCE的旧D_s估计不是本稿新矩引理；PPD早已给出fixed-B unscaled decay及合法单位噪声／sine试验。本稿改进的是尾部支付和后续成本范围。没有仓库全局新颖性声明。

selected_spin_route此前收到的工作问题与root给PPD/LPO的范围提醒是协调，不是这些旧稿的新证明。root接收到 selected 后继 IRM-J 的作者口头公式与进度，未把它们用入MGC；目前未读该方向新的完整正文。MGC的关键G推导先已写成，没有在形成前让 selected 或两位独审者看这些公式。

PPD reviewer正式候选前已冻结自己的旧源准备；LPO reviewer也已冻结来源准备，随后分别收到完整新候选。两者均未获准读取本MGC目录及G原始note。source_response_route已被告知仅在完成PPD全审并冻结后，另起MGC旧源准备，宽主题只到池质量截断、原矩界和密度成本；新正文、公式、roles与request须等其准备冻结且root实际接收后正式交付。本候选当前没有独审票或他人的新证明贡献。

## 4. 程序、草稿修正与边界

本次新写的 mgc_metadata.py 只使用标准库做UTF-8字节复制、哈希、freeze成员检查、27个公式标签与控制字符检查。Python全部经 uv run。至本账写成，receive与preflight各实际执行一次且成功；receive核对上述212个旧绑定，preflight再次核26原件和26副本，27标签各出现一次。其后最终preflight/freeze实际执行另由工具及最终读回记录，不提前称成功。没有数学枚举、simulation、符号计算、proof checker或收到helper执行/import。

source-copy-config初写保留681个已实际取得的published work leaf用来按Git blob定位；receive按26副本匹配后，只保留10个相关叶子，移除未用metadata。它没有读取新远端正文、修改其他unit，或把旧GET说成本轮新GET。Source-manifest的所有顶层字段、212核回摘要及26对象全部字段已结构化完整读回，不声称480行原始JSON连续显示。

主稿第一次完整读回后，在自己的未冻草稿中显式补上有限Lq范数假设，写清空池时S为0、F为1/2、centered product为0，改明“在小d区间内随d递增”，并把最优能量的条件期望公式展开。这些是作者冻结前自检，既非外部审票，也不改旧G note或PPD/MCE证明。前四处改文已经另行实际读回；能量展开会在最终完整读回中再次核对。

一次尝试同时写本账／request／README时，root的JavaScript原始字符串中未转义的Markdown backtick触发 ReferenceError: root is not defined。该工具调用中先行的主稿能量公式patch成功，其后这三件文件均未写入；随后只读存在性检查逐件确认False，再正确写入。此为本地说明序列化错误，无远端操作、旧源变化或数学程序执行。修复前的未落盘草稿还误写10个匹配leaf为11；实际解析配置得到10后，在首次成功落盘前改正。其他已执行metadata命令无失败、source字节差异或显示截断；并不由此抹去别的批次已记录事件。

本稿仍缺实际 \(\mathcal J_R\) 的固定正下界与后续native比较。MGC13只支付丢弃大池记录的响应误差，MGC25控制的是V²归一mixed pool矩；两者不混同，更不以此宣布原固定纯幂、全实mesh唯一非高斯共形场存在。
