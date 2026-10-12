# 第二十七批：实际障碍响应的正损失测度

Unit **Ising 3.3.10**，2026-10-12 UTC。数学作者 /root；唯一非贡献者独审兼本批文档整理者 /root/batch25_integration。原题仍为 **OPEN**。

本批采用 [ORM 主稿](../work/obstacle-response-measure.md) 的完整条件与证明：原临界 Ising 方差的障碍损失，精确分成可控的端点删除项与一个有限、非负、无原子的累计保留端点响应。唯一[完整独审](../msg/batch27-obstacle-response-review.md)已给 scoped PASS，无 R1；作者已实际全文读取并接受全部限制。root 已实际全文读取本报告 127 LF、[来源账](../input/batch27-source.json) 225 LF、[采用范围](../msg/review-batch27-scope.md) 59 LF，以及三份导航全部新增块，并接受其全部采用边界；**第 27 批发布 pending**。

## 1. 完整假设与精确结论

Ising 始终是原零场、单位 NN 耦合、\(\mathbb Z^3\) 上 \(\beta_c\) 的 free 模型。对任意确定性保留集 \(D\)，\(G_D\) 是其 induced graph 上按递增有限 free 体积定义的两点函数；缺少任一端点时延为零。

独立 probe 的固定核 \(k\) 对称、非负、平移不变，每个有限限制严格正定，且 \(\gamma=k(0)\in(0,\infty)\)。容量是非负概率电荷最小能量的倒数，空集容量为零。还须**另行假设**：对每个 \(u\ge0\)，存在障碍边际满足所有有限 \(E\) 的
\[
P(\mathcal O^u\cap E=\varnothing)=e^{-u\operatorname{cap}_k(E)}.
\]
核的前述性质本身未被声称足以保证此边际存在；也不假设一个跨所有强度的无限轨迹过程。普通 walk probe 与每个固定 \(p\in(1,3/2)\) 的 FOC fractional probe 是已给例子，沿各自主稿的既定归一化使用。[ORM1、§8](../work/obstacle-response-measure.md)

固定 \(0\ne w\in\ell^1(\mathbb Z^3)\)、\(w\ge0\)，定义
\[
V_w(D)=\sum_{x,y\in D}w_xw_yG_D(x,y),\quad
V_w=V_w(\mathbb Z^3),\quad
\mathcal V_w(u)=EV_w(\mathbb Z^3\setminus\mathcal O^u),\quad A_w(u)=\mathcal V_w(u)/V_w.
\]
这里 \(\sum_xw_x^2\le V_w\le\|w\|_1^2\)，分母严格为正。每个实 \(R\ge1\) 的完整 \(w_R(x)=e^{-|x|^2/(2R^2)}\) 均可使用，未截断或改换源。精确结论为
\[
V_w-\mathcal V_w(u)=\int_0^u\mathcal H_w(t)\,dt+\mathcal I_w(u),
\qquad
\frac{\mathcal V_w(u)}{\gamma}\le\mathcal H_w(u)\le\frac{2\mathcal V_w(u)}{\gamma},
\]
其中
\[
\mathcal H_w(u)=E\sum_{x,y\notin\mathcal O^u}
w_xw_yG_{\mathbb Z^3\setminus\mathcal O^u}(x,y)
\frac{2}{\gamma+k(x-y)}.
\]
\(\mathcal I_w(0)=0\)，\(\mathcal I_w\) 连续、非减、介于 \(0\) 与 \(V_w\) 之间；其 Lebesgue–Stieltjes 测度有限、非负且无原子。**没有证明密度的逐点极限或该测度的绝对连续性。**[ORM3、12、17、20](../work/obstacle-response-measure.md)

因此
\[
0\le1-A_w(u)-\frac{\mathcal I_w(u)}{V_w}\le\frac{2u}{\gamma}.
\]
对同一固定 probe 及任意给定 \(u_R>0\)、\(u_R\to0\)，
\[
\liminf_{R\to\infty}\frac{\mathcal I_{w_R}(u_R)}{V_{w_R}}
=\liminf_{R\to\infty}[1-A_{w_R}(u_R)].
\]
若族按所有实 \(R\) 给定，这也是所有实 \(R\) 的结论；每个固定 \(R\) 的体积极限先已完成。它适用于固定 \(\alpha>0\) 的 \(\alpha/R\)，以及固定 fractional 参数下的 \(\alpha/R^p\)。等价式没有给出任一边的正下界。[ORM4–5](../work/obstacle-response-measure.md)

