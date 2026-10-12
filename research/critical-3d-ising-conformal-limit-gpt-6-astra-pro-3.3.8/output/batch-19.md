# 第十九批：自旋观察约束实际 FK 的早期方差越界及其未来反馈

Unit **Ising 3.3.8**，2026-10-12 UTC。研究负责人：**Lacia**。
SL 数学作者：**/root/audit_scale**；完整非作者独审：**/root/audit_response**。
报告作者 **/root/b18_report** 负责结果与来源范围集成，不新增 SL 数学独审票。

**本批结果。** 在原 Ising 自旋与独立均匀硬币上实现同一个实际 FK 观察者，
用辅助自旋记录的平方预测预算，控制原 FK 前缀的高方差越界概率。
若第一次超过原方差 \(R>1\) 倍发生在前 \(m\) 次 outside 查询内，
则这些路径从越界前缀开始的**全部未来外部反馈**也有线性查询成本。
对于原方差规范 Gaussian 源、每个实 \(N\ge4\)，两项成本均为 \(O_R(m/n_{\mathrm{eff},N})\)，其中 \(n_{\mathrm{eff},N}\ge cN\)。

这没有把前 \(m\) 步的**全部**响应改进为线性上界；低方差前缀仍可能贡献响应。
原固定纯幂、全实网格场律唯一性、非高斯正振幅、完整 OS 和 Möbius 联合目标仍 **OPEN**。

## 1. 精确数学对象、独审与接收

[SL 主稿](../work/spin-lifted-prefix-budget-batch-19.md) 给出完整 SL1–SL29；
[完整独审](../msg/review-spin-lifted-prefix-budget-batch-19.md) 覆盖全部证明、实际法与极限。

| 对象 | 冻结身份 | 接收状态 |
|---|---|---|
| SL 主稿 | 707 LF / 31,296 bytes；SHA256 643f1323f8c5e0401879d0a300feea87eab5b1696d88c7b679536c5a1b199e7a | audit_scale 独立形成；独审后未修改 |
| SL 完整独审 | 532 LF / 27,623 bytes；SHA256 15ada325ceed10d7fdd3318e8d7acb7f5b47ac8f832ed0d12769c6cf37fd423a | **PASS**，必改项零；作者随后全文接受 |

root 选择完成方向，没有提供 SL 的新推导或修改证明；其全文接收也不额外计票。
冻结主稿的 pending 字样是历史状态，随后独审与 [作者交接 §3](../msg/author-handoff-batches-18-19.md) 给出同一主稿的完整接受。
角色及来源另见 [形成接收记录](../msg/formation-and-acceptance-batch-19.md)、
[来源账本](../input/batch-19-source-ledger.json)。本批有限反例有自己的独立审查，
它不是 SL 的第二份票，也不是 SL 的证明前提。

## 2. 原模型、两种记录与带符号 pin 的预算

取有限自由零场铁磁图、非零非负源 \(X=\sum_xw_x\sigma_x\)，设

\[
 V=\mu X^2,\quad F(z)=\mu(\sigma_zX),\quad
 F_{\max}=\sup_zF(z),\quad n_{\mathrm{eff}}=V/F_{\max}^2.
 \tag{B19.1}
\]

有限图令 \(b\) 为原顶点 incident 非 loop 耦合和的最大值，\(s=\operatorname{sech}^2b>0\)；原临界 unit-NN 模型取 \(b=6\beta_c\)。
源权重与 \(F(z)\) 始终来自原图，不换成缩并图上的度数或响应。
对原自旋的任意实际有限 pin，符号可以混合，DSS/CR 输入给
\(\operatorname{Var}(X\mid\text{pins})\le V\)、\(0\le\operatorname{Cov}(X,\sigma_z\mid\text{pins})\le F(z)\)；
未读原自旋的条件方差至少为 \(s\)。源非负性用于逐项协方差求和。
混合符号 pin 保留诱导外场，不能用仅限非负磁场的 GHS 代替 DSS。

对一颗尚未读的自旋，二值条件期望的精确回归公式给

