# 原接受域中的偶电流尾与 W² 成本截断

日期：2026-10-08；第十三批。固定仓库 main
`70e34b605c38eb19655a9b235adc11d8d1caf010`，完整 tree
`1ac54f428e271dc0d8d4832f4012c1b37a14ef80`。
本文接续 [AD44–45](accepted-domain-response.md)，不改变原 Gaussian 源、partner 倾斜、根对 law 或接受次概率。

本批得到两个有限图结论。第一，原两 sourced currents 的**不连接**条件，在固定合法总奇偶图后，保留正偶电流支撑的次临界 Bernoulli 支配；这适用于原接受律，没有四源全连接条件所需的逆连接概率。第二，对任何有逐历史上界的非负成本，给偶分量选择依赖第一历史和空间位置的阈值，能把坏历史的原接受积分压至任意给定误差。特别适用于 AD36 的局部删域预算及 AD45 的 W² 变换。

这没有证明原固定热时间的正四阶幅度。一个任意长 ladder 的准确校准表明：偶分量全为单点时，log W 仍可随两条奇路径的共同边界长度线性增长。剩余任务是控制这种奇边几何和短桥总数的**原接受平均**。

## 1. 保留原实验，并提升到完整内部电流记录

H 为有限自由、零场、铁磁图。临界应用中 H 是三维近邻格点的诱导子图，所有现存边耦合不超过 βc。记
\[
 Z_0(H)=\sum_{\partial n=\varnothing}\prod_eJ_e^{n_e}/n_e!,
 \quad F_x^H=\sum_aw_aG_H(x,a),\quad
 \pi_H^x(a)=w_aG_H(x,a)/F_x^H,
 \tag{AC1}
\]
其中 w≥0 固定；删域只限制同一个 w，不重选源。根对概率 ρ 任意，支撑于 FxFy>0。Q_H^x 按原 π 选 a，再取源 x△a 和空源的独立两电流，保留完整正支撑 x 分量 K。a=x 时根仍在记录中。

令 R(x,y) 是按原 πxπy 抽 a,b、取源 x△a 和 y△b 的**两条物理电流**后，x 与 y 在并集中相连的概率。保留 PR 的记号
\[
\begin{split}
 P_\rho&=\rho(x,y)Q_H^x(dK)Q_H^y(dL),\\
 W_H(K,L)&=\frac{Z_0(H)Z_0(H\setminus(K\cup L))}
 {Z_0(H\setminus K)Z_0(H\setminus L)},\\
 \mu_\rho&=\mathbf1_{K\cap L=\varnothing}W_H(K,L)^2P_\rho,
 \quad r=\mathbb E_\rho R,\\
 h&=P_\rho(K\cap L\ne\varnothing),\\
 \mu_\rho(1)&=1-r,\quad
 J=\int\log W_H(K,L)\,d\mu_\rho,\quad r\ge[h-2J]_+.
\end{split}
\tag{AC2}
\]
W 仅在不相交记录上使用。J 是未归一积分。

本文把 Q 的记录扩充为 partner、完整分量及其内部两条电流。在物理不连接事件上，K 内第一条电流源为 x△a，第二条为空源；L 内第一条为空源，第二条源为 y△b。只在 L 内交换两种颜色，就得到与 Q_H^y 相同的内部记录约定。K、L 外均为双 vacuum，跨分量计数全为零。

把内部记录的原始权重分别记 c_x、c_y。Q_H^x 的相应权重为
\(c_x Z_0(H\setminus K)^2/(F_xZ_0(H)^2)\)，其中 c_x 已包含原 wa；Q_H^y 同理。相乘并乘 W²，恰为
\[
 \frac{c_xc_y Z_0(H\setminus(K\cup L))^2}
 {F_xF_yZ_0(H)^2}.
\tag{AC3}
\]
这正是物理不连接实验的该记录权重。故 AC2 的 μ 在这个扩充空间有**原物理不连接次概率**的规范提升。没有往物理实验多添 vacuum currents；四电流乘积只是一种相同次概率的表示。

固定第一记录 K，\(D=H\setminus K\)，仍准确地有
\[
 d\mu_\rho=\rho(x,y)Q_H^x(dK)
 \frac{F_y^D}{F_y^H}Q_D^y(dL).
\tag{AC4}
\]
这一式也保留第二内部电流记录。FyD=0 的通道权重为零，不定义该通道的 Q_D^y。接受因子 s(K,y)=FyD/FyH 属于 [0,1]。

## 2. 总电流颜色计数与不连接条件

