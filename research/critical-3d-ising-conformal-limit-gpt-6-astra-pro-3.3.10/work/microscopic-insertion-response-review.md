# 非作者审查：微观插入、条件场耦合与居中偶通道

Ising 3.3.10，第十一批，2026-10-09 UTC。  
审阅者：/root/sct_kernel；主稿作者：/root/micro_insertion。  
研究基线：3f4424e14234e47fa5fc8c49252d5959a7e515cd。

**结论：批准 [microscopic-insertion-response.md](microscopic-insertion-response.md)
的完整 MI1--MI37 及全部未编号段落。未发现需要修正的数学错误。**
审查对象准确为 Git blob
8e1a1b3d2e26ff08acb59f3f2774b0b30c66a7f4，
29965 字节、796 行。写本审查前再次核对，正文仍为这一冻结版本。
后续作者状态更新应另留最终 blob，不改变本次审查范围。

批准范围是：原 mesh 上、原 M0 前提下、确定性有限向下耦合自由态的
有限 pinning 全场 W1 界；保留实际记录边缘律的乘积耦合；居中偶局部
插入的两附件多项式与特征函数界；任意强、固定有限支撑局部重权的
对应结论；以及必须保留实际局部均值的删六键例子。
不批准 M0 本身、raw stress 体积和的消失、current 历史的未证条件律、
共同非零 Ward 幅度、或完整共形标度极限。

## 1. 全文读取与直接来源

审阅者在本批开始时完整读 AGENTS.md、ENTRY.md、input/problem.md
和 input/README.md；没有打开 AGENTS2.md。此次 MI 审查完整读了
其 796 行正文，包括所有来源、失败记录和极限限定；不是依据摘要
或作者结论标签作判断。

| 直接来源 | 本次实际范围 | 核对的 Git blob |
|---|---|---|
| deletion-stability-response.md | 完整 DS1--DS35 及全部正文。重点独立核对 DS5--DS9 的原态支配、DS22--DS23 的固定矩比较，以及 DS24--DS30 的固定 Hilbert 空间、绝对尾和强 Schwartz-dual 包含 | 385dd89ce08b8d9b6d0e52e757bdeb5e6dc7e353 |
| moment-transfer.md | 完整 M1--M18 及全部正文。重建有限 labeled-current recursion、重合标签配对、复/绝对源矩及小 mesh 平台转移 | 7bb8d3ce97680dc8e090ef863e077c9bf85d811e |
| ward-matching-response.md | 完整第 1 节 WM2--WM8；原 mesh 平移盒多重性和单点附件常数。其他节不作为本次 MI 新输入 | e1ae97ef5265ca174a2da040232b3f767c233050 |
| current-fusion-response.md | 完整第 4 节 CF19--CF24；实际 plaquette D、star D 与 R，以及 scalar/双通道恢复规则。未把其余 current 估计作为本次 MI 证明的前提 | bd902462ce68d91e63f4829f3084a753d159d99c |

