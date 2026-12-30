# 原 native 计数点对与物理 marks 的联合律障碍

Ising 3.3.9。数学作者：/root/overlap_subdivision_review。2026-10-12 UTC。候选 NCP-author-v1；独立形成于 NSM 实际作者接收闭合之后，保留此前全部冻结件。正文与配套作者 freeze 完整冻结后才交指定非作者审者；当前不包含独审票。

## 1. 结论及其场论范围

**本稿没有支付 NE7 的尺度无关一阶常数。它支付一项关于原联合 law 的方法障碍：分量中的均匀计数点对不能直接当作产生该分量的物理 marks。** 从原样本的同一个 \(S\) 均匀抽两点，是表示随机 \(N^{-2}\) 能量的合法辅助操作；错误将发生在随后给辅助点对套用原物理端点先验时。下面精确计算这两种联合 law 的关系。

保留完整奇边记录时，在全正 Gaussian、全部充分大实尺度上，两种联合 law 的总变差距离趋于一；在原 NE7 同一事件上，误差上界为 \(C\ell_R^{-2}\)。遗忘奇边记录后，本稿不声称同样的总变差极限，但绝对连续性的障碍仍在：原实际临界格点 law 中存在属于该事件的正概率诱导路径分量，其物理 marks 只能在两端。均匀点对给零原概率的内部或对角 marks 正质量。反方向的最优一致密度费用，在该事件上恰为 \(R^6\) 的阶；只重取一个根时为 \(R^3\) 的阶。

拒绝所有不满足奇边界的均匀提案也不恢复原 law。在非对角 sector，合法提案的精确未归一化密度相对于原 law 是 \(2/N^2\)。归一化后得到的正是一个逆平方质量偏置。这个分母被转进抽样密度，没有被支付。

NL/NT 的完整分量因子化、NSM 的原质量尾，以及 MB 的物理端点与缓冲区机制均保留旧归属。新结论是这些精确联合 law 的定量区分、合法化的实际密度，以及原事件内的诱导路径支持和密度费用。它不否定针对特定核 \(G_c(u-v)\) 的更细平均比较，也不构成原 NE7、正第四振幅或共形场目标的反例。

## 2. 保持同一原 native 实验

采用已经闭合的 NSM1–4、NSM14、NSM27。模型是题定三维最近邻、零场、临界耦合 \(\beta_c>0\) 的无限体积自由态。每条原 present edge 的物理耦合仍是 \(\beta_c\)。对实 \(R\ge R_*\)，
\[
\begin{gathered}
w_R(x)=e^{-|x|_2^2/(2R^2)},\quad F_R=G_c*w_R,\quad
\lambda_R=F_R(0),\quad V_R=w_R^{\mathsf T}G_cw_R,\\
\mathcal B_R=\sum_z e^{-|z|_2^2/(4R^2)}G_c(z)^2,\qquad
\ell_R=\lambda_R/\mathcal B_R .
\end{gathered}
\tag{NCP1}
\]
源没有截去尾部或整体重定义。原 \(Q_R\) 先按 \(w_R(a)w_R(b)G_c(a-b)/V_R\) 抽有序 marks，再抽一条 boundary 为 \(\{a\}\triangle\{b\}\) 的原 current。保留含 \(a\) 的完整 marked odd-edge component \(S\) 及其奇边集合 \(\xi\)。\(1\le N=|S|<\infty\) 几乎处处；\(a\ne b\) 时 \(b\in S\)，\(a=b\) 时保留物理 mark，空奇图保留 singleton。没有加入 vacuum，也没有把 \(S\) 换成更大正支撑分量。

沿用固定 \(M_0,b_0,\eta_0>0\) 的同一事件和同一能量：
\[
\begin{gathered}
\mathcal A_R=\{S\subset Q_{M_0R},\
 \sum_{x\in S}w_R(x)>b_0\ell_R\},\qquad
\alpha_R:=Q_R(\mathcal A_R)\ge\eta_0,\\
D_R(S)=\frac{R^3}{\lambda_RN^2}
 \sum_{\substack{x,y\in S\\|x-y|_\infty<R}}G_c(x-y).
\end{gathered}
\tag{NCP2}
\]
点对有序，全部 on-site 项保留。本文最终研究的仍是 \(E_{Q_R}[\mathbf1_{\mathcal A_R}D_R]\)。因为 \(w_R\le1\)，在 \(\mathcal A_R\) 上 \(N>b_0\ell_R\)，并且 \(N\le |Q_{M_0R}|\le C_{M_0}R^3\)。

