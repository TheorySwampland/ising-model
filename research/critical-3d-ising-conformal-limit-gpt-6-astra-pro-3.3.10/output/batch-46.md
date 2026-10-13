# 第四十六批：局部星热导数、真实 RI 插入与已支付的局部响应

**Unit：Ising 3.3.10。日期：2026-10-13 UTC。** 数学采用已经完成：冻结主稿全部 TP0–TP15、公式 TP1–TP25 和所有未编号内容，连同三份形成原文，获得一张新的完整独立 **scoped PASS**，数学 R1 为 0；root 与主要作者已各自完整接收审票和 handoff 并接受。采用主稿仅冻结第 5、446 行更新状态及个人阅读范围，其余 444 行不变。本报告属于纯文档整合，0 数学形成、0 新独审票。最终三文档已由 root 完成实际组成接收并接受：报告和 scope 全部正文、source 全部外围与九份已读原串、handoff 全728行均已核等；完整细节见来源账外围接收记录。B46 远端发布将在实际预检后进行，此处不预填结果。[主稿][TP] [完整独审][Review] [来源账][Source] [采用范围][Scope]

## 1. 本批确实增加了什么

本批得到三类严格进展。第一，真实单点删除损失与该点有限星耦合的热导数之间有显式、严格正的双边比较；上界系数由最初的六改善为四，且正下界适用于所有有限正星参数。第二，在真实普通随机交错轨迹（RI）的原始测度下，给定一个点以外的全部占据状态，只要某个邻点已经占据，该点的条件占据概率至少为 \(1/36\)。第三，原临界 Ising、原完整 Gaussian 源及 \(u=\alpha/R\) 下，已经证明一个显式正的绝对响应下界，其量级为 \(R^2\)。[TP1–TP20][TP]

最后一项的表述必须精确：**已证明的这个局部保证下界除以原方差 \(V_R\) 后趋于零；这不证明实际响应除以 \(V_R\) 后趋于零。** 证明还没有提供原方差规模的正响应。新增的有限联合历史准则把该缺口写成可核验的充分条件，但尚未证明它对每个充分大的实数尺度都以同一个正裕度成立。原始“三维临界 Ising 模型的非高斯共形标度极限”目标继续 **OPEN**。[TP20–TP25][TP]

| 已证明事项 | 适用范围 | 尚未得到的结论 |
|---|---|---|
| 星热导数与删点响应双边比较 | 固定有限星，随后合法通过无限诱导图局部扰动极限 | 无穷多个 bulk 耦合同时求导 |
| occupied 邻点条件下 \(1/36\) 插入 | 点外 occupation 的条件信息，几乎处处 | 每个条件配置下的统一正插入率 |
| 锚定有限图样 \(6^{-2\lvert P\rvert}\) 下界 | 固定有限连通图样和已占据外部锚点 | 增长图样的无成本保护事件 |
| 原模型绝对 \(R^2\) 局部响应保证 | 原 Gaussian、原 \(\beta_c\)、全部实数 \(R\ge1\) | 正的 \(V_R\) 比例下界 |
| 精确有限联合历史证书 TP25 | 原参数下有限 Ising 和有限集容量，加完整误差账单 | 已经验证的统一 \(N(R),\varepsilon>0\) 家族 |

## 2. 始终保留的模型、源与规范

记 \(E=\mathbb Z^3\)，使用原零场最近邻 ferromagnetic Ising 在自身临界点 \(\beta=\beta_c\) 的 canonical free 相关函数 \(G_E\)。对全部实数 \(R\ge1\)，保持
\[
 w_R(x)=e^{-|x|_2^2/(2R^2)},\qquad
 V_R=G_E(w_R,w_R),\qquad u_R=\alpha/R.
\]
源没有换成紧支撑近似，归一化没有换成另一个温度或图的方差。普通 RI 采用每条有向最近邻边跳率为一的规范：\(g=(-\Delta)^{-1}\)、\(\gamma=g(0)\)，有限集避免律为
\[
 \mathbb P(\mathcal O^u\cap K=\varnothing)
 =e^{-u\operatorname{cap}_g(K)},\qquad
 p_u=\mathbb P(v\in\mathcal O^u)=1-e^{-u/\gamma}.
\]
相应跳链每步概率仍为 \(1/6\)；\(g=G_{\rm discrete}/6\)、容量及轨迹强度相对离散规范乘六。这个全局强度换算不再乘进固定两跳回路的概率。[TP0、TP8][TP]

