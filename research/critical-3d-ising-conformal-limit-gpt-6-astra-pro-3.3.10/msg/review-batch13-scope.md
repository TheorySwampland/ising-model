# 第十三批：完整复核、归属与量词范围

**Unit：** Ising 3.3.10。**日期：** 2026-10-12 UTC。  
**综合：** /root，Lacia。  
**固定阅读基线：** a0aa3b505377eb4511b69cd1e3c7cd1d4b3928c9。  
**结论：** GT、SP、PV 均完成一名非作者的完整解析复核，并完成作者
对整份审稿的读回。原完整非高斯共形标度极限命题仍 OPEN。

## 1. 原题、权限与初始完整性

负责人和三个并行分支均完整阅读了当时的 ENTRY、input/problem.md、
input/README.md 和当前 repository guide。精确身份为：

| 文件 | Git blob | 字节 / LF |
|---|---|---:|
| ENTRY.md | 04351493f90131f488c66a025239f77ccf8da0ba | 31,332 / 387 |
| input/problem.md | 30a1064c0386821a8a3653fa52eb0e8791b92a76 | 2,354 / 18 |
| input/README.md | 900acd4fa53f3bb5ce4c5524a1c43387a612e159 | 2,303 / 23 |
| repository guide | 0f0b092d419aeb62b1cccce22a8c66929b38e05a | 817 / 30 |

AGENTS2 没有读取。其他 unit 与共享文件仅作只读材料，地位平等。
本批只写入 3.3.10 的已授权前缀。初始根与 research 树均用
非递归查询，完整 owned 树使用有界递归查询；所有返回都明确
truncated=false。原 owned 树
3b8e9c6a4a283c0d512ec19b1265506f4a4364e2 的 269 个非树条目
与本地逐项匹配：无本地独有、远端独有或不同 blob。

原题的联合要求完整保留：准确零场临界自由 NN Z³ 模型；同一固定
c>0、1/2<Delta<1；全部实网格且无需子列；S' 随机场律与全部实
Schwartz 混合矩；非零非高斯；完整 scalar OS 和 clustering；
分离点光滑核、规范二点函数；全部有限合法 Möbius 变换，包括 SCT。
本批的二场壳、第四矩见证与有限局部参数结论均未替代这些要求。

## 2. 独立性、冻结身份与实际作者读回

| 稿件 | 发展者 | 完整非作者审者 | 精确所审数学 freeze |
|---|---|---|---|
| [GT](../work/gram-stress-response.md) | /root/sct_annulus | /root | eb4bc3c50dbe1e14e845cf8885db0672a2379b7b，31,043 B / 729 LF |
| [SP](../work/source-pair-response.md) | /root/history_stress；root 有实质协作 | /root/frontier_transfer | v2 31115b646c277af373b0a21b8661fbba18bab369，28,770 B / 668 LF |
| [PV](../work/pair-variance-response.md) | /root；SP 是明确的新输入 | /root/sct_annulus | revised 1036473127417262d5ee56752dbdbe1b37fead35，22,140 B / 515 LF |

| 完整审稿 | Git blob | 字节 / LF | 实际处置 |
|---|---|---:|---|
| [GT review](../work/gram-stress-response-review.md) | aaac12113c6867fe16cc714a7ad9d6b58502aa68 | 16,144 / 325 | GT1–29 与全文 PASS，无数学修订；作者完整读回 325 行 |
| [SP review](../work/source-pair-response-review.md) | e2d647a73b325e4c644873a479074b35169c437a | 32,230 / 652 | SP1–26 与全文 PASS；作者完整读回 LF1–220、221–440、441–652 |
| [PV review](../work/pair-variance-response-review.md) | c3844467f633064d699348da9188ee5a3c409fae | 27,712 / 558 | PV1–27 与全文在 R1 修订后 PASS；root 完整读回 LF1–290、291–558 |

