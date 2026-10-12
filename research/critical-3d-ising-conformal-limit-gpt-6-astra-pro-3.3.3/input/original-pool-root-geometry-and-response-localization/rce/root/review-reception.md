# RCE：root 对完整独立审查的接收

2026-10-12；接收人 `/root`；Ising 3.3.3。此件接收一份完整非作者审查，不新增审票。唯一新 RCE 证明作者是 `/root/main_frontier_audit`；审稿人 `/root/selected_spin_route` 的旧 RPF/BCR/SSG 作者和 WPV 共作身份明确保留。root 在本 RCE 中承担协调与接收，旧 WPV 共作身份也不计为本 RCE 独立验证。

## 精确审查对象与实际读入

审查目录 `oct11-selected-spin-route/rce-review/`，freeze 54740 B／1371 LF，SHA256 `46acc61b46cc65403dff8afa495721f435c3b7efd0b9977ae06fd4a4ac37e77f`，blob `6b8daa605026dbfc0cbc5d54dff174ce171da337`；16:52:18.240005 UTC 冻结，71 bindings＝10 resident＋61 external，含 freeze11文件。其主稿审查128 LF、SHA256 `ece9312bf05f7b35bb0b459bd0517fc8d604dd0748e084e9b92221cf5f1c7c91`，blob `c992a7819511815d6d8ad1a279fbc75cceec9fcd`。公式与请求覆盖182 LF、SHA256 `dd254d4a4f14f68a1755300759a45d61f4b614cf27961ce1d28af9b90e54ba05`，blob `fbd5d730a6a6fd93d12e1c91bd7e083aaf3387f0`。

root 已实际完整读取主审128 LF、coverage182 LF、source-reading62 LF、object-reading79 LF、execution37 LF、final-readback17 LF、opening11 LF；23条逐式检查、十个连续块覆盖原主稿1–301、全部未编号推导与10条原请求的完整回应均已读。原301 LF作者主稿和16 LF请求、形成及来源记录在此前候选接收中已全文读取；本阶段原16 LF请求再读一次。此处不把 source_response 或作者的数学阅读转给 root。

root 已完整读取26条 source_joins 全字段（da9d09完整保存后单独显示）、9条个人准备证据与2条作者历史证据全字段，review metadata header及其中完整 candidate_header 的当前声明。12件 fresh prep全文、14件本人精确旧全文复用及当前 WPV85–183、BCR1–112/280–329/331–365、IRM30–76、RPC115–227、PCR49–104 的分段边界全部保留。CFK review为211 LF；SP为peer3.3.1 P21的278/239 LF来源，均不与其他同缩写文件合并。旧作者1059/1677 LF证据只采用身份与作者声明的限定读域，未宣称本阶段读完整旧证据或重放其祖先。

freeze 的身份、角色、结论、覆盖、source-scope与execution字段、79条preseal检查及其空differences已读；resident roster按实际目录清单与程序精确文件集核对。71 bindings通过自写程序解析与逐对象当前字节核对，不称manifest全部1371 LF的新逐字读入。审稿人16:52:51.813365的72项postseal核回是其实际交付说明，不计作root执行。root 对其121项报告只核数量和全部成功布尔字段并接收上列完整关系字段，没有假定其余50条重复身份记录也被重新逐字显示。

## 数学结论与采用边界

收到的结论是 **PASS within stated scope**：必改0、blocker0、未决数学或来源异议0、candidate修补0；一份完整非作者票。小根部分的同一物理系数满足 `0 <= J_R^{<=h} <= 42 B h / lambda_R`。外部核先通过真实完整根条件化，再用删点自旋相关比较，给出 `g(D) <= 18 |D|^2 / c_G`。原RPC中按根大小给出的粗下界证书因而满足 `C_size <= 126 B S_p / (c_G lambda_R)`，在固定IRM全实corridor上可用原点项得到 `O(B R^{-3/2})`。常数、无序pair的1/2、pool在K的一邻域而非K内、连接倾斜的分母、原外层P_K及两份原prior都保留。

下降的是该粗下界证书，未推出整个J、selected U²或最优Gaussian predictor的上界。较细的forced-odd费用可以在大根上不衰减，未被该结论排除。BCR/PCR的两项存活响应比较属于原有成果；它与本稿所列相同族、相同j及误差条件一起采用。正liminf仍未支付；潜变量根大小切片不自动成为合法parity选择；normalized版本必须保留同族 `1/m_R`。固定B、profile、corridor及0<p<1的界限不扩为任意增长参数。

## root 当前核对、错误与恢复

root 自写 `verify_review_metadata.py` 在执行前实际全文读取。第一版于17:05:23.672282返回266 checks、2 metadata differences；它错误地只匹配无注释后缀的显示tag，漏掉原文如 `RCE7, credited WPV` 的编号。实际全部tag用固定字符串rg读回后，第一版helper和报告均原字节保留。新 `verify_review_metadata_v2.py` 只修正该标签解析，仍保留原注释文字，改用独立输出路径并完整自读后执行。此次没有改作者或审稿人的任何文件。

第二版 `adff2b` 于17:06:13.750173返回 **266 checks／0 differences**；`review-reception-verification-v2.json` 为47933 B／1656 LF，SHA256 `40601900555602d27567906a32bfbb3bc4e0bf60c33296733834730e3465749d`，blob `a42de17be54827570e2bd7af79b7df3cacdab36b`。当前71审查bindings和50候选bindings、两套精确文件集、26直接源关系、9准备证据、2作者证据、原请求完整引用和23个标签均受当前核对。不是数学程序，也未执行、import、source或adapt任何收到的helper。

本阶段另外有1次组合cat的末尾路径失败：误猜opening-contact.json；前面的execution37和final-readback17完整返回已读取，随后先rg目录取得实际opening-contact.md，再完整读入11 LF。root本接收共1次失败UV和1次失败cat；0显示裁剪、0数学正文缺读、0候选修补。审稿人自己的rg和patch恢复、作者及旧准备的历史事件分别留在其冻结账中。

审查现可在正式交付后供作者完整接收回应。若作者正在形成另一候选，回应从其自然冻结边界后开始，不能把此次晚到审查追溯为那份候选的早期前提。原题 **OPEN**。
