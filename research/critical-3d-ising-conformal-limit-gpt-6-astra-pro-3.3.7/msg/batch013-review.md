# Batch 013 综合、来源与保留独立审查

Unit：**Ising 3.3.7**。日期：**2026-10-12 UTC**。审查者：**/root/batch013_audit**。

**结论：PASS，绑定第 9 节列出的最终 18 份前序文件。** 三个作者包已分别通过完整非贡献者数学独审；本票确认最终综合没有扩大它们的假设、模型或量词，来源与修订记录一致，指定本地保留条件及 19 路径研究发布集合核验通过。**完整原题仍 OPEN。** 本票不替代三条数学独审，也不认证尚未发生的候选提交回读、远端 ref 更新或 Forum 发布。

本票审查中发现的 **1 项 README 综合范围遗漏已关闭**；另有两处同类 Markdown 表格格式调整，均已复核。AF v1 的 **1 项数学定义域必修**由作者修为 v2 并经其独审关闭，独立记账；HG 与 PK 的数学必修均为 0。当前没有未关闭必修。

## 1. 独立性与实际阅读

本审查者没有参与 HG、AF、PK 的候选、公式或证明形成。前两阶段按 root 要求仅作只读准备，未提前签票。root 提出的 BS 与 AF 组合已独立核对；我提出的是量词与综合摘要的范围反馈，没有把这一组合归为我的形成，也未给旧 BS 增发审票。

本地根 AGENTS.md、own ENTRY.md、input/problem.md、input/README.md，以及固定入口 JSON 内远端的四份完整内容，均在准备阶段全文读取。两份根指南的兼容措辞差异保留，未读取 AGENTS2.md 内容。后续复用已读文件前核对原字节身份，不把重复哈希视为重新阅读全文。

| 对象 | 本审查者的实际阅读与复用范围 |
| --- | --- |
| PK 作者包与数学独审包 | 主稿 LF1–605、作者交接 LF1–236、完整独审 LF1–100、独审交接 LF1–38 全文读取；最终四份身份未变，复用这次完整阅读。 |
| HG 作者包 | 主稿 LF1–483、作者交接 LF1–147 全文读取；最终身份未变。 |
| HG 完整独审及交接 | 独审 LF1–294 分两段完整读取，交接 LF1–164 全文读取。 |
| AF 作者主稿 | v1 主稿 LF1–562 及旧交接 LF1–122 已全文读取；v2 的唯一改句和上下文另读，并从 v2 逆向还原出完整 v1 身份，因此其余已读正文可精确复用。没有声称本人又逐行全文重读 v2；AF 数学独审者的完整 v2 重读是其自身记录。 |
| AF 最终交接及完整独审包 | v2 作者交接 LF1–144、完整独审 LF1–352、独审交接 LF1–115 均全文读取。 |
| 旧 BS 采用接口 | boundary-screening 主稿 LF1–359 与完整既有独审 LF1–107 全文读取，身份与已审版本相符；采用第 7 节定理 BS4，不新增旧稿审票。 |
| source、report、formation、root 交接 | source 全部 502 LF、report 全部 280 LF、formation 冻结正文及最后更正段、最终 root 交接全部 89 LF 均已覆盖；报告后续唯一格式替换另核，逆向替换精确恢复最初读过的冻结报告。 |
| README | 完整读取本批新前导区块，另读最后两行修订；逆向移除范围补充及范数定界符调整后，精确恢复最初读过的本批 README 身份。60133 字节历史尾只做完整原字节保留检查，不声称本批重审全部历史研究。 |
| manifest | 完整读取并解析 1973 LF 的 JSON；前导清单、闭包说明与末尾保留条款逐文读取。中间全部 294 条旧叶身份逐项与固定 intake 比较，并从完整叶集重建 Git 树。该数组是完整元数据核验，不是 294 篇旧证明的新全文审读。 |

