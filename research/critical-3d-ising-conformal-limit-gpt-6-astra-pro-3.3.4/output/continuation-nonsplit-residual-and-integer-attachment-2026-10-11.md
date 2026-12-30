# 接续：原物理 nonsplit 剩余费用与整数电流条件接入

2026-10-11 UTC。Unit 仍为 **Ising 3.3.4**。本批采用两个分别完成非作者审查的结果：NPR 的同一原物理测度归约，以及 DPL 的有限整数电流条件容量接口。每项各一份完整 PASS，必修项和稿内未决问题均为 0；这些审查没有解决稿件明确保留的原模型缺口。**原始完整命题仍 OPEN，既未证明，也未严格否定。**

## 1. 接续基线与原始目标

本轮最初只读固定全部十四个平等 unit 的 main 为 36dd5e1c01205d9a62dc71c9704ccd316e4aabaa，完整树、实际阅读范围与原始差距地图已保存在[上一接续报告](continuation-physical-attachment-low-response-tail-2026-10-11.md)及其[来源账](../input/continuation-physical-attachment-low-response-tail-2026-10-11.json)。本批不重复声称重新通读全部历史。

上一自然批次 PLR 已实际提交于 [60addf29](https://github.com/TheorySwampland/ising-model/commit/60addf294b85c0292f6900527f440fb0a9a22c63)，九个完整正文读回一致；独立[发布回执](publication-physical-attachment-low-response-tail-2026-10-11.json)随后提交于 [8e916b8b](https://github.com/TheorySwampland/ising-model/commit/8e916b8b1513238a9345c6706d15fd8a8243c99e)。本批以该回执后的 own 子树 7414fb085d94081282d72dd10e9dcc2ff7cb64fd、1028 个叶文件作为防覆盖基线，不使用旧会话可能存在的未恢复成果。

随后只读看到 main 前进至 8cf43680076945bcad620cf42f4b7826650024b9；变化是 3.3.8 的 23 个路径，本 unit 没有变化。完整树 17256 项、15698 叶、1559 个目录的 Git 对象哈希逐一核准。发布前还会刷新实际父提交，以比较交换接续；实际提交、并发变化和逐文件原文回读由后置发布回执记录，不在本报告预填。

[原题](../input/problem.md)要求同一固定 \(c>0\)、\(\Delta_\sigma\in(1/2,1)\)，使确切临界零场单位最近邻自由态中的
\[
 \Phi_a(f)=c\,a^{3-\Delta_\sigma}\sum_{x\in\mathbb Z^3}\sigma_x f(ax)
\]
沿全部实网格 \(a\downarrow0\)、不取子序列地成为 \(\mathcal S'(\mathbb R^3)\) 中的极限场，并有全部实 Schwartz 混合矩收敛、非高斯见证、含聚类的标量 OS、公理要求的分离光滑核、规范 Riesz 二点核和全部允许的 Möbius 协变，包括特殊共形变换。下面两个结果只是这套联合目标的中间输入。

## 2. NPR：只在原完成测度中移除已付的两分量事件

完整主稿：[NPR1–13](../work/physical-pre-entrance-nonsplit-residual.md)。完整独审：[NPR review](../work/review-physical-pre-entrance-nonsplit-residual.md)。来源与作者冻结分别见[来源](../input/physical-pre-entrance-nonsplit-residual-sources.json)和[冻结](../input/physical-pre-entrance-nonsplit-residual-freeze.json)。

令
\[
 w_R(z)=e^{-|z|^2/(2R^2)},\quad X_R=\sum_z w_R(z)\sigma_z,\quad
 V_R=EX_R^2,\quad \lambda_R=E(X_R\sigma_0),\quad
 c_R=EX_R^4/V_R^2=3-2\delta_R.
\]
这里 \(\lambda_R\) 始终是原根时钟尺度。三种费用是 P55/PLR 已定义的实际接入费用 \(\mathcal C\)、实际连接费用 \(\mathcal K\) 和原非线性正部费用 \(\mathcal R^\omega\)。原生成标记、独立有序目标标记、实际第二源、全部整数计数和原 NS 政策保持在同一个 \(P_R^{\rm full}\) 上。

P56 已付事件 \(\mathsf T_{2,k}\) 要求：删去本次查询边后，剩余**第一电流**中 \(u,v\) 的分量不同，且两分量都碰到 \(B_L=Q_L(x)\cup Q_L(y)\)。二者可以碰同一个目标球。这是未来完成事件，不是原前缀中已观察的事件，也不是辅助双流总支撑事件。

记 \(t=\tanh\beta_c\)、\(a_\beta=1-\operatorname{sech}\beta_c\)、
\(q_*=\lambda_R^2/V_R\le8\delta_R\)。P56 的全历史代价为
\[
 \epsilon_{\rm split}
 =a_\beta^{-1}\Lambda q_*
 \begin{cases}
 2,&L=0,\\
 48L^2+4,&L\ge1.
 \end{cases}
\]
这是被明确继承的 P56 估计。本批的新步骤是把它与 PLR 的首次低响应尾部在**同一原完成测度**内相交。

令 \(\sigma_\eta=\inf\{k<\nu:\chi_k\le\eta\}\)，搜索全部活前缀；未命中取无穷。原 pre-answer 时钟记为 \(\mathcal A_k^{\rm clk}\)。对三种费用分别保留
\[
 \boxed{\quad
 \mathcal X^{\rm ns,pre}_{J,B,\eta}
 =\mathcal X\!\left(
  1_{\{k\ge J,\;\mathcal A_k^{\rm clk}\le B\lambda_R,\;k<\sigma_\eta\}}
  1_{\mathsf T_{2,k}^{\,c}}\right).
 \quad}
\]
未来的 \(1_{\mathsf T_2^c}\) 先限制真实完成样本，之后才条件平均；条件平均值仍受旧 PLR 分数及 \(\chi_k\) 控制。

设 \(b_R(L)=\min\{1,16(2L+3)^3\delta_R\}\)，\(\ell_R\le\delta_R\) 为原普通损失预算。得到每种费用各自的误差：
\[
\begin{aligned}
0\le\mathcal C-\mathcal C^{\rm ns,pre}
 &\le J\Lambda b_R(L)+\epsilon_{\rm split}
       +2160/B^2+c_R\eta+\ell_R,\\
0\le\mathcal K-\mathcal K^{\rm ns,pre}
 &\le J\Lambda b_R(L)+\epsilon_{\rm split}
       +2160/B^2+c_R\eta+(1+t^{-2})\ell_R,\\
0\le\mathcal R^\omega-\mathcal R^{\omega,\rm ns,pre}
 &\le J\Lambda b_R(L)+\epsilon_{\rm split}
       +2160/B^2+c_R\eta+\ell_R .
\end{aligned}
\]
这些不是对三项之和的一次同常数估计。

连接费用没有多付一份普通预算：先在真实索引测度中取
\(\mathsf A=\{k<J\}\cup\mathsf T_2\)，再对整个并集应用一次 BSP18 的
\(\mathcal K(F)\le\mathcal C(F)+t^{-2}\ell_R\)。随后才切开 \(\mathsf A^c\) 的晚时钟与低响应尾部；使用旧界之前，在非负物理测度里丢去未来限制即可，不需要把未来事件变成可预测事件。

对既定参数 \(0<\theta<1\)、\(0<a<1-\theta\)，取原允许的
\(L_\delta=O(\log(1/\delta_R))\)、\(\Lambda_R=\delta_R^{-\theta}\)、
\(J_R=\lfloor\delta_R^{-a}\rfloor\)，新增与既有早期误差分别为
\[
 \epsilon_{\rm split}=O(\delta_R^{1-\theta}\log^2(1/\delta_R)),\qquad
 J_R\Lambda_Rb_R(L_\delta)
 =O(\delta_R^{1-\theta-a}\log^3(1/\delta_R)).
\]
因此，在另行指定的正缺陷坍缩序列上，若 \(B\to\infty,\eta\downarrow0\)，三种总费用与上述原物理残余之差趋零。这没有构造坍缩序列，更没有证明残余本身趋零。

NPR11–12 还把残余完整写回实际重答案权重 \(\mathcal W_\iota\)，保留四个物理源权重、\(s_2/s'\)、真实第二流及
\[
 E_{\alpha_\iota}\!\left[
 1_{\mathsf T_2^c}
 \big(\rho_{\rm alloc}c_\iota\mathfrak t_\iota-(1-r)\big)_+
 \right].
\]
正部始终在第一流平均内部；不能把其中的随机命中核换成它的均值。无源、零分母、重复标记、\(J=0,L=0,\eta=0,1\) 和停时边界均按原约定处理。产生首次低响应的前一回答仍可能位于残余中；低状态只在 \(\nu\) 出现时没有活尾部。

“Nonsplit”这里只指 \(\mathsf T_2^c\)。正 carrier 上至多一个查询端点的剩余第一流分量碰目标球，但见证还可能位于辅助总支撑中的另一第一流分量；它不是一种已经处理完的单侧几何。持续存在的 old/post-source 接入没有因此获得新的全历史预算。

## 3. DPL：保留整数计数、实际源和前缀的条件容量接口

完整主稿：[DPL1–15](../work/next-batch-integer-current-plaquette-attachment.md)。完整独审：[DPL review](../work/review-next-batch-integer-current-plaquette-attachment.md)。作者与审稿各有一份精简来源账，本稿没有虚构第三份作者 freeze。

在有限连通简单自由边界图、固定公共耦合 \(J>0\) 上，先固定一个实际合法 NS 前缀，再指定未读图内顶点不交的四边形。完整保留第二色所有整数计数和第一色 cell 外所有整数计数，记所得记录为 \(\mathscr R\)。所有已查询答案及其正偶数计数都保留。这个条件实验对原 \(P\) 与 proper \(Q\) **各自**成立；不把两法则的记录分布、实际第二源或根分量认成相同。

每个 cell 的可行 parity 轨道恰有两个互补状态，给定 \(\mathscr R\) 后各 cell 独立；选中状态的概率来自完整整数核
\[
 K_{J,0}(n)=\frac{1_{\{n\ {\rm even}\}}J^n}{n!\cosh J},\qquad
 K_{J,1}(n)=\frac{1_{\{n\ {\rm odd}\}}J^n}{n!\sinh J}.
\]
合法 heat bath 同时重抽 cell parity 与未记录的整数大小，因此保源、保已有前缀，但其后的历史与未来得分可以改变。

参考图 \(\Gamma_0\) 使用固定的全部第二色正支撑、cell 外第一色正支撑和 canonical cell 奇边。设根分量为 \(K_0\)。好记录要求每个 anchor 的两端在 \(K_0\)、两外端在其外，而且**一次删除全部 anchors 后，整个 \(K_0\) 仍连通**。以 \(B\) 记 \(K_0\) 加上所有相邻参考外部分量，实际完整支撑根分量记为 \(K\)。在这个明确保护条件下，逐配置有
\[
 K_0\subseteq K\subseteq B,\qquad
 P(z\in K\mid\mathscr R)\ge p_\dagger
 =1-\frac{\operatorname{sech}J}{1+\tanh^2J}>0
 \quad(z\in B).
\]
这允许多个 cell 接触同一个外部分量，也不要求外部分量无源；分量纳入之间没有独立性假设。正偶数计数提供了比单 parity 常数更大的 \(p_\dagger\)。

对固定对称、半正定、逐项非负且对角为 1 的核 \(G_*\)，定义通常的能量容量。任意固定观察集 \(U\) 下，
\[
 \boxed{\quad
 E[\operatorname{cap}_{G_*}(K\cap U)\mid\mathscr R]
 \ge p_\dagger\operatorname{cap}_{G_*}(B\cap U).
 \quad}
\]
若右侧参考容量为正，还得到
\[
 P\!\left(
 \operatorname{cap}_{G_*}(K\cap U)
 \ge\tfrac12p_\dagger\operatorname{cap}_{G_*}(B\cap U)
 \,\middle|\,\mathscr R\right)
 \ge\frac{p_\dagger}{2-p_\dagger}.
\]
容量证明只使用单点纳入下界和成对概率上界，故不借用独立分量包含。

稿中给出真实有限 cubic box、四个不同物理标记、正概率外记录的可行例。同时核准另一个实验的障碍：若强行固定 cell 内每个 padding 再做确定 parity toggle，则合法整数配置的精确概率比可为
\[
 \frac{J^2}{2m+1}\longrightarrow0.
\]
因此这种固定 padding 手术没有统一的 \(t^2\) 比较常数。该例不满足强保护条件，也不是上面 heat bath 的反例或临界宏观反例。

DPL 只给出有限图和指定条件记录上的结论。把 \(J=\beta_c\) 代入有限 cubic box 是合法特例，但没有因此证明无限完整外记录的条件化、增长 cell 家族的临界过限、宏观容量好记录的足够概率、原历史占用预算或自适应选择的逆像负载。尤其不能把 DPL 的条件容量下界直接乘上任意未来得分，再当作 NPR 残余的已付估计。

## 4. 来源、审查身份与新并发输入

| 对象 | 新形成贡献 | 本稿的完整非作者审查 | 实际范围 |
| --- | --- | --- | --- |
| NPR | native/root；response 早先提供交集方向 | scale，1 票 | 主稿 267 LF、来源 172 LF、freeze 155 LF 全文；四件直接正文 PLR261、其审102、P56390、其审389，合计1142 LF |
| DPL | scale；root 提供路线和范围形成 | response，1 票 | 主稿165 LF、作者来源302 LF、审稿104 LF及其来源277 LF；审者直接来源918 LF，其中两个全文、四个明确选段 |
| 本报告与提交核对 | root | 不计底层数学票 | 完整新对象读取、来源身份、公式转录、Git树及原文回读；不是原题证明 |

两项独审均发生于对应作者稿冻结之后，没有把作者互相参与的形成讨论改称独立审查。root 的本轮角色均在作者侧。历史祖先审查新增票为 0。

NPR 的 P56 来源是固定 e4236609a078861347aefa98b074bdb254950c81 的 base delivery JSON 内两个原样正文，不是猜测的 work 路径。PLR 后到的真实发布由当前来源账另记；早先孤立来源中的 null/pending 仍作为历史原件保留。P56 的两分量计数、PLR 的首次低响应应用与所有祖先机制均保留归属。

DPL 明确归功 plain-3 的单 parity 接入、保护核和容量 thinning，peer 3.3.2 的整数/parity 分解，以及本 unit 的 N/JPA/NS14/CP16 源法则和 padding。其直接有限证明被重构，未凭 unit 地位或报告标签接受未审临界推论。查重只覆盖来源账实际列出的正文与选段，不作全仓库首创声明。

对后到 3.3.8 B12，root 只读了固定 8cf43680 的完整 427-LF 报告，原文 blob 5590102de4b86806b74ef7f569b9b742456f0c7e；没有完整重审其新主证明和审稿。报告提出联合信息／原有限计数比较、严格热谱连续模及周期消元接触项，并明确保留实际信息长度、协方差漂移、固定幅度和迭代收缩缺口。它作为并发来源线索记录，不成为 NPR 或 DPL 的新前提。其他 unit 的任何文件均未修改。

## 5. 当前真正剩余的工作

本批缩小了原物理费用的承载事件，也建立了一个保留真实整数流的局部容量工具。它们之间仍缺一条**带着原权重**的桥：需要在原 NS 前缀及实际重答案完成下控制受保护 cell 几何的概率或占用，并处理 \(s_2/s'\)、未来第一流命中核、非线性正部与选择负载。条件纳入常数的正性本身不提供这条桥。

正在探查的后继路线包括固定原生成标记的连接状态是否带来新的全历史可付扇区，以及条件容量重抽如何与原未来得分兼容。没有把尚未冻结并独审的推导写成本批结论，也没有回写 NPR/DPL 的原件。

即使这些费用最终支付，原题仍须得到实际临界尺度的一致选择、固定纯幂幅度、宏观非高斯下界、全部 Schwartz 场与混合矩、聚类和完整 Möbius 协变。上述子任务不能由有限条件例、比较场反例、一个良尺度族或一个已选子序列代替。

本批新数学程序和 received-helper 执行均为 0；本地执行限于 root 自写的文本、哈希、JSON 和 Git 树元数据核对，不将其计作数学验证。作者和审者的原始失败记录与存储时点保留，旧 B45/B46 未恢复原载体没有重建或冒充找回。发布仅选择本 unit 新文件及 ENTRY 导航，完整保留所有未选中路径。