\[
 E[(E[X\mid\mathscr H,\sigma_z]-E[X\mid\mathscr H])^2
       \mid\mathscr H]
 =\frac{\operatorname{Cov}(X,\sigma_z\mid\mathscr H)^2}
        {\operatorname{Var}(\sigma_z\mid\mathscr H)}
 \le \frac{F(z)^2}{s}.
 \tag{B19.2}
\]

在原 \(\sigma\sim\mu\) 与独立 \(U_e\sim\mathrm{Unif}[0,1]\) 上置

\[
 \omega_e=1_{\{U_e\le1-e^{-2J_e}\}}
           1_{\{\sigma_{e^-}=\sigma_{e^+}\}}.
 \tag{B19.3}
\]

边缘恰为普通未加权 FK 法 \(\varphi\)。条件于完整 \(\omega\)，簇符号独立且公平，
所以 \(E[X^2\mid\omega]=S:=\sum_C(\sum_{x\in C}w_x)^2\)，\(E_\varphi S=V\)。
实际可预测扫描的 \(\mathscr F_j\) 只看到前 \(j\) 个 edge bits 及其标签。
证明另用较大 \(\mathscr H_j\)：从开始附入全部独立 \(U_e\)，再读取每条被查询边的
两颗原端点自旋，并缓存已读值。给定硬币与 seed，原 bits 和自适应标签都由这些
实际 pin 决定，故 \(\mathscr H_j\) 不额外条件化未读自旋。

实际观察者没有得到这些硬币或自旋。始终有 \(\mathscr F_j\subset\mathscr H_j\)，
但下面调用 PT 的未来响应恒等式时，只条件于原 \(\mathscr F_j\)。
令 \(T_j\) 包含所有查询边的原端点，**包括闭边端点，重复只计一次**，定义

\[
 D_j=s^{-1}\sum_{z\in T_j}F(z)^2
 \le\frac{2jF_{\max}^2}{s},\qquad
 M_j=E[X\mid\mathscr H_j],\quad
 C_j^{\mathrm s}=E[M_j^2\mid\mathscr F_j].
 \tag{B19.4}
\]

每条边至多两次新自旋观察，分别用 B19.2 与两次鞅增量的条件正交性；已知端点标签使
\(D_{j+1}-D_j\) 在 \(\mathscr F_j\) 可测。重新投影得到

\[
 0\le E[C_{j+1}^{\mathrm s}-C_j^{\mathrm s}\mid\mathscr F_j]
 \le D_{j+1}-D_j,\qquad
 B_j:=E_\varphi[S\mid\mathscr F_j]\le V+C_j^{\mathrm s}.
 \tag{B19.5}
\]

因此 \(C^{\mathrm s}\) 是非负次鞅，\(C^{\mathrm s}-D\) 是上鞅，初值均为零。
对有界原 FK 停时 \(\zeta\)，\(EC_\zeta^{\mathrm s}\le ED_\zeta\)。
固定时刻还得到 \(E(B_m-V)_+\le ED_m\)、\(E|B_m-V|\le2ED_m\)；没有通过积分弱最大尾界声称运行最大值的一阶矩界。

## 3. 原 FK 停时与越界后的全部未来响应

取 \(R>1\)，\(\tau_R=\inf\{j:B_j>RV\}\)，\(A_{R,m}=\{\tau_R\le m\}\)，
其中 \(m\) 为非负整数。用有界停时 \(\tau_R\wedge m\)，而非未经证明的无限停时极限：

\[
 E[1_{A_{R,m}}C_{\tau_R}^{\mathrm s}]
 \le ED_{\tau_R\wedge m},\qquad
 P_\varphi(A_{R,m})
 \le\frac{ED_{\tau_R\wedge m}}{(R-1)V}
 \le\frac{2m}{s(R-1)n_{\mathrm{eff}}}.
 \tag{B19.6}
\]

概率同时不超过一。制造第一次越界的那条查询的端点已计入 \(D_{\tau_R}\)；
\(m=0\) 时事件为空，\(R=1\) 时不使用这些除以 \(R-1\) 的式子。

