# 原 native 核平均的全局热密度与缩小温度窗：精确研究 checkpoint

2026-10-12 UTC。作者 /root/overlap_subdivision_review，Ising 3.3.9。此件是独立形成后保存的研究节点，0 张新增独立审票，尚未由 parent 采用。它保存完整记录层面的全局降耦合变换、原随机逆平方核的精确积分、一个已支付的温度窗外贡献，以及窗内仍未支付的联合估计。**没有得到比既有 NE7 费用更小的一阶总费用，没有证明原正第四振幅。** 不为此节点开启新的静态 cut 费用障碍审查。

## 1. 原合同和本节点的有限用途

目标仍是同一个临界三维自由态、同一个完整正 Gaussian 源下的原 native 事件。令
\[
\begin{gathered}
w_R(x)=e^{-|x|_2^2/(2R^2)},\quad F_R=G_c*w_R,\quad
\lambda_R=F_R(0),\quad V_R=w_R^{\mathsf T}G_cw_R,\\
\mathcal B_R=\sum_z e^{-|z|_2^2/(4R^2)}G_c(z)^2,\qquad
\ell_R=\lambda_R/\mathcal B_R .
\end{gathered}
\tag{NKA1}
\]
这里 \(R\) 遍历全部充分大实数；没有重新乘源的整体常数。\(G_c\) 属题定 \(\mathbb Z^3\) 最近邻零场临界自由态，每条原 lattice edge 的耦合为 \(\beta_c\)。

原 \(Q_R\) 先按 \(\pi_R(a,b)=w_R(a)w_R(b)G_c(a-b)/V_R\) 选择有序物理 marks，再抽取边界 \(a\triangle b\) 的原 sourced current。记录 \(\omega=(a,b,S,\xi)\) 保留该 current 的完整 marked odd-edge component，\(N=|S|\ge1\)、\(M=|\xi|\)。即使 \(a=b\) 取消奇源，也保留物理根；\(\xi=\varnothing\) 时 \(S=\{a\}\)。没有给这个记录额外添 vacuum；在引用旧占据上界时才用同一实验的 \(S\subseteq C\) 耦合。

采用旧 NE4 / NSR28 已固定的 \(M_0,b_0,\eta_0>0\)，不再选一个新事件：
\[
\begin{gathered}
\mathcal A_R=\left\{S\subset Q_{M_0R},\
       \sum_{x\in S}w_R(x)>b_0\ell_R\right\},\qquad
Q_R(\mathcal A_R)\ge\eta_0,\\
\mathcal K_R(S)=
 \sum_{\substack{x,y\in S\\|x-y|_\infty<R}}G_c(x-y),\qquad
D_R(S)=\frac{R^3}{\lambda_R N^2}\mathcal K_R(S).
\end{gathered}
\tag{NKA2}
\]
\(Q_s=\{|x|_\infty\le s\}\)。所有点对有序，全部 \(x=y\) 项均在 \(\mathcal K_R\) 中。对角部分正好是 \(D_R^{\rm on}=R^3/(\lambda_R N)\)。本节点的未完成目标仍是
\[
\sup_{R\ge R_*}E_{Q_R}[\mathbf1_{\mathcal A_R}D_R]<\infty .
\tag{NKA3}
\]
旧 NCP 的均匀 counting pair 不能免费换成物理 marks。本稿完全不用那种换法。

## 2. 先行归属与形成边界

NL 的有限原组件因子分解、NT-stability 的精确有限记录密度，已经包含下面有限式的全部结构。NT-remainder 的 NT8–10 已保留一阶 even 回路余项及各边占据差；LC 的 LC7–13 已证明固定短回路下该余项与 native 均值的比较。这些均为旧结果。普通 Laplace 积分、Tonelli、GKS 单点占据比较及 Gaussian 求和也不是新发现。

本节点做的具体工作是：把所需全局变温密度落实到两种实际无限自由态的**完整有限 native 记录法**，给出只含有限 spin observable 的密度因子；把整个同事件、同临界核、同随机 \(N^{-2}\) 的均值写成精确热积分；支付积分在一个明确趋零温度窗外的贡献。最后一项是该积分表示的局部结论，不是全均值费用改善。第 9 节如实保留窗内问题。

