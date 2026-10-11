# Nonlinear channel：作者冻结交接

Ising **3.3.7**，batch **011**，2026-10-11 UTC。作者：**nonlinear_channel011**。完整原题 **OPEN**。作者稿已完成，待 **thermal_localization011** 作为非贡献者完整独审；本交接不是作者给自己的审查票。

## 1. 冻结对象与形成归属

[work/nonlinear-channel.md](../work/nonlinear-channel.md) 的 v1：

- **33012 bytes / 634 LF / 0 CR**；
- SHA256：**b1900b8670f9261e2fb0ab09d4a1435ea88205d2767199b35debb97e78b136f7**；
- Git blob：**835dfc13605f2354484e61d7594826e51b418dac**。

主稿已分三段全文回读；随后实际回读了四个精度修改：SI 已读状态、零测试也适用的能量渐近式、十四点图“两侧条件独立”的准确对象，以及 CW 严格正号要求非零测试。末段来源措辞也明确区分全文与部分读取。没有执行数学程序来替代这些检查。主稿冻结后不再自行改动。

平面闭形式、慢谱/长时比较、十四点最近邻模型及四组 Curie--Weiss 校准由本作者形成。**root 提供 §3 的棋盘条件方差引理，属于 NC 的共同形成贡献；root 不能作 NC 的独立审查者。** SI1/SI27 的影响平方和是 surface_influence011 的单独结果，本作者在其冻结后完整核读采用，不把该结果改记为自己形成；NC 也不是 SI 的证明前提。

仓库源快照是 root 提供的 **10ca00b79a25321da9d5e850f9a72963e11e7dde**。本地无 .git；未重建、提交、推送或操作 Git。普通 blob 身份只按标准 header 加原始字节计算。交接本身的最终身份在外部冻结回执给出，避免自引用哈希。

## 2. 原模型慢谱结论

保持原临界无限自由态、原归一化、固定 \(c>0\)、\(1/2<\Delta<1\)、固定非零 signed
\(f\in C_c^\infty((0,\infty)\times\mathbb R^2)\)，源距平面有固定正距离。所有极限沿全部实 \(a\downarrow0\)。

定义完整微观平面条件均值、全部单自旋线性投影和其差：
\[
 M_a=E[\Phi_a(f)\mid\mathcal B],\quad
 L_a=P_{\mathcal L}\Phi_a(f),\quad
 N_a=M_a-L_a .
 \]
这里 \(L_a\) 是预测变量，与旧 LS 把同一字母用于能量的记号不同；主稿首节已说明。

在未证 H2 下，已审 LS 给
\[
 \|N_a\|_2^2\to R_\Delta(f)>0,\quad
 Z_a=ca^{2-\Delta}\sum_zp_f(az)\tau_z,\quad
 \varepsilon_a=\|L_a-Z_a\|_2\to0.
 \]
SI1 按全差 \(D_z\) 给
\[
 \sum_zE_\pi|D_zM_a|^2\le C_fa^{2\Delta-1}.
 \]

NC 在**实际平面边缘法** \(\pi\) 上定义
\[
 \mathcal E_P(F)=\sum_zE_\pi\operatorname{Var}(F\mid\tau_{\ne z}),
 \qquad P_t=e^{-tA_P},
 \]
每个站点一个速率一的条件重采样时钟，包含保留自旋的更新。它不是三维全自旋 Glauber 动力学，也不是新设的二维最近邻 Ising 热浴。

四条关键新结论：

1. 对 \(\bar v=E_\pi[1-E(\tau_0\mid\tau_{\ne0})^2]\in[\kappa,1]\)，
   \[
   \mathcal E_P(T_a(h))
   =c^2\bar v a^{4-2\Delta}\sum_zh(az)^2
   =c^2\bar v a^{2-2\Delta}(\|h\|_2^2+o(1)).
   \]
   其中 \(\kappa=\operatorname{sech}^2(6\beta_c)\)。同式覆盖多项式衰减的 LS 显式核 \(p_f\)。
