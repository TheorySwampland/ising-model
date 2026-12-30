# 原接受相互作用逐点删域响应的独立复核

日期：2026-10-08（Asia/Shanghai），第十二批。复核者：spectral_coercivity；主稿作者：accepted_geometry。复核者未撰写被审主稿，且没有修改其数学正文。

**结论：AD1–AD45 在正文给定范围内通过独立复核。** 本次完整阅读主稿全部 629 行，重建有限 FK 边缘比较、逐顶点配分函数展开、实际删边响应的消元、原接受律及新增的同域四阶恒等式。审查中发现 AD28 缺少连接两项的加号，作者已修复；最终公式已回读。没有未决数学修订。

批准的是有限模型内的精确恒等式、实际删域差上界及其既有条件转接。AD36 所需的原接受历史估计仍未建立。AD44–AD45 准确表明：同域时可用原混合四累积量表达平均损失，域不一致时必须保留额外的 \(W^2\) 权。主稿没有由这些接口声称原严格非 Gaussian 振幅、固定纯幂全 law 极限或共形协变。

## 1. 冻结快照与阅读范围

审查对象为 [accepted-domain-response.md](accepted-domain-response.md)，25915 bytes，629 行，Git blob f66f5253fe3a6f853c8687a4d484deca40645d82，SHA256 be16311e2e619d8bf0cc42ed3e56a02e3bfece024b410a1123aa2a89419c573f。AD44–AD45 物理上位于 §5.1，其编号接在旧 AD1–AD43 之后；这不影响逐式审查。

已完整阅读 [作者来源记录](../input/accepted-domain-source.json)，并从实际缓存字节独立计算所用文件的 Git blob、SHA256、字节数和行数。本审查自身的精确来源、实际阅读范围和作者有限检查的身份见 [独审来源记录](../input/accepted-domain-review-source.json)。

以下八份数学文件均全文阅读；表中来源属于固定提交 c371505fb782c56d8dc9994101c4b30b297c3179 的实际内容缓存。已有源表中的固定 ref 与本次缓存指纹逐项相符，不把未打开的上游链视为本次重新认证。

| 文件 | Git blob | 本次采用范围 |
| --- | --- | --- |
| 本 unit 的 positive-response-transfer.md | bcdc72a3b4762271836c7ef14b58d8e946608803 | PR3–PR11 完整分量归一化与实际接受实验；PR27–PR31 原热根及顺序极限 |
| 本 unit 的 review-positive-response-transfer.md | 3be44c15c0f1943236e6e3c92f16b37048408d38 | 上述接口的既有审查边界；未重新认证 IIC、plane 或一般历史长链 |
| 本 unit 的 accepted-interaction-response.md | a47a6371f109c67a4e20d37ed7e4e600166f5905 | AI3 占据式、AI6 边界成本、AI29/AI31/AI35 有限图低分支及 Gaussian 预算 |
| 本 unit 的 review-accepted-interaction-response.md | 07c3b1db3a17ae0b41cc74f41bfddc93097b900d | 上述有限图、源平均及限序的审查边界 |
| defect 的 clock-response-comparison.md | 9723822cca408fca9eafbe7fdb6c74b694b507fd | 有限二态倾斜、精确删除式 (12)–(15)；不采用增长窗口估计 |
| defect 的 signed-energy-product.md | 4b31d0e121b4678328a042b8ca4518afc62bb4b0 | 有限四状态群正性、规范化 character 比较及四阶 Ursell 比较 |
| defect 的 clock-response-comparison-review.md | ff4fcf34f7a6925d86f5c126ec67d54d2f4c41a0 | 完整读取，独立重算本稿实际采用的删除代数 |
| defect 的 signed-energy-product-review.md | ea7d2b39e8d9b95ac7eef359b0dc595babf773ef | 完整读取，另行核对覆盖数、混合 normalizer 与重复标签 |