作者是旧 NE、NMT、NSM、NCP 的作者，也曾是 OGM、SCF、OLC 的指定非作者审者。本次推导没有接受 repeated 的 MC8 或其他形成中稿的公式。Parent 只给原核平均方向与 checkpoint 范围，未提供下面证明。 初次版本保存后，parent 校正“减小逆温是物理升温”的术语；本 v2 统一采用“全局降耦合”，数学参数与证明未改变。source_split_review 未参与本节点形成，也未收到本节点的预冻结证明步骤。没有继承或新增任何祖先审票。

形成顺序是：OLC 最终审票冻结后、其实际作者接收等待期间开始独立考虑原核平均的热参数表示；实际接收闭合后继续查重和补足证明。NL、NT-stability 的旧缓存被重新读取；随后新 GET 仅读到固定旧源的 NT-remainder 和 LC。推导和阅读均没有回填进已经冻结的 OLC、NCP、NSM、NMT 历史。没有数学计算程序、图枚举、CAS、模拟或 Monte Carlo；Python 只经 uv 用于字节、哈希和来源记录。

## 3. 全局降耦合的有限记录密度：逐因子重现旧有限公式

令 \(\tau_c=\tanh\beta_c\)，对每个有限 \(u>0\) 取
\[
\tau_u=e^{-u}\tau_c,\qquad
\beta(u)=\operatorname{arctanh}\tau_u<\beta_c .
\tag{NKA4}
\]
\(u\) 是 high-temperature tangent 的全局衰减参数，不是 Gaussian observation time。辅助实验改变全图的耦合，但保留同一 \(w_R\)。记其无限自由相关、源势、实际方差和 native 记录法为 \(G_u,F_{R,u},V_{R,u},Q_{R,u}\)。\(Q_{R,0}=Q_R\)。每个 \(Q_{R,u}\) 的有序 marks 使用自己的 \(w_aw_bG_u(a-b)/V_{R,u}\)，不能仍把 \(V_R\) 放进它的概率定义。

先固定有限自由盒 \(H\)，同一源在盒内原样限制。令
\[
\mathcal P_H(\tau)=
 \sum_{\substack{\eta\subset E(H)\\\partial\eta=\varnothing}}\tau^{|\eta|},
\qquad
d_{\beta,H}(S)=\frac{\mathcal P_{H\setminus S}(\tanh\beta)}
                        {\mathcal P_H(\tanh\beta)} .
\]
对兼容的完整记录 \(\omega=(a,b,S,\xi)\)，\(\xi\) 在 \(S\) 上连通、边界为 \(a\triangle b\)；marked singleton 按前述空图约定。所有 crossing odd edges 被规定为零，内部每条未列入 \(\xi\) 的边也为偶。其外部是 \(H\setminus S\) 上的任意 even 图。因此
\[
Q_{\beta,H}(\omega)=
 \frac{w_R(a)w_R(b)(\tanh\beta)^M}{V_{\beta,H}}\,
 d_{\beta,H}(S).
\tag{NKA5}
\]
这里是奇图分区函数，不是省略 cosh 因子后对完整整数 counts 求导。对当前 marginal，整数偶/奇求和的共同 cosh 因子确实取消；额外 vacuum 已被合法边缘化。NKA5 与 NL / NT-stability 的旧有限记录因子分解相同，包括重复根、空 exterior 和零 crossing。

令
\[
\kappa_{H,u}(S)=\frac{d_{\beta_c,H}(S)}{d_{\beta(u),H}(S)}
 =\frac{\mathcal P_H(\tau_u)/\mathcal P_H(\tau_c)}
        {\mathcal P_{H\setminus S}(\tau_u)/
                      \mathcal P_{H\setminus S}(\tau_c)} .
\]
NKA5 逐项相除给
\[
\frac{dQ_{R,u,H}}{dQ_{R,H}}(\omega)
 =\frac{V_{R,H}}{V_{R,u,H}}\frac{e^{-uM}}{\kappa_{H,u}(S)},
\qquad
\frac{dQ_{R,H}}{dQ_{R,u,H}}(\omega)
 =\frac{V_{R,u,H}}{V_{R,H}}e^{uM}\kappa_{H,u}(S).
\tag{NKA6}
\]
既不丢源方差比，也不倒转 \(\kappa\) 的方向。

## 4. 全局无限态通过有限局部因子定义，不用无限 partition quotient

