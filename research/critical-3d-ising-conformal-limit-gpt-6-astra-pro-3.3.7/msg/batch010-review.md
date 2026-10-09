# Batch 010 最终组装与来源独立审计

Unit：**Ising 3.3.7**。审计者：**/root/batch010_audit**。日期：2026-10-09 UTC。

**裁定：PASS，限于最终组装、来源范围、独立性归属和字节绑定。零项未解决的组装修订。** 五个作者包各有一次完整非贡献者数学 PASS；本审计不增加它们的第二张数学票，也不重新认证祖先证明。原三维临界 Ising 非 Gaussian 共形标度极限的完整联合题面仍 **OPEN**。

本票接受下面精确身份的 [最终报告](../output/batch-010.md)、[来源账本](../input/source-010.json)、[manifest](../output/manifest-010.json)、[形成记录](batch010-formation.md) 和 README 的本批更新。元数据核对完成于 **2026-10-09T13:10:43.589681+00:00**。实际 Git 父提交、更新和远端回读尚由后续发布收据记录；本票不是已经发布的声明。

## 1. 审计角色与实际阅读

本审计在五条新证明形成之后启动。没有参与 TG、TW、DP、BS、LS 的候选、证明或数学程序，没有给作者提供新的证明步骤。反馈只涉及汇总中的量词、来源目录及执行记录；root 对相应组装文件作了明示修订。审计者只创建本文件和临时元数据记录，不修改作者、数学审查、其他 unit、仓库指南、Git 或 Forum。

以下内容实际全文读完：

- 根 AGENTS.md、本 unit ENTRY.md、input/problem.md、input/README.md；没有读取 AGENTS2 内容。
- 五份作者交接 msg/thermal-geometry.md、thermal-window.md、deletion-prediction.md、boundary-screening.md、linear-screening.md。
- 五份完整数学主审 work/review-thermal-geometry.md、review-thermal-window.md、review-deletion-prediction.md、review-boundary-screening.md、review-linear-screening.md，以及它们的全部五份 msg 交接。
- 最终 output/batch-010.md 全文、最终 msg/batch010-formation.md 全文和 input/source-010.json 全部 764 LF。之前初稿的第一次合并输出发生截断；当时报告末段及 formation 已分别补读，最终冻结报告又独立完整读完，未把未见尾部算作完整读取。

主稿的直接范围核对如下；它们不被冒称为本审计的五份全文数学独审：

| 作者主稿 | 本审计实际阅读范围 | 用途 |
|---|---|---|
| work/thermal-geometry.md | LF1–84 | 原图、零场、逐项非负矩阵及行列式命题的模型合同 |
| work/thermal-window.md | LF1–158 | 一个原参考方差、真实有限温度密度、已采用边界接口和小扰动条件 |
| work/deletion-prediction.md | LF1–115 | 真删域、条件场、逐项 GHS、顺序协方差与随机孔洞范围 |
| work/boundary-screening.md | LF1–88 | H2、固定纯幂和全实网格量词、原平面迹及 MMS 适用对象 |
| work/linear-screening.md | LF1–64、333–483；其余仅标题/关键词定位 | 完整线性投影的源类，与严格余量、mollifier 顺序及 Gaussian 分支的较窄量词 |

README 最终本批内容 LF1–23 全部读完，并定位全部 batch010 新链接；旧历史只作方向阅读，不重新审其数学。README 的整文件身份仍纳入本票。

manifest 的 1705 LF 通过完整 JSON 解析审核：所有非重复叙述、路径、计数、排除项及发布方式实际显示并阅读，222 条纯基线身份与 28 条覆盖身份逐条机器比较。没有把机器读入身份表说成人工全文数学审查。两份新 checker 仅核程序字节、保存 JSON 的元数据/计数/源哈希和其完整数学审查的实际覆盖说明；本审计没有重读或执行 checker 数学源码，也不独立授予其有限计算证明票。

七份固定 3.3.9 快照只作版本、路径、内容字节和 Git blob 对照。本审计没有全文读它们的数学证明，亦没有重新打开外部论文。源账本所列的完整或局部原文读取属于明确署名的作者及数学审查者；本票检查其与已完整读完交接的一致性。Forum 的读取和未来发布动作同样属于 root 的操作记录，本审计没有独立访问该服务。

## 2. 五份数学票的归属与最终范围

