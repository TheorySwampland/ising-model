# LS 独立审查交接

Ising **3.3.7**，batch **010**。审查者：thermal_geometry010。日期：**2026-10-09 UTC**。

**最终结论：PASS；零项必修修订。** 详见 [work/review-linear-screening.md](../work/review-linear-screening.md)。本票为非贡献者独立解析审查；本审查者未参与作者 boundary_screening010 与 root 共同形成的 LS Fourier 路线。root 的 BS 独立审查只覆盖 BS，不计作 LS 的独立票。

## 1. 审查文件身份

本审查正文：**19940 bytes / 325 LF / 0 CR**，SHA256
**5c497a86ebe5909e8f027897d638d3b5b0f834e09ea7b5203e7441649b174eca**，
Git blob **4a8fdb22872e26d593208c3f983fbf2d0e1bc1c4**。

正文完整读回；随后将一个文字笔误“正常向”改为“法向”，完整读取该一行 delta 后重算上述最终身份。这是在本审查包冻结前的文字修订，不是改作者稿。本交接另有身份，由最终外部冻结文件
/tmp/ising337-ls010-review-freeze.json
记录，避免自引用哈希。

## 2. 结论及精确适用范围

以原三维最近邻临界零场自由态的 H2 为明确未证前提：固定 \(c>0\)、\(1/2<\Delta<1\)，同一纯幂 \(ca^{3-\Delta}\)，所有实网格 \(a\downarrow0\)，全部实紧支撑光滑 bulk 二点 smear 收敛到归一化 Riesz 协方差。

在该前提下，独审确认：

1. **LS6**：每个固定实 Schwartz bulk 源在整张微观平面所有单自旋闭线性包上的最优投影能量，收敛到连续 Riesz 的精确商积分。无额外 Gaussian 法则假设；允许 bulk 源跨平面。
2. **LS36**：对紧支撑且严格位于上半空间的实源，已知 fractional Poisson 解码器在原模型中渐近达到全部微观线性预测的最优值。signed 源和其多项式衰减尾均已控制。
3. **LS39--LS44**：原无限临界半空间条件乘积与最优值极限结合，给每个非零实 signed 上半紧源严格为正的宏观非线性预测余量。该恒等式先在原无限体积、每个固定网格成立，再取网格极限，不需一个未经控制的边界速率。
4. **LS45**：点回归常数只在固定 bulk mollifier 的网格极限之后去 mollifier。没有未平滑微观点源的最优预测定理，也没有连续场点值。
5. **LS46**：再假设 bulk 法则 Gaussian 收敛时，严格正的微观非线性预测能量会对每个固定有限光滑 trace 观测的固定有界连续函数、以及固定多项式渐近不可见。这个隐藏信息现象尚未被排除，因而没有证明 bulk 非 Gaussian 或四阶亏损正下界。

完整题面保持 OPEN。上述条件结果没有关闭 H2、全场纯幂/全实网格法则及混合矩、非 Gaussian、完整 OS/clustering 和 Möbius/SCT。

## 3. 独立证明检查

正文 13 节给出了完整解析核对。关键检查包括：

- 正周期 Gaussian 的 \(r^3/(8\pi^{3/2})\) 系数及 \(r^{2\Delta}\) 谱质量；
- Corollary 5.5 在 \(\|p\|_1\le1\) 的方向、温度一致常数及轴上平均；
- 不预设临界绝对 Fourier 级数，由弱 \(L^p\) 密度和 Fourier 唯一性识别原临界自由态；
- 多元 Helly 用 \((1,1,1)\) 直线右跳点计数，构造固定代表元；矩形夹逼给所有实网格的共同零测集；
- 真采样 Fourier aliases 的全基本区 Schwartz 主导；
- 所有微观线性系数的 Hilbert 稠密性、零分母商、Hermitian 实化和精确 \(a^{-2}\) 与切向 \(a^2\) 消去；
- 用 fiber Cauchy--Schwarz 支配逆协方差商，完全不要求额外谱下界；
- \(2<m<4-2\Delta\) 的解码器尾空间；每个 fixed signed 源的 Laplace 唯一性严格余量；
- DSS 加临界连续性所付的原无限半空间次序；
- Gaussian 分支的 joint-law、UI 和 fixed-observable 量词，没有以固定多项式正交性冒充完整边界充分性。