对固定非空有限 \(S\subset\mathbb Z^3\)，令 \(\mathcal I(S)\) 为至少一个端点在 \(S\) 的全部原 lattice edges，\(m_S=|\mathcal I(S)|\)。它包含内部边与边界边。自由盒 \(H\) 足够大后包含这些边。以归一化 spin partition \(\widehat Z_H=2^{-|H|}\sum_\sigma e^{\beta\sum_{e\in E(H)}\sigma_e}\) 计算，把 \(\mathcal I(S)\) 的耦合全部置零会留下 \(H\setminus S\) 和 \(S\) 中的孤立自旋。于是
\[
d_{\beta,H}(S)=
(\cosh\beta)^{m_S}
 E_{\mu_{\beta,H}}\exp\!\left[-\beta
          \sum_{e=xy\in\mathcal I(S)}\sigma_x\sigma_y\right].
\]
固定 \(S,\beta\) 取实际自由耗尽，得到有限局部可观测量
\[
d_\beta(S)=
(\cosh\beta)^{m_S}
 E_{\mu_\beta^{\rm free}}\exp\!\left[-\beta
          \sum_{e=xy\in\mathcal I(S)}\sigma_x\sigma_y\right],
\quad
(1+\tanh\beta)^{-m_S}\le d_\beta(S)\le1 .
\tag{NKA7}
\]
下界来自指数至少 \(e^{-\beta m_S}\)，上界由有限 even partition 包含关系传递。此定义没有两个无穷分区函数相除，也不是整幅无限 spin 配置的 Radon–Nikodym 导数。

临界 \(Q_{R,H}\to Q_R\) 的完整 marked native 记录 TV 是已采用 NSR §6 / NMT 的原法合同。对每个固定 \(u>0,R\)，可直接补足辅助亚临界记录的同种通过：旧亚临界 sharpness 合同给 \(\chi_u=\sum_zG_u(z)<\infty\)，故
\(\|F_{R,u}\|_2\le\chi_u\|w_R\|_2<\infty\)。有限图旧 augmented singleton 公式和 \(S\subseteq C\) 给
\[
Q_{R,u,H}(S\cap D^c\ne\varnothing)
 \le\frac{1}{V_{R,u,H}}\sum_{x\notin D}F_{R,u,H}(x)^2
 \le\sum_{x\notin D}F_{R,u}(x)^2 .
\tag{NKA8}
\]
盒取包含原点；因 \(w_R(0)=1\)，\(V_{R,u,H}\ge1\)。最后的尾随有限 \(D\uparrow\mathbb Z^3\) 趋零。\(S\subset D\) 时有序 marks 和内部 odd 图只有有限种可能，故这是完整 native 记录的紧性。NKA5、局部自由态收敛及 \(V_{R,u,H}\uparrow V_{R,u}\) 给每个固定记录的概率极限；紧性使极限总质量为一并给 countable-record TV。它正是由亚临界原 current 实验取得的 native pushforward，而不是另外挑选的 law。

因此对每个固定 \(R,u>0\)，两个实际完整 native 记录法有相同的正支撑，且
\[
\boxed{\quad
\kappa_u(S)=\frac{d_{\beta_c}(S)}{d_{\beta(u)}(S)},\qquad
\frac{dQ_{R,u}}{dQ_R}(\omega)
 =\frac{V_R}{V_{R,u}}\frac{e^{-uM}}{\kappa_u(S)},\qquad
\frac{dQ_R}{dQ_{R,u}}(\omega)
 =\frac{V_{R,u}}{V_R}e^{uM}\kappa_u(S).
\quad}
\tag{NKA9}
\]
支撑相同来自 \(w_R>0,\tau_u>0,d_\beta(S)>0\)，包括 \(a=b\) 记录。此处没有声称对 \(R,u,S\) 一致有界的密度，也没有声称整个无限 current 或 spin 法相互绝对连续。NT-stability 的无限紧性证明采用有限扰动边集；这里的全局通过使用亚临界的可求和占据尾，不能直接冒用那个有限边集乘积下界。

## 5. 保留的 even 因子方向与一个显式短回路上界

