# 第113批：真实有限观测中的非局部压缩与奇偶能量差

Ising 3.3.3 · 2026-10-09 UTC · 原始目标：**OPEN**。

本批采用 [NLC 主稿](../work/nonlocal-compression-and-odd-even-deficit.md)和[完整非作者复核](../work/review-nonlocal-compression-and-odd-even-deficit.md)。NLC 是本批的导航简称；冻结主稿的 OC1–25 标签原样保留，与旧 NS original-completion 的 OC 稿不是同一对象。结论是一个完全有限、保持原自旋法则的反例：两个嵌套的 q-only 记录可以同时满足“粗记录奇偶能量差超过原 Binder 缺陷”和“细化使这个差严格下降”。

它明确限制了复用 deficit 证书的范围。原来合法坐标揭露和独立单点似然的结论保留；仅有 q-only、replica 对称和来自真实物理 Gaussian 商观测，不足以把该证书传给任意多点压缩。这个反例没有否定无限三维临界 Ising 的非高斯共形极限。

## 1. 原目标与当前缺口

任务仍是固定临界自由边界最近邻 Ising Z³：以同一个 \(1/2<\Delta_\sigma<1\) 和固定正纯幂规范，在全部实网格上建立唯一的强 \(\mathcal S'\) 全场极限与全部 Schwartz 混合矩；证明非高斯、指定 OS/Euclidean/聚类性质、离对角光滑相关层级和指定二点规范，以及完整可容许 Möbius/特殊共形协变，或严格否定这些原量词中的要求。各 unit 的结论按其证明和假设判断。

已采用的 [第111批 CGP](../../../../../output/continuation-completed-geometry-2026-10-09.md)支付原完成质量的确定时空截断和精确 pin 混合接口；单射线的发散只是所用上界的费用障碍，不能倒推实际费用下界。[第112批 SWQ](../../../../../output/continuation-observation-supported-windows-2026-10-09.md)在既定 SQ、缺陷趋零分支上支付全部确定观察集中的有符号支撑源二次预测，并与并发 NC/NQ 的近完整结果明确去重。原生记录的正幅度、Binder 正下界、纯幂规范、唯一全场和共形结论均未因此完成。新的四阶矩探索尚未作为本批定理采用。

## 2. 一个保持全部原始规范的有限实验

取八顶点
\[
a=(0,0,0),\ x=(1,0,0),\ b=(1,1,0),\ z=(0,1,0),
\quad c=(-1,0,0),\ y=(-2,0,0),\ d=(-2,-1,0),\ v=(-1,-1,0).
\]
其诱导立方图恰有九条边 \(ax,xb,bz,za,cy,yd,dv,vc,ac\)：两个方环由一条桥相连。每条边耦合为同一个固定有限 \(\beta>0\)。取该有限图上两份独立的原自由零场自旋 \(\sigma,\tau\)，令
\[
X=\sigma_a+\sigma_b+\sigma_c+\sigma_d,\quad
X'=\tau_a+\tau_b+\tau_c+\tau_d,\quad q_i=\sigma_i\tau_i,
\quad C=EX^2,\quad \delta=\frac{3C^2-EX^4}{2C^2}.
\]
\(C,\delta\) 始终是同一原四点源的矩，所有重复指标保留，不能替换成条件源、FK 倾斜源或新噪声源的规范。

对真实记录 \(\mathcal O\) 定义
\[
T_d=XX'/C,\qquad T_m=X^2/C-1,\qquad
D(\mathcal O)=\|E[T_d\mid\mathcal O]\|_2^2-\|E[T_m\mid\mathcal O]\|_2^2.
\]
这里的 \(D\) 是对全部原记录输出取期望后的两个能量之差。每个能量单独仍满足条件期望的数据处理；本批否定的是它们之差的一般单调性。

暂时硬观察六点核心 \(H=\{a,b,z,c,d,v\}\) 的 \(q_H\)。按源点颜色分解 \(X=X_++X_-\)。replica 交换保持任何 q-only 记录的条件核，消去 \(E[X_+X_-\mid\mathcal O]\)。若
\(A=E[X_+^2\mid\mathcal O]\)、\(B=E[X_-^2\mid\mathcal O]\)，则
\[
D(\mathcal O)=1-\frac4{C^2}E[AB].
\]
对嵌套、含同一硬核心的记录，细化增量因此是
\(-4E\operatorname{Cov}(A_{\rm fine},B_{\rm fine}\mid\mathcal O_{\rm coarse})/C^2\)。
没有删除偶能量或把条件协方差的符号当作逐输出的全局缺陷界。

## 3. 真实通道分母与严格负增量

在 \(x,y\) 放独立 BSC，可靠度 \(\theta\in(0,1)\)，输出 \(S_x,S_y\)。令
\[
E_\varepsilon=\{q_a=q_b=q_z=\varepsilon,\ q_c=q_d=q_v=-\varepsilon\},
\quad E_*=E_+\cup E_-,\quad \Pi=S_xS_y,\quad k=\theta^2.
\]
细记录 \(\mathcal F_1=(q_H,S_x,S_y)\)。粗记录保留 \(q_H,\Pi\)，只在 \(E_*\cap\{\Pi=-1\}\) 擦掉两个单独的 bit，其他历史完整保留；用明确零哨兵实现。这是确定的非局部压缩，并与全部颜色同时反转相容。

主稿直接计算原配分函数和原事件概率。记 \(t=\tanh\beta\)，则
\[
Z_\beta=2^8\cosh^9\beta(1+t^4)^2,\quad
r_2=\frac{2t^2}{1+t^4},\quad
C=4+4r_2+2t(1+r_2)^2.
\]
令 \(s=\tanh(2\beta)\)、\(\mathscr R=(1+s^4)/(1-s^2)\)、
\(m=(\mathscr R-1)/(\mathscr R+1)\)，以及
\[
\Delta=\frac{2s^2}{1+s^4}-s^2>0,\qquad
p_*=P(E_*)=\frac{2[16\cosh^2(2\beta)(\mathscr R+1)]^2}{Z_\beta^2}>0.
\]
原两个 replica 到 \((\sigma,q)\) 是双射，所以分母就是 \(Z_\beta^2\)，没有另加 allocation 常数。

在 \(E_+\) 下 \(q_x,q_y\) 独立且均值为 \(m,-m\)。实际 parity 负输出加入似然 \(1-kq_xq_y\)，归一化为 \(1+km^2\)；条件概率是 \((1+km^2)/2\)。其条件协方差恰为
\[
\operatorname{Cov}(q_x,q_y\mid E_+,\Pi=-1)
=-\frac{k(1-m^2)^2}{(1+km^2)^2}.
\]
细化被擦掉的 bit 时，两颜色源平方的条件均值具有同方向、同大小的变化。因此奇预测增量为零，偶预测增量严格为正；将两种核心颜色事件及其原概率一起积分得到
\[
D(\mathcal F_1)-D(\mathcal F_0)=-\gamma,\qquad
\gamma=\frac{2p_*\Delta^2k(1-m^2)^2}{C^2(1+km^2)}>0.
\]

还必须确定整个细实验的基准，而不只是这个 gate。主稿在每一种硬核心历史下，直接消去两个无源度二顶点 \(x,y\)，保留其实际 one-site 输出似然。所得核心自旋权重按两颜色分解，故
\[
E[A_{\mathcal F_1}B_{\mathcal F_1}]=E[X_+^2X_-^2]
=\frac{EX^4-C^2}{8}.
\]
所以 \(D(\mathcal F_1)=\delta\)，而 \(D(\mathcal F_0)=\delta+\gamma\)。这一步覆盖所有输出历史，未用仅在 gate 成立的因子化代替全局等式。

## 4. 六个硬 bit 全部替换为有限噪声

为核心的六个 \(q_h\) 各加独立 BSC，可靠度 \(\theta_L<1\)，得到 \(W_H\)。把上面的 gate 完全改成依赖观察到的 \(W_H\)，绝不再查询隐藏真值 \(q_H\)。得到同一有限实验的嵌套记录 \(\mathcal O_0\subset\mathcal O_1\)。

共同耦合下，六 bit 与硬核心不一致的概率
\(\varepsilon_L\le3(1-\theta_L)\)。对 \(|T|\le K\)，由有界变分表达
\[
\|E[T\mid R]\|_2^2=\sup_{|h|\le K}E[2Th(R)-h(R)^2]
\]
可知两个记录只在概率 \(\varepsilon_L\) 的事件上不同，预测能量之差至多 \(4K^2\varepsilon_L\)。这里 \(K=16/C\) 同时界住 \(T_d,T_m\)。选择有限噪声使 \(\varepsilon_L<\gamma/(32K^2)\)，即有
\[
\boxed{D(\mathcal O_0)>\delta+\gamma/2,\qquad
D(\mathcal O_1)-D(\mathcal O_0)<-\gamma/2.}
\]
这个转移不需要最小输出概率、条件密度一致收敛或任何无限体积极限。

每个 BSC 又是同一真实 paired Gaussian 通道的精确统计量：
\(Y=\sqrt r\,\sigma+N,\ Y'=\sqrt r\,\tau+N'\)，
\(S=\operatorname{sgn}(Y)\operatorname{sgn}(Y')\) 对 \(q\) 的可靠度为
\([2\Phi(\sqrt r)-1]^2\)。所有 site 的 \(r\) 都取有限正值；该 bit 可由物理商记录得到，误差在给定 q 下独立。直接 noisy-q Gaussian 的符号可靠度不同，未把两种实验相混。

## 5. 与其他 unit 的准确关系

原 query bridge 的坐标历史证书依赖 pinned allocation 的格结构。独立坐标 BSC/Gaussian 似然仍是一点因子的乘积；这里的 \(1-kq_xq_y\) 是不同的双点似然。因此不反驳合法坐标证书，也不把粗记录当成同费用的坐标 transcript。旧 two-terminal 复核已经标明任意 Markov 后处理不能自动继承缺陷界；本批新增的是满足原法则、真实有限物理噪声和立方诱导图条件的具体严格反例。

defect unit 的 source-conditioned color obstruction 使用其指定 FK 源连接倾斜；本批未引入该倾斜。AP/TP 的一端点、两端点积分和 replica 多项式属于既有机制，本批归还其来源信用。作者为选择多点方向所读的 peer 3.3.6 B14，不因列入来源账就被算作本批新证明前提或 root 的全文阅读。

因此下一步若用多点 q-only witness，必须重新证明它在真实输出法则下的完整两能量证书，或者保留足够的合法坐标信息。几何上把有限图嵌入 Z³，不能使该有限自由图成为无限临界边缘分布；把 \(\beta\) 设成临界数值也不改变这一点。没有声称参数统一的 gap、Gaussian 大源的正幅度、全商观测的失效、噪声 source-loop 支付或原问题的否定解。

## 6. 冻结、复核与实际接续

retained_profile_continuation 是唯一新数学作者；root 只提供问题和旧源导航。作者原件在 06:04:50 UTC 冻结后，native_query_intake 于 06:06:48–06:06:49 首次获取新证明，完整重构 OC1–25 与全部未编号论证，PASS，数学/范围/来源必修均为零，无作者澄清和修稿。四个原件的作者/复核终检时间为 06:14:26。旧作者和互相审过的祖先角色单独披露，不产生额外独立票。

root 对四件冻结原文共 1395 LF 的全文接收核查于 06:28:22 完成；这既不扩成新祖先审稿，也不把作者或审稿人读过的 peer 原文变成 root 全读。46 个归属明确的来源绑定、19 个唯一 path/ref 在真实未截断树上匹配。完整依据见[来源审计](../input/nonlocal-compression-source-audit.md)、[身份与作用账](../../../../nonlocal-compression-intake/source-identities.json)及[四件精确档案](../input/nonlocal-compression-intake/frozen-manuscripts.json)。

本批只新增本 unit 的文件，并对 ENTRY/README/status 作可逆纯插入；其余所有同 unit 并发流和其他 unit 叶子保留。规范稿只加入两行导航，冻结旧状态和全部数学字节不改。[第112批实际收据](../../../../publication-batch112.json)记录已发生的发布与全体正文读回；本批发布只有在实际非强制 CAS、完整树和各不可变正文核对后才记入后续实际收据。无数学程序、枚举、模拟或收到的 helper 执行。

原始非高斯共形目标仍 OPEN。继续研究的判断标准是：能否对固定原模型、原目标和实际观测法则增加一个此前缺失的定量结论。