以下全部是已付输入，常数不随充分大的实 \(R\) 改变：
\[
\begin{gathered}
Q_R(N\le n)\le\min\{1,C\mathcal B_R n/\lambda_R,Cn^2/\lambda_R\}
\quad(n>0),\\
V_R\asymp R^3\lambda_R,\quad
1\le\mathcal B_R,\quad
\lambda_R\le CR^2,\quad
\lambda_R,\ell_R\longrightarrow\infty .
\end{gathered}
\tag{NCP3}
\]
对角物理 marks 的概率另有精确公式 \(d_R=Q_R(a=b)=\sum_xw_R(x)^2/V_R\le C/\lambda_R\)。这里用 \(G_c(0)=1\)，未删除其概率。后续比较不需要临界纯幂或 selected SQ。

## 3. 精确条件 marks 与辅助计数 law

### 3.1 旧分量因子化的直接使用

先在有限自由图 \(H\) 取非负有限耦合，令 \(t_e=\tanh K_e\)，\(Z_H^{\rm ev}=\sum_{\partial\eta=\varnothing}t^\eta\)。固定一个可能的完整无标记分量记录 \(\omega=(S,\xi)\)：若 \(|S|>1\)，\(\xi\) 连通且以 \(S\) 为全部顶点；空 \(\xi\) 只允许 singleton。去掉 marks 后仍保留这两个对象。

完整分量的 crossing 奇边全部缺席，外部是 \(H\setminus S\) 上任意无源奇图。因此 NL 的 marked-component factorization、NT(2) 的同一计数直接给
\[
Q_H(a,b,S,\xi)=
\frac{w_aw_b\,t^\xi Z_{H\setminus S}^{\rm ev}}
     {V_H Z_H^{\rm ev}}\,
\mathbf1_{\{a,b\in S,\ \{a\}\triangle\{b\}=\partial\xi\}} .
\tag{NCP4}
\]
这里在奇图权下缺席 crossing 边权为一；不能再插入原整数计数公式的另一套 cosh 因子。原 current 的奇偶求和已经产生 \(t_e\) 和这个规范化。此分量因子化是旧输入，不作为新发现。

令 \(\overline Q_R\) 为 \(\omega=(S,\xi)\) 的边际，\(W_2(S)=\sum_{x\in S}w_R(x)^2\)。在每个正概率 \(\omega\) 上，原 marks 的条件 law 为
\[
p_\omega(a,b)=
\begin{cases}
1/2,&\partial\xi=\{r,s\},\ (a,b)=(r,s)\text{ 或 }(s,r),\\
w_R(a)^2/W_2(S),&\partial\xi=\varnothing,\ a=b\in S,\\
0,&\text{其他情形}.
\end{cases}
\tag{NCP5}
\]
非对角时两个次序的源积相同，故恰为 \(1/2\)。偶分量时只有对角 marks 合法，但所有 \(x\in S\) 都可作物理 mark；权为原 \(w_R(x)^2\)。两种 sector 不能混合成一个均匀端点公式。

NCP5 在无限原 law 中的使用不定义任何无限 partition function。固定实 \(R\) 与完整源，先用既有可和源、自由外图和 complete-record TV passage。对每个固定有限 \((S,\xi)\)，NCP4 中所有合法 marks 具有同一个外部因子，因此有限公式给的条件比例不依赖外图。对有界记录测试传递该比例，再用有限记录的可数性，即得 NCP5。零概率记录无须定义条件概率。

### 3.2 精确表示能量，不冒称原端点先验

定义辅助概率
\[
\mathsf U_R(d\omega,du,dv)
=\overline Q_R(d\omega)\,
\frac{\mathbf1_{\{u,v\in S\}}}{N^2}.
\tag{NCP6}
\]
这只是先保留原分量记录，再独立均匀抽两点。它允许 \(u=v\)，不按 \(N\) 重抽分量。与 \(Q_R\) 的比较都在同一个扩展记录空间 \((u,v,S,\xi)\) 上作出。

