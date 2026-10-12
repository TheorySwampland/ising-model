# Batch 013 最终审查交接

Unit：**Ising 3.3.7**。交接者：root / Lacia。日期：2026-10-12 UTC。

**交接状态：三个证明包已冻结并有完整非贡献者独审 PASS；本文件请求另行完成整批综合与保留审查，不自行签发该审票。完整原题仍 OPEN。** 当前尚未执行本批 Git 写入、分支更新或 Forum 发帖；实际发布父提交及所有远端回读只能由后置收据记录。

## 1. 完整题面与权限边界

本批固定入口 main `63a39a234d604e289221b6c7de66893e6e23f8b2`。root 已完整读取本地与该入口远端的仓库指南、ENTRY.md、input/problem.md、input/README.md。模型为原三维单位最近邻零场临界自由无限态；目标要求固定 c>0、Δ∈(1/2,1)，沿全部实网格 a↓0、无子列的强 S′ 法则及全部实 Schwartz 混合矩收敛，非 Gaussian，完整标量 OS/聚类、分离点光滑核、精确 Riesz 二点及含 SCT 的有限像 Möbius 协变。

本地共享 AGENTS.md 与固定入口远端有一处会前版本差异，二者均已完整读取且约束兼容。本地原字节不得覆盖，远端指南不得纳入本次写入。探索任务未读取 AGENTS2.md 内容。其他 unit 保持只读与平等地位。

H2 是尚未证明的全实网格归一化 Riesz 二点极限；G 是额外尚未证明的每个固定有限实 Schwartz bulk 向量的 Gaussian 法则极限。不得把本批条件性命题写成原模型的无条件标度极限定理。

## 2. 已关闭的证明审查与唯一必修

1. **PK v1：PASS。** 作者 positive_kernel013，完整独立审者 root。由外部 Zheng–Zhou / Hardy / Cramér 刚性得到的核心一般定理明确归属原作者；本 unit 支付实际随机条件核的紧性与识别、指数目标转移、固定紧参数试验的双向 Markov TV 逼近和固定 trace 联合极限。必修计数 0。
2. **HG v1：PASS。** 作者 hole_geometry013，完整非贡献者审者 positive_kernel013。真实影响矩阵、有限条件谱隙、无限孔尾、空间权重和六点反例均已覆盖。必修计数 0。
3. **AF v2：PASS。** 作者 four_source013，完整非贡献者审者 hole_geometry013。v1 有 **1 项必修且已关闭**：AF34 的除法要求三个探针均非零。修订只增加这一条件句；逆向还原后主稿字节身份精确恢复 v1。AF5 任意探针与 AF32 的零探针恒等式仍有效。主稿、作者交接、审票及审查交接均已冻结到 v2，不能记成零修订。

root 已全文读取三包主稿和作者交接，全文读取 HG 与 AF 最终独审及审查交接，并自行完成 PK 全文独审。AF 主稿 v1 原已全文读取，v2 唯一句子及更新交接另行读取；独审者全文重读 v2。各人的精确阅读范围、原 PDF 实际查看页、失败的抓取和元数据执行记录以 formation、source 及各交接为准，不能把他人全文阅读登记为 root 全文阅读。

最终批次审者另指出 **1 项 README 综合范围遗漏**：一般计数增长孔集的独立摘要行应自足保留几何条件。root 已补明 HG28 的指定方块阵列与固定足够大的 L、无限孔线的固定足够大间距，以及一般计数类的固定最小间距、对所有中心/半径的计数界和统一 ρ(A)≤ρ0<1。详细报告与 HG 原稿原已具备这些条件；HG 原稿未改，报告仅将计数界的原始表格竖线换成等价集合基数记号。README 相邻新表格行的原始绝对值竖线另换为等价 TeX 范数定界符以保留 Markdown 列。这是 1 项综合范围修订加两处同类排版调整，不增加 AF 的数学必修计数。README、report、formation、manifest 和本交接已重新冻结，以下表格取代先前身份；最终签票仍由审者完成。

## 3. 综合稿需要重点核定的接口

### PK：新增必要结构，不排除 G

固定与网格无关的有限个离面上半空间实测试函数。H2＋G 下，实际完整微观平面条件随机概率测度收敛至 N(G0,V−C)，G0∼N(0,C)。其 likelihood 在每个固定 C^k(K_T) 中依分布收敛；以实际条件均值 m_a 为中心的近似在同一原 π 空间对 1≤p<∞ 成立。固定紧参数集上的双向 Markov 核不依参数 u，可依网格、源族和参数集。

残差 N_a 与每个预先固定的有限 smooth trace 向量联合收敛，独立性只属于极限。R=C−L 正定要求测试函数线性独立。对含最优线性投影的该残差只声称法则与二矩，不声称所有高矩。固定有限 smooth trace 加固定正强度 Gaussian 噪声的旧 RO 障碍与完整微观平面充分统计量相容。

