# QMS042 完整新非贡献者独审：quantitative mixed Stein dilation

审者：peer032。最终数学判定：**完整 scoped PASS；无必须数学或来源修订，无本对象 R1。** 本票覆盖冻结 v1 全部八节、QMS1–39、所有未编号证明与完整审前交接。本文不预记作者接受或发表。

## 1. 冻结对象、实际完整读取与独审角色

| 对象 | 精确身份 |
| --- | --- |
| work/quantitative-mixed-stein-dilation.md | 25,269 B /408 LF /0 CR /final LF；blob 4c52db4d0328a0b4608342136e6eb64f93589ae4；SHA256 d535533e26b2d097f18832bea4ae5dd7533027e71a724961a7a9379e1fabb76e |
| msg/quantitative-mixed-stein-dilation.md（审前） | 13,744 B /98 LF /0 CR /final LF；blob 2dbadfc534f6e3b905d21f0d45aaa1e3c304fa6b；SHA256 a16946db30cf2fd11e904892760653a87fe8ac14bcbea49804adfb33c50ddc23 |

审者本轮真正全读 main LF1–145、146–285、286–408，完整读 pre LF1–98；随后重核两件完整元数据，再独立获取 clock：**2026-10-13 02:49:36 UTC**。本 review 路径创建前已经实际确认不存在。不是仅阅读作者摘要、增量或某一个公式后给全票。

本对象形成者为 root、audit033。peer032 未参与 QMS042 形成，未在正式冻结前读其候选或提出形成建议。peer032 在其他对象上具有作者及审者角色，尤其是 SPR041、FWB040 的共同作者；这些角色不延伸为本对象票，也不将旧来源角色隐藏为盲审。本票是一张新的完整非形成作者审查。

中途收到 SPR041 独审，审者短切换为该不同对象的作者，实际整读并接受其票、只追加该对象授权 handoff，再返回本次独审。SPR 的数学或审查结论不是 QMS 前件，SPR 通过未被用作本票依据。QMS main/pre 全程保持冻结。根 AGENTS.md 全30 LF及 own ENTRY.md 全67 LF已在本轮工作实际读过，未读 AGENTS2.md。

## 2. 本审者真正支付的 source 范围