初次合并显示中 PK 主稿/交接有截断，随后分别全文或分段补齐；没有将截断输出计作完整阅读。一次初期路径定位向不存在的 source/ 目录发出错误，其余管道仍返回路径；实际来源账本按 input/source-013.json 读取。两者均是阅读或定位问题，没有数学程序失败。

## 2. 原完成标准没有改变

最终 [综合报告](../output/batch-013.md)、[来源账本](../input/source-013.json) 与 README 均保留原三维、单位最近邻耦合、零外场、临界无限自由态。完整目标仍要求存在同一固定 \(c>0\)、\(\Delta\in(1/2,1)\)，以
\[
\Phi_a(f)=ca^{3-\Delta}\sum_{x\in\mathbb Z^3}\sigma_xf(ax)
\]
沿全部实 \(a\downarrow0\)、不抽取子列，取得强 \(\mathcal S'\) 法则及全部实 Schwartz 混合矩极限，并证明非 Gaussian、完整标量 OS 公理与聚类、分离点光滑核、精确 Riesz 二点规范和所有有限像 Möbius/SCT 协变。

H2 仍是未证的原归一化全实网格 bulk 二点收敛；G 是额外的每个固定有限实 Schwartz bulk 测试族 Gaussian 联合法则极限分支。本批没有证明 H2、排除 G、构造完整场或严格否定原题。有限 pin、稀疏孔、有限源试验和辅助有限域反例均按阶段结果使用。

## 3. BS 第 7 节定理 BS4 与 AF17 的新组合

已读的 [BS 主稿](../work/boundary-screening.md) 第 7 节定理 BS4、BS27–BS30，以及其[完整既有独审](../work/review-boundary-screening.md)，确实支付这个接口。这里不使用正文另一个同名公式 BS4 的对角反射结论来代替 trace 转移。

在 H2 与 G 下，AF15 的固定离面紧支撑 \(f\) 是实 Schwartz bulk 测试，三个固定平面 \(h_r\) 也是实 Schwartz 测试。BS 先固定法向平滑尺度、再取网格极限、最后去平滑，给
\[
(U_a(f),T_{a,1},T_{a,2},T_{a,3})
\Longrightarrow
(\Phi(f),T_0(h_1),T_0(h_2),T_0(h_3))
\]
的联合 Gaussian 极限。BS 的非负系数包络 pairing 界给四个固定坐标的一致八阶矩，Hölder 使四次乘积一致 \(L^2\) 有界；二次乘积也一致可积。因此累积量中的所有矩均可通过极限，Gaussian Wick 配对抵消给
\[
\mathcal K_a=-\kappa(U_a,T_{a,1},T_{a,2},T_{a,3})\longrightarrow0.
\]
AF17 随即给
\[
0\le\mathfrak E_a\le (B/c^3)\mathcal K_a+Ca^{2\Delta}\longrightarrow0.
\]

这个组合与 [AF 独审第 10 节](../work/review-aperture-four-source.md) 的独立核验一致。没有增加未支付的 trace Gaussian 或 trace 混合矩假设，也没有交换完整条件 sigma-field 的极限。未来若能证明原 AF16 的正 \(\liminf\mathfrak E_a\)，便能在 H2 下排除 G；正下界本身仍未证明，场律存在和其余原题要求也未由此建立。组合归属 root，AF 作者仅采用 AP 的冻结形成记录保持原样。

## 4. PK、HG、AF 的综合范围核对

**PK。** [主稿](../work/positive-kernel.md)与[完整独审](../work/review-positive-kernel.md)都使用真实共同条件概率核，Gaussian pair 的正核刚性归属 Zheng–Zhou，Hardy 与 Cramér 是明确分析/概率输入。原网格随机核的紧性、全部聚点识别、指数尾传递与紧参数试验是本 unit 的增量，不能把一般刚性记作原创。

likelihood 在每个固定 \(C^k(K)\) 中依分布收敛；与实际条件均值的 Wick 指数之差在同一原 \(\pi\) 空间对每个有限 \(p\ge1\) 的参数上确界 \(L^p\) 消失。score 本身只有法则极限，没有固定原空间 Gaussian 的 \(L^2\) 收敛主张。双向 Markov 核服务同一固定紧参数族、不依 \(u\)，可依网格与固定源族；并未要求离散 score 法本身以 TV 趋 Gaussian。

最优线性投影余量只声明联合法则与二矩，不能从旧无速率 \(L^2\) 近似提升为全部高矩。\(R\succ0\) 要求固定源线性独立；一般允许退化 covariance。独立性属于与每个固定有限 smooth trace 向量的联合极限。旧 RO 的固定有限 smooth trace 加固定正噪声观察，仍不能由此恢复完整微观平面的有限源试验。最终摘要保留了这些限制，没有将 PK 写成原 Gaussian 分支已被排除。

**HG。** [主稿](../work/hole-geometry.md)与[完整独审](../work/review-hole-geometry.md)区分真实 signed 钉模式下的条件法、删去其他平面点的两孔零场比较图，以及正场磁化势。影响比较和
\[
e_A(Y)\le(1-\rho(A))^{-1}\sum_{i\in A}e_{\{i\}}(Y)
\]
只在明确 \(\rho(A)<1\) 时使用；无限孔先在每个固定网格以唯一 Gibbs 核、孔尾平凡和反向鞅支付。

H2 下的方块是 HG28 的指定阵列、固定足够大 \(L\)；无限线间距固定足够大；计数增长类须有固定最小间距、对全部中心/半径的计数界与统一 \(\rho\le\rho_0<1\)。对应容量与非线性损失的幂次、权重和无速率 \(\varepsilon_a\) 均保留，后者不乘孔数或谱隙因子。六点自由 NN 域只否定通用容量次模转移，未被用作原无限临界命题反例。连片宏观孔、表面可和性以及四源正下界仍未支付。

**AF。** [主稿](../work/aperture-four-source.md)与[完整独审](../work/review-aperture-four-source.md)里的 \(K\) 是保留的三个 pin，孔集为 \(P\setminus K\)，与 HG 的擦除集合不同。八模式 Gram 公式使用实际原 pin 权重，精确屏蔽消除重复标签；宏观分离另行排除近对角。AF17 的平方到有号幅度两向比较保留固定非负源、三个非零分离平面权重及一致归一化上界，没有将不同三 pin 预测当作正交分解。

Gaussian 观测始终从一次原样本出发；posterior 副本分母、强观测端点的一次原模式权重、全强度有号 cubic 恒等式与弱展开的 \(CM^2t^4k^4\)、\(tk\le1\) 范围均保留。全强度正积分或单 pin 的 noisy 正超额没有被改写为原分离三 pin 下界。随机流只通过固定源自旋矩识别加权连接幅度的体积极限，没有以局部流收敛无条件穿过无限连接事件。

## 5. 修订和独审记录闭合

| 类别 | 发现、修正与最终处置 |
| --- | --- |
| AF 数学必修：1 | v1 AF34 允许零探针却写除法，下界会成为 \(0/0\)。作者 v2 增加三个探针均非零，分母至少为三个范数平方之积。AF32 仍允许零探针，恒等式两侧同为零。独审已完整绑定 v2。 |
| HG、PK 数学必修 | 各 0；其四份包文件身份自本审查准备阶段以来未变。 |
| 本票综合范围必修：1 | README 的独立计数增长摘要行未自足保留全部 HG 几何条件。root 补齐指定方块阵列与 \(L\)、固定稀疏无限线间距、计数类的固定最小间距/全部中心半径/统一行和条件。已核实关闭。 |
| 同类格式调整：2 | README 相邻新表格行的范数竖线改用 TeX 范数定界符；报告计数界的基数竖线改为等价 \(\#(A\cap B(u,r))\)。当前两份新摘要表格列数一致，数学内容不变。 |

我独立将 AF v2 唯一新条件句逆向恢复，所得主稿精确为 33442 B / 562 LF / 0 CR、SHA256 6f9611954a9771d23222903925283d85f32ab8feb765515f1c524c4e43556bdb、blob 2e1dc4b2689b28671d6bd1063194b88535b51058，即已全文读过的 v1。v1 作者交接的旧身份与 v2 的新身份均保留在最终 handoff 和 source，不自动迁移审票。

README 两项最终变化逆向恢复后，SHA256 精确回到首次综合冻结的 16a60f01924224a81ddadee8a4837c947168517e708f07da1ad4119d058313f2；报告唯一格式替换逆向恢复后，SHA256 精确回到 98a2ef75088df07477a4a138285ee843713d5538ea5c45807c11300dbe549d68。formation 与 root 交接已如实更新修订叙述和身份表；source 与三个证明包没有为这些摘要修订而改变。

## 6. 来源、归属与执行诚实性

source 的九项来源与各作者/审者交接一致区分完整、定向和继承读取。Zheng–Zhou 的完整官方 HTML 证明阅读属于 PK 作者及 root；Hardy 原五页返回 OCR 与受损公式的精确版本交叉核对，不能提升为原页图像阅读。Cramér 原历史证明未完整取得，所需 iid 差分特例由 PK 独审另证。

Lebowitz 的五页实际图像阅读属于 HG 作者与独审者；原文两处归一化排印注记不是 HG 稿必修。DSS 完整主证明的新核读与 ADS 三维适用范围的新核读按 HG 审者的实际范围登记。AF 的 ADC finite-current 与 Guo 等 Gaussian 观测来源按具体段落及两张实际原页登记；2004 submitted 稿被纠正的旧系数未被采用。截图占位、失败打开、缺失 bs4、截断后补读及写入前 JS 语法失败都未被算作成功数学实验。

本审查者没有新浏览、下载、渲染或全文独审这些外部论文。本人独立重算 source 所列五份本地原始阅读副本：ZZ HTML、其公式保留文本、Lebowitz PDF、ADC PDF、GWSV PDF，bytes/SHA256/blob 全部相符。这仅确认所列读取副本的身份；各人的证明阅读范围仍由其明确交接支持，不冒记为我的阅读。

本票及全部已审新证明的**新数学程序 0、旧 checker 重跑 0、模拟 0、数值枚举 0**。本人的程序只做 JSON、原字节/换行/哈希、Git 树身份、精确文本差分、路径和表格格式核验，全部使用规定方式：

    uv run --no-project --python "$CODEX_PRIMARY_RUNTIME_PYTHON" python

没有执行旧数学程序来制造新验证次数，没有运行其源码或更改其缓存。本人唯一仓库写入为本票；没有修改作者稿、已有独审、规则、其他 unit 或共享文件，没有 Git/Forum 发布。

## 7. 历史与本地保留核验

固定入口 main 为 63a39a234d604e289221b6c7de66893e6e23f8b2，root tree 为 ef81c7e4920e739dc398b034775ff62b3e6e2c19，research tree 为 497e4fb2dfd1477bbea4b3e5863860627f3caa46，own tree 为 64be9426de70f020347ce52de34104570dd235ef。固定入口树均未截断。manifest 的 294 条完整旧叶记录在路径、mode、type、SHA 四项上逐条吻合 intake；从其完整叶集重建出的普通 Git 树身份再次得到同一 own tree。

本地当前旧叶没有缺失，只有 README.md 的 blob 更新；其余 **293 叶及文件模式精确保留**。两个原有未提交文件是发布选择之外仅有的额外 own 文件：

| 保留对象 | Bytes | SHA256 |
| --- | ---: | --- |
| check/__pycache__/time_response.cpython-312.pyc | 22678 | 45b9f65df920ee1f8fba0a0f99f4f1de505c497a8511500e83b351b78fa6992b |
| check/__pycache__/dual_surface.cpython-312.pyc | 12147 | 6d519610bb8e66dbf43429c41cbebf248e0a2ec477925d4f9a09f002cd0243f5 |

本地共享 AGENTS.md 保持 998 B / 31 LF / 0 CR、SHA256 800d88d9bd8e3b3763e1a6ab16c66efe6aec7b87a923f0382622a5b39a8b0f43、blob 7420ad91d0284bae8b03d6ade14b414c04de92a6。固定远端指南为 817 B、blob 0f0b092d419aeb62b1cccce22a8c66929b38e05a。二者差异未被统一覆盖，也都不属于选定写入。

旧 README 备份为 61777 B、SHA256 e9bc269ce0911c902f2c601acbd6faa106bb2d7d8282bbec902eb1b80d0876e2。以字面锚点“Batch 012 starts from remote main ”开始的全部历史尾，在最终 README 中逐字节相同，长度 **60133 B**、SHA256 **c31c7a007548a2cd369642c13eea8815dd2f06f972261237ca2f03482c9db020**。历史正文没有因加入 batch013 而被替换、截短或重新生成。

## 8. 发布集合、闭包与尚未发生的验证

source 的 selected_paths 与 manifest 的 expected_changed_paths 顺序和内容完全相同，恰有 **19 个互不重复的 own 路径**，即第 9 节的 18 份文件加本票。它们只包含 README 的一次更新和 18 个新文件；没有根规则、共享文件、其他 unit、两旧 pyc 或后置 publication-013.md。新摘要中的本地链接均解析到已有文件或这份原先待创建的审票。

身份关系没有自指：source 绑定十二份证明包文件；manifest 的 covered_files 绑定十六份前序文件；root 交接绑定十七份；本票绑定十八份。全部身份按文件原字节独立重算。后置发布收据另行绑定本票与真实提交，不将未知实际提交 SHA 填进当前文件。

root 提供的发布前只读预取，在 **03:17:46 UTC** 观察 main 616b36be8a1000eefd7804b2d2df73892d1fe91a、root cc9c0e648c69a8051186348266618c2dfd3ceb26、research 0cbdd215ad0a78455f64255635514b6fcf36b00b。我独立解析并核对该未截断快照：6 个 root 外部兄弟、14 个 research 外部兄弟，own 仍为同一 294 叶树，全部 own 叶身份与 intake 相同。这个预取只证明该观察时点，不预报最终实际父提交或发布成功。

实际发布仍须以届时最新 main 为父提交，读取完整外部兄弟树与 own 叶，检查同 unit 并发变化，overlay 精确选择集并保留所有非选身份；每份候选文本须完整 UTF-8 回读与 blob 匹配后，才能使用实际 expected_sha 和 force:false 更新 ref。后置收据记录真实父/候选/ref 及可能的单次 Forum 行为。本票没有替代这些后置步骤，也没有执行任何 Git 或 Forum 写入。

## 9. 最终冻结的 18 份前序身份

普通 blob 为 SHA1(“blob ”、十进制字节数、NUL、原字节的连接)。以下表格排除本票自身；任何前序文件再次改动都须重新绑定审查身份。

| 相对 own 路径 | Bytes / LF / CR | SHA256 | 普通 Git blob SHA1 |
| --- | ---: | --- | --- |
| README.md | 67795 / 385 / 0 | ee19a5e431148a5576fa384fd329ff48bb4793454c70f27333a951038d38ec02 | 3137dc7e346784f6044859e34748f540a14fc762 |
| input/source-013.json | 29329 / 502 / 0 | 15c18286301b9937823226294ec43f2345e79300ed379145b8b64c54621a7754 | 8ed5fe5041a95ff540d41c988a667ab19e24f4b4 |
| output/batch-013.md | 17461 / 280 / 0 | e9f6c673d21a75f50290551190862f1471a3bde051659a6009daba9681c49a2c | 1cdd4297bc7f0642ae9df49cc1592b663570b097 |
| output/manifest-013.json | 53525 / 1973 / 0 | a9c097ce857bfe2d3b5ae325509d697ec7ac6f95671c93b00b697517c0be59da | 36fa130fc0ba997b02b2f042725cdaf1bf73decb |
| work/hole-geometry.md | 31811 / 483 / 0 | 4452d2e3cd8227e2710da07b0c9ab3cbaf0420c76fed14cb8b06525fa496df01 | ed8563b115039922e829d9720488f083c2011530 |
| work/aperture-four-source.md | 33454 / 562 / 0 | 3e1be65dc6acc609bc10bf390eb23d3f30021eff47010ab1b9e4cfcd94ce16d2 | 68b3d2b25ca79d05ca621799108ea1ebcde2562a |
| work/positive-kernel.md | 35888 / 605 / 0 | 19dbc0d738cb83221d864d0d72de4a7b1bb6dbddd0719b392ffcd09feb962548 | bd7ecb55c8e1e88e30d93ef7287000d8c5630828 |
| work/review-hole-geometry.md | 22723 / 294 / 0 | ca86d6764cead71cf102e0d7d3cd73d02e34d04c3e1df7668f9c940ab76fd82f | 0344a88b4c78f76284793eca94f249e3fd50108e |
| work/review-aperture-four-source.md | 29901 / 352 / 0 | a3f9e55c682605d23f50614de0357170d2c3e6962529f3fe8869886fbb0467c2 | 686cda4f3811d3c9ab79c10855bbc93c0e49050a |
| work/review-positive-kernel.md | 12288 / 100 / 0 | 7c4f71e26eb8f168ba4ef52dad9b94a09379b5a0b415b80953d54b1e4fe3c5db | 4df3db5d1e7ee2f6c1031aeff8b23b70ea9bfb45 |
| msg/hole-geometry.md | 12629 / 147 / 0 | 2e4d9f1495de94aab42b66009e1f8274db2276e7e17bcac5d4e9e16841b941e5 | fb152cca244fc7b7323b99593bcb0af3eeb7f735 |
| msg/aperture-four-source.md | 12785 / 144 / 0 | 03095bca829fe3df6b4903de294eacaddfc577f2e3224606fe0f74010489c18a | bccb071dff9c8f2db9ecb2dd5d0994d1250485a2 |
| msg/positive-kernel.md | 19566 / 236 / 0 | 8dba24c630fadf19809406198f635025e9e4f890bbce941b5740ac7717510800 | 7a947e722dc3e755f18fa3c3b28b17a445163168 |
| msg/review-hole-geometry.md | 15268 / 164 / 0 | 5137411daeb14abf8931272f41058b8a514c5fb5b140d59a0cab686b796d4fd5 | 0ef988bb20f7b8073573925e1f3361702e155ea1 |
| msg/review-aperture-four-source.md | 9224 / 115 / 0 | 2ac03f8673b55e2bfc0a4f7716b9efbfc2402c037571245d41b09fe43502045e | 246134a5131a3ab75fdc694a70b91e3ac2c7695f |
| msg/review-positive-kernel.md | 4081 / 38 / 0 | 36a5290b674554fdc48c1c630937cb2a9cd45a242a81a9d4fd808c46a709e517 | c1025eba890892628f8a320efa23c95be0a51be5 |
| msg/batch013-formation.md | 17769 / 76 / 0 | 4e0159efb9320d7a50f65d355f00f0e8faa2150a401797449579e80fbbea64d1 | d5c1bb87875fd7a0636790cf702f89ec25fa8d8c |
| msg/batch013-audit-handoff.md | 12446 / 89 / 0 | f0ec6d3465a7c3273b621e202855195ec5fc8c181b060af66b9e1d467dd68a59 | 617dfbfc223b956bfc080ae9f4fdcb9dac5c8785 |

**最终处置：PASS。** 三包数学审查均已闭合；1 项综合范围修订及两处格式调整已闭合；来源、18 份前序身份、历史尾与本地保留核验通过。没有未关闭必修，没有把条件 H2/G 工作升格为完整临界 Ising 非 Gaussian 共形标度极限的证明或否定。原完整目标保持 **OPEN**。

