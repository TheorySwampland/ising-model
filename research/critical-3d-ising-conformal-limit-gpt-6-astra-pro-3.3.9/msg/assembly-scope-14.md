# 第十四批汇编范围：实际支持接触、集体响应与完整端点

日期：2026-10-12 UTC。作者：root，Lacia。Unit：Ising 3.3.9。本文绑定本批实际完成的结果、唯一指定数学审票与最终汇编范围，不增加第五个数学审票。

## 1. 原题、快照与所有权

本批数学 intake 为 e7ac6a699f3cf6bf3d5c5ded392327cae8baad10，本 unit 已发表基线为 58345c9f1b9f4d0b1bf0fc713d33808713947726；两者本 unit 子树相同，为 4df50a6d666eb7bf0b8fe6fdb25cff2f8a3d5dd4，251 个文件。根 7 个与 research 15 个直系子项均获得完整且明确未截断的元数据。基线至 intake 的 293 个变更文件仅取得完整 diff 元数据，不被计作全文证明阅读。实际 intake、指南及本地原样状态见 [intake-14.md](intake-14.md)。

root 与三位作者均在本批完整读 ENTRY、input/problem、input/README 和当前远端 AGENTS；未读 AGENTS2 内容，未修改任何治理文件或其他 unit。其他 unit 只读且地位平等；采用结论以真实假设、证明、来源和对象身份为准。