2. root 的棋盘引理给全线性闭包上的有界形式：
   \[
   \|{\textstyle\sum}b_z\tau_z\|_2^2\ge(\kappa/2){\textstyle\sum}b_z^2,
   \qquad
   \mathcal E_P(F)\le(2/\kappa)\|F\|_2^2,\quad F\in\mathcal L.
   \]
   证明在每个有限系数独立集外条件化全部三维自旋，不需要无限独立集的未经说明的条件乘积。
3. 令 \(W_a=M_a-Z_a\) 和
   \(\gamma=\min(2\Delta-1,2-2\Delta)>0\)，则
   \[
   \mathcal E_P(W_a)\le C_fa^\gamma,\quad
   \mathcal E_P(N_a)^{1/2}
       \le C_fa^{\gamma/2}+\sqrt{2/\kappa}\,\varepsilon_a\to0.
   \]
4. 对任意 \(a^\gamma/\lambda_a\to0\)，
   \[
   \|\Pi_{[\lambda_a,\infty)}N_a\|_2
       \le\varepsilon_a+\sqrt{C_fa^\gamma/\lambda_a}\to0.
   \]
   对任意 \(t_a a^\gamma\to0\)，
   \[
   \langle N_a,P_{t_a}N_a\rangle\to R_\Delta(f)>0.
   \]
   后一长时范围通过 \(W_a\) 和半群的 \(L^2\) 收缩比较取得，**不要求** \(t_a\varepsilon_a^2\to0\)，没有虚构 LS36 的速率。

另有 NC5：在奇函数的非线性子空间
\(\mathcal H_{\rm odd}\cap\mathcal L^\perp\)
上不存在正的统一 Rayleigh 下界。不能去掉奇性/零均值后用常数函数冒充新反例；也没有声称这个子空间在生成元下不变。

额外 Gaussian bulk 假设下，LS46 仍使 \(N_a\) 对每个固定有限 smooth trace 的固定有界连续或多项式响应渐近正交。新增结果说明：这个隐藏通道可以很慢，不能预设它必须逃向热浴高谱。

## 3. 十四点原最近邻诱导域：精确三次失败证书

平面为 \(t=0\)，四个平面端点是 \((0,\pm1,0),(0,0,\pm1)\)。上半有中心 \((1,0,0)\) 和端点正上方四个点，下半为反射，共十四点，取全部实际最近邻边并给自由边界。

任意有限 \(\beta>0\) 下，每条两步路径可精确消元为有效耦合
\(\tanh J=(\tanh\beta)^2\)。两个中心对四端点的边缘图是 \(K_{2,4}\)。令 \(S=\sum_1^4\tau_i\)、\(T=\sum_{i<j<k}\tau_i\tau_j\tau_k\)，则
\[
 \nu_J(\tau)\propto\cosh^2(JS),\quad
 m=\tanh(JS)=a_JS+d_JT,
 \quad
 d_J=-\frac{\tanh^3(2J)}{4(1+\tanh^2(2J))}<0.
 \]
完整最优线性预测为 \(\lambda_JS\)，其三次正交余量 \(n=m-\lambda_JS\) 的方差 \(v_J>0\) 在 NC29 给了全参数显式公式。

将此域按平面向量 \(4j\) 分离平移，\(m^2\) 个副本的归一化和满足：

- 两个半侧给定实际完整平面条件独立，且完整线性最优值被实际 smooth plane 采样渐近实现。
- 每个固定有限 bulk/trace/余量向量有联合 Gaussian 极限，全部混合矩收敛；余量与所有固定 smooth trace 响应渐近正交，但方差趋于 \(v_J\int g^2>0\)。
- 正源条件均值单调，最大单点全差 \(O(m^{-1})\)，余量是精确次数至多三的微观多项式。
- 实际四站点单点热浴的局部生成元满足 \(0\le A_0\le4I\)，故归一化余量能量有界，固定时噪声相关至少为 \(e^{-4t}\) 乘其方差。

