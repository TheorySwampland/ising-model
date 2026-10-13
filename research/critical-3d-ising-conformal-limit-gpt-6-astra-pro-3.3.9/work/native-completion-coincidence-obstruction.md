# 原 native 同分量补全桥梁：精确计数点法与原事件上的消失

2026-10-13 UTC。NCC-author-v1。唯一数学形成者 /root/overlap_subdivision_review。本文在 ET 交付后独立形成；parent 仅给研究方向和公开来源导航，未提供本文公式、证明或修补。当前 0 张独立审票，未来审者尚未指定，parent 尚未采用。

**本文只证成一条具体转移路线的障碍。** 若希望先把原单 current 的完整奇分量补全为正支撑分量，再仅在两个分量完全相同的分支上使用正支撑工具，那么该分支在原 native 事件上的概率和原归一化核均值都趋零。本文没有改善完整 NE7 均值，没有否定一般 switching、带完整似然的转移或原正第四振幅。

基础条件计数律与避免公式属于旧 ND (2)/(4)；cut partition 的双曲函数下界和投影等周分别是旧 OLC15/14 中已经使用的经典步骤。本文的限定组合是：对原同记录 N^-2 计数点法写出重合分支的精确密度，并证明它在原 A_R 和原 D_R 下消失。不是新发明这些基础公式，也不作全库或全球优先权声明。

## 1. 原法与两个不同的分量

先取有限零场铁磁图 H，边耦合 J_e>0，非零源 w>=0。以原有序概率 w_a w_b G_H(a,b)/V_w 抽物理 marks，再抽一个 current n，边界为 a triangle b。V_w=w^T G_H w。重复 marks 保留，不以它们代替计数点。

保留其完整奇分量记录
\[
 \omega=(a,b,S,\xi),\qquad N=|S|\ge1.
\tag{NCC1}
\]
xi 是 S 内实际奇边，连接 S；重复 marks 的空奇分量取 marked singleton。记 T 为同一 n 的完整正支撑根分量。再独立抽一个原全图零源 current m，记 C 为 n+m 的完整正支撑根分量。于是 S subset T subset C。这个辅助扩充不改变 omega 的原边际 Q_w。

设 partial_H S 为恰有一端在 S 的原图边，b_H(S)=|partial_H S|，并定义
\[
 \mathsf M_0=\{T=S\},\qquad \mathsf M_1=\{C=S\},\qquad
 b_J(S)=\prod_{e\in\partial_H S}\operatorname{sech}J_e.
\tag{NCC2}
\]
这里要求顶点分量相同，不要求内部整数计数或内部正边与 xi 相同。内部偶边的打开不影响该事件。

## 2. 原完整记录下的精确概率

以 Z_H^0 表示零源 current partition sum。条件任一有正概率的 omega，原 n 在穿越 S 的边上的整数计数彼此独立，均为偶数条件化 Poisson 权：
\[
 P(n_e=2j\mid\omega)=\frac{J_e^{2j}}{(2j)!\cosh J_e},
 \qquad j=0,1,\ldots,\quad e\in\partial_H S.
\tag{NCC3}
\]
这是旧 ND (2) 的实际法，下面重证所需独立性。给定整个奇边集后，每条边的整数和分别是 cosh 或 sinh，条件整数计数是乘积。完整记录只规定 S 内的奇图和所有 crossing parity 为零，外部仍对零源奇图求和；crossing 的偶数计数因子不涉及这些外部变量。因此再解除外部奇图条件仍保留 NCC3 的乘积法。m 与原整个实验独立，故在该条件后仍是全 H 的原真空 current。

因为 xi 已经连接全部 S，正支撑根分量逃出 S 当且仅当至少一条 crossing edge 打开。故
\[
 P(\mathsf M_0\mid\omega)=b_J(S),\qquad
 P(\mathsf M_1\mid\omega)=b_J(S)v_H(S),
 \quad
 v_H(S)=\frac{Z_{H\setminus\partial_H S}^0}{Z_H^0}.
\tag{NCC4}
\]
第二式中只删除 crossing edges，保留两块内部的全部耦合、顶点和源定义。它亦是旧 ND (4) 取查询集 H minus S 后的一个特例。不是把条件 exterior current 换成一个新的原抽样法。