| 包 | 形成贡献者 | 完整数学独审 | 本次组装保留的范围 |
|---|---|---|---|
| TG | thermal_geometry010 | [deletion_prediction010](../work/review-thermal-geometry.md) | 有限零场铁磁、对称逐项非负插入，保留不定矩阵；向上是逆温增大。配置似然的两倍参数和小性条件不省略。 |
| TW | root | [deletion_prediction010](../work/review-thermal-window.md) | 原无限临界态与同时增长的真实上侧自由盒；共同原方差规范。恢复固定纯幂时另需非零有限参考方差极限。 |
| DP | deletion_prediction010、root 的单点种子 | [thermal_geometry010](../work/review-deletion-prediction.md) | 真顺序删域与明确原 current/IIC 固定根对象；cube 反例只是否定逐项 Schur 比较。六邻点下界是微观结论。 |
| BS | boundary_screening010 | [root](../work/review-boundary-screening.md) | H2 明列未证。它支付点态/平面二阶转移；联合法则和全部固定混合矩另加 bulk 法则收敛。 |
| LS | boundary_screening010、root | [thermal_geometry010](../work/review-linear-screening.md) | H2 下全部微观线性平面预测的最优值；严格非线性余量限非零严格上半空间紧支撑光滑源。Gaussian 分支再加法则假设。 |

五份主审和对应交接均为实际完整记录，不是只有 PASS 标题。其当前字节全部与原冻结记录匹配。作者稿保留“待审”之类历史标题，由这些后来独立记录明确决定最终采用状态。

root 对 BS 的独立票不延伸到其共同形成的 LS；root 也不是 TW 或 DP 的独立审者。TG 与 TW 是两个命题各一票，同一个审者的两份记录不能计作 TW 的两票。A 在冻结自己的 TG 作者包后审 DP，再审 LS，实际交接保留了先后和未参与形成的说明。共同读到来源或共享固定数据不替代完整非贡献者证明审查。

## 3. 跨稿推论与量词核对

报告没有将五条接口拼成原题完成声明。以下界限在最终文本及源账本中一致：

1. **温度与体积。** TW 比较的是原临界场和 \(\beta_c+\delta_N\) 下同时增长的有限自由盒。一般误差式明确以充分大实 \(N\)、整数 \(R\ge4N\)、\(0\le\delta(R+1)^2\le\varepsilon_0\) 为条件。选择
   \[
   R_N=\left\lceil N(\delta_NN^2+N^{-1})^{-2/5}\right\rceil
   \]
   的全实尺度结论保留 \(\delta_NN^2\to0\)。没有把它换成先在每个上侧温度取无限体积的状态，也没有把平衡指数 \(1/5\) 称为临界指数。
2. **原规范。** 场比较使用同一原无限临界参考方差；同一固定 \(c,\Delta\) 的纯幂继承依赖被证明收敛一侧的非零有限参考方差。没有用按盒重新标准化的结论支付未知纯幂存在性。
3. **H2。** BS/LS 的精确 Riesz 二阶极限是原题未证的一部分，固定 \(c,\Delta\)、所有实网格与全部紧支撑实光滑测试对均保留。点态包络和临界谱密度只在此条件下使用；它们不是无条件证明出的三维指数。
4. **迹与 law。** H2 的二阶结论和另加 bulk law 后的 joint trace law 分开陈述。法向平滑先固定参数取网格极限，再去平滑；点常数也是逐个固定光滑源的网格极限之后才去 mollifier。没有任意 \(\varepsilon(a)\) 或未平滑点自旋的最优预测定理。
5. **最优值与非线性信息。** LS 的能量收敛适用于每个固定实 Schwartz bulk 源，包括跨平面的源；严格正余量和显式上半空间核有更窄的源条件。Gaussian 分支只推出与每个固定有限 smooth trace 向量的固定连续或多项式响应渐近正交；没有对网格依赖的 decoder 族取一致上确界，也没有通过它交换完整条件期望。严格正余量尚未转为原 bulk 四阶 cumulant 下界。
6. **删域与矩阵序。** DP 逐点展开始终用当前真实删后协方差。cube 反例是原 NN 自由诱导图上的逐项反例；未称一般 Loewner 或 inverse-M 反例。随机孔洞与 fixed-root IIC 的应用没有换成四个同时增长的宏观源，局部三次通道没有被提升为尺度一致非 Gaussian 幅度。

