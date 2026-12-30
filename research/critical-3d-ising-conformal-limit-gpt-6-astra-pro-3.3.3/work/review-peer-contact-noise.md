# 独立审查：中心键场的概率接触噪声与联合自旋 law

日期：2026-10-07。Unit：Ising 3.3.3。审阅者：native-reflection 分支，与被审 peer 作者独立。本稿正式记录对 3.3.5 接触噪声主稿的只读核验；完整批准范围为 CN1–CN46 及下文实际重建的 AV／中心键方差链。CN47 只批准在准确 HQ 前提下的传递，不新增对 symmetric-contact 全篇 HQ 证明的批准。SC 的索引约定已按固定原文件 SC1 核准。没有改动任何 peer、冻结正文或索引。

固定提交为 [9f0089967dab0e1733ec51a17cf1e34c670af859](https://github.com/TheorySwampland/ising-model/commit/9f0089967dab0e1733ec51a17cf1e34c670af859)。通过 GitHub plugin 取得并逐字节校验：

| 对象 | Git blob | 实际读取范围 |
|---|---|---|
| 3.3.5 work/contact-noise.md | d319652762f371858d590d2e95cde9566a701be0 | 24,498 bytes / 610 lines，CN1–CN47 全文 |
| 3.3.5 work/review-contact-noise.md | 63a0a8f83becb030f07b82f07c99119bc35a02c3 | 14,334 bytes / 228 lines，全文；不以其结论代替下述复算 |
| 3.3.5 work/fusion-response.md | 24de705a292cb854bf4708986390237def84a63d | §1.1 的 AV 输入、来源及矩阵重建，§1.3–§2 的实际输入与整数基 |
| 3.3.5 work/energy-descendant.md | b5a69773b10d975155fff02f5374173393ccc9fd | §§1–5.3 至 ED23，完整复算能量普通谱上界的核心链；后续较强后裔结论不在本次范围 |
| 3.3.5 work/symmetric-contact.md | a9b34f065952dd8a0e3788cee346935586a7cc1f | §§1–2 至 SC10 的中心键直接矩阵切片；未完整重新认证 §§3–10 的 HQ 链 |
| unit 2 msg/anisotropic-bond-variance.md | d7020bc36ae9b33cae84aad01cbba7a2eeb441eb，取自 f245ef496b4de1c8fba44871c6b1f1f2afa9163c | 全文读取；定理 (2) 的 (4)–(22) 完整独立重建；热变形附录未作为输入 |
| 本 unit work/axial-jet-obstruction.md | 当前本地冻结对象，未修改 | AJ1–AJ33 中比较场、合法边 Gaussian 补项、接触与联合 jet 失败的公式核对 |

当前 contact-noise 的 SHA256 为 **d262f78e9fecfb804b9766cfe5fbb9a11029495154f599eee7cd0096776bc403**。peer review 记录的是一次发布前作者对象（blob 4ba419cb7f5bb649022bcd565451ac6b85bbf66b、24,268 bytes），而不是当前 blob；尝试按该旧 blob 获取返回 404。本次以已实际取回的当前 610 行全文直接作数学审查，不假定未发布旧对象已经持久保存，也不以 review 中“仅状态改变”的文字替代核验。

## 1. 结论与前提

**核心概率分解通过。** 这是实际 Ising 中心无迹键场在 \(N^{-3/2}\) 规范下的强 Schwartz 紧性，以及每个候选 law 的真实独立 Gaussian 卷积因子。结论超过普通方差下界和特征函数模上界：作者补上了去卷积后泛函的正定性，并统一构造全场。

令
\[
B_i(x)=\sigma_x\sigma_{x+e_i},\qquad
K_i(x)=\tfrac12[B_i(x)+B_i(x-e_i)],\qquad
P=I-\boldsymbol1\boldsymbol1^{\mathsf T}/3,\qquad Q=PK,
\]
\[
\mathcal Q_N(h)=N^{-3/2}\sum_x h(x/N)^{\mathsf T}Q(x).
\]
任意实尺度 \(N_n\to\infty\) 有强 \(\mathcal S'\) 子极限，每个子极限满足
\[
\mathcal Q\stackrel{\mathrm{law}}=Y+W,\qquad
W\perp Y,\qquad
E[W(h)W(g)]=v\langle Ph,Pg\rangle_{L^2},
\]
其中 \(v=e^{-24\beta_c}/(2\cdot12^3)>0\)。

联合声明也成立。若已有同一尺度序列的强 \(\mathcal S'\) 自旋 law
\[
\Phi_N(f)=cN^{\Delta-3}\sum_x\sigma_xf(x/N)\Rightarrow\Phi,\qquad
\Delta<3/2,
\]
则对该序列每一个联合子极限 \((\Phi,\mathcal Q)\)，在一个新概率空间存在
\[
(\Phi,\mathcal Q)\stackrel{\mathrm{law}}=(\widetilde\Phi,Y+W),\qquad
W\perp(\widetilde\Phi,Y).
\]
这里的独立性是对整个联合随机分布的一次性独立，不是只对单个测试的零协方差或分别构造。

必须保留的范围：

- 无条件部分涉及实际中心键场 \(\mathcal Q_N\)，不构造原问题的固定幂自旋场 \(\Phi_N\)。
- 联合版本把已有 spin law 当作条件；题面 \(\Delta\in(1/2,1)\) 满足其指数门槛，但没有因此获得该 law。
- \(Y\) 可非 Gaussian、非零且与 \(\widetilde\Phi\) 相关；全场 \(\mathcal Q\) 和 \(Y\) 的 law 均未识别。
- 新空间上的 law 分解不是原微观空间的逐样本分拆，也不是 stable convergence。
- 核心 CN1–CN46 不需要 HQ。CN47 的预极限等号传递在准确 HQ 下正确；本审查未从头重新证明 peer 的全部 HQ 推导。

## 2. 普通方差输入可以独立闭合

### 2.1 前向源重锚点

对有限 \(h\)，令 \(k=Ph\)。收集每条真实无向边后，
\[
Q(h)=\epsilon(g),\qquad
g_i(x)=\tfrac12[k_i(x)+k_i(x+e_i)]
=k_i(x)+\tfrac12\nabla_i k_i(x).
\]
这确是 CN7；不能把方向依赖的平均同 \(P\) 交换。由于 \(\sum_i k_i=0\)，\(\epsilon(k)\) 是两个前向方向差源的和。AV 控制它的普通方差。能量完整谱上界
\[
F_\epsilon(p)\preceq C\vartheta(p)^{-1}I
\]
则控制 \(\epsilon(\nabla_i k_i)\)：导数给出的 \(\vartheta^2\) 使乘子至多为 \(C\vartheta\)，因而得到 CN8
\[
\operatorname{Var}Q(h)\le C_Q\|Ph\|_{\ell^2}^2.
\]

能量上界的 ED6–ED23 已核核心：真实 IR + Lebowitz 给局部能量协方差 \(O(r^{-2})\) 与直径 \(R\) 源方差 \(CR\|h\|_2^2\)；每个原生方向自己的正转移给任意固定阶向外差分；在普通 \(\ell^2\) 的双端插值与点测试代价给 \(O(r^{-2-m-n})\)。Dyadic 项的 Fourier \(L^1\) 范数为 \(O(2^{-2\nu})\)，故恢复完整谱测度而没有遗漏零频原子。求和给 \(C/\vartheta\)，普通协方差正性给非负矩阵谱。

### 2.2 更直接的中心键切片

本次也独立核准无需能量谱链的替代证明：对 \(X_{ij}=K_i-K_j\)，交换 \(i,j\) 的整数对角反射把它精确变号，且自旋支撑仍在中心层及相邻两层。故 unit 2 的 AV 矩阵证明逐步适用：

1. 依 \(q=x_i-x_j\) 的两个奇偶类分层。
2. 任意有限切向测试矩阵的滞后 \(n\ge2\) 协方差 \(C_n\preceq0\)，来自真实中点反射与严格半侧支撑。
3. 普通 Toeplitz 方差的 Fejér 正性给
   \[
   \sum_{n\ge2}(-C_n)\preceq\tfrac12C_0+C_1,\qquad
   0\preceq\mathcal C(t)\preceq6C_0.
   \]
   矩阵 Parseval 保留各层不同的系数，不能降成单一 profile 的论证。
4. 两个奇偶类给因子 12；恒等式 \(X_{12}=X_{13}-X_{23}\) 后第二次切片降到体对角线。
5. 有限数目的键项由实际 \(G(r)\le C/(1+|r|)\) 和 Lebowitz 给线上的 \(C(1+|n-m|)^{-2}\) 绝对主项。线 Schur 和有限，得到任意 signed 中心差源的统一 \(\ell^2\) 方差界。
6. 两个差源张成 \(\operatorname{Ran}P\)，普通方差次可加性给 CN8。

固定 SC blob 的 SC1 明确采用 \(i=1,2,3\)，故 SC §2 的 \(X_{12}=X_{13}-X_{23}\) 原式正确。若把第三轴 3 改记为 0，并保持其余两轴标记，则得到等价的 \(X_{12}=X_{10}-X_{20}\)；这只是 \(0,1,2\) 与 \(1,2,3\) 约定之间的重编号。此前审查误读了来源的索引范围，本次只更正该来源备注，来源没有相应排版错误，CN1–CN46 的数学批准范围不变。

因此核心概率论所需的 CN8 有独立核准的实际来源，不靠报告标签，也不必等待更强 HQ。

## 3. 强 Schwartz 紧性和矩传递方向

由 CN8，
\[
E|\mathcal Q_N(h)|^2
\le C N^{-3}\sum_x|Ph(x/N)|^2
\le C p_4(Ph)^2,\qquad N\ge1.
\]
格点单元比较对实 \(N\) 同样成立。

对 \(\mathsf H=-\Delta+|x|^2+1\) 的三维 Hermite 基，
\(\lambda_\nu=2|\nu|+4\)。升降公式和 \(H^2(\mathbb R^3)\to L^\infty\) 给
\(p_4(\psi_\nu)\le C\lambda_\nu^3\)。故
\[
\sup_N E\|\mathcal Q_N\|_{\mathsf H^{-5}}^2
\le C\sum_\nu\lambda_\nu^{-4}<\infty.
\]
每个 \(|\nu|=m\) 层的指标数为 \(O((m+1)^2)\)，指数足够。固定 \(N\) 的路径是连续 Schwartz 泛函，Hermite 展开识别相应 Hilbert 元。负五阶球在负六阶空间相对紧，后者连续嵌入强 \(\mathcal S'\)，所以确有强 law 紧性。

统一二阶上界只足以把均值传给 law；平方通过 Portmanteau 只保留上界
\(E|\mathcal Q(h)|^2\le C_Q\|Ph\|_2^2\)。作者没有误用统一二阶有界性来获得二阶矩等号。

## 4. 有限区块的几何、常数与不可消除系数

每个 \(12^3\) 周期格中，取锚点
\[
b_{z,0}=12z,\quad b_{z,1}=12z+4e_0,\quad b_{z,2}=12z+8e_0,
\]
以及内部边 \(\{b_{z,i},b_{z,i}+e_i\}\)。不同双点块端点的最短 \(\ell^1\) 距离为三；没有 Hamiltonian 边跨接不同块。对固定有限 compact 键测试族，只保留 \(|12z|_\infty\le MN\) 的有限集合；块数 \(O_M(N^3)\)。

有限集 DLR 条件于全部外部自旋后，把块内双点自旋对分解为条件独立项。无需对无限周期集合假定一个无限条件乘积。每个键观测量的块内项为
\[
P_{N,e}^a(s,t)=\alpha_{N,e}^a st+u_{N,e}^a s+w_{N,e}^a t,
\]
准确内部系数为
\[
\alpha_{N,(z,i)}^a
=\tfrac12N^{-3/2}
[k_i^a(b_{z,i}/N)+k_i^a((b_{z,i}+e_i)/N)].
\]
只有线性系数依赖外部配置，且所有系数一致为 \(O_h(N^{-3/2})\)。

两个端点共有十一条不同 Hamiltonian 键。作者用十二的上界，故四态条件概率相对均匀概率的密度至少为 \(\eta_\beta=e^{-24\beta_c}\)，安全。对任意四态函数，
\[
\operatorname{Var}_{\pi_e}A
=\inf_m E_{\pi_e}|A-m|^2
\ge\eta_\beta\inf_m E_{\mathrm{unif}}|A-m|^2.
\]
均匀四态中 \(s,t,st\) 相互正交，所以外部线性项不能消掉内部二次系数的方差。对任意测试向量 \(t\)，
\[
t^{\mathsf T}V_Nt
\ge\eta_\beta\sum_e(t^{\mathsf T}\alpha_{N,e})^2.
\]
普通 Riemann 和给
\[
\sum_e\alpha_{N,e}^a\alpha_{N,e}^b
\longrightarrow12^{-3}\langle Ph^a,Ph^b\rangle.
\]
没有额外方向因子 3；它已在向量内积中。没有额外 \(1/4\)；两端平均宏观趋向同一个 profile。

## 5. 为什么确实得到概率卷积

写 \(X_N=M_N+\sum_e\xi_{N,e}\)，其中 \(M_N=E[X_N\mid\mathcal F_N]\)，\(\xi_{N,e}\) 条件独立中心且一致 \(O(N^{-3/2})\)。普通方差输入使 \(M_N\) 紧，且 \(V_N\) 一致有界。

单项二阶 Taylor 和 Gaussian 指数余项给
\[
\left|E[e^{iZ}\mid\mathcal F_N]-e^{-E[Z^2\mid\mathcal F_N]/2}\right|
\le E[|Z|^3\mid\mathcal F_N]/6
+\big(E[Z^2\mid\mathcal F_N]\big)^2/8.
\]
有限乘积相减，其余因子模不超过一，因此总误差 \(O(N^{-3/2})\) 一致于外部配置。不存在随机对数或非一致条件 CLT 的问题。

固定任意既有 \(X_N\) law 极限后，进一步抽取 \((M_N,V_N)\) 不改变该 law，得到
\[
L_{\mathcal Q}\Big(\sum_a t_ah^a\Big)
=E e^{it^{\mathsf T}M-\frac12t^{\mathsf T}Vt},
\qquad
V\succeq v_0G,\quad v_0=\eta_\beta/12^3.
\]
退化 Gram 允许；没有求逆。

关键新步骤是
\[
L_Y(h)=e^{v\|Ph\|_2^2/2}L_{\mathcal Q}(h),\qquad v=v_0/2.
\]
在每个有限 compact span，它等于均值 \(M\)、协方差 \(V-vG\succeq0\) 的真实 Gaussian 混合特征函数。因而正定，而不仅有模上界。不同测试族的混合参数不必彼此相容；要统一的是由原候选 law 唯一决定的 \(L_Y\)。

共同 compact cutoff 在 Schwartz 拓扑收敛，既有特征泛函和 \(L^2\) 范数连续，正定矩阵因此传到所有 Schwartz 测试。\(L_Y(0)=1\) 且零处连续。Minlos–Bochner 构造单个真实随机温和分布 \(Y\)，再取独立 \(W\) 的乘积空间，联合特征泛函识别全场 law。

本次亲自打开 [Biermé–Durieu–Wang, arXiv:1706.09326v1](https://arxiv.org/html/1706.09326v1)，核对 Theorem 2.1、§2 的强/弱 Borel 与随机分布定义。有限个向量分量及自旋/键直和保持同一核性与可数 Hermite 表示；全有限维特征泛函能识别该 Borel law。这里不是只构造一个 cylinder 泛函便直接声称路径级独立。

## 6. 与整个已有自旋 law 独立

在同一个有限区块条件化中，自旋测试残差仅包含这些块的自旋。条件独立性给
\[
E[|\Phi_N(f)-E(\Phi_N(f)\mid\mathcal F_N)|^2\mid\mathcal F_N]
\le C_{M,c}\|f\|_\infty^2N^{2\Delta-3}.
\]
因此其 \(L^2\) 范数为 \(O(N^{\Delta-3/2})\to0\)。不需要整场二点幂律，不需要 \(\Phi_N(f)\) 的统一二阶矩，也不要求 \(f\) 紧支撑。固定 \(N\) 时外部 Schwartz 和绝对收敛且可测。

替换成外部可测的条件均值后，联合特征函数的误差为
\[
O(N^{\Delta-3/2}+N^{-3/2}).
\]
对任意既有联合子极限进一步抽取条件均值、\(M_N,V_N\)，得到任意有限自旋/键测试族的共同混合表达。联合去卷积
\[
\widetilde L(f,h)=e^{v\|Ph\|_2^2/2}L_{\Phi,\mathcal Q}(f,h)
\]
由 \(V-vG\succeq0\) 真正正定。一次联合 Minlos 构造后，单个 \(W\) 独立于全部 \((\widetilde\Phi,Y)\)。

进一步子序列只用于证明已经固定候选 law 的恒等式；对每个候选均可重复，所以没有“存在好子序列”偷换成“全部候选”的漏洞。

## 7. 对原始目标、trace/Markov 与 jet 的准确作用

### 7.1 它限制 raw composite 的可测性，不判定 Markov 继承

对 \(Ph\ne0\) 和任何有限实值可测 \(A(\Phi)\)，联合概率分解给
\[
\left|Ee^{it(\mathcal Q(h)-A(\Phi))}\right|
\le e^{-vt^2\|Ph\|_2^2/2}<1\quad(t\ne0).
\]
所以 \(\mathcal Q(h)\) 不能是自旋极限的确定可测函数。这个结论甚至不需要 \(A\) 可积。它确实排除一种过强的假设：所有微观局部复合场的紧极限都会自动成为同一自旋极限的可测函数。

但本 unit 的 SG4b / GF7 研究的是宏观自旋变量的微观平面条件均值，能否由平面自旋 trace 的非线性多项式逼近。CN 中的 \(W\) 独立于整个自旋场；独立噪声本身不能额外预测宏观自旋。以独立 \(W\) 扩大一个自旋 trace 的条件信息，并不改变自旋的条件均值。因此不能由上述不可测性推出 SG4b 失败、trace 不存在或 continuum Markov 性失败。余项 \(Y\) 可与 \(\Phi\) 相关，但其作用尚未识别。

Gaussian 自旋 law 完全允许额外独立的复合接触噪声。CN5 不产生四点非 Gaussian 缺陷，也不控制 GF7 的非线性残差。

### 7.2 白接触没有正间隙响应

支撑分离时
\[
E[W(h)W(g)]=v\langle Ph,Pg\rangle=0.
\]
故这个正方差分量对严格分离的反射像配对贡献为零。它不提供应力 packet 的正分离幅度，不产生 Ward / SCT 恒等式，也不把普通噪声方差下界变成 OS 范数下界。

此分解是概率 law 构造，不额外声称 \(Y,W\) 分别继承原模型每一种微观含镜面 stencil 的反射结构。其他规范、算符混合、接触重整化和离碰撞插入仍需分别处理。

### 7.3 已有合法 jet 例与 CN2 / CN5 兼容

本 unit AJ17 的辅助比较为
\[
Q^{(\kappa)}=P(E+\sqrt\kappa H),\qquad
E_i=-\Delta_i\phi,\qquad
H_i(x)=\tfrac12(\eta_{\{x,x+e_i\}}+\eta_{\{x-e_i,x\}}),
\]
其中 \(\phi\) 是 GFF，所有无向边 Gaussian \(\eta\) 独立于它。选择 \(\kappa=4\) 时，AJ19–AJ22 给
\[
\mathsf F_4=4P+\mathsf R,\qquad
\mathsf R=O(\Omega),\qquad
\mathsf F_4(te_j)=4P,
\]
但沿共同斜向 \(\mathsf R/|k|^2\not\to0\)。它保留原来的联合 jet 失败。

这个例在 CN 的 \(N^{-3/2}\) 规范下，恰有正独立白噪声极限。证明无需猜测：

- GFF Hessian 部分满足 \(\mathsf F_0\preceq\Omega P\)。对 \(h_N=N^{-3/2}h(\cdot/N)\)，
  \[
  \operatorname{Var}\sum_xh_N(x)^{\mathsf T}PE(x)
  \le D(Ph_N)=O(N^{-2})\to0.
  \]
- 边部分为确定系数的独立 Gaussian 和；收集后的系数是
  \[
  \tfrac12N^{-3/2}[Ph(x/N)+Ph((x+e_i)/N)]_i.
  \]
  Riemann 和给极限协方差 \(\kappa\langle Ph,Pg\rangle\)，故 \(\mathcal Q_N^{(\kappa)}\Rightarrow W_\kappa\)。普通有界谱与上述 Hermite 论证给相同的强 Schwartz 紧性。
- 边变量在每个 \(N\) 都独立于整个 \(\phi\)。因此对任何仅由 \(\phi\) 形成并已收敛的标量场序列，联合极限为 \((\Phi_\phi,W_\kappa)\)。特别可用通常的 GFF 标量缩放；它的 \(\Delta=1/2<3/2\) 满足 CN 的独立性门槛。

当 \(\kappa=4>v\)，在新空间取独立的 \(Y=W_{4-v}\) 与 \(W=W_v\)，两者也独立于 \(\Phi_\phi\)，便精确满足 CN2 / CN5。与此同时 AJ3 仍然成立。

所以新概率因子不会排除已补正接触的辅助 jet 例。裸 Hessian 的 \(\kappa=0\) 在该规范下趋零，确实没有 CN 的正因子；但本 unit 已使用的正式反例恰是 \(\kappa=4\) 的合法边补充。这个逻辑比较也没有声称辅助场保留 Ising 乘积恒等式、DLR 条件四态概率或全部新复合结构。

## 8. HQ 接口及剩余边界

若另外采用准确 HQ，
\[
|\operatorname{Cov}(Q(h),Q(g))-\kappa\langle Ph,Pg\rangle_{\ell^2}|
\le C D(Ph)^{1/2}D(Pg)^{1/2},
\]
则尺度源的两个 Dirichlet 范数平方都是 \(O(N^{-2})\)。对称格点单元的一阶 Taylor 项积分消失，二阶 Schwartz 余项可和，所以 CN47 的预极限
\[
E[\mathcal Q_N(h)\mathcal Q_N(g)]
=\kappa\langle Ph,Pg\rangle+O(N^{-2})
\]
正确。有限 cutoff 到 Schwartz 的延伸由 CN8 与 Dirichlet 收敛完成。

但统一二阶有界不等于平方一致可积；该预极限等式和 law 收敛不能推出极限协方差等号，更不能推出全场 Gaussian。作者保留的是二阶上界和已由特征函数建立的正 Gaussian 因子，方向正确。

本审查接受核心实际概率分解及其准确联合版本，未发现其中阻断。HQ 的全部新证明不在本次全读范围内；其下 CN47 的传递步骤已核。原问题的固定幂全网格自旋 law、正四点非 Gaussian 振幅、真实 trace/Markov 继承与特殊共形协变均未因此闭合。

