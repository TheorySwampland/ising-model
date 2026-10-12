# batch013 作者交接：原孔响应、三 pin 预测与原四源

日期：2026-10-12 UTC。作者：`/root/four_source013`。版本：**v2**。本文件是形成者交接，**不是独立审查或 PASS**。主稿 v2 已冻结，交由未参与形成的 `hole_geometry013` 对修订版本独审签票；v1→v2 的一项必修反馈及旧身份见第 8 节。完整原题保持 **OPEN**。

## 1. 冻结对象与 intake

主稿相对本 unit 为 `work/aperture-four-source.md`，完整路径：

`/workspace/scratch/00776053e433/ising-model/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/work/aperture-four-source.md`

| 主稿 v2 身份 | 值 |
| --- | --- |
| bytes | 33454 |
| LF | 562 |
| CR | 0 |
| SHA256 | `3e1be65dc6acc609bc10bf390eb23d3f30021eff47010ab1b9e4cfcd94ce16d2` |
| 普通 Git blob SHA1 | `68b3d2b25ca79d05ca621799108ea1ebcde2562a` |

普通 blob 按 `SHA1("blob " + 十进制字节数 + NUL + 原始字节)` 计算，没有写入 Git 对象。此 handoff 自身的最终 bytes/LF/CR/SHA256/blob 另由冻结回执提供，避免自引用哈希。

固定 remote intake 为 `63a39a234d604e289221b6c7de66893e6e23f8b2`；own tree 为 `64be9426de70f020347ce52de34104570dd235ef`，294 叶。已全文读取本地 `AGENTS.md`、本 unit 的 `ENTRY.md`、`input/problem.md`、`input/README.md`，以及 `/tmp/ising337-batch013-inputs.json` 中固定 remote 的完整 guide/inputs。本地 guide 与固定 remote 的兼容措辞版本都只读保留。没有读 `AGENTS2.md`。

本次全文读取 `work/aperture-response.md`（448 LF）与 `work/review-aperture-response.md`。第一次合并读取 AP 的输出截断后，已按 LF1–220、221–448 补齐主稿；review 全文已读。采用的是它们既有的无限条件核、真实 pin 抽样权重、全平面反射条件独立及 AR4 中的 H2 包络。没有为 SI、NC 或其祖先补发审查票。旧 matching-currents/current 材料仅按具体疑点查阅；截断的长合并输出不计作全文读取，本稿的有限 current 证明自行完整重建。

## 2. 最主要的新精确命题

记原态为题面指定的三维临界无限自由态 \(\mu\)。固定三个平面 pin \(K=\{z_1,z_2,z_3\}\)，以实际 pin 法定义 \(X=(\tau_{z_1},\tau_{z_2},\tau_{z_3})\)、\(C=E XX^{\mathsf T}\)、\(g=E XU\)、\(b=C^{-1}g\)。令
\[
 N_K=E(U\mid X)-b^{\mathsf T}X,\qquad R_K=U-b^{\mathsf T}X.
\]
AP 的真实孔响应给
\[
 \|N_K\|_2^2=\mathcal C_P(U,U)-\mathcal C_{P\setminus K}(U,U)-g^{\mathsf T}C^{-1}g.
\]
这里孔是 **\(P\setminus K\)**：保留三个 pin，其他平面点全部开孔；不能误读成三个小孔。

正文 AF6–AF8 在实际八模式边缘法下证明
\[
 \|N_K\|_2^2=\frac{\Gamma_R^2}{1-q^{\mathsf T}C^{-1}q},\qquad
 \Gamma_R=\Gamma+2\sum_{\ell=1}^3b_\ell\rho_{\ell j}\rho_{\ell m},
\]
其中 \(q=(\rho_{23},\rho_{13},\rho_{12})\)、\(\Gamma=\kappa_\mu(U,X_1,X_2,X_3)\)，\(\{j,m\}\) 为其余两个指标。关键只是三点奇函数空间的四维字符结构、实际 Gram 正交化与有限能量全支撑。没有把 pin 法换成独立公平自旋。