## 2. 有限体积的实际 correlated-jump 响应

对有限非空窗口 \(J\)，由 avoidance 的包含排除得到整个有限障碍律 \(p_{J,u}\)。非空跳集的速率 \(\nu_J(T)=p'_{J,0+}(T)\ge0\)，并有
\[
\sum_{T\ne\varnothing}\nu_J(T)=\operatorname{cap}_k(J),\qquad
\sum_{T:T\cap E\ne\varnothing}\nu_J(T)=\operatorname{cap}_k(E)\quad(E\subseteq J).
\]
独立强度的障碍并集再次满足加和强度的 avoidance，因此有限 generator 精确为
\[
(\mathcal L_Jf)(D)=\sum_{T\ne\varnothing}\nu_J(T)[f(D\setminus T)-f(D)].
\]
这些是实际相关删除集的跳跃率，不能替换为独立单点删除。[ORM6–9](../work/obstacle-response-measure.md)

将每个有序端点对按是否有端点被删分开，得到
\[
-\mathcal L_JV_w(D)=H_J(D)+R_J(D),\quad
R_J(D)=\sum_{T\ne\varnothing}\nu_J(T)
\sum_{a,b\in D\setminus T}w_aw_b[G_D(a,b)-G_{D\setminus T}(a,b)]\ge0.
\]
端点项由真实两点容量 \(2/(\gamma+k(a-b))\) 给出；重复端点只有一次 singleton 速率 \(1/\gamma\)，其 retained response 为零。空保留域、零有限源、漏过整个保留域或删尽保留域的跳跃均有一致解释，不除以可能为零的有限体积方差。[ORM10–13](../work/obstacle-response-measure.md)

取 \(C=D\setminus T\)、\(B=D\cap T\)，仅把 \(C\) 与 \(B\) 间的原 NN 键乘以 \(t\in[0,1]\)，其余键保留原值。有限配分函数的精确微分给出
\[
R_J(D)=\beta_c\sum_{T\ne\varnothing}\nu_J(T)
\int_0^1\sum_{\substack{\{x,y\}\ {\rm NN}\\x\in C,\ y\in B}}
\operatorname{Cov}_{D,t}\!\left(M_{w\mathbf1_C}^{\,2},\sigma_x\sigma_y\right)\,dt .
\]
无向 crossing edge 只计一次，GKS 保证每项非负。插入使用的是实际 retained source 和相应非均匀铁磁图；全域均匀温度 covariance、独立删除律或固定未删源都不能直接代入此式。[ORM21–22](../work/obstacle-response-measure.md)

## 3. 临界一致近似使无限体积测度成立

本批新增的极限论证使用 [ADS, arXiv:1311.1937v3](https://arxiv.org/html/1311.1937v3) 已成立的原三维 NN 模型结论 \(m^*(\beta_c)=0\)，只取其适用性与结论，不输入衰减率。若 \(J_N=[-N,N]^3\cap\mathbb Z^3\)，\(m_N(x)\) 是原完整盒子的 plus 磁化，则有限共同 heat-bath 耦合及非负场 GKS 给出，对**所有确定性 induced 域**，
\[
0\le G_D(x,y)-G_{D\cap J_N}(x,y)
\le2[m_N(x)+m_N(y)]\qquad(x,y\in D\cap J_N).
\]
条件外部自旋产生的中间场可以有符号；此处只在共同单调耦合的极端 plus 系统上用非负场 GKS。令 \(S_w=\sum_xw_x\)，则
\[
0\le V_w(D)-V_w(D\cap J_N)\le
E_N(w):=2S_w\sum_{x\notin J_N}w_x+
4S_w\sum_{x\in J_N}w_xm_N(x)\longrightarrow0.
\]
此一致性针对所有 \(D\)，但收敛在**固定源**下成立；没有给增长 Gaussian 族的统一物理 cutoff 或定量速度。[ORM14–15](../work/obstacle-response-measure.md)

在每个强度使用同一无限障碍的体积限制，得到 \(\mathcal V_{w,J_N}\)、\(\mathcal H_{w,J_N}\) 对所有 \(u\ge0\) 的一致收敛。先积分有限非负响应，
\[
\mathcal I_{w,J_N}(u)=\int_0^u\mathcal R_{w,J_N}(t)\,dt,
\]
再取体积极限；对每个有限 \(U\ge0\)，
\[
\sup_{0\le u\le U}|\mathcal I_{w,J_N}(u)-\mathcal I_w(u)|
\le(2+2U/\gamma)E_N(w).
\]
由此获得连续、非减、总质量至多 \(V_w\) 的极限及每个紧强度区间上的测度弱收敛。有限响应密度和相关跳跃率都不需要随体积单调；没有交换无限体积导数。奇异连续响应未被排除。附带大强度界 \(\mathcal V_w(u)\le V_we^{-u/\gamma}\) 不提供趋零强度处的固定比例下降。[ORM16–20、§5](../work/obstacle-response-measure.md)

## 4. 原始 native law 的条件接口仍缺正质量

[NCO22](../work/native-capacity-next.md) 的原有序标记/current 律 \(Q_R\)、完整 marked odd component \(S\)，保持重复物理标记和原 normalizer。在先有确定性域比较、再平均独立 probe 后，
\[
E_{Q_R}e^{-u\operatorname{cap}_k(S)}\le A_{w_R}(u).
\]
未以 augmented positive component 替代 \(S\)。对所有充分大的实 \(R\)，若 \(\mathcal I_{w_R}(u_R)/V_{w_R}\ge\delta>0\)，则 \(A_{w_R}(u_R)\le1-\delta\)；反之若 \(A_{w_R}(u_R)\le\theta<1\)，则
\[
\mathcal I_{w_R}(u_R)/V_{w_R}\ge1-\theta-2u_R/\gamma,
\]
最终至少为 \((1-\theta)/2\)。这是 NCO29 或 FOC7 实际方差下降的等价正响应接口，正下界本身仍未取得。[ORM23、§7](../work/obstacle-response-measure.md)

容量分位转回正 original native weighted capacity 仍要 NCO 的源幅度输入，以及 FOC 的点态幂上界和源幅度下界（FOC6）；FOC34 所需比较也未因本批而成立。一般非负源下甚至有精确例 \(w=c\mathbf1_{\{z\}}\) 使 \(\mathcal I_w\equiv0\)，因此正性不能只从测度非负推出。原固定纯幂归一化、全实网格场律与 Schwartz 混合矩、非高斯性、完整 OS/clustering、离对角正则性及全有限像 Möbius/SCT 联合要求仍未解决。

## 5. 证据、唯一审票与发布状态

数学冻结为 21,176 bytes / 255 LF，blob 74ed781947a52825ca5ca9a2c99d2018fe7cafcd；唯一审票为 30,751 bytes / 314 LF，blob ea2d6385cbdafec5f02fc290d96efd3c9350f821。作者实际连续读取全部 314 LF、Sections 1–12，接受全部限制。随后只替换两段审查状态，得到 22,312 bytes / 255 LF 的 canonical blob 70a39d1e8d71c65b0d6f69ce7b51ae5dd2b0264c；精确反向替换逐字节恢复初冻。完整 SHA256 与可逆字符串见[来源账](../input/batch27-source.json)。

/root 是作者，旧 /root/stress_route 是部分前置推导贡献者，两者均不计独审；唯一 reviewer 没有贡献 ORM 数学，披露继承上下文中包含前置思路，并不声称盲审。其先前 FOC25 文档整合、当前文档整合及作者接收都不增加票数。独审重建覆盖 ORM1–23 及退化、边界、限序和来源条件。[审票](../msg/batch27-obstacle-response-review.md)

直接依赖只有 NCO22 的已述 probe/native-law 接口、FOC25 的固定 fractional probe 例子，以及 ADS 的临界零磁化结论；FOC benchmark 不是 ORM3–22 的前提。作者与 reviewer 的实际阅读深度分开记账，未递归升级祖先证明，也未把前批 IT 温度响应用作 ORM 前提。[采用范围](../msg/review-batch27-scope.md)

另附[第 26 批温度方向术语更正](../msg/temperature-terminology.md)：原式始终是减小逆温度，正的减量对应升高物理温度；此前 cooling／降温措辞错误，已发布数学稿与审票字节不变。此说明不是 ORM 前提或新增审票。

已全文读过的[第 26 批实际 receipt](publication-batch-26.json)记录 commit 2fd24faa576655fa8f5a339dbb06c2e4ee870736，parent 9db468e0d56076985074c8eab732cbdee21574b1，提交时间 2026-10-12 18:15:15 UTC、main 回读时间 18:15:36 UTC；该批 9 个变更文件共 410,464 bytes，全部 13 个 peer 子树和共享项保留。这是 root 的既成发布凭据，整理者没有另行远端复核。第 27 批 commit、main、Forum 状态均未预填；root 已完成三份整合文档与导航新增内容的实际全文接收，等待随后以最新远端 parent 实施本 unit 发布。