为核对方向，固定有限图和同温度参数 \(\tau\)。对 present edge \(e=xy\)，旧 NL / NT-remainder 的单点占据公式是
\[
p_H^\mathrm{ev}(e)=
 \frac{\tau\,[G_H(x,y)-\tau]}{1-\tau^2}.
\]
GKS 保证删除顶点或边只会减小同一 surviving edge 的该占据概率。因此在全局衰减参数 \(v\) 下
\[
\frac{d}{dv}\log d_{\beta(v),H}(S)
 =E^{\rm ev}_{H,v}|\eta|
  -E^{\rm ev}_{H\setminus S,v}|\eta|\ge0 .
\]
这立即给 \(0<\kappa_u(S)\le1\)。这里没有整个 parity 图的 FKG 或 stochastic domination 断言。

还可保存一个显式正因子。给 \(\mathcal I(S)\) 中每条 lattice edge 选一个包含它的单位四边形，先让 \(H\) 包含所有这些固定四边形。单独四边形的 even 图只有空图和全环，其该边占据概率为 \(\tau_v^4/(1+\tau_v^4)\)。GKS 比较到完整 \(H\) 后，每条被删除的边至少贡献这个数；所有 surviving edge 的差均非负。有限积分再取盒极限给
\[
\boxed{\quad
0<\kappa_u(S)\le
 e^{-m_S\gamma(u)},\qquad
\gamma(u)=\frac14\log\frac{1+\tau_c^4}
                           {1+\tau_c^4 e^{-4u}}>0 .
\quad}
\tag{NKA10}
\]
各四边形可以重叠，因为这里相加的是各边的一点期望下界；没有把相关的回路事件概率相乘。此式只是把旧 NT10 的非负占据差保留并积分的直接推论，不宣称回路比较的新先行权，也不把旧 LC 的平均余项误说成样本逐点比较。

对每个有限非空 \(S\)，按三个坐标方向逐条 lattice line 计数，每一方向的内部边数至多 \(N-1\)，故 \(|E(S)|\le3N-3\)。因此
\[
M\le3N-3,\qquad m_S=6N-|E(S)|\ge3N,\qquad
e^{-u(3N-M)}\kappa_u(S)\le e^{-3u-3\gamma(u)N}.
\tag{NKA11}
\]
marked singleton 有 \(N=1,M=0,m_S=6\)，也在这些式内。有限盒触边记录不被擅自认为有完整四边形；上述 NKA10 先固定有限 \(S\) 再放大盒，最后才用于实际无限记录。

## 6. 原随机逆平方核的精确热积分

恒等式 \(N^{-2}=9\int_0^\infty u e^{-3uN}\,du\) 与 NKA9 给
\[
\boxed{\quad
E_{Q_R}[\mathbf1_{\mathcal A_R}D_R]
 =\frac{9R^3}{\lambda_R V_R}\,
   \mathscr J_R,\qquad
\mathscr J_R=
 \int_0^\infty u V_{R,u}
 E_{Q_{R,u}}\!\left[
   \mathbf1_{\mathcal A_R}\mathcal K_R(S)
   e^{-u(3N-M)}\kappa_u(S)\right]du .
\quad}
\tag{NKA12}
\]
逐 \(u\) 的换法先保留完整 NKA9；\(e^{-3uN}\) 乘其 \(e^{uM}\) 才产生显示的指数。不能漏掉 \(\kappa_u\) 或 \(V_{R,u}/V_R\) 后仍称等式。每个 \(Q_{R,u}\) 内的 \(\mathcal A_R,\mathcal K_R,\lambda_R,\ell_R,w_R\) 仍用**原临界**定义，特别是核为 \(G_c\)，事件阈值没有重新用 \(G_u\) 调整。

可正当交换的理由很直接：完整有限记录的概率是有限盒解析概率的逐点极限，因此对 \(u>0\) 可测；记录空间可数，各求和和积分均非负。Tonelli 适用，不需要任何尚未支付的一致矩。固定 \(R\)，\(0\le\mathcal K_R\le N^2\)，原左侧至多 \(R^3/\lambda_R<\infty\)，也就证明右侧精确积分有限。用 \(\mathcal K_R=N\) 单独代入同一计算，恰好给对角贡献 \(E_{Q_R}[\mathbf1_{\mathcal A_R}R^3/(\lambda_R N)]\)。对角和有序 multiplicity 没有被积分消去。

## 7. 一个可定量支付的局部结论：温度窗外贡献

