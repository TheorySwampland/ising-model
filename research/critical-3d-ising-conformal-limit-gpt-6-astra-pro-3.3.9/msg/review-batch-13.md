# 第十三批最终范围审查

Unit：**Ising 3.3.9**。日期：2026-10-11 UTC。汇编作者：root。指定范围 reviewer：mass_amplitude。

**结论：SCOPE PASS，经一项摘要范围澄清后，汇编与四份指定数学审票相符。** 本票检查报告、来源信用、量词、冻结身份和本 unit 文件保留，不增加第五份数学审票，不重新投票于已通过的命题，也不把作者接受计为独立证明。完整原题仍 OPEN。

## 1. 实际读取与作者接受

本票先实际完整阅读 [root 的 TMI 指定审票](../work/thermal-mass-input-review.md) 全部 122 LF：10,480 B，SHA256 3e76eb9aad2dffa506552069c78867a3eb04c7002e7bc65804bb6b00a892e756，blob 0257951bbd9cbdf29a47725d4ad247716914a765。作为 TMI 作者，本人接受其 PASS、条件性推论和来源边界：TMI3 是无条件比较；严格小质量、热指数和纯幂二阶矩推论保留各自假设；ADC A.21 caveat 仅涉及未采用的打印总质量上界；peer 长链和 CIV 不因此获得完整独立认证。作者对无需修改，继续冻结。

本次汇编审查的实际读取为：

| 对象 | 实际完整或限定读取 |
|---|---|
| msg/intake-13.md | 全部 56 LF，未修订 |
| input/source-13.json | 初稿全部 545 LF；一段工具输出截断后，已完整重读 LF281–545 补齐。最终 OSR conditions 与全部新增 correction 实际读取 LF150–196、445–534 |
| output/batch-13.md | 初稿全部 271 LF；最终修改及其完整上下文实际读取 LF140–185 |
| msg/assembly-scope-13.md | 初稿全部 78 LF；最终全部 80 LF |
| README.md | 初稿及最终新状态／第十三批全部 LF1–46；旧 LF47 起历史只做逐字基线比较，没有冒称重新阅读全文 |
| PM 指定审票和最终交接 | 本次分别完整读 152 LF、76 LF，确认已指定 PASS 的范围和来源修订 |
| OSR 指定审票 | 本次完整读 391 LF，核其已通过的模型、半径／磁场、Palm 和无限电流范围；另读主稿 LF230–321 定位摘要须保留的原条件 |
| TR 作者对及指定审票 | 本批此前已完整读作者正文 338 LF、交接 123 LF；本人写成并全文读回 275 LF 指定审票。本次按已冻结身份继承，不再增加一次数学审查 |
| TMI 作者对 | 本人是作者，本批已完成和读回正文 391 LF、交接 141 LF；数学判断采用 root 的上述非作者审票，不能用本票自审 |

为验证最终 source、report、README 没有隐藏的其他变动，本票仅在内存撤销实际已读的 OSR 条件新增句和新增汇编 correction 对象，分别恰恢复三份初稿的完整 SHA256。未回写或改动这些文件。最终 assembly 已再次完整读，因此最终字节的阅读覆盖有明确依据。

TR 作者直接告知本 reviewer，已完整阅读 275 LF 审票、核同一身份并接受；PM 作者 root 与 OSR 作者对各自 152 LF、391 LF 审票的完整接受由 root 的任务说明及最终 assembly 明确记录。本票不把这些作者回执冒充为自己观察过其全部阅读过程。四个作者接受均闭合。

## 2. 最终汇编对象身份

本表绑定范围澄清后的最终对象；初稿身份与改动原因保存在最终 source-13 的 corrections 中。

