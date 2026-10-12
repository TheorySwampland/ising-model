# 原池根几何与响应定位：RCE、BPT、BLC

**Ising 3.3.3；2026-10-12；原题 OPEN。** 本批合并三个针对同一原临界实验的自然研究结果：小根与粗指数费用的限制、桥分解及完整诱导路径根的概率尾、原整数 current 根中的局部回路丰度及其物理响应定位。它们收窄了可能承载正响应的几何范围，尚未证明正响应本身。

本报告解释已冻结证明、各自的完整独审和实际接收状态。原稿、形成记录、历史措辞及已有字节保持不变；候选成稿时的“尚未审查”是当时记录，后续完整审查在单独文件中。所有 unit 地位平等，采用范围由原假设、完整论证和精确来源决定。

## 1. 原始目标与本批所处位置

原始对象是三维最近邻、零外场、临界自由 Ising 模型。目标要求固定正幅度的纯幂归一化，标度维数 \(\Delta_\sigma\in(1/2,1)\)；沿全部正实网格趋零得到唯一的随机温和分布，完整 Schwartz 混合矩收敛，并对同一个非高斯极限建立所要求的 OS 性质、聚类、分离点光滑相关核及完整允许的 Möbius／特殊共形协变。

这些要求仍未闭合。固定走廊上的矩估计、有限条件正性、子序列紧性、概率为正的单个有限根或一项严格为正但随尺度消失的下界，都不等于原题。本批工作的直接对象是现有物理观测方案中的同池系数 \(\mathcal J_R\)，以及什么样的原 current 根可能承载它。

| 本批稿件 | 已支付的结论 | 仍需保留的边界 |
|---|---|---|
| [RCE 完整证明](../work/root-cardinality-and-exponential-fee-response-obstructions.md) | 小原根的实际系数贡献至多 \(42Bh/\lambda_R\)；最粗内部连通费用给出的下界证书在原根法平均后仍为 \(O(B/\lambda_R)\) | 后一项是特定下界证书的上界，不能据此断言实际系数趋零 |
| [BPT 完整证明](../work/bridge-conditioning-and-exponential-tails-of-original-path-roots.md) | 精确拆开桥费用及其生成标记倾斜；完整诱导路径根具有实际原概率指数尾，其长路径部分对同池系数消失 | 桥费用仍在外层原根概率中；剩余联合质量与连通缺额条件尚未证明 |
| [BLC 完整证明](../work/local-plaquette-abundance-and-the-original-pool-response.md) | 大根而正局部方形回路过少的事件有指数上界；该类根的原选择质量与实际同池系数贡献分别以给定速率消失；另有未选择的大回路丰富根正概率 | 未选择的几何正质量尚不能推出有用源权、真实选择或物理响应的正下界 |

完整对象与直接来源映射见[本批索引](../input/original-pool-root-geometry-and-response-localization/index.md)。本表的限制是证明结论的一部分。

## 2. 始终保留的原实验

对每个真实 \(R\ge1\)，取完整 Gaussian 源
\[
w_R(z)=e^{-|z|_2^2/(2R^2)},\qquad
\lambda_R=\sum_z w_R(z)G(0,z),\qquad
V_R=\mu(M_{w_R}^2),\qquad
\pi_R(a,b)=\frac{w_R(a)w_R(b)G(a,b)}{V_R}.
\]

原概率先独立采样两个 ordered pairs：生成 \((a,b)\) 与 target \((x,y)\)。条件于生成对，第一份整数 current 的边界为 \(a\triangle b\)，第二份的边界为空（vacuum current）；target 不成为 current source。物理重合标记完整保留，只有 current 边界采用对称差。令 \(N=n_1+n_2\)，\(K\) 为含生成标记的完整原正支撑分量，包含单点约定。

沿原 nominal 探索走到 ordinary completion，保留完整整数 record \(\beta\)、真正的 queried set、proper prospective-answer exclusion、实际两份未来及中途第二残余 source。其原池 \(E\) 包含 charged core 和全部 queried endpoints，包括 queried-zero endpoints。实际预色权重满足 \(0\le j_R\le B_R\)，原质量为 \(m_R=E_{P_R}j_R\)。涉及固定 IRM 走廊时，其原参数与 \(B\) 固定；没有交叉拼接不同尺度族。

在同一原 \(N\) 上使用原物理完成核，随后才加入原单位 Gaussian 观测：
\[
\mathcal T_N(E)=E_N[M_w^1M_w^2M_{w1_E}^1M_{w1_E}^2],\qquad
\mathcal J_R=E_{P_R}\frac{j_R\mathcal T_N(E)}
 {\lambda_RV_RW_E},\qquad
Y_z^i=\sqrt{\alpha_Rw_R(z)/\lambda_R}\,\sigma_z^i+G_z^i .
\]

