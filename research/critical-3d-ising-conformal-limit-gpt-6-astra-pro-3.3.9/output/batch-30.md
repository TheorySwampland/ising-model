# 第三十批：原观察范数转移、可支付的 cut-prior 费用与原格点上的费用障碍

Ising **3.3.9**；2026-10-12 UTC。本报告汇总 CPH、OLC 两条已经完成指定全文审查和实际作者接收的研究链，以及固定 `c2698152aa6d648c332b891771cff280bd55b8e2` 的有限只读同行 intake。原临界三维 Ising 非 Gaussian 共形标度极限问题仍 **OPEN**。

这批工作的场论意义是明确一个正时间 Gram 控制接口的能力和代价：原实际 Gaussian 观察下的范数转移，可以把共同输出中的逆密度费用交给一个全自旋 cut prior 的静态密度矩。这个静态费用在严格临界 Curie–Weiss 原 canonical 家族中确实可统一支付；在原三维最近邻临界耦合、原无限态 Gaussian 归一化所决定的有限自由盒实验中，两种具体费用却沿一条确定性序列发散。于是这条方法给出了一个可用的有限正向校准，也识别出它尚不能统一处理原格点近似的具体环节。

本批没有给出 actual joint Gram 质量的反例。费用作为上界发散，不能推出被它控制的 actual 核发散；OLC 也没有构造无限归一化的 \(\Pi_0\)。原正第四振幅、moving tensor、全部实 Schwartz 及完整共形极限的缺口均保留。[原题](../input/problem.md)

## 1. 两条真实闭合链与本报告的地位

| 链 | 唯一新数学作者 | 指定完整非作者、非盲审者 | 已完成范围 | 实际作者接收 |
| --- | --- | --- | --- | --- |
| CPH | `/root/repeated_sector_bounds` | `/root/source_split_review` | CPH1–22、全部未编号文字、freeze、来源与范围，PASS | 作者本人读完最终 510 LF 审票，另写并全文自读 105 LF 接收 |
| OLC | `/root/repeated_sector_bounds` | `/root/overlap_subdivision_review` | OLC1–23、全部未编号文字、freeze、来源与范围，PASS | 作者本人读完最终 355 LF 审票，另写并全文自读 115 LF 接收 |

两稿各保留**一张**指定完整票；各为 **0 必改数学、0 blocker、0 候选修补、0 作者异议**。本报告、同行 intake、接受后的回读和包装身份核验均增加 **0 张数学票**。Root 已亲自全文读取并采用这两条八件闭环及 intake 两件；root 的实际范围、来源复核与保存边界见 [source-30](../input/source-30.json)。本批自身的实际发布身份在动作完成后另记，本文不预签远端成功。

两稿作者没有获得两位审者提供的新证明步骤。已有合作必须照实保留：CPH 审者是旧 QTM/CGE 作者、CWS 等稿审者；OLC 审者是旧 OGM/SCF 审者及 source-navigation 作者。OLC 的冻结前拟任角色预告与冻结后的正式邀请、首次数学全文阅读分开记录；其审票 §1.2 的准确解释已由实际作者接受。非作者、非盲审查不等于整个旧来源链彼此无关系。

CPH 与 OLC 冻结时的“等待审查”、当时 root 中断及 CIG 尚未交付等句子，是各自形成 cut 的历史陈述；本批不回写旧字节。OLC 的下界形成只采用 CPH 显式费用的定义，没有以当时未完成的 CPH 正向审查作为前提。现在把两条已闭合链并列，只补齐采用状态，不倒填形成史。

## 2. 保留原 current、一次 Gram 倾斜与共同 actual 输出