**不能扩大范围：** 这是真正三维最近邻有限自由域，但副本不相连、源高度随网格趋零、极限协方差为二维白噪声型。它没有原题的固定正 bulk 高度、H2 或指定无限态，也没有能量趋零。因此另需下一项校准。

## 4. Curie--Weiss 加强：隐藏余量的能量也可趋零

一个块含 \(4r\) 个边界自旋（四组、每组 \(r\) 个）和上下中心 \(u^\pm\)，Gibbs 指数
\[
 \frac K{2r}\sum_{i=1}^4S_i^2
 +\frac Jr(u^++u^-)\sum_iS_i,\qquad
 K>1,\ J>0\ \hbox{固定}.
 \]
所有二体耦合非负，边界行和 \(\le K+2J\)，中心行和 \(4J\)，有与 \(r\) 无关的有限能量常数。图为均值场图，明确不是原最近邻几何。

主稿 §6 自足证明全部接口：

1. 用二项系数上下界
   \((r+1)^{-1}e^{rH(k/r)}\le\binom rk\le e^{rH(k/r)}\)
   和熵函数的两个唯一最大点，证明每组磁化 \(s_i=S_i/r\) 的对称相位混合；\(\operatorname{arctanh}m_K=Km_K\)。
2. 两中心消元只给有界连续权重 \(\cosh^2(J\sum s_i)\)，所以组磁化极限为 \(m_K\epsilon\)，十六符号法与 §3 的 \(\nu_j\) 相同，\(j=Jm_K>0\)。
3. 对称性和全支撑强制完整 \(4r\) 自旋线性最优预测为
   \(\ell_r=\lambda_r\sum s_i\)。实际残差 \(n_r=m_r-\ell_r\) 的方差趋于严格正 \(v_j\)。
4. 每站点**实际边缘法**的半差
   \(|\delta n_r|\le(J+|\lambda_r|)/r\)，从而
   \(\mathcal E_r(n_r)\le C/r\)。沒有更换成独立组更新，也没有人为减慢时钟。
5. NC41 给出了次数至多三的个体自旋多项式 \(Q_r\)，满足
   \(\|n_r-Q_r\|_2\to0\) 和 \(\mathcal E_r(Q_r)=O(1/r)\)。这里是渐近三次逼近，不谎称 \(m_r\) 精确三次。
6. \(m^2\) 个独立副本、任意 \(r_m\to\infty\) 的三角阵列，因单副本观测一致有界而有完整联合 Gaussian/混合矩极限。即便允许四组分别作 smooth trace，残差仍渐近不可见；其方差为正，能量 \(O(r_m^{-1})\)，单位时钟下 \(t_m=o(r_m)\) 保留全部记忆。

所以“有限二体铁磁 + 零场 + 行和有界 + 条件反射乘积 + smooth 实现完整线性预测 + 单调低影响 + 渐近三次 + Gaussian smooth 极限 + 趋零热浴能量”这个包仍不足。需要原最近邻临界几何的新内容；本文没有获得那个最后接口。

## 5. 实际来源读取与独立字节身份

Python 元数据按指令使用
`uv run --no-project --python "$CODEX_PRIMARY_RUNTIME_PYTHON" python`
执行，实际为 **Python 3.12.14**。以下全部 **0 CR**。元数据列给文件实际全字节身份；“读取范围”另外明确，部分读取文件的哈希不表示其全文已读。