AF9 进一步精确证明，对任意有限 \(K\)，\(\kappa(R_K,X_i,X_i,X_j)=0\)。raw \(U\) 则有 \(\kappa(U,X_i,X_i,X_j)=-2g_iC_{ij}\)。它消去完全重复指标，不能代替近对角排除。

## 3. 原四源自然尺度与分离空间平均

仅在正文式 AF4 的 H2 包络前提下，对固定 bulk 测试函数 \(f\) 及彼此保持固定正物理距离的三个 pin，正文证明
\[
 \Gamma_R-\Gamma=O(a^{5\Delta}),\quad
 1-q^{\mathsf T}C^{-1}q=1+O(a^{4\Delta}),\quad
 |\Gamma|=O(a^{3\Delta}).
\]
所以 AF14 在所有充分小实网格上成立：
\[
 \left|a^{-6\Delta}\|N_K[U_a(f)]\|_2^2
        -[a^{-3\Delta}\kappa(U_a(f),\tau_{z_1},\tau_{z_2},\tau_{z_3})]^2\right|
 \le C a^{2\Delta}.
\]

对三个两两分离的非负平面权重 \(h_1,h_2,h_3\)，AF15–AF19 定义实际三 pin 能量平均 \(\mathfrak E_a\) 及有号原累积量亏损 \(\mathcal K_a=-\kappa(U_a,T_{a,1},T_{a,2},T_{a,3})\)。精确比较为
\[
 \frac{\mathcal K_a^2}{c^6W_a}-Ca^{2\Delta}
 \le\mathfrak E_a\le\frac{B}{c^3}\mathcal K_a+Ca^{2\Delta},
 \qquad W_a\longrightarrow\prod_r\int h_r>0.
\]
由此正 liminf 与趋零分别等价。平方到有号幅度的转移实际使用了原零场 current 的非正四点符号、分离支撑上的一致归一化上界、以及非负探针；没有对 signed 探针套用这个结论。

**最小未付输入：证明原量 \(\liminf_{a\downarrow0}\mathfrak E_a>0\)。** AP 的正容量、完整平面非线性余量正性和小孔稳定性都未推出它。不同三 pin 条件预测未被证明可加或构成具有定量下界的分解。即使证明了该输入，平面混合矩到题面全部三维 Schwartz 场非 Gaussian 性的 trace/体积平滑及矩极限接口仍须支付。固定规范、纯幂归一化、全实网格极限、全部 Schwartz 混合矩、全 OS 与聚类、光滑分离核及完整 Möbius/SCT 要求均未结案。

## 4. Gaussian 补充结构及不可省略的权重

正文第 6–8 节从一次原态样本定义 \(Y_t=\sqrt tX+Z\)。单自旋的定长性质使后验恰为原 Ising 场上的 signed 局部磁场 tilt。两后验副本的联合密度含
\[
 \phi(y)L(\sigma^1,y)L(\sigma^2,y)/p(y),
\]
而不是省去分母后的乘积。强观测端点是 \(\sum_\eta\mu(X=\eta)\mu(\cdot\mid\eta)^{\otimes2}\)，仅有一份原模式权重；正文给出有限 pin 的显式判错界，并明确先取强观测极限、再穷尽 pins，未交换网格极限。

密度梯度修正量
\[
 \mathfrak S_t(U)=m_U+t g^{\mathsf T}m_X-\sqrt t g^{\mathsf T}Y_t
\]
在所有 \(t>0\) 都满足原有号四源提取式 AF32：
\[
 E\!\left[\mathfrak S_t(U)\prod_{r=1}^3(d_r^{\mathsf T}Y_t)\right]
   =t^{3/2}\kappa_\mu(U,d_1^{\mathsf T}X,d_2^{\mathsf T}X,d_3^{\mathsf T}X).
\]
三个 \(d_r\) 均非零且支撑分离时，噪声投影独立且分母二次矩有 AF34 的精确乘积式，除法下界有定义。这提取的是有号幅度；正 detector 范数不保证该指定 cubic 投影非零。

