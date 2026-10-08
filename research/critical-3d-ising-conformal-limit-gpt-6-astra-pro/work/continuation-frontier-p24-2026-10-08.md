# P24：灭绝时钟与实际残图的分量预算

Ising 3.3.1，2026-10-08 UTC（Asia/Shanghai 2026-10-09）。沿用 `research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/`，其它 unit 只读。各 unit 地位平等，结论按原法则、假设、完整证明与来源判断。本文由 root 整理，包含已披露的数学贡献；两篇新正文的非作者全文审阅另行绑定。

## 原题

[原题](../input/problem.md) 保持全部原量词。对三维最近邻、自由边界极限、零场、单位耦合的临界 Ising 模型，须证明存在固定指数 \(\Delta_\sigma\in(1/2,1)\) 和固定常数 \(c>0\)，使
\[
\Phi_a(f)=c\,a^{3-\Delta_\sigma}\sum_x\sigma_x f(ax)
\]
沿全部实 \(a\downarrow0\)、不取子列地在 \(\mathcal S'(\mathbb R^3)\) 中收敛，且全部实 Schwartz 混合矩收敛。最终场必须非高斯，满足完整标量 OS 条件；互异点相关函数光滑、二点函数归一化，并满足包含特殊共形变换的全 Möbius 协变层级。固定幂与常数是结论，不能预先选成已知临界指数。原题 SHA256 为 `a9ead482a2ef0c25ef98f852dd90d1cfd8eb54ab8d0c89c5160ae47b522c8139`。

| 义务 | 已有可用成果 | 仍缺的结论 |
| --- | --- | --- |
| O1 固定纯幂 | 指定正则尺度与条件性指数限制。 | 固定指数、固定振幅以及去掉慢变因子；必要条件不证明存在。 |
| O2 唯一场与全矩 | 方差归一化的非零切向极限、紧性及子列 Schwartz 矩。 | 原归一化下全部尺度的唯一完整场和全矩。 |
| O3 非高斯性 | 原第四缺陷与实际单次停止预算、两色灭绝、固定尺度临界尾项、P23 标记与有限岛界。 | 尺度一致的原正第四振幅，或另一个真实非高斯见证。 |
| O4 最终 OS | 适当切向场的欧氏对称和所有平面反射正性。 | 原题指定最终场上的完整联合要求。 |
| O5 共形层级 | 分离点代表及若干条件性约化。 | 特殊共形协变与固定幂归一化的完整相关层级。 |

**O1–O5 全部开放。** 既有八 unit 地图由 [P17](continuation-frontier-p17-2026-10-08.md) 及其后的有界增量承接；[P23](continuation-frontier-p23-2026-10-08.md) 的证明和来源范围保留。本批没有把增量调查说成全部历史证明重新全文审查。

## 同行

本批初始只读 commit 为 `d6e49bf6cbf0a49368a5a4377ae7918d8b62261c`，从实际 commit 对象取得 tree `fe765b58993635746035740807f8045729a0649e`，完整树 4,918 项、未截断。相对 P23 回执 `e6d0a6f5c4a1e223244254762ee6be57844a32e4`，共有 49 个变化对象、零删除、本 unit 零变化，其中 defect 8、3.3.3 十一、3.3.5 三十。原 1,098 个版本文件逐字节保持；181 个旧 claims、83 条 current records、57 个基础来源与 supplement 均已在写入前快照。旧 282 处 peer pins、179 个不同路径没有漂移。

[增量报告](../input/peer-audits/p24-peer-delta-review.md.txt) 与[身份账本](../input/peer-audits/p24-peer-source-identity.json) 保留全部 49 个实际 UTF-8 对象的核验，总计 2,337,509 bytes。实际阅读是七对十四份完整数学主稿／审稿（271,752 bytes / 3,692 LF）、两份完整导航、一份完整指针差分，另 32 份仅身份对象。一个未变更的直接 clock 来源另全文阅读 303 LF。root 全文读报告，并独立复核这些 50 个实际对象的字节；root 对同行原正文的直接范围另记，不由全文下载推定。

| 同行结果 | 已付的结论 | 保留的边界 |
| --- | --- | --- |
| 3.3.5 ES | 同一完整有色四源实验的灭绝／非碰撞扇区分解、精确碰撞质量和条件 TV；所选桥的响应放大预算。 | 参照仍为同一有色实验，不是独立 pair-current 历史。保留 P23 ME 的先前四标记结果归属。 |
| 3.3.5 SH | 把 ME 早期界接到同一 SQ 局部包络，使每个 \(n=o(L)\) 的早期响应消失。 | 仅该 SQ；没有任意坏尺度交集、无权 query-count 下界或 \(j/L\) 紧性。 |
| 3.3.5 RC | 原完整分量在同 SQ 有 \(R^s\)、\(s<3/2\) 级正概率 Riesz 容量；真实目标势核有显式 bubble 界。 | 后一个下界仍可能只有 \(c/\log R\)；完整分量不能直接下传到 odd native 或实际残图 active set。 |
| 3.3.5 TI / MF | 微观完整轨迹信息与源方向信息的区别；实际有限 Ising 家族同时具有正 native 质量、谱参考和宏观信息塌缩。 | 相应有限／完全图模型不是临界立方模型反例，也不排除尚未证明的三维空间输入。 |
| 3.3.3 VPR | 天然平面小强度误差 \(Ct^2\delta^{1/68}\)；同 SQ 小缺陷分支下每个固定有限强度区间的真实联合 output TV 趋零。 | 阻尼 \(\chi^2\)、有限强度、实际分母和可能的零谱原子保留；未到 hard plane 或 NS 正捕获。 |
| defect Wick | 全部固定偶阶实际有序矩的系数一增量比较，保留重复标记。 | 公平独立参考下的 Walsh 范数没有支付实际 correlated-reference 分母和 KL。 |

ES 的完整记录扇区与 SH 的同 SQ 查询时限已经发表，本批把它们作为明确归属的输入；先前独立探索与其重叠的部分不再登记为新推导。导航提到的 `two-source-exploration-entropy.md` 在本轮未全文读取，不因其导航摘要而采用未读证明。没有新外部 primary paper 被安装为依赖。

## 时钟

记原完整 Gaussian 源为 \(w_L\)，\(F_L=G w_L\)，\(V_L=w_L^T G w_L\)，\(\Theta_L=F_L(0)\)。原 NS 单次停止记录的法则为 \(\mu_L\)，实际删边图 \(H_\beta\)，\(\ell_\beta=1-V_{H_\beta}(w_L)/V_L\)。置
\[
\delta_L=-\kappa_4(M_{w_L})/(2V_L^2),\quad l_L=E_{\mu_L}\ell_\beta\le\delta_L,
\quad m_L=2-2\delta_L+l_L.
\]
SE／KS 已证明第一色灭绝响应总均值为 \(V_Lm_L\)。新的 [HR 正文](ns-extinction-component-clock.md) 采用 ES 后，只在两个分离交叉配对扇区上交换第二个完整分量的两色整数 current。它把该扇区精确表示为已有 accepted two-component packing，再明确合并 sourced colours、使用原 nominal roots，重建 first-killed prefix。

这是真实的完整记录运输，但参照是**被接受的两个带完整记录分量，经确定颜色合并后运行的历史**。两分量并不独立；各自合法单对 replay 也不同于 nominal killed history。两合法 replay 的边缘具有旧 P21 的密度 \((1-d_\beta)/(1-\delta)\)，其中
\[
d_\beta=\ell_\beta+E_\xi\mathscr H_{H_\beta,w}(T_{\beta,\xi})/V.
\]
密度与 TV 机制保留旧归属；本批新增它们与此颜色运输的精确对应。两合法 replay 都为空而 nominal history 非空的有限正权例，说明不能互换三套 \(F,H,D,q\)。

在 nominal history 中令 \(z_r\) 是第 \(r+1\) 次查询的发起点，\(\kappa\) 包括致死查询。对确定非负 \(h\)，定义 \(Q_h=\sum_{r<\kappa}h(z_r)\)。每个发起点位于这两个完整分量内，每个顶点最多发起 \(\Delta_*\) 次查询。accepted marginal 与旧一／两次访问界给
\[
\int_B Q_h\,d\mathfrak N\le\frac{4\Delta_*}{V}\sum_z h(z)F(z)^2,
\quad
\int_B Q_h^2\,d\mathfrak N\le\frac{16\Delta_*^2}{V}
\sum_{z,y}h(z)h(y)G(z,y)F(z)F(y).
\]
此处 \(\mathfrak N(B)=2(1-\delta)\)，是未归一化非碰撞灭绝子测度。在实际临界三维格取 \(h=w_L\)、\(\Delta_*=6\)，利用旧 \(F_L\le\Theta_L\)，得到一、二阶界 \(24\Theta_L\)、\(576\Theta_L^2\)。碰撞灭绝部分仅用精确总质量 \(l_L\) 处理事件，未赋予它矩界。

原可行历史中定义 \(\mathcal T_{L,k+1}=\sum_{r=0}^k w_L(z_r)\)。第 \(k\) 次查询的边和发起点在揭示其 parity 前已确定，因此其累计时钟是所需的可预测函数。first-kill 归一化抵消给新的原响应尾界：
\[
\boxed{
E_{\mu_L}\sum_{k<\tau}\frac{\mathcal L_{1,k}}{V_L}
\mathbf1_{\{\mathcal T_{L,k+1}>s\Theta_L\}}
\le l_L+\min\{24/s,576/s^2\}.
}
\]
若 \(m_L>0\)，除以 \(m_L\) 即为原响应加权所选查询律 \(\widehat\mu_{1,L}\) 的概率界。在任何假设的 \(\delta_L\to0\) 序列上，\(\mathcal T/\Theta_L\) 在此律下紧。它也控制任意固定宏观 Gaussian 窗口内的原始查询数。它不是全部无权查询数的界，不提供该完整加权律的二阶矩，不需要 SQ，也没有取代原无权 \(\mu_L\)。

## 分量

新的 [FB 正文](ns-terminal-fragment-budget.md) 在实际终端残图按完整分量 \(C\) 记账：
\[
\nu_C=\sum_{x\in C}w_xF_G(x),\quad v_C=V_H(w\mathbf1_C),
\quad L_C=\nu_C-v_C\ge0,\quad \sum_C L_C=V\ell.
\]
对非孤立分量，取实际 \(D_C=D\cap C\) 上最相关的 anchor，令
\[
h_C(x)=\max_{z\in D_C}G_H(x,z),\quad
\eta_C=\frac{\sum_{x\in C}w_xF_C(x)h_C(x)^2}{v_C},\quad \alpha_C=\eta_C^2.
\]
空 active set 或零源质量按正文置零；孤立点另以真实直接观测／padding 取 \(\alpha_C=1\)。两次 GKS 的非负运输显式给一个有限 active 支撑的试探向量，其方差至多 \(v_C\)，与原目标的协方差至少 \(v_C\eta_C\)。因此非孤立分量的实际锥能量支付 \(\alpha_Cv_C\)，包括拥有有限 anchor 的无限分量。统一存活边距离 \(d_C\) 的旧费用 \(t^{4d_C}\) 是这个平均相关系数的下界。

SP 的同一个预算于是给
\[
\boxed{\delta\ge\frac1V E_\mu\sum_C(L_C+p\alpha_Cv_C),\qquad p=t^2.}
\]
令 \(\widetilde h=h_C\) 于非孤立分量，孤立点取已支付的直接项 \(\widetilde h=1\)，定义 \(\mathcal A_\beta=\sum_x\rho_G(x)\widetilde h(x)^2\)。残留势与原势之差由 \(\ell\) 支付，两次加权 Cauchy–Schwarz 进一步得到
\[
\boxed{\delta\ge pE_\mu\mathcal A_\beta^2,\qquad E_\mu\mathcal A_\beta\le\sqrt{\delta/p}.}
\]
该式使用记录抽取后固定原边缘 \(\rho_G\) 的平均，不是实际物理标记的自适应归属概率，也没有证明 \(\mathcal A_\beta\) 的正下界。

对每个有限终端分量的真实残图协方差范数 \(\lambda_C=\|G_H|_C\|_{2\to2}\)，Gaussian 比较给 \(v_C\le\min\{1,\lambda_C/\Theta_L\}\nu_C\)。由此
\[
\boxed{
E_{\mu_L}\left[\sum_{C\text{ finite}}
\left(1-(1-p\alpha_C)\min\{1,\lambda_C/\Theta_L\}\right)\rho_G(C)
+p\alpha_{C_\infty}\rho_G(C_\infty)\right]\le\delta_L.
}
\]
没有给无限分量赋予有限算子范数。旧 IR／等周估计又给 \(\lambda_C\le C|C|^{2/3}\le C_\partial|\partial_EC|\)。原有限岛边界预算因而扩展到全部终端有限碎片，包括先脱离后再碎裂的子分量。任意互不相交、由终端整分量构成的有限集合族也成立；不能一起计入一棵分裂树的全部嵌套节点。

普通桥切割还有精确账户：所有最终分离的目标对只在首次分离桥出现一次，故原协方差交叉费用之和是 \(V-\sum_CV_G(w\mathbf1_C)\le V\ell\)。源响应同样能按首次分离整理，但仍保留当时的 \(g_{H_s}(S_{j,s}\triangle x\triangle y)/g_{H_s}(S_{j,s})\)。消除重复计费没有消除这个归一化放大；FI 初始 singleton 求和中“物理源就是该 singleton”的因子不能挪给一般晚期目标坐标。

## 接续

保持唯一 active 目标：证明原实际 \(D_\beta,H_\beta\) 的尺度一致正 \(E_{\mu_L}q_\beta\)，或把晚期不同源响应支付到原 \(E_{\mu_L}(\ell_\beta+q_\beta)\)。原参考分布不变的 dense count-entropy challenger 与 parked 背景不变。正的选定尺度见证仍须另接原全尺度场与全矩。

本批给出一个更具体的研究范围。在同一 SQ 上用同行 SH 的早期界与 ES 的放大比界，和 HR 的时钟尾界，令 \(j=k+1\)、\(A_j=\mathcal L_{1,k}/\mathcal L_{2,k}\)，零分母而正分子时取无穷。对 \(1\le n\le L\)、\(s,M>0\)，当 \(m_L>0\) 时，普通并合界在**同一个** \(\widehat\mu_{1,L}\) 上给
\[
\widehat\mu_{1,L}\{j>n,\ \mathcal T_{L,j}\le s\Theta_L,\ A_j>M\}
\ge 1-
\frac{C[((n+1)/L)^{3/2}+((n+1)/L)^3]+Ml_L+l_L+\min\{24/s,576/s^2\}}{m_L}.
\tag{P24-I}
\]
SH／ES 的来源与此组合的原法则均明示；这个并合不需要独立性。如果该 SQ 的一条子列有 \(\delta_L\to0\)，可取 \(n=o(L)\)、\(M\to\infty\) 且 \(M\delta_L\to0\)，则足够大的固定 \(s\) 留下固定正比例的响应质量。这把待支付响应限制到“已离开早期、具有大源放大、局部加权查询量受控”的明确范围。

仍不能把 P24-I 的响应加权概率换成 FB 的普通源质量期望。HR 的合法 replay 不是原 nominal record；FB 的实际终端分量也不能未经证明装到改变源的致死分支上。下一条真正需要的三维估计必须控制这种同记录费用，或独立给出实际可保留能量的正下界。本批没有得到该估计，也没有以时钟紧性和普通可达性消失制造矛盾。

## 验证

HR 作者为 `p24_history`；FB 作者为 `p24_cut`，root 提供平均相关可达性及无限分量扩展，并共同核查若干组合。root 编写新精确诊断、本文及 P24-I 的并合。`p24_peer` 未参与两篇新推导，承担完整非作者审阅；作者 stage 的 candidate／未执行字样作为原稿历史保留，最终采用状态由后续审稿与实际回执单列。贡献者的范围检查不替代非作者审查。

[新诊断](../checks/check_ns_clock_fragment.py) 只成功新运行一次，[结果](../checks/p24-clock-fragment-exact.json) 用精确有理数核对两个非临界三维诱导子图、750 个两色类别候选、4,096 个有序四标记原子、68 个原停止记录、680 次 component flip／致死前缀重建，以及完整有限可预测时钟分布的归一化恒等式。分量检查使用独立自旋和、实际锥试探与精确 Schur 范数上界。五种类别解析求和了整数 current multiplicities，只声称其足够的 parity／positive-support 商空间；有限谱测试使用 \(\min_xF(x)/w_x\)，不冒称验证了无限 Gaussian 比较。未导入或重跑旧诊断。

临界固定源 passage、完整 Gaussian 恢复、无限分量运输和所有渐近结论均由各自解析证明承担。没有形式化证明助手、文献全面优先权认证或原题完成声明。新贡献、同行采用、精确有限诊断、结构登记与实际 Git 字节回读各保留自己的证据范围。