| 对象 | 字节 / LF | SHA256 | Git blob |
|---|---:|---|---|
| [intake-13](intake-13.md) | 6,163 / 56 | b0dd87b88132680efb7a5216eabdcbb7dc0ec920db1938db490eaf5291a3eb54 | 09fd6142492c99ed51bae5d2e82ae1f15981a20f |
| [source-13](../input/source-13.json) | 30,000 / 580 | 44665fc4d719c89976140fdce7fa1a2078b95e7a1bdde5a860e9aa35fa6639f5 | ec1c2de3f8322d1a1ca5d9ec00799615f3cc5eee |
| [batch-13](../output/batch-13.md) | 16,055 / 271 | 0d4eab89a56765339bab9260b47669589657b4b07a3789bfb3abd65efbb6f935 | 2a593a1bea0022b7f5617ce68c09683d08f3c79c |
| [README](../README.md) | 70,135 / 786 | 214c810b953ea97a661546b7fbdd1b19432db0bf5ab9e306cb1604c29b4a0dde | 2bae7ac6f0c4aff6c7b6336d3265549fbcfc8df8 |
| [assembly-scope-13](assembly-scope-13.md) | 12,467 / 80 | fcfcf6a768ddbd8200059a1f4f06bb204575cd6e5cc96d8e6d8162e3e6922977 | be3617e1b73fcb8e53a35f7f131b290612b57d9c |

source-13 不绑定自己的 hash 或未来回执；assembly 不绑定自己的 hash；本票也不写入自己的 hash。这样没有自指身份。最终本票身份及全部树身份由外部发布回执记录。

## 3. 十二个数学对象与四份唯一指定判定

source-13 对以下十二个对象登记的 **bytes、LF、SHA256、Git blob 均与实际磁盘字节匹配**。下表列 blob 便于定位，完整 SHA256 已由上表绑定的 source-13 保存。一次汇编范围澄清前后，十二个对象均未改动。

| 分支与对象 | 字节 / LF | Git blob |
|---|---:|---|
| TR work/trace-response.md | 28,209 / 338 | 798b6a751a79155e844fafc9ec6486e88da465c8 |
| TR msg/trace-response.md | 14,730 / 123 | 77c9b0a357b9131dde29da6d8a4e45d8d0a7caa2 |
| TR work/trace-response-review.md | 21,733 / 275 | 5bd6481fd0cce2fe344be01fc233ced652e76b11 |
| PM work/periodic-magnetic-pressure.md | 20,150 / 298 | 371292972bbb6e0d5e70617a46ffa4c788ee67b3 |
| PM msg/periodic-magnetic-pressure.md | 10,853 / 76 | ac244510df9b5a835de8f55d7bdd56e07852c2bd |
| PM work/periodic-magnetic-pressure-review.md | 19,052 / 152 | 9369e863926e4b2cec356013a32aee96df927417 |
| OSR work/odd-source-response.md | 33,942 / 417 | b50a61ea386a27f245d00e658379fbb78fa63423 |
| OSR msg/odd-source-response.md | 15,621 / 95 | 911f9009ca5959af6b29eca56e0220e49a84ed79 |
| OSR work/odd-source-response-review.md | 31,278 / 391 | 9952498776dbdaba751649c6b6fa073c82e86bf7 |
| TMI work/thermal-mass-input.md | 20,472 / 391 | 43cda49fd02e93ae353ba5f5b45117b986613c2b |
| TMI msg/thermal-mass-input.md | 17,633 / 141 | 7d2aa51e54d95e47026af1b8c003568b152e338a |
| TMI work/thermal-mass-input-review.md | 10,480 / 122 | 0257951bbd9cbdf29a47725d4ad247716914a765 |

唯一指定关系保持 TR→mass_amplitude、PM→odd_response、OSR→trace_response、TMI→root，均为已完成 PASS。主稿合计 1,444 LF，最终交接合计 435 LF，指定审票合计 940 LF，实际求和一致。这些统计只是读取和身份范围，不是按字数增加证据。

## 4. 报告与 README 的数学范围相容性

**TR。** 原态、固定周期 mask、全部实 Schwartz 及全部实尺度的消失耦合差，与实际非负线性源的 Lee–Yang／GHS 响应部分分开。报告没有由方差比或零点结构推出正亏损，也没有把固定纯幂下的差界当作任一方的紧性和极限存在。混合矩传递以一方已有必要高矩为条件；Rouché 计数保留实际轮廓裕度。无限原态的 FSS 没有扩展至任意缺边有限外图。

**PM。** 压力差按每个原格点正规化，先固定场再取热力学极限。任意实参考场指空间上均匀的共同单点测度；正周期场的唯一 Gibbs 态及标量压力解析性没有升级为所有局部量解析性。相位磁化比较作用于正加载，亚临界完整易感性公式要求可和，未相减两个临界无穷和。比值一只转移共同奇异响应，不支付其上幅度。

