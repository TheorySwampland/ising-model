# thermal-score：完整非贡献者独审交接

Unit Ising 3.3.7；batch012；2026-10-12 UTC。审查者：**aperture012**。

**裁定：PASS，严格限于作者 v2 的原模型条件、适用场和三预算。** 本票的完整数学重建保存在 [work/review-thermal-score.md](../work/review-thermal-score.md)。完整原三维最近邻临界非 Gaussian 共形极限仍 **OPEN**。

## 1. 独立性、冻结与唯一修订

本审查者先完成并冻结 aperture 作者稿与交接，随后才按 root 明确指派读取已冻结 TS v1。此前未读或参与 TS 形成，未提供评分、Riccati、几何求和或无限态证明。root 已披露其六面剖面与同温度/跨温度区分的形成性意见，故 TS 不能由 root 或作者自签独立 PASS。

全文读取 v1、作者交接和 checker 后，发现 §9 的执行叙述可能让人误读为四个 case 全部做了副本四指标检查。审查者要求作者准确化：前三例检查全部重复副本指标，立方例 replica_checks=false；四例均做其余 Fisher/GHS/端点/似然校准。作者只改状态版本、该句和交接身份，冻结 v2；数学证明、checker、JSON 未改。审查者已把 **v2 主稿与完整 v2 交接再次全文读完**，本票绑定 v2。

没有数学必修项；没有为修正文句重跑任何程序。审查者只新增：

- work/review-thermal-score.md
- msg/review-thermal-score.md（本文件）

没有修改作者四件、旧文件、其他 unit、共享汇总、Git 或 Forum，没有读取 AGENTS2。此前 aperture 形成属于另一个已冻结任务，不与本独审形成贡献混淆。

## 2. 被审四件的最终身份

源 head 由 root 固定为 **f6a7a55ef8675b83486f9123b1b1ed530279616f**，本地无 .git。本审查只核对实际读取对象，不把 root 的 273 旧叶远端一致性核对冒充自己的完成项。

全部四件 CR=0；Git blob 按标准对象头直接散列，未调用 Git。

| 文件 | bytes / LF | SHA-256 | Git blob SHA-1 |
|---|---:|---|---|
| work/thermal-score.md，v2 | 31050 / 648 | 0757dd6c1704fac761b6f461a020e47afaab6e886868b1e195da6bde8177edce | 996583be3ed60e859e04ef3fff855c8f1757d750 |
| msg/thermal-score.md，v2 | 14599 / 181 | ea43ba1e419f13430b8b57be1dddb7454e2efa89db0349229265b81c9807dc52 | 255ab2e0e37620e08c58901ddab0c7717bc79d24 |
| check/thermal_score.py | 11654 / 279 | 48bca9aeb392181278dfdfec86e2182786b07a179663c38fb880b9e51e83b244 | c1616c3c4aab2f22d5c13215466da6a88b115847 |
| check/thermal_score.json | 5141 / 109 | d020d2fb5513152ed2e941e8c8e18897a07e5e33e099177e67408b766530cfc8 | 8d045ab73f07dc7b5c88056b26e16ffeb16834df |

v1 主稿曾为 30939 bytes / 648 LF，SHA-256 a6738add96e1c605053b6d97d791fd21caffa9783107d331957d3cc784401296，blob c29e770abf5a857410638987081f1811c65adc77。本票不把旧身份保留为最后发表对象。

本审查两份新文件的最终 bytes/LF/CR、SHA-256 和 blob，由全文回读后的只读元数据调用发送给 root；不在交接中嵌入自指 hash。若最终作者字节再变，应重新核对并明确审查覆盖。

## 3. 正式 PASS 的具体内容

