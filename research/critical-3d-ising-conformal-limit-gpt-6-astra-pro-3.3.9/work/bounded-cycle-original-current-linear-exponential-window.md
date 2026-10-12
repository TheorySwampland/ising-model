# 原 current 的线性质量指数：具有有界环数的有限图

Ising **3.3.9**；2026-10-12 UTC。作者：**/root/source_split_review**。候选身份：**BCX-author-v1**。

**有限结论。** 在原 ferromagnetic、zero-field、sourced-plus-vacuum 根分量法则 Q_k 下，若根所在正耦合连通块的独立环数有固定上界 r_0，则完整原占据质量 M_C=Σ_{i∈C}q_i 在每个 0≤lambda<1 上有与顶点数、耦合强度、源、率和根无关的线性指数矩上界；常数显式依赖 r_0。任意长的循环、任意悬挂树和有限个彼此相交的循环均允许。没有以树法则替代原 current。

这个结论延伸 FLE 的裸根部分。它不把 GL 的森林实际输出比较延伸到循环，不支付原 Pi0 或一般实际共同输出的正时间费用，也不解决环数不受限的统一指数问题。原三维临界非高斯共形完整标度极限仍 **OPEN**。

本稿为一次完整新候选。冻结前没有指定其未来审者，也没有把以下形成公式或证明交给潜在审者。作者自读、来源读取及旧 FLE 审票不构成本稿的新非作者票；当前为 **0 票，待完整非作者审查**。

## 1. 原有限合同与主定理

设 Λ 是有限 loopless 无向图，J_e≥0 且有限。零耦合边删除后保留全部物理顶点；对正耦合块用
\[
\theta_e=\tanh J_e\in(0,1),\qquad
G_{ij}=E_0[\sigma_i\sigma_j],\qquad
F=Gw,\qquad w_i,q_i\ge0,\qquad q_iF_i\le w_i.
\tag{BCX1}
\]
共同原合同还保留完整矩阵
\[
A=\sqrt{\mathsf Q}\,G\sqrt{\mathsf Q},\qquad
\mathsf Q=\operatorname{diag}(q),\qquad
\rho=\|A\|_{\mathrm{op}}\le1.
\tag{BCX2}
\]
本稿裸根估计实际只需要 BCX1。没有把 BCX2 改为 source-active cap，也没有假设 Σ_iq_i≤1；源为零的其他块及其原率仍保留。

固定物理根 k，要求 F_k>0，允许 q_k=0。令 H_k 是根所在的正耦合连通块，定义其独立环数
\[
r_k=|E(H_k)|-|V(H_k)|+1.
\tag{BCX3}
\]
单点块的 r_k=0。原图可有任意多个其他块，其环数不计入 r_k。全局翻转对称和块独立性给不同块间 G_{ij}=0，所以原根的源端点只能位于 H_k；原整数 currents 在其他块精确归一化求和，不可能进入根分量。

对 x∈H_k，取相互独立的整数 currents n_1,n_2，其原归一化权分别为
\[
\partial n_1=\{k\}\triangle\{x\},\quad \partial n_2=\varnothing,\qquad
w_J(n)=\prod_e J_e^{n_e}/n_e!.
\tag{BCX4}
\]
Q_{xk} 是 n_1+n_2 完整支撑中含物理根 k 的连通分量 C 的法则，保留所有正偶边及物理重复端点。原混合根律为
\[
Q_k=\sum_{x\in H_k}\frac{w_xG_{kx}}{F_k}\,Q_{xk},\qquad
M_C=\sum_{i\in C}q_i.
\tag{BCX5}
\]
x=k 时取两份 vacuum currents，仍保留根单点。所有后文 pin 和矩展开均保留有序、可重复的物理标签。

对整数 r,n≥0，记
\[
B_r(n)=\binom{2n+3r+2}{r},\qquad C_r(n)=4^rB_r(n),
\qquad K_0=1,\quad K_r=[4(3r+2)]^r\ (r\ge1).
\tag{BCX6}
\]