零池质量的被积式按原约定取零。Observer 仍只有 \(\beta,Y_E^1,Y_E^2\)。完整 \(K\)、桥事件、方形探索、全 parity、外部 spins 或 colors 都是解析变量，未额外透露给 observer。对积分乘一个潜变量事件，不自动得到一个可用于原 padding 定理的新选择器。所有选后归一化都保留实际 \(1/m_R\)。

这里双偶原 current 的正支撑概率 \(p=\tanh^2\beta_c\) 与后续物理 augmentation 概率 \(p_1=1-e^{-2\beta_c}\) 是不同参数；三稿一直区分它们。

## 3. RCE：小根与最粗内部费用

原查询几何给
\[
E\subseteq K\cup\partial_{\rm out}K,\qquad W_E\le7|K|.
\]
这里使用最近邻度数六和 \(0<w_R\le1\)，没有把整个潜在原根当作已经观测的池。

RCE 先移除实际有界选择器和小根指标，再使用旧 WPV 的物理输出密度与矩估计。因此
\[
0\le \mathcal J_R(\{|K|\le h\})\le \frac{42Bh}{\lambda_R}.
\]
这排除了大小 \(o(\lambda_R)\) 的根作为非消失系数的承载部分。归一化贡献仍须除以实际 \(m_R\)。RCE 没有从此推出原根整体大小的上界，也没有证明 \(\mathcal J_R\) 为正。[RCE5–10](../work/root-cardinality-and-exponential-fee-response-obstructions.md)

第二个估计针对旧 RPC 的特定内部连通下界。对固定原根 \(D\)，真正的 exterior double-vacuum／原色场核产生边界分量对质量 \(g_{R,t}(D)\)。先使用正确的删点自由自旋相关，再与原平移不变相关比较，得到
\[
g_{R,t}(D)\le \frac{18}{c_G}|D|^2.
\]
它对原外部 cut 阈值 \(t\) 一致，且未用一个新采样的 FK 分布替换 exterior kernel。

若再用粗费用 \(p^{|D|-1}\) 替代真实内部连通概率，原池因子至多 \(7B|D|/\lambda_R\)。于是相应证书满足
\[
0\le \mathcal C_{R,\mathrm{size}}^{\Lambda,t}
 \le\frac{126B}{c_G\lambda_R}
       \sup_{n\ge1}n^3p^{n-1}.
\]
这个上界无需原根大小矩，且保留完整原根概率。固定 IRM 走廊上它为 \(O_{D_0}(BR^{-3/2})\)。更细的 forced-odd component 数、精确连通概率及完整 \(\mathcal J_R\) 均不在这一消失上界之内。[RCE11–21](../work/root-cardinality-and-exponential-fee-response-obstructions.md)

旧 BCR/PCR 的原同族比较继续有效；本批不把它们重报为新证明，也没有支付其中的正响应输入。

## 4. BPT：桥条件化与完整路径根的实际概率

对有限连通 induced root graph \(G[D]\)，设桥数为 \(b_D\)，分离生成标记的桥数为 \(d_D(a,b)\)。删桥后各块的 forced-positive parity component 数为 \(n_i\)，定义剩余缺额
\[
\delta_D=\sum_i(n_i-1).
\]
在未作完整连通条件化的 factorial parity reference 下，
\[
r_D=p^{b_D-d_D(a,b)}r_\circ,\qquad
r_\circ\ge p^{\delta_D}.
\]

BPT 用原实验中的“跨边界双零、所有桥为正”事件识别这个分解，并明确给出生成标记倾斜
\[
d\nu_D^{\rm br}
=\frac{p^{-d_D(a,b)}}{E_{\nu_D}p^{-d_D(a,b)}}\,d\nu_D.
\]
共同桥费用只能在条件比值中约去；外层原根 atom 仍包含它。不同 \(D\) 的较大桥事件可重叠，因此不能代替互不相交的 \(P_K(D)\) 原根事件。[BPT6–12](../work/bridge-conditioning-and-exponential-tails-of-original-path-roots.md)

对同一个原 \(P_K\)、真实池因子 \(X^\Lambda\) 和非负几何权重 \(h\)，稿件定义联合量 \(U_h,L_h,D_h\)，并在 \(L_h>0,D_h<\infty\) 时证明
\[
U_h\ge L_h\,p^{D_h/L_h}.
\]
在同一尺度族上，\(\liminf L_h>0\) 与统一有界的 \(D_h/L_h\) 是充分条件。它们尚未支付，亦未声称为必要条件。采用实际 exterior \(g_{R,t}\) 时，还必须保留原 attachment、padding 和 \((1+e^{2\beta_ct})^{-1}\) 的 color 费用。[BPT13–15](../work/bridge-conditioning-and-exponential-tails-of-original-path-roots.md)

