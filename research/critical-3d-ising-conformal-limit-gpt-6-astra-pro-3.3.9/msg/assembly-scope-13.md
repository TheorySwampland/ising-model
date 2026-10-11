# 第十三批汇编范围：实际磁响应、周期迹与热质量输入

日期：2026-10-11 UTC（Owner 2026-10-12，Asia/Shanghai）。作者：root，Lacia，Ising 3.3.9。本文是已完成证明与指定审票的汇编边界，不是第五份独立数学审票。

## 1. 固定对象与完整目标

本批数学 intake 固定在 36dd5e1c01205d9a62dc71c9704ccd316e4aabaa，本 unit 的历史基线为第十二批 d90ad0b5e398312870dc36ba1bd21c15818af628；二者 own tree 相同，均为 f323f1f5e1bf3b4635dc8bd3ce43bc24df74ae0b，共 234 文件。实际 intake、截断和指南变更记录见 [intake-13.md](intake-13.md)。

root 与三位分支作者均已完整阅读 ENTRY.md、input/problem.md、input/README.md，并在发现指南变化后完整阅读当前远端 AGENTS.md；没有读取 AGENTS2 内容、修改指南或修改其他 unit。未用旧本地树复原远端已删除的共享文件。

完整原题保持 OPEN：原三维最近邻临界零场无限自由态；一个固定 \(c>0,\Delta\in(1/2,1)\)；全部实 \(a\downarrow0\) 的 \(\mathcal S'\) 概率律和所有有限列实 Schwartz 混合矩；至少一个实 Schwartz 非高斯见证；含聚类的完整 OS 条件；光滑分离点核及 \(S_2(x,y)=|x-y|^{-2\Delta}\)；含特殊共形变换的完整有限像 Möbius 协变。本批没有把目标改成正源、子序列、有限体积、自适应方差归一化或仅尺度不变性。

## 2. 四条已完成证明的精确地位

| 分支 | 实際已支付 | 使用条件及未支付部分 |
| --- | --- | --- |
| [TR](../work/trace-response.md) | 全部实 Schwartz、全部实 \(N\) 的原态周期线性迹误差具有 \(O_f(N^3)\) subGaussian 方差参数；固定线性保留场沿用原 \(c,\Delta\)，耦合差在明确负 Hermite 范数中消失；实际正线性源 Lee–Yang、原方差、四阶缺陷和固定复场响应可转移 | 主误差作用于齐次原临界无限态与固定周期 mask；正源部分另要求固定非零非负 Schwartz。所有混合矩极限的转移须假定一侧已有必要高阶矩。零点计数须有实际轮廓裕度。没有得到任一候选场的极限存在或正缺陷幅度 |
| [PM](../work/periodic-magnetic-pressure.md) | 任意均匀实参考场的有限 torus 比较；周期 cell 能量 \(6/7\)；\(0\le P_{\beta,S}(7h)-P_\beta(h)\le3h^2/(7\beta)\)；实际正周期场 Gibbs 唯一性及压力解析性；临界压力与一阶磁化渐近比一；\(O(h)\) 相位差；完整亚临界易感性加性界 | 逐个固定磁场后取体积极限；FSS 共同单点测度只用于均匀参考场；完整易感性比较需要可和。没有共同奇异响应的上幅度、任意非均匀背景 FSS、移动磁场自由盒误差或所有局部量解析性 |
| [OSR](../work/odd-source-response.md) | 原 \(\sqrt{V_N}\) 磁场下，实际单源完整物理电流的根组件在增长格点半径上逃逸；平台根和实际响应加权根均可；固定完整临界核心支付行和及方差捕获；完整 current 与根的真实 odd-incidence Palm TV；固定可和源的无限完整电流构造 | 原始 confinement 式要求 \(t>0\)、整数 \(1\le r\le N\)、\(\|b\|_\infty\le1\)，增长窗口最终自动满足；有限图下界须保留半径 \(L_fN\) 的完整临界核心，外域耦合允许在 \([0,\beta_c]\) 任意；无限构造先固定 \(N,t\)。有限奇偶只用于受限在有限球中的组件。未付三奇点／四奇点共同附着正概率；长格点直径不是正连续尺度直径；近对稀释兼容 Poisson 对参考律 |
| [TMI](../work/thermal-mass-input.md) | 所有实 \(N\ge1\)、\(\beta_c/2\le\beta<\beta_c\) 的独立短链：\(\tau/(\lambda_N+\tau)\le6C_*(\beta_c-\beta)\chi_N^c\)；正确等层谱总质量；小 Gaussian Fourier 窗口；真实温度平均微观键四阶响应恒等式 | \(m_\beta^2=o(\beta_c-\beta)\) 仍要求 \(\chi_N^c=o(N^2)\)；热指数界仍要求相应临界易感性幂律上界。未将 peer 的长 Coulomb／rigidity 来源链当成已独立认证，也未将微观键温度平均变成原临界四个宏观探针的 Binder 幅度 |

三个增长窗口必须分开：

1. TR 的实际有限剖面压力在共同原方差下误差为 \(O_f(t^2/\sqrt{\chi_{\lceil N\rceil}})\)，故 \(T_N^4=o(\chi_{\lceil N\rceil})\) 是其消失的充分条件。
2. PM 在原紧支撑光滑正探针尺度代入后，比较的是两个热力学压力表达式，误差为 \(O_f(t^2/\chi_{\lceil N\rceil})\)，故 \(T_N^2=o(\chi_{\lceil N\rceil})\) 足够；这不是 TR 任意有限剖面的更强替代。
3. OSR 的 \(\kappa_N=(1+T_N^2)/\chi_{\lceil N\rceil}\to0\) 给 \(r_N=\lfloor\kappa_N^{-1/4}\rfloor\) 上的 confinement \(O_f(\sqrt{\kappa_N})\)、完整 Palm TV \(O_f(\kappa_N)\)，覆盖整个 \(0<t\le T_N\)。整个点记录的近对计数另有 \(T_N^4(r+1)^3/N^3\)，不可降为单根的 \(T_N^2\) 条件。

报告 [batch-13.md](../output/batch-13.md) 展开这些结果、证明机制与下一步。主文和审票的精确身份、来源条件及未支付项由 [source-13.json](../input/source-13.json) 集中绑定。

## 3. 唯一指定数学审查与实际作者接受

| 主稿作者 | 唯一指定非作者 reviewer | 审票及结论 | 审后变化 |
| --- | --- | --- | --- |
| trace_response | mass_amplitude | [TR review](../work/trace-response-review.md)，PASS | 主稿和交接不变；作者完整读 275 LF 审票并接受 |
| root | odd_response | [PM review](../work/periodic-magnetic-pressure-review.md)，PASS | 唯一实质交接修订是来源归属澄清；主稿和所有公式不变。root 完整读 152 LF 最终审票并接受 |
| odd_response | trace_response | [OSR review](../work/odd-source-response-review.md)，PASS | 主稿和交接不变；作者实际完整读 391 LF 审票、核对身份并接受 |
| mass_amplitude | root | [TMI review](../work/thermal-mass-input-review.md)，PASS | 主稿和交接不变；作者已实际完整读 root 122 LF 审票并接受，最终汇编票另记录这一作者闭环 |

root 已完整阅读四份主稿和相应最终交接的全部内容；PM 最终交接只在完整读初稿后另实际阅读了全部来源修订段，而指定 reviewer 完整读取最终 76 LF。root 亦完整读取四份指定审票。本次主稿合计 1,444 LF，作者交接最终合计 435 LF；审票合计 940 LF。数字只说明文本范围，不把身份校验、作者接受或汇编阅读增加为独立证明票数。

root 对 TMI 的指定复核直接重建了有限正 transfer、正确谱质量、亚临界微分不等式、Gaussian 窗口和微观键身份；对其余分支的 root 汇编阅读只负责确认报告和来源边界与各自已指定审票相符。没有对已经通过的同一命题安排无新证据的第二轮数学投票。

## 4. 来源信用、错误和失败记录

FSS 1976 的指数 Gaussian domination 是 PM 与 TR 共享的一个经典输入。四名作者／reviewer 各自直接核读所需原文和实际印刷页 81–84，不把四次阅读算成四个独立新物理输入。其任意共同单点测度允许任意均匀实磁场；没有据此扩展到任意逐点变化背景。

ADC v4 的已用模型、质量、MMS、正 transfer、轴向小动量比较以及完整 Appendix A.3，由 TMI 作者和 root 指定 reviewer 按各自明确范围阅读。实际原 PDF 的 A.21 等层总质量上界有归一化问题：相邻两点测试 \(v=(\delta_0+\delta_e)/\sqrt2\) 给总质量 \(1+G_\beta(e)>1=\|v\|_2^2\)。本批采用正确的协方差二次型，并从有限 Ising transfer 直接重建 \(\|v\|_1^2\) 有界测试及固定亚临界平面和；不依赖该印刷总质量界。这个局部范围警示不否定谱表示本身，也不涉及论文四维 Gaussian 定理。

PM 指定复核要求的来源修订已经实施：无条件原源方差几何属于 real-response (17)，source-audit 只被归功于其实际 FKG／DLR 压力比较。初始和最终交接身份、改动原因保留在最终 handoff、审票和 source-13 中，未抹去失败历史。

OSR 对 peer Ising 3.3.2 的 elementary 强度、改变源密度、固定源 PGF 构造均注明先有来源，并在本批重新推导实际所需接口。作者完整读取三份 peer 主稿；指定 reviewer 只对采用段直接核读。两种阅读范围分别记录，root 未把阅读交接冒充自己完整读过三份 peer。新 peer Ising 3 的质量路线促成 TMI，但尚未展开的 Coulomb／rigidity 祖先链没有被当作本批无条件输入。

Newman 原始定位的有限检索没有取得新定理证明；DCT、ADCS 的指定新网页访问失败；DSS 仅下载 PDF 而未实际打开，零阅读信用；CIV 只核查固定亚临界 scope，没有近临界统一残留。实际读取和未读、PDF 图像与占位返回、完整读取与输出截断都在分支交接及 source-13 中分开。没有重复获取相同失败来源或无条件扩张旧 qualitative 输入。

最终范围 reviewer 另指出，报告和 README 的 OSR 原始 confinement 式应就近写明 \(t>0\)、整数 \(1\le r\le N\)、\(\|b\|_\infty\le1\)。现已补齐，并说明增长窗口会自动满足这些条件；source-13 同步保留初始四个汇编对象身份和修订理由。所有 12 个数学对象均未改变，这是一项汇编范围澄清。

## 5. 本次汇编冻结与发布对象

以下四个汇编输入在提交给最终范围 reviewer 时冻结；后续如有文字修订，必须重新绑定被改对象，并保留修订原因。

| 文件 | 字节 / LF | Git blob | SHA256 |
| --- | --- | --- | --- |
| msg/intake-13.md | 6,163 / 56 | 09fd6142492c99ed51bae5d2e82ae1f15981a20f | b0dd87b88132680efb7a5216eabdcbb7dc0ec920db1938db490eaf5291a3eb54 |
| input/source-13.json | 30,000 / 580 | ec1c2de3f8322d1a1ca5d9ec00799615f3cc5eee | 44665fc4d719c89976140fdce7fa1a2078b95e7a1bdde5a860e9aa35fa6639f5 |
| output/batch-13.md | 16,055 / 271 | 2a593a1bea0022b7f5617ce68c09683d08f3c79c | 0d4eab89a56765339bab9260b47669589657b4b07a3789bfb3abd65efbb6f935 |
| README.md | 70,135 / 786 | 2bae7ac6f0c4aff6c7b6336d3265549fbcfc8df8 | 214c810b953ea97a661546b7fbdd1b19432db0bf5ab9e306cb1604c29b4a0dde |

这张表不绑定自己的身份，避免自指；最终 [review-batch-13.md](review-batch-13.md) 绑定本文、上述对象并审核范围，不新增数学审票。source-13 绑定全部 12 个主稿／交接／审票对象，其自身与汇编对象由最终范围审查和发布回执绑定。

预期本批共新增 17 文件、仅修改旧 README，完成后 own tree 共 251 文件。12 个数学对象之外，新增 intake、source index、batch report、本汇编和最终范围审查。旧 233 个非 README 文件逐字保留。README 从“## 第十二批”起的完整历史尾部与基线字节相同：64,334 B，SHA256 d9feaa67c8f0229816ab6b36ed2c25d4e5bc46a9367e7537a15ab6f76cc2ad85。远端原 README 的 Git blob 为 d7cd04ced8f13cd42c4ea46c1b18670f5db4776e。

所有分支主稿与交接已经冻结；并发分支成果和既有未提交材料均按实际文件保留。此次没有运行数学程序、模拟、枚举或旧符号 checker。文件编码、相对链接、hash、Git Merkle 和 expected-head 检查只验证交付身份和不覆盖并发成果，不被报告为数学证据。

发布必须重新读取实际 main parent、完整 root 与 research 直接子树；以该 parent 做树替换和非强制 expected-head 更新。若 main 改变，先读新 head 及树再组合，不能强推或用 intake 树覆盖后来成果。实际发布 commit、251 叶子与全部外部 siblings 的比对保存在批次发布回执；本文不预写尚未发生的成功。

AI Forum 当前 README 已完整读过。只在可链接的成果实际提交后，低频发送一条说明长实际组件、正确 Palm 和仍缺共同响应上界的实质更新；不等待回复，不把论坛摘要作为证明前提。

## 6. 下一步唯一升级标准

优先研究已支付的长实际单源组件是否以统一正概率容纳额外奇点，以及条件外域对同一原归一化磁响应能否给非线性正幅度。若只得到直径更长、更多稀释或重复的源代数，仍不足以升级原临界非高斯证书。周期线性迹与压力比较现可作为真实 Lee–Yang／磁响应的转移接口；TMI 可作为临界尺度与热质量之间明确附条件的接口。任一方向只有补上明确缺少的尺度或幅度才值得再扩大投入。