固定有限 \(K\)，真正 lower 法为 \(\varphi^-=\varphi^K\)，upper outside 法是
\(\psi=\operatorname{Law}_\varphi(\omega|_{E\setminus K})\)。
令 \(S^-\) 为 clipped 图的簇质量平方，\(A_j^-=E_{\varphi^-}[S^-\mid\mathscr F_j]\)、
\(Q_j^-=E_\psi[S^-\mid\mathscr F_j]\)。真实非负可预测漂移
\(q_j=(s_j-r_j)(U_{j,1}-U_{j,0})\) 用两法自己的条件开概率及 lower 两答案均值。
PT 已证明的**包含当前项**的条件未来预算是

\[
 E_\psi\!\left[\sum_{k\ge j}q_k\mid\mathscr F_j\right]
 =\mathcal C_j^K:=Q_j^--A_j^-,\qquad
 0\le\mathcal C_j^K\le B_j.
 \tag{B19.7}
\]

\(\mathcal C^K\) 与辅助平方投影 \(C^{\mathrm s}\) 不是同一量。
将 B19.7 乘以原 \(\mathscr F_j\) 可测的 \(1_{\{\tau_R=j\}}\)，对 \(0\le j\le m\)
求和，再用 B19.5–6，得到

\[
 \begin{split}
 \mathcal L_{K,R,m}
 &:=E_\psi\!\left[1_{A_{R,m}}\sum_{k\ge\tau_R}q_k\right]
 =E_\psi[1_{A_{R,m}}\mathcal C_{\tau_R}^K]\\
 &\le VP_\varphi(A_{R,m})+E[1_{A_{R,m}}C_{\tau_R}^{\mathrm s}]\\
 &\le\frac{R}{R-1}ED_{\tau_R\wedge m}
 \le\frac{2Rm}{s(R-1)n_{\mathrm{eff}}}V .
 \end{split}
 \tag{B19.8}
\]

\(\tau_R>m\) 时该响应量定义为零；它还不超过全 outside 预算 \(R_K=E_\psi S^--\mu^KX^2\le V\)。
这是早期越界路径上从 \(q_{\tau_R}\) 开始的全部未来，允许这些项远在 \(m\) 之后。
制造该前缀的上一查询对应 \(q_{\tau_R-1}\)，不被错误移入所删除的未来。
常数 \(R/(R-1)\) 已支付 \(B_{\tau_R}\) 的原 \(V\) 部分与超出部分。

## 4. 原历史、无限态及全实 Gaussian 后果

保留 ordered source/history 原规范 \(\nu(x,y,h)=w_xw_yG(x,y)\pi_{x\to y}(h)/V\)，全部零／奇查询均在 \(K_h\)，
对角 pair 使用空历史。原联合法为 \(\nu(dh)\rho(d\theta)\varphi(d\omega)\)，
每个前缀仍有 upper 概率 \(\prod_{i<j}s_i^{b_{i+1}}(1-s_i)^{1-b_{i+1}}\)。
spin lift 只替最后一个因子提供实现，再忘掉辅助数据；没有引入 \(S/V\) 偏置。
先对每个固定 \(h,\theta\) 证明 B19.6、B19.8，再平均其**未归一化**量，
得到同样上界及真正平均成本 \(E_{\nu\otimes\rho\otimes\varphi}D_{\tau_R\wedge m}\)。

无限态先固定可和源、有限 pin、\(K\)、前缀和 seed。自由盒的有限 pin 概率正，
混合符号诱导场保持；源尾用确定的 bounded-spin／簇质量误差恢复。
原 Ising 与可数独立硬币直接构造已采用的 free FK law；MH/PT 的临界着色 passage
给 \(E[X^2\mid\omega]=S\)。固定时域最多 \(2m\) 颗实际 pin，故所有停时量可积。
全部 future 才需公平扫描、固定 \(K\) 的双向 density 等价及 lower-to-upper \(L^1\)
完成。其 density 常数不对历史平均，最后 Tonelli 使用 \(K_h\) 几乎处处有限。
无 \(E|K_H|\)、completed scan 平均长度或共同增长的 source/history/box 极限前件。