defect 来源链接固定在 [该提交](https://github.com/TheorySwampland/ising-model/tree/c371505fb782c56d8dc9994101c4b30b297c3179/research/critical-3d-ising-conformal-limit-defect)；逐文件路径见独审源表。有限 signed 比较不依赖其无限 signed Gibbs 唯一性链；后者未在本审查中重新认证。

一级来源实际打开了 Edwards–Sokal 的 [APS 出版记录及摘要](https://journals.aps.org/prd/abstract/10.1103/PhysRevD.38.2009)，仅用于原联合表示归属，没有声称阅读全文。另直接读取 Grimmett 的 [The Random-Cluster Model](https://arxiv.org/pdf/math/0205237) 有限模型定义、§2.3 完整联合律、簇着色与 Theorem 2.1 及其证明，以及 §3.3 的完整 Theorem 3.4。所需有限公式在下面独立重建；不借用该文未读的无限体积结论。读取提供器标为 math/0205237v2，页脚另带较晚日期，源表保留这一差别。

仓库 root AGENTS、own ENTRY 及完整题面在本次研究分支开始时已全文读取。root AGENTS 的本地 materialization 多一个尾换行；本地 blob 7420ad91d0284bae8b03d6ade14b414c04de92a6 与真正远端 guidance blob a25aef365903faa0f4faed1f8b6255385620b25d 分开记录。远端固定 ref 文件已由本复核者直接获取并全文读取。没有编辑 root AGENTS，也没有读取 AGENTS2。

## 2. 有限边缘全变差与偶矩差

全节固定同一有限顶点集、自由边界、零外场及 \(0\le J'\le J<\infty\)。删除顶点的比较在共同空间上保留被删点为独立孤立自旋；不同端点的低图相关为零，单点平方仍是一。这一约定在插入式和 AD44 的端点处理中一致。

边因子分解为
\[
 e^{J_e\sigma_u\sigma_v}
 =e^{J_e}\bigl[(1-p_e)+p_e\mathbf1_{\{\sigma_u=\sigma_v\}}\bigr],
 \qquad p_e=1-e^{-2J_e}.
\tag{RAD1}
\]
因此边缘为 \(q=2\) 的有限 FK 权，每个开簇独立取均匀正负颜色。给定其余边，单边打开概率为 \(p_e\) 或 \(p_e/(2-p_e)\)，分别对应端点已连通或尚未连通。两个值均随 \(p_e\) 递增，且前者不小于后者。共用更新边和均匀变量的有限热浴链便产生有序 FK 耦合。正参数时链遍历；取平稳联合子极限即可。零耦合用有限概率连续性涵盖，不需要无限图耦合定理。

设耦合的两个开簇分区在 A 上限制为细分区和粗分区，块数为 \(r'\ge r\)。细分区给 \(2^{r'}\) 个等概率兼容着色；粗分区给其中 \(2^r\) 个。直接计算两个均匀 law 的全变差为
\[
 1-2^{-(r'-r)}
 \le\frac{r'-r}{2}
 \le\frac12\sum_{\{a,b\}\subset A}
       \bigl(\mathbf1_{a\leftrightarrow b}
             -\mathbf1_{a\leftrightarrow' b}\bigr).
\tag{RAD2}
\]
第一不等式对非负整数成立；第二不等式把每个粗块合并细块所需的次数，与它新增的顶点对数比较。对耦合取期望并用混合全变差的凸性、FK 连接等于 Ising 两点函数，即得 AD5。对有界 f 使用振幅 \(\sup f-\inf f\) 的 TV 对偶式给 AD6；没有遗漏因子二。

对偶集合 B，给定 FK 分区的自旋乘积条件均值，是“每块含偶数个 B 点”的指标。分区合并不会把指标一变成零；若从零变成一，必有至少一对 B 点新连通。这个指标差直接被 B 内新增对数控制，得 AD7。重复自旋先消去偶重数，空集合和奇集合依主稿约定分别给零差和零矩。单点、空边缘也包括在内。

两点图从零耦合加到 J 时，四个自旋赋值的概率各改变 \(\pm\tanh J/4\)，所以 TV 恰为 \(\tanh J/2\)，唯一两点差为 \(\tanh J\)。AD5 的常数 \(1/2\) 因而确实锐。这里采用的 FK 耦合只证明确定的自旋比较，没有将 random-current 完整分量换成 FK 分量。

## 3. 逐顶点插入与真实删域差

固定不相交确定集合 K,L，连通性并非本节前提。按 \(\pi=(v_1,\ldots,v_m)\) 删除 K，记
\[
 E_i=H\setminus\{v_1,\ldots,v_i\},\quad
 N_i=\{a\in E_i:a\sim v_i\},\quad t_{ia}=\tanh J_{v_ia}.
\]
在插回 \(v_i\) 时，对其自旋取均匀平均，
\[
 \frac12\sum_{s=\pm1}\prod_{a\in N_i}
       e^{J_{v_ia}s\sigma_a}
 =\prod_{a\in N_i}\cosh J_{v_ia}
   \sum_{\substack{A\subset N_i\\|A|\ {\rm even}}}
        \prod_{a\in A}t_{ia}\prod_{a\in A}\sigma_a.
\tag{RAD3}
\]
再按 E_i 自旋 law 取均值，得到 AD14。低图 E_i\L 中消失的邻点作为独立孤立自旋处理；因多项式各点最多一次，含被删点的项恰为零。

分别对原域和已删 L 域沿 K 望远镜。每条 K 内边在两个比值中相消；每条 K–L 边只在其 K 端被插回时留下一次 \(\log\cosh J_e\)；其余余量就是
\[
 \log W_H(K,L)
 =\sum_{e\in E(K,L)}\log\cosh J_e+
   \sum_i\log\frac{S_i(E_i)}{S_i(E_i\setminus L)}.
\tag{RAD4}
\]
所用配分函数除以 \(2^{|D|}\)，孤立自旋不带额外二次幂。AD7 与非负系数保证每个比值至少一，空集合项保证分母至少一。由此独立得到 \(W\ge1\)，以及直接接触下界。

把 AD7 用于多项式的每个偶子集，某个邻点对 \(\{a,b\}\) 的总系数为
\[
 t_{ia}t_{ib}
 \sum_{\substack{C\subset N_i\setminus\{a,b\}\\|C|\ {\rm even}}}
       \prod_{c\in C}t_{ic}
 =\frac{t_{ia}t_{ib}}2
   \left[\prod_{c\ne a,b}(1+t_{ic})
         +\prod_{c\ne a,b}(1-t_{ic})\right].
\tag{RAD5}
\]
这是 AD18，没有额外 pair 计数因子。因其为非负系数多项式，最多四个余邻点且 \(t\le q\) 时，被 \(q^2(1+6q^2+q^4)\) 控制。代入 \(q=13/50\) 的严格有理表达确小于 \(12/125=0.096\)。

逐项写成 \(\log(1+(S^+-S^-)/S^-)\)，用上述两点差和控制分子，得到 AD19。再用 \(\log(1+x)\le x\) 和 \(S^-\ge1\) 得 AD21。此处不同 E_i 中的两点函数从未被替换成原图 Green，也没有假定两点差随域单调。

将 K 从 H 分离时，边 Boltzmann 因子至多 \(\exp(\sum_{\partial K}J_e)\)。在 H\L 的无源 current 配分中保留 K 与外部之间零 current 的正子级数，得到另一个方向的乘积比较。相除给旧的边界成本上界；对 L 对称操作后，与 RAD4–RAD5 的上界取有限最小值，得到 AD22–AD23。最小化作用于确定函数，不改变任何抽样概率。

## 4. 有限 signed 输入的独立重建

AD28 使用的 signed 四阶比较来自 defect 的有限 clock 证明。本审查全文读了两个主来源及其直接独审，并重新核算其关键正性与归一化。下面说明采用范围，避免把 signed 比较当作未经检查的常数输入。

设单点半角变量
\[
 \mathcal D=\{(a,b)\in(\mathbb Z/8\mathbb Z)^2:a\equiv b\pmod2\}.
\]
其大小为 32；映射
\[
 (\theta,\phi)=\bigl(\pi(a+b)/4,\ \pi(a-b)/4\bigr)
\]
到两份四状态角变量恰有两个原像，核为 \((0,0),(4,4)\)。所以匹配奇偶域的均匀 measure 推前后，正是两份独立均匀 clock measure。

对任意整数 charge 的 character \(f_q(\theta)=\cos(q\cdot\theta)\)，两份 character 的和分解成对应两个 cos 的乘积，差分解成负的两个 sin 的乘积。若一个积中有 m 个因子、r 个差因子，其均匀积分为
\[
 \frac{2^m(-1)^r}{32^{|V|}}
 \sum_{p\in\{0,1\}^V}
 \left(\sum_{a\equiv p\ (2)}F(a)\right)^2.
\tag{RAD6}
\]
r 为偶数时非负；r 为奇数时，\(a\mapsto-a\) 保持奇偶类并使 F 变号，每个内和为零。因此所有这样的混合积分非负。重复标签、重复 charge 和常数 character 都被这个计算覆盖。

当 \(J\ge|\kappa|\) 时，两份 Hamiltonian 逐边写成
\[
 2J_eg_e(\theta)+2\kappa_eg_e(\phi)
 =(J_e+\kappa_e)(g_e(\theta)+g_e(\phi))
 +(J_e-\kappa_e)(g_e(\theta)-g_e(\phi)).
\]
指数展开的系数非负，有限图保证绝对收敛。插入目标 character 的和或差后，RAD6 逐项给正性；其实际归一化是
\[
 \mathcal Z_J\mathcal Z_\kappa
       \bigl(\langle f_q\rangle_J^{\rm clk}
             \mathbin\pm\langle f_q\rangle_\kappa^{\rm clk}\bigr).
\]
两个不同的正配分函数都保留，故得到规范化比较
\[
 |\langle f_q\rangle_\kappa^{\rm clk}|
 \le\langle f_q\rangle_J^{\rm clk}.
\tag{RAD7}
\]
没有用 \(\mathcal Z_J^2\) 替换混合分母。

对两份 Ising replica，
\[
 z_x=(\sigma_x+\tau_x)/2+i(\tau_x-\sigma_x)/2
\]
取遍四状态，且 \(2\operatorname{Re}(z_x\bar z_y)
=\sigma_x\sigma_y+\tau_x\tau_y\)。直接展开四个 z 的实部，独立性和零场给全加 charge 的期望
\[
 \langle\cos(\theta_1+\theta_2+\theta_3+\theta_4)\rangle_L^{\rm clk}
 =-\frac12\kappa_{4,L}(\sigma_1,\sigma_2,\sigma_3,\sigma_4).
\tag{RAD8}
\]
这是逐点 replica 恒等式，标签重合也成立。由 RAD7 得 \(|U_\kappa|\le-U_J\)，再以四个非负有限源逐项加权得 AD28 所需 \(Q_{J^{e,-}}\le Q_J\)。这没有采用 infinite signed Gibbs 唯一性、一般高阶 Ursell 单调性或任意增长插入和。

## 5. 实际删除降幅的消元和常数

记 \(E_e=\sigma_u\sigma_v\)、\(G_e=\langle E_e\rangle_J\)。任意 raw moment A 的有限归一化倾斜为
\[
 \langle A\rangle_{J+\lambda e}
 =\langle A\rangle_J+
   r\,\operatorname{Cov}_J(A,E_e),\qquad
 r=\frac{\tanh\lambda}{1+G_e\tanh\lambda}.
\tag{RAD9}
\]
因 \(r'(0)=1\)，代入零场四累积量的 raw-moment 公式后，恰得
\[
 Q(r)=Q(0)+r\,\partial_eQ_J+r^2 B_e,\quad
 B_e=\sum_{\{ij,kl\}}c_{ij}c_{kl},\quad
 c_{ij}=\operatorname{Cov}_J(M_iM_j,E_e)\ge0.
\tag{RAD10}
\]
线性项包括四点 raw moment 的导数和三个 pairing 的全部线性导数；二次项正号来自 Q 为负累积量。GKS 与非负源使各 \(c_{ij}\) 非负。

对 \(t=\tanh J_e>0\)，删除和反号坐标分别为
\[
 -p=-\frac{t}{1-tG_e},\qquad
 -R=-\frac{2t}{1+t^2-2tG_e},\qquad \gamma=p/R.
\]
铁磁 cavity 表达给 \(G_e\ge t\)，而有限参数使 \(G_e<1\)。因而 \(p,R>0\) 及 \(0<\gamma\le1/2\)。实际两点降幅为 \(d_eC_{ij}=p c_{ij}\)；消元时得到
\[
 \begin{aligned}
 Q_J-Q_{J^{e,0}}
 &=\gamma(Q_J-Q_{J^{e,-}})
   +\gamma(1-\gamma)R^2B_e\\
 &=\gamma(Q_J-Q_{J^{e,-}})
   +\frac{1-\gamma}{\gamma}
       \sum_{\{ij,kl\}}d_eC_{ij}d_eC_{kl}.
 \end{aligned}
\tag{RAD11}
\]
RAD7–RAD8 保证第一项非负，第二项系数至少一。这独立重建 AD28。\(J_e=0\) 时直接使用零降幅的不等式，不定义 \(\gamma\)；全过程不除以 \(Q_J\)，也包括 \(Q_J=0\) 的退化情况。

在每个当前非负背景依次删除不同边，左侧 Q 降幅望远镜求和，得到 AD29。四源相同时三个 pairing 一致，产生 AD30 的 \(1/3\)。所有源在整条顺序中固定；每个删除响应都属于该步背景。

另作一个不依赖作者枚举的等号校准：单边图取
\(M_1=M_2=\sigma_u\)、\(M_3=M_4=\sigma_v\)。此时
\[
 Q_J=2t^2,\quad Q_{J^{e,-}}=2t^2,\quad Q_{J^{e,0}}=0,\quad
 \sum_{\{ij,kl\}}d_eC_{ij}d_eC_{kl}=2t^2.
\tag{RAD12}
\]
其中 \(d_eC_{12}=d_eC_{34}=0\)，四个 crossing 响应均为 t。所以实际四源配对预算中的系数一可取等号。这个独立校准不需要主稿作额外最优性声称，也不说明四个相同源时 \(1/3\) 最优。

## 6. 删除顶点、孤立源与接受归一化

删除 L 的全部邻边后，如果仍保留原自旋空间，最终场是 \(H\setminus L\) 上的原限制源和独立的孤立自旋之和。独立累积量相加，而均匀单自旋有方差一、四阶累积量负二。因此
\[
 V_{\rm final}=V_{H\setminus L}+\sum_{x\in L}w_x^2,\qquad
 Q_{\rm final}=Q_{H\setminus L}+2\sum_{x\in L}w_x^4.
\tag{RAD13}
\]
这给 AD31–AD32，特别是不能把被删源的孤立四阶项丢掉。确定 L 的不等式可以在某个历史 law 下平均；这并不把自由 Ising 期望改成已条件于历史的自旋期望。

原完整 sourced-plus-vacuum 根分量的外部留下两份 vacuum 配分函数。固定根和 partner 后的完整连通 activity，连同外部的 \(Z_0(H\setminus K)^2\)，重建 PR3。源混合时 partner 中的 \(G_H(x,a)\) 消掉 sourced-current normalizer，仍用原 \(w_a\)。当 a=x 时奇偶源虽为空，含 x 的标记分量仍存在。

由有限 switching 重建 AI3 的
\[
 Q_H(z\in K)=F_z^2/V_H.
\]
故原 source 平均的接受质量损失满足
\[
 \begin{aligned}
 \delta_H
 &=\mathbb E_{Q_H}(V_H-V_{H\setminus K})/V_H\\
 &=\sum_x w_x^2F_x^2/V_H^2+
   \mathbb E_{Q_H}\sum_k d_kV(K)/V_H
 =\sum_x\nu(x)^2+
   \mathbb E_{Q_H}\sum_k d_kV(K)/V_H.
 \end{aligned}
\tag{RAD14}
\]
这核对 AD33 的原 source 对角项。平方预算控制 \(\sum_k(d_kV)^2\)，并没有无条件控制一步数可增长的 \(\sum_kd_kV\)；普通 Cauchy–Schwarz 会带来删除边数。两者之间不可跳步。

实际根对接受实验的第二分量仍按 \(Q_{H\setminus K}^y\) 抽样，并乘 \(F_y^{H\setminus K}/F_y\)。所以 AD34 是在同一个接受次概率下积分正确的确定上界，没有丢掉 \(W^2\) 或换成独立无权平均。

对源平均，接受第一边缘为
\[
 \mu^{\rm av}(dK)=Q_H(dK)V_{H\setminus K}/V_H\le Q_H(dK),
\]
第二边缘相同。低分支事件至少有一个分量小到可由 AI29 的指数矩控制，且 \(\Theta\le6\beta\min(|K|,|L|)\)。于是同一个边缘论证给 AD35；对 \(\rho\le D_\rho\nu\otimes\nu\) 的正条件核先作根混合比较，产生所写 \(D_\rho\)。

AI 的有限图低分支定理、临界耦合证书及 Simon 下界在本审查中作为已有、明确归属的输入复用。AI 主稿与独审全文已读，采用的度数递归和 Gaussian 分母重排另行核算；没有声称本次又重跑早先的 1024 阶回步证书或完整重审 FSS 原文。由已有 AI35 的 \(\|w_N\|_2^2/V_N\le C/N\)，固定热时间且 \(b_N(t_0)\) 有原正下界时，AD35 的实际后尾误差仍为 \(O(N^{-1})\)。

限序是固定实数 N,t 后先外部自由盒 \(M\to\infty\)，再源截断 \(S\to\infty\)，最后才是全部实 \(N\to\infty\)。确定不等式在每个有限实验成立，接受成本保留上极限；无需声称完整簇 disjoint 事件有无限体积极限，更没有定义无限配分函数商。

## 7. AD44 的同域平均与 AD45 的额外权

本节单独复核作者追加的两式。固定有限 D、同一个限制源、\(F_y^D>0\) 及不同端点 a,b。设 \(Q_D^{yc}\) 表示 partner 固定为 c 的增强根分量 law。先在 \(G_D(y,c)G_D(a,b)>0\) 的通道使用两条物理 sourced current，边界为 \(y\triangle c\) 与 \(a\triangle b\)。

在 \(y\not\leftrightarrow a\) 上，含 y 的完整 union 分量 L 包含 c 而避开 a,b。内部两电流的 activity 与增强实验相同；外部物理权为
\(Z_0(D\setminus L)Z_{ab}(D\setminus L)\)，增强权为 \(Z_0(D\setminus L)^2\)。连同全域 normalizer，恰得到
\[
 \mathbb P_D^{yc,ab}(y\not\leftrightarrow a)
 =\mathbb E_{Q_D^{yc}}
       \frac{G_{D\setminus L}(a,b)}{G_D(a,b)}.
\tag{RAD15}
\]
右边把被删 probe 端点的相关定为零。完整分量的外部权确是平方，这一点不能用未增强的路径 law 代替。

带索引四阶 switching 给
\[
 -\kappa_{4,D}(\sigma_y,\sigma_c,\sigma_a,\sigma_b)
 =2G_D(y,c)G_D(a,b)
       \mathbb P_D^{yc,ab}(y\leftrightarrow a).
\]
由 RAD15，按原 partner 权重 \(w_cG_D(y,c)/F_y^D\) 求和，得到
\[
 \mathbb E_{Q_D^y}[G_D(a,b)-G_{D\setminus L}(a,b)]
 =-\frac{\kappa_{4,D}(M_D,\sigma_y,\sigma_a,\sigma_b)}
          {2F_y^D},
\tag{RAD16}
\]
正是 AD44。分母是 \(2F_y^D\)，并无多余 \(G_D(a,b)\)、V 或 partition ratio。

重复的 y,c,a,b 不导致公式失效。例如 y=c 时，四累积量为 \(-2G_D(y,a)G_D(y,b)\)；若 y=a，连接事件必然，恒等式也逐项符合自旋平方等于一。限定 a≠b 必须保留，因为被删同点 probe 的孤立平方不是零。

若 \(G_D(a,b)=0\)，a,b 属于不同正耦合连通块，两点删域差为零；任意 c 项的四个变量存在独立块划分，联合四累积量也为零。若 \(G_D(y,c)=0\)，该 partner 权重为零，相关的 cumulant 同样由独立块分解为零。中间不定义零分母的 current law。主稿对这些通道的处理正确。

对 AD36 的最后一个插入点，\(E_m=H\setminus K\)，所以 \(\log(1+x)\le x\)、\(S_m^-\ge1\) 放大后，逐邻点对可以真正应用 RAD16。对先前的 \(E_i\)，第二分量的抽样域仍为最终 D，不能直接这样做。

令 \(A_i=K\cap E_i\)、\(D=E_i\setminus A_i\)。完整分量权重的商对任意确定删除集成立：
\[
 \frac{F_y^D}{F_y^{E_i}}Q_D^y(dL)
 =\mathbf1_{\{L\cap A_i=\varnothing\}}
      W_{E_i}(A_i,L)^2 Q_{E_i}^y(dL).
\tag{RAD17}
\]
证明只比较同一个 L 的内部 activity 和外部两个 vacuum 权；\(A_i\) 本身无需是随机 current 分量。乘 \(F_y^{E_i}/F_y^H\)，并对确定函数 \(\Delta_i^L(a,b)\) 积分，即得 AD45。删根或势为零的通道作为零次概率处理，不能先定义不存在的归一化 law 再乘零。

所以 AD45 不是一个背景单调性结论。右侧的 \(W_{E_i}(A_i,L)^2\) 是精确的 change of measure；若删除它，就改变了第二分量 law。AD44 的四阶表达只处理未加这个新权的同域平均。主稿已准确保留额外相互作用权的递归可积性问题。

## 8. 森林、圈和域比较失败的核算

森林的高温偶子图只有空图，故 \(Z_0(H)=\prod_e\cosh J_e\)。直接约分得到 AD37；从逐点式看，移走一个顶点后，其不同邻点位于不同树分量，所有非空邻点偶矩和 pair loss 都为零。这证实新确定上界在森林上精确。

同耦合单圈的偶子图只有空圈与全圈。非相邻单点 K,L 各自删除后均为森林，而四个配分函数的 cosh 因子相消，所以 \(W=1+t^\ell\)。这是 AD38 的任意 \(\ell\ge4\) 解析校准；有限参数计算不替代长圈公式。

对 diamond，积分 k,l 各给边界消息 \(1+a_0\sigma_a\sigma_b\)，其中 \(a_0=t^2\)。仅有 ab 边的 U 域满足 \(\mathbb E_U\sigma_a\sigma_b=m\)，因此
\[
 W=\frac{1+2a_0m+a_0^2}{(1+a_0m)^2}
   =1+\frac{a_0^2(1-m^2)}{(1+a_0m)^2}.
\tag{RAD18}
\]
给定 a,b 时 k,l 条件独立，条件互信息为零；有限 \(m<1\) 时上式严格大于一。一般无 KL 边时，直接积分也给 \(W=\mathbb E_U(A_KA_L)/(\mathbb E_UA_K\,\mathbb E_UA_L)\)。m=0 时单个偶通道均值零，乘积的 \(a_0^2\) 仍存在，不能预先丢弃。

逐项微分得
\[
 \frac{dW}{dm}=-\frac{2a_0^2(m+a_0)}{(1+a_0m)^3}<0.
\]
而 E={a,b,l} 删除 l 的 pair loss 是
\(a_0(1-m^2)/(1+a_0m)\)，也严格递减。把 ab 边换成同耦合的 a–v–b 路径即 m=t²，得到域增加而 loss 减少的真实四圈图。反向例子从 l–b 加孤立 a 出发，再加入 a–v–l 路径，loss 从零增加到 \(t^3\)。两图都可嵌入立方格点，说明两种方向的通用删域差单调性都不存在。

两个相邻的边长 \(\ell\ge2\) 立方体，其每个内部顶点至少有三条诱导邻边，跨界边有 \(\ell^2\) 条。RAD4 的非负余项给 \(\log W\ge\ell^2\log\cosh\beta\)。原 Gaussian 源处处正；选 partner 等于根、内部 spanning tree 上取正偶 current、跨分量边取零，确给这类完整分量记录正概率。因此高分支标签不保证逐记录小成本。其概率可极小，该例子没有给接受平均 J 的大尺度下界。

## 9. 作者有限检查与最终认证边界

完整阅读了作者的 accepted_domain_check.py 共 243 行及报告共 75 行。本审查没有再次运行该脚本，也不将作者运行改称为独立复核。证明审查和上文的单边、森林、圈、diamond 手算是本复核者另行完成的。

脚本在 \(t=1/5\) 用整数高温 numerator 与 Fraction 算术。五顶点全图族有 \(2^{10}=1024\) 张图，有序嵌套对数为 \(3^{10}=59049\)，每对有 16 个偶支持，故 944784 个偶矩检查数一致。Walsh–Hadamard 变换重构概率差；其绝对和除以 \(2^{n+1}\) 给 TV，脚本中的 \(1/2\) 常数断言正确。局部插入和望远镜部分使用偶子图多项式，单边 cosh 因子按解析式单独约分，未把其遗漏误当成完整 Z。报告所称 61 个长圈检查是已知闭式的有理式计算，不是独立枚举 64 顶点全图。

审查发现的 AD28 排版错误是删除式中两项之间缺加号。作者已修复，最终 RAD11 与主稿 AD28 完全一致；随后追加的 AD44–AD45 也完整审过。源表将发现、修复、最终指纹和未决事项分开登记。作者源表的 root AGENTS 远端与本地字节差异也已如实区分。

未批准以下扩张：

1. 将不同插入域的两点损失当作一条共同背景删除链，以 AD29 直接求和；
2. 将 AD36 的 \(Q_{H\setminus K}^y\) 换成 \(Q_{E_i}^y\)，却不保留 RAD17 的 \(W^2\)；
3. 将局部邻点 probe 或四个固定源在删边期间随意改成原四份 Gaussian 源；
4. 从单项系数小、低分支成本小或高分支记录存在，推断原高分支接受总成本小；
5. 从平方降幅预算跳到一步数增长的总降幅预算；
6. 从同域四阶恒等式或形式上的严格正差条件，声称 \(\liminf\delta_N>0\)。

可以继续使用的接口已具体到真实有限模型：局部偶消息、实际两点删域损失、同域原混合四累积量，以及跨域所需的精确额外相互作用权。下一项需要证明的是这些量在原同源接受历史下的共同预算；本审查没有把该估计当作已经闭合。

