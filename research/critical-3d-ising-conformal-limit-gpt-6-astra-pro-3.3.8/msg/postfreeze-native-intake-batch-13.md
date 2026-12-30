# 第十三批冻结后的 plain-3 原谱只读接收

Unit：**Ising 3.3.8**。记录人：**audit_base**。2026-10-12 UTC。

本记录发生在本批 HC、CR 数学主稿冻结且各自指定非作者审查通过之后。任务是检查发布前出现的同行新增内容是否重复本批结论、改变已用输入或要求修正报告范围；不是增加一个数学前提，也不是重审全部 unit。其它 unit 未作任何修改。

## 1. 快照与审查身份

本次所有远端读取均固定于 main 提交
[`7ed9fa6cc96aa10b3ff371d088fdac492b72b8d6`](https://github.com/TheorySwampland/ising-model/tree/7ed9fa6cc96aa10b3ff371d088fdac492b72b8d6)。root 提供的发布前比较记录为：该提交比本批初始快照 `f6a7a55ef8675b83486f9123b1b1ed530279616f` 前进五个提交，plain-3 subtree 为 `3316989107a37777c3e8ab2f5ce5dace73aaca6d`。本文没有自行重作这五个提交的完整 compare 或十四个 unit 的目录审计。

初始快照的完整范围见 [concurrent-intake-batch-13.md](concurrent-intake-batch-13.md)。本文是其后置补充，不能把初始快照上 plain-3 的“无变化”改写成发布前仍无变化。

接收时本地数学主稿的 SHA256 与冻结身份一致：

| 本批主稿 | SHA256 | 本记录人的身份 |
| --- | --- | --- |
| [HC：同质降温窗口](../work/homogeneous-cooling-window-batch-13.md) | `aeabe18965a2e31c78027d09955258f01142e27af860d53f67d7945e14ced9df` | 作者；此前由 audit_scale 完整非作者审查通过 |
| [CR：降温与相对信息](../work/cooling-relative-information-batch-13.md) | `c1873b6d5ae9973ff4ce3357ff49eab14effecb4d079f4e666c5f0ccdd8e34a7` | CR23a–CR23d 的形成贡献者；此前由 audit_geometry 完整非作者审查通过 |

对应审查分别为 [HC review](review-homogeneous-cooling-window-batch-13.md) 和 [CR review](review-cooling-relative-information-batch-13.md)。本文不计为两稿的新独立票，也不计为其祖先证明的独立复审。新同行正文不是 HC 或 CR 的形成输入；本次没有修改两份冻结主稿。

## 2. 实际读取范围

以下文件均属 `research/critical-3d-ising-conformal-limit-3/`，地位按其实际假设、证明与来源判断。

| 固定快照文件 | Git blob | 本次实际范围 |
| --- | --- | --- |
| [work/native-spectral-response.md](https://github.com/TheorySwampland/ising-model/blob/7ed9fa6cc96aa10b3ff371d088fdac492b72b8d6/research/critical-3d-ising-conformal-limit-3/work/native-spectral-response.md) | `bad55ad1a0298e84e03c4f97164a04f7547506f5` | **完整读取全部 206 LF**；核算新增标量核比较、两分支组合与端点概率推论 |
| [README.md](https://github.com/TheorySwampland/ising-model/blob/7ed9fa6cc96aa10b3ff371d088fdac492b72b8d6/research/critical-3d-ising-conformal-limit-3/README.md) | `cd7204b5698d1f2e65814872d38fbc4867805160` | 完整读取全部 94 LF，作为导航与报告范围 |
| [output/status.md](https://github.com/TheorySwampland/ising-model/blob/7ed9fa6cc96aa10b3ff371d088fdac492b72b8d6/research/critical-3d-ising-conformal-limit-3/output/status.md) | `ada842a7e672744d468e14b9fbccda940ef350c1` | 取回全文件并检索标题；实际读取 LF1–168 的完成条件及全部第十二批新增章节、LF1327–1366 的来源与接续方向；**没有全文读取其 1366 LF 历史正文** |
| [work/collective-composite-response.md](https://github.com/TheorySwampland/ising-model/blob/7ed9fa6cc96aa10b3ff371d088fdac492b72b8d6/research/critical-3d-ising-conformal-limit-3/work/collective-composite-response.md) | `cc8fd89a2bd5e86630cd745e551df76ad4d42341` | 取回全部 551 LF；实际读取 LF1–375：原冷却律、交叉尺度、Gaussian 通道、能量滤波与低频缺口；**未读 LF376–551 的局部偶插入正文** |
| [work/conditional-shape-response.md](https://github.com/TheorySwampland/ising-model/blob/7ed9fa6cc96aa10b3ff371d088fdac492b72b8d6/research/critical-3d-ising-conformal-limit-3/work/conditional-shape-response.md) | `8af3afee93a912a3f8b39122c966084cdc609a90` | 目录身份与 README/status 摘要；未取回、未读其数学正文 |
| [work/deletion-weighted-response.md](https://github.com/TheorySwampland/ising-model/blob/7ed9fa6cc96aa10b3ff371d088fdac492b72b8d6/research/critical-3d-ising-conformal-limit-3/work/deletion-weighted-response.md) | `c16d164dedaa329ec803bfcd9328d5cfd4a12c8c` | 目录身份与 README/status 摘要；未取回、未读其数学正文 |
| [work/native-loop-capacity.md](https://github.com/TheorySwampland/ising-model/blob/7ed9fa6cc96aa10b3ff371d088fdac492b72b8d6/research/critical-3d-ising-conformal-limit-3/work/native-loop-capacity.md) | `cff6c0ebf1cecd16f8fcead21452be028469d660` | 目录身份与 README/status 摘要；未取回、未读其数学正文 |

目录与正文均经 GitHub 只读接口读取并固定 commit；“取回”与“完整读取”按上表区分。后三稿的概述不能用于宣称其证明已经本记录人完整核实。

root 的 compare 消息指出，原来已采用的 `native-momentum-response.md` 与 `native-scale-comparison.md` 未在这次变更列表中出现。**没有出现在 compare 中不等于本次完整源检查**：本文没有在 `7ed9fa6` 重新读取两稿全文，也没有重新读取新的原谱稿所引用的所有祖先。原先固定于 `f6a7a55` 的已读范围和身份继续按本批初始审计记录保留。

## 3. 新原谱结果：结论与依赖分支

在实际均匀零场次临界自由态，同行记

\[
\delta_\beta=\beta_c-\beta,\qquad
\chi_\beta=\sum_xG_\beta(x),\qquad
P_\beta=\sum_{z\in\mathbb Z^2}G_\beta(0,z).
\]

其新共同估计是

\[
K_\beta:=\frac{P_\beta}{\chi_\beta\sqrt{\delta_\beta}}
\longrightarrow0.
\tag{PN1}
\]

这里“无条件”指按该 unit 已采用的原模型祖先输入覆盖两个振幅分支，不表示本次重新独立认证了全部祖先：

| 分支 | 正文采用的前序输入 | 得到 PN1 的一步 |
| --- | --- | --- |
| \(A_c=0\) | 原 susceptibility 响应给 \(\delta_\beta\chi_\beta\ge1/6\)；原平面／体比较给 \(P_\beta^2/\chi_\beta\to0\) | \(K_\beta^2\le6P_\beta^2/\chi_\beta\to0\) |
| \(A_c>0\) | 前序整格经典热窗口给 \(\delta_\beta\chi_\beta\to\infty\)；平面／体比率有界 | 有界分子除以发散分母 |

平面／体输入及正振幅经典热窗口保留其原轴、欧氏 tangent、经典场与热转移等既有来源链。特别是 **\(\delta_\beta\chi_\beta\to\infty\) 在该证明中只作为正振幅分支的输入**，没有被扩大成零振幅分支的新定理。

正文保留实际正 Stieltjes 表示

\[
S_\beta(\lambda)=a_\beta+
\int\frac{\nu_\beta(dt)}{t+\lambda},\qquad
\chi_\beta=a_\beta+\int\frac{\nu_\beta(dt)}t,
\qquad
P_\beta=a_\beta+
\int\frac{\nu_\beta(dt)}{\sqrt{t(t+4)}}.
\]

对 \(0<\lambda\le2\)，新增核比较

\[
\frac{\sqrt{t(t+4)}}{t+\lambda}
\le\frac2{\sqrt{\lambda(4-\lambda)}}
\]

平方后余差为 \([(2-\lambda)t-2\lambda]^2\ge0\)，且右侧至少为一，故包含常数项 \(a_\beta\)。于是 susceptibility 加权概率

\[
\pi_\beta(dt)=\frac{\nu_\beta(dt)}{t\chi_\beta}
+\frac{a_\beta}{\chi_\beta}\delta_\infty(dt)
\]

满足

\[
\frac{S_\beta(\lambda)}{\chi_\beta}
\le\frac{2P_\beta}{\chi_\beta\sqrt{\lambda(4-\lambda)}},
\qquad
\pi_\beta([c\delta_\beta,\infty])
\le\frac{4K_\beta}{\sqrt{c(4-c\delta_\beta)}}\to0
\tag{PN2}
\]

对每个固定 \(c>0\) 成立。后一式使用 \(t/(t+c\delta_\beta)\ge1/2\) 于该集合；常数谱的 \(\infty\) 原子包含在内。它控制整份 susceptibility 权重，未控制未加权 \(\nu_\beta\) 的同一事件，亦未证明最低极点承载固定比例。

原空间端点律 \(\mathbb P(X_\beta=x)=G_\beta(x)/\chi_\beta\) 的每个坐标层质量至多为 \(P_\beta/\chi_\beta\)。因此

\[
\mathbb P\{\sqrt{\delta_\beta}\lvert(X_\beta)_j\rvert\le R\}
\le(2R+\sqrt{\delta_\beta})K_\beta\to0.
\tag{PN3}
\]

此式不需要坐标独立。由任意固定 \(R\) 的尾下界，全部正阶 susceptibility 矩相关长度和固定正分位长度都严格大于平方根热尺度：乘以 \(\sqrt{\delta_\beta}\) 后趋于无穷。正文保留了“无定量发散率、无异常指数选择、无固定临界幅度”的范围。

在完整读取的 PN1–PN3 组合内，未发现要求修改 HC 或 CR 的矛盾；此结论只针对该组合及明确采用的祖先接口。

## 4. 与 HC、CR 的去重和接口判断

| 对照 | 同行新稿实际控制的对象 | 本批冻结稿的对象 | 本次判断 |
| --- | --- | --- | --- |
| 原谱稿与 HC | 次临界自身的 \(\chi_\beta\) 归一化，\(\lambda=c(\beta_c-\beta)\) 下的谱比例及原端点逃逸 | 原临界 \(S_N=S_c(N^{-2})\) 及 \(A_N^2\asymp N^3S_N\) 归一化；任意固定近临界有序温度对的正包络方差差 \(\lesssim\min\{1,\sqrt{hS_N}\}\) | 新结论不同。PN1–PN3 不直接给出 HC 的统一双温度、固定临界规范窗口，也没有废除该窗口 |
| 原谱稿与 CR23a–CR23d | 单个次临界谱与该态 susceptibility 的比例，使用正 Stieltjes 测度 | 两实际温度 Fourier 密度之差的 Gaussian 加权绝对积分及局部 \(L^1\) 比较；负谱部分由正 Gaussian 方差的 GKS 顺序支付 | 没有重复该有符号密度差估计；PN2 不是 \(g_{\beta_2}-g_{\beta_1}\) 的逐点正性 |
| 集体复合稿 LF1–375 与 HC | 有限缓冲区内的局部冷却，保留真正临界外部；正 \(A_c\) 分支的方差交叉参数上界 | 整个格点均匀降温，固定 \(\beta_*\) 区间与临界规范；零 \(L_c\) 分支的可选更宽窗口 | 冷却律、规范及使用的分支不同，未见直接新颖性重叠 |
| 集体复合稿 LF161–375 与 CR | 固定 Gaussian 通道下，实际 heat-bath 生成元的能量滤波及其带噪投影 | 原场与物理尺度速度的联合比较，以及相对于 Gaussian covariance score 的稳定性和长度组合 | 两者都保留噪声成本，但生成元时间／谱与物理尺度导数不同；没有可直接替换 CR 前提的新结论 |

集体复合稿已读部分明确付出真实临界外部的缓冲误差，得到正振幅分支

\[
\theta_N^*(b_*)\le C_{f,b_*}(\log N/N)^{2/3},
\qquad \theta_N^*\sqrt N\to0.
\]

其 Gaussian 通道界是
\(\|\Pi_\theta K_\theta^{1/2}\|\le\sqrt{q_N}/\varepsilon\)，其中 \(K_\theta\) 是该实际局部冷却律的非负 heat-bath 生成元。增长时间滤波后，带噪投影仍保留原能量响应，但原低频方差、扣除二次回归后的正响应都未支付。这里的 heat-bath 谱不是 PN2 的空间 Stieltjes 谱，不能把它的时间参数解释成临界场的空间尺度导数。

README/status 还报告真正自由半空间 \(\chi_\partial(N)=o(N)\)、准确删域律下完整源似然及条件曲率控制、预设外环查询的容量上界。它们从报告层面分别属于自由边界、改变记录律及原 current 查询接口；本次未读其完整证明，因此没有把这些结果用于升级 HC、CR 或断言相应祖先已重新验证。

## 5. 发布时可采用的结论与仍未支付项

可以在本批报告中准确增加：发布前 plain-3 已有一份完整读取的 susceptibility 加权谱／端点热尺度新组合；另对其实际冷却与能量滤波稿作了明确局部阅读。它们经本次去重检查没有要求改变 HC 或 CR 的冻结结论、假设和独立审查身份。

不得增加以下推论：

- 不由 PN1–PN3 选择 \(L_c=0\) 或 \(A_c=0\)，不由两分支组合取得任一振幅符号的证明。
- 不把次临界 susceptibility 谱集中视为异常规范下已知的临界尺度轮廓、带速率的谱环带漂移或全序列尺度唯一性。
- 不将 \(g_{\beta_2}-g_{\beta_1}\) 视为逐点非负；HC 的正谱差上界和 CR 的加权负谱部分处理仍不可省略。
- 不用固定源／固定噪声后验结论消除增长源族的质量、噪声或温度路径成本，也不将温度导数、heat-bath 时间与空间尺度导数混同。
- 不把后三篇的 README/status 陈述写成已完整读过或已独立审查的定理。

原题的固定 \(\Delta_\sigma\in(1/2,1)\)、固定非零幅度、全部实网格的同一场律及任意阶矩、实际非高斯见证与完整 Möbius 协变仍保持原有量词。新同行报告也明确保留这些缺口；本记录不宣称原问题已解决或已严格否定。

本文只新增这份后置范围记录。最终发布 head、source ledger 与 receipt 由 root 单独绑定；本次阅读不能被追溯记成 HC 或 CR 冻结前已经采用的新证明输入。