**外部 primary。** 新实际打开官方 [Aizenman–Duminil-Copin, arXiv:1912.07973v4 HTML](https://arxiv.org/html/1912.07973v4)，实际读取本题必要的 LF750–879，含 §5.3 的模型和谱表示范围、Theorem 5.6 的 \(d>2,\beta\le\beta_c\) 量词、临界传递说明，以及最终 \(x\)-space 上界 (5.36)–(5.37)。采用的是这个明确的原 nearest-neighbor 红外上界，不把论文 d=4 主定理搬到 d=3，也不把更宽的工具返回范围声称成全文复审。原文中间 Fourier-volume 计算不是 QMS 的新证明步骤；QMS 的 all-real variance comparison 已在本稿自足证明。没有 PDF 字节或像素读取声明。

审者此前对同篇 §§3.1–3.2 实际 LF286–366 和 Appendix A 必要 LF1404–1487 的读取保留原范围；本次 finite repeated-label Lebowitz 还直接阅读以下固定 source 的完整计数证明，因此不靠继承作者的 source capsule。

**直接 .3.2 前件与优先边界。** 均通过 GitHub plugin 在固定 commit **7ae1b559dda523210d29d6ce7c0ca5764bd082ad** 取得原全文，unit 为 research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/。以下是本审者新实际读域；完整取得文件不等于完整阅读，表中明确区分。

| Work basename | Blob；原件大小 | 实际读域 |
| --- | --- | --- |
| gaussian-law-flow-entropy-and-score.md | 543f20d59f014c964fbc96ef9c2c4fbc8fdf90af；19,668 B /420 LF | 全文1–210、211–420 |
| signed-cumulant-current-response.md | fafd932a14bc0fdf3802e24edbad2d1cff3b8357；17,387 B /540 LF | 全文1–190、191–330、331–540 |
| gaussian-variance-spectral-coercivity.md | ce6428a42e71719f82be04bd3fba0740b01685df；16,004 B /440 LF | 全文1–190、191–440 |
| gaussian-law-flow-signed-energy.md | 166a24202325d6580486eb31d829461282b40e5d；15,851 B /329 LF | 全文1–191、192–329 |
| dlr-score-white-noise.md | 3e7e16f890a3baf396425cba0a9539c63efc4f1d；16,271 B /291 LF | 仅1–154，覆盖所用 §3 self-averaging；后文不认领 |
| dlr-score-smoothed-projection.md | 6b1f10341aab768dc1a23f2adf4c945b11691f6e；10,374 B /290 LF | 全文1–49、50–290 |

这些 plugin 原正文还以文本/字节工具重算了 Git blob，均与 connector 的固定 blob 精确一致。依次 SHA256 为：34f23c1a8e2a190c2031664fe823b49af0acd100be3ec6b614793c651691a16a；99ce2cb9099ee8fe268dc1be0546dee66923d66eccb088787558facd9cfc4742；db85feb96916ba75e8ed983c94f9773faa3cdcd54129d8922a4ca80f12f4abf9；eaf2c2bf068d832ae81f61b9a5378127948943ad6d46728ee9ddc711031d84fc；83d49dd4163565ff5d71f4355d6b2dc9413106a1b0f5a20eeef8d3a6aa049ff0；1c7c47af0ad86ea2eb8da32bb4c8e3b0d18f6813daf631d54d0c2616f4cd18d3。

**Own 直接 source。** work/spectral-bridge.md 在本地缓存缺失，故另经 GitHub plugin 从已公布固定 commit **9ccfb541d3f8a832137ec1d4a69ba93993e58c77** 只读取得；blob ffd6daaa22b018719a9f019021d060aeddb9902b，21,954 B /376 LF，SHA256 602d327fb15b91f9238be80ff8602b14dbfc6fcce191c5f0e437d007171475d5。新实际全文读1–200、201–376，含所用 instantaneous \(b_x\)、scalar jump 和 microscopic/projected 区分。

Own work/local-even-spin-scale.md 新实际只读 LF1–221，完整覆盖 LES9–18 的 finite normalization、两次 switching、free-box passage、finite signed Walsh 与 overlapping contacts；后续 H2 field 极限不采用。本地完整原件24,814 B /331 LF，blob eec59c26803bfac753bd80a2234a8b045ae8d83c，SHA256 8c6ea7cc097b5da5db526e1fa3ec7c669ea95a513371bce98dab2a44add9432d。

上述实际 source 阅读及 byte/hash 核验完成后的单独 clock 为 **2026-10-13 02:54:49 UTC**。没有读取这些旧 source 的全部 historical reviews/author acceptances，没有递归采用其所有祖先，也没有为它们重新投完整票。特别是 signed-energy 的 DSS matrix 祖先、SB 的旧程序 checker、旧 entropy 的 capacity lower bound 都不是 QMS 的证明前件；本审稿未运行其数学代码、未重审其未采用结论。各作者另有的原始读域仍只属于相应作者。

## 3. QMS1–5：原态、局部 DLR 与精确力规范

每条无向 NN 物理边的指数系数为 \(\beta_c\)，一个 site 的条件场恰为 \(\beta_c\sum_{z\sim x}\sigma_z\)，六个邻点无缺边、无 folded \(2\beta\)、无外加源场。原 canonical critical free state 平移不变、零场 spin-flip 对称，并满足本地 Gibbs specification。审稿采用这一原问题规定的 law，没有更换到 plus、随机域、annealed 或有限体积替代态。

条件均值 \(m_x\) 不依赖 \(\sigma_x\)。\(v_x=1-m_x^2\) 满足确定下界 \(\operatorname{sech}^2(6\beta_c)>0\)，所以 \(\nu=\mathbb Ev_0\) 正且固定。对 \(b_x=1-\sigma_xm_x\)，条件期望为 \(1-m_x^2=v_x\)，故 \(\mathbb Eb_x=\nu\)。它是固定七点 star 上的 bounded even observable，\(|b_x|\le2\)。后文采用的 \(b_x\) 与条件方差 \(v_x\) 区分清楚，未将两个随机函数逐样本等同。

Gaussian source 对每个固定 \(N>0\) 是 \(\ell^1\)，所以 \(V_N\) 有限；对角项与 \(G\ge0\) 给 \(V_N\ge A_N>0\)。归一化使 \(EY_N^2=1\)。\(\partial_{\log N}w_N=q_xw_N\) 和 \(a_x=w_N/\sqrt{V_N}\) 给 \(r_x=(q_x-k_N)a_x\)，确为真实同一 spin configuration 上的 \(R_N=\dot Y_N\)。

\(d_N=\nu\sum a_x^2=\nu A_N/V_N\) 是正数但允许趋零。QMS 没有假设 \(T_N\) 在全部 \(N\) 上 uniformly \(L^2\)-bounded。每个固定 \(N\)，\(D_x\) bounded 与系数 \(\ell^1\) 足以使 \(T_N\) 和本稿所有 polynomial observables 有界。\(HY_N/d_N\) 只是与旧 rate-one generator 的一致记号；新证明直接用 DLR，不需要新增无限生成元的构造或极限。

## 4. QMS10–16：全 Poisson 项、实尺度与实际 dilation

\(G\) 是正定且 \(G(0)=1\)，因此其谱表示可取 probability measure \(\rho\)，无需谱密度。对 Gaussian 的 Fourier convention，\((2\pi)^{3/2}N^3\) 的 prefactor 和 \(\exp[-N^2|p+2\pi\ell|^2/2]\) 的每个 alias 均正确。后者非负，使 \(\widehat w_N(p)>0\)。

对于 \(c\ge1\)，逐项 \(\exp[-c^2N^2u/2]\le\exp[-N^2u/2]\)，故 \(\widehat w_{cN}\le c^3\widehat w_N\)。平方后对同一正测度积分给 \(V_{cN}\le c^6 V_N\)，并非从红外点态上界推断一个相对方差下界。

逐项 \(\partial_{\log N}\widehat w_N\le3\widehat w_N\)；即便 Fourier 导数有负项，因 \(\widehat w_N>0\)，仍可乘以它积分得 \(\dot V_N\le6V_N\)。下界 \(\dot V_N\ge0\) 则使用 real-space 的 \(G,w_N,\dot w_N\ge0\)，不是把 Fourier 导数误当非负。于是 \(0\le k_N\le3\) 且 \(V_{\sqrt2N}/V_N\le8\)，对全部 \(N>0\) 成立。

每个紧的正尺度区间上，alias series 及其固定阶导数受 Gaussian summation 一致控制，有限 \(\rho\) 允许微分与积分交换；real-space sums 也有同样确定支配。没有丢非零 alias、没有先令 \(N\to\infty\) 再定义 \(R_N\)。

多项式 \(q+3\) 可被 \(e^{q/4}\) 吸收，故 \(|r_x|\le Cw_{\sqrt2N}(x)/\sqrt{V_N}\)。以正系数 \(Z_N=\sum|r_x|\sigma_x\) 作二阶 majorant，GKS positivity 和上面的 ratio 给 \(\operatorname{Var}R_N\le\operatorname{Var}Z_N\le C\)。微分 \(EY_N^2=1\) 给 \(E[Y_NR_N]=0\)，QMS 没有把辅助 Laplace-energy 随机变量当成实际 \(R_N\)。

## 5. QMS17–18：重复标签、带符号系数与矩界

完整读取 fixed signed-current source 的 §1 后，有限 zero-field 公式的 repeated-label 范围已直接核实：source sets 先作 parity reduction，coincident pair 为 empty source，顶点与自己连接；固定总 current 的四个标签按 multiplicity 分组，仍得到 \(-U_4=2G_{ab}G_{cd}P^{ab,cd}(a\leftrightarrow c)\ge0\)。没有额外 diagonal subtraction。有限 spin moments 非负由 GKS；每个重复情形也可通过 \(\sigma_x^2=1\) 直接核。

只将 bounded finite spin moments 通过 free-box exhaustion，然后固定 \(N\) 作 source \(\ell^1\) 截断。QMS 不需要声明某无限 current connection event 在局部弱极限下连续。四点 Lebowitz 右侧保留三种 pairing，所有 labels 相等时上界为3而左侧1，亦无冲突。

\(EY_N^4\le3\) 由 \(a_x\ge0\) 与 variance one 得到。对 \(R_N^2Y_N^2\)，先在展开的四点 spin moments 中取两处 \(r\) 的绝对值；因为这些 moments 非负，才合法得到 \(E[R_N^2Y_N^2]\le E[Z_N^2Y_N^2]\)。再对正系数两类源应用四点 pairing：

\[
E[Z_N^2Y_N^2]\le \operatorname{Var}Z_N\,\operatorname{Var}Y_N
  +2(E[Z_NY_N])^2\le3\operatorname{Var}Z_N.
\]

这条证明没有将 signed-source Lee–Yang 或 entrywise positivity 升格为一般矩阵比较。它足以给所需 uniform mixed fourth moment。另 \(EY_N^4\ge(EY_N^2)^2=1\)，所以 \(0\le B_N\le2\)、\(\|Y_N^2-1\|_2\le\sqrt2\)。

## 6. QMS19–23：原 IR、两次 switching 与 Walsh 成本

ADC 最终 \(x\)-space bound 在固定 \(\beta_c>0\)、原 NN 耦合和 \(d=3\) 下正好给 \(G(z)\le C(1+|z|)^{-1}\)，原点由 \(G(0)=1\) 吸收入常数。没有使用 H2 或一个已证明的 anomalous exponent；也没有把 \(d=4\) triviality 当成三维输入。

对 LES13–16 的两次 switching，审者逐步重核：分离非空偶集合 \(A,B\) 的 covariance 为 \(G_{A\cup B}P^{A\cup B,\varnothing}(\mathcal F_A^c)\)。失败分量有奇 \(A\) parity，由总边界偶性也有奇 \(B\) parity，故 union bound 可取第一跨对 \(i,j\)。Switching 消去其 connection indicator，给 \(G_{ij}G_{(A\cup B)\setminus\{i,j\}}\)。

余下 \(A\setminus i,B\setminus j\) 都非空且奇，任何该源 current 必有一个同时含奇数两类源的分量，故第二次 union bound/switching 再给一对 \(G_{k\ell}\)，剩余 spin moment 不超过1。所有 source denominators 都来自同一有限 connected positive free box，且不需要平移不变 finite-box correlation。这正是 QMS20 的四重和，常数可粗而方向正确。

固定偶局部 \(b_x\) 有有限 even Walsh expansion。相距足够远时两个 star 及任意非空 Walsh 子集分离，每个 cross distance 与 \(|x-y|\) 可比；两处 IR 各付一幂。对 signed Walsh coefficients 取绝对值，得到 covariance 的绝对上界 \(C_b(1+|x-y|)^{-2}\)，没有声称 \(b\) 的 covariance 为正。有限个重叠位移用 boundedness 处理，constant term 在 covariance 中消失。这里完全不用 LES 后文的 H2 或 plane summability。

对任何 signed \(p\)，covariance double sum 的绝对值被 \(\ell^1\) 支配。近位移 \(|z|\le N\) 的 kernel 和是 \(O(N)\)，每个自相关系数和至多 \(\|p\|_2^2\)；远位移 kernel 至多 \(N^{-2}\)，总系数积和至多 \(\|p\|_1^2\)。故 QMS23 对所有实 \(N\ge1\) 正确，接触项已在近区，未假设三维 covariance 可绝对求和。

## 7. QMS24–28：小 \(d_N\) 精确消去与 mixed signed 自平均

审者直接代入 \(a=w/\sqrt V\)、\(r=(q-k)a\)、\(S=A/V\)、\(d=\nu S\)，得到

\[
\frac{a_x^2}{d}=\frac{e^{-q_x}}{\nu A_N},\qquad
\frac{a_xr_x}{d}=\frac{(q_x-k_N)e^{-q_x}}{\nu A_N}.
\]

因此大或小的 \(V_N\) 不是被粗界消去，而是完全代数约掉；\(\nu\) 有明确正下界。不能把这一步解释成 \(d_N\ge c\)，主稿没有这样做。

Gaussian lattice sums 对所有实 \(N\ge1\) 给 \(A_N\asymp N^3\)。下界可保留中心边长与 \(N\) 成比例的整点立方体；上界及带 \(q\) 的和可由宽 Gaussian/unit-cube comparison 付出。由于 \(0\le k_N\le3\)，\(\sum|(q-k)e^{-q}|\le C N^3\)、\(\sum(q-k)^2e^{-2q}\le C N^3\)。于是 \(\|\eta\|_1\le C\)、\(\|\eta\|_2^2\le C N^{-3}\) 真的是绝对 signed-weight 界，不依赖 \(\sum\eta\) 的相消；\(\alpha\) 同理且 \(\|\alpha\|_1=1\)。

\(h_N=\sum a_xr_x/S_N\) 恰等于 \(\tfrac12\dot{\log A_N}-k_N\)。这给 \(E\Gamma_{1,N}=1\)、\(E\Gamma_{r,N}=h_N\)。把两组系数代入 QMS23，variance 都是 \(O(N^{-2})\)，取平方根才得到 QMS28 的 \(O(N^{-1})\)。两个 fluctuation norms 的常数对所有实尺度统一。

## 8. QMS29–36：混合 cubic jump、contact 与四阶 cumulant

固定除 \(x\) 外全部 spins，\(\sigma_x=\pm1\) 的条件概率为 \((1\pm m_x)/2\)。直接两点代入得到 \(E[D_xF]=E[v_x\delta_xF]\)。同一计算把 \((1-\sigma_xm_x)F\) 的两个条件权都化为 \(v_x/2\)，所以 QMS31 正确；其中 \(b_x\) 被积分而不是逐样本替换为 \(v_x\)。

令 \(Y=U+a\sigma_x,R=W+r\sigma_x\)。手工展开奇次 \(\sigma_x\) 部分，得到

\[
\delta_x(RY^2)=2aUW+rU^2+ra^2.
\]

而 \(Y^2\)、\(RY\) 在 \(\sigma_x=\pm1\) 的均值分别为 \(U^2+a^2\)、\(UW+ar\)。因此 \(\sum ar\,E[v(U^2+a^2)]+2\sum a^2E[v(UW+ar)]\) 与 \(\sum a\,E[v\delta_x(RY^2)]\) 的差精确是 \(2\sum a^3r\,Ev=2\nu\sum a^3r\)。除以 \(d=\nu S\) 产生 QMS33 的负号和系数2。这里不是 diffusion chain rule，也没有吸收一个未量化 contact error。

DLR 对 \(F=\sigma_y\) 给 \(E[D_x\sigma_y]=\nu1_{\{x=y\}}\)：当 \(y\ne x\)，\(F\) 对 \(\sigma_x\) 可测常数；当 \(y=x\)，离散导数为1。故 \(E[TY]=1\)、\(E[TR]=h_N\)。三者中心化、\(EY^2=1\)、\(ERY=0\)，使

\[
\kappa_4(T,R,Y,Y)=E[TRY^2]-h_N.
\]

用 QMS33 和两密度的均值逐项减去，恰得 QMS35。遗漏 \(h_N\) 会错误保留 order-one 接触，正文没有遗漏。两 fluctuation 项分别由 \(\sqrt2\,\|\Gamma_r-h_N\|_2\) 和 \(2\|\Gamma_1-1\|_2\|RY\|_2\) 控制，已由前文付出 \(C/N\)。

最后

\[
\frac{\sum a_x^3r_x}{S_N}
=\frac1{V_N}\frac{\sum(q_x-k_N)e^{-2q_x}}{A_N}.
\]

分子绝对值先在求和前控制为 \(C\sum e^{-q_x}=CA_N\)，因此 jump 大小至多 \(C/V_N\le C/A_N\le CN^{-3}\)。没有使用 jump 的符号，也没有假设更强 susceptibility growth。QMS6 因而成立，主导误差是旧 even-local 波动而非这个 jump。

## 9. 无限和、有限截断及各尺度量词

主稿先固定 \(N\)，所有 coefficient vectors 及相应 polynomial envelopes 都是 \(\ell^1\)，spins 与局部 \(D,b,v\) 均有界。这给 source 多项式的确定一致尾界；density sums 及 rearranged sums 也绝对收敛。可以先同时截断 \(a,r\)，应用有限 polynomial DLR，再让截断扩张。此时无限态 \(\nu,V_N,d_N\) 始终是固定正确定量，不以有限盒方差替换。

有限 volume 只用于支付固定原 spin moments 的 GKS/Lebowitz/两次 switching；bounded local DLR 亦可直接在 infinite Gibbs specification 中使用。没有需要证明 local weak current convergence 推出非局部 crossing-event convergence 的步骤。

归一化系数及其导数在紧正尺度区间 \([N_-,N_+]\) 有共同确定 Gaussian 尾界。\(V_N>0\) 连续，故其倒数及固定阶导数在该区间也有界。这足以微分 moments、给 \(F_N\) 局部连续并积分。所有最终常数已直接处理 \(N\ge1\)，没有未付的整数到实数插值或 small-scale base。

## 10. QMS37–39：未平滑 joint force 与 signed primitive

对同一原 law 微分 \(B_N=3-EY_N^4\) 得 \(\dot B_N=-4E[R_NY_N^3]\)。另一方面逐项展开

\[
F_N=E[(T_N-Y_N)R_N(Y_N^2-1)]
=E[T_NR_NY_N^2]-h_N-E[R_NY_N^3]
=\kappa_4(T_N,R_N,Y_N,Y_N)+\dot B_N/4.
\]

末项 \(E[YR]\) 为零，所以 QMS38、QMS7 的符号、系数4和 \(Y^2-1\) subtraction 都正确。若换成 \(Y^2\)，会再有 \(h_N\)，不能随意吸入 \(O(N^{-1})\)。

固定 \(N\) 下所有变量有界，test \(R_N(Y_N^2-1)\) 对 \(\sigma(Y_N,R_N)\) 可测。故 conditional expectation 的定义直接允许以 \(P_N=E[T_N-Y_N\mid Y_N,R_N]\) 替换力。它不要求 \(Y_N,R_N\) 有密度，也不要求两者独立。条件仅给 \(Y_N\) 的 scalar projection 一般不能替换，因为 test 还含 \(R_N\)。

将 pointwise \(C/s\) 误差对 \(ds/s\) 积分，精确得到 \(C(1/N-1/M)\)，包括 \(M=N\) 的零误差。使用连续的未投影期望 \(F_s\) 定义积分，避免了为 uncountably many \(s\) 选共同 conditional-expectation version 的可测性要求。

余项 \(\epsilon_N=\dot B_N-4F_N\) 对 \(dN/N\) 绝对可积。因此固定起点后，\(B_N\) 收敛与 signed primitive \(\int F_sds/s\) 收敛等价；两者差一个已收敛余项与常数。\(0\le B_N\le2\) 仅给该 primitive 有界，并不给它收敛、不给 \(F_N\) 的绝对可积或 total variation 界。作者已明确保留这一逻辑边界。

## 11. 旧先例、真实新增与 source 不继承

实际全文 entropy/score source 已有 Gaussian-probe \(N^{-1}\) averaging (1.7)、scalar cubic \(E[TY^3]-3=O(N^{-1})\) (4.3)、conditional-score lower bound，以及固定噪声的 entropy identity (7.5) 和 integrable error。QMS 对这些均明确归功，未声称首次发现 DLR force、integrable local error 或 normalized law-flow。

旧 (7.5) 的 test 来自 \(Y+\varepsilon G_0\) 的 density score，并且保留 \(E\operatorname{Cov}(T,R\mid Y+\varepsilon G_0)\)；QMS7 的 test 为未平滑 \(R(Y^2-1)\)，条件投影是 joint \((Y,R)\)。两式对象确实不同；QMS 的新增是 exact mixed cubic/contact 计算及其 unsmoothed quantitative Binder 接口，不是把旧熵公式去掉噪声符号后宣称得到新结论。

Variance source 已完整保留 Poisson indices、实际 dilation variance 与 \(j-k\) 接触。QMS 使用其中方法优先权，同时完整给出较短的 \(V_{cN}/V_N\) proof，不借其 auxiliary energy law 偷换 \(R_N\)。Signed-current source 已有 native normalized Binder response；signed-energy 已付 signed-gradient/raw contraction 的特定符号。这些均未被误称为 QMS 新发现，也未被误用为 QMS39 的符号。

Own SB 已有 instantaneous \(\sum a_x^2b_x\)、scalar cubic jump 和 microscopic/projected 区分；QMS 的 mixed 计算与其 scalar 特例一致。White-noise §3 和 smoothed-projection 的先例范围也与作者所述吻合。本审者对这些直接 source 的实际阅读不代表为其全部更深祖先重新认证，更不把旧票相加成 QMS 多票。

## 12. 未获结论与完整交接一致性

整份 main 与 pre 的 law、notation、tiny denominator、contact、mixed cumulant、joint projection、all-real quantifiers 和误差界一致。没有 H2、固定 critical exponent、Gaussian limit branch、unsmoothed density 或随机域 prior 偷渡。其未付事项包括：force pairing 的符号/消失/绝对可积，Binder 极限存在与正性，all-mesh covariance 或 law 唯一性，固定纯幂幅度稳定，完整 OS 重建和 Möbius 协变。

特别是 uniform \(R_N\) 的二阶界不等于 uniform \(T_N\) 界；小 \(d_N\) 的微观放大未被新结果消除。高频 force 可以很大，但本稿只控制指定 mixed cumulant。精确 Gaussian identities 没有 alias remainder，不代表 signed normalization drift 已获符号。原 non-Gaussian full conformal-limit 问题保持 OPEN。

作者形成期的全文读回与时钟只作为真实行政范围记载，未当独审票。审者未读取或声称未来作者接受；本 review 不修改作者正文、交接、其他 unit 或共享规则，也没有 report、README 或发布动作。

## 13. 最终审查决定与冻结纪律

**完整 scoped PASS。无必须数学修订、无必须来源修订、无本对象 R1。** 全部八节/QMS1–39/未编号证明/pre98 已审，原模型和所列量词下的核心结论成立。特别核准：每个 alias 的精确谱比较、重复标签处理、绝对 signed-weight 成本、归一化系数中的 \(V_N\) 与 \(d_N\) 精确相消、系数2 jump、\(h_N\) 接触、joint conditional projection、精确 \(C(1/N-1/M)\) 与 signed-primitive 等价范围。

这是 QMS042 的唯一一张完整非贡献者新票，不扩展任何旧 source 票，也不包含对未采用旧 source 后半/祖先的全对象认证。全部新数学检查均为手推；工具只读取文本、处理 byte/hash 和保存该唯一授权 review，没有数学程序、枚举、simulation 或 CAS。

本票保存后还须实际全文读回、重核 main/pre/review 元数据，再另取独立 clock 才正式交付；本段不预填这一未来动作、作者接受或发表。作者是否接受由其实际全文阅读本票之后决定。