| 文件 | 实际读取范围 | bytes / LF | SHA256 | Git blob |
| --- | --- | ---: | --- | --- |
| /tmp/ising337-batch011-current-AGENTS.md | 全文 | 817 / 30 | 49ff520dbef71839bf31dc590e8e94e1795d5ef27eb247341e09a6d159f16e25 | 0f0b092d419aeb62b1cccce22a8c66929b38e05a |
| ENTRY.md | 全文 | 5979 / 67 | 0f48c60de105a45a31f733a54a65ca5700bff9055fb0b71f6dab12701e1a1ce8 | 347462557b94dbc2fe74460f361b75fd25f2c179 |
| input/problem.md | 全文 | 2354 / 18 | 331b5e45222299eabc7162dc4603c882bae5ebcbda9097b5e1d1ba71caa91634 | 30a1064c0386821a8a3653fa52eb0e8791b92a76 |
| input/README.md | 全文 | 1567 / 19 | 3fd0386de280cd236b310f326a26727039022d01bfb79aaa0a317d03d51ae76d | 02994cf624af7409a69c93abdee6c6632034bc06 |
| work/linear-screening.md | 全文，截断后补 LF340–483 | 26713 / 483 | 9aa370fcbf174892058b41223413fcf587b4ffeffb76ef80769e2ac2efd562c5 | 9dbe56fbf0fde5fbff8b3551bb11c09a4d7d6f53 |
| work/review-linear-screening.md | 全文 | 19940 / 325 | 5c497a86ebe5909e8f027897d638d3b5b0f834e09ea7b5203e7441649b174eca | 4a8fdb22872e26d593208c3f983fbf2d0e1bc1c4 |
| work/deletion-prediction.md | 全文 | 20722 / 367 | 700a04e6e0336529753261b648ca3cfce22f3a71ba36a110a164ab23e724ff12 | b3091b4dcfebf6eac226a3df5efbc4a3e0e845b7 |
| work/review-deletion-prediction.md | 全文 | 14777 / 229 | 4de1ff5f7d655f5bfc1d2d911dab5e17f69d6adb7bd25ecc7342bb1f4898db11 | fcdc07dd98ca1216e59e7246740d3c3f0c2c1d02 |
| work/semigroup-stein.md | LF1–140、220–345 | 21567 / 389 | ae100f70e133d9716f984307814af35b4d681bc24aade83461141074d4cf9c22 | c25fbf2a1b291ab8f9a6d9176e3c3a8a5993e35e |
| msg/semigroup-stein-review.md | 全文 | 14169 / 189 | 94b250335bb5cc438093565166215a62e8524348091cb32a412fd30c0ad34b37 | 38533677d54627fdc1169736da072809515431bc |
| work/surface-influence.md | 全文，LF1–170、171–322 | 25961 / 322 | cfd136a6ccbb2139cb4f11c1e441de726d205e89eef0512a1da185874e17794b | 7be21d4a949b699b20478e2002b7da42b05fa3c2 |
| msg/surface-influence.md | 全文 | 14657 / 213 | 72569411069d6b522f8f8a4f0604a05095b9c10b1a8b3b898b5f13d5869f93ef | b45e66db9f4f9a1b6341c9cf4e4c58e15b1ac745 |
| work/review-surface-influence.md | 全文 | 10949 / 155 | a2f521b92aed8f3e168e70d1bcad0ac498f12e16a5dfc40585353996633954e0 | 5c73c79851172bd94b9c7669234adc48bd81302b |
| msg/review-surface-influence.md | 全文 | 3283 / 39 | d48f2f9afec927f63d1d5f1b774c972854636d4237984c565b925f38280a8cf1 | 2a727ff8eb40a8835605a2b02ec1cbb1f9f763b6 |

SI 实际采用核读覆盖 signed 半空间 kernel 唯一性及单场有限 tilt、端点 covariance 系数、原 \(\pi\) 条件乘积的镜像平均、源差分移位、signed 包络和全切向尾。采用内容仅为 SI1/SI27；没有把 SI29 的系数或 surface 文献搜索加入 NC 前提。该核读不代替 root 的单独 SI 独审。

在 NC 交接最终冻结前，root 的 **SI 正式非贡献者 PASS** 已落盘；上表两份正式审查及交接均又全文读完，身份另由本作者重算。该票覆盖 SI 完整 v1，零项必修修订。NC 因而采用的是这一已正式独审的 SI 输入；root 的 SI 独立资格不改变其对 NC 棋盘引理的形成贡献。

