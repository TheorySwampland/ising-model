# thermal-score：batch012 作者冻结交接

作者 thermal_score012；2026-10-12 UTC。固定输入 head `f6a7a55ef8675b83486f9123b1b1ed530279616f`；原 own273 字节身份由 root 提供并已固定。未使用 `.git`、Git 或 Forum。本交接只报告本分支实际证明和执行。

**作者包 v2 已冻结，待非贡献者独审；完整原题仍 OPEN。**

## 1. 最强新增命题

有限铁磁 Ising、非负场 \(h\ge0\)、对称逐项非负且零对角的二次源 \(A\)、非负线性源 \(u\)，记均值 \(m\)、截断协方差 \(C\)。主稿 TSc14 完整证明

\[
 \operatorname{Var}_h\big(\tfrac12\sigma^{\mathsf T}A\sigma+u\cdot\sigma\big)
 \le\tfrac12\operatorname{Tr}(ACAC)+(Am+u)^{\mathsf T}C(Am+u).
\]

证明使用 Percus 两副本的分歧集合、域配分函数 FKG、递增的 \(qq\) 与递减的 \(t,tt\)，覆盖全部重复指标。经典方法归于 Percus–Lebowitz，不主张历史首创。这里的新应用是原临界最近邻正边界的真实温度评分、路径反馈和无限态窗口。

对耦合与外场同时增加的路径 \(J+sA,h+su\)，以起点的零场二点矩阵 \(G\) 定义 \(B=G^{1/2}AG^{1/2}\)、\(b=\|B\|\)、\(v=Am_0+u\)、\(w=G^{1/2}v\)。TSc17–20 用直接微分和正锥 ODE 比较证明

\[
 G_s\le G^{1/2}(I-sB)^{-1}G^{1/2},
\]
\[
 I_s\le\tfrac12\operatorname{Tr}\{B^2(I-sB)^{-2}\}
       +w^{\mathsf T}(I-sB)^{-3}w,
 \qquad 0\le sb<1.
\]

这条 Fisher 路径界具有独立证明，没有微分 TG 的函数上界。TSc22 逐特征值精确积分两倍似然；负特征值和零特征值连续延拓均保留。粗式为

\[
 \log(1+\chi^2(\mu_\delta\Vert\mu_0))
 \le\frac{\delta^2(T/2+W)}{(1-\delta b)(1-2\delta b)},
 \qquad 0\le2\delta b<1.
\]

原临界盒取 \(G_R=\mu^f_{R,c}(\sigma\sigma^{\mathsf T})\)、\(m_R=\gamma^+_{R,c}(\sigma)\)、\(k_x=6-\deg_{\Lambda_R}x\)。新预算为

\[
 \Xi_R=\tfrac12\operatorname{Tr}(A_RG_RA_RG_R)
       +(A_Rm_R+k)^{\mathsf T}G_R(A_Rm_R+k).
\]

正与负边界具有上述 \(\chi^2\) 界。这里保留真正的线性相干成本，而不再承担 TL ghost Gaussian 代理的整体均值平方项。

按整个深度剖面、逐对壳层作切向 IR 求和得到 TSc25–27：

\[
 \Xi_R\le25758C_{\rm IR}^2R^4+
 198288C_{\rm IR}R^3H_R^2=o(R^5),
 \qquad H_R=1+\sum_{j=0}^{R-1}a_j=o(R).
\]

常数来自每对壳层的 \(5508C_{\rm IR}R^3\) 界。另有 \(\Xi_R\le54S_R\)，所以旧 TL 的完整充分窗口被包含。只证明相对于旧 IR 充分预算 \(R^{5/2}\) 的严格 little-o 改进，未证明 \(\Xi_R/S_R\to0\)。

## 2. 真无限态的新返回机制

对任意真实 \(\nu\in\mathcal G(\beta_c+\delta,0)\)，在相同温度将其有限盒边缘夹在正负边界之间。跨温度只用正边界的似然和中心化 Cauchy–Schwarz。

若 \(F\) 单坐标全振幅至多 \(2\ell_x\)，TSc30 证明

\[
 |\nu F-\mu_cF|
 \le3\varepsilon\sqrt{\ell^{\mathsf T}G_R\ell}+3m_R\cdot\ell,
 \qquad\varepsilon^2=e^{q_{R,\delta}}-1.
\]

上侧正边界源均值按临界源方差控制，不是逐点误差乘活动体积。这使归一化源的温度代价保持 \(\varepsilon\)，随后由任意 signed 场的 DSS 二点截断比较获得全部线性源高矩。

保持 TG/TW/TL 的同一参考方差 \(\Gamma_N\)，对任意 \(\nu_N\in\mathcal G(\beta_c+\delta_N,0)\)，所有充分大实数 \(N\) 的条件