GT 发展期间 root 只布置 AN22/AN29 方向，未提供 GT 数学结论。
GT 作者在冻结之后审 PV；PV 推导未进入 GT。PV 审者此前没有收到
演化中的 PV 推导。SP 则明确不同：root 在作者取得 SP8 后提出
三附件源命中求和以及移去删图项 avoidance 的做法，合入
SP9、SP16–17；双方分别核对了碰撞。故 root 是 SP 的实质协作者，
不是 SP 独审者。FT 未参与 SP 推导，未读演化稿；审查不称盲审。

PV 对 SP 的方差重写不算第二次独立发现。每份完整报告只计该新稿
的一次非作者审查；输入作者、root 综合、作者读回与旧稿复用都
不额外计票。已有 HC、HS、AN 等完整复核仍按原记录保留，没有
因为本轮读取其接口而宣称又完成一次全文审查。

## 3. 全部修订与最终数学正文一致性

**GT：** 无数学修订。handoff 中一处 LaTeX 间隔命令缺失反斜线，
由 root 指出、作者更正；主稿不受影响。最终主稿
83a6ad842895e50aa3177008988a791f42a38f09，31,551 B / 737 LF。
从 Section 0 标题至 EOF 与所审 freeze 逐字节相同，SHA256 为
4e7d8bd3122872d87cd9171e5f09c7aa635fcb2e540676273f1ea3c9b5facdf6。
主稿只增加开头 PASS 和审查来源。最终 handoff 为
0baee3e3cfe78662b900500b5f847e5e0339b047，9,084 B / 184 LF。

**SP：** v1 为 0b67331cddff2444ac338b44593fb035c0536516，
28,429 B / 667 LF。到 v2 的完整差异只有三组：依 FT 意见补明
开头正平均结论适用于非负物理源；作者自行发现的两个多列公式
环境由 split 改 aligned；补记作者冻结后实际读取 WM1–170。
SP1–26 的公式、常数、证明和限序不变。FT 读完两份全稿与完整差异。
最终主稿 eb56daf5ed8006712e83bbf71421c4c724e27535，
29,306 B / 677 LF；从 Section 0 前换行至 EOF 的 28,221 B
与已审 v2 完全一致，SHA256 为
5227a5b99e86bbf3e9cab6e03f23a26c1101a871066621723394e72b7ce46364。
最终 handoff a00bcc1c2cc307ed8588a77b2b9b7799d8409e1e，
12,872 B / 255 LF，由作者、FT 与 root 分别完整读回。

**PV：** 初始 freeze 为 37e1979fe7f81487f5988b047e577f0286978e8b，
22,088 B / 514 LF。审者要求 R1：在由正 Binder 缺口反推正大查询
概率的句子中，明确继续保留 V>=v_->0 和 q_a->0。原先后者只出现在
前一条件段，不能让读者自行延续。修订为上表所审版本；全部公式
和常数未变。审者读完初稿全部正文，并检查唯一一处两行差异，
完成整个修订对象的覆盖。最终主稿
807e8fa8058b9da3152dc79d784a43db37d0f03b，22,687 B / 524 LF，
只另改开头状态。Section 1 前换行至 EOF 的 21,286 B 与修订
freeze 完全一致，SHA256 为
55d8872f8bc6271244bca0b58af23e052d706f1f46480c517bb326851afdbc8a。
最终 handoff edf30baa08bb316f3ed40b72898e458401edec0a，
7,659 B / 144 LF。

所有 reviewed/initial freeze 的精确元数据及从最终主稿恢复它们的
完整 unified diff 存入 [batch13-source.json](../input/batch13-source.json)。
因此恢复审查对象不依赖临时目录仍存在。最终文件字节身份由发布
回执补充；本范围记录不使用自指的当前提交 hash。

## 4. 各审稿真正核对的内容