LS 与 DP 的完整 proof/review 均在候选推进前读过。旧 semigroup 只采用投影形式和自伴谱计算方法；其 Stein、current、零偏、susceptibility 及其他远祖没有被追加采用或重复审票。未读本批无关 unit、AGENTS2、旧 CP 数值代码或输出。

## 6. 原始来源、失败与执行记录

本分支没有新的外部网页检索或原文抓取；没有把未读网页、书籍或搜索摘要作为前提。新有限模型的所有代数、回归、Gaussian 三角阵列、Curie--Weiss 相位混合和 Dirichlet 估计在主稿自足证明。已采用本地 SI/LS 的原始 DSS、ADS、MMS 来源及读源边界保留其真实归属，不宣称本作者重新审完那些长证明。

形成顺序及被放弃的接口：

- 初始想到 DSS influence 与噪声/Dirichlet 两线；root 指出 surface_influence011 正专攻 DSS 后，本作者停止形成该影响证明，专注谱与隐藏信息。
- 最先检验“固定 smooth 响应消失是否迫使谱能量逃向高频”；SI 新输入显示原模型相反地存在慢谱预算，因此没有保留错误的高谱结论。
- 最初只用 \(W_a=M_a-Z_a\) 的小能量和 \(L^2\) 比较支付谱及长时结论，并明确指出不能直接从 LS36 推 \(\mathcal E_P(N_a)\to0\)。root 的棋盘有界形式引理后来补齐了这个定性结论；该贡献已在主稿和本交接两处说明。
- 十四点 NN 例首先支付精确次数三、Gaussian 隐藏、单调低影响和固定时稳定，但它不能支付能量趋零。为检验新的实际结论，另完成四组 CW 加强，而非把第一例过度升级。
- 没有尝试数值拟合原 \(\Delta\)、搜索一般逆 M 反例、重跑旧 finite cube 或把零次反例发现当作支持证据。

**新数学程序运行 = 0；旧 checker 重跑 = 0；模拟 = 0。** 未创建 nonlinear_channel.py 或数学 JSON；这些解析推导没有需要程序解决的剩余代数疑点。元数据 Python 只读取字节并计算 LF/CR、SHA256、标准 Git blob 和版本；它不是数学测试。首个调用计算依赖与主稿身份，第二个调用计算新到的 SI 正式审查两件，末次冻结调用只计算作者两文件的最终身份。所有脚本通过 stdin 执行，未生成额外源码或修改旧 pyc。

只写 `work/nonlinear-channel.md` 与 `msg/nonlinear-channel.md`。未改共享 README、source、manifest、其他 unit、Git、Forum 或其他作者文件。没有发布外部消息；根任务负责最终组装与发布。

## 7. 非贡献者独审建议

请独审实际冻结全文，重点检查：

1. 真实平面边缘法的条件方差归一化、无限闭形式域，以及 root 棋盘引理是否确实在线性闭包上延拓；
2. \(N_a\) 与 \(W_a\) 的差号、\(a^\gamma/\lambda_a\) 量词，以及长时结论为什么无需 \(\varepsilon_a\) 速率；
3. 十四点图是否真为诱导最近邻域、两步消元系数、十六态回归正数，以及“只两侧独立”与“单侧自旋互相独立”的区别；
4. Gaussian CLT 是独立有限块的三角阵列，全部混合矩和固定函数响应有明确统一可积性；微观三次函数没有冒充连续 trace 的 Wiener chaos；
5. CW 模型的两体耦合系数、相位混合的熵证明、完整线性最优性、行和与半差界、\(r_m\) 与 \(m\) 可任意相对增长，以及实际单位时钟没有替换。

原模型、十四点最近邻域和 CW 均值场图的三种范围须分别保留。即使 NC 通过独审，得到的仍是 H2 条件下的慢信息定理和两个一般捷径失败证书，完整原题继续 OPEN。