LS 审查所采用的原无限平面条件乘积，保留了固定网格先完成无限半空间 passage 的次序。新增来源目录准确列入 DSS 的有限 signed-field 比较，以及 ADS 原三维临界 plus 磁化消失的声明；ADS 的长篇证明没有被误称为本批全文重新独审。

## 4. 本审计发现及其最终处理

**三项组装或记录精度问题均已处理，没有修改已冻作者数学。**

- **DP 执行数。** 作者交接明确，正式 952 项程序之前总共三次探索调用，其中第三次就是单矩阵 Loewner 范围检查。冻结主审 §8 及交接 §5 的“三个……和另一次……”会误读成四次。审计者指出后，原 reviewer 明确确认。最终报告的 [编辑勘误](../output/batch-010.md#editorial-correction-for-the-preserved-dp-reviews) 和 source/manifest 中 DP-EXEC-COUNT 一致规定“三次，其中一次是该范围检查”。两个受影响 review 仍保持原身份；数学 PASS、正式 952 项及零 reviewer 运行均不变。没有重跑。
- **TW 小窗口。** 初版汇总公式的条件散在前后文。最终报告在 boxed 式前、README 结果行及源账本 TW scope 中直接列出 \(R\ge4N\) 和充分小 \(\delta(R+1)^2\)，不让固定高阶矩估计被脱离条件复用。
- **LS 正余量源类。** 最优值极限的全部 Schwartz 量词不能直接用于严格正余量。最终报告首段和 README 简介已明确非零、紧支撑、光滑、严格上半空间；正文原来正确的较窄条件保持不变。

旧 FK 大小偏置鞅、共同包络耦合、fractional Poisson 核及连续速率表示均保留已知来源，不计新发现。新的是明确写出的条件转移及最优微观投影上界，而不是重跑旧 Gaussian screening 计算。

外部来源的实际边界也保留：CJN 的失败或部分页面读取不被称为原论文全证读完；ADC 的 A.21 一般向量质量显示式被隔离，采用的是正确主文质量及已检查的亚临界结论；LUW 的版本差异不附会原因；GHS 的公式图像补读与其他检索失败留在交接。本票没有为这些祖先新增数学审查。

## 5. 元数据、执行数及并发保留

一次最终结构核对完成于上述时间，结果保存在 /tmp/ising337-batch010-audit-validation.json。使用 uv 指定 Python 运行时，仅作 JSON 解析、UTF-8 字节/LF/CR、SHA256、普通 Git blob 及本地链接比较，没有运行数学脚本、模拟或 Git 命令。

- manifest 的完整 222 条基线 mode/type/blob 与固定 intake 的完整 own-tree 一致，规范化身份摘要为 22e1041cefa9bdad6eb948777ef5b9634c5294dddfde0d59ebd182df49750701。
- 30 条选中路径全部在本 unit 内；其中 29 个新路径、唯一旧更新为 README.md。其余 221 个旧叶对象的本地 Git blob 均与基线一致。旧 README 基线身份为 7cc4e53e59eff13786c64519bd7b8c1073aa6bbe；本票不声称重新审读其全部历史数学。
- 24 个作者/数学审查/新检查文件的实际身份与对应作者冻结、review 冻结或 TW 预先记录的固定身份一致。早先已完整读过的六个 review 文件另与当时阅读记录相同，排除了读后静默改动。
- manifest 覆盖的 28 文件逐一与实际 bytes/LF/CR/SHA256/blob 匹配；其自身、本审计和未来 publication 收据从该覆盖循环中排除。本票下面绑定当前 29 个非自身选中对象；本票自身身份由后续冻结通知和发布收据绑定。
- 七份 3.3.9 快照的全部内容重新计算 Git blob，均与固定提交 bc175f5bff3d515466877fba44e8a886c1953bf3 及源账本相符。这里只是来源身份核对，不等于审计者全文读了七篇证明。
- 两个既有未提交缓存的大小及 SHA256 都与 intake/manifest 匹配，未选中、未修改。全部旧数学脚本未运行。
- TG 正式回执是一次保存执行、2038 项；DP 正式回执是一次保存执行、952 项，源程序 SHA256 与实际源码分别相同。合计 2990 指保存程序断言，不是一般定理数，也不含 DP 三次探索调用。五个完整 review 与本审计均没有数学程序重跑。
- 新文本中的 58 处已存在本地文件链接成功解析；指向本审计的占位引用随本文件写出得到实体。远端网页可用性未在此重复检查。

intake 的 root → research → own 子树链接在保存数据中相容。发布采用的 Merkle cutset 方法，在实际父树上比较全部非目标 root/research 兄弟 mode/type/SHA，再完整比较本 unit 非选叶并完整回读选中文本，能保留未展开兄弟子树的全部后代。这个逻辑不需要虚构新全仓库叶计数；本审计没有枚举全仓库叶。

准备快照 f5aa2cacc2449ef140ef65afbbece5e847924a1b 仅是 root 于 12:55:04 UTC 的准备观察，不能当作最终发布父提交。后续必须使用实际新鲜父提交及 expected_sha 非强制更新，并记录真实回读。251 个研究后 own leaves、252 个含独立收据的 own leaves 在此是本次选中集合的预期计数，不是已经发生的远端状态。

## 6. 精确受审字节

以下路径均相对于本 unit。全部条目零 CR；普通 Git blob 由 UTF-8 原字节和标准 blob 长度头独立重算。除本审计自身外，30 项选中集合的其余 29 项全部列在这里。

| 文件 | Bytes / LF | SHA256 | Git blob |
|---|---:|---|---|
| README.md | 53378 / 337 | 9e5360771e4adfaa48f0c31468ed8cac6db8660266412fc9982ee7a4ff5e82ee | 9d4b1aa2a7b420d9ae19126538be7282809e430b |
| check/deletion_prediction.json | 5335 / 327 | b5fee16020751c42482aea242402204f377afeb6db08335f92cf823beb625145 | 5d760e1b2a24ddd6d8e9f1ac272b979f1a806a77 |
| check/deletion_prediction.py | 11810 / 354 | 078a4ab1bcc7009e6c251489caa88453641848163acd3af8026d0164c14434c1 | 0febd8690ec52a9c1e69cf09baa2ff7da4aaf089 |
| check/thermal_geometry.json | 17751 / 842 | 96a9b7615c2e205a162cb8d2824b4de375ecd33adea8c3d158ec25bed0666fa4 | c9dd10a05ebc8b0e15a60003d6e8cb384825c359 |
| check/thermal_geometry.py | 15056 / 441 | 3b6b55f3b64582c52e8e8dd8ca36b1531f16c443d727ce8151caa2c006c5845a | 8386524a75f3eb3f896feba4eac5fa274e74de36 |
| input/source-010.json | 35040 / 764 | 7100d5458ea3819b32cf6d43149caf81ec2cbffbe4beee41889ee4e603c6d774 | 61b3aecea36e4ec296319bf58ab89493482b2851 |
| msg/batch010-formation.md | 11536 / 94 | 9f632f7e19ce7b3dd23f0ba951ffbceb7c84cbfcd86b58fdad85461e522e3883 | ee1c9c28fd11016499a13bea7567c1d2155997bf |
| msg/boundary-screening.md | 13400 / 111 | 251be834cf87eb2fb11855a56f02fc2626c075cc0ba565b434f1aa9c114f12f1 | 148c2fe00dce32151459f4cca1a90d2f925b4405 |
| msg/deletion-prediction.md | 12172 / 113 | 48832928b537ba8a41909e8a5e70f4e0f8a8f590b45fec9e89a0049fc2b889f1 | b0938a81ac154c0408f1f37d9495afd7834ac211 |
| msg/linear-screening.md | 13219 / 107 | cdb812ce3dc013ec824524b3b028dc61baf2f89e0a8da6d33226cdf756a05e47 | df4f447b0ff94f253a76a6ab9065aeca87933076 |
| msg/review-boundary-screening.md | 2813 / 33 | 9d9d17938079227568c8fac47f8454ef39375f581bd3f550845aa124d4982161 | a903d8b9a45210995d4869eacb9c5c1889c13823 |
| msg/review-deletion-prediction.md | 7833 / 79 | a5086934a0f149df15501ecf2b7a932d0cbfd4b6956326a2e85260cadc467e57 | bd0ee53a4aa1831c1c4f0e146f503e57b59d23d9 |
| msg/review-linear-screening.md | 11028 / 117 | 795653a407900899e9ce711f4d19c10b2aedbd62667b0cb22e8b006771ea4608 | 14d7255a828260f832e99841a6141d98ea10b86d |
| msg/review-thermal-geometry.md | 6672 / 78 | e6605bb6c42c7e8d6edfc9de4c3466b5469813c35aed763d54cb9596279fc70a | 1d288113888a0fe478a7c223529514a8ffa10409 |
| msg/review-thermal-window.md | 7334 / 70 | 6e983881f51d01bb42932bd98bf6e72fb497364c209b5cbe71d427668f3bfdbd | 361fdba1938507de808e89fc7a5b2def8c3a2e35 |
| msg/thermal-geometry.md | 9781 / 143 | 7e082a541226d6693412bbf2925ed565af570fdbff40041cb9a0ec2cefbbb8b3 | c7c77eaa8b6cc8c590669b79394ace35d6098448 |
| msg/thermal-window.md | 5418 / 65 | b6fa7d3a7bdaea5479003f1beefbcc979b92e941961e3ebba8e58270fbcbf83f | 5c3c68aab2eff9db63e985730575a241b1c4b1be |
| output/batch-010.md | 22083 / 288 | 9073e1d8ce43e44c2c5fc44c10a6bfe987e85cec104c4901d7d26c46c98ca9d2 | 7ae220d2cd48799bd8cddf788c590c31017fc409 |
| output/manifest-010.json | 50190 / 1705 | afaefb0dd0746397416bfb0a9f434fee66d1bc303ce40b41f66f269d8386a12a | 2ba348c166f3a086887cbefd9dd295bc08bf081c |
| work/boundary-screening.md | 28267 / 359 | 2b75d5d9168e4a0e15c7cfbe31fa00be44566e3c9f2ba0de9699c2fdc3b849e2 | 3add37a3caf73287c6cd0a1f293e3382412204d6 |
| work/deletion-prediction.md | 20722 / 367 | 700a04e6e0336529753261b648ca3cfce22f3a71ba36a110a164ab23e724ff12 | b3091b4dcfebf6eac226a3df5efbc4a3e0e845b7 |
| work/linear-screening.md | 26713 / 483 | 9aa370fcbf174892058b41223413fcf587b4ffeffb76ef80769e2ac2efd562c5 | 9dbe56fbf0fde5fbff8b3551bb11c09a4d7d6f53 |
| work/review-boundary-screening.md | 9796 / 107 | 1187d324829da4922f114a13f3980483a10e531b59a3fdbaa8d9e9621c581aff | ab372cbba364da1d1064ab5fc91ca874175e9196 |
| work/review-deletion-prediction.md | 14777 / 229 | 4de1ff5f7d655f5bfc1d2d911dab5e17f69d6adb7bd25ecc7342bb1f4898db11 | fcdc07dd98ca1216e59e7246740d3c3f0c2c1d02 |
| work/review-linear-screening.md | 19940 / 325 | 5c497a86ebe5909e8f027897d638d3b5b0f834e09ea7b5203e7441649b174eca | 4a8fdb22872e26d593208c3f983fbf2d0e1bc1c4 |
| work/review-thermal-geometry.md | 13067 / 226 | 6226eb8b27055409eb45158a4f8a20c707eeb3c8471c00a8671e6da2d46ce452 | ebf35c6f7f7a96f9bc0d9be23a2b27a02e1cc1fe |
| work/review-thermal-window.md | 17506 / 317 | a1a60501052246b7e73b953a209de53d90fb10d601dcfda43bb8b0ebe5535de2 | 9016ca9feb143af8dcb6c0dc385628802f7b36a6 |
| work/thermal-geometry.md | 25565 / 425 | 49603eba88b1edb5fd940c194dc008e0278b50793bbbc7ad81aba12b8e744bb4 | cad1cff7bacbfdcd507762a877721fff029dbc47 |
| work/thermal-window.md | 12564 / 272 | 8a6243bdb25601f4f3df31be602e26e43c97565ebcaa3f6a2841e086df37f03d | cfbaa347d32697447c8daa2804abb9a1c56188cc |

## 7. 最终处置

接受上述精确冻结组装，保留 DP 明示执行计数勘误及全部模型、假设和极限次序。没有未处理的必修组装问题，没有以目录、摘要、元数据或审查标签替代新增数学证明独审。

可将这组成果交给实际父提交核对与发布步骤。原题的 H2、未知固定纯幂、完整原场法则及全部混合矩、非 Gaussian 幅度、OS 聚类和全部有限像 Möbius/SCT 协变仍未完成。后续研究需要新的原模型估计，不能把本次条件桥或隐藏信息约束重新命名为已证明的原题结论。
