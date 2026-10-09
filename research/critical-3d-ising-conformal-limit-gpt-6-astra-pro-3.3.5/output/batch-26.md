# 第二十六批：完整星图后验预算与任意非负观测速率

2026-10-09 UTC。Unit **Ising 3.3.5**。接续已实际发表并完整回读的第二十五批 **eeeeef26595647ea2fd6322d13f3ef4658443740**。原目标仍是 [input/problem.md](../input/problem.md) 的三维临界 Ising 非高斯共形全标度极限，**尚未解决**。

本批完成一个明确有限图族的正时间预算：任意有限铁磁星图、任意非负线性源、任意有限非负观测速率，包含正速率观测中心。完整后验四阶张量平方由同一个零场完整张量支付，常数不依赖顶点数、耦合、源、速率或外场。该定理在所有实外场逐点成立，因而也在真实 Gaussian 输出律下成立。它不替换原三维格点。

两份相连证明合为一个自然研究批次：[共同叶率主稿 ST](../work/posterior-star-budget.md) / [独审](../work/review-posterior-star-budget.md) 保留较小常数1030；[任意速率主稿 SW](../work/posterior-weighted-star-budget.md) / [独审](../work/review-posterior-weighted-star-budget.md) 给更广范围的4024。SW作者缓存沿用开发时的“batch27”标题；本次按同一星图研究包发表，保留作者编号与全部数学叙述，仅作第7节明列的编码修复，在source中明确映射。这不是新增unit或多记一批成果。

## 1. 本次闭合的实际量

物理中心为 \(\sigma_0\)，叶子为 \(\sigma_1,\ldots,\sigma_n\)，零场律为
\[
 \mu_0(\sigma)\propto
 \exp\left\{\sum_{i=1}^nJ_i\sigma_0\sigma_i\right\},
 \qquad 0\le J_i<\infty .
\]
取任意非负源 \(X=\sum_{i=0}^na_i\sigma_i\)、任意有限非负速率 \(q_i\)，并定义
\[
 \mathcal T_q(h)=\sum_{i,j,k=0}^nq_iq_jq_k
       |\kappa_{4,h}(X,\sigma_i,\sigma_j,\sigma_k)|^2 .
 \tag{B26.1}
\]
所有有序三元组均保留，包括三个相同、恰有两个相同、三个互异，以及中心的各种出现。零速率就是不观测该物理坐标，不改变源或先验。

SW4证明
\[
 \boxed{\quad \mathcal T_q(h)\le4024\,\mathcal T_q(0)
          \quad\text{对每个实外场 }h.\quad}
 \tag{B26.2}
\]
令 \(s_i=\sqrt{q_i}\sigma_i\)，观察 \(Y_i(u)=\sqrt u\,s_i+Z_i\)。保留归一化 Bayes 似然后，后验正是同一星图及同一耦合，带场
\[
 h_i=\sqrt{uq_i}\,Y_i(u)
     =uq_i\sigma_i+\sqrt{uq_i}\,Z_i .
\]
因此场来自真实自旋加噪声输出。取原 \(V=E_0X^2>0\)，
\[
 J_3=\frac{\mathcal T_q(0)}{6V},\qquad
 \mathcal Q_4(u)=\frac1{6V}E\mathcal T_q(h(Y(u))),
\]
得到
\[
 \boxed{\quad \mathcal Q_4(u)\le4024\,J_3
         \quad\text{对所有有限 }u\ge0.\quad}
 \tag{B26.3}
\]
这条预算本身不需要 \(\rho\le1\)、源适配或小时间假设。后续将它转换成响应估计时，才按相应转换定理保留所需的曲率与源条件。

## 2. 精确分区函数同时包含中心和所有源项

设 \(r_i=\tanh J_i\)（真实叶子），并把物理中心记成
\[
 r_0=1,\quad v_0(h_0)=h_0,\quad g_0=0,\quad p_0=v_0'=1 .
\]
这只是统一指标的记号。没有增加一条边、复制中心自旋或增加第二次观测。