**主定理。** 对每个 n≥1，在 BCX1–5 的原法则下，
\[
E_{Q_k}M_C^n
\le C_{r_k}(n)n!\,\frac{[(G\mathsf Q)^nF]_k}{F_k}
\le C_{r_k}(n)n!
\le K_{r_k}n!\binom{n+r_k}{r_k}.
\tag{BCX7}
\]
因此对每个 0≤lambda<1，
\[
\boxed{\quad
E_{Q_k}e^{\lambda M_C}
\le 1+K_{r_k}\big[(1-\lambda)^{-r_k-1}-1\big].
\quad}
\tag{BCX8}
\]
若只知 r_k≤r_0，可在右边统一换为 r_0。这个上界不依赖图的顶点数或任一 θ_e 的远离零、一程度。r_0=0 时恰回到 FLE 的裸根 n! 与 (1-lambda)^{-1}；r_0≥1 时是一个新的显式环数费用，而不是同样的森林结论。

## 2. 完整整数 current 的奇偶分解

以下先在 H=H_k 上证明，写 r=r_k。对顶点集 D，令 Ω_D 是所有 η∈{0,1}^{E(H)} 满足 ∂η=D 的边奇偶图，并定义
\[
z_D=\sum_{\eta\in\Omega_D}\theta^\eta,\qquad
\theta^\eta=\prod_e\theta_e^{\eta_e}.
\tag{BCX9}
\]
逐边对整数 current 求和，偶计数和为 cosh J_e，奇计数和为 sinh J_e，故源为 D 的 current 分区为 (Π_e cosh J_e)z_D。另一方面，将每条自旋边因子写成 cosh J_e(1+θ_eσ_uσ_v)，对每个自旋求和，只保留正确奇偶边界，得到
\[
G_{uv}=z_{\{u\}\triangle\{v\}}/z_\varnothing,\qquad
z_\varnothing\ge1.
\tag{BCX10}
\]
空偶图给最后的不等式。这里仅用了有限边和与有限自旋和，没有高阶 cumulant 符号假设。

连通图的偶边空间恰有 2^r 个元素。为直接核查，任取一棵 spanning tree；任意指定 r 条非树边的奇偶值后，由叶向根的顶点奇偶条件唯一确定所有树边的值，最后根条件由总边界偶数自动满足。每个两点源仿射空间也是 2^r 个元素：与任一连接两源的树路径作 symmetric difference 给与偶边空间的双射。重复源时就是偶空间本身。因此
\[
|\Omega_\varnothing|
=|\Omega_{\{k\}\triangle\{x\}}|=2^r.
\tag{BCX11}
\]

对任意简单 u–v 路径 γ，用 η↦η△γ 的同一双射有
\[
\theta^{\eta\triangle\gamma}
=\theta^\eta\theta^\gamma
 \prod_{e\in\eta\cap\gamma}\theta_e^{-2}
\ge\theta^\eta\theta^\gamma,\qquad
G_{uv}\ge\prod_{e\in\gamma}\theta_e.
\tag{BCX12}
\]
u=v 的空路径用 G_{uu}=1。零耦合已分块删除，所以这一步不会除以零。BCX12 是以后 loop erasure 所需的全部相关下界；没有采用额外 GKS、CJN 或场单调性命题。

给定 n_1,n_2 的边奇偶图 η_1,η_2，所有边计数条件独立。写 j_e=(η_1)_e+(η_2)_e∈{0,1,2}。j_e>0 的边必在并集中；j_e=0 的边是两份独立偶 current，其并集出现的准确概率为
\[
p_e=1-\cosh(J_e)^{-2}=\theta_e^2.
\tag{BCX13}
\]
这些剩余边独立。故这里只是原整数 current 的准确条件分解，不是以 Bernoulli、FK 或新树分量替代 Q_{xk}。

