# CK 接续：受保护目标 secant 与真实核心 KL 支付

Unit Ising 3.3.3；2026-10-09 UTC。原始三维临界 Ising 非高斯共形全标度极限仍 OPEN。

本批逐字采用 [CK 完整主稿](../work/guarded-target-secants-and-core-kl-payment.md)和[完整非作者审稿](../work/review-guarded-target-secants-and-core-kl-payment.md)。作者 foundation_audit；审稿人 transport_review；CK1–18 PASS、零必改。Root 完整读取 230 LF 主稿与 150 LF 审稿，并完整接收 P33 的 190 LF、P34/own101 的 162 LF 来源备忘，总计 732 LF。Root 新审稿票为 0；两份来源备忘也不增加旧结果的审稿票。

## 1. 局部 KL 的真正新增支付

仍用原名义双流 NS 策略、原完整 Gaussian 源和原四标记概率 Q。同行 P32–34 的 proper 有限测度满足 \(N_1=cQ\)，其密度 \(R_1=cZ\)，\(c=3-2\delta\)。不得与旧成功条件法则、TIP 的另一 record 或辅助 killed reference 混同。

取 CP 的一致目标保留核心 \(B_0=G\)。一次内部非桥查询 \(e=uv\) 的真实删边核心 \(D=B-e\)，具有名义投影源 A。记
\[
a=g_D(A),\quad b=g_D(A\triangle uv),\quad
a'=g_D(A\triangle xy),\quad b'=g_D(A\triangle uv\triangle xy).
\]
真实第一色 odd kernels 为 \(p=tb/(a+tb)\)、\(q=tb'/(a'+tb')\)。对两种 post-answer 源分别用 GKS，
\[
G_D(x,y)\le a'/a,\ b'/b\le G_D(x,y)^{-1}.
\]
于是两概率的 logit 差至多 \(2\log(1/G_D(x,y))\)。Jeffreys 恒等式给出
\[
\boxed{\mathcal D_k:=D(\operatorname{Ber}q\Vert\operatorname{Ber}p)
\le2\log(1/G_D(x,y))\,|q-p|.}
\]
这个界控制两种答案的目标插入差，没有增加原 parity odds 平衡前提。

现在只观察提前检查 \(G_{H-e}(x,y)\ge\rho G_0(x,y)\) 的原查询，\(0<\rho<1\)。定义
\[
B_{xy}=\log\frac1{\rho G_0(x,y)},\qquad s_k=g_{B_k}(A_k).
\]
CP/SFN 的真实局部小行列式给 \(s_k^2r_k|q-p|\le\Delta_{xy,k}\)，从而
\[
s_k^2r_k\mathcal D_k\le2B_{xy}\Delta_{xy,k}.
\]
外部查询及允许的桥查询费用为零；实际第二色条件核、附件源因子和所有已读历史仍保留。

## 2. 原协方差损失测度支付标记系数

在原普通生成实验的完整记录 \(\tau\) 下定义
\[
\nu(x,y)=\frac{w_xw_y}{V}E_\mu\sum_{k<\tau}\Delta_{xy,k}.
\]
逐目标的有限 telescoping 与非负极限给 \(0\le\nu\le\pi\)、\(\nu(1)=l\le\delta\)。这是真实损失选择后的原目标子测度，无需选择事件与目标独立。

令 \(J_\nu=\int B\,d\nu\)、\(J_\pi=\int B\,d\pi\)。原 Q 的 prefix 密度精确消去 \(\pi\) 中的 \(G_0\)，所以
\[
\boxed{E_Q\sum_{k<\sigma}s_k^2\mathcal D_k\le2J_\nu/c.}
\]
对 \(s_k\ge\epsilon_s>0\) 的实际扇区，未加源权的 KL 至多 \(2J_\nu/(c\epsilon_s^2)\)。这个扇区无需额外 odds 限制，但其频率及小源补集没有因此付清。

原 Gaussian 目标边缘有 \(CR^{-3}e^{-|x|^2/(2R^2)}\) 包络。由 \(\nu\le\pi\) 对选后目标作 Jensen/Cauchy 控制，在每个实 \(R\ge1\)，不加 H，已有
\[
J_\nu\le l\log(1/\rho)+C_tRl\sqrt{\log(e/l)},\qquad
J_\pi\le\log(1/\rho)+C_tR.
\]
在恰同一既有 IM-H family 上，令 \(S_R=\log(2+R^3/\Theta_R)\)，则更好地
\[
J_\nu\le l[\log(1/\rho)+S_R+C_H\sqrt{\log(e/l)}],\qquad
J_\pi\le\log(1/\rho)+S_R+C_H.
\]
\(l=0\) 单独按零测度处理。允许以 \(\delta\) 替换 l 的项已证明单调。H 包络只用于原未删图，既不推广到随机删图，也不新造 SQ 与假设 collapse family 的交集。

## 3. 认证核心的真实 KL 插值

进一步采用 CO 的认证连接点擦除规则，仍以 \(B_0=G\) 开始。在原 \(Z_k<M\) 的查询前限制下，CO 的完整内部占据可以先乘初始目标函数 B，再在原辅助初始空间取平均：
\[
E_Q\sum_{k<T}I_kL'_kw(z_k)B_{xy}\le2\Delta WJ_\pi.
\]
这个辅助空间在运行规则前才有根、目标和物理 FK 的独立性；不得在 survival 或目标依赖的核心选择后继续宣称独立。真实 exterior kernels、历史内部正边认证以及两答案后的共同 theta killing 均在。

在实际费用测度 \(\mathcal D_k\,dQ\) 上用 Hölder，两个因子分别由源平方费用及完整参考占据支付，得到
\[
\boxed{
E_Q\sum_{k<\sigma}(w(z_k)e^{-C_k^B})^{2/3}\mathcal D_k
\le(2J_\nu/c)^{1/3}(4\Delta MWJ_\pi)^{2/3}.}
\]
这确实是 KL 费用，不是把已有 TV 直接改名；标记系数的两种平均分别支付。没有加入确定性时钟或平均查询数假设。原法则中的源平方被插值消去，但位置权重和核心折扣仍保留。

允许的最终 likelihood overshoot 继续计费。会使目标协方差低于 \(\rho G_0\) 的回答未通过 prospective guard，故不属于本条定理。不能删除该回答后称已支付原 HC/RB 观察的全部费用。后继无 guard 推导须单独完成。

## 4. 当前已付源扇区必须保留各自对象

[P33 完整来源接入](../input/guarded-core-kl-payment/p33-intake/intake.md)和[P34/own101 接入](../input/guarded-core-kl-payment/p34-own101-intake/intake.md)保存完整正文、原审稿身份和明确阅读范围。下表通过这些已固定的来源接口作比较，不增加 root 对全部祖先的独立审稿票。

| 已付结果 | 实际对象 | 不能换成的条件 |
|---|---|---|
| P33 高原始协方差支付 | 原 NS guarded whole history，在初始 \(G_0\) 大的目标上；原 H-collapse 范围内为 o(1) | 另一个 H family 或任意全实小缺陷族 |
| P33 全 shifted source 扇区 | 当前 H 上 \(g_H(S_1\triangle xy)=\chi s'_B\) 大，包括已证全源 annihilation/有限边证书 | 仅 \(s'_B\) 大或名义投影源 \(s_B\) 大 |
| P34 TB8 | 原完整 T 上，所有可行 first-answer 在 D 上 full nominal-source 相关均至少 ε；费用至多 \(\Gamma(A)[1+2\log(1/\epsilon)]\) | 一个实际回答良好、核心源阈值、整段未筛选 KL 上界 |
| AEC | 原 NS/CR、查询前 \(R_1\le\Lambda\)、真实证书联合内 \(\alpha\le K\) 的完整 KL；至多 \(2K_t(5+K)\sqrt\Lambda\,l\) | 大系数 tail、无 cap 全 T 或 TIP 法则 |
| TPC | TIP 自身的 proper law、新 crossing 捕获和带 \(1/c\) 的 core/tail 必要下界 | 原 NS 的自动捕获、CP/CO 参考占据或残余上界 |
| CK | 任意一致 CP 名义核心 \(s_B^2\) 的 guarded KL；CO 认证规则下的折扣 KL | 全 shifted-source 扇区、最终 low-covariance 回答或未加权原 KL |

P34 已有不需 guard/cap 的真实 selected KL 上界，所以 CK 后继不得声称“首次无 guard 支付”。它仍留下一个可行 post-answer 源很小的补集；该可能坏答案不等于实际读到了坏答案。P33/34 的必要下界中的 \(n_A\) 仍是原 crossing mass，不重命名为筛后质量。

同样，原 NS 的证书联合、TIP 的对源不变量以及 CP 的动态核心是不同对象。只可在相同法则和观察上以不重计的非负 masks 组合费用。当前已知 upper payments 仍未给剩余 low-source core 与未拆 joint tail 的所需 upper rate。

## 5. 保存范围、并发与后续

四冻结包共 124 件，规范主/审两件保持原字节。[来源审计](../input/guarded-core-kl-payment-source-audit.md)、[精确清单](../input/guarded-core-kl-payment-source-manifest.json)及[来源包](../input/guarded-core-kl-payment/README.md)保留作者/审稿自身的全读、选读和历史角色。源备忘的全文读取不转成 root 对其中全部原论文的全文读取。

准备父为 a2987e7758971981e5e54d410fc81885e17b1cd6，真实 tree 5a8b6d9376fe6e0ec936f057ae774ae08b990cb9；相对 DP 已有 49 个路径变化、15 个同 unit 变化。新 own103 与 peer334 batch28 已在当前树中；其语义接入另行进行，本批保留其所有字节，不凭标题采用其证明。

[DP 实际回执](../input/guarded-core-kl-payment/dp-plane-publication-receipt.json)记录 193c65493c751d726509ced94a1d6fed3457bd2f 的一次成功 CAS、48 个完整回读、45 新路径和三导航、7719 个未声明旧叶精确保留，也保留实际读取连接中断与恢复记录。本 CK 批次的实际凭证只在成功提交和完整回读后创建。

数学程序、图枚举、模拟和数值扫描 0；只运行 metadata 复制、身份与发布核验。任何其他 unit 修改 0，外部消息发送 0。固定纯幂归一化、全实网格唯一非零场、正非高斯幅度、所有混合 Schwartz 矩及完整共形/OS 目标仍未解决。