对一个 cut \(S\)，本批最终关心的静态响应是
\[
 d_E(S;w)
 =G_E(z,z)-G_{E\setminus S}(z,z),\qquad
 z=w1_{E\setminus S}.
\]
它与完整源的 full variance loss、以及采用查询前适应源的逐步图删除预算有关，却不是同一个量；下文明确支付它们之间的端点费用。

## 3. 有限星展开与系数一的协方差界

固定有限基图 \(K\)、新顶点 \(v\) 及不同邻点集 \(N\)，度数 \(d=|N|\le6\)。只将星边 \(v-a\) 的耦合同时设为 \(s\ge0\)，其余耦合固定非负，所得图记 \(H_s\)。取 \(z\ge0,z_v=0\)、\(U=\sum_xz_x\sigma_x\)，定义
\[
 \delta(s)=\langle U^2\rangle_{H_s}-\langle U^2\rangle_K,
 \quad t=\tanh s,\quad
 q_j(t)=\frac{(1+t)^j+(1-t)^j}{2}.
\]
积分 \(\sigma_v\) 后得到精确分式
\[
 \delta(s)=\frac{F(t)}{D(t)},\qquad
 F(t)=\sum_{\substack{A\subseteq N\\|A|\ge2\ \mathrm{even}}}
 t^{|A|}\operatorname{Cov}_K(U^2,\sigma_A),\qquad
 D(t)=\sum_{\substack{A\subseteq N\\|A|\ \mathrm{even}}}
 t^{|A|}\langle\sigma_A\rangle_K.
\]
所有系数非负，且 \(1\le D\le q_d\)。有限复制证明给出
\[
 0\le\operatorname{Cov}_K(U^2,\sigma_A)
 \le\sum_{\{a,b\}\subseteq A}
       \operatorname{Cov}_K(U^2,\sigma_a\sigma_b).
\]
这里是无序邻点对之和，系数恰为一。证明先用奇源集的分量偶性和 switching 得到 odd-star bound；再条件于两独立 replicas 的逐点乘积，两个符号区域内的自旋独立、内部耦合为 \(2J\)。在有贡献的事件上，\(x,y\) 分属两侧，偶集在每侧有奇数个标签。两侧各用一次 odd-star bound，展开后每个跨侧无序 pair 恰出现一次。两个协方差表达式的公共系数二相同，因此没有额外的二。重复标签及 \(x=y\) 的零项包括在内；\(2J\) 只用于有限图条件代数。[TP1–TP3][TP]

记
\[
 A_2=\sum_{\{a,b\}\subseteq N}
       \operatorname{Cov}_K(U^2,\sigma_a\sigma_b).
\]
固定 pair 的偶超集计数于是给
\[
 t^2A_2\le F(t)\le t^2q_{d-2}(t)A_2\quad(d\ge2).
\]
因此 \(A_2=0\) 时整个分子恒为零。\(d\le1\) 的 cosh 因子与自旋无关，直接有 \(\delta\equiv0\)，无需定义负下标的 \(q\)。

## 4. 上常数四，以及全正参数 current 提升下界