先固定四个带索引标记 x,a,y,b。记 A=x△a、C=y△b，k=n1+n2，F=supp k。每条带 k_e 个副本的边，把副本涂成两色；指定第一色奇度 A 的可行解数是
2^{|k|−|V|+c(F)}，当且仅当每个 F 分量含偶数个 A 顶点。这里 c(F) 包含孤立顶点。由有限图边界矩阵的秩 |V|−c(F)，
\[
 \sum_{\substack{n_1+n_2=k\\\partial n_1=A,\ \partial n_2=C}}
 w(n_1)w(n_2)
 =2^{c(F)-|V|}\prod_e\frac{(2J_e)^{k_e}}{k_e!}
 \mathbf1_{\partial k=A\triangle C}
 \mathbf1_{\forall U\in\mathcal C(F):|U\cap A|\ {\rm even}}.
\tag{AC5}
\]
证明中的二项式因子来自 k_e 个副本的颜色选择；除以 k_e! 后正好回到两条电流的阶乘权重。这一推导不要求四标记互异。

固定总奇偶 b_e=k_e mod 2，令 B={e:b_e=1}，正偶支撑
ω={e:k_e≥2 且 k_e 偶}。对 B 上的正奇计数求和给 sinh(2J_e)；对 ω 上的正偶计数求和给
\[
 v_e=\cosh(2J_e)-1.
\tag{AC6}
\]
奇边因子在给定 B 后为常数。

现在加上**物理不连接** x↮y。任何正质量通道中，跨两源组的标记不得相同，a 属于 K，b 属于 L。若 x≠a，则 K 中总奇度顶点只有 x,a；B 的握手引理迫使 x,a 同属一个 B 分量。若 x=a，这一要求是根与自身相连，允许根为 B 中孤点。对 y,b 同理。两个带根 B 分量必须不同。

称这样的 B 为合法 B。对合法 B，AC5 的剩余源可行性已自动满足：任意 ω 合并 B 分量都不会把 A 的一对端点拆开。因此给定合法 B、原四标记和不连接事件后，ω 的准确 law 是
\[
 \mathbb P_B^{\rm sep}(\omega)
 =\frac1{\mathcal Z_B^{\rm sep}}
 2^{c(B\cup\omega)}\prod_{e\in\omega}v_e\,
 \mathbf1_{\{x\not\leftrightarrow y\text{ in }B\cup\omega\}}.
\tag{AC7}
\]
所有不合法 B 的物理不连接质量为零。AC7 是带一个不连接限制的有限 FK 权重；不能直接把四源全连接 law 代入。

对 e∉B 条件于其他所有 ω 边。在该条件有正概率时，关边配置总是允许的，因为关边不会破坏不连接。开边概率只有三种：
\[
 \mathbb P_B^{\rm sep}(e\in\omega\mid\omega\setminus\{e\})
 =\begin{cases}
 0,&\text{开边会连接两个带根分量},\\
 v_e/(1+v_e),&\text{开边允许且两端已经相连},\\
 v_e/(2+v_e),&\text{开边允许且两端原先分属不同分量}.
 \end{cases}
\tag{AC8}
\]
故三种情况均不超过 1−sech(2Je)。对部分边揭示的条件概率，通过对余边求平均也有相同上界；逐边使用独立均匀数耦合即可得到 Bernoulli 支配。比较在**原格点边集**进行，不先收缩 B；后者的度数可以很大。

另有第二个、较直接的版本：在任意删域 D 的 Q_D^y 全图两电流下，源是 (y△b,∅)。给定 b、B，每个 B 分量含偶数个 y△b 顶点已经自动成立，因此其 ω law 是 AC7 去掉不连接指标。两种非零概率仍为 AC8 的后两项。可先分析这个全图 law，再忘掉根分量外的记录。不得先条件于完整 L，再声称 L 内的偶边无连接偏置。

## 3. 临界三维的统一偶分量尾

本节采用 defect 单元 [even-current-component](../../critical-3d-ising-conformal-limit-defect/work/even-current-component.md) 的有限支撑方法及准确临界耦合界，并独立重构用于本 law 的推导。引用该文件的固定 blob 及实际采用范围见来源索引；没有采用其不同四源全连接实验的最终条件 law。

采用每条无向近邻边只计一次的 Hamiltonian，Fröhlich–Simon–Spencer 的红外和式给
\[
 \beta_c\le\frac{I(3)}2=\frac{G_{\rm SRW}(0)}6,
 \quad I(3)=\int_{[-\pi,\pi]^3}
 \frac{dp}{(2\pi)^3\sum_j(1-\cos p_j)}.
\tag{AC9}
\]
其原文 §2 和 Theorem 3.1 的采用范围及文字提取限制在来源索引说明。