对任意非负或可积的分量函数，两者的期望相同。特别，
\[
E_{Q_R}[\mathbf1_{\mathcal A_R}D_R]
=\frac{R^3}{\lambda_R}
 E_{\mathsf U_R}
 [\mathbf1_{\mathcal A_R}
  \mathbf1_{\{|u-v|_\infty<R\}}G_c(u-v)] .
\tag{NCP7}
\]
这条恒等式完整保留原随机 \(N^{-2}\)、ordered 与 on-site。它并不赋予辅助 \((u,v)\) 原先验 \(w_R(u)w_R(v)G_c(u-v)/V_R\)。即使只关心这个非负核，仍需另外证明所用的平均比较。

## 4. 联合 law 的精确密度和全实尺度分离

### 4.1 两个方向不对称

原 \(Q_R\ll\mathsf U_R\)，由 NCP5–6，
\[
\frac{dQ_R}{d\mathsf U_R}(u,v,\omega)=
\begin{cases}
N^2/2,&\partial\xi=\{u,v\},\ u\ne v,\\
N^2w_R(u)^2/W_2(S),&\partial\xi=\varnothing,\ u=v,\\
0,&\text{不合法 marks}.
\end{cases}
\tag{NCP8}
\]
定义 \(h(\omega)=\sum_{u,v}\min\{p_\omega(u,v),N^{-2}\}\)。按 \(\operatorname{TV}(P,Q)=\sup_E|P(E)-Q(E)|\)，相同 \(\omega\) 边际给精确公式
\[
\begin{gathered}
\operatorname{TV}(Q_R,\mathsf U_R)=1-E_{\overline Q_R}h(\omega),\\
h(\omega)=
\begin{cases}
2/N^2,&|\partial\xi|=2,\\
\displaystyle\sum_{x\in S}
 \min\{w_R(x)^2/W_2(S),N^{-2}\}\le1/N,
 &\partial\xi=\varnothing .
\end{cases}
\end{gathered}
\tag{NCP9}
\]
这里的总变差没有遗漏 \(1/2\) 因子：它等于一减去两概率的总重叠质量。第一支 \(|S|\ge2\)，所以 \(N^{-2}\le1/2\)。空边 singleton 落在第二支，重叠恰为一。

### 4.2 原尾界在二阶端点的有界积分

NCP3 给一个带明确对数的二阶逆质量上界：
\[
E_{Q_R}N^{-2}\le
\frac{C[1+\log\min(\mathcal B_R,\sqrt{\lambda_R})]}{\lambda_R}.
\tag{NCP10}
\]
只在 \(\lambda_R\ge1\) 的充分大尺度写此式，故对数参数至少为一。证明是已付 CDF 的有限阈值积分，不是 NSM 原无穷尾积分在端点的无费用延伸。对任意正整数 \(N\)，
\(E N^{-2}=2\int_1^\infty Q(N\le n)n^{-3}\,dn\)。
若 \(\mathcal B_R\le\sqrt{\lambda_R}\)，在 \([1,\mathcal B_R]\) 用 \(Cn^2/\lambda_R\)，在 \([\mathcal B_R,\ell_R]\) 用 \(C\mathcal B_Rn/\lambda_R\)，在 \([\ell_R,\infty)\) 用一。三项分别至多 \(2C\log\mathcal B_R/\lambda_R\)、\(2C/\lambda_R\)、\(\ell_R^{-2}\le1/\lambda_R\)。若 \(\mathcal B_R>\sqrt{\lambda_R}\)，在 \([1,\sqrt{\lambda_R}]\) 用二次尾，之后用一，得到 \(C\log\lambda_R/\lambda_R+1/\lambda_R\)。所有积分都在原 law 中，未用新 marks 法来证明尾。

NCP9、NCP10 与对角概率 \(d_R\le C/\lambda_R\) 得到
\[
\operatorname{TV}(Q_R,\mathsf U_R)
\ge1-\frac{C[1+\log\min(\mathcal B_R,\sqrt{\lambda_R})]}{\lambda_R}
\longrightarrow1
\quad\text{沿全部实 }R\longrightarrow\infty .
\tag{NCP11}
\]
第二支仅以 \(h\le1/N\le1\) 收入 \(d_R\)。因 \(\min(\mathcal B_R,\sqrt{\lambda_R})\le\sqrt{\lambda_R}\) 且 \(\lambda_R\to\infty\)，最后极限成立。这里“趋于一”针对保留完整 \(\xi\) 的联合记录，不自动传给遗忘记录后的端点边际。