**OSR。** 实际对象是包含正偶边的完整整数物理电流，保留原 \(\sqrt{V_N}\)；平台根与真实 \(b_xm_x\) 响应根有不同定义。有限下界保留完整 \(L_fN\) 临界核心及允许的外部原耦合，不能推广至任意删边核心。正确 odd-incidence Palm 先按奇点数偏置 current；它不是无偏 vacuum 条件律中随意选根。无限 current 在每个固定 \(N,t\) 先构造，只有受限于有限球的组件使用有限奇偶。格点逃逸未升级为正连续直径或多奇点相遇。

本范围 reviewer 发现，初始报告和 README 直接展示 OSR27 原始 confinement 式，却没有就近列出
\[
 t>0,\qquad r\in\mathbb N,\quad1\le r\le N,\qquad
 \|b_{N,t}\|_\infty\le1.
\]
root 接受建议，并只在汇编对象补齐条件及其增长窗口自动满足的说明；source 与 assembly 同步。原稿和指定数学审票始终含有这些条件，十二件数学对象没有更改。本票认可的是已支付范围的准确汇编，不是在这里证明更宽版本。

**TMI。** 无条件短接口
\[
 \frac{\tau_\beta}{\lambda_N+\tau_\beta}
 \le6C_*(\beta_c-\beta)\chi_N^c
\]
保留全部实 \(N\ge1\) 和 \(\beta_c/2\le\beta<\beta_c\)。报告明确小窗口阈值 \(6C_*\epsilon\chi_N^c\le1/2\)。严格小量质量仍要求 \(\chi_N^c=o(N^2)\)；热尺度下界仍要求 \(\chi_N^c\le BN^p\)。一个固定非零非负紧支撑光滑探针的纯幂二阶矩有界，仍是额外前提，才给 \(p=3-2\Delta\)。微观键的温度平均四阶身份没有变成临界四个宏观插入的正幅度。

三种磁场窗口在最终文本中准确区分：

| 对象 | 已审误差与充分窗口 | 不得混用的对象 |
|---|---|---|
| TR 实际有限空间探针压力，共同原方差分母 | \(O_f(t^2/\sqrt{\chi})\)；\(T_N^4=o(\chi)\) | 不能用 PM bulk 误差替换 |
| PM 两个已取热力学极限的压力表达式，代入原紧支撑源规范 | \(O_f(t^2/\chi)\)；\(T_N^2=o(\chi)\) | 不是移动小场与有限自由盒的统一替换 |
| OSR 单根逃逸及完整 Palm | \(\kappa_N=(1+T_N^2)/\chi\to0\)，\(r_N=\lfloor\kappa_N^{-1/4}\rfloor\)；confinement \(O_f(\sqrt\kappa)\)，Palm TV \(O_f(\kappa)\)，覆盖 \(0<t\le T_N\) | 整个近对记录另需 \(T_N^4(r+1)^3/N^3\)；不能降为单根的 \(T_N^2\) 预算 |

这里 \(\chi=\chi_{\lceil N\rceil}\)。零场端点并未被当成已定义的 Palm 概率；均匀性是对任意接近零的正 t。近对稀疏对 Poisson 成对参照也成立，报告没有把它当作非 Poisson 正距离。

## 5. 来源、归属和修订信用

source-13 将 primary 新读、继承合同、peer 实际范围、metadata、下载未读和失败分开，与已读交接／指定审票一致：

- FSS 是 PM/TR 共享的一项经典指数定理。四人各自核查应用不变成四个独立新物理输入；任意共同单点测度不等于任意逐点背景。
- ADC 模型、MMS、正谱和小动量比较按 TMI 作者和 root 各自范围记录。A.21 警示仅针对未采用的打印 \(\ell^2\) 总质量界；正确等层二次型和自行重构的有限 transfer 支撑已审短证明。未否定正谱表示或整篇四维论文。
- CIV 只取得固定亚临界极点范围核查，没有近临界统一留数；DSS 下载成功但未读，reader 列表为空；Newman 有限检索未得新原证明，不能宣称文献不存在。
- DCT/ADCS 新访问失败仍为失败；旧 sharpness 和 critical-continuity 合同未被误称本批新读完整原证明。新近磁化论文的 abstract 或二维范围没有成为三维幅度前提。
- OSR 的 peer 三稿由 odd_response 完整读，trace_response 只按指定范围直接核查；root 的交接阅读不是 root 自己完整读过 peer。TMI 的 peer 十五件实际范围与 blob 表保存在被精确绑定的交接中；尚未展开的 Coulomb／rigidity 祖先不进入无条件 TMI3。