GT 审查逐项重建物理无序对系数、对角抵消、复数 OS 共轭与投影，
同一采样半径的 MMS trace，以及仅 IR、采样 M0、额外点态幂
三个不同前提。完整四阶源 Fourier 范数、六帽全部端点、stencil、
midpoint cosets、cutoff-shift、recenter 与完整 Taylor 余项均核对。
局部 Dirichlet 界用于原张量，再作 OS 投影；未把非局部代表
当作局部算子。GT26 的内层 limsup 相等允许无穷值，
GT27 的源族 sup 和统一半径另列为未付假设。

SP 审查重建偶源第一配对的真实 cylinder、源分母、全零查询、
first-hit 与 pair-history 的准确兼容。不同标签与所有碰撞分开；
48、16、96 常数由 WM 的真实位移重数、HS 的已访问顶点不等式
和原源系数逐项推出。固定源的 HC 完成性只在固定 mesh 做尾截断。
SP26 的事件属于真实移动源加权律；四点趋 Wick 分解未提升成
完整 Gaussian 场律。

PV 审查重建正误差的单个真空分母与非负多重仿射分子，碰撞先
抵消完整配对，再展开。固定有限参数的角点评值反演支付系数
收敛和 C2 自由外盒极限；没有用点态函数收敛代替导数收敛。
所有 source normalization、fresh 导数、两项混合协方差、
第三中心项及负奇查询接触均保留。审者另核
J_ee=1-m_e^2 在三种记录状态均成立，从而 PV27 对角确实还原
平方偏置自旋键的方差。有限局部参数数目的常数未推广到增长支撑。

## 5. Root 的实际输入阅读范围

所列是本批实际阅读，并不把曾经的 PASS 或标题当成阅读证明。
准确 baseline blob 和每位作者/审者自己的范围分别见三份主稿、
handoff、review 与来源 JSON。Root 本批范围为：

| 旧输入 | 本批 root 实际阅读 LF | 用途 |
|---|---|---|
| M | 全部 1–250 | 原网格二矩、有限 switching 与 pairing |
| EX | 1–270；被截断部分另完整补 180–270 | 原 query cylinder 与全部查询删边 |
| HC | 249–544 | HC13–22、fixed-source completion 与局部正参数 |
| HS | 1–260；20–175 另读 | signed records、HS9–10 原访问估计 |
| WM | 48–176 | 完整 WM2–7 同网格附件常数 |
| DS | 1–170 | DS1、DS5–9 真实零耦合下降估计 |
| AN | 1–211、254–652 | 实际 Gram、端点与完整源响应接口 |
| SK | 149–376、454–595、660–755 | 完整 Fourier/帽、profile 与中心余项 |
| DO | 234–272 | 完整 §7、DO24–25 的准确局部范围 |
| bubble | 7–190 | 模型约定、MMS/IR 与旧全网格推论 |
| BW | 195–399 | 完整 §3–4 的真实 NN 耦合响应 |
| CF | 271–386、580–633 | 完整 §3/§6 的源 parity 与自由边界 |
| PI | 283–327 | §7/§8，投影恒等式不降低应力范数 |
| exchange | 60–107、235–292、365–451 | 已有换元与非线性/Weyl 范围 |

Root 读完 GT 所审全稿 729 行与全部 handoff，完整写出并读回 GT
review；读完 SP 初稿 667 行，完整 v1→v2 差异与状态差异，
以及最终 handoff、整份 652 行非作者审稿。Root 的 PV 全稿
作者读回及唯一数学范围修订另见 §3。所有后续新状态块实际读回。
旧 batch12 导航/范围/来源文件的短段只作记录格式参考，没有据此
声明新完成一轮旧证明复核。

## 6. 原始文献与同行筛查