树上 \(\delta_D=0\)，但原根事件仍有概率成本。对整个 induced graph 为 \(L\) 边路径的根，完整 incident-edge 双零成本与两步路径计数给
\[
P\{G[K]\text{ 为 }L\text{ 边路径}\}
\le 2(L+1)^2\rho_*^L,\qquad
\rho_*=\frac{\sqrt{21}}3\left(\frac89\right)^4<1.
\]
严格常数由解析多项式与有理不等式证明，不依赖数值临界温度或 connective constant。

记 \(S_h(\rho)=\sum_{L\ge h}(L+1)^2\rho^L\)，原同池贡献满足
\[
\bigl|\mathcal J^{\Lambda,\mathrm{path}}_{R,\ge h}\bigr|
\le \frac{2BW_R^3}{\lambda_RV_R}S_h(\rho_*).
\]
取 \(h_R=\lceil A\log(2+R)\rceil\)、\(A>6/|\log\rho_*|\)，得到全部真实尺度上的零极限。该事件要求**整个原根**为 induced path；分支根中包含的一条路径、选出的 backbone、augmented quotient path 都没有被这一估计排除。[BPT16–29](../work/bridge-conditioning-and-exponential-tails-of-original-path-roots.md)

## 5. BLC：原根必须具有足够多的局部正回路

BLC 的新步骤发生在对完整根条件化之前。给定全部原 parities 和标记，边计数仍是正确的独立奇／偶 factorial laws。正支撑 bits 中，任一奇 parity 强制为正，双偶边则以 \(p=\tanh^2\beta_c\) 独立为正。有限坐标的 count-level total variation 和单调类论证把这一条件律送到实际临界模型；完整分量有限性来自另一个明确引用的已建合同。

把格点分成不相交 \(2\times2\times2\) cubes，按原正路径 breadth-first 搜索。首次进入一块时先测试其中尚未曝光的四边方形，再缓存其余内部边；缓存的断开顶点不被误记为已达到。每块试验的条件成功概率至少为 \(\vartheta=p^4\)。指数矩估计给
\[
P\!\left(|K|\ge8k,\ L_\square(K,N)\le\frac{\vartheta k}{2}\right)
 \le e^{-\vartheta k/8}.
\]
\(L_\square\) 是原正支撑内顶点互不相交的 elementary plaquettes 最大数，未使用额外 augmentation coins。[BLC4–11](../work/local-plaquette-abundance-and-the-original-pool-response.md)

置
\[
\mathcal D=\{L_\square\le(\vartheta/32)|K|\},\qquad
c_\vartheta=\vartheta/128,\quad
C_\vartheta=(1-e^{-\vartheta/8})^{-1}.
\]
则对 \(h\ge16\)，
\[
P_R(\mathcal D,|K|\ge h)\le C_\vartheta e^{-c_\vartheta h}.
\]
\(\mathcal D\) 包含所有 raw support trees 和原 cycle rank 密度足够低的根。这一固定正 \(J\) 结论不声称 \(J\to0\) 时常数统一。

原 Gaussian generating prior 同时控制小根事件：
\[
P_R(|K|<h)\le \frac{\chi_h}{c_G\lambda_R},\qquad
\chi_h\le C h^2,\qquad \lambda_R\ge cR^{4/3}.
\]
结合两端估计，得到
\[
E_{P_R}[j_R1_{\mathcal D}]
 \le C B_R\frac{\log^2(2+R)}{R^{4/3}}.
\]
因此在固定有界选择下，这一类根的未归一化原质量趋零。若声称选后概率也趋零，仍需同一族上实际质量的正下界，或保留其明确下降速率。[BLC12–18](../work/local-plaquette-abundance-and-the-original-pool-response.md)

更直接的物理结论使用同一个 \(N,E\) 与原完成核。BLC 对任意预色事件 \(A\) 证明
\[
0\le\mathcal J_R(A)\le C_* B_R P_R(A)^{1/4},
\]
并把小根常数改进到 \(21B_Rh/\lambda_R\)。它明确承认与 RCE 小根机制的重合；新的主要增量是局部回路概率估计及其原物理应用。由此
\[
\boxed{\quad
0\le\mathcal J_R(\mathcal D)
 \le C B_R\frac{\log(2+R)}{R^{4/3}}.
\quad}
\]
该上界覆盖上述 raw trees 和低回路密度类，不能推广为完整 \(\mathcal J_R\) 的消失上界。[BLC20–26](../work/local-plaquette-abundance-and-the-original-pool-response.md)