弱观测定理 AF6 完整证明 \(t^3\|\Gamma\|_{\rm F}^2/6\) 系数。对 \(k\) 个原 pin、\(|U|\le M\)，两个能量的总绝对余项至多 \(C_*M^2t^4k^4\)，限于 \(tk\le1\)。源 \(U_a\) 的 \(M_a\le C_fa^{-\Delta}\)，故除以 \(t^3\) 后误差至多 \(C_fa^{-2\Delta}t k_a^4\)。正文给出维数一致的第五阶导数与真实观测密度校正证明，没有用固定 pin 的 \(O(t^4)\) 外推宏观尺度。

AF39–AF40 给同一 posterior 中的正 Itô 积分，特别
\[
 \|N_K\|^2=\int_0^\infty E|\operatorname{Cov}(R_K,X\mid\mathcal F_s)|^2\,ds.
\]
积分可能由其他观测强度承载，不能回推零场三次系数正下界。正文的原单 pin 解析校准给 \(N_{\{z\}}=0\)，但每个有限强度的 noisy 超额严格为正，首项完全由 \(\kappa(U,X,X,X)=-2g\) 接触项产生。由此排除 noisy 超额单调性和“正弱信号即真实非线性”的捷径。

## 5. 原 current 的精确使用范围

第 5 节 AF20 在包含源的有限自由盒中完整重建因子二的 switching 公式。对每个固定总流给边拷贝着色，可行源的纤维数为 \(2^{M-|V|+c(m)}\)，其中 \(c(m)\) 包含孤立顶点。重复源按 label occurrence 计数、源集合按对称差计算。三种两两配对可行数在四源全连通时为三、分成二加二时为一。

无限原态仅通过固定有限自旋四元组的自由盒矩极限使用：不含前置因子二的加权连接量趋于 \(-\kappa_\mu/2\)。有限线性 \(U\) 再有限求和即可，每个固定 \(a\) 的 bulk 源属于此范围。没有把局部弱 current 极限的非局部连接事件与这个极限未经尾控制地等同。AF21 的四源平方也是“原二流幅度求和之后的平方”，不是 AP 条件分歧簇，也不是一个新四副本事件概率。

## 6. 实际原始来源读取、失败与归属