## 4. 本次实际完整读取的本地对象

以下九个文件均完整读取；不是摘要或目录替代。作者 LS 主稿由 LF 1--250 与 250--483 读完，交接全 107 LF 读完；有关采用来源也全部读完。各身份于 2026-10-09 13:00:46 UTC 用 uv/Python 独立计算，吻合冻结记录，且所有文件均零 CR。

| 文件 | bytes | LF | SHA256 | Git blob |
| --- | ---: | ---: | --- | --- |
| work/linear-screening.md | 26713 | 483 | 9aa370fcbf174892058b41223413fcf587b4ffeffb76ef80769e2ac2efd562c5 | 9dbe56fbf0fde5fbff8b3551bb11c09a4d7d6f53 |
| msg/linear-screening.md | 13219 | 107 | cdb812ce3dc013ec824524b3b028dc61baf2f89e0a8da6d33226cdf756a05e47 | df4f447b0ff94f253a76a6ab9065aeca87933076 |
| work/boundary-screening.md | 28267 | 359 | 2b75d5d9168e4a0e15c7cfbe31fa00be44566e3c9f2ba0de9699c2fdc3b849e2 | 3add37a3caf73287c6cd0a1f293e3382412204d6 |
| msg/boundary-screening.md | 13400 | 111 | 251be834cf87eb2fb11855a56f02fc2626c075cc0ba565b434f1aa9c114f12f1 | 148c2fe00dce32151459f4cca1a90d2f925b4405 |
| work/review-boundary-screening.md | 9796 | 107 | 1187d324829da4922f114a13f3980483a10e531b59a3fdbaa8d9e9621c581aff | ab372cbba364da1d1064ab5fc91ca874175e9196 |
| msg/review-boundary-screening.md | 2813 | 33 | 9d9d17938079227568c8fac47f8454ef39375f581bd3f550845aa124d4982161 | a903d8b9a45210995d4869eacb9c5c1889c13823 |
| output/plane-rank.md | 20427 | 325 | 48bf05200fb51311067e759b4953869d9a6ee22776731c4eb2e6cb0ad345ec44 | 4d54bc88620c9ebbe0c6eba40e25a2620169cbd4 |
| msg/plane-projection-review.md | 21097 | 373 | 5cbc0a9fea6b15d1a48f83ac9b51a23ef99c885eb83dde71ef524679a75ab097 | 5086ba8f706a4bd0a88da039ca9d9be0dc91bad3 |
| work/information-flow.md | 12473 | 159 | 6297624f8f8a45a6cef0ebcf642ee2eb132f8da2e3ed48fae54f75de584361ae | aa38b75deb4bfb22ef40f08631ab311bac009acb |

AGENTS.md 与本 unit ENTRY.md、input/problem.md、input/README.md 已在本分支任务开始时完整读取；沿用当时已记实际字节身份，不把元数据再读字节说成新一次内容审读。AGENTS2 没有打开。该四份完整题面仍约束此次 review。

本次不新读其他 unit；LS 对本 unit 旧证明实际用到的接口已经核对。BS/plane-rank 原稿列出的更广泛同伴参考不是本票新增独立采用范围。尤其没有把自己未重新读的 IHR、CP 或 Gaussian boundary-germ 全文计作已读，也没有给它们增加一张祖先证明审票。

## 5. 原始来源的实际新鲜读取

### ADC v4