为使窗真正趋零，先从已采用的 NMT / NSM 确定性输入抽出两个短推论，而不添临界幂律假设。NMT §3.2 已从临界有限集合 sharpness 判据给
\(\sum_{|z|_\infty=n}G_c(z)\ge(6\tau_c)^{-1}\)。
在 \(n\le R\) 的不交整数壳上 \(w_R(z)\ge e^{-3/2}\)，所以
\[
\lambda_R\ge cR .
\]
另一方面，精确 Gaussian completion of squares 给
\[
\sum_xw_R(x)w_R(x-z)=
 e^{-|z|_2^2/(4R^2)}
 \sum_x e^{-|x-z/2|_2^2/R^2}
 \asymp R^3e^{-|z|_2^2/(4R^2)}
\]
且常数对 lattice shift \(z/2\) 一致。结合旧 \(V_R\le C R^3\lambda_R\)，得
\(\lambda_{\sqrt2R}\le C\lambda_R\)。旧 NSM7 的 \(G_c(z)\le C/(1+|z|_\infty)\) 于是对任意 \(r\ge1\) 给
\[
\mathcal B_R\le
 C(1+r)+\frac{C\lambda_{\sqrt2R}}{1+r}
 \le C(1+r)+\frac{C\lambda_R}{1+r}.
\]
前项直接对 \(G_c^2\) 作三维壳计数；后项只对一个因子用 \(G_c\le C/(1+r)\)。取 \(r=\sqrt{\lambda_R}\)，得到
\[
\boxed{\quad
\lambda_R\ge cR,\qquad
\mathcal B_R\le C\sqrt{\lambda_R},\qquad
\ell_R\ge c\sqrt{\lambda_R}\ge c\sqrt R .
\quad}
\tag{NKA13}
\]
这些是旧实际二点估计的直接提取，不是新的临界指数结论；\(\eta_R=\lambda_R/\mathcal B_R^2\) 仍可向上发散。

对任意固定 \(a>0\) 令
\[
n_R=b_0\ell_R,\qquad
u_R^{(a)}=\frac{(a+4)\log R}{3n_R}
 =O_a\!\left(\frac{\log R}{\sqrt R}\right)\longrightarrow0 .
\tag{NKA14}
\]
\(\mathcal A_R\) 上 \(N>n_R\)，只用了 \(w_R\le1\)。把 NKA12 的 \(u\)-积分限制到 \([v,\infty)\)，再逐 \(u\) 用完整密度返回原 \(Q_R\)，得到**精确**尾项
\[
\begin{split}
&\frac{9R^3}{\lambda_RV_R}\int_v^\infty uV_{R,u}
 E_{Q_{R,u}}\!\left[
 \mathbf1_{\mathcal A_R}\mathcal K_R
 e^{-u(3N-M)}\kappa_u\right]du\\
&\hspace{12mm}=
 E_{Q_R}\!\left[
 \mathbf1_{\mathcal A_R}D_R(1+3vN)e^{-3vN}\right].
\end{split}
\tag{NKA15}
\]
这再次保留随机 \(N\)，没有平均分母。函数 \((1+x)e^{-x}\) 在 \(x\ge0\) 递减，\(D_R\le R^3/\lambda_R\)、\(\lambda_R\ge1\)，故取 \(v=u_R^{(a)}\) 给
\[
\boxed{\quad
0\le \text{NKA15 at }v=u_R^{(a)}
 \le \frac{R^3}{\lambda_R}
 [1+(a+4)\log R]R^{-(a+4)}
 \le C_aR^{-a}.
\quad}
\tag{NKA16}
\]
常数依赖固定模型、旧事件常数及 \(a\)，不依赖实 \(R\)。这实际支付了原同事件、同核、原归一化均值中的一个非负积分部分。它没有断言 \(Q_R\) 的某个新高概率事件，也没有把温度窗外的小贡献推成全部均值有界。NKA16 不需要丢掉 \(\kappa\)；反而使用完整密度精确返回原法。NKA10 是另外保留的显式因子核对，不是把 NKA16 伪装成一次新的回路增益。

## 8. 为什么目前仍只恢复旧总费用

这里记录实际尝试的上界及其停止点。旧 source-uniform augmented two-visit 公式在每个辅助实际 \(Q_{R,u}\) 下给：对 \(x\ne y\)，
\[
Q_{R,u}(x,y\in S)\le
 \frac{F_{R,u}(x)F_{R,u}(y)}{V_{R,u}}\,
 h_u(x-y),\qquad h_u(z)=\frac{2G_u(z)}{1+G_u(z)}.
\]
\(x=y\) 单独使用准确 augmented singleton \(F_{R,u}(x)^2/V_{R,u}\) 及 \(S\subseteq C\)；设 \(h_u(0)=1\) 后同式覆盖对角。这里没有对 native 本身宣称 singleton 等式。