### 4.3 在原 NE7 事件上仍分离

仅为比较两概率，记 \(Q_R^A=Q_R(\cdot\mid\mathcal A_R)\)、\(\mathsf U_R^A=\mathsf U_R(\cdot\mid\mathcal A_R)\)。两者事件质量同为 \(\alpha_R\)，此记法不替换 NCP2 或 NCP7 中的原未条件化期望。令 \(m_0=e^{-3M_0^2/2}>0\)。在 \(\mathcal A_R\) 上 \(m_0\le w_R(x)\le1\) 对所有 \(x\in S\) 成立，因此 \(w_R(x)^2/W_2(S)\ge m_0^2/N\)。因为 \(N>b_0\ell_R\to\infty\)，在全部充分大的实 \(R\) 上此值至少为 \(N^{-2}\)。

NCP9 的偶 sector 因而在这个事件上也有精确重叠：
\[
\begin{aligned}
1-\operatorname{TV}(Q_R^A,\mathsf U_R^A)
&=\alpha_R^{-1}E_{Q_R}\!
\left[\mathbf1_{\mathcal A_R}
\left(\frac{2\mathbf1_{\{a\ne b\}}}{N^2}
     +\frac{\mathbf1_{\{a=b\}}}{N}\right)\right]\\
&\le C\{\ell_R^{-2}+(\lambda_R\ell_R)^{-1}\}
\le C'\ell_R^{-2}.
\end{aligned}
\tag{NCP12}
\]
第一项用 \(N>b_0\ell_R\)，第二项另用 \(d_R\le C/\lambda_R\) 与 \(\alpha_R\ge\eta_0\)。最后因 \(\ell_R=\lambda_R/\mathcal B_R\le\lambda_R\)。这不是删除对角，而是以其真实原先验概率付款。若保留原未归一化限制测度，总变差同乘 \(\alpha_R\)，无需换成另一个 selected event。

## 5. 拒绝不合法 marks 的精确代价

记 \(\mathcal L=\{\{u\}\triangle\{v\}=\partial\xi\}\) 为物理边界相容性，\(\mathcal O=\{|\partial\xi|=2\}\)。由于源逐点正，合法辅助记录都在原 law 的支持中，NCP8 的倒数给
\[
\frac{d(\mathbf1_{\mathcal L}\mathsf U_R)}{dQ_R}
=\frac{2}{N^2}\mathbf1_{\{a\ne b\}}
 +\frac{W_2(S)}{N^2w_R(a)^2}\mathbf1_{\{a=b\}} .
\tag{NCP13}
\]
这是一条未归一化测度恒等式。特别，非对角 sector 上的合法提案为 \(2N^{-2}Q_R\)。若再归一化，其相对于 \(Q_R(\cdot\mid\mathcal O)\) 的密度就是 \(N^{-2}/E_{Q_R}[N^{-2}\mid\mathcal O]\)。同理可以同时限制原 \(\mathcal A_R\)；凡用条件法，须有正分母，下一节将直接保证充分大尺度的 \(\mathcal O\cap\mathcal A_R\) 具有正概率。

偶 sector 的精确因子不同，仍含原 \(w_R(a)^2\)。不能将全 law 的拒绝法简写成一条处处相同的 \(N^{-2}\) 偏置。无论哪支，都不能把“保留合法提案”称为恢复原抽样分量概率。这个操作不会证明原 \(E[\mathbf1_{\mathcal A_R}D_R]\) 的均值界。

## 6. 遗忘奇边后仍有真实支持障碍

### 6.1 原实际 law 中的定量正概率

以下证明只在原三维 lattice 的 present edges 上用 \(t=\tanh\beta_c\in(0,1)\)，不把物理图换成树。对有限 \(S\)，令 \(I(S)\) 为至少一个端点在 \(S\) 中的格点边集合。对任何含 \(S\) 及这些边的有限自由外图 \(H\)，把无源奇图先按 \(I(S)\) 的子集求和，得到
\[
\frac{Z_H^{\rm ev}}{Z_{H\setminus S}^{\rm ev}}
\le\prod_{e\in I(S)}(1+t)=(1+t)^{|I(S)|}.
\tag{NCP14}
\]
具体地，固定这些边的奇偶选择后，\(S\) 上必须满足无源奇偶约束；外部 partition 相对于 \(Z_{H\setminus S}^{\rm ev}\) 是一个无场自旋乘积相关，处于 \([0,1]\)。放宽内部约束并将每个外部相关上界为一，即得乘积界。空外部也包含在内；没有使用 sourced-component FKG。