Aizenman--Duminil-Copin，[官方 arXiv HTML 1912.07973v4](https://arxiv.org/html/1912.07973v4)，版本 2021-06-17。

- **完整 §5.2**，renderer LF 680--749；**§5.3 从 LF 750 到 Corollary 5.5 证明结束 LF 820**，包括主文 (5.16)--(5.22) 和 Proposition 5.4 的证明。回执 turn388view0；此前 turn387view0--2 的定位只是读取路径，不增加完整范围。
- **完整 Appendix A.3，LF 1487--1560**，读至 finite transfer-matrix 证明结束。回执 turn389view0。
- **完整 §5.1，LF 651--679**，并读前置维度/模型语境 LF 621--650。回执 turn392view2。
- **(6.44) 与其归属段 LF 1215--1219**，回执 turn394view0。实际只采用维度无关的配对上界；后续四维量化结论不用。
- turn386view0 及上述工具随附的相邻大段内容仅作 orientation；不声称新鲜审完全文。没有新下载整个 ADC 源文件、没有伪造全论文 SHA。

Appendix (A.21) 的一般 \(v\) 总质量显示界确有问题；正文 §12 用正两点 \(v\) 精确核明它与 \(n=0\) 协方差不相容。该式在 LS 已被明确排除。主 (5.16) 正确质量与 transfer 矩阵正谱权重足够证明所用单调性，LS 又独立支付 Gaussian-window 质量界。因此零项 LS 必修修订。此处不作广泛历史优先权主张。

### DSS finite signed-field comparison

Ding--Song--Sun，[官方 arXiv HTML 2107.09243v3](https://arxiv.org/html/2107.09243v3)，记录的版本为 2022-03-28。

完整读了有限 ferromagnetic 图及允许任意 signed \(g\)、非负增量 \(h\) 的设定/Theorem 1.1（LF 48--66），以及 **完整 §2，LF 115--262**，含双归纳和 Lemma 2.1 的代数收尾。回执 turn390view0、turn391view1、turn392view0 连续覆盖上述范围。网页自动显示的额外生成日期不用于更改源版本身份。

只采用有限比较不等式为 information-flow IF2 的输入；没有采用 DSS 的任何临界指数或临界速率结论。IF 的无限平面构造和次序在本审查正文 §9 单独重建。

### ADS critical continuity

Aizenman--Duminil-Copin--Sidoravicius，
[原作者公开 PDF](https://www.unige.ch/~duminil/publi/Ising3d.pdf)，
[arXiv 1311.1937 记录](https://arxiv.org/abs/1311.1937)。

新鲜读了作者 PDF 中 §1.4 的相关声明，尤其 Corollary 1.4--1.5、最近邻反射正性和 \(d=3\) 适用范围（renderer LF 354--446）；回执 turn393view0、turn394view1。只用临界 plus 磁化趋零这一经典结果，不声称新鲜读完全部 33 页 PDF 或长篇随机流证明。原 arXiv record 仅作书目 orientation。

## 6. 失败、运行和冻结纪律

**本 LS review 新数学程序运行数 = 0；旧 checker 重跑数 = 0；模拟数 = 0。** 没有为了已有解析结论重复跑 plane_rank 或其他旧程序，没有创建 LS checker。作者 LS 包同样自述零次数学程序，本审查没有将其元数据脚本计作数学证据。

只读元数据命令使用
uv run --no-project --python "$CODEX_PRIMARY_RUNTIME_PYTHON" python，
实际 Python **3.12.14**。计算 bytes、LF/CR、SHA256 和由标准 blob header 得到的 Git blob；没有写 Git object、index 或 ref。最终外部 freeze 记录本 review 两文件、作者两文件和采用依赖的实际身份。

本次唯一失败的原始来源访问是
https://arxiv.org/html/1311.1937v2：
工具返回 Internal Error（turn391view0）。随后改读已公开的原作者 PDF 成功；失败页不计作已读正文。没有数学 checker 失败，也没有来源失败被隐去。

本 review 正文初次 apply_patch 成功，完整回读后只有第 1 节记录的单词笔误修订；完整 delta 已读。没有修改冻结作者 LS/BS 包、旧 plane-rank、information-flow、自己的已冻结 TG 作者包或已冻结 DP review。DP 执行计数的 3+1 措辞已另向 root 确认应为三次含 Loewner；其冻结字节保持不动，由 root 报告的明确编辑勘误处理，不混入此 LS 审查票。

此次只写 work/review-linear-screening.md、该交接和一个 /tmp 外部冻结记录。未改共享 README/source/manifest、其他 unit、Git ref 或 Forum。全批组装和发布由 root 负责。

## 7. 下一步边界

LS 已支付旧 plane-rank 中 fixed smooth bulk 源的最优微观线性上界；保留它可避免下批再把 explicit decoder 的 \(\liminf\) 误当最优值定理。

新的主要缺口已经是非线性：如何排除 LS46 的正能量对每个固定 smooth trace 解码器渐近隐身，或者怎样把 LS39 的宏观余量转成原 bulk 非 Gaussian 的可见 connected-correlation 下界。H2 本身仍是同等关键的未证前提。没有新的原模型估计时，不应重复已付的连续速率正性或有限 Gram 检查。