令 P_{\eta_1,\eta_2} 表示该准确条件支撑法则。将其完整混合概率乘上原 G_{kx}，源 current 的 z_{\{k\}\triangle\{x\}} 分母恰被消掉，得到
\[
G_{kx}Q_{xk}\{i_1,\ldots,i_n\in C\}
=z_\varnothing^{-2}
 \sum_{\substack{\eta_1\in\Omega_{\{k\}\triangle\{x\}}\\
                 \eta_2\in\Omega_\varnothing}}
 \theta^{\eta_1+\eta_2}
 P_{\eta_1,\eta_2}\{i_1,\ldots,i_n\in C\}.
\tag{BCX14}
\]
此式包括所有非零绕环奇偶通道和所有非零偶计数。若 x≠k，η_1 中的 k,x 属于同一个连通分量：任一连通分量中奇度点数为偶数，而整个 η_1 只有这两个奇度点。

## 3. 有限环数控制连接见证的数量

固定一对奇偶图。将所有 j_e>0 边的连通分量收缩，每个未接触这些边的物理顶点仍作为单点收缩类；随后丢掉 j_e=0 的随机自环，其存在与否不影响连接且准确求和为一。所得图记为 K，是一个连通 multigraph，其随机边仍逐条独立、具有各自原 p_e，且
\[
\operatorname{rank}_{\rm cyc}(K)\le r.
\tag{BCX15}
\]
可先收缩每个强制分量的一棵树，再删除产生的自环，因此不会增加环数；原多条物理边的身份在平行边中保留。K 的根收缩类同时含 k,x。将它及 n 个 pin 的像标为 terminals，实际不同 terminal 数 s 满足 1≤s≤n+1。

**连接见证计数引理。** 对任意连通 multigraph K、非空 terminal 集 T（|T|=s）及环数上界 r，连接全部 terminals 的 inclusion-minimal 边集数至多
\[
N_{\min}(K,T)\le\binom{2s+3r}{r}.
\tag{BCX16}
\]
所有边按其身份计数，包括平行边；自环不会进入 minimal 边集。s=1 时唯一见证为空边集，结论直接成立。

现在证明 s≥2 的情形。每个 minimal 见证必为树，且无 nonterminal 叶：有环就能删去一条环边，有 nonterminal 叶就能删其末边，均违背 minimality。依次剪掉 K 中的 nonterminal 叶，再把 degree-two nonterminal 顶点压成一条边。压缩可产生平行边或自环，两者均保留并按 multigraph 度数计数（自环贡献二）。

Minimal 见证从不使用被剪掉的叶。对每条被压缩的链，它或者使用整条链，或者完全不用；否则链上某端会留下 nonterminal 叶。不同原链保留不同边身份。因此原 minimal 见证注入压缩后的 minimal 见证。某次两条平行边压成自环也不出问题：原见证不能完整使用这条回路，压缩后同样不使用自环。

压缩后的图仍连通。设其环数 r'≤r，有 b 个 nonterminal 顶点。它们的度至少三；每个 terminal 的度至少一，因为 s≥2。度数恒等式给
\[
b-s\le\sum_v(\deg v-2)=2r'-2,\qquad
m'=s+b-1+r'\le2s+3r'-3\le2s+3r.
\tag{BCX17}
\]
这里 m' 是压缩后边数。若 s=1 时图只剩一顶点或带自环的单顶点，已经由前述空见证单独处理，不依赖这个度数推导。

每个 minimal terminal 树都能扩张为整张压缩图的一棵 spanning tree：连通性允许不断加入连接未纳入顶点的边且不产生环。该 spanning tree 再剪回连接 T 的最小子树，恰恢复原见证，因为所有新增分支没有 terminal，且不可能在原见证上有两个连接点而产生环。因此 spanning trees 到 minimal terminal 树的剪枝映射是满射，后者的数量至多前者。