若格点诱导图 \(H[S]\) 恰为一条含 \(n\ge2\) 个顶点的简单路径 \(P\)，端点为 \(a_S,b_S\)，完整分量的奇边必须恰为 \(E(P)\)。否则删去任意路径边就不再连通地覆盖 \(S\)。因此其物理 marks 必须为两端的两个次序；对角 marks 不可能。

此时 \(|I(S)|=6n-(n-1)=5n+1\)。NCP4、NCP14 给两种次序合并后的下界；先固定 \(R,S\)，再走已付完整记录 passage，即得原无限 \(Q_R\) 中
\[
Q_R(S\text{ 恰为该顶点集})
\ge
\frac{2w_R(a_S)w_R(b_S)t^{\,n-1}}
     {V_R(1+t)^{5n+1}}>0.
\tag{NCP15}
\]
有限外图中原截断源的方差 \(V_{R,H}\le V_R\)，因为自由相关和非负源均单调；故同一右侧在所有充分大的外图中成立。再用 complete-record TV 传递固定的这个分量事件。没有在无限图中取 partition function 之比，也不需要外图阈值对增长 \(R\) 一致。

### 6.2 属于原事件的诱导路径族

给出完整构造以避免只凭“可容许记录”作支持断言。固定整数 \(k\ge2\)。在平面内，沿每一行 \(y=0,2,\ldots,2(k-1)\) 取全部 \(x=0,\ldots,2k\) 的顶点，行方向交替；相邻两行仅用其共同转弯端 \(x=0\) 或 \(x=2k\)、中间奇数 \(y\) 处的一个顶点连接。该平面顶点集诱导一条路径，顶点数为 \(2k^2+2k-1\)。

在 \(z=0,2,\ldots,2(k-1)\) 的 \(k\) 层放置这条平面路径，方向按层交替。相邻两层仅在前层终点与后层起点的共同平面位置，加入中间奇数 \(z\) 的一个连接顶点。不同已填平面相距二；中间平面只有这一个连接点。平面行之间同样相距二，只有所述转弯点。因此所有格点最近邻关系恰为这条串接路径的相邻关系，没有未声明的 chord。其顶点集 \(S_k\) 满足
\[
n_k=|S_k|=k(2k^2+2k-1)+(k-1)=2k^3+2k^2-1,
\qquad S_k\subset[0,2k]^3.
\tag{NCP16}
\]

对每个充分大实 \(R\)，令 \(k_R=\lfloor M_0R/8\rfloor\)，\(S_R^\star=S_{k_R}\)，\(n_R^\star=n_{k_R}\)。它位于 \(Q_{M_0R}\) 内，且所有顶点的源权至少 \(e^{-3M_0^2/32}\)。于是 \(n_R^\star\asymp_{M_0}R^3\)、\(\sum_{S_R^\star}w_R\ge c_{M_0}R^3\)。由 \(\ell_R\le\lambda_R\le CR^2\)，这个源质量严格大于 \(b_0\ell_R\) 对全部充分大的实 \(R\) 成立。因此分量恰为 \(S_R^\star\) 的事件包含于原 \(\mathcal A_R\)，不是另选一个较弱事件。

NCP15、\(V_R\le CR^5\) 和路径的两个正 Gaussian 端点权进一步给
\[
Q_R(S=S_R^\star)\ge cR^{-5}e^{-CR^3}>0,
\qquad \{S=S_R^\star\}\subset\mathcal A_R\cap\{a\ne b\}.
\tag{NCP17}
\]
常数允许依赖固定模型和原 \(M_0,b_0\)，不随 \(R\) 变。这个下界极小，不是一个正概率下界独立于尺度的几何反例；它足以判定绝对连续性和本质上确界。旧 PC/SE 已有 clump-plus-path 原奇图的有限正权可容许性；此处使用的是诱导路径强制端点及其在原无限 Gaussian law 中的定量下界，不将一般奇图可容许性重复算为新增。

### 6.3 精确的一致密度费用