为复核所需的非数值上界，在第一正交象限用 Pólya 路径：层 n 的每个组成 (a,b,c) 有概率 p_n=2/[(n+1)(n+2)]；下一坐标 j 被选择的概率是 (a_j+1)/(n+3)。对八个象限平均得到向外单位流。层 N−1 到 N 的准确能量是
\[
 \mathcal E_N=
 \frac{N^3+12N^2+29N+6}{8N(N+1)^2(N+2)^2},\qquad
 \frac1{3N(N+1)}-\mathcal E_N
 =\frac{(N-1)^2(5N+14)}{24N(N+1)^2(N+2)^2}.
\tag{AC10}
\]
在方向一，绝对起点 (a,b,c) 对应 2^k 条有向外边，k=1+1_{b>0}+1_{c>0}，每条流是 2^{-k}p_{N-1}(a+1)/(N+2)。把平方对三方向求和即 AC10，已保留坐标零处的象限重合。N=2 的节省为 1/288，所以总能量≤95/288。先停在有限球面，用 Thomson 和 killed Green=6×有效电阻，再单调取极限，得 GSRW(0)≤95/48。因此
\[
 \beta_c\le95/288<1/3,\qquad
 p_{\rm ev}:=1-\operatorname{sech}(2\beta_c)\le3/16.
\tag{AC11}
\]
最后一步由 cosh(2/3)−1 的首项 2/9 和其后项比≤1/27，给 cosh(2/3)≤16/13。整个常数不使用临界温度小数值。

在最大度六的原图上，密度 p=3/16 的独立渗流簇由根后代 Bin(6,p)、其后 Bin(5,p) 的探索支配。设 s=16/15、a=1−p+ps=81/80，
\[
 q=\frac{a^5}{s}
 =\frac{52301766015}{52428800000}\le499/500.
\tag{AC12}
\]
总后代 T≥n≥2 时前 n−1 个已探索个体的后代数和≥n−1。指数 Markov 给 P(T≥n)≤a q^{n−1}≤2 exp(−n/500)；n=1 也满足。因此对所有固定 z、任意有限 D 以及任意 surviving partner 混合，
\[
 Q_D^y\{z\in L,\ |C_{\rm ev}^L(z)|\ge n\}
 \le2e^{-n/500}.
\tag{AC13}
\]
内部偶分量 Cev 只使用正偶总计数边，并包含孤点。z∈L 时，全图偶分量不可能越过完整正支撑分量 L，故正好等于该内部偶分量。

由 AC7–8 同样得到：若 r<1，原接受提升归一化为 μ̂=μ/(1−r)，则
\[
 \widehat\mu\{z\in K\cup L,\ |C_{\rm ev}(z)|\ge n\}
 \le2e^{-n/500}.
\tag{AC14}
\]
该估计先在固定合法 B 和标记下成立，再在其**实际条件权重**下混合，因此不需乘 1/(1−r)。若 r=1，μ=0，所有未归一积分均为零，不定义 μ̂。对有限 U 可再乘 |U| 作 union bound。AC13–14 都没有宣称在已知 z∈L 或已固定 L 后仍有同样条件尾；也没有得到随机全簇的大小矩。

## 4. 原 W² 平均中的成本截断

这是对 AD44–45 的主要新应用。固定 ε∈(0,1]，设扩充接受记录上的非负可测成本 f 满足
\[
 0\le f(K,L)\le C(K)<\infty
\tag{AC15}
\]
逐第一记录成立。C 可以依赖已知 x,y 和第一内部记录，但不依赖第二记录。为简洁省略这些附加自变量。

对每个 z 定义整数阈值
\[
 n_{K,y}^{\varepsilon}(z)=
 \left\lceil500\log\frac{54(1+C(K))(1+\|z-y\|_\infty)^4}
 {\varepsilon}\right\rceil.
\tag{AC16}
\]
好事件 Gε 要求 L 中每个 z 的内部偶分量大小≤此阈值。它取决于原接受记录，没有重新抽样或将好历史归一化。

空间求和可准确粗界为
\[
 \sum_{z\in\mathbb Z^3}(1+\|z-y\|_\infty)^{-4}\le27.
\tag{AC17}
\]
因为半径 j≥1 的壳有 24j²+2≤26j² 个点，且
Σ_{j≥1} j²/(1+j)^4≤Σ_{j≥1}(1+j)^{-2}≤∫_1^∞t^{-2}dt=1。
故 AC13 的逐 z 尾和 AC16 给，对每个实际第一历史，
\[
 Q_{H\setminus K}^y(G_\varepsilon^c)
 \le\frac{\varepsilon}{1+C(K)}.
\tag{AC18}
\]
这里 bad 的严格超过阈值事件被 ≥阈值事件控制。没有对随机 |L| 作 union bound；是先对整个确定格点空间用可和权重。