\[
 R_N/N\to\infty,\qquad
 \delta_N\sqrt{\Xi_{R_N}}\to0,\qquad
 \kappa_N=N^3a_{\lfloor R_N/2\rfloor}/\Gamma_N\to0
\]

给整个强 \(\mathcal S'\) 场律、所有固定阶实 Schwartz 混合矩、有限源 entire 变换在复紧集上的比较。场 BL 误差为 \(C(\varepsilon+\kappa+N/R)\)；矩误差为

\[
 C_{k,m}\{\varepsilon+(\varepsilon+\kappa)^{1/3}
          +(N/R)^{m-3}\}\prod_i p_m(f_i).
\]

矩的 \(1/3\) 次方来自同温度有序耦合的 \(L^1\)–\(L^4\) 插值，未冒用旧 TL 的线性温度矩速率。真实无限尾由平移盒 DLR、高矩和逐块 Minkowski 支付。强 \(\mathcal S'\) 使用不同权重和低一个 Sobolev 阶的紧嵌入；没有把 Hilbert 大球当作自身范数紧集。

同一固定 \(c>0,\Delta\in(1/2,1)\) 的纯幂规范，在任一侧已经具有非零有限参考方差及全部混合矩时双向转移。非 Gaussian、OS/聚类和 Möbius 等只有同一极限的条件继承，没有在本稿生成。

## 3. 三个范围与明确禁止项

| 范围 | 可用结论 | 不可静默使用的结论 |
| --- | --- | --- |
| 有限零场 | TG 配对；TSc17–23 的独立 Riccati/Fisher 路径；\(W=0\) | 不从任意 mgf 函数序微分得正参数 Fisher 序 |
| 非负场及正固定边界；全负边界由全体翻转 | TSc14、路径、\(\Xi_R\) 似然与剖面局部化 | 不删除 \((Am+u)^{\mathsf T}C(Am+u)\) |
| 任意混合正负外界 | 旧 TL 的统一 \(S_R\) 似然；DSS 线性源截断界；同温度随机序；本稿无限态返回 | 不把正场四点或新 \(\Xi_R\) 条件似然直接推广 |

最后两行中的独立性区别是数学适用条件，不是措辞区别。TSc41 给原 NN 两活动点、固定外邻和 \((3,-3)\)、\(\tanh\beta=1/8\) 的严格 signed 反例：只改变内部 bond、外场固定时，错误的正场复合代理小于真实 bond Fisher。严格差为

\[
 \frac{228556498321261918080}{10886831904068833679521}>0.
\]

这不是在 \(\beta_c\) 的数值结论，也不是 TL 的反例。全正外邻 \((5,5)\) 的同一原 NN 图另核对了相干项不能全部删掉。

跨温度 GKS 关联函数单调性不是完整配置测度的随机序；本稿未作该推断。H2 不被认作 \(a_r\le C(1+r)^{-1/2}\) 的证明；若将来另证该幂律，才有 \(\Xi_R=O(R^4)\)。目前没有无条件的多项式 \(R_N\)、\(N^{-q}\) 温度宽度或完整 \(\delta_NN^2\to0\) 窗口。

## 4. 已读范围与采用依赖

任务开始先全文读 `/tmp/ising337-batch012-current-AGENTS.md`、本 unit `ENTRY.md`、`input/problem.md`、`input/README.md`。先自主形成复合评分/Riccati 候选，再全文读以下实际采用文件；初次合并输出截断，随后分段补齐。

| 实际采用文件 | 全文读取范围 | 采用内容 |
| --- | --- | --- |
| `work/thermal-geometry.md` | LF1–425 | 零场全重复指标配对、IR 的 \(b,T\) 计数；禁止从函数序微分 |
| `work/review-thermal-geometry.md` | LF1–226 | 对应完整审查及上述限制 |
| `work/thermal-window.md` | LF1–272 | 同一参考方差与固定规范返回接口 |
| `work/review-thermal-window.md` | LF1–317 | 对应完整审查 |
| `work/thermal-localization.md` | LF1–487 | signed DSS、FKG 半振幅、真实无限尾、权重紧性接口及 \(a_r\) 边界代价 |
| `work/review-thermal-localization.md` | LF1–531 | 对应完整审查；不以 PASS 代替正文证明 |

本稿将实际新增部分逐式重证；正 plateau 控制固定倍数临界块方差的覆盖论证也在 TSc31 重证。没有读取其他 unit、AGENTS2 或以其他本批未冻结稿为输入。三个旧 review handoff 曾读取作为定位与身份辅助，数学采用和完整读毕声明以上述六个完整正文为准。

### 原始来源实际获取

| 来源 | 本次真正读到的范围与采用内容 | 工具回执 |
| --- | --- | --- |
| Lebowitz, *GHS and other Inequalities*, CMP 35 (1974), 87–92, DOI 10.1007/BF01646608；[作者 PDF](https://sites.math.rutgers.edu/~lebowitz/PUBLIST/jll.pub_101.pdf) | 六页全文的 202 renderer LF 提取文本；重点 §2 Percus 变量、分歧因子化和域 FKG。OCR 公式缺损；所用公式、重复指标和 GHS 自行重证。 | `turn425view0`；截图 `turn427view0`–`turn427view2` 及重取 `turn428view0` 只给 `<<ImageDisplayed>>` 占位，没有成功看到页面图像，不能计为视觉核对 |
| Ding–Song–Sun, [arXiv:2107.09243v3 PDF](https://arxiv.org/pdf/2107.09243), 页首 2022-03-28 | renderer LF0–157，模型、Theorem 1.1、Corollary 1.3 (1.4)、Remark 1.4；采用任意 signed 有限外场二点截断比较。本次未重读完整 §2–3 证明。 | `turn425view1`；已有采用论证同时由完整 TL/TL-review 检查 |
| Duminil-Copin–Panis, [arXiv:2404.05700v2](https://arxiv.org/html/2404.05700v2), 2025-01-10 | 实际采用 LF33–79，模型、无限自由态、引言与 (1.6) IR 语境；工具后续返回文本未作新前提。 | `turn432view0` |
| Aizenman–Duminil-Copin–Sidoravicius, [arXiv:1311.1937v3 PDF](https://arxiv.org/pdf/1311.1937), 页首 2014-06-29 | 核对版本、模型/free/plus、C1–C4、Theorem 1.2 语境、§1.4 Corollaries 1.4–1.5 与 NN 三维应用，采用 \(m^+(\beta_c)=0\)。未读完 33 页证明。 | `turn432view1`；`turn433view0`–`turn433view3`；明确补充模型 `turn438view0` LF0–103、`turn438view1` LF29–190、`turn438view2` LF33–206。`turn433view1` 的命中语境含 LF363–465。 |

只采用以上原始数学来源；不将摘要或旧审查标签当作新定理。root 若要在公开答复中使用网页引用，需要自行打开相应来源确认。

## 5. 一次新有限检查

`check/thermal_score.py` 用 `fractions.Fraction`，不作浮点数学比较。唯一执行命令为任务指定的

```sh
uv run --no-project --python "$CODEX_PRIMARY_RUNTIME_PYTHON" python check/thermal_score.py
```

执行始于 `2026-10-12T00:36:13.136549+00:00`，结束于 `2026-10-12T00:36:14.096261+00:00`；Python 3.12.14；`execution_index=1`；**3845 exact assertions，PASS**。完整回执 `check/thermal_score.json`。执行后没有改 checker 源码。

四个正场原 NN 校准是：相邻两点外邻计数 \((5,5)\)、方形 \((4,4,4,4)\)、方形 \((0,2,4,2)\)、立方单元全 \((3,\ldots,3)\)。两个方形和两点检查全部重复指标 \(qq,qqt,qqtt\) 及评分重构；立方未枚举全部副本四指标。四个情形均检查基准与端点 GHS、covariance、Fisher、均值响应、Riccati/均值 resolvent 端点和两倍似然的有理放宽。另检查上节 signed 反例。

温度参数是 \(\tanh\beta=1/8\) 或 \(1/4\)，\(\tanh\delta=1/1009\)；\(\delta\le t/(1-t^2)\)、谱半径的行和上界与 \(e^q-1\le q/(1-q)\) 提供有理放宽。它校准有限公式风险，不替代一般证明，不估计临界温度。

**新数学程序执行 1；旧数学程序执行 0；模拟 0；旧 pyc 删除 0。** 后续读文件、字节哈希与元数据运算不计数学检查重跑。主稿和 checker/json 已完整读回；无需再跑旧程序。

## 6. 文件身份与冻结点

全部所列文件 CR=0；LF 数等于下表。Git blob SHA1 由 `sha1(b"blob "+长度+b"\0"+原字节)` 直接计算，未运行 Git。

| 文件 | bytes / LF | SHA256 | Git blob SHA1 |
| --- | --- | --- | --- |
| `work/thermal-score.md` v2 | 31050 / 648 | `0757dd6c1704fac761b6f461a020e47afaab6e886868b1e195da6bde8177edce` | `996583be3ed60e859e04ef3fff855c8f1757d750` |
| `check/thermal_score.py` | 11654 / 279 | `48bca9aeb392181278dfdfec86e2182786b07a179663c38fb880b9e51e83b244` | `c1616c3c4aab2f22d5c13215466da6a88b115847` |
| `check/thermal_score.json` | 5141 / 109 | `d020d2fb5513152ed2e941e8c8e18897a07e5e33e099177e67408b766530cfc8` | `8d045ab73f07dc7b5c88056b26e16ffeb16834df` |
| `work/thermal-geometry.md` | 25565 / 425 | `49603eba88b1edb5fd940c194dc008e0278b50793bbbc7ad81aba12b8e744bb4` | `cad1cff7bacbfdcd507762a877721fff029dbc47` |
| `work/review-thermal-geometry.md` | 13067 / 226 | `6226eb8b27055409eb45158a4f8a20c707eeb3c8471c00a8671e6da2d46ce452` | `ebf35c6f7f7a96f9bc0d9be23a2b27a02e1cc1fe` |
| `work/thermal-window.md` | 12564 / 272 | `8a6243bdb25601f4f3df31be602e26e43c97565ebcaa3f6a2841e086df37f03d` | `cfbaa347d32697447c8daa2804abb9a1c56188cc` |
| `work/review-thermal-window.md` | 17506 / 317 | `a1a60501052246b7e73b953a209de53d90fb10d601dcfda43bb8b0ebe5535de2` | `9016ca9feb143af8dcb6c0dc385628802f7b36a6` |
| `work/thermal-localization.md` | 26377 / 487 | `d65acb6b94ba5ec3e138dde1d7c4fdd24e95f03d78154687cbe9ec93c5ca89e0` | `91ba7bc45cf8a3001cea6b875f31a4a2975c0800` |
| `work/review-thermal-localization.md` | 28168 / 531 | `30adb4f35b6e10fa631784392fd4d077bfd331d5c1366a001e074e07fe7ed18f` | `b1662cb6c7228fe454b341e06d3b0fc796370371` |
| current AGENTS 临时副本 | 817 / 30 | `49ff520dbef71839bf31dc590e8e94e1795d5ef27eb247341e09a6d159f16e25` | `0f0b092d419aeb62b1cccce22a8c66929b38e05a` |
| `ENTRY.md` | 5979 / 67 | `0f48c60de105a45a31f733a54a65ca5700bff9055fb0b71f6dab12701e1a1ce8` | `347462557b94dbc2fe74460f361b75fd25f2c179` |
| `input/problem.md` | 2354 / 18 | `331b5e45222299eabc7162dc4603c882bae5ebcbda9097b5e1d1ba71caa91634` | `30a1064c0386821a8a3653fa52eb0e8791b92a76` |
| `input/README.md` | 1567 / 19 | `3fd0386de280cd236b310f326a26727039022d01bfb79aaa0a317d03d51ae76d` | `02994cf624af7409a69c93abdee6c6632034bc06` |

本交接自身不嵌入自身摘要；与主稿、py/json 的包身份另以外部元数据发给 root。元数据临时回执 `/tmp/ising337-thermal-score012-author-freeze.json` 不作为数学证据。

## 7. 独审要求与贡献边界

非贡献者 aperture012 在完整读取 v1 后要求准确化主稿执行叙述：前三例检查全部副本重复指标，立方例未做副本四指标枚举；四例均做其余 Fisher/GHS/端点/似然检查。作者按此修为 v2，并同步冻结表及版本标记。没有改数学证明、checker 或 JSON，没有增加数学执行。v1 主稿曾为 30939 bytes / 648 LF，SHA256 a6738add96e1c605053b6d97d791fd21caffa9783107d331957d3cc784401296；正式独审应绑定本交接表中 v2。

请独立重建 TSc9–14 的分歧集合格条件、全部重合标签和正场要求；TSc17–23 的正锥而非 Loewner 比较、均值路径反馈、两倍域和精确谱积分；TSc25–27 的整个剖面空间求和；TSc30 的同温度夹逼与跨温度中心化源均值；TSc32–39 的任意真实外界、全部高矩、真实尾和较弱权重紧嵌入；TSc41 的明确 signed 有限原 NN 校准。

root 曾提供同一深度剖面 IR 求和的六面版本，并提醒同温度随机序与跨温度似然的区别。本作者在收到六面意见时已自行形成壳层推导，但仍将 root 计为形成性意见贡献者，不能由 root 或本作者签独立 PASS。推荐由尚未参与本稿的 aperture 作者独审。

本作者未参与 recovery-obstruction 或 aperture 的形成，也未在其冻结前互审。完成本作者包冻结后，按 root 后续明确授权才进入已冻结 recovery-obstruction 的独立审查；其 review 是另一个只写指定 review/交接文件的任务。

完整非 Gaussian 共形全实网格目标仍 OPEN。以上分支没有修改旧稿、共享文件、原目标或任何其他 unit。