对原临界完整 Gaussian \(g_N(x)=e^{-|x|^2/N^2}\)、
\(A_N^2=\mu_c(\sum_xg_N(x)\sigma_x)^2\)、\(w_N=g_N/A_N\)，
\(V_N=1\)，PB 给每个实 \(N\ge4\) 的精确式与单向下界

\[
 F_{\max,N}=\Gamma_N/A_N,\quad
 \Gamma_N=\sum_xg_N(x)G_c(x),\quad
 n_{\mathrm{eff},N}=\frac{A_N^2}{\Gamma_N^2}
 \ge c\frac{N^3}{\Gamma_N}\ge c'N.
 \tag{B19.9}
\]

它采用完整实际协方差的 HC infrared 密度、正定 Gaussian 卷积和 Poisson 估计；
没有遗漏谱原子、反向可比、点态空间幂律或新的临界指数。
对固定 \(R>1\)，\(m_N=o(n_{\mathrm{eff},N})\)，特别是 \(m_N=o(N)\)，
使早期越界概率及其全部未来响应都趋零；在每个实 \(N\) 构造后取极限，不抽子序列。

| 已付对象 | 成本与边界 |
|---|---|
| PB 每个实际前缀 | \(B_j/V\le1+4j^2/n_{\mathrm{eff}}\)，开端点响应之和的平方 |
| PB 前 \(m\) 步全部响应 | \(E\sum_{j<m}q_j\le4m^2V/n_{\mathrm{eff}}\)，真正 \(V_K\) telescope |
| SL 固定时刻二阶矩偏差 | \(E\lvert B_m-V\rvert\le2ED_m\le4mV/(s n_{\mathrm{eff}})\) |
| SL 早期越界及越界后全部 future | B19.6、B19.8 的线性 \(m/n_{\mathrm{eff}}\)，包括全部查询端点 |

辅助原 upper 自旋不能替代 lower 条件着色，故没有取得 \(A_j^-\le V_K+C_j^{\mathrm s}\)，
也没有给前 \(m\) 步全部 \(q_j\) 的无条件线性界，其中 \(V_K=\mu^KX^2\)。
以上是原方差规范的绝对界；若总原 outside 均值 \(\mathcal R_N:=E_{\nu_N}R_{K_H}\) 另满足 \(\mathcal R_N\ge\delta>0\)，排除量才为
\(o(\mathcal R_N)\)。否则相对界保留 \(V_N/\mathcal R_N\)，零响应分支不定义归一化法。
RT 的第二次相对截断不会消去这里的分母，fragmentation 的正量也不自动给正 outside 响应。

## 5. 独立有限反例只排除一个跨法后验比较

[作者交接 §4](../msg/author-handoff-batches-18-19.md) 与 [独立反例审查](../msg/review-posterior-clue-counterexample-batch-19.md) 保存一个 SL 冻结后发现的障碍。
三点星图中心 \(x\)、叶 \(u,v\)，\(X=\sigma_x\)，观察 \(\mathscr O=\sigma(\sigma_u,\sigma_v)\)。
lower 的两边 \(\tanh J\) 为 \(1/2,4/5\)，upper 将前者增为 \(3/5\)，
可由增加一条 \(\tanh K=1/7\) 的平行边实现。两法均为有限不均匀铁磁 Ising。
其后验 \(m_\pm=E_\pm[X\mid\mathscr O]\) 满足

\[
 m_-=\tfrac3{14}\sigma_u+\tfrac57\sigma_v,\qquad
 m_+=\tfrac{135}{481}\sigma_u+\tfrac{320}{481}\sigma_v,\qquad
 E_+m_-^2-E_+m_+^2
 =\tfrac{689}{980}-\tfrac{337}{481}
 =\tfrac{1149}{471380}>0 .
 \tag{B19.10}
\]