乘以原接受因子、C(K)，再在第一历史下积分，得到
\[
\boxed{\quad
 0\le\int f\mathbf1_{G_\varepsilon^c}\,d\mu
 \le\varepsilon\,\mathbb E_{\rho,Q_H^x}
 \left[s(K,y)\frac{C(K)}{1+C(K)}\right]
 \le\varepsilon(1-r).
 \quad}
\tag{AC19}
\]
这是未归一 W² 接受积分；它既不需要 E|K| 有界，也不损失一个逆接受概率。r<1 时对应归一误差≤ε。

对 log W 及 AD22 的 Θ，可取
\[
 C(K)=6\beta_c|K|<2|K|.
\tag{AC20}
\]
对 AD36 的整条局部插入核 f=C_H^π(K,L)，同样可取 C(K)=3|K|：tanh Je≤1/3，AD18 系数≤(1/9)(1+6/9+1/81)=136/729；每点至多 15 个邻点对，Δ≤1、S≥1、log(1+u)≤u，故 f≤(2040/729)|K|<3|K|。将直接 K–L 接触项也加入这个未最小化上界时，C(K)=5|K| 足够。

阈值仅随实际第一分量大小**对数增长**，但这里没有证明 |K|≤N^c，也没有宣称统一 O(log N) 阈值。空间因子允许第二分量去到任意远处；不需另用一个未证明的全簇逃逸估计。

### 4.1 与 AD45 部分域变换准确相容

给定第一历史及插入步骤 i，令 E=E_i、A=K∩E、\(D=E\setminus A=H\setminus K\)。Q 记录包括内部电流时，PR5 逐记录仍成立。因此对任何相同内部记录函数 f≥0，
\[
\begin{split}
 &\frac{F_y^E}{F_y^H}
 \mathbb E_{Q_E^y}\!\left[
 \mathbf1_{L\cap A=\varnothing}W_E(A,L)^2
 f\mathbf1_{G_\varepsilon^c}\right]\\
 &\qquad=\frac{F_y^D}{F_y^H}
 \mathbb E_{Q_D^y}[f\mathbf1_{G_\varepsilon^c}]
 \le\frac{F_y^D}{F_y^H}
 \frac{C(K)\varepsilon}{1+C(K)}
 \qquad (f\le C(K)).
\end{split}
\tag{AC21}
\]
若 FyE=0，两侧按零次概率约定为零。阈值及 f 在两个表示中相同；不先忽略 W² 再应用一个无权尾。

AD36 所有步骤的总和先作为单个 f，再应用 AC19。这样不会额外损失插入步数 |K|。AD44 的同域四累积量可继续用于最后域的局部损失，但 AC21 没有把部分域的 Δ 自动变成最后域 Δ，也没有把局部邻点源权重变成原四个 w。

设 Jgood=∫log W 1Gε dμ，则
\[
 J_{\rm good}\le J\le J_{\rm good}+\varepsilon(1-r).
\tag{AC22}
\]
结合 AC2，0<ε<1/2 时有
\[
 r\ge\frac{[h-2J_{\rm good}-2\varepsilon]_+}{1-2\varepsilon}.
\tag{AC23}
\]
其价值是将真实成本约化到受控偶装饰的历史；尚无证据保证分子正。

## 5. 失败机制：单点偶分量仍能支付线性相互作用

取三维格点内的 2×m ladder，m≥2。K 是上排路径，L 是下排路径，H=K∪L；m 条竖向 rung 连接两排，每边耦合 β>0。四标记是两排各自的左右端点，原 w 在端点为正即可，这也包括有限域内原 Gaussian 源。

令 B 恰为两条水平路径。它是合法的总奇偶图，原四标记 channel 中有正质量。在物理不连接条件下，每条 rung 的总计数必须为零。水平边已是奇计数，因此
\[
 \omega=\varnothing,\qquad
 |C_{\rm ev}(z)|=1\quad(z\in K\cup L).
\tag{AC24}
\]
另一方面写 Z0(G)=(cosh β)^{|E(G)|}Zeven(G)，K、L 为树，Zeven(K)=Zeven(L)=1，而 H 的空多边形项为一，得
\[
 W_H(K,L)=(\cosh\beta)^m Z_{\rm even}(H)
 \ge(\cosh\beta)^m.
\tag{AC25}
\]
所有偶分量都已非常小，log W 却可任意大。

