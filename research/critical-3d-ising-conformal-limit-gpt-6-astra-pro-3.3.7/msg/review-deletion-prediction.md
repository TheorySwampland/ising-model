# DP 独立审查交接

Ising 3.3.7，batch010。Reviewer /root/thermal_geometry010；Author /root/deletion_prediction010。结论 **PASS，零必修修改**。主审为 work/review-deletion-prediction.md。完整原题仍 OPEN。

## 1. 角色、时间与范围

TG 作者包先于 2026-10-09T12:44:52.342856+00:00 冻结；其后本 reviewer 开始读 DP。DP 作者包已在 12:40:05.632715 UTC 冻结。未参与 DP 候选、证明、程序、探索调用或来源修补；root 给出 GHS 单点种子，是贡献者，不能取代本票。只向 DP 作者问了已有 PDF 图像路径，没有请求形成性数学解释。

本次完整读了 DP 主稿全部 367 行、完整 113 行交接、全部 354 行 checker、全部 327 行保存 JSON，重建 DP1–DP20 及所有实质未编号的范围结论。作者冻结文件、先前主稿/审查和其他 unit 均未修改。没有 Git/Forum/外部写操作。

## 2. 独立匹配的作者身份

| 文件 | 字节 / LF | SHA256 | Git blob |
|---|---:|---|---|
| work/deletion-prediction.md | 20722 / 367 | 700a04e6e0336529753261b648ca3cfce22f3a71ba36a110a164ab23e724ff12 | b3091b4dcfebf6eac226a3df5efbc4a3e0e845b7 |
| msg/deletion-prediction.md | 12172 / 113 | 48832928b537ba8a41909e8a5e70f4e0f8a8f590b45fec9e89a0049fc2b889f1 | b0938a81ac154c0408f1f37d9495afd7834ac211 |
| check/deletion_prediction.py | 11810 / 354 | 078a4ab1bcc7009e6c251489caa88453641848163acd3af8026d0164c14434c1 | 0febd8690ec52a9c1e69cf09baa2ff7da4aaf089 |
| check/deletion_prediction.json | 5335 / 327 | b5fee16020751c42482aea242402204f377afeb6db08335f92cf823beb625145 | 5d760e1b2a24ddd6d8e9f1ac272b979f1a806a77 |

Python 只计算了实际字节 SHA256 / blob / LF，逐个断言与 /tmp/deletion010-author-freeze.json 一致，未执行数学程序。最终审查冻结另再次核对作者包未变。

本次主审身份：14777 B / 229 LF / 0 CR，SHA256
4de1ff5f7d655f5bfc1d2d911dab5e17f69d6adb7bd25ecc7342bb1f4898db11，
Git blob fcdc07dd98ca1216e59e7246740d3c3f0c2c1d02。
本交接自身身份在 /tmp/ising337-dp010-review-freeze.json 记录，避免循环自哈希。

## 3. 重点核查结果

- 单点条件法产生的是 \(h_x=J_{xz}\ge0\) 的真实边界场。其连通协方差为 \(G_{uv}-G_{uz}G_{zv}\)，而非自由删域协方差。对真实非负场路径积分 GHS 给出 DP1 的逐项修正，重合标记和零延拓也正确。
- 多点展开必须用每步真实删后 \(G_{H_{j-1}}\)。GKS、自由因子化、逐实现 \(B_D^2\le gB_D\) 和 Tonelli 得到随机孔洞界。无限域先固定实现、分别取两种自由协方差极限，再取期望；没有依赖差值单调或虚构孔洞局部性。
- IC 有限平方余项源为 \((ab,\varnothing)\)，保留实际根、源归一化和重复标记，系数为一。DP9/10 没有换对象或颜色；IIC 只在已支付的固定根、先体积后远源范围采用。
- Schur 补的 Hilbert 投影分解保留平均条件协方差与非线性预测余项。仅后者一般为 PSD，不能据此比较真实零场删域。
- 实际自由 cube 的新因式在每个 \(0<t<1\) 严格正。三点删集确是有限 cube 内顶点的全部邻点；没有假称是完整 \(\mathbb Z^3\) 的全部邻点。
- \(t=1/3\) 的三次通道和 \(32/47925\) 精确吻合。主审还以对称子空间和配方独立核查作者展示的差矩阵正定，不运行新程序；这确认其反例只有逐项比较意义，不能提升为 Loewner 反例。
- 六邻点每个配置至少有 \(q_\beta^6\) 概率；Walsh 三次系数、二十个三次方向、常数 80 及实际 \(L^2\) 投影关系均正确。局部严格正性没有被提升为连续非 Gaussian 幅度。
- 幂律强度诊断明确是附加假设；没有在原模型偷加两侧逐点幂律。尺度缺口、全实网格、全 Schwartz、OS/Möbius 仍未关闭。

