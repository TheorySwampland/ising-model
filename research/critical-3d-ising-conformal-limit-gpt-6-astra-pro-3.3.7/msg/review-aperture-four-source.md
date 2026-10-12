# batch013 AF v2 独立审查冻结交接

日期：2026-10-12 UTC。审查者：**/root/hole_geometry013**。作者：**/root/four_source013**。结论：**完整非贡献者 PASS，严格对应 AF v2**。原题保持 **OPEN**。

主审票在 [work/review-aperture-four-source.md](../work/review-aperture-four-source.md)，完整路径为：

/workspace/scratch/00776053e433/ising-model/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/work/review-aperture-four-source.md

本 handoff 与主审票一起冻结。作者主稿/作者 handoff 未由审者修改，root 可按下列精确版本引用本票；不得把 v1 或今后改变的字节自动替换成 v2。

## 1. 独审范围与主审票身份

主稿全部 **562 LF / 十节 / 定理 AF1–AF7 / 公式 AF1–AF40**、原单 pin 反例、来源与全部边界、作者 v2 handoff **144 LF**，均全文读取并独立重建。三 pin 八模式实际 Gram、重复标签、统一幂次、空间平均两侧和 liminf、有限流 occurrence、真实 posterior 权重、全强度 cubic、维数一致余项、Brownian Itô 链均逐项写入主审票。

| 主审票冻结身份 | 值 |
| --- | --- |
| Bytes | 29901 |
| LF | 352 |
| CR | 0 |
| SHA256 | a3f9e55c682605d23f50614de0357170d2c3e6962529f3fe8869886fbb0467c2 |
| 普通 blob SHA1 | 686cda4f3811d3c9ab79c10855bbc93c0e49050a |

普通 blob 按 SHA1(blob 头与原始字节) 计算，未写入 Git。此 handoff 自身的最终 bytes/LF/CR/SHA256/blob 由外部冻结回执提供，避免自引用。

审者未参与 AF 形成。此前完成的 HG 作者稿由另一个未参与形成者独审，且不是本票采用前提。审查中的 AF34 定义域反馈不归为 AF 共同形成。root 提出的 BS 组合另列于主审票第 10 节，明确归属和假设。

## 2. 认证的作者 v2 与唯一 v1 必修

| 最终认证对象 | Bytes | LF | CR | SHA256 | 普通 blob SHA1 |
| --- | ---: | ---: | ---: | --- | --- |
| work/aperture-four-source.md | 33454 | 562 | 0 | 3e1be65dc6acc609bc10bf390eb23d3f30021eff47010ab1b9e4cfcd94ce16d2 | 68b3d2b25ca79d05ca621799108ea1ebcde2562a |
| msg/aperture-four-source.md | 12785 | 144 | 0 | 03095bca829fe3df6b4903de294eacaddfc577f2e3224606fe0f74010489c18a | bccb071dff9c8f2db9ecb2dd5d0994d1250485a2 |

**必修计数：1，已关闭。** 原定理 AF5 容许零探针；v1 AF34 的除法下界在任一 \(d_r=0\) 时为 \(0/0\)。审者先报 root，再具体通知作者；root 亦唤醒作者，要求作者自行修订和保存历史。作者将 AF34 前条件增加“三个 \(d_r\) 均非零”，并在 handoff 第 8 节记录补丁与 v1 身份。

审者独立核实新句恰出现一次，逆向恢复该句后，主稿完整身份变回 v1：

| 历史对象 | Bytes | LF | CR | SHA256 | 普通 blob SHA1 |
| --- | ---: | ---: | ---: | --- | --- |
| v1 主稿 | 33442 | 562 | 0 | 6f9611954a9771d23222903925283d85f32ab8feb765515f1c524c4e43556bdb | 2e1dc4b2689b28671d6bd1063194b88535b51058 |
| v1 handoff | 10936 | 122 | 0 | 791a259e8ebe7205269e998c4707114a0fc71c456e1ef4b86699a2b4e254a660 | 8b79a9bce458cdb248959cae65a926ab36793488 |

因此主稿仅有这一句条件变化，无别的数学差分。v2 的 AF34 分母至少为 \(\prod_r\|d_r\|_2^2>0\)；任一零探针仍有 AF32 两边等于零的平凡结论。v2 主稿及 handoff 完整重读后签本票，未将旧审身份默迁。

## 3. 可供综合采用的已核结论

**真实三 retained pin。** \(K=\{z_1,z_2,z_3\}\) 是保留 pin，孔是 \(P\setminus K\)。原实际边缘法的线性 Gram 正交化给
\[
 \|N_K\|_2^2=\Gamma_R^2/v,\qquad
 v=1-q^{\mathsf T}C^{-1}q>0,\qquad
 \Gamma_R=\Gamma+2\sum_\ell b_\ell\rho_{\ell j}\rho_{\ell m}.
\]
八模式权重、因子二和 \(v>0\) 全部核清；没有独立公平自旋替换，\(b\) 和 \(\Gamma_R\) 无须满足额外符号。所有重复 pin 四阶张量分量在精确残差 \(R_K\) 后严格为零；近对角仍靠分离支撑排除。

**尺度与两向幅度。** AF4 上包络下，对给定分离紧集和全部充分小实网格，
\[
 \Gamma_R-\Gamma=O(a^{5\Delta}),\quad
 |\Gamma|=O(a^{3\Delta}),\quad
 1-v=O(a^{4\Delta}),
\]
未归一化能量误差 \(O(a^{8\Delta})\)。于是
\[
 \frac{\mathcal K_a^2}{c^6W_a}-Ca^{2\Delta}
 \le\mathfrak E_a\le(B/c^3)\mathcal K_a+Ca^{2\Delta},
 \qquad W_a\to\prod_r\int h_r>0.
\]
正 liminf 及趋零分别两向等价，使用固定非负源、三块固定分离支撑、\(0\le k_a\le B\)。不同三元组没有被当作正交/可加分解。