令 \(Q_R^{S}\)、\(\mathsf U_R^{S}\) 分别为遗忘 \(\xi\)、仅保留 \((u,v,S)\) 的推送。在 \(\{S=S_R^\star\}\) 上，原 marks 仍只能是路径两端。事件 \(\{S=S_R^\star,u=v\}\) 在原法下概率为零，在辅助法下概率为 \(Q_R(S=S_R^\star)/n_R^\star>0\)。故即使遗忘奇边，\(\mathsf U_R^{S}\not\ll Q_R^{S}\)，限制同一个 \(\mathcal A_R\) 后仍然如此。

反方向总有密度 \(N^2p_R(u,v\mid S)\le N^2\)。在 \(\mathcal A_R\) 上 \(N\le C_{M_0}R^3\)；在上述正概率路径上，合法端点对的条件概率为 \(1/2\)。相同事件的规范化 \(\alpha_R\) 在两 law 中相消。因此
\[
\left\|\frac{dQ_R^A}{d\mathsf U_R^A}\right\|_\infty
\asymp R^6,\qquad
\left\|\frac{d(Q_R^{S})^A}{d(\mathsf U_R^{S})^A}\right\|_\infty
\asymp R^6.
\tag{NCP18}
\]
第一式也直接由 NCP8 得到相同上下界。这里两侧常数固定，\(\asymp\) 表示最优本质上确界的阶；没有将极稀有记录的密度峰值误称为典型能量。

令 \(Q_R^{(1)}\) 为仅保留 \((a,S,\xi)\) 的原推送，\(\mathsf U_R^{(1)}(du,d\omega)=\overline Q_R(d\omega)\mathbf1_{\{u\in S\}}/N\)。相对从同一 \(S\) 均匀抽一个根的这个辅助法，原条件密度在非对角 sector 为 \(N/2\)，在偶 sector 为 \(Nw_R(a)^2/W_2(S)\)。完全相同的上界和路径下界给
\[
\left\|\frac{d(Q_R^{(1)})^A}{d(\mathsf U_R^{(1)})^A}\right\|_\infty
\asymp R^3
\tag{NCP19}
\]
无论是否同时保留 \(\xi\)。保留 \(\xi\) 时，其总变差距离还至少 \(1-C/\ell_R\)：非对角条件重叠为 \(2/N\)，偶 sector 至多用其概率 \(d_R/\alpha_R\le C/\lambda_R\) 收入误差。这一根比较尤其说明不能不计代价地将 MB 的物理根边际用于均匀计数根。

若不限制 \(\mathcal A_R\)，保留 \(\xi\) 的 NCP8 本质上确界在每个固定 \(R\) 就为无穷。完整 Gaussian 对任意有限远离的 \(a,b\) 都有正源权，且 \(G_c(a-b)>0\)（保留一条有限原正耦合路径即可给正下界）。这些物理 marks 均有正原概率，并强制 \(N\ge1+|a-b|_\infty\)，所以非对角密度 \(N^2/2\) 无界。这个固定尺度结论不需要有限图尺寸随 \(R\) 变化。

## 7. MB 付过的内容与这里仍未付的内容

MB3 保留实际历史生成 marks 的原 \(w_aF_R(a)/V_R\) 根边际；MB6–7 用该根与原一站命中界，支付连通历史 buffer 的表面积费用。MB 的访问集在对角历史为空，本稿的 \(S\) 则保留 marked singleton；两者不是同一个随机集合。MB 的 full loss / outside response 结论仍只按其实际历史 law 采用。

为明确区分几何信息与 marks 条件法，那个已付的连通性论证可以直接作用于完整 \(S\)：NSR9 与 \(S\subset C\) 给 \(Q_R(z\in S)\le F_R(z)^2/V_R\)，而原根边际仍是 \(w_R(z)F_R(z)/V_R\)。对整数 \(r\ge0\)，记 \(B_r=\{z:|z|_1\le r\}\)、\(B_{-1}=\varnothing\)、\(T_r=B_r\setminus B_{r-1}\)。同一球内根例外与跨球面论证给
\[
Q_R(x\in S+B_r)
\le\min\!\left\{1,\frac{
\sum_{z\in x+B_{r-1}}w_R(z)F_R(z)
+\sum_{z\in x+T_r}F_R(z)^2}{V_R}\right\}.
\tag{NCP20}
\]
当 \(r=0\) 是单点命中界；当 \(r\ge1\)，若原根不在严格内球，\(S\) 中从根到球内命中点的最近邻路径必碰球面，根在球面时本身即为见证。对角 singleton 也被这两类覆盖。这里没有宣称新的空间估计：NCP20 是明确注明来源的 MB6 几何与旧 NSR 占据界的直接组合，不作为本稿主要新增结果。

