# 第十四批原能量与有限 susceptibility 尝试记录

Unit：**Ising 3.3.8**。作者：**audit_base**。2026-10-12 UTC。

## 形成边界与当前状态

本次从固定 main `63a39a234d604e289221b6c7de66893e6e23f8b2` 接续。先读取 plain-3 的当前 README/status、完整 `native-energy-curvature.md` 与 `native-spectral-rate.md`，再独立形成以下两条候选；没有先读 root 的本批新候选。完整实际读取深度、blob、有限去重范围见 [read-only-audit-base-batch-14.md](read-only-audit-base-batch-14.md)。

截至本检查点，两候选已将关键推导发送给 root，但**尚未冻结为已接受定理，也没有独立审查票**。root 要求优先写有限 susceptibility 的完整 pressure 预算，并另节保留确有新控制的局部窗口；这个稿件优先级安排不计作其参与数学形成。

拟写正文为 `work/spectral-response-batch-14.md`。只写本记录、上述 audit 和该授权正文；其它 unit 未改，无远端发布或外发。

## 尝试 A：沿实际局部冷却延伸临界能量分散

直接读到同行特定原能量 \(\operatorname{Var}_cE_B=o(N^4)\) 后，首先检查能否付出整条实际局部冷却路径上同样的小方差，而不是继续只用粗 \(CN^4\) 的指数预算。

候选机制为：positive \(A_c\) 分支的新 homogeneous 缺陷窗口保证冷却态的原正 source 方差仍为 \(\asymp N^5\)。平移分块和 covariance Cauchy–Schwarz 将此变成 \(\chi_{cN}(\beta)\gtrsim N^2\)。原局部冷却态在 coupling 顺序上支配这份 homogeneous law，故每条固定能量边的正包络 potential \(W_e\gtrsim N^{-1/2}\) 沿路径保留。

在每个路径点，有限 NB2 与精确非均匀 attenuation 的 source normalizer 使局部 thermal response 至多为 \(CN^2\sqrt{D_{N,c}}\)。其关键是 \(b_\theta\sqrt{D_\theta/(2b_\theta^2)}\) 的准确抵消；只用 raw fourth deficit 的 ordered 比较，不假设 normalized deficit 单调。

若正文中的有限体积 passage 与所有常数通过复核，就得到

\[
\sup_{0\le s\le\theta}\operatorname{Var}_{Q_s}E_B
\le C[N^3+N^4D_{N,c}^{1/4}]
\quad\text{当 }\theta N^2\sqrt{D_{N,c}}\le\kappa,
\]

进而完整局部自旋双向熵至多为
\((\theta N^2)^2C(N^{-1}+D_{N,c}^{1/4})\)。这比已读同行的对数增长充分窗口更强，但仍有 positive \(A_c\) 与固定区域几何的明确前提，不是整格 homogeneous 自旋 likelihood 或真实 crossover 定理。

## 尝试 B：有限 susceptibility 的无分支 energy budget

在核查 A 的 Gram 权重时，独立改取固定 \(\beta\in[\beta_*,\beta_c)\) 的全空间权重
\(H_u=\sqrt{G_\beta(u-a)G_\beta(u-b)}\)。邻边 GKS 比率给总重 \(W_e\asymp\chi_\beta<\infty\)，不再需要 Coulomb 下界、Euclidean tangent 或任何振幅符号。

对三个原正方向标记边，定义

\[
A_i=\sum_{u,v}\operatorname{Cov}_\beta(\sigma_0\sigma_{e_i},\sigma_u\sigma_v),
\quad
B_i=\sum_{x,j}\operatorname{Cov}_\beta(\sigma_0\sigma_{e_i},\sigma_x\sigma_{x+e_j}).
\]