**Gaussian 观测。** 实际两后验副本密度保留 \(p_t^{-1}\)，一般 \(r\) 份保留 \(p_t^{-(r-1)}\)；强观测端点只有一次原模式权重。先强观测、再穷尽 retained pins 的次序明确。AF32 在全部 \(t>0\) 精确提取原有号 cumulant；AF35 的首项为 \(t^3\|\Gamma\|_{\rm F}^2/6\)，实际密度与全部重复指标因子已支付，余项是 \(C_*M^2t^4k^4\) 且限于 \(tk\le1\)。AF39–AF40 的创新过程、有限 posterior quotient Itô、漂移抵消和 \(L^2\) 端点完整成立。

**有限流。** AF20 的有限自由盒着色证明保留所有 occurrence、对称差及孤立分量。无限态仅借固定有限自旋矩极限得到加权四源连接幅度的极限；不把局部 current 收敛当成无限非局部连接事件收敛。AF21 是两个原流幅度求和后的平方。单 pin 解析例确实排除 noisy 超额单调性与接触信号冒充真实 \(N_K\) 正性。

## 4. root 提议的 BS 综合接口

已另完整读取并核身份：BS 正文 **359 LF** 与完整既有 review **107 LF**。采用的是 **第 7 节定理 BS4、公式 BS27–BS30**；同号的第 3 节公式 BS4 不是该定理。两文件身份载于主审票第 10 节，均与已审版本一致。

在完整 H2 bulk 二点收敛加每个固定有限实 Schwartz bulk 测试族的全实网格 Gaussian 法则极限分支，BS 定理 BS4 给
\[
 (U_a,T_{a,1},T_{a,2},T_{a,3})
 \Longrightarrow
 (\Phi(f),T_0(h_1),T_0(h_2),T_0(h_3))
\]
的联合 Gaussian 极限和全部固定混合矩收敛。特别，统一八阶坐标矩给四次乘积统一可积，所以 \(\mathcal K_a\to0\)，AF17 上侧再给 \(\mathfrak E_a\to0\)。

该组合成立，无须另加一个 trace Gaussian 或 trace 矩公理；归属为 root 提议、reviewer 独立核验。没有给旧 BS 新审票。若未来证明原 AF16 的正 liminf，则在所列 H2 与 bulk 法则前提下排除 Gaussian 分支。AF 本身尚未证明该下界，也未证明 H2 或任何场法则极限。作者仅采用 AP 的谨慎形成范围可保留。

## 5. 完整读取与来源审计

v1 主稿按 LF1–280、281–562 全文读取，handoff 122 LF 全文；v2 主稿 LF1–281、282–562 全文重读，v2 handoff 在一次合并输出截断后单独全文读 144 LF。主审票写完后按 LF1–180、181–352 全文校对。当前 handoff 也在最终冻结前全文回读。

本会话已完整读取 local guide、ENTRY、problem、README 与 fixed remote JSON guide/inputs，未读 AGENTS2。完整 AP 正文 448 LF 与 review 193 LF 在本会话此前已读，采用其已审原条件核和 AF4 所需包络；本次元数据复核显示其身份未变。SI 的既有完整阅读、NC LF1–95 的片段阅读只属于另一任务的读取历史，不在当前新增采用范围。

原始文献：ADC 原 URL 与已有 PDF 文本 LF471–690，实际 p.12 图像；Guo–Wu–Shamai–Verdú 已确认 2010-04-20 v1，文本 LF1–225、344–488、542–632、1450–1535，实际 p.10 图像；2004 submitted 原稿网页返回 LF1061–1548 的相关段，likelihood、分部积分与低 SNR。各链接和采用边界完整列在主审票第 11 节。已核对旧 submitted 的错误二次系数是式 (112)，后文纠错脚注引用的发表版编号为 (91)，AF 未采用该错误系数。

## 6. 执行次数与写入边界

这是当前 AF 独审的独立账本，不合并此前 HG 作者任务：

| 类别 | 实际执行 |
| --- | ---: |
| 新数学程序 | 0 |
| 旧 checker 重跑 | 0 |
| 模拟 / 数值枚举 | 0 / 0 |
| 原始文献 web 工具调用 | 4 |
| 已有原 PDF 页图实际查看 | 2 |
| 本次新增 PDF 下载 / 文本抽取 / 渲染 | 0 / 0 / 0 |
| 元数据与纯文本身份 Python | 4 |

四次元数据 Python 分别用于 v1 作者身份；v2 作者/BS 身份及唯一补丁逆恢复；主审票初始冻结与所有实际采用文件身份；最终主审票、此 handoff 与作者 v2 的冻结回执。每次均按规定使用 uv run --no-project --python "$CODEX_PRIMARY_RUNTIME_PYTHON" python，未运行数学实验或写入旧 cache。

web 一次 find 对“score”未命中，随后在明确 likelihood 段成功定位。一次合并工具输出截断已按实际范围补读，未冒充完整阅读。没有其他失败计算。

唯一仓库写入为本审票两文件。未修改 AF 作者稿、HG、AP、BS、公共综合、其他 unit、本地或 remote guide；未 Git 或 Forum 发布。两文件现在冻结，交 root 完成综合；任何以后修订需另报新身份。

**当前无未关闭必修。** PASS 仅确认 AF v2 的明确原模型恒等式、条件尺度转移和列明的补充结构。完整原题所有要求保留，仍为 **OPEN**。