| 通过对象 | 实际证明与关键限制 |
|---|---|
| TSc9–13 | 两副本逐配置双射，域配分函数格条件，\(qq\) 递增与 \(t,tt\) 递减，含全部重复指标；要求 \(h\ge0\)，得到所需 GHS |
| TSc14 | 真实中心化复合评分；无 ghost 整体均值平方；保留 \((Am+u)^{\mathsf T}C(Am+u)\)；\(A\) 不要求半正定 |
| TSc17–20 | 在每个有限温度直接微分，正锥逐项 Riccati 与均值反馈；不是 Loewner 序，也不是微分 mgf 上界；相干项三次 resolvent |
| TSc21–23 | 正向 \(\chi^2\)、两倍参数域、精确三角积分；负和零特征值均覆盖 |
| TSc24–27 | 原临界有限盒数据，内部与跨界边各记一次，六面壳层逐对 \(5508C_{\rm IR}R^3\)；\(\Xi_R\le54S_R\)，\(\Xi_R=o(R^5)\) |
| TSc30 | 同温度极端边界夹逼；跨温度正边界中心化似然；源加权均值代价；对任意实际无限 Gibbs 态成立 |
| TSc31–37 | 正 plateau 方差、自由温度二点预算、任意 signed 线性源 DSS、非零条件均值、高矩、平移盒 DLR、真实无限 Schwartz 尾 |
| TSc38–39 | 全场 BL 比较、固定阶全部实混合矩、entire 变换；较弱权重/Sobolev 紧嵌入并连续映入强 \(\mathcal S'\) |
| TSc40 与纯幂 | 所有充分大实 \(N\) 的确定非空三预算窗口，同一个固定 \(c,\Delta\) 在非零有限参考方差下双向转移 |
| TSc41 | 原 NN 两活动点 signed 扩展的有限反例；外场保持固定的 bond 评分；不冒充 \(\beta_c\) 或 TL 的反例 |

最重要的正式条件仍是

\[
 R_N/N\to\infty,\qquad
 \delta_N\sqrt{\Xi_{R_N}}\to0,\qquad
 \kappa_N=N^3a_{\lfloor R_N/2\rfloor}/\Gamma_N\to0.
\]

\(b_R^2\le T_R\le2\Xi_R\) 自动支付最终的两倍参数域和 \(\varepsilon\to0\)。半振幅输运的常数为

\[
 |\nu F-\mu_cF|
 \le3\varepsilon\sqrt{\ell^{\mathsf T}G_R\ell}+3m_R\cdot\ell.
\]

场与矩误差分别为

\[
 C_s(\varepsilon+\kappa+N/R)\operatorname{Lip}(F),
\]
\[
 C_{k,m}\{\varepsilon+(\varepsilon+\kappa)^{1/3}
                    +(N/R)^{m-3}\}\prod_i p_m(f_i).
\]

矩误差的温度项允许 \(1/3\) 次方，不能照搬旧 TL 的线性温度速率。高矩的均值预算是 \(C(\kappa+\varepsilon)\)，没有误设为零。

## 4. 不能从本票推出的内容

- 任意 mixed signed 条件核没有新的 \(\Xi_R\) 似然界；只在同温度序夹逼、DSS 线性源二点截断和真实环境混合中允许任意 signed 外界。
- \(\Xi_R=o(R^5)\) 是相对旧 IR 充分预算的改进，未证明 \(\Xi_R/S_R\to0\)。
- 没有新的 \(a_r\le C(1+r)^{-1/2}\)。缺少这一独立输入，不能无条件写 \(\Xi_R=O(R^4)\) 或 \(\delta R^2\) 的无限态窗口。
- 非空半径选择只用 \(a_r\downarrow0\)，没有多项式 \(R_N\) 上界，因此没有无条件 \(N^{-q}\) 温度宽度，也没有覆盖全部 \(\delta_NN^2\to0\)。
- 整个强 \(\mathcal S'\) 比较不等于整个无限自旋配置的 TV 比较；高矩与真实尾已分别支付。
- TS 不采用 H2，也不证明 H2、固定纯幂存在性、唯一全实网格极限或非 Gaussian。OS/聚类、分离点光滑及完整 Möbius/SCT 仅属于同一极限的条件继承。

## 5. 旧依赖的全文读取与身份

下列六件实际完整读取并核对最终字节，均 CR=0。直接采用的数学在正式 review 重建；本表不授予它们新的独立祖先票。

| 文件 | bytes / LF | SHA-256 | Git blob SHA-1 |
|---|---:|---|---|
| work/thermal-geometry.md | 25565 / 425 | 49603eba88b1edb5fd940c194dc008e0278b50793bbbc7ad81aba12b8e744bb4 | cad1cff7bacbfdcd507762a877721fff029dbc47 |
| work/review-thermal-geometry.md | 13067 / 226 | 6226eb8b27055409eb45158a4f8a20c707eeb3c8471c00a8671e6da2d46ce452 | ebf35c6f7f7a96f9bc0d9be23a2b27a02e1cc1fe |
| work/thermal-window.md | 12564 / 272 | 8a6243bdb25601f4f3df31be602e26e43c97565ebcaa3f6a2841e086df37f03d | cfbaa347d32697447c8daa2804abb9a1c56188cc |
| work/review-thermal-window.md | 17506 / 317 | a1a60501052246b7e73b953a209de53d90fb10d601dcfda43bb8b0ebe5535de2 | 9016ca9feb143af8dcb6c0dc385628802f7b36a6 |
| work/thermal-localization.md | 26377 / 487 | d65acb6b94ba5ec3e138dde1d7c4fdd24e95f03d78154687cbe9ec93c5ca89e0 | 91ba7bc45cf8a3001cea6b875f31a4a2975c0800 |
| work/review-thermal-localization.md | 28168 / 531 | 30adb4f35b6e10fa631784392fd4d077bfd331d5c1366a001e074e07fe7ed18f | b1662cb6c7228fe454b341e06d3b0fc796370371 |

TG：采用重复标签的零场配对和 IR 确定计数，不采用“mgf 函数序可微分”的错误推断。TW：核对同一 \(\Gamma_N\)、固定纯幂及加权拓扑接口；TS 所需固定块方差另由正 plateau 在主稿及本 review 内重证。TL：核对 signed DSS、FKG 半振幅、正边界磁化模量、真实无限块尾与强对偶机制。本审查没有新读 TW 所记其他 unit 的 JB/BS/IR 原始文件，未读旧 TG/TW/TL checker，不扩展那些祖先的直接阅读声明。

当前 AGENTS 临时副本在本审查再次全文读取；此前 AR 任务已完整读取 own ENTRY 与两个 input，本次再次核对其身份不变：

| 文件 | bytes / LF | SHA-256 |
|---|---:|---|
| /tmp/ising337-batch012-current-AGENTS.md | 817 / 30 | 49ff520dbef71839bf31dc590e8e94e1795d5ef27eb247341e09a6d159f16e25 |
| ENTRY.md | 5979 / 67 | 0f48c60de105a45a31f733a54a65ca5700bff9055fb0b71f6dab12701e1a1ce8 |
| input/problem.md | 2354 / 18 | 331b5e45222299eabc7162dc4603c882bae5ebcbda9097b5e1d1ba71caa91634 |
| input/README.md | 1567 / 19 | 3fd0386de280cd236b310f326a26727039022d01bfb79aaa0a317d03d51ae76d |

读取细节：TS v1 分 LF1–220、221–440、441–648 全文读；v2 主稿完整单件输出全覆盖。v2 交接与主稿合并返回时，中段出现 144-token 截断，随后将 181 LF 交接单独全文重读。TL 主稿分 LF1–250、251–487，TL-review 分 LF1–270、271–531 读完；其他四个旧依赖均完整单件输出。没有将截断回执计作完整阅读。

## 6. 原始来源的采用范围

本 TS 独审**新网络访问 0，新原 PDF 渲染 0**。不存在必须重新获取原图才能解决的未决公式歧义，故没有重复作者来源工作。

- DSS：本审查者在同批 AR 阶段已直接核读 arXiv:2107.09243v3 原 PDF 的有限模型、Theorem 1.1、Corollary 1.3、Remarks 1.2/1.4，renderer LF38–141，另实际读至 LF406。TS 阶段通过完整 TL 及正式 review 核对采用范围。没有声称自己又读完原始全部双归纳证明。
- Duminil-Copin–Panis 与 ADS：采用 TG/TL 与完整正式 review 绑定的原 NN 临界 IR 点态界及临界 plus 磁化消失。来源版本、模型及已阅读范围在被审作者交接和旧正式 review 中完整保留；本票不冒称新读其全部长证明，也不新增临界磁化指数。
- Percus–Lebowitz：作者读六页原 PDF 提取文本；OCR 缺损且截图只有占位，其回执不构成图像验证。本票独立重建所需有限格条件、副本因子、重复指标和中心化评分，没有用损坏 OCR 的公式作唯一依据，不重复声明历史首创。

本审查者此前 AR 的 CMR 四页原图核对不是 TS 的来源工作；AR 与 TS 的新论文阅读和执行次数分别记录。原始数学归属没有被隐藏，且没有把作者的读取冒充审查者直接获取。

## 7. Checker 与实际执行数

新源码 279 LF 与 JSON 109 LF 已逐行读完。归档回执为一次作者执行：2026-10-12T00:36:13.136549+00:00 至 00:36:14.096261+00:00，Python 3.12.14，execution_index=1，PASS / 3845 exact assertions，failure=null。只读 hash 核对确认回执 source_sha256 与现有源码一致。

准确范围是前三例 replica_checks=true、八点立方 false。四例均核对两个有限端点的 GHS、covariance、Fisher 和均值响应；均做 Riccati/均值端点与两倍似然的有理放宽。副本展开保留重复标签后作 XOR。两点全正例另核对相干项不能全删，signed 两点例只反驳不合法的 signed 复合评分扩展。

按源码静态循环核清分项断言为 127、1334、1334、1044、6，合计 3845。这不是新运行，也不是 3845 个一般定理。端点参数以 \(\operatorname{atanh}t\le t/(1-t^2)\) 放宽，谱半径以非负 \(GA\) 行和放宽，指数以 \(e^q-1\le q/(1-q)\) 放宽；检查不等于精确连续路径数值认证。一般路径、六面尺度与无限体积均由解析证明支付。

**本独审：新数学程序 0；作者 checker 重跑 0；旧 checker 重跑 0；模拟 0；旧 pyc 删除 0。**

本独审至最终冻结只有 **2 次只读 Python 元数据调用**：一次核对作者四件、六件旧依赖和题面身份及 JSON 内源码 hash；一次在两份审查全文回读后核对最后冻结身份。全部使用

    uv run --no-project --python "$CODEX_PRIMARY_RUNTIME_PYTHON" python

实际 runtime 为 Python 3.12.14。没有导入或执行作者 checker，没有新增数学 .py/.json。此前 AR 作者任务的 3 次文本/元数据调用不计入 TS 独审的 2 次。

## 8. 交给 root 与组装审计者

请将本完整 review 与本交接视为**一张** TS 非贡献者数学票。root 的 TS 综合读取与其他旧票不代替或叠加本票。正式绑定作者 v2 及其同一源码回执；准确保留三预算、\(\Xi_R=o(R^5)\)、signed 限制、cube 检查开关和原题 OPEN。

没有悬而未决的作者必修项，也没有请求额外数值执行。新的更细温度返回接口已经可用；固定纯幂与完整非 Gaussian 共形极限仍需独立的新数学输入。
