# P40：实际终端试验费用与原始源命中余项

Ising 3.3.1，2026-10-09 UTC。本批继续原来的 NS 源信息／实际 active-pool 捕获路线，完成一轮直接费用计算。固定窗口的局部分类已在 P39 完成；本批关心的是原始长历史中的实际平均。最终所需的统一费用上界仍未得到，原始“三维临界 Ising 模型的非高斯共形标度极限”尚未解决。

完整的新独立非作者审阅已通过其明确的有界结论：OT154／台账175 LF、ST251／台账192 LF、SG326／台账340 LF 均全读，新审稿200 LF、JSON1040 LF，包含28组解析检查，未要求数学修订。Root 也全文读取三稿、三份台账及完整新审稿，属于作者侧，不计独立票。此 PASS 不包含尚未支付的统一平均上界。

本批只读基线为 main [7e6c69c879c6cf048e31eec68dd1c499d5bdc9c4](https://github.com/TheorySwampland/ising-model/commit/7e6c69c879c6cf048e31eec68dd1c499d5bdc9c4)。入库前再次核对 main [0c683707cc4ddedc252f4b73759ff85fe62d47ea](https://github.com/TheorySwampland/ising-model/commit/0c683707cc4ddedc252f4b73759ff85fe62d47ea)，本 unit 的1,329个 canonical 文件仍与 P39 回执精确一致；相对该回执，其他 unit 已有127项文件变化。本批实际发布仍从届时最新实际 parent 接续，只更新本 unit，保留并发变化，不假定旧会话有未发布成果。

## 1. 原始目标保持不变

仍须为三维原临界最近邻零场模型找到固定 \(1/2<\Delta_\sigma<1\)、固定幅度 \(c>0\)，使
\[
\Phi_a(f)=c\,a^{3-\Delta_\sigma}\sum_x\sigma_xf(ax)
\]
在全部实数网格上收敛到规定的唯一非高斯场，并完成全部 Schwartz 混合矩、完整 OS／欧氏／聚簇性质与平滑分离多点函数的完整共形协变。固定指数与幅度 O1、全族收敛 O2、最终场非高斯 O3、完整结构 O4、完整共形 O5，当前均为 open。

P39 已证明：在既有 IM-H／IP-H 和 \(\delta_R\to0\) 条件族上，原首次分歧有限测度满足每个固定 \(m\) 的 \(\mathfrak D_{\rm all}\{k<m\}=o(1)\)，并能选一个定性 \(m_R\to\infty\)，把原来的 \(n_A-o(1)\) 残余质量保留在其后。该结论没有给出空间位置、容量或实际能量捕获。本批不假定已得到这些性质。

证明采用范围及实际读取记录见[本批完整独立审阅](../work/review-p40-original-trial-and-source-costs.md)、[审阅台账](../input/peer-audits/p40-proof-review.json)及[来源总台账](../input/sources/p40-original-trial-and-source-costs.json)。各 unit 仍地位平等；他处公式的先行来源按原署名记录，不因在本 unit 重建就抹去。

## 2. 原始补全过程确实给出合法奇试验

[OT 正文](../work/ns-completed-label-odd-trial.md)原先作为 P39 的有界作者尝试存档。当时没有把它列为已采用定理；本批单独完整审阅后，才采用其明确证明的试验与费用公式。原作者稿和台账的历史阶段文字保持原样。

令 \(\mu(d\beta)\) 是原始一对源 NS 的完整终止记录律，\(\pi_R(x,y)\) 是原 Gaussian 目标对律，\(H_\beta=G\setminus F_\beta\) 是实际剩余图，\(D_\beta\) 是实际允许的活动池。保留原来的可预测失配限制 \(E\) 和初始事件 \(A\)。原补全过程的实际回答损失为
\[
h_\beta(x,y,k)
=\mathbf1_{\{k<\nu\}}\mathbf1_{E_k}(L_k-L_{k+1})\ge0.
\]
这里 \(L_{k+1}\) 由真实原始回答产生；不能在终端试验中换成可预测补偿量 \(L_k\operatorname{TV}(p_k,q_k)\)。

终止记录的有限密度和总质量为
\[
j_\beta=\sum_{x,y}\pi_R(x,y)\sum_kh_\beta(x,y,k),
\qquad M=\int j_\beta\,d\mu=\mathfrak D_A(E)\le3.
\]
每个固定记录的 \(j_\beta\) 有限，不声称其有统一上界。

每个真实查询根位于某个有限已查询边分量中。该分量必含一个在 \(H_\beta\) 中仍有正度数的顶点，否则它将包含所有邻点，进而等于整个无限立方格。这给出一个实际活动点的确定映射。把真实完成标签的条件分布推到这些点，得到 \(p_\beta(z)\)；其中保留条件正规化 \(1/j_\beta\)。

定义
\[
m_{H_\beta}(z)=\sum_vw_R(v)G_{H_\beta}(v,z)>0,
\qquad
a_\beta(z)=\frac{\sqrt{V_R}\,p_\beta(z)}{m_{H_\beta}(z)}.
\]
它在实际 \(D_\beta\) 上非负且只有有限支撑，\(\sum_za_\beta(z)\sigma_z\) 是剩余自旋的真正奇函数。记录和目标标签只用于选试验系数，不被当作已观察的剩余自旋。

## 3. 精确重叠带来一个必须保留的费用

上述选择使重叠精确为 \(\sqrt{V_R}\)，但其协方差费用为
\[
C_\beta=
V_R\sum_{z,z'}p_\beta(z)p_\beta(z')
\frac{G_{H_\beta}(z,z')}
{m_{H_\beta}(z)m_{H_\beta}(z')}.
\]
真实捕获分数为 \(Y_\beta=1/C_\beta\le q_\beta\le1\)，不是任意固定的正数。

令
\[
b_R=\int\frac{j_\beta}{C_\beta}\,d\mu,
\qquad
\overline C_R=\int j_\beta C_\beta\,d\mu.
\]
当 \(M>0\) 且 \(\overline C_R<\infty\) 时，
\[
\boxed{b_R\ge M^2/\overline C_R.}
\]
因此原质量 \(M\) 的正下界加上这个实际费用的统一有限上界，会支付该试验。有限算术平均是一个充分准则；算术平均无穷本身不意味着调和平均 \(b_R\) 为零。

完整展开不能丢掉同一 \(\beta\) 上的双标签和条件正规化：
\[
\overline C_R=
V_R\int_{\{j_\beta>0\}}\frac{d\mu(\beta)}{j_\beta}
\sum_{x,y,x',y'}\pi_R(x,y)\pi_R(x',y')
\sum_{k,l}h_\beta(x,y,k)h_\beta(x',y',l)
\frac{G_{H_\beta}(z_\beta(k),z_\beta(l))}
{m_{H_\beta}(z_\beta(k))m_{H_\beta}(z_\beta(l))}.
\]
这就是 OT11 的未付实际二标签协方差，不是另一次独立物理电流实验。

原 OC 预算仍给相反方向的上界
\[
b_R\le B_p(\delta_R/t^2)^{1-1/p}.
\]
所以沿假设的塌缩族，若 \(M\) 有正下界，以上算术费用必须发散。这是这些条件的共同推论，不是证明塌缩族存在，也不是对原研究路线的不可能性结论。

原始 Gaussian 行界另给任意非负、至多 \(N\) 个活动点支撑的试验
\[
\frac{C_H(w_R,c)^2}{V_RV_H(c)}
\le C_H N a_R,\qquad a_R=\Theta_R/R^3\le C_H\delta_R.
\]
故固定有限点试验不足以产生所需正宏观捕获。很多点也并不自动足够；实际碰撞项与非对角协方差都须控制。

## 4. 实际切片几何给出一个方向正确的费用上界

[ST 正文](../work/ns-sliced-active-ray-cost.md)保留同一完成记录和真实标签，只改变活动点的确定映射。选实现 \(|a-b|_\infty\) 的坐标 \(i\)，以及另一个坐标 \(j\)。在每个已查询顶点的 \(i\) 坐标切片 \(n\) 中，取 \(j\) 坐标最大的顶点 \(z_\beta(n)\)。

沿 \(+e_j\) 的所有后续顶点都不在已查询顶点集中，因此从 \(z_\beta(n)\) 出发的整条射线均未删。这证明选点确实属于实际 \(D_\beta\)，并且
\[
|z_\beta(n)-z_\beta(l)|_\infty\ge|n-l|.
\]
在原普通终止时，第一色已查询奇边的边界是 \(a\triangle b\)，其中有一条已查询路径连接这两个点。由此知道可用切片至少有 \(|a_i-b_i|+1\) 个；这仍不说明真实标签在切片上分散。

令 \(p_\beta(n)\) 为真实标签按查询根的第 \(i\) 坐标推送后的条件概率，并保留全部 Gaussian 权重。实际射线和原格 MMS 分别给
\[
m_{H_\beta}(z_\beta(n))
\ge s_\beta(n):=\sum_{h\ge0}t^hw_R(z_\beta(n)+he_j)>0,
\]
\[
G_{H_\beta}(z_\beta(n),z_\beta(l))
\le g(|n-l|).
\]
这里 \(g\) 是原格轴向二点函数；没有把原格的下协方差界用到随机删图。

于是确有
\[
C_\beta\le U_\beta
:=
V_R\sum_{n,l}p_\beta(n)p_\beta(l)
\frac{g(|n-l|)}{s_\beta(n)s_\beta(l)},
\qquad
b_R\ge\frac{M^2}{U_R},\quad U_R=\int j_\beta U_\beta\,d\mu.
\]
ST13 保留该平均的完整同记录双标签展开及 \(1/j_\beta\)。这是一条实际图上的上界，但还没有给它的平均一个统一常数。

## 5. 为什么这条射线证书还不够

射线证书本身至多为 \(1/(1-t)\)。因此其费用包络的对角满足
\[
U_R\ge
(1-t)^2V_R\int j_\beta\sum_np_\beta(n)^2\,d\mu.
\]
要使这个特定 \(U_R\) 有统一上界，至少须证明实际条件碰撞积分为 \(O(1/V_R)\)。当前总质量支配仅给它不超过 \(M\)。可用切片很多、查询路径很长，均不能推出这个条件分布分散。

同时，由真实响应的上界 \(m_{H_\beta}(z)\le\Theta_R\)，得到实际费用的对角下界
\[
C_\beta\ge\frac{V_R}{\Theta_R^2}\sum_np_\beta(n)^2.
\]
射线包络多损失了 \(\Theta_R^2\) 的尺度。证明这个上包络大，不等于证明真实 \(C_\beta\) 同样大，更不等于排除其他合法试验。

因此本次几何尝试停在两个明确对象：ST13 的实际条件协方差平均，以及真实响应相对于该射线证书可能大得多的部分。下一步若继续捕获计算，必须保留足够大的真实响应，或直接控制真实协方差／容量；仅延长已保证的单射线不会补出缺失尺度。

## 6. 原始源谱系与实际前缀正规化

[SG 正文](../work/ns-source-hit-genealogy-and-prefix-cost.md)直接使用原始 NS 前缀律。若第 \(k\) 次查询前，已查询奇边集为 \(O_{1,k},O_{2,k}\)，实际剩余图为 \(H_k=G\setminus F_k\)，则名义源严格为
\[
S_{1,k}=a\triangle b\triangle\partial O_{1,k},
\qquad S_{2,k}=\partial O_{2,k}.
\]
这些历史奇边已从 \(H_k\) 删除；它们的谱系连接不能充当当前剩余图中的连接。

令 \(g_H(S)=\langle\sigma_S\rangle_H\)，\(n_k=|O_{1,k}|+|O_{2,k}|\)。完整原始前缀概率为
\[
\mu_k(\beta_k)
=\frac{w_R(a)w_R(b)}{V_R}\,
t^{n_k}\zeta_{F_k}^{\,2}
g_{H_k}(S_{1,k})g_{H_k}(S_{2,k}).
\]
这里 \(\zeta_F\) 在临界无限格上由有限真空 parity-zero 事件定义。两个带源正规化均保留，只有最初的 \(G_0(a,b)\) 与原对律精确抵消。

对于实际非桥查询 \(e=uv\)，设 \(D=H-e\)、\(E=u\triangle v\)、\(X=x\triangle y\)。辅助实验明确为 \(D\) 上源为 \((E\triangle X,\varnothing)\) 的双整数流。取两个根 \(u,v\) 的完整总流分量 \(K_u,K_v\)，令 \(U=K_u\cup K_v\)，以及事件 \(\mathcal E=\{u\not\leftrightarrow v\}\)。所有辅助源在 \(\mathcal E\) 上均落于 \(U\)，给定完整根数据后的外部是两条独立真空流。

精确的有符号源行列式表示保留外部因子
\[
g_{D\setminus U}(S_1\setminus U)^2
\]
及符号 \((-1)^{|S_1\cap K_u|}\)。它来自完整整数 copy 分配，不能以两个根是否命中的指示函数代替全部正规化。SG 在固定前缀上另外构造了这个临界辅助律：有限零计数条件化、固定有限 T-join 的有界源倾斜、完整有限根记录的可数 TV 极限和外部真空分解均单独说明。此处不采用其他 unit 尚未全读的临界依赖链。

在 \(\mathcal E\) 条件下定义
\[
\Phi_k=
E\!\left[
\mathbf1_{\{|S_{1,k}\cap U|\ge2\}}
g_{D\setminus U}(S_{1,k}\setminus U)^2
\mid\mathcal E\right].
\]
若 \(\mathcal E\) 的配分质量为零，按正文约定令该量为零。令 \(d_k=1+tG_D(u,v)\)、\(s_k=g_H(S_{1,k})\)，并记真实 ordinary-loss 测度为
\[
d\mathsf L_R(k,\beta_k,x,y)
=\mu_k(d\beta_k)\frac{w_R(x)w_R(y)}{V_R}
\bigl(G_{H_k}(x,y)-G_{H_k-e_k}(x,y)\bigr).
\]
其完整质量为原平均删边损失 \(l_R\le\delta_R\)，由原始路径上的望远镜求和得到，无需假定平均查询次数有限。

对实际可预测 \(0\le z_k\le1\)，保留原始 likelihood \(R_k\) 和两答案分歧 \(v_k\)，SG18 给出
\[
\boxed{
E_P\sum_{k<\nu}z_kR_kv_k
\le l_R+\mathcal X_R(z),
\qquad
\mathcal X_R(z)
=\int z_k\frac{\Phi_k}{d_ks_k^2}\,d\mathsf L_R.
}
\]
这是一条实际原始平均上界，但右侧的 \(\mathcal X_R\) 仍未支付。名义源 incidence 可以由原奇边谱系逐项计数，然而当真实查询根 \(u\in S_{1,k}\) 时，外部因子非零就强制 \(|S_{1,k}\cap U|\ge2\)。因此在这一查询类上，多源命中不能因“稀少”被省略。

SG19–20 进一步把 \(\mu_k\) 完整代入。目标 \(G_0(x,y)\) 与生成源 \(G_0(a,b)\) 各自在正确位置抵消后，原平均仍留下
\[
\frac{g_H(S_{2,k})}{g_H(S_{1,k})}.
\]
若使用 FD 的共同存活权重 \(z_k=L_k/R_k\)，剩下的因子准确变为
\[
G_0(x,y)L_k\,
\frac{g_H(S_{2,k})}{g_H(S_{1,k}\triangle x\triangle y)}.
\]
所以原退火确实消去了一层逆源因子，最后一层仍需真正控制；把形式配分函数相消不能代替这笔平均估计。

原 CR prospective guard 下，SG21 也给出了原 KL 平均的上界，但保留目标依赖的因子 \(2\log[1/(\rho G_0(x,y))]\) 在积分内部。不能把它视为统一常数，亦不能从 \(l_R\le\delta_R\) 自动推出所需的低于 \(\log(1/\delta_R)\) 的总信息上界。

最后，将 P39 FW 的确切晚期残余 mask 代入，得到的是
\[
\mathcal X_R(z_R)\ge n_A-o(1).
\]
这是同一假设族上剩余项必须承担的质量下界。尚未得到与之矛盾的 \(\mathcal X_R(z_R)=o(1)\)，也没有把这个辅助前缀双流转换成 SP 的实际终止 \((x\triangle y,\varnothing)\) 双流或非负奇试验。

这一有限双根公式的先行启发来自 unit 3.3.4 的 DRC，P39 已固定其原 commit、完整正文及实际读取范围。本批采用的是 SG 对整个剩余图上的整数分配和固定前缀临界法律的独立重构；先行署名保留，DRC 的其他临界／付款依赖没有被连带采用。

## 7. 这一批完成了什么，仍须证明什么

本批完成一轮直接费用检验：合法奇试验、真实活动点几何、实际同记录协方差上界、原始源命中的谱系和前缀权重均明确写出。它把候选的实际费用及不能省去的正规化集中到了可核对的公式中，没有获得其统一平均上界。

后续路线保持原 NS。捕获方向需要支付实际 \(G_{H_\beta}/(m_{H_\beta}m_{H_\beta})\) 的条件二标签费用，或构造另一个能保留充分真实响应的合法方向；源信息方向需要支付原始长历史中剩下的带源正规化占用。原初始密度、CR 停时、Gaussian 全源和 \(n_A\) 均保持原定义。

固定 \(L\)、原始未条件化平面参考 \(q\)、未归一化稠密子测度、包含 overflow 的细计数 KL，以及外体积、\(R\)、\(L\) 的既定次序，仍是唯一的平面熵 challenger。本批没有增加另一个候选路线，也没有宣称平面熵费用已被解决。

## 8. 读取、版本和发布核验

新采用范围以完整独立审稿为准，作者自检和来源旧票不替代新稿审阅。OT 原先的未采用阶段以及 ST／SG 的作者阶段措辞均保持原字节，当前采用说明另外登记。单独的哈希、结构检查和远端回读只负责版本与发布核验。

结构检查已通过：1,340 个 canonical 文件、126 条当前记录、261 个 claims、66 个 sources；846 个当前依赖路径、841 个 blob pins、3,179 个 Markdown 本地链接、13 个负控制及10组／46个恢复成员均通过。它验证声明结构、链接、pins 和恢复字节，不认证数学证明或依赖声明完整性。

### 已发生的内容提交与完整回读

内容提交 [8c8c92de73d3c1524647b6a7a4afdc67e348f389](https://github.com/TheorySwampland/ising-model/commit/8c8c92de73d3c1524647b6a7a4afdc67e348f389) 已于 2026-10-09T05:21:03Z 使用最新实际 parent 0c683707cc4ddedc252f4b73759ff85fe62d47ea、expected-head 和 force:false 成功更新远端 main；tree 为 dbf44ae287efb0f1bbc8a9b74867310e19413643。随后于 2026-10-09 05:21:34 UTC 完成不可变回读。

16 个变更文件的正文与 blob 全部精确匹配；新增11个，零删除，零范围外变化。完整父子 tree 的 SHA、type、mode 已逐项核对，差异精确限于本 unit 与必要祖先 tree。内容 parent 保留 P39 回执之后其他 unit 的 127 项文件变化。新 own subtree 为 423be492d8f9325e621c001bedd1f27d2d5c099e，1,340 个 canonical 文件重打包差异为零。

当前回执只登记已经发生的内容发布和核验，其自身承载提交与后续回读在实际发生后另记，不预填未来 hash。见[机器回执](ns-original-trial-and-source-costs-2026-10-09.json)。完整独立审阅仅覆盖本批有界结果，原始 O1–O5 仍全部开放。