定义包含有序和对角的确定性求和
\[
\mathscr C_R(u)=
 \sum_{\substack{x,y\in Q_{M_0R}\\|x-y|_\infty<R}}
 F_{R,u}(x)F_{R,u}(y)G_c(x-y)h_u(x-y).
\]
NKA11 及 \(N>n_R\) 给可检查的有限上界
\[
E_{Q_R}[\mathbf1_{\mathcal A_R}D_R]
 \le\frac{9R^3}{\lambda_RV_R}
 \int_0^\infty u e^{-3u-3\gamma(u)n_R}
                    \mathscr C_R(u)\,du .
\tag{NKA17}
\]
但若只使用目前确定的 \(F_{R,u}\le F_R\le\lambda_R\)、\(G_u\le G_c\)，则
\(\mathscr C_R(u)\le C_{M_0}R^3\lambda_R^2\mathcal B_R\)。
\(\gamma(u)\ge c\min(u,1)\)，故
\(\int_0^\infty u e^{-3u-3\gamma(u)n_R}du\le Cn_R^{-2}\)
（取 \(R_*\) 使 \(n_R\ge1\)）。于是 NKA17 只给
\[
E_{Q_R}[\mathbf1_{\mathcal A_R}D_R]
 \le C\frac{R^3\mathcal B_R^3}{\lambda_R^2}=CK_R .
\tag{NKA18}
\]
它也是旧 NSR 原试探能量、同事件质量下界可直接给出的费用，不计新增。旧 NSM23 的更好可选费用
\[
\mathcal H_R=
 \min\left\{
 \frac{R^3\mathcal B_R^{1/3}}{\lambda_R^{4/3}},
 \frac{R^3\mathcal B_R}{\lambda_R^{3/2}}\right\},\qquad
E_{Q_R}D_R\le C\mathcal H_R
\]
仍原样有效；不能把 NKA18 称为对 NSM 的改进。保留 \(F_{R,u}\le\chi_u\) 或临界/亚临界交叉核本身给了一个可能更细的表达，但本节点没有证明其积分小到统一常数。本段不构造任何费用发散反例，也不声称这些已知估计在逻辑上排除了进一步利用。

## 9. 精确留下的联合问题及极限顺序

令 \(\mathscr J_R^{\rm near}\) 为 NKA12 中 \(0<u<u_R^{(a)}\) 的原积分。由 \(V_R\asymp R^3\lambda_R\) 和 NKA16，
\[
E_{Q_R}[\mathbf1_{\mathcal A_R}D_R]
 =\frac{9R^3}{\lambda_RV_R}\mathscr J_R^{\rm near}
       +O_a(R^{-a}),\qquad
\sup_R\frac{\mathscr J_R^{\rm near}}{\lambda_R^2}<\infty
\ \Longleftrightarrow\ \text{NKA3}.
\tag{NKA19}
\]
这只是已付尾项之后的准确剩余量，不是已经验证的新充分费用条件。它要求在实际 \(Q_{R,u}\) 下共同控制 \(\mathbf1_{\mathcal A_R}\)、完整 \(\mathcal K_R(S)\)、\(M,N\) 和有限局部因子 \(\kappa_u(S)\)。同一 \(N^{-2}\) 已精确编码在积分里，不能再以 \(EN\)、mass-biased sample 或另选 marks 替代。

全部极限顺序为：固定原实 \(R\)；对每个固定有限 \(u>0\) 取实际自由外盒极限，用上述紧性和有限记录因子构造/识别辅助法；在已定义的可数记录概率空间上作非负积分；然后才令所有实 \(R\to\infty\)。没有要求一个同时对 \(u\downarrow0,R\uparrow\infty\) 一致的外盒阈值，没有先把临界核换成辅助核，也没有把局部 spin 因子的定义变成无限外域重新采样。

结论：本 checkpoint 保留了一个正确的全局原记录变换和温度窗外局部支付；**近临界联合核平均、NE7 的一阶常数、原正第四振幅仍 OPEN**。即使将来支付 NKA3，也只通过旧 NE 的容量桥梁推进这一 Gaussian 探针的原第四振幅；完整 input/problem.md 仍另需固定纯幂归一化、全部实 Schwartz 混合矩、唯一非 Gaussian 场、OS/cluster 和完整 Möbius/SCT。没有把 Gaussian 路线探针当作原题对测试函数的缩减。