关键是 NCP6 对每一个非负或可积的分量可测函数 \(H\) 都有
\[
E_{\mathsf U_R}H(S,\xi)=E_{Q_R}H(S,\xi).
\tag{NCP21}
\]
所以质量、buffer、原事件、容量及 \(D_R\) 等纯分量统计，在两种联合 law 中甚至完全一致。同时 NCP11–12 的完整联合总变差却趋于一。拥有这些分量几何结论不等于拥有物理端点与均匀点对之间的条件密度控制；这正是不能把 MB 根公式直接用来消去 NCP7 中辅助 law 的原因。

另一方面，本稿的区分事件涉及 marks 与奇边界，或稀有诱导路径上的特殊 marks。它不是说所有针对特定正核的比较都不成立，也不是说辅助均匀点对本身不能使用。NCP7 已是原能量的精确表示；若将来能对这个确切辅助积分证明更细的平均不等式，仍可能支付原 NE7。

当前已付的原一阶界仍为 NSM 的 \(E[\mathbf1_{\mathcal A_R}D_R]\le C\mathcal H_R\)，\(\mathcal H_R=\min(R^3\mathcal B_R^{1/3}/\lambda_R^{4/3},R^3\mathcal B_R/\lambda_R^{3/2})\to\infty\)。本稿没有降低这个费用，没有证明真实均值发散，也未得到原 \(B_R^{(4)}=2\delta_R\) 的固定正下界。原全部实 Schwartz 混合矩、固定 \(c>0\) 与固定纯幂 \(\Delta\in(1/2,1)\)、全部正实 mesh 的无子列唯一非 Gaussian 场极限、规定二点规范化、OS、cluster、光滑分离核和完整有限像 Möbius/SCT 联合目标保持 OPEN。

## 8. 来源范围与实际形成

下列身份由配套 author-freeze 逐文件绑定。其 read scope 区分此前真实阅读、本次新阅读、只取到未读的缓存和纯行政核验。本文不继承他人的全文源账，也不声称全球首创。

| 来源 | exact Git blob | 实际阅读及使用 |
|---|---|---|
| NSM 主稿 / freeze | aecdbcb60a4e69e9aaf3e136673261de6bc8b415 / 923fa9c7bea4e0f51b7603e3f8855ac7fbe0335e | 本人原作者全部自读 398 / 496 LF；本次实际接收时再次全文读主稿 398 LF，freeze 仅读相应行政与源账字段。原 law、尾、尺度与同一事件是已闭合直接输入。 |
| NSM 最终完整审票 / 实际接收 | 8d6d01699e6fe21761544fef973061502f22e113 / 318cbe7d873d2f9cde6d2368635b2087c4574d86 | 本人先亲读最终 503 LF，逐项接受 NSM1–28；另写并全文自读最终 105 LF 接收。本稿不增加 NSM 票。 |
| MB 主稿 | 6ebf543af7c58663a87b643431afdc22c71e4cc8 | batch27 intake 中全文 408 LF；本轮重读 1–165，直接看原 law、物理根、完整历史与 MB6–7。 |
| MB 完整审票 / formation 含实际接收 | 8c72a1bf9de7e19bb4fdd47cc5cd428957c81b54 / ab17ec6a05f1116cfbfe78b9663001639e4d8967 | 同一 intake 中分别全文 194 / 225 LF；后者185–225为实际作者接收。原 main 的 pending 状态行不代替这条真实链；本轮不重新声称全文新读。 |
| NL 主稿 | 5a655cef5f95786339d43bf84fb954cc78f46f44 | NMT 形成期全文254 LF；本轮连续1–165，包含完整 finite marked-component factorization。其独审/接收未直接新读。 |
| NT 主稿 | 061dd86b6e29d1aa0fbcb857847657b730da735a | NMT 形成期全文291 LF；本轮连续1–180，含原完整记录密度与 source normalizer。其独审/接收未直接新读。 |
| NSR 主稿 | 9c8cc1e49bb6b2d27d25e730c8225e567921865b | 此前全文499 LF并读完其既有审票/scope/source；等待NSM最终票时重读1–180与定向检索，本轮另作定向检索。NSR9、原记录与已付passage按旧合同；不新读其全部祖先。 |
| SE 主稿 | 14084a4d111471ea6214b54fd8a2af88fd424c72 | NSM形成期全文307 LF；本轮定向检索，看到其§6的原奇图正权、旧PC信用和无概率量化边界。其独审/实际接收未直接新读；不将其标签当本人已审。 |
| native-history-forgetting.md | 14c8c1de19be2fc99ac6df42020191bc570aaf17 | 新GET完整缓存368 LF，但只连续读1–130；涉及root-current IIC旧核未来law，不作为本稿输入。其余正文及票/接收未新读。 |
| marked-source-local-comparison.md | ebc87fe90cb5138ab45c9da8ae18ecc71472cfb9 | 新GET完整缓存457 LF，但只连续读1–130；涉及完整surplus-selected双current法，不作为本稿输入。其余正文及票/接收未新读。 |