还可准确计算在给定 B、尚未条件不连接的 FK 权重中，不连接事件的成本。B 有两个分量；m 条 rung 的空集权重为 4，任一非空集权重为 2v^{|ω|}。因此
\[
 \mathbb P_B^{\rm FK}(x\not\leftrightarrow y)
 =\frac{2}{1+(1+v)^m}
 =\frac2{1+\cosh(2\beta)^m}.
\tag{AC26}
\]
大量可能的短桥已能产生线性对数成本，不需要一条大的正偶分量。这不是原临界接受平均的下界：该 B 本身的实际权重可能很小，不能由一个正质量有限配置推出 J 的宏观行为。

另一个已检查但未采用的消元是
\[
 \Delta_E^L(a,b)=\Delta_D^L(a,b)
 +[G_E(a,b)-G_D(a,b)]
 -[G_{E\setminus L}(a,b)-G_{D\setminus L}(a,b)].
\tag{AC27}
\]
当 a,b 均在 D，此式准确。丢掉最后的非负项虽可把第一项交给 AD44，却留下只由 K 决定的自删除成本。逐邻点求和只得 O(|K|)，没有所需平均小量。它也不许可对插入时仍在 K 内的邻点，假装其在 D 中仍有原源。本文没有将这个有符号差粗界冒充 W² 的消除。

## 6. 同行新进展的采用边界与原极限顺序

本次完整阅读 3.3.2 的 collision-mass-signed-remainder、collision-mass-vacuum-square-remainder 及各自独审。其真正的双 vacuum clearing 保留自源碰撞条件 law，并将二阶碰撞质量的障碍约化到负真空平方余项 Bf−；forest 上的非负性及 cyclic diamond 的有符号交互，是平均中保留相消的重要证据。这里没有采用未证的 Bf− 全图预算，也没有将其碰撞条件实验替代 AC4 的不连接接受实验。它们的 qz 删域单调性可由本单元已独立重建的有限 clock 平方式支持，但不会自行消除 AC21 的 W²。

defect 的 even-current-component 及独审被完整阅读。本批采用其总奇偶支撑法、可复核的准确 βc 界、分枝尾常数；重新证明了 AC7 的另一种条件。其全连接四源 law 需要保留逆 joining normalizer，本文没有删去该因子后沿用其结论。此处能无因子，是因为不连接为关边稳定事件且源可行性已由合法 B 自动满足。其 occupation transfer 依赖非空奇源，不能覆盖本文重复标记的 vacuum channel；本文不使用它。

以上均先在有限图和有限原源上证明。对完整 Gaussian 源，保持既有次序：固定实 N,t，先外自由盒 M→∞，再源截断 S→∞，最后研究 N→∞。AC19 的误差 ε 与 M,S,N 无关，所以可直接传递有限实验积分的上下极限；无需先构造无限外部奇偶图的正则条件 law。若沿已建立的原接受记录收敛取极限，则同一上界随记录一起传递；没有另外宣称整簇大小或成本的未证一致可积性。

例如任何有限实验序列都满足 limsup J≤limsup Jgood+ε，只要将各项理解为其扩充原记录积分。固定 ε 后若能得到 h−2Jgood 的严格正差，再选 ε 更小，AC23 才能产生原四阶正证书。目前已知的低分支 O(N−1) 预算仍有效，高分支的奇图/短桥成本没有闭合。非 Gaussian、共形 Ward 恒等式及应力张量构造的原目标仍未解决。

## 7. 校准与可接续性

本稿的有限彩色电流和 FK 支撑恒等式以有理 t=tanh β 的完整奇偶求和作校准，不截断电流计数；所有已积分掉的正偶计数通过准确边因子处理。详细脚本、范围、结果及本稿冻结指纹记录在 [来源索引](../input/accepted-cost-source.json)。遍历四顶点全部 64 个简单图及 16,384 个带标记通道，核对 3,648 个固定奇偶不连接 law、22,656 个单边条件及 11,136 个接受记录等式；包含 2,688 个正质量对角 partner 通道。计算记录保留各色奇偶、完整正支撑分量和内部支撑，已准确积分掉无限计数，不是逐条枚举完整计数记录。另对 m=2,…,5 的 ladder、分枝常数及流能量多项式作有理校准。核对用于排查颜色交换、重复根与 W² normalizer；完整计数记录的一般证明是 AC3、AC5–8。

下一步需要估计保留好事件后的 AD36/AC21 平均，尤其是两组奇分量之间大量短桥的总作用；单纯改进偶尾指数不能处理 AC25 的机制。源局部化、原 partner 倾斜、部分域/最终域及未归一接受质量四个接口必须继续保留。