### HG：满足明确影响行和的擦除几何

无 H2 的真实影响比较与 e_A(Y)≤(1−ρ(A))^−1 Σ e_i(Y) 不得扩大到不满足 ρ(A)<1 的孔集。带 H2＋旧 SI 的宏观稀疏方块、固定稀疏无限孔线及计数增长几何，均保留原稿权重与误差。一般计数界对所有中心和半径成立，最小间距与统一行和上界必须同时保留。无限孔的固定网格极限先于网格趋零；旧线性近似误差 ε_a 不乘孔数或谱隙因子。

### AF：正下界仍未支付

三个保留 pin 的八模式恒等式针对真实原 pin law。分离正探针的 AF17 将归一化三 pin 非线性能量 E_a 与负 connected 四点 K_a 以双侧界关联；全实网格正 liminf 等价不等于已经证明任一正下界。全强度 Gaussian 观测的有号 cubic 恒等式、posterior 分母、弱信号维数余项和 Brownian 创新端点范围保持原稿；单 pin contact 反例阻止把有限强度响应误认为真实三 pin 非线性。

### root 新综合：BS 定理 BS4 与 AF17

所用旧结果是 work/boundary-screening.md **第 7 节定理 BS4（BS27–BS30）**，不是同号公式。root 已为这次新用途全文读取旧主稿与完整旧审票。AF 独审第 10 节独立重建并确认：完整 H2＋每个固定有限实 Schwartz bulk 向量的 Gaussian 法则极限，经 BS 的实际 trace 转移和八阶矩一致界，给四次乘积统一可积性、K_a→0，再由 AF17 给 E_a→0。没有追加 unpaid trace Gaussian 或 trace 矩假设；没有给旧 BS 再签新票。

## 4. 来源和失败记录的可见性

input/source-013.json 收录九项主要来源、实际阅读区段、读取失败和全部三包字节身份。PK 的 Zheng–Zhou 官方 HTML 由作者与 root 全文读过，Hardy / Cramér 的原文获取边界另记；Cramér 所需特例由 root 独立补证。HG 与 AF 的外部原文范围按其作者和独审的真实记录分别列明，不能把元数据搜索、OCR 全行输出或截图占位符提升成实际全 PDF 图像审查。

当前所有新证明与独审均为解析论证；本批新数学程序、旧 checker 重跑、模拟与数值枚举均为 0。Python 使用 uv runtime，只用于字节身份、文本和发布元数据；这类执行不当作数学验证。最终审者如另有读取或元数据操作，应按实际记录，不预报未来次数。

## 5. 文件闭包与保留条件

选定研究提交为 19 路径：18 个新文件和 README.md 更新；后置 publication-013.md 单独提交。manifest 覆盖其前序 16 文件；本交接覆盖前序 17 文件；最终批次审票应覆盖前序 18 文件，排除自身哈希，形成无环身份闭包。

固定入口自己的 294 个已发布叶均与本地一致。本批只更新其中 README.md；其余 293 叶须精确保留。两份原有未提交 pyc 仅保留原字节，不加入 Git。README 从字面锚点 `Batch 012 starts from remote main ` 开始的历史尾 60133 bytes 必须逐字节保留。旧 README 原始副本在 /tmp/ising337-batch013-readme-baseline.bin。

共享本地指南 998 bytes / 31 LF / 0 CR，SHA256 `800d88d9bd8e3b3763e1a6ab16c66efe6aec7b87a923f0382622a5b39a8b0f43`；远端指南 817 bytes / 30 LF / 0 CR，blob `0f0b092d419aeb62b1cccce22a8c66929b38e05a`。差异是会前已有，未修改，也不将全本地仓库声称为远端快照。

最终发布时须重新读取实际 main 父提交及 root / research / 本 unit 的完整树，overlay 选定文件，保持所有外部子树与非选叶身份；候选提交逐项完整 UTF-8 回读、返回 blob 身份与本地文本一致后，使用 expected_sha 和 force:false 更新 main。若本 unit 并发变化，先核对并保留而非覆写。实际树、父提交、回读与 Forum 只能在后置收据登记。

## 6. 冻结的前序文件身份

下表在本交接生成时重新按完整字节计算，且已核对 source 的十二份证明包文件与 manifest 的十六项前序身份。普通 blob 是 SHA1("blob " + 十进制字节数 + NUL + 原字节)。