## 10. 本人实际来源阅读账

下列是本节点实际接触的固定对象；配套 JSON 绑定完整路径及五身份。旧全文自读、旧审票接收与本次新读分开记录。所有大输出中的截断部分均不算全文，两个新 GET 主稿已以本地明确分段重新补齐。

| 来源 | 固定实际 Git blob | 本节点实际读深与用途 |
|---|---|---|
| 自己的 NE | 75d39f5daf4901c0fd90d7eeca48bb3f86bc4605 | 旧作者全文；本次新读 34–175 /245 LF。原核、原事件与 NE7 接口；不是新审票。 |
| 自己的 NMT | 5ad7e458f64370f09736db1a2f332cbbea56b368 | 旧作者全文 596 LF、完整旧票实际接受。本次新读 110–185、272–344、441–479、531–549；其余 keyword 命中不算新全文。采用实际自由态、NMT9、§3.2 shell/亚临界合同和旧费用。 |
| 自己的 NSM | aecdbcb60a4e69e9aaf3e136673261de6bc8b415 | 旧作者全文与最终票已实际接受；本次新读 13–113、221–309 /398 LF。全局 IR 与原一阶费用，未扩称新独审。 |
| 自己的 NCP | 927ae2636b0ccf5376c764bfde22bc1b9783519c | 旧作者全文且旧一票已接收；本次新读 17–104 /311 LF，核对完整记录和 counting-pair/physical-mark 区分。 |
| NL | 5a655cef5f95786339d43bf84fb954cc78f46f44 | 本次全文 254 LF；有限组件衰减因子与旧全局标量 Laplace。其 review/acceptance 本次未新全文读。 |
| NT-stability | 061dd86b6e29d1aa0fbcb857847657b730da735a | 本次 1–100、101–170、171–291，全文 291 LF；精确有限密度和其 compact infinite passage 的边界。其审票/接收本次未读。 |
| NSR canonical | 9c8cc1e49bb6b2d27d25e730c8225e567921865b | 先前 NMT 阶段全文与相关原审来源已读取；本次新读 1–255、400–446 /499 LF，保留原两访问与完整记录通过合同。本次不声称新全文 499 LF。 |
| AF partial cache | d9cd16728fea060eb48e8331978214902984366d | 本次完整读这个 180 LF 切片，母本只有 1–180 范围；母本 canonical blob f7bbb2df5a3564f5a1886cceb7c6ca329ee80406。用于有条件 parity 变换查重，不采用其未读后半或审票。 |
| NT-remainder | 4ecd4d23b52fc9326c8d4e9a282d04e1aca5e241 | 新 GET 固定 blob，随后 1–135、136–255 完整读 255 LF。NT7–10 的先行归属；本次未读其联合 review/作者接收。 |
| LC | c42331913f51be6e0495060f1922cbb256f16486 | 新 GET 于固定 19160… ref，完整读 166 LF。固定回路余项比较的查重；本次未读联合 review/作者接收。 |

NL、NT-stability 的固定 source ref 为 19160e9dede421565ba20ad4490b228bbfda5ea0；其本地缓存位于 ne7-source-33001。这个目录名不改变每件旧源本身的 ref。NSR canonical 是先前已绑定的 3.3.10 对象，不把其历史数学 freeze 与 canonical 状态段字节混同。NT-remainder 新只读地址为 https://api.github.com/repos/TheorySwampland/ising-model/git/blobs/4ecd4d23b52fc9326c8d4e9a282d04e1aca5e241 。LC 新只读地址为 https://github.com/TheorySwampland/ising-model/blob/19160e9dede421565ba20ad4490b228bbfda5ea0/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/fixed-cycle-native-remainder-comparison.md 。

这个有限查重不声称全库或全球首创，也不把主稿上写有 review 链接当作自己已经全文读了该票。NKA5–12 的必要有限计数及新增全局记录通过在本文自足写出；亚临界 finite susceptibility 和原临界 complete-record TV 仍是明确继承的既有合同。只新写 scratch；所有旧候选、旧审票、实际接收、repo 和 remote 都未修改。