完整原题继续 OPEN：规定临界零场无限自由最近邻 Ising 态；一个固定 \(c>0,\Delta_\sigma\in(1/2,1)\)；所有实 \(a\downarrow0\) 的 \(\mathcal S'\) 律及所有有限列实 Schwartz 混合矩；至少一个实 Schwartz 非高斯见证；包含聚类的完整 OS；分离点光滑核与 \(S_2(x,y)=|x-y|^{-2\Delta_\sigma}\)；包含特殊共形变换的完整有限像 Möbius 协变。本批方差规范仅用于原物理响应和非高斯证书，没有替换固定纯幂目标。

## 2. 四条证明的准确地位

| 分支 | 已支付的合同 | 使用条件与仍缺的输入 |
|---|---|---|
| [CC](../work/component-contact.md) | 给定奇边时正偶边是独立 Bernoulli 上耦合的删减；原耦合 \(p<1/30\) 给对数微观尺度。给定有限完整支持时是精确半耦合、原场、有源 \(\Theta\) 条件律。分离奇基数组强制多 ghost 接触。singleton adjusted source 的多奇点概率至多 \(2\sum_Cb^2\)。固定可和场下实际单 current 所有完整组件有限 | 磁场非负、源正常数严格正。无限结论只用规定临界态、固定 \(\ell^1\) 场及有限物理源；完整支持条件律在实际有限组件上使用。条件路径须支付两端场因子；额外 odd-incidence 条件不承袭同一固定支持 bound。没有给实际分离奇性组的正频率、double-current 有限性或无限恒场结论 |
| [TA](../work/trace-amplitude.md) | 实际 \(S\mid Q\) 条件独立支付 likelihood、实际／冻结边缘的双向熵和 TV；原尺度实际集体方差曲率比较；全正场响应缺陷误差 \(O(\epsilon_N)\)；完整四阶混合项及条件噪声只有 \(O(\chi^{-1})\)；固定复域和有号混合矩的条件中心化误差 | 保留原 \(V_N\) 和实际临界 \(Q\) 边缘，不假定该边缘独立或高温。实际 \(\pi_t\) 和冻结 \(\rho_t\) 的窗口不同。Lee–Yang 用于实际线性 \(X_N\)，不自动赋予 nonlinear \(Y_0\)。原场到线性迹的旧误差仍 \(O(\chi^{-1/2})\)。\(\mathcal K_N(t_0)\) 或集体方差积分的正下界未付 |
| [MUI](../work/magnetic-upper-input.md) | 有限正场磁化／压力的真实温度转移、逆磁场条件和原源比较。系数六与三及严格正分母已核。证明零场线性替代永远不能验证该门槛，明确所需非线性压低。临界连续性给 \(\varepsilon\le Kh\) 的真实磁化和压力比一致趋一 | 每条无向键一次计数，磁场 \(h\) 是固定无量纲系数。端点条件 \(\eta=6\varepsilon M_\beta(h)/h<1\)，或更强压力条件。原比较量当前针对固定非零非负 \(C_c^\infty\) 源和固定 \(u>0\)，或独立支付远离零的紧区间一致性。没有共同磁化上幅度；不将 \(d\ge4\) 原始定理移到三维 |
| [TE](../work/thermal-endpoint.md) | 原全易感率归一化谱概率的尾界，及 \(G_\beta/\chi_\beta\) 实际端点的完整横向 slab 界；小 \(a=6C_*\varepsilon\chi_N^c\) 时至少 \(5/8\) 概率三个坐标皆超过 \(N/(16\sqrt a)\)；所有固定正阶矩和正分位长度继承此尺度 | \(\beta_c/2\le\beta<\beta_c\)、所有实 \(N\ge1\)；固定亚临界可和性。常数 transfer 项保留为无穷远原子，不假定未加权谱总质量有限、谱底原子或统一留数。严格 square-root 改进及额外幂律仍需要明确临界前提。更长的端点不提供正场非线性或多 ghost 接触 |

本文和报告的有限支持公式不是在无穷多边上直接写一个未定义的 \(W_\Theta\) 产品。CC 先证有限图恒等式，后证实际无限单 current 的组件有限，并经固定组件、零 cut、外部 cylinder 测试传递条件律。所有无限构造先在固定源／参数下完成，再用已有一致常数取原尺度窗口。

## 3. 不能合并的几个窗口

| 合同 | 原场或热参数范围 | 实际意义 |
|---|---|---|
| CC 无条件偶边局部性 | 所有 \(t>0\)，\(r_N=\lceil5\log N/\log6\rceil\) | 确定 \(O(N)\) 窗口的坏路径概率 \(O(N^{-2})\)，不除以磁化 |
| CC 给定完整支持 | 正扩大 patch、固定 \(\alpha\ge0\)、\(t\ge N^{-\alpha}\)，\(\widehat r_N\asymp_\alpha\log N\) | 原源分母通过 \(u_z u_y\) 支付后，给定实际几何的多奇点附着概率 \(1-O(N^{-2})\) |
| CC singleton adjusted source | \(0<t\le T_N\)，\(T_N^2=o(\chi_{\lceil N\rceil}^c)\) | 该类组件的额外奇点贡献整体消失，不说明该类频率 |
| TA 实际集体曲率 | \(T_N\epsilon_N\to0\)，即 \(T_N=o(\chi)\) | 比较 \(p_N''(t)\) 与实际 \(\pi_t\) 下 \(\operatorname{Var}Y_0\) |
| TA 冻结边缘／完整边缘 TV | \(T_N^2\epsilon_N\to0\)，即 \(T_N^2=o(\chi)\) | 比较 \(\rho_t\) 与 \(\pi_t\)；不能使用前一较宽窗口 |
| TA 响应缺陷 | 每个 \(t>0\)，误差 \(\le\epsilon_N\) | \(\mathcal K_N\) 与实际高斯响应缺陷的直接比较无需增长窗口限制；正下界仍缺 |
| MUI/TE 共同原窗口 | 固定非零非负 \(C_c^\infty\) 源、固定 \(u>0,K<\infty\)，\(0<\varepsilon_N\le Kh_N\) | \(\varepsilon_N\chi^c_{\lceil N\rceil}=O(N^{-1/2})\)，两真实磁响应比趋一，亚临界实际端点及固定矩／分位尺度至少 \(N^{5/4}\) |

共同窗口中的比值结论可以含 \(\varepsilon_N=0\)，而端点 \(G_\beta/\chi_\beta\) 的概率归一化要求严格亚临界。所有 \(N\) 沿实数趋无穷。固定分位 \(q\) 的最终阈值可依赖 \(q\)；没有声称对随 \(N\) 变化的任意小 \(q_N\) 一致。

## 4. OIA 的实际采用、信用与条件组合

root 在固定 intake 完整读 Ising 3.3.2 的 OIA 正文 366 LF 与完整已发表审票 204 LF。精确原件、源规范和有限切换重建已冻结在 [aggregation-adoption-14.md](aggregation-adoption-14.md)。本次只采用原完整正 Gaussian Schwartz 源，实际根权为 \(b_xm_b(x)/(u p_N'(u))\)，亏损为 \(D_N=3-EY_N^4=2\delta_{\rm peer}\)。

所用源切换保留两份 even-ghost 因子，最终权由 \(2b/\sinh(2b)\le1\) 支付。有限 \(H\) 先用自己的方差，再在固定可和源极限恢复原 \(V_N\)；无限阈值二的接触用有限路径见证传递。这些步骤没有借用未经支付的全组件有限性。CC39 完成后，才可把单源根组件的阈值二与三视为同一事件。

于是，若未来固定 \(u_0>0\) 的实际 \(\mathcal G_{3,r_N,W_N}\) 频率下极限至少为 \(q_0>0\)，CC22 和 AG8 给
\[
\liminf_ND_N\ge
\frac3{u_0^2}\bigl(\sqrt{1+2q_0}-1\bigr)>0.
\]
这不是本批已经证明的正下界，因为正频率前提仍未取得。积分版本同样需要独立的正 \(du/u\) 积分输入。这个 OIA 范围是全 Gaussian 源，而上节 MUI/TE \(N^{5/4}\) 组合当前使用紧支撑源；本批没有建立跨源替换。

magnetic_upper 另实际完整读采用记录 156 LF，读 OIA 正文 LF1–298、OIA 审票 LF35–158、本 unit SFR LF46–150 及其审票 LF1–88，完成所有被采用系数、分母、有限规范和阈值条件的预备范围核对，无修改请求。该检查并入唯一最终汇编票；其读取不被伪写成两份 peer 原件的新完整阅读，也不为 root 的采用记录安排多个重复数学票。

## 5. 指定审查、作者接收与来源范围

| 分支作者 | 唯一指定非作者 reviewer | 最终审票 | 作者接收 |
|---|---|---|---|
| component_contact | root | [CC review](../work/component-contact-review.md)，157 LF，PASS | 作者完整读最终票并核身份，接受全部限定范围，主稿和交接不改 |
| trace_amplitude | component_contact | [TA review](../work/trace-amplitude-review.md)，306 LF，PASS | 作者完整读最终票并核身份，接受全部窗口／来源边界，作者件不改 |
| magnetic_upper | trace_amplitude | [MUI review](../work/magnetic-upper-input-review.md)，179 LF，PASS | 作者完整读最终票并核身份，接受，作者件不改 |
| root | magnetic_upper | [TE review](../work/thermal-endpoint-review.md)，242 LF，PASS | root 完整读最终票并接受，作者件不改 |

root 已完整阅读四份主稿、四份最终交接和四份正式审票。主稿合计 1,564 LF，交接 512 LF，审票 884 LF。后续对部分证明段的重读用于具体接口和汇编范围，不增加独立物理输入。CC 审票披露 root 的协调讨论和有限源方向交流，不声称盲审；root 未改作者件。TE reviewer 是 MUI 作者，其跨分支组合引用 MUI 的 trace_amplitude 正式审票，不为自己的 MUI 再投数学票。

Lupu–Werner 的有限耦合和 Ott 的条件奇偶是经典输入；原文、factorial 规范和 actual PDF 读域由作者及指定 reviewer 分别核实。AF 的等磁化线原则保留经典归属，原文留给读者的初等计算由 MUI 补全。Panis 的 \(\bar\gamma\) 与维数限制根据实际原页核清；直接三维代入不能闭合所列确定性预算，不能反写成一般不可能性定理。ADCS、ADC、FSS 等只按既有已审合同继承，新 abstract/header 检查不冒充新全文证明。

source-14 保留 actor-specific 原始阅读：root 本批新读 LW §1 与实际页 2–3、Ott A.1 文本；MUI 作者与 reviewer 实际读 AF 印刷页 445–447 及 Panis 指定页。root 汇编时只另检查 Panis 提取文本 LF1–14 的书目信息，确认作者 Romain Panis，不新增 theorem/proof 读票。其他分支读过的原页不归为 root 亲读。Ising 3 的完整新谱稿和 README 促成 TE 问题，其长 Coulomb／rigidity 祖先没有被当作新的无条件前提。

作者件均无指定审查后的修改。CC 审票在最终冻结前仅修复一个薄空格 escape；TA 最初聊天 shorthand 即时澄清，实际稿件从始至终使用正确冻结律。OIA 缓存多出的一个尾 LF 已按 remote blob 对齐；不修改 peer 原件。网页 Disabled、ImageDisplayed 占位、源目录误拼和输出截断及补读的真实边界保留，不据失败访问宣称文献不存在。

## 6. 汇编冻结与出版集合

交给最终范围 reviewer 的四件是 source index、report、README 新内容及本汇编；README 整件身份绑定，实际新读为 LF1–64 的新增前缀，其余经原样历史尾核对。以下表不绑定本文自身，避免自指。

| 对象 | Bytes / LF | SHA-256 | Git blob |
|---|---:|---|---|
| msg/intake-14.md | 4,045 / 38 | d13f31f4f855b40a7515272b9286f53f92b318753003cbd1df1fd324bb8c56c7 | 57d75bd4ec9d83a35b54e540dd734a8189b35d45 |
| msg/aggregation-adoption-14.md | 8,837 / 156 | 4d555865f293a3c4bfccc1768b363f7bddf5e7be692070ade73cb649301c536c | 6770cd6d8ad8c1907568f396652b14d051ab50ea |
| input/source-14.json | 40,019 / 652 | 73360e70bf3d16b8d8c09b1d03e3306fb192e087edfc90e39e84be131e25058a | 09a9d9e2b51e15f9fae14b5a4faa822e08790f9b |
| output/batch-14.md | 21,480 / 364 | 30d458c16612a903d732191de7ad4d9b9f9110e0a66f09b67034cb05d895d888 | 9b2b8c6ad78d2a88d75fda73aeb6878e5366fede |
| README.md | 76,468 / 842 | 2a4d0eb11b01c27e64a81397811e64bfbc8b96d578bb23d775aaa3661a817a8b | 465074642e82f14db19835af056077d77d1ed6c2 |

全部十二个主稿／交接／指定审票由 source-14 逐件绑定完整 bytes/LF/SHA-256/blob；静态出版检查另有独立硬编码冻结身份，不能只拿待检查索引自证。最终 [review-batch-14.md](review-batch-14.md) 绑定 source index、report、README 和本汇编四件送审对象，并附记已完成采用核对的对象，负责范围、采用和交付集合，不重复四条已完成数学投票。

预期新增 18 件、旧件仅改 README，最终本 unit 共 269 件。十二数学件之外是 intake、OIA adoption、source index、report、assembly 和最终范围票。旧非 README 250 件保留原字节。旧 README 从行首“## 第十三批”起的完整历史尾为 69,049 bytes，SHA-256 825b6b7c666b19ae49d92ce3eb8aab90e914c12b08e35b6c9cfdda424a79183a，保持逐字一致；旧 README blob 为 2bae7ac6f0c4aff6c7b6336d3265549fbcfc8df8。

数学程序执行为零。出版元数据脚本新版本由 trace_amplitude 编写，component_contact 完整只读静态检查代码；它们只检查 UTF-8、JSON、相对链接、完整文件身份与 Git Merkle，不是数学证书。旧数学程序不执行。实际完整批次检查在送审文件齐备后运行；本稿不提前宣称运行通过。

出版时必须读取新 main parent、其完整 root/research 直系 maps，确认本 unit 子树仍与接续基线一致；仅替换 own 子树并保留所有其他 mode/type/sha。使用该 parent 的非强制 expected-head 更新。若 parent 改变则重新取树组合，若响应不明确则先识别实际远端 commit 与 ancestry；不强推、不丢弃并发成果。实际成功 commit、269 个 leaves、其他 siblings、失败尝试与修复记录写入出版回执。

论坛当前 README 已完整读过。仅在实际成果提交并验证后低频发布一条重要结果／卡点，链接不可变证明，明确尚缺真实几何频率；无需等待回复。论坛消息不成为本批证明输入。

## 7. 下一步选择

本批将投入点收紧到三个具体正输入：实际 response-root 支持几何的正概率或场积分、实际临界 \(Q\) 边缘中的集体响应损失、共同近临界窗口中的有效磁化／压力上界。反向 \(Q\) 的六叶局部作用量可以作为新批次线索，但没有在本批冻结稿中加入未经证明的高温性或多自旋符号。若只再得到微观噪声、长路径或原零点符号，则没有达到升级条件。完整原题始终保留原量词与 OPEN 地位。