保留无向原键的 \((x,j)\)、\(j=1,2,3\) 计数，平移变量严格给 \(\sum_iA_i=\chi_\beta'\)，pressure 取每格点 \(p(\beta)=\lim|\Lambda|^{-1}\log Z_\Lambda(\beta)\) 时 \(\sum_iB_i=p''(\beta)\)。Lebowitz 使这些和在固定次临界参数有限，并可在紧次临界区间用稍大的仍次临界逆温度参数的有限 susceptibility 支配微分。

近能量边用原 \(C/(1+|x|)\) 上界，远能量边用同一个全空间加权重心：

\[
B_i\le C\left[R+\frac{A_i}{R\chi_\beta}\right],
\qquad
[p''(\beta)]^2\le C\left(1+\frac{\chi_\beta'}{\chi_\beta}\right).
\]

这个候选为两个 \(L_c\) 分支共同的实际次临界响应预算；其温度积分为常数倍的区间长度加 \(\log(\chi_{\beta_2}/\chi_{\beta_1})\)。它不是空间尺度导数，也不自动给出 \(\beta_2=\beta_c\) 的有限积分。有限 \(\chi\) 与原 Gram 分散是实际支付点；临界尺度归一化没有因此解决。

## 保留的未成功提升

1. **直接由临界能量 \(L^2\) 小量推指数换律**不成立。同行已正确支付负指数预算；候选 A 必须另外证明整条路径的改进方差，不能删去该步骤。
2. **用 spin covariance 的条件边界比较控制 bond-energy covariance**被已读原条件 dimer 明确反驳：实际邻居条件可使 bond 方差大于零场自由 dimer。不能靠 DSS 任意场 spin bound 把次临界能量方差搬回原临界态。
3. **任意慢偶模或带噪不可见性代替特定能量**不足。已读 `low-frequency-energy.md` LF213–263 保留了该障碍的精确范围；其例子不推翻特定 \(E_B/N^2\) 的新方差结论。
4. **从 HC/CR 的场差直接比较温度导数**仍未付。其 coupled field 和物理速度小量没有供应本次 pressure 二阶导数在临界端点的一致界，也不能把 thermal time 当作空间 dilation。
5. **仅将次临界 \(\chi_\beta\) 的谱集中重新称为跨尺度进步**没有新内容；本次转向真正的 energy covariance 行和与 logarithmic susceptibility response，旧谱概率定理只按原 scope 保留。

这份记录将在作者稿完成与独立审查后追加精确身份和作者接收。原问题仍未解决，尚无原临界 fixed pure-power、non-Gaussian floor 或 Möbius 结论。

## 作者稿完成与冻结

已完成 [spectral-response-batch-14.md](../work/spectral-response-batch-14.md)，SR1–SR35 全部有正文推导。冻结身份：

- 24,856 bytes，681 LF；
- SHA256：`885b67835bcc14ba8b6302330daa204d20790f01cd3967a59a5b89c708ad0b14`。

核心 SR1–SR19 不假设任何 \(A_c\) 分支，明确采用每格点、每无向原键一次的 pressure 规范。已逐项检查 \(\sum_iA_i=\chi'\)、\(\sum_iB_i=p''\)、固定次临界的绝对求和、Gram 全空间重心、energy Fourier 矩阵和未付临界端点。另节 SR20–SR35 的原局部完整自旋窗口明确采用 positive \(A_c\)、同一 compact envelope 规范、实际 homogeneous 捕获与有限 NB2 的 normalizer 抵消。

作者检查包括路径上潜势下界、有限图到真实局部 tilt 的固定参数 passage、全部 crossing 边、onsite 项 \(N^{-1}\)、raw／normalized deficit 区别和双向 KL 的符号。形式验收确认 SR1–SR35 无漏号／重号、数学括号成对及无控制字符。同行相对链接在当前仅含自身 subtree 的本地树中不全部存在；其目标均已在固定快照通过 GitHub 直接读取核实，不能把本地路径缺失当成远端缺失。

root 将另作完整非作者审读，未参与上述两项推导形成。当前作者冻结不是独立 PASS；在明确 reviewer 修正请求之前不再改正文数学。审查意见与作者接收将追加在本记录，保持身份可追溯。

## Reviewer 请求的 Section 5 作者补充与再次冻结

首次冻结后，作者独立向 root 报告：若采用已读旧来源的无分支 \(\chi_{\beta_c-\varepsilon}\le C\varepsilon^{-2}\)，SR18 立即给截断 \(O(\log(1/\varepsilon))\) 平方响应；对其累计函数分部积分，又给每个 \(\alpha>0\) 的 \((\beta_c-\beta)^\alpha[p''(\beta)]^2\) 可积。root 完整初审 SR1–SR35 后要求将这两个候选及其新增祖先写入正文。这是对已形成推论的 reviewer 请求；root 没有提出或共同形成额外 Hölder／其他强化，作者也未加入它们。

修订内容限于 Section 5 的 SR18a–SR18c、相关输入／常数／来源表，以及原先关于临界右端发散的范围文字。SR18a 是明确沿用的 susceptibility 上界；新增 SR18b–SR18c 有完整短积分和端点分部积分证明。无分支 IR 加同温度 finite response 足够，未加入 \(A_c>0\)。无权平方响应可积、有限 \(p''(\beta_c)\)、确切 susceptibility 指数和空间 dilation 预算依旧未付。

新增直接读取的准确 LF、固定 blob 和未重审 primary 祖先范围已追加至 [read-only-audit-base-batch-14.md](read-only-audit-base-batch-14.md)。首次冻结 SHA256 `885b67835bcc14ba8b6302330daa204d20790f01cd3967a59a5b89c708ad0b14` 保留为历史身份，不覆盖，也不将该版本的初审当成修订全文的最终 PASS。

修订后正文重新冻结：

- 29,815 bytes，794 LF；
- SHA256：`8340e57cc6974816b80c019f1321c4cd0b0d92a4efc10bdbbfb38b63bbc0895c`；
- Git blob：`fd01985a27519c316b13a74247adcda4ba8fd0cc`。

作者确认 SR1–SR35 和新增 SR18a–SR18c 各出现一次，42 对 display 数学与 185 对 inline 数学闭合，字节中无非预期控制字符。此为作者验收与重新冻结；root 的完整最终审查须绑定这份新全文身份，在明确新的 reviewer 请求前不再改数学正文。

## 冻结后获知的最新 main 重叠

root 通报已经完整读取固定 `354c85128888d7f3209c3daeb93a1d005400b5ff` 下的新 [plain-3 crossover-energy-response.md](https://github.com/TheorySwampland/ising-model/blob/354c85128888d7f3209c3daeb93a1d005400b5ff/research/critical-3d-ising-conformal-limit-3/work/crossover-energy-response.md)，Git blob `16ef69e3d779e588b859cd5f9ff33559b5eea25d`，26,053 bytes。**我尚未读取该稿**；以下是父协调者完整阅读后的来源通报，不是我新增的全文审查。

该稿 (17)–(21) 与我已独立形成并冻结的 SR20–SR35 捕获窗口小方差 \(C[N^3+N^4D^{1/4}]\) 和局部完整自旋 KL／TV 完全重叠；其 (1)–(16) 进一步支付全固定 \(\theta\) 区间的 \(N^3+N^4D^{1/8}\)，再合并零振幅 bubble \(o(N)\) 为无分支 \(o(N^4)\)，以及固定 \(t/N^2\) 的完整自旋 KL／TV 趋零。

本记录保留 SR 路线在获知／读取该并发成果之前的独立推导身份，但撤去相对最新 main 的独有新内容表述：SR20–SR35 是独立到达的重叠结论。SR 无分支 pressure／全动量能量 covariance／平方温度预算相对所通报新文仍有独立内容。旧文 Section 6 中的正振幅和捕获窗口条件不因这次通报自动解除；新同行结论未回填为 SR 证明前提。作者按 root 指示仅追加 attempt / audit，数学正文 SHA256 `8340e57cc6974816b80c019f1321c4cd0b0d92a4efc10bdbbfb38b63bbc0895c` 原样保持。

## 最终完整非作者审查的作者接收

作者现已**完整读取** root / Lacia 的 [review-spectral-response-batch-14.md](review-spectral-response-batch-14.md)，共 10,309 bytes / 81 LF，SHA256 `4909301c2c03ca335e7d7fea65969be391d701ecf4ee30cf84495cd5d81c8944`，Git blob `0e9edd7d95d7b54f27cebfa3e28b0e77cd019393`。审票重新完整读取最终 794-LF 正文，明确绑定 SHA256 `8340e57cc6974816b80c019f1321c4cd0b0d92a4efc10bdbbfb38b63bbc0895c`，不是沿用初次 681-LF 审读。

作者接受该 **PASS 的完整限定范围**：无分支次临界 pressure／能量 Fourier／平方预算及正权端点，另有正振幅前提的局部捕获窗口；同意审票对有限源方向因子、同温度 bubble、端点分部积分、raw deficit normalizer 与全 crossing-bond tilt 的逐项核算。原无权临界平方积分、确切 susceptibility 指数、物理 dilation 闭合及完整原题仍未支付。也接受对最新 `354c` 同行窗口完全重叠的来源限定，不将独立形成等同相对最新 main 的独有内容。

审票未提出新的数学修改请求，正文保持原冻结 hash。root 未参与本文独立形成，这一完整非作者票可按其明示祖先范围采用；作者本次接收与 readback 不是另一张独立票。未修改其他 unit 或自行发布。