两个图有同一顶点集，所以 current partitions 的 2 的顶点数次方与 spin partitions 的转换因子取消：
\[
 v_H(S)=E_{\mu_H}\exp\!\left[-\sum_{e=xy\in\partial_H S}
                                      J_e\sigma_x\sigma_y\right].
\tag{NCC5}
\]
在 cut 图的零场态中展开 crossing 因子。所有剩余 spin-product 期望非负；这是有限高温展开的正项性。保留空项给 Z_H^0/Z_cut^0 >= product cosh J_e。结合 NCC5 的逐样本下界，得到
\[
 e^{-\sum_{\partial_H S}J_e}\le v_H(S)\le b_J(S)\le1,
\qquad
 b_J(S)e^{-\sum_{\partial_H S}J_e}
 \le P(\mathsf M_1\mid\omega)\le b_J(S)^2 .
\tag{NCC6}
\]
因此固定有限记录的重合概率始终为正；结论是随原尺度消失，不是说此分支不可能。

## 3. 同记录随机 N^-2 的计数点法

在 omega 给定后，辅助抽 U,V 独立均匀于同一个 S，允许 U=V。它们是原 S 的计数点，不是重新选取 current 的物理源。其法是旧 NCP6–7：
\[
 {\cal U}_w(d\omega,u,v)
       =Q_w(d\omega)\frac{\mathbf1_{\{u,v\in S\}}}{N^2}.
\tag{NCC7}
\]
先抽 omega，再按 NCC3 的真实条件整数 law 和独立 m 补全；U,V 的条件随机性独立于补全。记 p_0(S)=b_J(S)、p_1(S)=b_J(S)v_H(S)，则精确联合法为
\[
 \widehat{\cal U}_w(d\omega,u,v,\mathsf M_i)
 =p_i(S)\,{\cal U}_w(d\omega,u,v),\qquad i=0,1.
\tag{NCC8}
\]
随机 N^-2、原 ordered pairs、全部 onsite 和物理 marks 全部保持。没有用独立的第二 native record 或去归一化计数替代它们。对任何原记录事件 E 和非负测试 h，
\[
 E_{\widehat Q_w}\!\left[
       \mathbf1_E\mathbf1_{\mathsf M_i}
       \frac{\sum_{u,v\in S}h(\omega,u,v)}{N^2}\right]
 =E_{Q_w}\!\left[
       \mathbf1_E p_i(S)
       \frac{\sum_{u,v\in S}h(\omega,u,v)}{N^2}\right].
\tag{NCC9}
\]
这是旧计数法与旧补全法的直接组合，不是一个新的 switching 恒等式。

若 Q_w(E)>0，条件重合后的记录边际相对于 Q_w(.|E) 的密度为
\[
 \frac{p_i(S)}{E_{Q_w}[p_i(S)\mid E]}.
\tag{NCC10}
\]
不能省去这一个实际 tilt。也不能反向误称它必有发散范数：若 p_i 在 E 上常数，该边际密度恰好为一。下面证明的是重合联合事件的实际概率消失。

## 4. 原三维临界事件和 finite-then-scale

保持原 beta_c、G_c 和所有充分大实 R：
\[
\begin{gathered}
 w_R(x)=e^{-|x|_2^2/(2R^2)},\quad
 \lambda_R=(G_c*w_R)(0),\quad V_R=w_R^T G_cw_R,\\
 {\cal B}_R=\sum_z e^{-|z|_2^2/(4R^2)}G_c(z)^2,\quad
 n_R=b_0\lambda_R/{\cal B}_R,\\
 {\cal A}_R=\{S\subset Q_{M_0R},\
                   \sum_{x\in S}w_R(x)>n_R\},\qquad Q_R({\cal A}_R)\ge\eta_0>0 .
\end{gathered}
\tag{NCC11}
\]
Q_s 是 sup 范数窗。b_0,M_0,eta_0 是旧 native 事件的固定常数，未重选源或阈值。

先固定 R，在自由盒 H 上使用 w_R restricted to H、实际 V_{R,H} 和原有限 pair-current law。事件、n_R 和后面的测试核仍使用 NCC11 的原无限临界量。令 H 包含 Q_(M0 R) 的全部外邻居；则事件上的 partial_H S 就是完整 Z^3 边界，不会漏掉自由边界外的边。