对叶子令
\[
 \alpha_i=\tanh h_i,\quad
 v_i(h_i)=\operatorname{arctanh}(r_i\alpha_i),\quad
 g_i(h_i)=\log\cosh h_i+\tfrac12\log(1-r_i^2\alpha_i^2).
\]
直接先求和叶子再求和中心，得到
\[
 \log Z=C_J+\sum_{i=0}^ng_i(h_i)+\log\cosh H,\qquad
 H=\sum_{i=0}^nv_i(h_i).
 \tag{B26.4}
\]
写 \(p_i=v_i'\)、\(z=\tanh H\)、\(c=\sum_i a_ir_i\)、\(C(h)=\sum_i a_ip_i\)。对物理源方向 \(\sum_i a_i\partial_{h_i}\) 求导，均值恰为
\[
 E_hX=\sum_i a_ig_i'(h_i)+C(h)z .
\]
全部实场上一致有 \(0\le p_i\le r_i\)、\(|p_i'|\le2r_i\)、\(|p_i''|\le8r_i\)、\(0\le C(h)\le c\)。叶子的证明使用
\[
 p_i(h_i)=\frac{\sinh(2J_i)}{\cosh(2h_i)+\cosh(2J_i)}
\]
及其对数导数；零耦合单独直接处理。中心 \(p_0'=p_0''=0\) 也直接满足这些界，未使用一个虚构的 \(J_0\)。

若 \(B_m\) 是后验二元中心的第 \(m\) 阶累积量，则
\[
 B_2=1-z^2,\quad B_3=-2z(1-z^2),\quad
 B_4=-2(1-z^2)(1-3z^2).
\]
只使用 \(0\le B_2\le1\)、\(|B_3|,|B_4|\le2\)，不强加混合场的四阶符号。

## 3. 初始完整张量精确分成三类

原源协方差为
\[
 F_i=E_0[X\sigma_i]
 =a_i+r_i\sum_{j\ne i}a_jr_j
 =cr_i+a_i(1-r_i^2).
\]
因此 \(F_0=c\)、\(F_i\ge cr_i\)、\(F_i\ge a_i\)。条件于中心的叶子独立性还直接证明所有实场的
\[
 0\le\operatorname{Cov}_h(X,\sigma_i)\le F_i .
\]
这里无需把一般外场协方差定理作为新前提。

对任一物理二元坐标，
\[
 \kappa_{4,h}(X,\sigma_i,\sigma_i,\sigma_i)
 =(6m_i^2-2)\operatorname{Cov}_h(X,\sigma_i),
 \qquad m_i=E_h\sigma_i .
\]
于是对角平方和至多 \(16D\)，其中 \(D=\sum_iq_i^3F_i^2\)。在零场，完整三类条目恰为
\[
 U_{iii}(0)=-2F_i,\quad
 U_{iij}(0)=-2F_ir_ir_j\ (i\ne j),\quad
 U_{ijk}(0)=-2cr_ir_jr_k\ (i,j,k\text{互异}).
\]
中间项的 \(F_i\) 对应重复指标。记 \(x_i=q_ir_i^2\)、
\(S_3=\sum_{i,j,k\ {\rm distinct}}x_ix_jx_k\)，便有
\[
 \boxed{\quad
 \mathcal T_q(0)=4D+
 12\sum_{i\ne j}q_i^2q_jF_i^2r_i^2r_j^2+
 4c^2S_3 .
 \quad}
 \tag{B26.5}
\]
系数12是平方因子4乘唯一指标的三个位置；互异和本身已经包含六个排列。中心在所有公式中保持同一个物理指标。

## 4. 不等速率的三笔不同费用全部有来源

置
\[
 K_1=\sum_i x_i,\quad K_2=\sum_iq_ix_i,\quad
 K_3=\sum_iq_i^2x_i,\qquad
 A_m=\sum_i a_i^2r_i^2q_i^m,\quad B=c^2S_3 .
\]
\(A_0\) 明确定义为 \(\sum_i a_i^2r_i^2\)。源非负和上节的两种协方差下界给
\[
 A_0\le c^2,\qquad D\ge c^2K_3,\qquad D\ge A_3 .
\]
利用 \(x_i\le q_i\)、\(K_2^2\le K_1K_3\)，分 \(K_2\ge K_1^2/4\) 与其补集，得到
\[
 K_1K_2\le4K_3+S_3,\qquad
 K_1^3\le12K_3+4S_3 .
 \tag{B26.6}
\]
第二个情形使用准确展开
\(S_3=K_1^3-3K_1\sum x_i^2+2\sum x_i^3\)；\(K_1=0\) 直接处理。

接着 Hölder 给 \(A_1\le A_3^{1/3}c^{4/3}\)、
\(A_2\le A_3^{2/3}c^{2/3}\)。加权算术几何平均及(B26.6)逐项支付
\[
 \begin{split}
 A_1K_1^2&\le\tfrac{25}{3}D+\tfrac83B,\\
 A_2K_1&\le\tfrac{14}{3}D+\tfrac43B,\\
 A_1K_2&\le\tfrac{17}{6}D+\tfrac23B,\\
 c^2K_1K_2&\le4D+B .
 \end{split}
 \tag{B26.7}
\]
第三笔来自
\(A_1K_2\le\sqrt{(A_2K_1)(c^2K_3)}\)。这些是不等速率下不同的源项，不能交换指标后当作同一加权和。

对三个互异指标，精确源微分为
\[
 U_{ijk}=Cp_ip_jp_kB_4+
 B_3(a_ip_i'p_jp_k+a_jp_j'p_ip_k+a_kp_k'p_ip_j).
\]
对 \(i,i,j\)，则为
\[
 \begin{split}
 U_{iij}={}&C(p_i'p_jB_3+p_i^2p_jB_4)\\
 &+a_i(p_i''p_jB_2+2p_ip_i'p_jB_3)\\
 &+a_j(p_i'p_j'B_2+p_i^2p_j'B_3).
 \end{split}
\]
这里中心源、其他叶子源、重复叶子源和唯一叶子源全部出现。中心指标只令它自己的系数导数为零，其他保留项仍在。

完整平方和因此至多
\[
 16D+8B+288A_1K_1^2+324c^2K_1K_2
             +2304A_2K_1+576A_1K_2 .
\]
使用(B26.7)后，
\[
 \boxed{\quad
 \mathcal T_q(h)\le16096D+4556B
 \le4024(4D+4B)\le4024\mathcal T_q(0).
 \quad}
 \tag{B26.8}
\]
初始两等类预算甚至不必用于最后比较。所有可能随顶点数和速率增长的费用已进入明示的初始项；没有留下隐藏维数或trace因子。

## 5. 共同叶率的1030，以及有限适配族的响应结论

ST给出一个常数更小的特例：只观测叶子，所有叶率相同，中心可以进入源，逐点外场允许任意中心场。去掉统一的 \(q^3\) 后，记 \(k=\sum_{\rm leaves}r_i^2\)。其完整三类上界为
\[
 \mathcal T(h)\le16D+612c^2k^2+2880c^2k+8c^2S_3.
\]
由 \(k^2\le2k+S_3\)、\(D\ge c^2k\)，得到
\[
 \mathcal T(h)\le4120D+620c^2S_3\le1030\mathcal T(0).
\]
常数1030仅用于ST的共同叶率范围；SW允许任意率和中心观测时使用4024。两者均未声称最优。

例如，对任意非零非负星图源取
\[
 \lambda_*=\max_iF_i,\qquad q_i=a_i/\lambda_* .
 \tag{B26.9}
\]
则 \(q_iF_i\le a_i\)。在正源坐标上，用向量 \(\sqrt a\) 的Schur检验给
\((A\sqrt a)_i=\sqrt{a_i}F_i/\lambda_*\le\sqrt{a_i}\)，故 \(\rho\le1\)；零源坐标有零率、零行。这允许不等叶率及正率中心，仍是有限星图的源规范，并非三维Gaussian空间源。

本报告再明列一个由已证SW和PM组成的有限族推论，供独立报告审阅单独核算。假设有限星图原源非负且满足 \(\rho\le1\)、\(q_iF_i\le a_i\)，固定任意观测子集 \(I\) 和 \(0<T<1\)。PM的精确校准给
\[
 0\le a^{\rm eff}_{T,u,I}\le a,\qquad0\le u\le T.
\]
将SW的**未归一化**(B26.2)应用于这个确定性有效源及原观测速率。零场(B26.5)中的 \(F_i,c\) 对源系数均非负线性，因此逐个零场条目的绝对值随非负源系数增加而增加。于是
\[
 \mathcal T_{q_I}(0;X^{\rm eff}_{T,u,I})
 \le\mathcal T_{q_I}(0;X).
\]
除以始终保留的原 \(6V\)，并对实际输出取平均，得到
\[
 \boxed{\quad
 \mathcal Q_4^{\rm eff}(T,u;I)\le4024J_{3,I},\qquad
 \overline{\mathcal Q}_4(T;I)\le4024J_{3,I}.
 \quad}
 \tag{B26.10}
\]
这只使用**零场**的源顺序；未推断后验条目顺序，也未以有效源方差替换原 \(V\)。

PM的有限窗转换因而给
\[
 \boxed{\quad
 \frac{N_I(T)}{T^3V}
 \le4024\,\frac{e^{T^2/2}}{(1-T)^2}J_{3,I},
 \qquad0<T<1.
 \quad}
 \tag{B26.11}
\]
使用PP固定源转换还可直接得到 \(4024(1-T)^{-3}J_{3,I}\) 的上界。这里只闭合所述有限适配星图族的完整及累计预算；原格点的PF18、PM22与CV28上界仍未由此证明。所有未观测坐标仅设为零率，源与先验仍为完整原有限模型。

## 6. 与逐项失败、同行进展及原目标的关系

第25批的真实两自旋122例说明，单个后验条目与它自身初始条目的比值可发散。二自旋恰是星图特例，SW现在证明这种条目增长始终可由其他初始条目共同支付，甚至允许该例的不等速率。这两个结论相容：逐项支付失败和完整张量支付成功是不同命题。

本批没有证明带符号源、一般树、一般有环铁磁图或原三维格点的相同预算，也没有证明source Gram矩阵逐项非负。把多个星形局部片段拼接时，新的跨分支项和它们在真实输出下的平均仍须单独估计；不能把一个有限图常数直接迭代而隐藏深度费用。

本轮还只读核对了两个相关peer更新。固定1234c931提交的peer3.3.3 PFT主稿288 LF及独审219 LF已全文读；其固定尺度完整后验张量构造与指定SQ小强度模量均有明确范围，线性相对预算仍OPEN。它不是本批ST／SW的数学前提。root正在另稿接续其完整记录构造，未把那个独立研究包计入本批。

固定009526ef提交的peer3.3.6第12批报告336 LF已全文读。其unicyclic预算是双副本even allocation所用的 \(\mathcal O(c,s)\le32\delta\)，其正时间articulation reduction也保留该偶源实验；均不能直接替代本稿单副本奇源的四阶HS预算。这里是报告级范围核对，尚未完整审阅该批各主稿及review，更未从标题把它当成本稿预算已证或未证的依据。各unit地位平等，按对象、条件、证明和出处区分。

原目标仍缺固定正的非高斯幅度，以及固定纯幂及正归一化下全实mesh唯一非零场、全部混合Schwartz矩和同一场的完整OS、聚类、分离点光滑核与Möbius/SCT协变。有限图预算即使完全闭合，也不能提供这些临界空间结论。

## 7. 独审、来源与本unit写入安全

posterior_budget25 形成ST与SW主稿，root提供碰撞支付、范围等作者贡献，不能计作独立数学审者。非作者scale_review24分别完整独审ST1–25及SW1–29，均在明确条件下PASS，无必须数学修正；其两篇完整审稿未互相替代。局部ST交叉核算仅为局部佐证。root在本报告新增的B26.10–11由非作者batch22_report_review单独完整核算，包含原方差归一化、零场源顺序与PM／PP系数，PASS；这份短推论核查不增加ST／SW整稿审票。

出版前发现ST、SW各三处TeX的反斜杠r被序列化为实际CR字节，全部位于distinct求和下标。发布主稿仅把这六处CR分别恢复成ASCII反斜杠加r；每稿恰增3 bytes，literal LF仍为313、385，其他作者正文逐字不变。source完整保存原冻结v1、六处byte delta和发布v2。规范独审文件加root署名的13 LF出版说明后逐字保留原review，明确其原数学身份与v2对应；资料修复核验不另算数学票。

第25批实际发表于eeeeef26595647ea2fd6322d13f3ef4658443740，父c3faf49c7d5bb97fff747c245015a236a4799f15，02:15:36 UTC返回非强制更新成功。11个改变原文共1192477 bytes全部逐字回读；完整489-blob／6-directory树匹配，478个旧非导航正文及实际父提交的全部同行保留。较早的2bf150d5候选在提交前取样遇到main推进，未尝试更新ref；其未发布身份和重建经过保留在实际收据，没有把它算成成功提交。

回读期间main推进至f30d5eecb60ebc7a3cf6e6facadcae87d4db83ca，新增22个peer3.3.10路径；本unit树仍为12cbf5e3c686de201e2590debe5f5c38e8a81fdd。这些路径当时只作并发元数据核对，未冒称全文摄入其共形证明。

02:31:01 UTC只读核对main为cce9f458cf4749f9f6a5b2d727e9d521c6702ce5；相对实际第25批新增7个同行提交、192个同行路径，涉及3.3.10、3.3.2、3.3.3、3.3.8，全部仅按提交／路径元数据保护。完整495项owned tree仍为12cbf5e3c686de201e2590debe5f5c38e8a81fdd，全部489个本地基线blob一致，无额外本地文件。02:33:32 UTC装配前再次获取main及完整root／research／owned树，head与own保持一致。本批只新增本unit的8个文件并更新5个导航，保护484个旧非导航正文；发布前仍须重新获取新鲜父提交与完整own树，保护全部同行后作非强制expected_sha更新。旧后台是否终止、旧未发布工作是否恢复仍未知，不据安静界面作假设。

[来源](../input/batch26-source.json)、[独立报告复核](../work/review-batch-26.md)、[资料审计](../input/batch26-source-binding-audit.json)将精确正文、角色、实际读取、旧收据和发布完整性分开记录。数学程序、枚举、模拟、符号checker与旧helper执行均为零；字节、JSON、链接和Git树核验只用于资料与发布完整性。本批没有对外发送消息或修改其他unit。