另外亲自打开 Aizenman--Duminil-Copin 的
[作者 PDF](https://www.ihes.fr/~duminil/publi/20194dising.pdf)，
核对封面日期 **18 June 2020**，完整读 §§2.1--2.2。
其中 (2.6) 给一般 finite switching，(2.7) 给 source-allocation 比。
MI17--MI18 使用的是该有限代数结构，并在正文提供独立 labeled-copy
证明。没有采用该论文的四维衰减、triviality、或无穷 current 事件
连续性结果；论文正文对后者另有条件说明，MI 的证明不经过那个步骤。
网页提取中出现的其他章节只属邻近内容，不计作采用或完整阅读。

metric-field-response.md 在 MI 中只用于历史范围比较，不是 MI1--MI37
的数学前提，此次未重新读取。未因本次审查重跑旧 checker 或添加
只复述公式的数值试验。

## 2. 原 mesh 的附件预算及固定 Hilbert 空间

MI1 与 WM2 是同一个已明列但未证明的平台 bump 二矩前提。
一般非负非零 bump 只在 M18 所允许的充分小原网格上转到它；
主稿没有把 \(a\) 改为 \(a/r\)，也没有向稀疏 mesh 集合外插值。

WM3--WM5 的多重性确实是
\(\prod_i(2N+1-|u_i-w_i|)\ge(N+1)^3\ge a^{-3}\)。
因此原二点函数在任意平移物理单位盒中的质量至多
\(\mathfrak M a^3/b_a^2\)，常数在 MI3 的记法下可准确取所列值。
向下 K 的二点函数逐对由原 G 支配；这里只把平移不变性用于原 G，
没有用于通常不平移不变的 \(\mu_K\)。

第二种附件界
\[
|b_a|\sum_xG_K(u,x)|f(ax)|
\le \sqrt{\mathfrak M}\mathcal W(|f|)
\]
是实际 \(\sigma_u\) 与包络场的 Cauchy--Schwarz，因为
\(\|\sigma_u\|_2=1\)。余下外腿二点矩、全部固定高阶矩也都可由
非负源相关及原 G 支配支付。三个不同用途的 MI3 界没有混用：
选中的附件用 \(\mathfrak M q_a\)，未选中的附件只用
\(\sqrt{\mathfrak M}\)。

DS24 的空间是带增长权的 \(H^2\) 完备化；局部 cutoff 后的
三维 \(H^2\) 点估计给
\(\|\delta_z\|_{\mathbb H^*}\le
C(1+|z|^2)^{-m_0/2}\)。
\(m_0>3\) 使其 cube envelope 可和。故每个固定 a 的场在该同一个
\(\mathbb H^*\) 中一致绝对收敛，并且是 product spin space 到
\(\mathbb H^*\) 的连续映射。DS29 还准确证明了
\(\mathbb H^*\to\mathcal S'\) 对强 Schwartz-dual 拓扑连续且单射。
MI 的 whole-field W1 成本因而是实质的随机元素距离。

## 3. 全加 pinning 的系数一磁化界

对 \(x\notin S\)，展开
\(\prod_{z\in S}(1+\sigma_z)\) 并用零场 parity，得到 MI6 的奇子集
分子与偶子集分母。各个偶自旋矩非负，分母含空集项一。

对分子的每个奇 A，M12 在 distinguished spin x 上给
\[
\nu(\sigma_x\sigma_A)
\le\sum_{z\in A}G_\nu(x,z)
                     \nu(\sigma_{A\setminus\{z\}}).
\]
固定 z 后，\(A\setminus\{z\}\) 恰遍历 \(S\setminus\{z\}\) 的偶子集，
它们只是原正分母的一个子和。因此同一个分母准确消去，留下
\(\sum_{z\in S}G_\nu(x,z)\)。与磁化的界一相交，得 MI8。
这个论证没有隐藏 \(1/\nu(\sigma_S=+)\)，也没有留下
随 \(|S|\) 指数增长的常数。\(x\in S\) 时用 \(G(x,x)=1\)
直接核对；全负 pinning 由实际全局 spin flip 给相反磁化。

MI9 的每个条件热浴概率随其邻居单调。共同 update site 与共同
uniform number 因而保持 all-minus、任意 eta、all-plus 三者的序。
固定有限 S 时同时耦合所有 \(2^{|S|}\) 个模式仍是有限状态问题；
有限耦合使每个未钉住自旋的转移概率严格介于零和一，边缘 stationary
law 唯一。取共同耦合的 stationary 极限得到正确所有边缘，不需任何
无穷体积 mixing-rate。

在这一个共同耦合中
\[
|\sigma_x^\eta-\sigma_x^{\eta'}|
\le\sigma_x^+-\sigma_x^-.
\]
取期望准确为 \(2m^{S,+}(x)\)，证明 MI10 的系数二。
它不要求任意 eta、eta' 本身可按全序比较。
零边耦合使部分更新概率成为 \(1/2\)，不破坏这些步骤。

## 4. 条件场、实际记录与乘积边缘

对每点向量 \(b_a\delta_{ax}\) 用三角不等式，再用 MI10，得到
\[
E\|\Phi_a^\eta-\Phi_a^{\eta'}\|_{\mathbb H^*}
\le 2|b_a|\sum_x\rho_{\mathbb H}(ax)
          \min\{1,\sum_{z\in S}G_K(x,z)\}.
\]
这正是 MI11。按 **实际未条件态的模式概率** 混合第二个 pattern，
第二个 spin 边缘就是 \(\mu_K\)；第一个边缘对每种混合项都保持
\(\mu_K(\cdot\mid\sigma_S=\eta)\)。因此得到 MI12，数值成本仍不含
pattern probability 的倒数。

这里确需把有限 box 的条件态传到指定无穷态。主稿单独支付了这一步：
六个邻居的总场绝对值至多 \(6\beta\)，所以每个单点条件概率至少
\(p_\beta=(1+e^{12\beta})^{-1}\)。逐点链式条件化后，
每个模式概率至少 \(p_\beta^{|S|}\)，统一于 containing free box。
这只在 **固定 a、固定有限 S** 时保证条件边缘的极限，不被放入
MI12 的 attachment cost。即使 S 随 a 增长，两个用途也未混淆。

将 box 外自旋暂固定以嵌入紧 product space，取 joint 子极限后，
两个边缘分别是准确条件态和未条件态。固定 a 的
\(|b_a|\sum_x\rho_{\mathbb H}(ax)\) 尾一致可和，使场范数差可由
柱函数一致逼近。此处不需要无穷 FK 簇着色，也没有交换 thermodynamic
limit 与 mesh limit。

再按实际 eta law 混合上述 conditional coupling，第一对坐标为
真实 \((\sigma_S,\Phi_a)\)。由于对每个 eta，第二个场坐标都具有
相同的 \(\mu_K\) field law，第二对坐标是准确的乘积边缘。
MI13 的记录坐标本身完全保持，MI14--MI15 则是对这个耦合直接用
Lipschitz 不等式；不是只比较两个场边缘后猜测记录独立。

任意非负、归一化、S 可测的 r 只是重新混合这些准确条件态。
因此 MI16 可直接平均，常数不依赖 \(\|r\|_\infty\) 或重权事件概率。
这包括 hard conditioning，但不声称微观 TV 小。

## 5. Allocation 恒等式、失败事件及重合标签

对固定总多重图 N，把每个 edge copy 加标签。一个二色分配是
二元向量，取红色 boundary 是二元线性映射。每个可达 boundary 的
preimage 都是同一个 kernel 的 coset，所以有同样大小。
可达条件正是每个 N 分量中有偶数个所需 boundary 顶点；
各分量内配对后切换路径即给充分性。

当 \(\partial N=A\triangle B\) 时，红 boundary A 可达等价于
红 boundary B 可达，因为切换全部 edge copies 改变 boundary
\(\partial N\)。同一 N 下每种 labeled coloring 的权重为 w(N)，
其二项式计数恢复 \(w(n)w(m)\)。这完整重建 MI17。
K=0 的边只贡献零 occupation，重叠 A、B 通过对称差处理；
没有除以可能为零的有源 Z。

减去 MI17 后，MI18 的 covariance 是 allocation **失败** 的非负
current 和。若某分量含奇数个 B，则它含奇数个 A，因为其中
\(\partial N=A\triangle B\) 的顶点数必须为偶数。故该分量连接一个
u in A 和一个 v in B。将失败事件并入这些 connection 的并集，
再使用有限 switching，得到 MI19。

重点检查了 \(u=v\) 和外部标签重复两种情况。若 u=v，连接为长度零；
不需调用仅写为不同端点的 M11：去掉两个相同标签不改变 parity set，
\(G(u,u)=1\)，该项准确是原 source-C moment。若某外部位置在列表中
重复，则 B 只保留奇次出现的位置，而对完整列表求和只扩大上界。
去掉被选中的那个 occurrence 正确异或一次该位置。
因此端点碰撞、局部/外部相交和重复外部源都没有被排除。

例如取零耦合图与相同的两点局部/外部列表，covariance 仍可非零，
而相关的并集可由 \(u=v\) 的项支付。MI19 没有误将这种情况当作
两条非零长度路径。整条证明使用有标签配对而非互异空间点配对。

## 6. 第二附件和多项式常数

MI19 的第一项已选择一个 local--external attachment。剩下
\(k-1\) 个局部标签与 \(n-1\) 个外部标签都是奇数；任意完整配对
必含至少一个额外 cross pair。选定其中一个来精确支付，不需再对
所有选择乘一个计数因子。

两条选中的 cross pair 各给 \(\mathfrak M q_a\)。若余下有 t 条
cross pair、e 条 external--external pair，则
\(t+2e=n-2\)。它们分别给
\(\mathfrak M^{t/2}\)、\(\mathfrak M^e\)，所以总幂准确为
\[
2+t/2+e=(n+2)/2.
\]
每个外部源权只用一次，所有 local--local 相关由一支配。
首个 local 和 external 标签有 kn 个选择；余下
\(k+n-2\) 个标签有 \((k+n-3)!!\) 个配对。
故 MI20 的
\[
kn(k+n-3)!!\,\mathfrak M^{(n+2)/2}q_a^2
\prod_j\mathcal W(|f_j|)
\]
及其常数均准确。重合位置不会改变标签计数，也不取消剩余两组的
奇偶性；source sum 中相等位置对应的项仍在同一 attachment sum 内。

当 k、n 均奇时，普通完整配对已有至少一条 cross pair；
同样的计数给 MI21 的 \((k+n-1)!!\) 和
\(\mathfrak M^{(n+1)/2}q_a\)。相反 parity 精确为零。
这没有引入一般高阶 connected correlation 的未知树图上界。

MI22 是均匀 counting measure 下的 Walsh 代数展开；
Parseval 加 Cauchy--Schwarz 给
\(\sum_A|\widehat h(A)|\le2^{|S|/2}\|h\|_\infty\)。
真实 Ising 记录并不独立。偶 h 只含偶单项式，空项从 covariance
准确消去，于是 MI23 正确。其常数依赖固定的 s 和 n；
MI12 的线性 \(|S|\) 成本没有被错误转移给增长 Walsh degree。

有限 box 与有限 source truncation 的界均受原无穷态 G 支配。
固定 a 的 Schwartz 源和一致绝对收敛，足以通过边界极限；
不要求 MI18 中非局部 current 失败事件本身具有无穷体積极限。

## 7. 特征函数求和及真实 companion 系数

将 \(k=2\ell,n=2m\) 代入 MI20，独立算得
\[
\frac{(2\ell+2m-3)!!}{(2m)!}
=\frac{1}{2^m m!}
\prod_{j=0}^{\ell-2}(2m+2j+1).
\]
与 \(4\ell m\) 以及
\(z=t^2\mathfrak M\mathcal W(|f|)^2/2\) 合并，正是 MI25。
系数是 m 的固定多项式，故该绝对级数对所有固定 z 收敛。
原态配对定理还支付实场的指数矩；固定 a 时也可直接用确定性场上界
交换 Taylor 和期望。

对 \(\ell=1\)，Poisson 一阶矩给 \(P_1(z)=4z\)。
对 \(\ell=2\)，系数
\(8m(2m+1)=16m^2+8m\)，用
\(E m=z\)、\(E m^2=z^2+z\) 得
\(P_2(z)=16z^2+24z\)。因此 MI26--MI27 没有常数丢失。

CF22 的 \(R_{ij}=D_{ij}H_{ij}/2\) 展开后，四个二次单项式和四个
四次单项式的系数绝对值均为 \(1/2\)，支撑确为中心加四个邻点。
改变中心自旋可单独翻转 R 而不改变 D，二者仍是独立局部记录。
当 D 非零时 \(|D|=2, |H|=2\)，所以 \(|R|\le2\)。
这给 MI31 的
\[
2P_1(z)+2P_2(z)=32z^2+56z.
\]
shear D 和 diagonal D 各含两个二次单项式，故 MI30 为
\(2P_1(z)=8z\)。全部常数与真实多项式完全一致。

原态以及各自对应的四键删除态，确实有交换正负对角或交换两轴的
实际格点对称，使 D、diagonal D、R 的均值分别为零。
一般下降 K 没有该对称，主稿没有沿用原均值。
CF 的 scalar shear 恢复和 \((D,R)\) 双曲混合规则仍保留，未被
这些弱源界替换为未知的共同宏观幅度。

## 8. 改变律、任意强局部重权与删六键 witness

在两个实际下降态分别用 MI23 后，恒等式
\[
\mu_Kh\,\mu_KF-\mu_Lh\,\mu_LF
=(\mu_Kh-\mu_Lh)\mu_LF
 +\mu_Kh(\mu_KF-\mu_LF)
\]
正是 MI32 的两项。DS23 支付第二项的固定场矩差；居中形式 MI34
则由两个各自居中的 \(O(q_a^2)\) 直接相减，确实不必含 defect dose。
它不是保留两个不同微观记录边缘的额外耦合结论。

六键例子使用原 NN 图。删除 plaquette 顶点 0 的全部六条入射键，
该点是独立对称自旋，因此 \(\mu_K(\sigma_0\sigma_3)=0\)。
边 \(1-3\) 与 \(3-2\) 都不入射 0，保留原耦合 beta。
删除其他边只会降低这两个端点的相关；两边自由路径的相关为
\((\tanh\beta)^2\)。故 MI35 的
\(\mu_KD\ge(\tanh\beta)^2>0\) 正确，而原态 \(\mu D=0\)。
局部均值可以改变一个固定正量，不与场律稳定性矛盾。

对任意非负归一化 S-density，
\(\mu_K(\eta)r(\eta)\le1\) 和前述 finite energy 给
\(\|r\|_\infty\le p_\beta^{-|S|}\)。
因此固定 \(|S|\le s\) 的所有归一化局部势，包括任意强和 hard
constraint，都有统一的 Walsh 常数；这里允许常数依赖 s、beta。
若 r 为偶，MI23 和 MI27 给 MI36 及其 characteristic 版本；
奇场矩由 reweighted state 的 spin-flip 对称性为零。
非偶重权的奇矩只有 MI21 的 \(q_a\) 率。

主稿明确在铁磁下降基态上作准确有限 density 展开。它没有断言
任意局部重权后仍是铁磁或仍满足 \(G_\nu\le G\)，所以允许局部势
含非铁磁相互作用这一范围是合法的。

## 9. 极限范围和审查处置

在题定幂下 \(q_a=c^{-1}a^\Delta\)。MI12--MI16 的全场距离与保留
记录的乘积耦合都在 \(|S_a|a^\Delta\to0\) 时趋零。
如果记录与场的边缘律沿共同 mesh 序列确有极限，joint law 的
乘积结论可由 MI14 对 bounded record test 与有限 field
characteristics 取极限，再用边缘紧性识别。谈论增长记录的边缘
收敛时当然是在一个已选定的共同记录空间中；该条件不构造记录或场
自身的极限。

固定有限偶插入的更强率 \(q_a^2=a^{2\Delta}/c^2\) 不够支付
\(O(a^{-3})\) 个 raw stress center 的绝对和；MI37 的负幂
\(a^{2\Delta-3}\) 正确保留。因此没有从局部 decorrelation 推出
应力是零算符、没有删除必要的角向响应、也没有把 field W1 小
变成微观插入在所有函数类上的连续性。

这项工作关闭了前批 DS 未覆盖的一个具体接口：保留一个真实有限
spin record 时，先用 pinning 得条件场耦合；对居中偶记录另用
allocation 失败式得到两次附件。它没有把 current-selected graph
假作下降自由态，也没有把当前局部均值当作原态均值。
这些边界在主稿和本审查中一致。

无需数学修订。作者可在完整读回本审查后更新主稿状态和 handoff。
审阅者没有修改作者主稿、导航、总来源账、其他 unit 或共享规则，
没有提交，也没有发布论坛信息。Root 分配的重点问题在审查开始时
已知；本次为完整非作者复核，不称作 blind review。