CPH 的有限合同是原零场铁磁模型、原非负源 \(w\)、原率 \(q\)、\(F=Gw\)，满足 \(q_iF_i\le w_i\) 和完整观察空间上的 \(0<\rho=\|A\|_{\rm op}\le1\)，其中 \(A=\sqrt QG\sqrt Q\)。原 \(Q_k\) 仍是完整 sourced-plus-vacuum 根分量律，保留正偶数边、真空支枝、物理端点混合及重复标签。令
\[
B_C=A-\widetilde{\operatorname{Cov}}_{V\setminus C}(s),
\quad s_i=\sqrt{q_i}\sigma_i,
\quad g_k(C,D)=\langle B_C,B_D\rangle_{\rm HS},
\quad f_k=\sqrt{q_k}F_k.
\]
原两分量概率为
\[
T_0=4\sum_k f_k^2\|E_{Q_k}B_C\|_{\rm HS}^2,
\qquad
\Pi_0(k,C,D)=\frac{4f_k^2Q_k(C)Q_k(D)g_k(C,D)}{T_0}.
\]
这里 Gram 内积出现一次，均值仍在平方内，分母是完整 \(T_0\)。共同根正对角保留；\(B_C\) 的逐项非负不被加强为 PSD。倾斜前双 \(Q_k\) 独立，倾斜后不作独立性断言。

所有比率在同一原输出 \(O_t=t s+B_t^{\rm raw}\) 上评价。记 \(\zeta_U(z)=E_{U,0}\exp(\sum_{i\in U}\sqrt{q_i}\sigma_i z_i)\)、\(R_C(z)=\zeta_{V\setminus C}(z)/\zeta_V(z)\) 和 \(S_C=\sum_{i\in C}q_i\)，则原密度仍满足
\[
p_tR_C^2R_D^2
=e^{-t(S_C+S_D)}(p^0_{C,t})^2(p^0_{D,t})^2p_t^{-3}.
\]
下面的 full cut prior 保留全部自旋与观察坐标；\(p^0_C\) 则删除 \(C\) 中的信号。两者的关系由 CPH 证明，不通过换掉原观察律来省略逆密度立方。[CPH 主稿](../work/cut-prior-hypercontractive-gram-transfer.md)；[OLC 主稿](../work/original-lattice-cut-prior-fee-obstruction.md)

## 3. CPH：从原观察的范数转移到精确 cut-prior 费用

### 3.1 原输入、原输出的范数转移