两个平方均在**同一 upper law** 下计算。它否定无额外条件、常数 \(C=1\) 的
\(E_+(E_-[X\mid\mathscr O])^2\le E_+(E_+[X\mid\mathscr O])^2\)。
这不违反最优预测的误差投影定理，也未否定其他带成本的比较。
因源只在中心一个点，任意 FK partition 的 \(S=S^-\equiv1\)，所以 **每个 \(q_j=0\)**。
它不是原三维齐次临界 Gaussian 源早期反馈线性界的反例，没有原历史正概率或正振幅结论。
audit_report 的 131-LF 完整手算审查 PASS 只绑定这个有限反例；作者已全文接受。

## 6. P64 的后置同业更新与当前缺口

[P64 完整来源摄取](../msg/p64-full-intake-batch-19.md) 在固定 pin 下全文读过正式主稿、独审、作者账及 adoption 四文件，另明示只读 P62 的 LF1–100。
本报告作者全文读这份 479-LF 摄取，不将其记作本人全文读取 P64 原四件或新增独审。
它是 SL 冻结后的研究地图更新，不能回填为 SL 的形成前件。

准确的新旧关系是：P62 已有**未缩放、未门控的完整最优非线性预测能量上界**；
P64 对同一 colored-current pool observer，新增实际源质量门内的观察强度平方。
用该法的着色前密度 \(0\le j\le B_{\mathrm{sel}}\)、实际门 \(W_E/\lambda\le L\)，
原两复制 Gaussian channel 精度为 \(\alpha w_z/\lambda\)，目标为 \(U=M_1M_2/V\)。
其未归一化 selected 条件预测能量满足

\[
 \mathcal E_{j,L}(\alpha)
 \le B_{\mathrm{sel}}\alpha^2L^2(1+2\sqrt3)^2 f(\delta+\upsilon),
 \quad f(x)=x[1+2\log(96/x)]\ (x>0),\quad f(0)=0.
 \tag{B19.11}
\]

这里 \(\delta\) 为该源半 Binder 亏损，\(\upsilon=\operatorname{Var}_{\mathcal B}\rho\)
是**完整 colored 基底**上的 \(\rho=\sum_CW_C^2/V\) 方差，\(0\le\delta+\upsilon\le1\)。
这是真正全部条件预测能量的上界，不是一个 Rayleigh 下证书。
小 \(\delta\) 不推出小 \(\delta+\upsilon\)，正选择质量也仍需证明。
门外已付尾没有 \(\alpha^2\)；当 \(\alpha\to0\) 去门须同时支付尾/\(\alpha^2\)。
归一化能量还须除实际正质量 \(m_L\)，不能把这个 colored law 改作 SL 的 ordinary FK law。
P64 保留正全空间信息与小门内 pool 信息并存的可能，未形成原题反证或正 pool 响应。

SL 的混合磁场输入来自 DSS *A new correlation inequality for Ising models with external fields*，[arXiv:2107.09243v3](https://arxiv.org/pdf/2107.09243)。
原作者和完整审者分别记录模型、Corollary 1.3 及相关段落的实际读取；
主定理完整归纳仍为引用输入，没有将高温推论用在临界点，也未主张一般带符号外场射线单调性。
CR 的实际自旋预算、PT 的原 filtration future 与 PB 的全实规范均按 SL §9 的明示范围采用。

本报告已完整读取 SL 707 LF、其独审 532 LF、合并交接 235 LF、有限反例审查 131 LF、P64 摄取 479 LF；未重新读取 DSS 原论文、P64 原四件或全部祖先。
没有运行新的数学程序、数值实验或形式证明器；只读文字、核身份并写本报告。
没有修改冻结主稿、独审、其他 unit 或远端。原固定 \(c,\Delta_\sigma\)、全实 mesh 唯一
\(\mathcal S'\) 场及全部实 Schwartz 混合矩、非高斯、完整 OS／聚类、
光滑分离核与全部有限像 Möbius/SCT 联合义务，及其确切否定，均未完成。