## 4. 实际依赖读取，不新增祖先审查票

| 依赖 | 阅读范围 | SHA256 / blob |
|---|---|---|
| work/configuration-potential.md | 完整 296 行；实际只采用 CP20 四个 cube 多项式 | e7c454e9416e5d839d2af1607c7d73c4c5dfdad05ab56712545be98c26f8d1d4 / 694657afe8257c3340d209ee9381c7370a194829 |
| msg/configuration-potential-review.md | 完整 215 行；核其 §5 奇偶计数与模型 | 622cc5f90350b61ce91771df1e0b782a84eadf6215c5c596a483a287887705c0 / 41567a1bed54fa89b08c6ef577d4115d9c3760a9 |
| work/iic-capacity.md | LF1–495，含 §1–§4 全部证明；其余全文未重读 | 6f1207e62820c56359cf75accae4690b7659f0be4ef86bb2821b7c11107e3f4f / f00a2c28dace6ad589d7073c9679be18ca091cae |
| work/review-iic-capacity.md | 完整 290 行；大输出截断后 LF200–290 单独补齐 | 048ca8858d6a8c1194dfa2ba5110569b0b92e1bb2622042e3acc5b6f85f4c365 / e05692ef14e1317577e5ed146d87995ab8f6e7cc |
| msg/review-iic-capacity.md | 完整 121 行；核对祖先来源和量词边界 | 59afe1b96d5b36fa1d2de7027b0edd0f0171ea98aba8a079c0633aecff85f79b / 1e42b4856d30a884394e0525eea6afcf2641fad9 |

上表实际字节、SHA256、blob 均由 reviewer 独立计算，与作者交接及旧冻结身份一致。没有重跑 CP、IC 旧程序或重做无新风险的旧枚举。没有在本次额外读取 AR/FE/反射屏幕所有远祖、Panis 长 mixing 证明，或宣称重新独审这些祖先。

GHS 是本次独立直接采用的原始来源：

- J. L. Lebowitz, GHS and other Inequalities，CMP35 (1974)，87–92。
- URL：https://sites.math.rutgers.edu/~lebowitz/PUBLIST/jll.pub_101.pdf ，DOI 10.1007/BF01646608。
- 实际 PDF /tmp/ising337-ghs1974.pdf，545349 B，SHA256 6a2d4be706b72c7c1a040b27ce95fbc3e65c4fa05cc975909d61801f36e51e20。
- TG 阶段已读全部 6 页机器文本；此次 DP 审查实际查看了印刷 pp.88–91 的四张图，完整核对采用的 GHS 证明。
- 图像路径为 /tmp/ising337-ghs-p2.png、/tmp/ising337-ghs-page-3.png、/tmp/ising337-ghs-page-4.png、/tmp/ising337-ghs-page-5.png。
- 核对 (1.8)、复制变量 (2.3)、反向相关 (2.5a)、域配分函数对数超模性 (2.15)–(2.17)。GKS/FKG 本身作为经典定理，不新称已审其完整原始证明。

LUW/Sokal 的版本史和问题史不是新证明前提，本次未另行全文审计。DP 对有限边界奇函数空间的实际论证已独立重建。AGENTS.md 和本 unit ENTRY/input 三文件此前按 TG 任务全文读过，完整元数据已在 msg/thermal-geometry.md；没有读 AGENTS2。

## 5. 程序、执行和范围限制

完整读了新 DP 源码和回执。保存的一次作者运行是：

- Python 3.12.14；
- 2026-10-09T12:36:39.611352+00:00 至 12:36:39.852148+00:00；
- PASS，952 项 exact Fraction / integer polynomial 断言；
- 保存的源码 SHA256 与受审源码逐字节匹配。

源码构造的是实际八点立方图的 256 个自旋配置、真正删域法和真实条件法。六种删序都用新的诱导图，因式是整数多项式恒等式，六邻点的符号计数与 \(\beta\) 无关。旧 CP 多项式明确为输入，不假报重复旧枚举为新证明。没有数值检验一般 Loewner/M 矩阵、IIC 极限或任何临界标度极限。

reviewer 数学执行 **零次**。元数据计算和冻结检查不是数学算例；主审的有限矩阵配方为解析复核，没有运行脚本。作者另有三个探索性调用和一个单矩阵范围检查，其执行/失败记录全文已读，未与 952 项累加。

实际读取发生过一次合并输出截断，已以 LF200–290 补齐 IC 审查；不存在把未见尾部记为完整阅读。没有作者改稿请求或新程序风险待解决。

## 6. 最终处置

接受原冻结 DP 包，一票非贡献者 PASS。保留当前全部原模型、实际边界、固定根和微观/宏观区别。新增审查两文件，作者包保持原字节。后续接 root 指定的 LS 冻结包独审，与本票和 TG 作者工作分开记录。