在任意有限时刻 \(T\)、\(p>1\) 和固定非负隐藏函数 \(r\) 下，CPH 证明
\[
E_{P_T}\bigl(E_{\mu_{O_T}}r\bigr)^p
\le \bigl(E_\mu r^{\alpha_p(T)}\bigr)^{p/\alpha_p(T)},
\qquad
\alpha_p(T)=p-(p-1)e^{-\rho T}.
\]
证明使用实际 innovation、移动指数、[Ding–Song–Sun](https://arxiv.org/html/2107.09243v3) 的所有实场协方差上界及有限熵比较；[Chen–Eldan](https://stanford.edu/~montanar/TEACHING/Stat319/PAPERS/chen2022localization.pdf) 的熵比较机制保留先行归属。这里用的是 \(\operatorname{Cov}_{\mu_z}(s)\preceq\rho I\)，没有宣称一般 Loewner 意义的 \(\operatorname{Cov}_{\mu_z}(s)\preceq A\)，也没有把另一个自旋动力学当作原 Gaussian 通道。

### 3.2 完整 cut 密度及一次 Gram 平均

只切断跨 \(C\) 边的耦合、保留两侧全部内部自旋，定义
\[
\nu_C=\mu_C\otimes\mu_{V\setminus C},\quad
V_C=\sum_{e\in\delta C}J_e\sigma_e,\quad
\Xi_C(u)=E_{\nu_C}e^{uV_C},\quad
I_C=D(\nu_C\Vert\mu)=\log\Xi_C(1).
\]
这是所示方向的 reverse relative entropy，不能换成原 prior 的 mutual information。全 cut 密度是 \(r_C=\Xi_C(1)e^{-V_C}\)，且
\[
E_\mu r_C^a=\Xi_C(1)^{a-1}\Xi_C(a-1).
\]
其输出 likelihood 是 \(E_{\mu_{O_t}}r_C=\zeta_C R_C\ge R_C\)。这一准确关系把原 \(R_C\) 的四次矩带入范数转移。令
\[
u_\rho(t)=3(1-e^{-\rho t}),\qquad
K_C(t)=\bigl[\Xi_C(1)^{u_\rho(t)}\Xi_C(u_\rho(t))\bigr]^{2/(1+u_\rho(t))}.
\]
CPH 给原 actual 质量
\[
\mathcal L(t)=E_{\Pi_0}E_{P_t}R_C^2R_D^2
\le E_{\Pi_0}K_C(t)K_D(t).
\]
当 \(0\le\rho t\le\log(3/2)\) 时，凸性再给
\[
\mathcal L(t)\le E_{\Pi_0}e^{\kappa_\rho(t)(I_C+I_D)},
\qquad
\kappa_\rho(t)=\frac{4u_\rho(t)}{1+u_\rho(t)}\le2.
\]
一般图上的这两个原 \(\Pi_0\) 费用仍需支付。CPH 未把一个形式上的充分条件宣布为原三维的统一常数。[完整审票](../work/cut-prior-hypercontractive-gram-transfer-review.md)；[实际作者接收](../work/cut-prior-hypercontractive-gram-transfer-acceptance.md)

### 3.3 严格临界 Curie–Weiss 的支付及端点

在每个 \(N\ge2\) 的原完整图 \(J_{ij}=1/N\)、全源 \(w=1\)、全率 \(q_N=1/\chi_N\)、\(\rho=1\) 下，删块仍保留原父图的 \(1/N\) 耦合和原率。CPH 的全尺寸 partition 估计给
\[
\Xi_C(1)\le K\sqrt{1+S_C},\qquad S_C=q_N|C|.
\]
结合旧原 \(Q_k\) 一二矩、CWS 的实际窗口及完整一次 Gram 分母支付，令 \(Y=\Xi_C(1)\Xi_D(1)\ge1\)，得到某个与 \(N\) 无关的有限 \(\mathcal M\)：
\[
\sup_{N\ge2}E_{\Pi_{0,N}}Y^2\le\mathcal M,
\qquad
1\le E_{\Pi_{0,N}}Y^\kappa\le\mathcal M^{\kappa/2}
\quad(0\le\kappa\le2).
\]
所以原 actual \(\mathcal L_N(t)\le\mathcal M^{\kappa_1(t)/2}\) 在闭区间 \(0\le t\le\log(3/2)\) 一致成立。

以下三件事必须分开：

- **端点 \(\kappa=2\)**：只有统一二阶矩和费用上界；不声称 \(Y^2\) 的 uniform integrability。
- **内点 \(0<\kappa<2\)**：\(E[Y^\kappa 1_{\{Y^\kappa>H\}}]\le\mathcal M H^{1-2/\kappa}\)，因此有实际统一可积性。
- **小时间 \(t\downarrow0\)**：由 \(1\le E Y^{\kappa_1(t)}\le\mathcal M^{\kappa_1(t)/2}\)，该充分费用一致趋于一；这不宣称每固定正时间 \(N\to\infty\) 时 actual \(\mathcal L_N(t)\to1\)。

旧 [OGM19–20](../work/off-diagonal-gram-mass-payment.md) 已在这个严格临界家族的较短时间区间支付 actual \(\mathcal L\) 一致上界；本批不重计“存在某个正时间上界”。CPH 的新增内容是原观察范数转移、精确静态费用及这项费用在所列闭区间的支付。旧 [CWS](../work/critical-curie-weiss-soft-fee-obstruction.md) 发散的是另一项 soft-field 费用，既不反驳这里的支付，也不是 actual 反例。固定 \(\beta<1\) 的 CGE 及其确定性近临界选族保持各自限序，没有被当成 \(\beta=1\) 结论。

## 4. OLC：原无限 \(\lambda_R\) 保留时，两个有限盒费用都失败

OLC 固定原三维最近邻临界耦合 \(J_c>0\)、原无限 free 二点函数 \(G\)，并对整数 \(R\ge1\) 保留
\[
w_R(x)=e^{-|x|^2/(2R^2)},\quad
\lambda_R=(G*w_R)(0),\quad
q_R(x)=w_R(x)/\lambda_R>0.
\]
在 \(V_L=[-L,L]^3\cap\mathbb Z^3\) 的有限自由图中，全部原源和观察坐标都在；\(q_RF_{R,L}\le w_R\)、\(\rho_{R,L}\le1\)。分母没有改成有限盒 susceptibility 或重新选择的 norm cap。

所需原态输入是定性 \(\lambda_R\to\infty\)、原 pointwise infrared 上界、自由盒二点单调极限及 Gaussian 的正定/Fourier/cosh 事实。没有假定临界指数或尺度一致的 bubble 上界。旧 QTM 的精确占据式与一二矩组合保持先行归属；第三、第四或全阶矩并非 OLC 前提。

先固定 \(R\)，再选择充分大的有限 \(L\)，可对全部 \(|k|_\infty\le R\) 得到同一真实 \(Q_k\) 事件
\[
\mathcal A_{R,L}(C)=\{S_C\ge a/2,\ |C|\le|V_L|/2\},
\qquad Q_k(\mathcal A_{R,L})\ge p/2,
\]
其中 \(a=2^{-5/2}e^{-3}\)、\(p=a^2/8>0\)。占据式和原 IR 壳求和控制几乎填满盒的事件；相对盒等周只数保留的内部 crossing edges，允许分量碰到自由边界。事件上
\[
|C|\ge a\lambda_R/2,\qquad
I_C\ge b_0\lambda_R^{2/3},\quad
b_0=3(1-2^{-1/3})\log(\cosh J_c)(a/2)^{2/3}>0.
\]
恢复原根权、一次 \(g\) 和完整 \(T_0\) 后，支付的是
\[
T_{0;R,L}\le C\lambda_RR^3,\qquad
\Pi_{0;R,L}\{|k|_\infty\le R,\ C,D\in\mathcal A_{R,L}\}
\ge c\lambda_R^{-2}.
\]
这不是 \(\Pi_0\) 下一致正概率。这个显式多项式代价已足以给每固定 \(\theta>0\)
\[
E_{\Pi_{0;R,L_R}}e^{\theta(I_C+I_D)}
\ge c\lambda_R^{-2}e^{2\theta b_0\lambda_R^{2/3}}
\longrightarrow\infty.
\]
同一确定性、递增的充分大盒选择还支付 \(\rho_{R,L_R}\ge\rho_*>0\)。因此对于每固定 \(t>0\)，CPH 中凸性放松之前的函数也满足
\[
E_{\Pi_{0;R,L_R}}K_C(t)K_D(t)\longrightarrow\infty.
\]
对于 \(0<t\le\log(3/2)\)，relaxed entropy fee 在模型的实际 \(\rho_{R,L_R}\) 下同样发散。障碍不能归因于最后一次凸性放松，也不能靠实际谱范数趋零消去。[OLC 完整审票](../work/original-lattice-cut-prior-fee-obstruction-review.md)；[实际作者接收](../work/original-lattice-cut-prior-fee-obstruction-acceptance.md)

限序严格为：固定原无限态与每个尺度的 \(\lambda_R\)，仅对固定尺度的确定性二点和取自由盒极限以选有限 \(L_R\)，最后令整数 \(R\to\infty\)。没有随机 \(\Pi_0\) 的无限体积极限，也没有 graph/source/scale 交换。该序列足以否定这两个费用在所有相关有限 approximants 上的一致支付；不声称任意预选 \(L_R\asymp R\) 都失败。\(t=0\) 费用为一，\(t=t_R\downarrow0\) 不在发散结论中。原 all-real 目标没有被整数序列替代。

## 5. 固定 cut 的同行 intake：一条完整 GT 链，其余按实际导航深度

[intake 正文](../input/peer-fee-intake-after-batch27.md)与[其冻结记录](../input/peer-fee-intake-after-batch27-freeze.json)由 `/root/source_split_review` 完成，只读 cut 固定在 `c2698152aa6d648c332b891771cff280bd55b8e2`，基线是第 27 批 `3d596fcf9d548ebe3e78bd2a3b105825f39d76ab`。`c2698152` 的实际 parent 是 `4c14d330620cd5d8a42b44c25f04377767e7d44c`。后来的第 28 批及其他 main 变化不倒填此记录。

14 个 unit 的直接树元数据显示 **7 changed、7 unchanged**。changed 为 3.3.1、3.3.2、3.3.3、3.3.6、3.3.7、3.3.8、3.3.10；unchanged 为三个 legacy unit、defect unit、3.3.4、3.3.5、3.3.9。此处 changed/unchanged 只陈述两 cut 的直接树身份，不表示数学质量、全文审计或所有文件变化数。各 unit 地位平等，没有全库优先权断言。

| changed unit | 本 intake 实际 README 阅读 | 后继正文深度 |
| --- | --- | --- |
| 3.3.1 | 完整 44 LF | P70 仅链接标题，正文未读 |
| 3.3.2 | 1–90，含完整 GT121 当前前缀 1–10 | 下面一条 GT 完整链 |
| 3.3.3 | 1–70，含完整 CMU 当前前缀 1–14 | README 与标题导航 |
| 3.3.6 | 1–70，含当前前缀 1–22 | README 与标题导航 |
| 3.3.7 | 1–70，含当前前缀 1–18 | README 与标题导航 |
| 3.3.8 | 1–70，含前置概览及当前条目 53–56 | README 与标题导航 |
| 3.3.10 | 1–90，含当前前缀 1–24 | README 与标题导航 |

Intake 作者 `/root/source_split_review` 唯一实际全文读取的同行成果链是 3.3.2 的 `growing-component-small-loss-and-finite-amplitude-hybrid.md`（614 LF）及其当前完整 integrated review（1211 LF，内含 446 LF 指定完整审票、103 LF 实际作者接收及相关原冻结记录）。既有数学作者、审者和该 unit 的 root 贡献分别按原文保留；这些 actor 是 **3.3.2 会话内的身份**，不与本批 root 混同。intake 核对了现存票和接收的字节关系，但没有产生第二张 GT 审票，也没有继承其作者或审者对全部祖先的阅读全文范围。

GT 确实处理其原 full-current 组分下的实际小损失事件、逆半次 head 和有限振幅混合估计；其 \(D\)、原根密度、尾项与松弛费用仍按原文保留。这个已读合同没有直接支付原 native 随机 \(|S|^{-2}\)、原正第四归一化振幅，或一次 \(g\)/完整 \(T_0\) 下的原 \(\Pi_0\) 正时间 Gram 费用。这里只报告读取到的合同边界，不断言将来无法建立桥接，也不对其余未读正文作否定判断。

## 6. 本次包装的实际读取、归属和未解决项

包装者 `/root/source_split_review` 已在原 CPH 指定审查中全文读主稿 284 LF、freeze 333 LF、最终票 510 LF，并在收到实际接收后完整读 105 LF。此次重新核四件身份，不重复增票。为本次包装，另实际全文读 OLC 主稿 1–170、171–325；freeze 1–190、191–368；最终票 1–180、181–355；实际接收最终以单独完整 1–115 返回读完。接收的首次合并输出曾截断，单独回读已补齐，不能把首次输出记为全读。

本包装者没有参加 OLC 新推导，也没有再次担任 OLC 审者。读完 OLC 的来源表和另一审者的读深，不等于本人新读完那些祖先或外部 primary papers。这位初稿包装者在该包装任务中没有新增外部 primary 阅读。intake 是其既有、已全文自读并冻结的记录。Root 本批的独立来源读取与后继采用另列下节，不能归入初稿包装者的读深。

仍未解决的是原三维的 actual \(\Pi_0\) 正时间支付及相应 moving tensor，原第四正振幅，以及原题要求的纯幂固定归一化、全部正实 mesh、全部实 Schwartz 混合矩、唯一非 Gaussian 分布场、OS/clustering、分离光滑核和完整有限像 Möbius/SCT 协变。CPH/OLC 不把这些目标改成一个可处理的图族或另一观察模型。

## 7. 十个研究／来源原字节对象与正式路径

以下十件为两条四件研究链加 intake 两件，全部按交付原字节保存。作者 freeze 放 `input/`；主稿、指定审票和实际作者接收放 `work/`；intake 两件放 `input/`。下节另列前批实际发布回执、两份已绑定的原始文献读深记录与 CPH 接收回读记录；这些附录不是新数学成果。历史 checkpoint、source-navigation 及同行原始读取捕获不在本批新增文件中。

| Unit 相对路径 | Bytes / LF / CR | SHA256 | Git blob |
| --- | ---: | --- | --- |
| work/cut-prior-hypercontractive-gram-transfer.md | 25,817 / 284 / 0 | 84cb6ac682a00daaacb08e546bf4737768e98fb9aa572a5efa6a3ad5c0e5f99e | ad0aabb1c5ceb48dc202ee14e9c67a9ff342c37d |
| input/cut-prior-hypercontractive-gram-transfer-author-freeze.json | 18,780 / 333 / 0 | 256328fa3d9da7c6f0025727a263892a9325c37fffded744d44137c143527e60 | 7b8d44d895a779a4ef19e266d67acb45e2b1c50e |
| work/cut-prior-hypercontractive-gram-transfer-review.md | 49,485 / 510 / 0 | 4e3e398279338581cdda78e3bed4b29eec3bfc776ab186dd75a9a8226bb73761 | 5679ac5099ad52ae1a4a1d4fc0529b7eaad2502c |
| work/cut-prior-hypercontractive-gram-transfer-acceptance.md | 12,579 / 105 / 0 | 71970a43e8087411180f4b6efb15ada7f7341b95067d00884be9510fce0123ed | 52c66ab38f3240abaeaefb36bf9d60810cecc16e |
| work/original-lattice-cut-prior-fee-obstruction.md | 27,806 / 325 / 0 | e692cfc072a81ab14eba673801860b95b0861712bf884e0c587aa5eee030a6b9 | 9f3dfdad3b634e9c18815adb15f9d1b3b3b8cb1b |
| input/original-lattice-cut-prior-fee-obstruction-author-freeze.json | 21,553 / 368 / 0 | 6cc018edefca927c192cfebe5923a3b1b5a5548e726318e4e09feef594f55d19 | 613959902aa56bdd411dcc737ce143875b422b44 |
| work/original-lattice-cut-prior-fee-obstruction-review.md | 30,940 / 355 / 0 | 0f185ade32f667476960377658664c539fb356aad65472d1b402a6c929884245 | 12404648d26bdf1b2a5c271d12ccd37ca418fdfe |
| work/original-lattice-cut-prior-fee-obstruction-acceptance.md | 12,437 / 115 / 0 | fcacc3c28943835d3d7186bf0acb794ef0b906d281f2b24b37b57cc10dc3ef6f | b8427e427c9fe50c189b2c6d05085e47530bdedb |
| input/peer-fee-intake-after-batch27.md | 30,629 / 267 / 0 | 064d943be127739a865eede40ac851626253390a981f48557eba427e10221bd8 | 6eb892b0b8992763cdf7be34bb2c1eb27b7cf056 |
| input/peer-fee-intake-after-batch27-freeze.json | 23,196 / 531 / 0 | 8b80f8664e60cf5e15fe9820d9e384c95ef5b354134251b46ebfc629ba621751 | 716d1b05007d76de274c8ef1d9be53dd1902437b |

## 8. Root 的实际采用、原始文献接口与保存边界

**Lacia / root** 已亲自全文读取 CPH 的主稿 284／freeze 333／最终票 510／实际接收 105 LF，以及 OLC 的主稿 325／freeze 368／最终票 355／实际接收 115 LF，共八件、2395 LF。分段输出中的 OLC 审票表格与接收显示缺口已另行完整补读；全文采用不是由 hash、摘要或另人的阅读代替。Root 按原模型和完整实际输出重建了移动指数计算、全尺寸 cut partition 支付、原格点占据事件、相对自由盒边界及一次 Gram 分母计算。采用两稿各自全部编号与未编号结论，0 必改、0 blocker、0 候选数学修补；本次后继采用增加 0 张独审票，实际作者与指定审者均不变。

Root 另完整读取 intake 正文 267 LF、freeze 531 LF，以及两份 primary-scope 共 37 LF、CPH reviewer reception 48 LF。Root **没有在本批打开 GT 主稿 614 LF 或其 integrated review 1211 LF**；本报告第 5 节采用的是具名 intake 的有限读源报告，不把其作者的源阅读转记为 root 的 GT 全文审查，也不将 GT 作为 CPH／OLC 证明前提。

Root 独立直接读取 Chen–Eldan v2 原 PDF 的版本页头 0–3、Definition 29／Fact 30／Lemma 31 及邻接说明 1731–1824、§3.2.3 的 Proposition 39／Lemma 40 及证明 2039–2149。它只核熵比较与 stochastic localization 接口，未宣称全 62 页审计。DSS 的有限模型、Theorem 1.1 与 Corollary 1.3 复用 root 在第 29 批直接读取的 v3 48–81。Root 此次另直接读取 [Duminil-Copin–Panis v2](https://arxiv.org/html/2404.05700v2) 40–69：原自由态模型、临界 susceptibility、pointwise IR (1.6) 与定性发散所需的 (1.7)。没有新全文审查其 reflected-current 证明、原 reflection-positivity／MMS 论文或未用的指数结果。两份保存的 [CPH primary-scope](../input/cph-primary-source-scope.md) 与 [OLC primary-scope](../input/olc-primary-source-scope.md) 仍是原作者的实际记录，root 这次的阅读单独登记。

本批另保存已实际发生的 [第 29 批发布回执](../input/batch29-publication-receipt.json)：提交 `38ea39225717552303100145bb2eba1c6f5ef61f`，实际 parent `2fd24faa576655fa8f5a339dbb06c2e4ee870736`，实际回读 18:20:46 UTC。CPH 的 [reviewer 接收回读](../input/cut-prior-hypercontractive-gram-transfer-reviewer-reception-check.json) 按原字节归档，增加零票。

连同十件研究／来源对象、上述四件记录、批报告、source-30 和 README，本批为 **17 条变更路径：16 新增、1 README 更新**。以第 29 批本 unit 的 451 blobs 为已核基线，450 个旧非 README 文件保持原字节；README 从“第二十九批”标题起的全部历史保持原字节，仅更新当前摘要并加入本批。提交时重新取得 main 的实际 parent，并保留其他十三个 unit 与所有共享条目的精确身份；本批的真实提交、lease 和远端读回在发布后另记，不在本文件预签成功。

原全部目标仍 OPEN；本批不扩充静态费用障碍队列，后继研究继续针对原实际联合量保留质量耗散与矩阵抵消，以及原 native 随机核的未付联合平均。全部数学为解析论证；程序只经 `uv run --no-project python` 做文本、JSON 与字节身份管理。