当 \(A_2>0,s>0\) 时，撇号 \(\delta'\) 指对 \(s\) 求导，\(F',D'\) 指对 \(t\) 求导。精确关系为
\[
 \frac{t}{1-t^2}\frac{\delta'}{\delta}
 =\frac{tF'}F-\frac{tD'}D.
\]
分子次数只能为二、四、六。写 \(F=at^2+bt^4+ct^6\)，协方差界给 \(a=A_2\)、\(b\le\binom{d-2}{2}a\)，在度数六时 \(c\le a\)。对允许的系数矩形直接优化比值：该比值随 \(c\) 增加，对 \(b\) 的导数符号为 \(a-ct^4\ge0\)。因此
\[
 \frac{tF'}F\le2+\frac{tq'_{d-2}}{q_{d-2}}\le4.
\]
最后一步在度数六归结为 \(t^4\le1\)。这使用了正确的比值优化，而不是从多项式大小关系直接推导对数导数关系。[TP4–TP5][TP]

分母也有独立证明。令 \(M=\sum_{a\in N}\sigma_a\)，则
\[
 \frac{D(t)}{q_d(t)}
 =\mathbb E_K\frac{\cosh(sM)}{\cosh(ds)}.
\]
因 \(|M|\le d\)，每个被积比值随 \(s\) 非增，固定正混合也非增，故 \(tD'/D\le tq_d'/q_d\)。由此得到的某个较弱下界可能不正；本批采用的全参数正下界另由 current 子事件证明，不需要数值 \(\beta_c\) 或二维临界比较。

对不同邻点 \(a,b\)，从 \(K\) 上源为 \([xb],[ya]\)、且 \(a\) 与 \(b\) 不连接的两份 currents 出发，只在星边 \(vb\) 上给第一份加奇数、第二份加偶数，其他星边全部为零。新源变为 \([xv],[ya]\)，并保持 \(v\) 与 \(a\) 不连接。允许星权重和为 \(\sinh s\cosh s\)；固定 \(a\) 时，不同 \(b\) 的像由唯一正星边区分，互不相交。

两通道只在有序源求和后合并。物理配分函数新增顶点的自旋计数二与积分得到的二相消，current 空源和满足
\[
 \frac{Z_0(H_s)}{Z_0(K)}=\cosh(s)^dD(t).
\]
于是
\[
 \delta'(s)\ge
 \frac{2t(1-t^2)^{d-1}}{D(t)^2}A_2
 \ge\frac{1-t^2}{t}
     \frac{2(1-t^2)^{d-2}}{q_d(t)q_{d-2}(t)}\delta(s).
\]
不可实现源集以零的未归一化 current 和处理。\(d=2\) 的直接分式求导使第一个下界取等号，核对系数及正常化；单源、\(A_2=0\) 和低度数给零。\(s=0\) 有 \(\delta'(0)=0,\delta''(0)=2A_2\)，含 \(1/t\) 的式子按连续极限理解。[TP6–TP8][TP]

固定原 \(t=\tanh\beta_c\) 后，一致常数为
\[
 L_\beta=\frac{2(1-t^2)^5}{tq_6(t)q_4(t)}>0,
 \qquad U_\beta=\frac{4(1-t^2)}t,
 \qquad L_\beta\delta(\beta_c)\le\tau\le U_\beta\delta(\beta_c),
 \quad\tau=\delta'(\beta_c).
\]
这里不声称常数最优。原始形成记录中关于上常数二的辅助浮点探索仅作为历史原文保存，不承担任何正式证明。

## 5. 无限图局部扰动、适应源与端点账单

无限诱导图上，星仍只有有限条边。以自由有限域穷竭，有限邻点 spin moments 和 \(\ell^1\) 源的绝对收敛加权和使 \(F,D\) 的系数收敛。等价的有限局部 tilt 为
\[
 \langle f\rangle_{H_s}
 =\frac{\langle f\cosh(sM)\rangle_K}
        {\langle\cosh(sM)\rangle_K}
\]
对不涉及 \(v\) 的有界 \(f\) 成立，\(U^2\) 由源截断处理。有限多项式比值可在有限 \(s\) 紧区间上连同导数通过极限。这里没有对全部 bulk 边微分，也没有把无限 current 的全局不连接事件当成已由局部收敛构造的概率。[TP6 节][TP]

固定每点仅有有限前驱的确定枚举。查询 \(v_i\) 前已删集为 \(A_i\)，实际图 \(H_i=E\setminus A_i\)，使用
\[
 z_i=w1_{H_i\setminus\{v_i\}}.
\]
这个源只依赖过去历史。占据点被删除时，完整一步方差损失等于
\[
 \delta_i+2w_{v_i}\sum_{y\in H_i\setminus\{v_i\}}
                 w_yG_{H_i}(v_i,y)+w_{v_i}^2.
\]
令 \(B=\sum_i1_{v_i\in S}\delta_i\)、\(\Theta=\sum_i1_{v_i\in S}\tau_i\)，则
\[
 L_\beta B\le\Theta\le U_\beta B\le U_\beta V_w.
\]
[ORM14–15][ORM] 的固定源一致诱导域逼近识别无限望远镜的终域，所有求和项非负，不交换无穷删除和与导数。

适应源端点费用和原图最终源的端点费用是两笔不同的账，各自期望至多 \(2p_uV_w\)。前者先用实际两点函数的原图上界，再用精确 singleton marginal；不假设占据与历史独立。结合完整损失、\(B\) 和静态 \(d_E\) 的正确关系得到
\[
 \frac{\mathbb E\Theta}{U_\beta}-2p_uV_w
 \le\mathbb E d_E(\mathcal O^u;w)
 \le\frac{\mathbb E\Theta}{L_\beta}+2p_uV_w.
\]
这是热预算与静态响应的定量比较，尚非该热预算的宏观正下界。[TP10–TP11][TP]

## 6. 真实 RI 条件插入：为何恰有 \(1/36\)

使用 Sznitman 的明确构造接口：命中锚点 \(a\) 的轨迹取首次入 \(a\) 为时刻零的 canonical 代表；其未来为从 \(a\) 出发的普通简单随机游走，独立于条件不再回 \(a\) 的过去。固定 level 后 hit-\(a\) 原子数有限；条件于数量和有序连续 labels，路径 marks 独立，补集 Poisson 过程独立。这是命名的构造输入，并未重证整篇存在性与相容性定理。[TP8][TP] [Sznitman][RI]

固定 \(a\sim v\)，在 \(a\) occupied 时选 label 最小的 hit-\(a\) 原子，在其未来开头插入 \(a,v,a\)，然后接原未来。保持全部过去、labels 和其他原子。固定删去前两步给唯一逆，即使原未来本来已经过 \(v\) 或以同样回路开头也不影响。canonical 首入截面、原子选择和数量全部保持。

对任意未来可测集合 \(C\)，指定两跳的 Markov 权重给像测度 \(P_a(TC)=P_a(C)/36\)。先对 cylinders，再用单调类；随后对过去、其余路径、labels、count 和独立外部 Poisson 配置积分。外部原子可能无限，不妨碍这个有限 hit-\(a\) 截面的 Fubini 论证。**像集合的原测度乘 \(1/36\)；推前测度在像上的密度则乘 36。** 没有额外 Poisson 原子费用、阶乘、capacity 比或 label Jacobian。

对任意只由 \(v\) 外 occupation 决定的事件 \(E_0\)，映射保持完整点外占据，并把整个来源事件 \(E_0\cap\{a\text{ occupied}\}\) 送入目标事件。因此
\[
 P(E_0,a\in\mathcal O^u,v\in\mathcal O^u)
 \ge\frac1{36}P(E_0,a\in\mathcal O^u).
\]
由条件期望刻画并对六个邻点取有限并，得到
\[
 P(v\in\mathcal O^u\mid\mathcal F_{\{v\}^c})
 \ge\frac1{36}1_{\{\exists a\sim v:a\in\mathcal O^u\}}\quad\text{a.s.}
\]
六邻点全 vacant 时，双向最近邻轨迹不可能命中 \(v\)，条件概率反而为零。结论只针对 occupation 信息，不保持 local times、边遍历次数或轨迹时序，也不对任意人为指定的零概率条件配置作断言。[TP12–TP13][TP]

## 7. 锚定图样与查询前可测的热权重

若有限非空 \(P\) 与外部锚点 \(a\notin P\) 的诱导图连通，固定 spanning tree 的深度优先闭遍历有 \(2|P|\) 步。相同前缀证明给
\[
 P(P\subseteq\mathcal O^u\mid\mathcal F_{P^c})
 \ge6^{-2|P|}1_{\{a\in\mathcal O^u\}}\quad\text{a.s.}
\]
原 \(P\) 可以部分或全部已 occupied。成本随规模指数衰减，且必须保留 occupied anchor；不能把它视为宏观图样的统一正常数。[TP14][TP]

令 \(\mathcal F_i\) 是查询 \(v_i\) 前的 occupation 历史，\(B_i\) 表示某个前驱邻点已 occupied。因 \(\mathcal F_i\subseteq\mathcal F_{\{v_i\}^c}\)，tower property 和非负可测热权重给
\[
 \mathbb E[1_{v_i\in\mathcal O^u}\tau_i]
 \ge\frac1{36}\mathbb E[1_{B_i}\tau_i].
\]
可以按 Tonelli 求和。此处已经支付条件概率因子；仍须证明右边的真实后继图热权重总量足够大。若把源换成依赖未来 occupation 的最终源，就不能直接宣称它可预测；同样，无法由背景删除单调性把热权重换成未删原图上的更大数值。[TP21][TP]

## 8. 真正已支付的局部原响应

这一部分直接使用固定最终源，且不需要条件插入定理。取 \(a=v+e_1,b=v-e_1\)。若 \(v\in S\) 而 \(a,b\notin S\)，逐删到 \(v\) 时两邻点仍在，删后图中 \(a\) 的度数至多五。条件场界给
\[
 0\le G_K(a,b)\le\tanh(5\beta).
\]
\(U^2\) 中有序的 \((a,b),(b,a)\) 两项，加其余协方差的非负性，产生
\[
 \operatorname{Cov}_K(U^2,\sigma_a\sigma_b)
 \ge2w_aw_b\operatorname{sech}^2(5\beta).
\]
保留星分子二点项、用 \(D\le q_6\)，再以同一个最终源望远镜得到
\[
 d_E(S;w)\ge C_\beta\sum_{v\in S}
       1_{v\pm e_1\notin S}w_{v+e_1}w_{v-e_1},\qquad
 C_\beta=\frac{2t^2\operatorname{sech}^2(5\beta)}{q_6(t)}>0.
\]
可数 cut 通过 ORM 一致域极限和非负求和处理。[TP15–TP16][TP]

令 \(h=g(e_1),k=g(2e_1)\)，有限集 Green 矩阵给出
\[
 c_2=\operatorname{cap}_g\{-e_1,e_1\}=\frac2{\gamma+k},
 \qquad
 \Delta=\operatorname{cap}_g\{-e_1,0,e_1\}-c_2
 =\frac{(1-2h/(\gamma+k))^2}{\gamma-2h^2/(\gamma+k)}>0.
\]
分母是正的 killed Green 值，分子是从零永远避开两点的逃逸概率平方。沿避开两点的有限路径到远处，再用三维暂态性和有限集 hitting 概率远处趋零，证明逃逸概率严格正；没有代入数值 Green 常数。[TP17][TP]

避免律与完整 Gaussian 的逐点恒等式分别为
\[
 P(v\in\mathcal O^u,v\pm e_1\notin\mathcal O^u)
 =e^{-uc_2}(1-e^{-u\Delta}),\qquad
 w_R(v+e_1)w_R(v-e_1)=e^{-1/R^2}w_R(v)^2.
\]
故
\[
 \boxed{\mathbb E d_E(\mathcal O^u;w_R)
 \ge C_\beta e^{-1/R^2}\|w_R\|_2^2
             e^{-uc_2}(1-e^{-u\Delta}).}
\]
在 \(u=\alpha/R\)、\(R\ge1\) 上进一步有
\[
 \boxed{\mathbb E d_E(\mathcal O^{\alpha/R};w_R)
 \ge C_\beta\alpha\Delta e^{-1-\alpha(c_2+\Delta)}
                 \frac{\|w_R\|_2^2}{R}.}
\]
一维 Gaussian 上下矩形和给误差至多 \(1/R\)，三维取立方，因而 \(\|w_R\|_2^2/R^3\to\pi^{3/2}\) 适用于全部实数尺度。显式保证因此为正的 \(R^2\) 量级。[TP18–TP20][TP]

写 \(v_R=V_R/\|w_R\|_2^2\ge1\)，这个保证归一化后只是正固定常数乘 \(1/(Rv_R)\to0\)。为说明此边界，甚至不必采用临界磁化率发散；本批没有把 B45 的该接口偷偷加入前提。实际响应可能高于这个下界，证明没有决定其归一化极限。

## 9. 有限联合历史准则及完整转移误差

在有限盒 \(\Lambda=J_N\) 排序顶点，查询 \(v_i\) 的前驱集为 \(P_i\)。设 \(A\subseteq P_i\) 是占据前驱，\(B=P_i\setminus A\) 是 vacant 前驱。RI 的真实联合历史概率和附带查询点 occupied 的概率为
\[
 \rho_i(A;u)=\sum_{T\subseteq A}(-1)^{|T|}
                     e^{-u\operatorname{cap}_g(B\cup T)},
\]
\[
 \pi_i(A;u)=\sum_{T\subseteq A}(-1)^{|T|}
 \left[e^{-u\operatorname{cap}_g(B\cup T)}
      -e^{-u\operatorname{cap}_g(B\cup T\cup\{v_i\})}\right].
\]
这是完整 inclusion–exclusion，\(\operatorname{cap}_g(\varnothing)=0\)。完整概率非负，不允许丢弃单个交错项来声称下界。对每个历史，\(\tau_{\Lambda,A,v_i}\) 使用原 \(\beta_c\)、实际图 \(\Lambda\setminus A\) 和源 \(w1_{\Lambda\setminus(A\cup\{v_i\})}\)。定义
\[
 T_\Lambda=\sum_i\sum_{A\subseteq P_i}\pi_i(A;u)\tau_{\Lambda,A,v_i},
 \quad
 F_\Lambda=\sum_i\sum_{\substack{A\subseteq P_i\\A\cap N(v_i)\ne\varnothing}}
            \rho_i(A;u)\tau_{\Lambda,A,v_i}.
\]
零概率历史无需条件化；空源或低度数项给零。条件插入给 \(T_\Lambda\ge F_\Lambda/36\)。[TP22][TP]

ORM 的误差记为
\[
 E_N(w)=2\|w\|_1\sum_{x\notin J_N}w_x
       +4\|w\|_1\sum_{x\in J_N}w_xm_N(x)\longrightarrow0,
\]
其中 \(m_N\) 是原临界盒 plus magnetization。此界对诱导域一致，但只对每个固定源给趋零，不提供随 \(R\) 的速率。初始及终域方差截断误差均属于 \([0,E_N]\)，两种 full losses 的差是这两项之差，所以只需支付一个 \(E_N\)，再加原源端点费用：
\[
 \mathbb E d_E(\mathcal O^u;w)
 \ge\frac{T_\Lambda}{U_\beta}-E_N(w)-2p_uV_w
 \ge\frac{F_\Lambda}{36U_\beta}-E_N(w)-2p_uV_w.
\]
因此，有限条件
\[
 \boxed{\frac{T_\Lambda}{U_\beta}
 \ge(\varepsilon+2p_u)V_\Lambda(w1_\Lambda)
    +(1+\varepsilon+2p_u)E_N(w)}
\]
足以推出 \(\mathbb E d_E/V_w\ge\varepsilon\)；左边也可替为 \(F_\Lambda/(36U_\beta)\)。证明使用 \(V_w\le V_\Lambda+E_N\)，所以括号中的各误差系数不可漏掉。[TP23–TP25][TP] [ORM14–15][ORM]

这是一份以原 \(\beta_c\) 和有限 Green 值为参数的严格有限准则。论文没有给这些参数的数值认证区间，没有执行正式数值验证，也没有证明存在覆盖全部充分大实数 \(R\) 的 \(N(R)\) 使某个固定 \(\varepsilon>0\) 达标。对固定 \(R\) 的截断误差趋零，不能替代这笔宏观预算。

## 10. 来源、完整独审与采用范围

形成者是主要作者 `/root/critical_profile_quantitative`、子作者 `/root/critical_profile_quantitative/pair_covariance_certificate` 和 root。子作者提供完整有限 thermal/current 证明与 RI 前缀核查；root 对整个来源事件的固定前缀简化、锚定 DFS 推广及接口边界有共同形成贡献。文档整合者 `/root/batch44_author_recovery` 在 B46 只做文档接收和整合，不形成数学、不投独审票。[Source][Source]

唯一完整 reviewer `/root/batch45_review_recovery` 的 B46 primary 准备在正式邀请前进行，但没有阅读未完候选或向作者建议 B46 证明；冻结后完成全部候选重构，再阅读 root 判断。整票覆盖全部 446 LF、16 个 TP 章节、25 个编号式、未编号内容及三份 raw；它是一张新的 B46 票，没有借用此前 B45 的票，也不以“非贡献者”冒称盲审。[Review][Review]

Root 于 02:23:42 UTC 完整读完审票、02:24:18 完整读完 handoff；主要作者分别于 02:28:39、02:29:06 完成全文接收。root 的接受回执 59 LF 和作者接受回执 72 LF 均已保存，root 于 02:32:21 完整接收作者回执。采用状态映射的第 5、446 行正文与全部来源原串分开记录，既不追改历史 pending，也不虚构其他人的接受。[Scope][Scope]

Primary 范围严格按人归属：作者直接阅读 Sznitman Annals 版的指定构造及 Poisson 接口范围；root 与 reviewer 各自阅读 arXiv v3 的指定范围；子作者没有亲自浏览该论文。ORM 的已发表固定源一致域接口保留其 ADS 定性临界零磁化输入，没有扩张成新读完的原始证明或定量速率。文档整合者实际读完来源序列化和三份 raw，不因此继承任何人的底层 primary 或 ORM 全文阅读。[Source][Source]

最终来源账保存九份必要原串各一次：初始 source、作者 freeze、root 候选接收、完整 review handoff、root 审票接收、作者接受、主稿状态映射、NAV 映射、[B45 发布回执][Pub45]。初始 source 内已有的三份形成 raw 不再复制；不嵌入整票或递归复制 B45 source。B45 提交 `8e22da81d91f6695bdd3f42f0d6ca2a3779c8701` 与 510 blobs 只是已接收的发布基线，未代称文档整合者重做远端审计。

B47 的新边界 BFS、谱及鞅探索排除在本批报告和独审范围之外。当前已支付的是局部绝对响应和以上严格接口；原方差规模的热/历史正预算、native 容量或 Binder/non-Wick 正裕度、唯一临界幂律和幅度、完整实网格场及混合矩收敛、OS/clustering 与 Möbius/SCT 协变性继续留在未完成清单。**宏观正预算 UNPAID；原始问题 OPEN。**

[TP]: ../work/star-thermal-ri-positive-budget.md
[Review]: ../msg/batch46-star-thermal-ri-positive-budget-review.md
[Source]: ../input/batch46-source.json
[Scope]: ../msg/review-batch46-scope.md
[ORM]: ../work/obstacle-response-measure.md
[RI]: https://annals.math.princeton.edu/wp-content/uploads/annals-v171-n3-p13-p.pdf
[Pub45]: publication-batch-45.json