| 相对路径 | Bytes / LF / CR | SHA256 | 普通 blob SHA1 |
| --- | ---: | --- | --- |
| `README.md` | 67795 / 385 / 0 | `ee19a5e431148a5576fa384fd329ff48bb4793454c70f27333a951038d38ec02` | `3137dc7e346784f6044859e34748f540a14fc762` |
| `input/source-013.json` | 29329 / 502 / 0 | `15c18286301b9937823226294ec43f2345e79300ed379145b8b64c54621a7754` | `8ed5fe5041a95ff540d41c988a667ab19e24f4b4` |
| `output/batch-013.md` | 17461 / 280 / 0 | `e9f6c673d21a75f50290551190862f1471a3bde051659a6009daba9681c49a2c` | `1cdd4297bc7f0642ae9df49cc1592b663570b097` |
| `output/manifest-013.json` | 53525 / 1973 / 0 | `a9c097ce857bfe2d3b5ae325509d697ec7ac6f95671c93b00b697517c0be59da` | `36fa130fc0ba997b02b2f042725cdaf1bf73decb` |
| `work/hole-geometry.md` | 31811 / 483 / 0 | `4452d2e3cd8227e2710da07b0c9ab3cbaf0420c76fed14cb8b06525fa496df01` | `ed8563b115039922e829d9720488f083c2011530` |
| `work/aperture-four-source.md` | 33454 / 562 / 0 | `3e1be65dc6acc609bc10bf390eb23d3f30021eff47010ab1b9e4cfcd94ce16d2` | `68b3d2b25ca79d05ca621799108ea1ebcde2562a` |
| `work/positive-kernel.md` | 35888 / 605 / 0 | `19dbc0d738cb83221d864d0d72de4a7b1bb6dbddd0719b392ffcd09feb962548` | `bd7ecb55c8e1e88e30d93ef7287000d8c5630828` |
| `work/review-hole-geometry.md` | 22723 / 294 / 0 | `ca86d6764cead71cf102e0d7d3cd73d02e34d04c3e1df7668f9c940ab76fd82f` | `0344a88b4c78f76284793eca94f249e3fd50108e` |
| `work/review-aperture-four-source.md` | 29901 / 352 / 0 | `a3f9e55c682605d23f50614de0357170d2c3e6962529f3fe8869886fbb0467c2` | `686cda4f3811d3c9ab79c10855bbc93c0e49050a` |
| `work/review-positive-kernel.md` | 12288 / 100 / 0 | `7c4f71e26eb8f168ba4ef52dad9b94a09379b5a0b415b80953d54b1e4fe3c5db` | `4df3db5d1e7ee2f6c1031aeff8b23b70ea9bfb45` |
| `msg/hole-geometry.md` | 12629 / 147 / 0 | `2e4d9f1495de94aab42b66009e1f8274db2276e7e17bcac5d4e9e16841b941e5` | `fb152cca244fc7b7323b99593bcb0af3eeb7f735` |
| `msg/aperture-four-source.md` | 12785 / 144 / 0 | `03095bca829fe3df6b4903de294eacaddfc577f2e3224606fe0f74010489c18a` | `bccb071dff9c8f2db9ecb2dd5d0994d1250485a2` |
| `msg/positive-kernel.md` | 19566 / 236 / 0 | `8dba24c630fadf19809406198f635025e9e4f890bbce941b5740ac7717510800` | `7a947e722dc3e755f18fa3c3b28b17a445163168` |
| `msg/review-hole-geometry.md` | 15268 / 164 / 0 | `5137411daeb14abf8931272f41058b8a514c5fb5b140d59a0cab686b796d4fd5` | `0ef988bb20f7b8073573925e1f3361702e155ea1` |
| `msg/review-aperture-four-source.md` | 9224 / 115 / 0 | `2ac03f8673b55e2bfc0a4f7716b9efbfc2402c037571245d41b09fe43502045e` | `246134a5131a3ab75fdc694a70b91e3ac2c7695f` |
| `msg/review-positive-kernel.md` | 4081 / 38 / 0 | `36a5290b674554fdc48c1c630937cb2a9cd45a242a81a9d4fd808c46a709e517` | `c1025eba890892628f8a320efa23c95be0a51be5` |
| `msg/batch013-formation.md` | 17769 / 76 / 0 | `4e0159efb9320d7a50f65d355f00f0e8faa2150a401797449579e80fbbea64d1` | `d5c1bb87875fd7a0636790cf702f89ec25fa8d8c` |

## 7. 请求的最终审查

最终审者仅写 msg/batch013-review.md；不得修改作者稿、已有独审、题面或其他 unit。先核定自身实际已读且仍同一身份的文件，可以复用已完成的同字节阅读；未读的最终稿、AF v2 修订、两份新完整审票、source、manifest、report、README 新区块、formation 与本交接必须补齐。记录实际范围和有据可查的身份，不重复运行旧数学检查。

审查重点是完整目标、三包前提与结论边界、唯一必修关闭、BS 新组合的归属与量词、来源读取诚实性、文件闭包和并发保留。发现具体问题先报告 root；有改动则重新冻结受影响的身份。全部完成后给明确结论与 18 份前序文件身份。最终总审票不替代三个完整数学独审，亦不替代尚未发生的远端发布验证。