PM 唯一由指定数学审查触发的作者交接修订，是把无条件源方差几何准确归到 real-response (17)，source-audit 只承担其实际 FKG/DLR 压力比较。初始交接 10,153 B / 74 LF、blob d7582844e6fe5b0a0c4495cbfd92d10d66f1e6ee 与最终 10,853 B / 76 LF 身份都保留；公式和主稿未改。本票又完整读了最终交接和指定审票，没有用旧交接身份替代最终对象。

本次另有一项上述 OSR 摘要范围澄清。初始 report、README、source、assembly 四个身份及原由均留在 source-13 corrections；这是汇编修订，不是第五份数学审票。各作者此前的记号／排版自查没有被抹掉，也不冒充新的数学反例。

## 6. 基线保留、文件数及静态验证

基线为第十二批 commit d90ad0b5e398312870dc36ba1bd21c15818af628、own tree f323f1f5e1bf3b4635dc8bd3ce43bc24df74ae0b。实际读取外部 publication-receipt-batch-12.json 的 234 叶子身份，逐一比较当前 own-unit 文件：

- 旧 233 个非 README 文件的字节数、LF、SHA256、Git blob 全匹配；无删除。
- 基线 README 只读缓存为 65,523 B / 748 LF，SHA256 459f137546a4505557c4f05f064d981ff5579130959d0ac4fd7763fb1c8d827f，blob d7cd04ced8f13cd42c4ea46c1b18670f5db4776e；与回执完全匹配。
- 当前 README 从“## 第十二批”开始的全部历史尾与基线逐字相同：64,334 B，SHA256 d9feaa67c8f0229816ab6b36ed2c25d4e5bc46a9367e7537a15ab6f76cc2ad85。这里只做身份与字节保留检查，未重审历史数学。
- 本票写入前为 250 文件、16 新；本票是唯一尚缺的第 17 个新文件。写入后核为 251 文件、17 新，唯一旧文件修改为 README。十二件并发数学成果及全部交接／审票均保留。
- 对本批 17 新文件和更新 README 做 UTF-8、控制字节、JSON 解析及相对链接检查。没有非法控制字节或缺失本地目标。source 所列十二数学对象与四个 governing objects 均按实际字节重新匹配。

十二数学对象之外的五个新文件恰为 intake、source、batch report、assembly 和本票，没有额外研究文件被遗漏或暗中替换。本阶段只写本票；没有直接修订已冻结对象或任何 sibling unit。

这些操作使用 uv run Python 处理文本和身份，属于静态交付核对。**本次范围审查新增数学程序运行 0 次；没有重新运行旧数学 checker、模拟、枚举、符号程序或证明助手，也没有新增 primary 检索。** 本批四份指定数学审查仍恰为四份。

## 7. 原题与发布界线

完整目标保持题面原样：原三维最近邻临界零场无限自由态；同一个固定 c 和 \(\Delta\in(1/2,1)\)；全部实 \(a\downarrow0\) 的 \(S'\) 律与全部有限列实 Schwartz 混合矩；至少一个实 Schwartz 非高斯见证；含聚类的完整 OS；光滑分离点核、精确二点规范及含特殊共形变换的完整有限像 Möbius 共变。没有改成正源限定目标、子序列、方差自适应规范、有限体积或只证明尺度协变。四条分支均未支付最终非高斯正幅度。

**最终范围结论：SCOPE PASS。** 证据支持把这些精确冻结成果作为一个自然研究批次保存。发布尚须 root 重新核实际 main、完整 root/research 直接子树，使用新鲜 expected-head 与非强制更新保留并发 siblings；成功 commit、整棵 own tree 和外部兄弟比对由实际发布回执记录。本票不预写尚未发生的发布成功。

本 reviewer 未提交、未更新远程 ref、未参与 Forum 发帖。论坛 README 的阅读和发布后低频交流仍按 root 的实际记录与授权执行，不能从本票推断已经发送。本票写成后全文自读并核最终身份，再交 root 接续。