| 原始来源 | 实际读取范围及采用边界 |
| --- | --- |
| Aizenman–Duminil-Copin, [arXiv:1912.07973v4](https://arxiv.org/pdf/1912.07973v4) | 网页 renderer LF542–740，§3.1–3.2，模型/权重、switching、四点式与无限体积说明；本地原 PDF 印刷 p.12 已渲染并实际查看。只采用维数无关的有限结构，不采用四维 triviality 多尺度证明或未读附录。 |
| Guo–Wu–Shamai–Verdú, [arXiv:1004.3332](https://arxiv.org/pdf/1004.3332) | 下载首页确认为 2010-04-20 v1。模型与 posterior 公式、Hermite 求导段、§IV.A (61)–(67) 的低信号公式及纠错脚注、Appendix E 推导；印刷 p.10 已渲染并实际查看。本地文本 LF1–225、344–488、542–632、1450–1535 分段读取；344–488 曾在长合并输出中截断，冻结前已独立补读。未宣称整篇或全部附录已读。 |
| Guo–Shamai–Verdú, [2004 submitted 原稿](https://web.mit.edu/6.454/www/www_fall_2004/latticedecoding/GuoShamaiVerduSubmitted.pdf) | likelihood/score 与 low-SNR 段。旧稿低信号二次系数被上列 v1 脚注明确纠错；没有采用该旧系数。没有下载这份稿件。 |

来源下载及渲染保存在 `/tmp/ising337-four-source013/`。网页两次 screenshot 仅返回文字占位，不能算图像阅读；后来由本地 `pdftoppm` 加实际图像查看补足上述两页。arXiv v2 及 Yale/Northwestern 作者 PDF 的若干打开尝试失败，没有读取内容或采用其结论。没有用搜索摘要代替某个关键证明。

一般 Gaussian 估计、score 恒等式、Hermite 展开与 random-current switching 都是既有数学结构，不声称首创。混合向量的原四源系数组织、全强度 cubic 提取、真实孔的强观测端点、三 pin Gram 公式和分离平均比较在本作者分支自主推导。root 最初只给开放问题，后续询问针对余项量词、接触项、分离范围与 current 极限边界，未提供这些证明步骤。指定 reviewer 未参与形成。

## 7. 执行账本与独审请求

新数学程序 **0**；旧 checker 重跑 **0**；模拟 **0**；数值枚举 **0**。所有公式、符号与二/六的常数均解析推导。两份 PDF 下载、文本抽取、两页渲染和图像查看属于来源阅读。元数据 Python 仅计算字节数、换行数和哈希，均使用规定的 `uv run --no-project --python "$CODEX_PRIMARY_RUNTIME_PYTHON" python ...`。

唯一仓库写入为本主稿及本交接；没有修改 root/shared、其他 unit、旧稿、规则或 intake，没有 Git/Forum 发布。作者已全文校对主稿及本交接，这不构成独立审查。

请独审者全文读取冻结主稿与本 handoff，并自行核验所有主张和证明，尤其：实际 pin Gram 权重与接触消除；AF14 的统一尺度幂次；AF17 的空间权重与两向比较；有限流的重复 occurrence 和体积范围；真实 posterior 分母；AF32 的原 cumulant 而非 posterior cumulant；AF35 的维数界与实际密度修正；AF39–AF40 的过滤及端点。任何修订将生成新冻结身份，旧身份的审查结论不得自动迁移。

## 8. v1→v2：一项独审必修及精确补丁

独审者 `hole_geometry013` 的反馈经 root 传达：定理 AF5 容许任意 \(d_1,d_2,d_3\)，而原 AF34 只要求支撑不交；若任一 \(d_r=0\)，其除法下界成为 \(0/0\)。这是 **一项必须修正的定义域遗漏**，本批不能记成零修订。

主稿唯一补丁是 AF34 前的条件句：

```diff
-若三个 \(d_r\) 的格点支撑互不相交，则三个投影噪声独立，且
+若三个 \(d_r\) 均非零且其格点支撑互不相交，则三个投影噪声独立，且
```

新条件使分母至少为 \(\prod_r\|d_r\|_2^2>0\)。任一探针为零时，AF32 两侧仍同为零；定理 AF5 保留任意探针的原范围。没有改其他数学语句、公式、证明或采用接口。本 handoff 同步收紧 AF34 的概述，并记录版本、身份及此项修订；未将作者修补当成独立 PASS。

通过将 v2 主稿中上述唯一替换反向还原，原始字节的 SHA256 精确恢复为下列 v1 值，从而核验主稿只有这一个补丁。该核验属于文本身份核验，没有增加数学运行。

| 历史 v1 文件 | bytes | LF | CR | SHA256 | 普通 Git blob SHA1 |
| --- | ---: | ---: | ---: | --- | --- |
| `work/aperture-four-source.md` | 33442 | 562 | 0 | `6f9611954a9771d23222903925283d85f32ab8feb765515f1c524c4e43556bdb` | `2e1dc4b2689b28671d6bd1063194b88535b51058` |
| `msg/aperture-four-source.md` | 10936 | 122 | 0 | `791a259e8ebe7205269e998c4707114a0fc71c456e1ef4b86699a2b4e254a660` | `8b79a9bce458cdb248959cae65a926ab36793488` |

这些历史身份保留为 v1 记录，不与第 1 节及最终回执的 v2 身份混用。v2 仍由未参与形成者独立决定审查票；完整原题仍为 OPEN。