对任何有限非空 S subset Z^3，令 P_j 为垂直于第 j 轴的坐标投影。每条非空坐标纤维至少有两条离开 S 的边。因此
\[
 |\partial S|\ge2\sum_{j=1}^3|P_j|
                 \ge6|S|^{2/3}.
\tag{NCC12}
\]
后一式用 N^2<=|P_1||P_2||P_3| 和算术几何均值。为完整起见，三个投影的 0–1 矩阵 A_xy,B_xz,C_yz 满足 N<=sum A_xy B_xz C_yz；Cauchy–Schwarz 与 ||A^T B||_HS<=||A||_HS||B||_HS 将该和控制为三投影基数乘积的平方根。这就是旧 OLC14 所用经典投影证明；此处完整格边界给每条纤维两条边。

在 A_R 上有 N>n_R，因为 w_R<=1。令 c_beta=6 log cosh(beta_c)>0，有限盒中的 NCC4–6 给
\[
 P(\mathsf M_0\mid\omega)
       \le e^{-c_\beta n_R^{2/3}},\qquad
 P(\mathsf M_1\mid\omega)
       \le e^{-2c_\beta n_R^{2/3}}\quad(\omega\in{\cal A}_R).
\tag{NCC13}
\]
外盒极限没有新无限 partition quotient。对每个固定有限 S，NCC5 趋于原自由态的有限局部 observable
\[
 v_c(S)=E_{\mu_c}\exp[-\beta_c\sum_{e\in\partial S}\sigma_e].
\tag{NCC14}
\]
第一 current 的 crossing 乘积法从头不依赖外盒。旧完整 odd-record TV 给原 Q_R；在固定 R 的 A_R 上，可取的 marks、S 和 xi 只有有限多个，因此 NCC8–9 和 NCC13 可以逐记录通过到原无限态的真实局部补全法。这个局部 cylinder 足以判定 C=S，不要求证明 C 的总质量有限，也没有把源 R 与外盒极限同时变动。

对任意 E subset A_R，所有期望仍用原 Q_R 及上述真实辅助补全：
\[
\begin{split}
 \widehat Q_R(E\cap\mathsf M_0)
   &\le e^{-c_\beta n_R^{2/3}}Q_R(E),\\
 \widehat Q_R(E\cap\mathsf M_1)
   &\le e^{-2c_\beta n_R^{2/3}}Q_R(E).
\end{split}
\tag{NCC15}
\]
旧 NRK9–10 已无条件证明 lambda_R>=c R^(4/3)、B_R<=C sqrt(lambda_R)，故 n_R>=c R^(2/3)。NCC15 因而对全部充分大实 R 有 exp(-c R^(4/9)) 的上界。不假设临界幂存在，不取好尺度子序列。

## 5. 同一个原核均值：重合分支消失，完整费用未付

保持临界核、原截断、所有 ordered/onsite：
\[
 D_R(S)=\frac{R^3}{\lambda_R N^2}
       \sum_{x,y\in S}G_c(x-y)\mathbf1_{\{|x-y|_\infty<R\}},
 \qquad 0\le D_R\le R^3/\lambda_R.
\tag{NCC16}
\]
最后一个确定界只用 0<=G_c<=1 和同一个 N^2。它不是降低 NOM 的新总费用。

NCC9 和 NCC13 给原重合分支的完整均值
\[
\begin{split}
 0\le E_{\widehat Q_R}[
           \mathbf1_{{\cal A}_R}\mathbf1_{\mathsf M_i}D_R]
 &\le e^{-(i+1)c_\beta n_R^{2/3}}
                    E_{Q_R}[\mathbf1_{{\cal A}_R}D_R]\\
 &\le C R^{5/3}e^{-cR^{4/9}}\longrightarrow0,
 \qquad i=0,1 .
\end{split}
\tag{NCC17}
\]
第一行 i=0,1 分别使用一、二个 c_beta；第二行使用旧 lambda 下界，常数可统一。这不是把条件第一矩当二阶矩：整个 h=G_c、原随机 N^-2 的非负联合测试始终在 NCC9 内。

