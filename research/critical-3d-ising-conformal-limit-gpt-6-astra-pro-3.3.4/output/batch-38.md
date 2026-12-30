# 第 38 批：线性源路由与真实首次失配图的方差支付

2026-10-09 UTC。Unit：**Ising 3.3.4**。audit_response 起草，root 完整读回后按实际远端与发布事实整合。本批采用已经冻结并分别完整非作者审查通过的 LR 与 FMV，及 native 的来源准备。各原件、角色与原始审查状态保持原字节；本报告不增加数学审查票。

**本批只读基线为 main 7b0250393fffbb2b72beafc931d046e5115a3775，tree d2878ae96c9a44a7f698dded94659e6f1dec32c7，观测时间 2026-10-09 10:16:57 UTC。** 完整清单有 11377 个非目录叶、13 个地位平等的 unit、本 unit 813 叶。清单由固定不可变 root/research/各 unit 子树完整组装，所有 989 个 Git tree 对象重新计算核同；没有声称一次成功的根递归返回。[远端地图](../input/remote-main-intake-batch38.md)列出全部 unit 的变化；804 个旧本地非导航文件与 3 个 remote-only 叶受保护。

第 37 批研究提交 [ba43a75c](https://github.com/TheorySwampland/ising-model/commit/ba43a75c2ff3ae232560bce58c6a93c543088af7) 的 24 个完整原始 UTF-8 body、1,552,408 bytes 已逐字节及五项身份核同。独立回执 [7b025039](https://github.com/TheorySwampland/ising-model/commit/7b0250393fffbb2b72beafc931d046e5115a3775) 的 38,038 bytes／786 LF 也已完整核同。回执第一次条件更新返回 UNKNOWN；随后只读观察到旧父的 peer P44 直接后继，own812 不变且回执路径不存在，才把相同冻结 blob 重整合到新父并成功 CAS。原错误、实际新父和回执完整读取均保留在后续执行记录，不推断底层错误原因。

来源中的历史固定 ref、null 绑定、作者阶段 review pending 及各 actor 实际读域保持原样。[来源索引](../input/batch38-source.json)和[采用范围](../input/adoption-scope-batch38.md)明确区分原始证明、现有审查和当前旁绑定。QST、Schwartz-tail 后继及高阶根矩 checkpoint 均不是本批数学前提；本批未来的发布与回执仍须按发生事实另记。

[原始题面](../input/problem.md)完整保留：固定零场、单位最近邻耦合的临界自由三维 Ising，固定正的纯幂归一化和 $\Delta_\sigma\in(1/2,1)$，全实 mesh 无子列的唯一同一 $S'$ 场、全部固定实 Schwartz 混合矩、非退化及同场非高斯性、完整标量 OS／反射正性／Euclidean 不变性／clustering、离对角光滑核与归一二点函数 $|x-y|^{-2\Delta_\sigma}$，以及全部有限有效 Möbius 变换（含 SCT）。**联合目标仍 OPEN，既未证明也未反证。**

本批在原法则中支付两个具体接口：LR 把全第二源允许下的第一源相关下界改为线性几何成本；FMV 把真实原首次失配完成测度在失配查询图上的普通方差损失控制在线性缺陷量。两个结论均保留未支付的后继成本，不把 fresh-spin 或相对方差结论当作上述完整目标。

## 1. 冻结材料与角色

| 结果 | 作者 | 已有完整非作者审查 | 本次整合采用 |
|---|---|---|---|
| [LR 主稿](../work/linear-cubic-source-routing-batch38.md)与[完整非作者审稿](../work/review-linear-cubic-source-routing-batch38.md)，LR1–20 | audit_native | audit_response，PASS，无修改 | 主文 214 LF；作者/审者各三件，保留原字节 |
| [FMV 主稿](../work/first-mismatch-variance-transfer-batch38.md)与[完整非作者审稿](../work/review-first-mismatch-variance-transfer-batch38.md)，FMV1–15 | audit_scale | audit_response，PASS，无修改 | 主文 171 LF；作者/审者各三件，保留原字节 |
| [B38 来源准备](../work/source-accounting-batch38.md)及[完整可逆原账](../input/source-accounting-batch38.json) | audit_native | 不属于新的数学审查 | memo、来源账、freeze 三件；只采用其原件/来源结构核验及明示读域 |

Root 对 LR 提出了改进 CDT 成本的问题，对 FMV 提出了考察失配接口的问题与范围要求，没有提供这两篇的新公式或证明步骤。Root 在更早 post-TH 图比较中的贡献仍按原记录保留。本报告起草者是两篇已有的完整非作者审者；本次转录不产生第二张审查票，也不替代 root 的最终阅读。

LR 的正文和审稿仍各自保留作者阶段状态与后来的完整 PASS。CDT 的原已审立方成本及其历史状态没有回写。FMV 的 PCC/OC/QVL/MC 来源和既有完整完成 Hölder 比较也不重新署名。

## 2. 共同记号及两种不同的实际 law

令 $w=w_R$ 为原完整 Gaussian，$X_R=\sum_z w_R(z)\sigma_z$，并沿原缺陷约定记

$$
V=E X_R^2,\qquad
\delta=\frac{3V^2-E X_R^4}{2V^2},\qquad
c=\frac{E X_R^4}{V^2}=3-2\delta\in[1,3].
\tag{B38.1}
$$

物理标记始终是有序的 $(a,b,x,y)$，允许重复；只有 source 集合作对称差抵消。两个 law 分别为：

| law | 初始四标记质量 | 真实整数流 source | 名义初始 source |
|---|---|---|---|
| 原 $P$ | $w_aw_bG_G(a,b)\,w_xw_yG_G(x,y)/V^2$ | $(ab,\varnothing)$ | $(ab,\varnothing)$ |
| proper $Q$ | $w_aw_bw_xw_yg_G(abxy)/(cV^2)$ | $(abxy,\varnothing)$ | $(ab,\varnothing)$ |

两个标记 pair 在 $P$ 下独立；$Q$ 下不作此假设。上表的 $ab$ 和 $abxy$ 是相应 source XOR 的简记，不丢掉重复的物理 occurrences。两色奇偶回答分别记录，使用同一既定名义 NS 规则和环境兼容顺序；物理 $(ab,xy)$ pair-pair law 不是这里的原 $P$ 历史 law。

令 $H_k$ 是删去前 $k$ 条实际已答查询边的物理图。共同停止 $T$ 是名义消源，或下一条边删除将分离物理目标时的**回答之前**。后一条边未回答，也未删除于 $H_T$。FMV 另保留原 $P$ 的普通完成时刻 $\tau$、完整原记录 $\beta$ 和 $H_\tau=H_\beta$；$T$ 与 $\tau$ 不可互换。

## 3. LR：一层骨架支付整个偶 source 的 T-join

LR 的确定性 host 是 $\mathbb Z^3$ 最近邻图，或每边至少两个格点的有限轴对齐整数立方盒；单点盒可平凡处理。它不是任意有限图的路由定理。设非空有限连通顶点集 $S$ 与有限被删边集 $F$ 满足每条 $F$ 边至少有一个端点在 $S$，记 $H=G\setminus F$。取一层骨架

$$
\mathcal N=\{v\in G:\operatorname{dist}_\infty(v,S)\le1\},
\qquad |\mathcal N|\le27|S|.
\tag{B38.2}
$$

Timár 的 Theorem 4 给出这里需要的精确方向：对 $G\setminus S$ 的任一连通分量 $C$，其可见外 $*$-边界 $\partial_C^*S$ 在**最近邻**图中连通。可见点可选在有界 hole 或无穷分量内；有限盒版本就在该盒内路由。该方向不能替换成较弱的“最近邻外边界是 $*$-连通”。

把一条 $H$ 路径每次离开 $S$ 的 excursion 改走同一 $C$ 的该边界，保留原未删 entry/exit 边。替换段的边两端都在 $S$ 外，因而不可能属于 $F$。这得到

$$
v,w\in S:\quad
v\leftrightarrow_H w\ \Longleftrightarrow\
v\leftrightarrow_{H[\mathcal N]}w.
\tag{B38.3}
$$

若 $B$ 是一个 $H$ 分量中的连通实际 CP core，所有擦除片只经一个保留顶点附着，则 endpoints 在 $B$ 的简单 $H$ 路径不能通过某个片返回另一保留顶点。对替换路径去环后，它仍在真正 $B$ 内。于是任意可行有限偶集 $A\subset S\cap B$ 的整个 T-join 可放在一个有限连通骨架中；对该骨架取**一棵**生成树并按两侧 source 奇偶保留边，给出

$$
\partial\Gamma=A,\qquad
|\Gamma|\le|\mathcal N|-1\le27|S|-1.
\tag{B38.4}
$$

这没有逐 source pair 另作路由后乘上源数。$A=\varnothing$ 取空 join；不是实际单顶点 attachment 的任意所谓 core 不在此合同内。

## 4. LR：原完整电流根与任意第二源

在原 proper $Q$ 的完整两整数流 positive-support union 中取 $K_a,K_b$，孤立根保留，同一分量被两个根命中时重复计数。定义

$$
U=|K_a|+|K_b|,\qquad
M_w=\sum_{K_a}w+\sum_{K_b}w,\qquad
D=\|a-b\|_\infty.
\tag{B38.5}
$$

这些完整根是证明见证，不添加为算法的可观测信息。继承 CDT/RSO 的逐路径事实：每条实际删边 incident 于 $K_a\cup K_b$，CP 投影后的第一名义源 $A_{1,k}$ 仍在该集合内，且原 Gaussian origin 时钟满足 $\sum_{k<T}w(z_k)\le6M_w$。它包括 double-even 查询；其边未必 occupied，但 origin 仍属于原根。

连接 $a,b$ 的 coordinate-order 路径长至多 $3D$，与两根合成 $|S|\le U+3D$ 的连通集。对每个实际前缀的有效、原记录可测且包含两个目标的 CP core $B_k$ 和其真实投影源，令 $s_k=g_{B_k}(A_{1,k})$。固定真实边耦合的 $t=\tanh\beta\in(0,1)$，GKS 与整个 join 给

$$
\boxed{s_k\ge t^{27(U+3D)}.}
\tag{B38.6}
$$

临界应用固定 $t=\tanh\beta_c$。此界允许**所有**实际可行投影第二源 $A_{2,k}$，无需把第二源复位为 vacuum，无需剩余目标连接概率 $\zeta_k$ 或 SC 的 $\gamma$ 下界。它没有更换两色 law、CP core 或历史；空第一源给 $s_k=1$。真实根的固定 source 有限性和可数物理标记混合保证这里的几何见证几乎处处有限。

## 5. LR：原法则中的线性对数阈值源尾

令 $d_k\in[0,1]$ 是原 predictable mask/cost，且在原允许 query、前分离停止域外为零。对任意实数 $n\ge0$，由 B38.6 和原时钟逐路径得到

$$
E_Q\sum_{k<T}w(z_k)d_k
 1_{\{s_k<t^{27(n+3D)}\}}
\le6E_Q[M_w1_{\{U>n\}}].
\tag{B38.7}
$$

特别可用 $d_k=m_kb_{F,k}$，其中 BK 的辅助期望已经先取完，$b_F=\mathcal A_F/r\in[0,1]$。对原 predictable flag $\mathcal J_k$，原账户精确为

$$
cE_Q\sum_{k<T}w(z_k)m_kb_{F,k}\mathcal J_k
=\frac1V E_\mu\sum_k\sum_{x,y}
w_xw_yw(z_k)m_k^{xy}\mathcal A_{F,k}^{xy}\mathcal J_k^{xy}.
\tag{B38.8}
$$

每个 target 的实际 core、source、stop、flags 留在自己的求和中。原 target prior $w_xw_yG_G(x,y)/V$、prefix density $r/(cG_G(x,y))$ 与 $b_F=\mathcal A_F/r$ 精确抵消。隐藏的完整根事件只用于 B38.7 的路径支配，不能把它作为 predictable flag 塞入这条取消式。

沿既有 RSO/RM-v2 全实尺度合同，$R\ge R_0$、$L\ge16$，记 $\lambda_R=\max_z E(X_R\sigma_z)$，则

$$
E_{Q_R}M_{w_R}^2\le60\lambda_R^2/c_R,\qquad
Q_R(U\ge L\lambda_R)\le
p_R(L):=\min\{1,(2\delta_R+C_*L^{-1/2})/c_R\}.
\tag{B38.9}
$$

这里保留真实 $2\delta_R$ 及既有常数域。令 $n=L\lambda_R$，Cauchy–Schwarz 得

$$
\frac1{\lambda_R}E_{Q_R}\sum_{k<T}w_R(z_k)d_k
1_{\{s_k<e^{-27\log(1/t)(L\lambda_R+3D)}\}}
\le6\sqrt{60/c_R}\sqrt{p_R(L)}.
\tag{B38.10}
$$

未截断标记时 $D$ 必须保留。在初始 $D\le AR$ 上可将阈值换成 $e^{-27\log(1/t)(L\lambda_R+3AR)}$；若移除这个 flag，另加至多 $6\sqrt{60/c_R}\sqrt{Q_R(D>AR)}$。这里的概率是原四标记 $Q_R$，没有宣称它对 $R$ 一致小。

固定 $A>0,\rho>0$ 后，保留实际宏观标记事件

$$
\mathsf I_{A,\rho,R}
=\{\text{四标记互异},\ D\le AR,\
\min_{v=b,x,y}\|a-v\|_\infty\ge\rho R\}.
\tag{B38.11}
$$

原第一整数流在 $a$ 的有限 source 分量必须包含 $b,x,y$ 中另一个 source，故 $U\ge\rho R$，从而 $D\le(A/\rho)U$。这不需要 $R$ 与 $\lambda_R$ 的新纯幂关系。于是一般第二源的实际预算为

$$
\boxed{
\frac1{\lambda_R}E_{Q_R}\sum_{k<T}w_R(z_k)d_k
1_{\mathsf I_{A,\rho,R}}
1_{\{s_k<e^{-C_{A,\rho,t}L\lambda_R}\}}
\le6\sqrt{60/c_R}\sqrt{p_R(L)},\quad
C_{A,\rho,t}=27(1+3A/\rho)\log(1/t).
}
\tag{B38.12}
$$

对任意实际 $R_j\to\infty$、$\delta_{R_j}\to0$ 序列，右侧按 $\lim_{L\to\infty}\limsup_j$ 趋零。更强的原窗口、likelihood、covariance、clock 或辅助 masks 可以继续保留，但本式不证明宏观标记事件的频率。线性成本替代 CDT 的立方成本仅是新 LR 的结论，不改旧 CDT 原件。

## 6. FMV：真实失配完成测度与 prospective physical graph

FMV 的有限模型是固定正有限耦合的连通自由最近邻 cubic 子图及任意非零非负源；临界应用转至原完整 Gaussian。使用同一原观察 $\nu\le T$，允许 PCC 的 crossing/covariance 观察或更早共同观察。令 $N=cQ$，其原停止密度为

$$
R_k=r_k/G_0(x,y),\qquad R_0=\xi,\qquad
dN|_{\mathcal F_{k\wedge T}}=R_{k\wedge T}\,dP,\qquad E_P\xi=c.
\tag{B38.13}
$$

这里 $R_k$ 是 likelihood，尺度符号仍为 $R$，二者不可混同。对活跃 $k<\nu$，选择边 $e_k$ 已由已答 prefix 确定。物理删除不依赖下一奇偶答案，所以

$$
H_k^+=H_k-e_k,\qquad
h_k=1-V_w(H_k^+)/V\in[0,1]
\tag{B38.14}
$$

在回答前可测。$H_k^+$ 是该允许 answer 后的 physical query graph，不是答案后的 CP core，更不是原最终 $H_\tau$。导致允许退出的最后答案仍计入；目标分离答案或观察前已停止的查询没有对应项。

设 $p_k,q_k$ 为真实 joint two-color 答案 kernels，$v_k=\operatorname{TV}(p_k,q_k)$。对初始 mark event $\mathcal A$，令 $L_0=1_{\mathcal A}\xi$，在原支持答案上更新

$$
L_{k+1}=L_k\min\{1,q_k(z_k)/p_k(z_k)\},\qquad
0\le L_k\le1_{\mathcal A}\min(\xi,R_k),
\tag{B38.15}
$$

并在 $\nu$ 后冻结。对原 predictable $g_k\in[0,1]$，OC 的真实原完成测度是

$$
\mathfrak F_g(f)
=E_P\sum_{k<\nu}g_k(L_k-L_{k+1})f(k,\beta,x,y),
\qquad m_g=\mathfrak F_g(1)\le c.
\tag{B38.16}
$$

失配处实际原答案具有 $(p_k-q_k)_+/v_k$ law，随后沿同一原 currents 继续到 $\tau$；$v_k=0$ 无失配质量，不必定义残余答案 law。终端密度 $J_g=\sum g_k(L_k-L_{k+1})\le1_{\mathcal A}\xi$ 不等于 predictable compensator。仅对非负 predictable $h$ 才有精确边际

$$
\mathfrak F_g(h_k)=E_P\sum_{k<\nu}g_kL_kv_kh_k.
\tag{B38.17}
$$

完整终端记录的一般函数不享有这个替换；B38.14 正是可以合法代入的量。

## 7. FMV：首次命中与线性缺陷支付

旧 QVL 在相同 proper $Q$ 上给出原物理损失级数

$$
\mathscr L_T=\sum_{j<T}\frac{V_w(H_j)-V_w(H_{j+1})}{V}\in[0,1],
\qquad E_Q\mathscr L_T\le
\mathcal B(\delta):=\min\{1,3(2\delta-\delta^2)/c\}.
\tag{B38.18}
$$

对 $0\le u<1$，令 $\sigma_u$ 是首次活跃 prefix 满足 $h_k>u$。PCC 的 common-prefix first-hit 不等式、$L\le R$ 和真正停止密度给出

$$
\mathfrak F_g\{h_k>u\}
\le E_P[1_{\{\sigma_u<\nu\}}L_{\sigma_u}]
\le cQ\{\sigma_u<\nu\}
\le cQ\{\mathscr L_T>u\}.
\tag{B38.19}
$$

最后一步使用 $Q$ 在命中后仍读取这条允许 query，其累计物理损失含 $h_{\sigma_u}$；没有加入被禁止的目标分离答案。先条件望远镜求和再按 $u$ 作 layer cake，得到真实原完成 measure 上的已付结论

$$
\boxed{\int h_k\,d\mathfrak F_g
\le\min\{m_g,c\mathcal B(\delta)\}
\le\min\{m_g,6\delta\}.}
\tag{B38.20}
$$

精确系数是 $c\mathcal B(\delta)=\min\{c,3(2\delta-\delta^2)\}$。本上界不需初始 $L^p$、likelihood 下界、source 下界或确定 horizon，也不证明 $m_g$ 的正下界。对任意额外 $[0,1]$ 完整记录 restriction，非负 $h$ 积分由测度支配仍受该预算控制；未来相关 restriction 不因此获得 B38.17 的 predictable 等式。

在 $Q$ 坐标取 $K_0=1_{\mathcal A}$、$K_{k+1}=K_k\min(1,p_k/q_k)$，正共同质量时 $K_k=L_k/R_k$。相应失配测度忘掉 index 后被 $cQ$ 支配，其失配答案是 $(q_k-p_k)_+/v_k$。两坐标仅有相同的 prequery-prefix/选中边边际，故共享 $H_k^+$；其答案、后续图和整个完成记录通常不同。这个解释不构造相同的两套整数 current，也不把 $P$ 完成 law 换成 $Q$。

## 8. FMV：随机有限失配图的新自由自旋及质量分母

若 $m_g>0$，在真实 $\mathfrak F_g/m_g$ 下给定 $(k,\beta,x,y)$，用 MC/QVL 已有 source-adapted coupling 新抽 $H_k^+$ 的自由自旋。其上侧每次都是同一原 $G$ 自旋 marginal，因而上侧独立于**整个**原完成记录，包括 mismatch index 和 marks。该自旋不是条件于生成 currents 的旧 replica。

对确定有限探针 $|f_i|\le A_iw$、$0\le A_i<\infty$，记 $A_{\rm obs}^2=\sum_iA_i^2$、$Y_i=M_{f_i}/\sqrt V$，同一耦合给

$$
W_2^2\!\left(\mathcal L_{\mathfrak F_g/m_g}(Y_{H_k^+}^{\rm fresh}),
                  \mathcal L_G(Y)\right)
\le A_{\rm obs}^2\min\{1,c\mathcal B(\delta)/m_g\}.
\tag{B38.21}
$$

任意整个原完成记录的有界测试 $Z$ 和固定 Lipschitz $\Phi$ 满足

$$
\left|E_{\mathfrak F_g/m_g}[Z\Phi(Y_{H_k^+}^{\rm fresh})]
-E_{\mathfrak F_g/m_g}Z\,E_G\Phi(Y)\right|
\le\|Z\|_\infty\operatorname{Lip}(\Phi)A_{\rm obs}
\sqrt{\min\{1,c\mathcal B(\delta)/m_g\}}.
\tag{B38.22}
$$

$m_g=0$ 时不定义上述归一概率。额外完整记录 restriction 须使用它自己的实际正质量；不能沿用较大的原 $m_g$。若在给定缺陷塌缩族中 $m_g\ge m_0>0$ 且探针/测试常数统一受控，则分别为 $O(\delta)$ 和 $O(\sqrt\delta)$。正质量若来自 PCC，必须保留其原初始 $L^p$ 及 same-family 合同；可选发散 index 版本仍保留原 H/P39 假设。这些正质量输入不是上界本身已证。

## 9. 保留未付项：原终端图与逆 likelihood

在原初始标记统一 $L^p$ 合同下，固定 $p>1$，既有 OC/TH 与 post-TH 比较已经给

$$
\int\ell_\tau\,d\mathfrak F_g\le B_p\delta^{1-1/p},
\qquad \ell_\tau=1-V_w(H_\tau)/V.
\tag{B38.23}
$$

其原终端图 fresh-spin 后果也属已有结果。因为 $0\le h_k\le\ell_\tau$，B38.20 不能反向支付额外的 $\ell_\tau-h_k$。共同停止处更精确的剩余项是

$$
\int\ell_T\,d\mathfrak F_g
=cE_Q\!\left[\frac{J_g}{R_T}\ell_T\right].
\tag{B38.24}
$$

$J_g$ 在 $\mathcal F_\nu$ 可测且 $\nu\le T$；支持内 targets 仍相连、source normalizers 可行，故 $R_T>0$，支持外按零密度约定。这不是 $Q$ 坐标的 $K$ decrement。若限制于 $0<K<\infty$、$a>0$ 的 $\xi\le K,\ R_T\ge a$ sector，可得到 $c(K/a)\mathcal B(\delta)$，但这不证明该 sector 的宏观付费频率。上 likelihood guard 或初始 $\xi$ 的 $L^p$ 不能控制这个后期逆密度；prequery lower guard 也不保证越过最后答案后仍存。

原 $P$ 继续到 $\tau$ 时还可能读取共同比较中省略的目标分离边。因此，即使得到某个 guarded $H_T$ bound，也不等于 $H_\tau$ 的 bound。QVL 的未加权预算没有支付 B38.24 的整个额外权重。

LR 的未付项同样具体：对 $\log(1/s)/\lambda_R$ 的尾控制不能积分出所需的 $s^{-\alpha}$ 指数成本；它不使固定 $\varepsilon$ 下 SC 的 $\gamma<\varepsilon$ 占用自动趋零，不证明固定正连接证书或宏观 marks 频率。原 Gaussian 时钟及 $\lambda_R$ 归一化没有被替换成 POS 更大的多项式空间时钟，HSA/BAC 动态辅助因子与全 source-amplified occupation 仍保留。

## 10. 临界限序、来源与执行边界

LR 的几何证明直接作用于实际无限模型的每个有限 history，有限 source 根几乎处处有限后再作可数 mark 混合。它只以有限路径及真实 CP 单附件 factorization 取得 spin 下界，不把 skeleton 当 observed current，也不对 whole-current law 宣称 TV 收敛。有限盒路由是该盒内另行有效的确定性定理。全实尺度估计先固定完整源与 $R$，经非负 horizon/Tonelli 后才使用 B38.9；没有同时增长 source 和外盒的无依据限序。

FMV 在已构造的原固定 $R$ law 中先作有界 horizon 的 first-hit 与条件非负求和，再用 $L\le\xi$、$E_P\xi=c$ 增加 horizon。原真实完成记录由既有 KS/OC 合同几乎处处有限；每个有失配质量的 index 都是有限整数，故仅选择可数个有限删边图的已有 critical coupling。固定 $R$ 的可和 Gaussian 尾保证固定探针 passage 和可积性。没有要求 expected lifetime、无限删边图自由态或统一于 $R$ 的 cutoff。

外部几何输入准确归功于 [Timár, Boundary-connectivity via graph theory](https://arxiv.org/pdf/0711.1713)。作者与既有独审各自成功取得的文本页首均标识 arXiv:0711.1713v2，日期为 27 September 2011，实际完整检索读域各为 L0–388；Theorem 4 及可见边界定义/证明是所用合同。本报告不复制其全文、不伪称 cache 是 PDF 原字节，也不把未成功返回像素的 screenshot 当视觉读取；作者失败的显式 v2 URL 请求按旧账保留。这里陈述作者及原独审的实际旧读域。Root 在本会话亦独立读完同一 observed-v2 检索文本 L0–388；第一次中段截断经完整再次返回补齐。Root 不继承他人的 primary 阅读，不提供 PDF 原字节身份或视觉读取声明，本报告不另复制论文全文。

冻结数学包共有 **12 原件、323231 bytes**。加 native 来源准备三件构成本草稿的 15 件材料。四个原来源账含 **40 个直接 occurrences、19 个不同直接 source blob**，LR 两账各 9 条，FMV 两账各 11 条。直接来源计数、230 个递归本地身份声明、43 个不同本地路径、67 个历史绑定 occurrences、17 个不同历史三元组是不同账户；不能把 metadata 数量当证明阅读或审查票。三个历史 ref 为 2b63a3、98a59e、0f69e1 的已存固定树，不是本批的新 main。

audit_response 的冻结起草记录保留其完整重读 LR 214 LF、FMV 171 LF、native memo 60 LF 和 freeze 的范围；两份原完整独审及祖先读域不改。Root 已完整读 LR 214／审稿107 LF、FMV 171／审稿111 LF、四份原 freeze 共650 LF、sourceprep memo60／freeze212 LF和301 LF冻结整合草稿；四原账结构、全部40个本 actor reading／role／use 投影、原 header 的实际范围与边界字段已经分块读回。整个大 JSON 或继承的身份声明数量不作新增祖先证明读取。Root 的一次过大 header 显示包含身份清单而截断，已按明确字段白名单及独立40行投影补齐；同批证明正文与四份 freeze 的完整读域不受影响。

两本作者账可分别从完整审稿中的保留结构逐字节重建；四本原账、四份原 freeze、230 个本地身份声明和67个历史绑定均独立核准。15 个原样副本共796205 bytes／16106 LF。原40次来源中19个直接 blob，与当前基线旁17个有匹配 blob／66个路径／36次有绑定 occurrence 分开；另4次属于 Timár cache及post-TH历史、原null不回填。[最终转录核对](../work/check-batch38-report-transcription.md)与[manifest](../check/batch38-manifest.json)绑定本批实际提交字节，执行后的发布与原始 raw 核对另作回执。

本批数学程序、枚举、模拟、旧 checker、收到的 helper 执行和其他 unit 写入均为0。所有 Python 仅用 uv run --no-project python 作元数据。Root 只在本 unit 创建原样副本、报告/索引/地图/采用范围和六个可逆导航更新；冻结草稿与原数学主审、原来源账均不改。原始联合目标仍 OPEN。