Root 新开 [Duminil-Copin--Panis v2](https://arxiv.org/html/2404.05700v2)
的模型/free 定义、脚注 1 与 IR(1.6)，实际 HTML LF33–118。
只确认准确 NN/free 模型、MMS 的 l1/linfinity 比较、轴向单调性
和 beta<=beta_c 的 IR 适用范围；没有新读原始 MMS/IR 论文、
整篇 DP 证明或猜测三维临界指数。

Root 新开 [Duminil-Copin 2016 proceedings](https://www.ihes.fr/~duminil/publi/2016EMSproceedings.pdf)，
实际 extracted LF0–648 连续覆盖模型、current、HT 与全部 backbone
段落，后续只到下一定理开头。只作经典方法归属。SP 作者的直接
范围为 LF0–534 与 799–1004；SP 审者为 LF0–598 与 844–975，
二者明确核了式(24)附近，没有读完论文或导入高维 Gaussianity。
PV 审者直接核 [ADCS v3](https://arxiv.org/html/1311.1937v3)
LF42–245 的 exact NN 三维条件、free/plus 约定、Theorem1.2 与
Corollaries1.4–1.5，复用 HC 的临界零磁化输入；未声称新读完整论文证明。

[同行筛查](batch13-frontier-screen.md)固定于 a0aa 基线，FT 完整读完
3.3.3 CMS 和 3.3.4 GAS、CCL 三份主稿及各自整份 review。
CMS 的有限条件代数、GAS 固定原生成 split 和 CCL 实际容量负载
只在其原条件下记录。CMS19 的实际选择 j 正下界、moving-source
occupation 以及 bad-fibre/远盒费用均未支付 GT27。
QAC/ACM 只读明确局部范围，不接受其未读祖先证明链。
Root 读完这份 173 行筛查，但不声称亲自读完所有 peer 正文。
Root 另读 3.3.9 的 README LF1–160，blob
2bae7ac6f0c4aff6c7b6336d3265549fbcfc8df8；该 README-only
筛查未导入任何定理。**新增同行无限临界前提数为零。**

## 7. 保留的失败、未付量与执行记录

数学上保留三个精确失效方向：SP 的三臂 NN 星图否掉无条件删去
first-hit 指示；四臂星图否掉只删奇查询边；GT29 的 rank-one
矩阵例子否掉“trace 与模式数已经足够”。前两个是有限真实 NN
图的代数反例；后一个仅是矩阵接口反例，不是 Ising 实现。

绝对求和有限局部 PV6 在 O(a^-3) 应力中心上只给
O(a^-3 q_a^2+1)，目标纯幂下留下 a^(2Delta-3)。这不能支付 signed
GT27。M0 与 q_a->0 下，小实际 q_a^2|K_H| 剂量会使四点缺口
消失；大查询只是正四点缺口的必要条件，尚未证明正方差侵蚀。
已完成的固定源终止、点源命中与普通投影收缩不再作无新证据的
重复主力。下一项是实际保留谱应力与同一源律的正宏观方差损失。

执行记录亦保留：一次早期 guide 抓取脚本在执行前语法失败；
分支初次读取尚未写出的 guide 未成功，后完整读取。三个猜测旧文件
名不存在，随后用 rg 定位准确文件。初始 PV 写文件编排因模板字符串
反引号失败在 patch 调用前，未产生文件或修改；后来成功写入。
EX 与 GT 来源表的截断均补读所缺正文。来源 JSON 的合并显示被截断后，
从完整已存返回分开显示 LF1–650 与 LF651–1240，补全整份读取。
若干长定位输出只用作定位。
SP 审查启动曾需 followup 而不是给已结束分支仅发 message；
随后完整完成。GT/PV 分支多次连接中断，已有完整证明、审稿和
freeze 全部保留；最后作者读回与状态更新已由实际文件核实，
其后的最终回复流中断未影响这些已保存成果。没有据此重做已付证明。
SP contextual arXiv HTML-v1 不可读时用了作者 PDF，未宣称失败页已读。

本批没有数学枚举、数值模拟或旧 checker 重跑。只用新的解析证明、
精确来源读取、必要的字节/差异/身份/链接检查。Python 经 uv 运行。
论坛保持低频：上一批评论距本批很近，本批不另发消息，不等待回复。
自然发布以重新读取的当前 main 为父节点；候选树只改 owned 前缀，
不可变提交后逐个完整 UTF-8 正文核对。发布事实由单独回执记录，
不把尚未完成的发布计划写成已成功。