同时，真实补全的边际保持原 Q_R，故精确地有
\[
 E_{\widehat Q_R}[
       \mathbf1_{{\cal A}_R}\mathbf1_{\mathsf M_i^c}D_R]
 =\Theta_R({\cal A}_R)
   -E_{\widehat Q_R}[
       \mathbf1_{{\cal A}_R}\mathbf1_{\mathsf M_i}D_R]
 =\Theta_R({\cal A}_R)-o(1).
\tag{NCC18}
\]
这定位了该桥梁遗漏的量，没有估计它。没有宣称 Theta_R 收敛或有正下界。

## 6. 准确解释与未付范围

一种要求在正支撑工具中沿用同一个 S 和同一个 N，且靠 M_i 分支覆盖非消失原 A_R 质量的转移，不能成立：NCC15 否定其非消失覆盖，NCC17 还说明该分支的原核均值消失。这里 i=0 已阻断只补原 current 偶数计数的版本；独立真空进一步缩小该分支。

这不排除保留 S subset C 且分母仍为原 N 的条件补全估计。旧 ND/NSR 正是合法的这种方法；它们没有要求 C=S。也不否定保留完整 shape、额外 source sets、随机似然或多个 current 的其他 switching 比较。原物理 marks、native 记录与正支撑分量不是因为本结果而允许互换。

本文全程未改变温度；因此没有产生或省去 NKA 的热 RN 因子，也不把 NCC8 取代那个 RN。若以后在原降耦合积分内应用补全式，仍须各自重新保留实际 beta_u law、原临界测试核及全部旧 RN；本文没有支付那个近窗。

完整 NOM/NSM 费用没有被严格降低。原中心化同记录二阶项、高频、NE7/近窗一致常数、非消失原响应与正第四振幅仍 OPEN。原题的固定纯幂、全实网格、全部实 Schwartz 混合矩、同一非 Gaussian 场、OS/聚类、完整 Möbius/SCT 也仍 OPEN。

## 7. 实际来源范围与形成记录

| 来源 | 本轮实际读取 | 本文用途与不采用部分 |
|---|---|---|
| ND，fixed 19160e9d，blob 2186d695c361b01366f7b1431bf7e6ab36b7c829；本地 native-completion-coincidence-source-19160e9d/native-decoration-capacity.md | GitHub 精确主稿 327 LF 全文；此后本地 bytes 与该 blob 匹配。review/作者接受本轮未读 | (2)/(4) 条件律先行；本文实际使用的有限步骤全部重证。其条件幂律后果不作本文新前提 |
| NGP，native-counting-potential-and-centered-kernel-checkpoint.md | 本轮 1–180 LF 完整 | 原 Gaussian、A_R、N^-2 与原全记录合同；不继承其新全稿阅读 |
| NRK，native-repeated-mark-kernel-payment.md | 本轮 70–128 LF 两次完整 | NRK9–10 的既闭合无条件 lambda/B 界；不新增 DCP 论文阅读或祖先票 |
| OLC，original-lattice-cut-prior-fee-obstruction.md | 本轮 160–205 LF 完整 | 旧投影等周与 cosh cut 下界先行；不采用其静态费用为原响应界 |
| NCP，native-counting-pair-law-obstruction.md | 本轮 311 LF 全部合计读完；首次输出 §7 截断，随后 258–311 补齐 | 原计数点法与 reroot 支撑限制；没有单次完整读的伪称 |
| NKA-v2；ET main/freeze | 旧已闭合/已形成链；本轮只核绑定身份，本文不扩大其新读域 | 原 finite-record passing 合同；ET 是 0 费用增量记录，不作为新已审定理 |

ND 不以作者或 NSR 的阅读代替本人的阅读；其本轮未读独审链保持公开。本文只按有限自足重证使用该明确先行来源。其他本轮公开来源查重及真实读取界限写在伴随 freeze；它们均不是 NCC 数学前提。

两个私有 forming 节点保留：native-palm-switching-source-check-forming.md 与 native-completion-coincidence-forming-checkpoint.md。前者记录直接 reroot 已重复而停止；后者在正式稿之前保存本实际补全候选。只执行文本/JSON/身份管理，没有数学程序、模拟、枚举、CAS 或 received-helper。冻结前没有向 parent 或未来审者发送本文形成公式或修补。