MB、最后两件和新导航的固定 main 为 ec5fbe1dff6a21604f1692ddc777d31847ff8c7b；该 head 的全部14 direct unit身份已在独立 batch27 intake 内冻结，本稿不再宣称全读14 unit。此轮新GET的3.3.2/3.3.10 work tree分别为847d38ced6984fd55b032654cdb9acab28056b1a、165b64ea1f37da84256c5c3667a315f6642d141f，574/136 entries，均未截断；名称检索仅用于有限查重。NL/NT缓存分别按旧实际19160e9dede421565ba20ad4490b228bbfda5ea0来源身份保留，NSR按93a401730c0d8262bf7eeeee05d8dd5cc145657a，SE按daffe5c864d86f952614a616d006c610fd778533；不伪称这些旧文件都在本轮重新抓取。

NL/NT 已有因子化；NSM 已有尾与全实尺度；MB 已有根例外和球面计费；PC/SE 已有原奇图可容许性和与平均事件不同的边界。这些均不重计为本稿新增。NCP10只是已付CDF在严格保留对数时的端点积分；本文主要新合同为NCP8–13的精确联合law关系、NCP15–19的原事件支持/密度费用，以及它们对NCP7这条原能量表示的具体限制。

Parent只给出“在NSM与MB后寻找原同事件一阶常数或窄而明确的方法障碍”的方向，未提供本文公式或证明。等待NSM最终审票期间，本人作只读准备，也曾想到奇边界约束使marks不能任意重取；当时没有完成或保存本文定理。NSM接收于2026-10-12 15:13:33 UTC完成最终身份核验后，本人才独立完成本稿条件law、全实尺度分离、拒绝密度与诱导路径概率的完整推导。没有向parent或另一作者索要形成步骤，没有参与仍在形成的cycle/CW稿，也未打开任何未冻结审票。

本文所有证明为解析推导，未用模拟、枚举、CAS、数值拟合或形式证明器。Python只经uv run --no-project python作文本、JSON与字节身份；只写新的scratch文件与只读源缓存，不改旧NSM/NMT/NE/intake、repo、remote、其他unit或AGENTS.md，不读AGENTS2.md。作者将在正文写定后实际完整回读，配套freeze也逐字段全文回读，才给出精确冻结身份。作者自读不是独立票。

核心 peer 来源的不可变远端定位：[NL](https://github.com/TheorySwampland/ising-model/blob/19160e9dede421565ba20ad4490b228bbfda5ea0/research/critical-3d-ising-conformal-limit-2/msg/native-component-laplace.md)、[NT](https://github.com/TheorySwampland/ising-model/blob/19160e9dede421565ba20ad4490b228bbfda5ea0/research/critical-3d-ising-conformal-limit-2/msg/native-thermal-stability.md)、[MB](https://github.com/TheorySwampland/ising-model/blob/ec5fbe1dff6a21604f1692ddc777d31847ff8c7b/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/work/mesoscopic-history-buffer-batch-32.md)、[NSR](https://github.com/TheorySwampland/ising-model/blob/93a401730c0d8262bf7eeeee05d8dd5cc145657a/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/native-spatial-response.md)。精确缓存身份与实际有限读深以配套 freeze 为准，不将链接存在本身计作新阅读。