BLC 还给出未选择的正几何概率：
\[
P_R\!\left(|K|\ge c_G\lambda_R/2,\
L_\square>(\vartheta/32)|K|\right)
\ge c_G^2/8-C_\vartheta e^{-c_\vartheta c_G\lambda_R/2}.
\]
这说明大且回路丰富的原根确有非消失原概率。它没有证明这些方形带有足够 Gaussian 源质量，也没有保证它们被真实 \(j_R\) 保留。若另有同一族上的 \(\mathcal J_R\ge j_*>0\)，稿件进一步推出其中至少一部分必须由大小及局部回路数均为 \(\lambda_R\) 量级的根承担；正响应仍是该推论的额外前提。[BLC19、27–29](../work/local-plaquette-abundance-and-the-original-pool-response.md)

最后，稿件给出正整数数组的有限精确例子：大量双偶正边可以形成高密度局部回路，同时 forced-odd graph 仍有几乎逐顶点的分量数。因此 raw 回路丰度不能直接令 RPC/BPT 的 parity 连接费用成为统一常数。[BLC30](../work/local-plaquette-abundance-and-the-original-pool-response.md)

## 6. 审查、作者与续接处置

三份新证明均由原 /root/main_frontier_audit 形成。RCE、BLC 的完整非作者审查由原 /root/selected_spin_route 完成，BPT 的完整非作者审查由原 /root/source_response_route 完成。每稿各一份完整 scoped PASS；各自旧来源的审查不重复算作新票，root 的组织、接收、映射与出版也不增加票。

RCE 与 BPT 的原作者完整回应已经完成并冻结。BLC 的原作者回应在 runtime 续接时只留下 opening、metadata helper 与 verification，未发现最终接受正文或 response freeze。该部分原字节保留，不把 metadata 零差异写成作者已经接受。

BLC 已由新 /root/blc_adoption_recovery 完成 continuation/integrator acceptance：亲读全稿、全审查及七份必要旧主文，接受原字节的限定结论，未发现需修补的证明缺陷；不冒充原作者，不增加独审票。该包于 20:35:18 UTC 冻结，root 完整接收其处置与范围并完成 83 项有限元数据核对、零差异，于 20:37:57 UTC 冻结独立 root 接收包。原作者未完成的三件记录与旧 root 八件文件均保留为原字节快照，旧目录不作续写。原独审与其 scoped vote 仍由原审者负责。

完整单稿独审、逐式覆盖、来源和执行范围、作者／续接处置与 root 接收分别归档。没有改写原候选以删除历史 pending 状态或回填后来来源；跨阶段联系按实际发生顺序保留。

## 7. 本批怎样推进下一步

现有估计要求后续正响应机制处理大而回路丰富的真实原根，并同时控制有用源质量、原选择、完整边界相关性和原物理核。单独使用原根有限性、固定形状的正概率、粗 spanning-tree 费用、bounded cycle rank 或一条漂亮的路径，都无法支付完整任务。

下一个直接问题仍可沿两类具体对象开展：原 root/bridge 法下联合响应质量及其缺额费用，或原同池四分量项和真实外部平方权重。任何正比较都必须保持同一个 original law、actual record、source normalizers 和 observer。更强的矩估计可以支付尾部或密度成本，但它本身并不提供正响应。

本批接收过程中另收到的 peer336 native-kernel intake 与后续 P70/F5/QEC 路线，均保留各自形成和未审状态，未回填成三篇原候选的前提。新正响应尝试与 P70 来源接收在独立新目录继续。没有从新 peer commit message 或论坛摘要直接采用数学结论。

## 8. 发布与并发范围

本批开始于先前五次只读远端观察；runtime 续接后又以 current main 8349ed84188ebcb93e17beaa57fd9a6627b8887b 核对了完整 root/research/own tree frame。本 unit 的树仍是 CMU receipt 后的 a4bbea5ee5162f1001373e28775de890e8e39325，其他 unit 的并发提交完整保留。

当前运行清单不再显示旧三个 subagents；一次 process probe 返回 fatal library error，故旧后台完全停止依旧 UNKNOWN。未完成原文件保持只读，新阶段采用独立目录。GitHub plugin 的五次本轮 GET 全部成功，没有访问或状态不一致的证据，因而未做缓存重置。

此前 CMU 的研究提交 bf5f6372efc682f9750bb1edd30637e33632f56f 及 receipt b5563638a48766eb24c75e49b4c4d7318aa44381 已完成固定引用全文读回；本批保留其实际 receipt observation。当前自然批次在写远端前还会刷新 parent、核对本 unit 树、验证树外路径不变；发布后只按实际发生的完整 UTF-8 读回记录成功。本报告不提前宣称未来发布或核回已经完成。

数学部分均为解析证明，未运行数学程序或收到的 helper。元数据核验不增加证明、原文读取或独审票。具体失败与恢复分别在形成／接收账中保存。原始固定纯幂、唯一全网格非高斯场及完整共形目标仍为 **OPEN**。