每棵 spanning tree 的补集有 r' 条边，所以数量至多 binom(m',r')。令 L=2s+3r；由 m'≤L 和 r'≤r≤L/2，二项系数在此区间的单调性给
\[
N_{\min}(K,T)
\le\binom{m'}{r'}\le\binom{L}{r'}\le\binom{L}{r}.
\tag{BCX18}
\]
这证明 BCX16。特别在当前 n 个 occurrence 情形，
\[
N_{\min}\le\binom{2s+3r}{r}\le B_r(n).
\tag{BCX19}
\]
该计数对任意长的 degree-two 路段和任意多的悬挂 nonterminal 顶点都一致。它是对所需连接子图的有限组合证明，不是对任意 current 支撑作 FKG 假设。

## 4. 将每个见证提升为 Euler 边权证书

在固定奇偶通道中，“所有 pins 属于原根分量”等价于 K 中所有 terminals 连接。每个实现此事件的开边集都包含一个 minimal 见证，故可用 BCX19 的有限 union bound；给定见证 T_* 的所有随机边开放的概率恰为 Π_{e∈T_*}θ_e²。

把 T_* 提升回物理图：纳入它所接触的每个完整强制分量，包括其全部 j_e>0 边，边 e 给整数 multiplicity j_e；每条见证随机边给 multiplicity 二。若见证为空，仍纳入原根强制分量或原根单点。所得辅助 multigraph L_* 连通且包含 k,x 和全部 pins。

其奇度点准确为 k,x，或在 x=k 时为空。每个被遗漏的强制分量本就没有源奇度点，加入随机边的 multiplicity 又是偶数。因此 L_* 有 k 到 x 的 Euler trail；x=k 时有以物理根为起点的 Euler circuit，空边情形是长度零的闭 walk。这里 L_* 是边权估计证书，不是另一个抽样 current 法则。

它的遍历边权为
\[
W_*=\prod_{e\ {\rm in\ selected\ forced\ components}}\theta_e^{j_e}
       \prod_{e\in T_*}\theta_e^2.
\tag{BCX20}
\]
完整奇偶 prefactor θ^{η_1+η_2} 乘上该见证的开边概率至多 W_*：被遗漏的强制分量额外贡献一批处于 (0,1] 的 θ 因子。所有未使用的随机边，包括已丢的随机自环，始终按条件法则准确求和为一。

沿 Euler trail 按首次访问先后列出所有带身份的 pin occurrence；同址 occurrences 连续放入并保留各自标签。根处的 occurrences 可以在时刻零放入。得到某个 π∈S_n，把全 trail 切成 k、i_{π(1)},…、i_{π(n)}、x 之间的 n+1 段。每段 loop erase 成简单路径；删除闭绕行只会增大 θ 乘积。再用 BCX12，得到
\[
W_*
\le G_{k i_{\pi(1)}}G_{i_{\pi(1)}i_{\pi(2)}}\cdots
         G_{i_{\pi(n)}x}
\le\sum_{\pi\in S_n}
 G_{k i_{\pi(1)}}\cdots G_{i_{\pi(n)}x}.
\tag{BCX21}
\]
端点相同的段用 G_{vv}=1。该推导没有删掉重复标签或 q=0 的物理中间顶点。不同见证可以选择同一排列，不能把它们当成互斥或一一注入；BCX19 已明确支付见证数量。

将 BCX20–21、union bound、4^r 个奇偶通道和 z_\varnothing^{-2}≤1 代入 BCX14，得到完整原两源连接估计
\[
\boxed{\quad
G_{kx}Q_{xk}\{i_1,\ldots,i_n\in C\}
\le C_r(n)\sum_{\pi\in S_n}
G_{k i_{\pi(1)}}\cdots G_{i_{\pi(n)}x}.
\quad}
\tag{BCX22}
\]
n≥1；所有 pins 均在 H_k 时上面的证明适用。若任一 pin 不在 H_k，左边为零，相关链跨块也为零，因此同式仍成立。没有把 G_{kx} 分母单独以一个正下界替换。

## 5. 原源、原率、局部标记与指数期望

更一般地，对任意 n 个非负有限顶点标记 b^{(1)},…,b^{(n)}，令 D_b=diag(b)。用所有有序物理 pin 展开，乘上原 w_x/F_k 并求完整原端点和，BCX22 给
\[
E_{Q_k}\prod_{a=1}^n\Big(\sum_{i\in C}b_i^{(a)}\Big)
\le\frac{C_r(n)}{F_k}
 \sum_{\pi\in S_n}
\big[(G D_{b^{(\pi(1))}})\cdots
     (G D_{b^{(\pi(n))}})F\big]_k.
\tag{BCX23}
\]
这是保留源响应链的局部接口。可令 b^{(a)}_i=q_i1_{i∈U_a}，其中 U_a 是任意不同物理窗口；右边继续保留这些窗口，而不是先抹掉其位置。不同窗口、同址 pin、无率 gate 与原源外延均按 BCX22 展开，没有重新采样源。

取全部 b^{(a)}=q 后，n! 个排列给相同链。非负性与原适配给
\[
G\mathsf QF\le Gw=F,\qquad
(G\mathsf Q)^nF\le F.
\tag{BCX24}
\]
这证明 BCX7 的前两个不等式；无需在源为零的块求逆，也不使用 B_C 的 PSD。r≥1 时，
\[
B_r(n)
\le\frac{(2n+3r+2)^r}{r!}
\le\frac{(3r+2)^r(n+1)^r}{r!}
\le(3r+2)^r\binom{n+r}{r};
\tag{BCX25}
\]
最后一步是 (n+1)^r≤(n+1)(n+2)…(n+r)。r=0 时 B_0(n)=1，因而 BCX7 全部成立。

零阶矩准确为一，单独保留。对非负指数级数，先取每个有限部分和，再用单调收敛与二项生成函数，得到
\[
\begin{split}
E_{Q_k}e^{\lambda M_C}
&=1+\sum_{n\ge1}\frac{\lambda^n}{n!}E_{Q_k}M_C^n\\
&\le1+K_r\sum_{n\ge1}\binom{n+r}{r}\lambda^n\\
&=1+K_r[(1-\lambda)^{-r-1}-1],
\qquad 0\le\lambda<1.
\end{split}
\tag{BCX26}
\]
生成函数可由 (1-lambda)^{-1}=Σ_{n≥0}lambda^n 的 r+1 次非负 Cauchy product 得到，系数为 binom(n+r,r)。这证明的是实际期望，没有从固定低阶矩推出指数矩，没有以形式 heat 展开代替 UI。

若 r≤r_0，证明可一开始就把奇偶通道数、见证数和 r' 上界分别换为 4^{r_0}、B_{r_0}(n)、r_0；不需对实际根类作新的概率混合。记右边 BCX8 的共同上界为 U_{r_0}(lambda)。对 0<lambda<1 和 L≥0，
\[
Q_k(M_C>L)\le U_{r_0}(\lambda)e^{-\lambda L},\qquad
E_{Q_k}[M_C^a1_{\{M_C>L\}}]
\le U_{r_0}(\lambda)\sup_{x>L}x^a e^{-\lambda x}\longrightarrow0
\tag{BCX27}
\]
对每个固定实数 a>0 成立。常数在所有原适配图/源/率/根且 r_k≤r_0 上统一。由 b≤q 得到的各窗口质量及其固定 mixed powers 亦由 M_C 的相应固定幂控制；这只是同一实际原根律下的 UI，不是一个新的 Gram 或 native law。

## 6. 准确改进、阈值范围与未付内容

在 r=0 时 BCX22 的强制分量提升退化为 FLE 的唯一 hull；BCX7–8 给同样的裸根锐上界。对 r≥1，新机制是完整奇偶通道的有代价求和，以及收缩后最小连接见证数的多项式控制；没有抛弃绕环 current。可覆盖任意长单环与全部挂树、任意固定环数的复杂核心及其任意 subdivision，且不限制哪些物理顶点带正率。

本稿粗常数 K_r 随 r 增长。它不证明增长必要，不是原全图 MGF 的反例，也不声称固定 r≥1 的 n 阶多项式费用或极点阶数最优。原一、二矩等已有界可能远优于这里的低阶粗常数，不能据 BCX7 重新主张低阶成果。

对类 {r_k≤r_0}，任意 r_0≥0 都包含已经闭合的 WPT 有限路径族。其保持原 qF=w、完整 rho=1、完整 sourced-plus-vacuum 法则，已严格证明 lambda=1 对数发散及 lambda>1 幂阶发散。因此
\[
\sup_{\substack{\text{原有限合同}\\r_k\le r_0}}
E_{Q_k}e^{\lambda M_C}=\infty\qquad(\lambda\ge1).
\tag{BCX28}
\]
只在这个包含森林的类上作阈值结论。没有新造相同路径例，没有声称每个 exact-r 类、原 Pi0、actual L 或 raw 时间窗口的锐度。BCX28 是旧 WPT 结论的范围包含推论，不给 WPT 增票。

本稿没有树的 median 删除矩阵公式，因而 BCX23 并不免费给 c_n 的原根指标 A^aP 比较。原
\[
\Pi_0(k,C,D)=4f_k^2Q_k(C)Q_k(D)\langle B_C,B_D\rangle_{\rm HS}/T_0
\tag{BCX29}
\]
若需要另行使用，仍必须保留其一次 g、完整 T0、共同根和全部对角。这里未证明该法则的循环版线性指数，也未把 BCX8 迁移过去。GL 森林实际输出比较所需的独立悬挂子树分区与未归一化总质量步骤也未在循环上支付。

一般无环数约束的原 Q 正线性指数、原实际共同输出 R_C²R_D² 与 p_t^{-3} 的循环控制、signed moving Hessian/MC9、原三维临界固定正第四幅度和完整非高斯共形标度极限全部保持 OPEN。增长三维有限盒的环数不受固定 r_0 约束，本稿的常数不能当作其一致尺度费用。

## 7. 来源、查重与真实形成范围

核心有限证明 BCX9–27 在本稿中完整给出。它不依赖一般高阶 cumulant 符号或单调性。ALB 的原 Q 合同、WPT 的原树支撑/阈值、FLE 的旧森林裸根界分别保留原身份；FLE 本人的作者身份不变，也不把 root 的 FLE 审查算成本稿审查。

本稿初始 checkpoint 在 FLE 最终作者冻结交付之后独立形成，当时 root 正在独立审 FLE。收到 FLE 最终完整 review/delivery 后，本人暂停含环图整理，实际完整读取 166/193 LF 并完成 88-LF 作者接收；随后才恢复本稿。Root 未提供本稿公式、证明步骤或编辑，也未读形成中的 checkpoint。此前只收到范围层面的进度。

在本稿形成过程中，有限查重重新看了已缓存固定 d58ae26b836d28c8f5928c2770705423856a6b58 的 3.3.5 work 文件名与 blob 导航；对已读 OM/PG/PT/GL/TP 正文作 cycle-rank 文字定位。PG 唯一相应命中为其 factor-incidence 图分裂归纳，随后本人重读 PG 278–312 LF；那里的 cycle rank 不是本稿物理正耦合图的 r_k，不是本稿连接见证计数或线性指数界。

为排除实际同题范围，另从上述固定公开 blob 首次全文读取 UR 的 539 LF，并准确缓存于 bounded-cycle-source-d58ae26b/unicycle-source-reduction.md；又直接读 FCM 原文 1–160 LF。UR 的已读正文给至多三个 active cycle-root 部分的 actual 第四张量预算、无观察限制的初始四元组比较和四根 latent-tree 表示障碍；FCM 已读部分明确是有界连通块大小、规定源/率下的实际 mass–curl 预算。它们没有在所读范围给本稿任意观察位置、任意源/率、固定环数且大小无界的原 Q 线性质量结论。此查重不否认其各自实际费用成果，不以其标题代替定理。

UR/FCM 只用作读到的范围与先行信用比较，不是 BCX9–27 的前提。本次未新增读取其完整 review/author acceptance 链，故不在此新签其闭环采用或证明审票，也不以候选中的历史 pending 字样否定可能存在的后续闭环。任何本次读取之外的全文或全球优先权均不声称。

| 来源 / 本地位置 | 精确身份 | 本人的实际读深和本稿用途 |
|---|---|---|
| FLE main / forest-original-current-linear-exponential-window.md | 36,711 B / 462 LF；SHA256 7cd0184b7bd343c527f51f13edf2039f52e6a8596c7dac6f148300443bc8abb6；Git 507e3526152d4d089ecf52e35f446c1b74ea094e | 本人此前最终作者全文自读，非本阶段新全文；森林先行与比较，不是省略本稿证明的理由。 |
| FLE author freeze / 同 stem-author-freeze.json | 32,979 B / 187 LF；SHA256 8d582cae86b2687adf1a22918f4b74fa655e3d5424c0499b4da04806e241572c；Git eac1ba49eb72530e16f067535a8668357c7795bd | 此前作者全文自读；本阶段保护。 |
| FLE final full review / 同 stem-full-review.md | 17,406 B / 166 LF；SHA256 df36b5b4cc66cf9567817a8b399af6bda4ea6262a2da2198e923cbd4dd0ddca1；Git 7ff98748f38fade43fffd4169fbb21cf9e8c08c3 | 本阶段完整单次全文读，root 的一张 FLE 非作者票；不增加 BCX 票。 |
| FLE final delivery / 同 stem-review-delivery.json | 27,393 B / 193 LF；SHA256 d9b5825146608c0900ba038c1bd5a400586b15f99f9cb3dff8db9117021ca8c6；Git 3ada67dd3efecf0b811743255da4342d264bec34 | 本阶段完整单次全文读；69 输入的 hash 清单不是新语义读取。 |
| FLE actual author acceptance / 同 stem-author-acceptance.md | 11,525 B / 88 LF；SHA256 650b4c8acf6518807fd6176c82fc705f84a48b28b86668b07f93eff438bb8e7b；Git 6f2b88b43ea8eca3032f4845a0a2170b69f6fc79 | 本人实际写成后完整自读并于 22:25:10.774370 UTC 末守卫交付；0 新票。 |
| WPT main / weighted-current-path-threshold.md | 24,731 B / 440 LF；SHA256 276aa5e2bf9af95fc2a3dff41fbd3ab5e776e18880a4b1e0c1e757c31d6d75b4；Git 7a86ec21b99b3ad9908685f18a752106fcceb916 | 本人为旧作者，FLE 阶段新完整读 1–160/161–310/311–440；本阶段复用原完整读深，只用 BCX28 的旧阈值族。 |
| WPT review / weighted-current-path-threshold-review.md | 13,622 B / 132 LF；SHA256 e7b8a8758c9f6883a841988b95474d49a385efbc783d6f02838f30293f6bf700；Git 97467949f68098a05b26b06f9c111551e3747f9a | FLE 阶段完整读取；旧 root 唯一审票复用，未增票。 |
| WPT acceptance / weighted-current-path-threshold-acceptance.md | 9,378 B / 78 LF；SHA256 250bbeaa3357514aac66728e06a18f0d28efe0f85ceb354ab6fe0a2124cd65cd；Git 0459279a3f6d0b7cbe42a0325540608ba86d5f3e | 本人旧真实作者接收，FLE 阶段完整重读；本阶段不重称新增。 |
| ALB main/review/actual acceptance / peer_alb_reference/ | main Git 3f4efc6588e650fe86d9045d9a61c4f114cc09f0；review Git d5297b8af1d29678f74aa3f7d76c14fdbf9846ad；acceptance Git cde7a61ce498c955576af8161b2184b99620b412 | 本人早前完整 493/297/58 LF 读取沿用，只为 BCX1–5 原合同；没有本阶段刷新全部祖先。双 hash 绑定于本稿 freeze。 |
| PG / original-gram-pg-source-fa6fdeae/fa6fdeae/original-gram-all-component-moments.md | 32,270 B / 689 LF；SHA256 19593ad1b9d5d69dddea798bda62cf42426a232cb06281ea9216ac50d61b69f8；Git 63293e3867731fa0c277c012db9b7b39914f711c | 历史个人完整来源 intake；本阶段只新读 278–312 LF，区分 incidence 图归纳与物理图环数。 |
| UR / bounded-cycle-source-d58ae26b/unicycle-source-reduction.md | 33,153 B / 539 LF；SHA256 35ac48ddedff2823f9ac56579ea2d7c6efe814e50c12ac4f713d5336872ebdd8；Git ec9163cb2a2863d9f61f79bc034c14acaa52fc2a | 本阶段从精确公开 blob 完整单次读全部 539 LF；只作范围比较。作者 scale_review24 及其 tree28_median_audit 贡献、3.3.5 root 的直接 TP 指导均保留；非 BCX 作者贡献。 |
| FCM / peer_joint_upstream/finite-cycle-mass-curl-payment.md | 23,740 B / 499 LF；SHA256 12f0b7b797e18c04f93d2cb9d82f57171f0fcfc175fe4b83648d8f5c918d88cc；Git c5699e20b860b65556ef1c549832879bf32ce3d7 | 本阶段实际 1–160 LF，未读余下 339 LF；只核大小限制与原法则，不采用其未读证明。作者 advance_actual_average，3.3.5 root 的 block 指导如原署名。 |

OM/AM59、PG/PT/DHT 的一般固定阶与 fractional-exponential 成果、GL/TP 及旧循环工作的各自先行信用不因本稿而缩小。其个人旧读域与完整闭环身份分别保留在原冻结 intake/接收中；本稿不新开其祖先审查。全部其他末守卫路径只用于保护原字节，不代表本稿数学前提或新增全文阅读。

## 8. 未采用探索、方法与交付边界

在 BCX 计数形成前，本人手工检查过 uniform triangle 的固定重复根双 vacuum 分量律和若干相反场配置；这没有得到严格 GL 递增分子反例，也没有证明普遍 GL 比较。该选例探索不作为任何编号定理前提，详细历史保留在单独 145-LF checkpoint，不把未证方向包装为负定理。

本稿所有数学均为解析推导。没有数学程序、数值、CAS、枚举、模拟或旧 checker；工具仅用于既有正文读取、有限文件名导航、写新 scratch 和以 uv run --no-project python 作文本/JSON/bytes/LF/hash 行政检查。没有打开其他作者形成中候选、没有读 AGENTS2、没有改旧冻结件、canonical/staging、其他 unit、共享或 remote。

本稿及独立 author freeze 须在完整作者自读和全部输入末守卫后才正式交付；未来完整审者由 root 在冻结交付后指定。本稿作者不能为自己投非作者票，旧 FLE 审查及本阶段来源阅读也不能拆成 BCX 票。主稿完整范围包括全部 BCX1–29、所有未编号证明、退化情形、实际法则和来源/角色边界；任何后续实质修补须形成新版本，不回写本冻结对象。
