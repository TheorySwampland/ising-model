# 真实边界恢复的嵌套增益与有限图证书

日期：2026-10-08，第十三批。作者：spectral_coercivity。
固定来源基线为 main
[70e34b605c38eb19655a9b235adc11d8d1caf010](https://github.com/TheorySwampland/ising-model/tree/70e34b605c38eb19655a9b235adc11d8d1caf010)；
逐文件身份、当前读取与继承范围见 [来源记录](../input/boundary-recovery-source.json)。
本稿只处理原模型实际热浴涨落谱的零原子，不改变 [完整题面](../input/problem.md)。
下列新论证先由作者自查，独立复核记录另列；不能将有限证书误报为原题已解。

本批得到严格的有限块升级，而不是仅重述条件协方差缺口。真实 Gibbs 条件方差沿嵌套网格有一个无误差加法公式。隔层内可观察的局部热浴得分给出对每个混号外边界都成立的显式正增益。沿倍增尺度求和后，旧 SB 的每个固定块上界均可严格收紧：
\[
 q_\infty\le
 \kappa-\frac{v_R}{(R+1)^3}
 -\operatorname{sech}^4(6\beta_c)
 \left\{\frac1{(R+1)^2}-\frac{11}{7(R+1)^3}\right\},
 \qquad R\in\mathbb N,\ R\ge1 .
\tag{BR1}
\]
另有三层隔网的面积级升级，以及只用有限 free/wired 图数据控制实际边界平均的误差区间。这些均没有证明右边可降到零。最后把所需新估计写成跨尺度相对恢复比例的累计发散，并记录现有绝对增益为何不足。

## 1. 原律、已审输入与本稿的独立部分

沿用 [SB1–SB50](spectral-coercivity-response.md) 及其
[非作者完整独审](review-spectral-coercivity-response.md) 的记号。
\(\mu_c=\mu_{\beta_c}^{\mathrm f}\) 是三维最近邻、单位耦合、零场临界自由态。
固定 \(u\in\mathbb R^3\)，满足 \(\sum_i u_i=0\)、\(\sum_i u_i^2=1\)。
令 \(B_R=\{1,\ldots,R\}^3\)，且
\[
 A_R=\sum_{\substack{e\ {\rm unoriented}\\e\cap B_R\ne\varnothing}}
 u_{\operatorname{dir}(e)}\sigma_{e_-}\sigma_{e_+},\qquad
 c_R(\eta)=\operatorname{Var}_{B_R,\eta}(A_R),\quad
 v_R=\mathbb E_{\mu_c}c_R(\sigma_{\partial_oB_R}).
\tag{BR2}
\]
这里每条 incident 边只计一次；\(\partial_o B_R\) 为恰有 \(6R^2\) 个顶点的最近邻外边界。
\(c_R\) 是该原有限 Gibbs 规格在混号固定边界 \(\eta\) 下的方差；
平均 \(v_R\) 使用实际 \(\mu_c\) 边界边缘。
特别地，\(\eta\) 不独立、不按 free 抽取，也不取最坏边界替代。

SB 建立了原 rate-one 热浴涨落谱 \(\nu\) 与
\[
 \kappa=\nu([0,\infty)),\quad
 q_\infty=\nu(\{0\}),\quad
 \tau_\infty=\nu((0,\infty))=\kappa-q_\infty,
\tag{BR3}
\]
以及
\[
 \frac{v_R}{(R+1)^3}\le\tau_\infty,\qquad
 \lim_{R\to\infty}\frac{v_R}{R^3}=\tau_\infty,\qquad
 \lim_{R\to\infty}\frac1{R^3}
 \operatorname{Var}_{\mu_c}\mathbb E[A_R\mid B_R^c]=q_\infty.
\tag{BR4}
\]
这些是本稿的已审接口，继承 HQ/DR/EL/SS 的明确前提和来源范围；本批不重新审计那些完整谱构造。
本稿从 BR2 的实际有限条件概率出发证明所有新的网格与得分公式。
直到将它们识别为 \(\tau_\infty,q_\infty\) 的证书时才使用 BR4。

记
\[
 s_*=\operatorname{sech}^2(6\beta_c),\qquad a_*=s_*^2.
\tag{BR5}
\]
任意顶点在给定其他自旋后的条件方差至少为 \(s_*\)。
SB25 的边界一致下界为 \(c_R(\eta)\ge a_*R^2(R-1)\)。
有限能量不等于临界谱隙；以下不假定任何边界一致的块谱隙或强混合速率。

## 2. 嵌套网格的精确方差恒等式

取整数 \(w\ge1,L\ge w+1,m\ge2\)，置 \(M=mL\)。
粗块与细块定义为
\[
 C=\{w,\ldots,M-1\}^3,\qquad
 B_k=Lk+\{w,\ldots,L-1\}^3,\quad
 k\in\{0,\ldots,m-1\}^3,
\]
\[
 T=C\setminus\bigcup_k B_k.
\tag{BR6}
\]
粗块边长 \(M-w\)，每个细块边长 \(L-w\)，相邻细块之间留 \(w\) 层自旋。
因此没有连接两个不同细块的最近邻边。
固定粗外边界 \(\eta\)，所有细块边界 \(\eta_k\) 都由 \(\sigma_T,\eta\) 决定。

\(A_C\) 和 \(A_{B_k}\) 都按 BR2 的 incident-edge 规则定义。
不同细块的 incident 边集互不相交；没有被它们计入的粗 incident 边，其内端均在 \(T\)，或另一端为已固定 \(\eta\)。
于是存在显式的 \(T,\eta\)-可测边和 \(U\)，使
\[
 A_C=U(\sigma_T,\eta)+\sum_k A_{B_k}.
\tag{BR7}
\]
在给定 \(\sigma_T,\eta\) 后，原有限 Gibbs 哈密顿量按细块分解，细块自旋条件独立。
定义真实的中层预测和增益
\[
 F_\eta(\sigma_T)
 =\mathbb E_{C,\eta}[A_C\mid\sigma_T]
 =U+\sum_k\mathbb E_{B_k,\eta_k}A_{B_k},\qquad
 g_{L,m}^{(w)}(\eta)=\operatorname{Var}_{C,\eta}F_\eta .
\tag{BR8}
\]
全方差公式现在给逐边界恒等式
\[
 c_{M-w}(\eta)
 =\mathbb E_{C,\eta}\sum_k c_{L-w}(\eta_k)
   +g_{L,m}^{(w)}(\eta).
\tag{BR9}
\]
平移方块时 \(c_R\) 的边界标签随之平移。BR9 没有 shell 误差。

再按 \(\mu_c\) 的粗外边界分布取平均。
DLR 与塔式条件期望把每个 \(\eta_k\) 还原为其实际无限体积边缘；平移不变性使各项均为 \(v_{L-w}\)。
故
\[
 \boxed{\ v_{mL-w}=m^3v_{L-w}+\bar g_{L,m}^{(w)},\qquad
 \bar g_{L,m}^{(w)}
 =\mathbb E_{\mu_c}g_{L,m}^{(w)}(\sigma_{\partial_oC})\ge0.\ }
\tag{BR10}
\]
这里并没有声称不同细边界无条件独立。

写
\[
 \eta_L^{(w)}=\frac{v_{L-w}}{L^3},\qquad
 d_{L,m}^{(w)}=\frac{\bar g_{L,m}^{(w)}}{(mL)^3}.
\]
则
\[
 \eta_{mL}^{(w)}-\eta_L^{(w)}=d_{L,m}^{(w)}\ge0,\qquad
 0\le\eta_L^{(w)}\le\tau_\infty,\qquad
 \lim_{L\to\infty}\eta_L^{(w)}=\tau_\infty
 \quad(w\text{ 固定}).
\tag{BR11}
\]
上界来自 \(L\ge(L-w)+1\) 和 BR4；极限来自 \((L-w)^3/L^3\to1\)。
因此沿整除子序列有真实单调性；没有据此宣称每个相邻整数 \(L,L+1\) 都单调。
尤其 \(w=1\) 正是 SB 周期归一化的序列。

## 3. 隔层内可观察、条件正交的热浴得分

固定 BR6 的粗边界 \(\eta\)。
令 \(E_x\) 为该粗 Gibbs 规格下给定除 \(x\) 外全部自旋的条件期望。
若 \(x\) 及其六个邻点均在 \(T\)，并且都属于粗块内点，定义
\[
 b_x=\sum_{i=1}^3u_i(\sigma_{x+e_i}+\sigma_{x-e_i}),\quad
 h_x=\sum_{y\sim x}\sigma_y,\quad
 S_x=(I-E_x)A_C
      =[\sigma_x-\tanh(\beta_ch_x)]\,b_x.
\tag{BR12}
\]
incident 约定确保 \(x\) 看到全部六条边。
完整 star 在 \(T\) 内，故 \(S_x\) 是 \(T\)-可测；同时
\[
 E_xS_x=0,\qquad
 \mathbb E_{C,\eta}S_x=0,\qquad
 \operatorname{Cov}_{C,\eta}(F_\eta,S_x)
 =\operatorname{Cov}_{C,\eta}(A_C,S_x)
 =\mathbb E_{C,\eta}S_x^2.
\tag{BR13}
\]
最后一式使用正交投影 \(I-E_x\)。
若 \(x\ne y\) 且二者不相邻，则 \(S_y\) 不依赖 \(\sigma_x\)，因此
\[
 \mathbb E_{C,\eta}S_xS_y=0.
\tag{BR14}
\]
这是真实混号边界规格中的正交性；没有把隔层内自旋假定为独立。

取任意一组不相邻的合法中心 \(D\)。
BR13–14 表明 \(F_\eta-\sum_{x\in D}S_x\) 与每个 \(S_x\) 正交，故
\[
 g_{L,m}^{(w)}(\eta)
 \ge\sum_{x\in D}\mathbb E_{C,\eta}S_x^2.
\tag{BR15}
\]
这也可以由 Cauchy–Schwarz 对 \(\sum_xS_x\) 得到。

每个合法中心有以下边界一致下界：
\[
 \mathbb E_{C,\eta}S_x^2
 =\mathbb E_{C,\eta}\{\operatorname{sech}^2(\beta_ch_x)b_x^2\}
 \ge s_*\,\mathbb E_{C,\eta}b_x^2
 \ge 2s_*^2=2a_*.
\tag{BR16}
\]
证明最后一步：给定六个邻点以外的全部粗自旋，包括 \(\sigma_x\)。
这六个邻点之间没有最近邻边；它们条件独立，各自条件方差至少为 \(s_*\)。
每个方向出现两个权重 \(u_i\)，故条件方差之和至少
\(2s_*\sum_i u_i^2=2s_*\)。
再用二阶矩不小于条件方差，取平均即可。
六个邻点必须仍为未钉住的粗块变量，这解释了以下计数的内缩要求。

## 4. 一层与三层隔网的显式计数和尾和

### 4.1 一层网格：严格改进每个旧固定块证书

令 \(w=1,L\ge2\)。
在 \(C^\circ=\{2,\ldots,mL-2\}^3\) 中选择至少有两个坐标为 \(L\) 倍数的点。
每个这样的点及其六个邻点均留在 \(T\)，因为任一单步移动后至少还有一个坐标为 \(L\) 倍数。
每轴内缩坐标数为 \(a=mL-3\)，其中倍数坐标数为 \(b=m-1\)。
合法中心数恰为
\[
 N_1(L,m)=3b^2(a-b)+b^3
 =3(m-1)^2(mL-3)-2(m-1)^3.
\tag{BR17}
\]
取两种棋盘颜色中较大的一类，得到不相邻的 \(D\)，且
\(2|D|\ge N_1\)。
由 BR15–16，对每个粗外边界都成立
\[
 g_{L,m}^{(1)}(\eta)\ge a_*N_1(L,m).
\tag{BR18}
\]
\(L=2,m=2\) 的极端小块仍有效：唯一中心为 \((2,2,2)\)。

取 \(m=2\)，\(N_1(L,2)=6L-11>0\)，所以
\[
 \eta_{2L}^{(1)}-\eta_L^{(1)}
 \ge a_*\left(\frac{3}{4L^2}-\frac{11}{8L^3}\right).
\tag{BR19}
\]
沿 \(L,2L,4L,\ldots\) 求和，使用 BR11 的极限，得到
\[
 \boxed{\quad
 \tau_\infty\ge\frac{v_{L-1}}{L^3}
   +a_*\left(\frac1{L^2}-\frac{11}{7L^3}\right),
 \qquad L\ge2.\quad}
\tag{BR20}
\]
几何级数为 \(\sum_j2^{-2j}=4/3\)、
\(\sum_j2^{-3j}=8/7\)。
修正项在每个 \(L\ge2\) 都严格为正，故 BR20 确实逐个收紧 SB 固定块证书；令 \(L=R+1\) 即 BR1。
它没有扩大 \(\sup_Rv_R/(R+1)^3=\tau_\infty\) 的极限值，也没有独立证明 \(q_\infty=0\)。

### 4.2 三层网格：完整 star 占据面而非只占交线

令 \(w=3,L\ge4\)。
在 \(C^\circ=\{4,\ldots,mL-2\}^3\) 中，选择至少一个坐标为
\(kL+1,\ k=1,\ldots,m-1\) 的点。
该坐标处于三层间隔的中层；沿任何方向移动一步后仍有一个坐标落在模 \(L\) 的 \(0,1,2\) 中。
因此整个 star 仍在 \(T\) 且未触碰固定外边界。
这次 \(a=mL-5,b=m-1\)，中心数为
\[
 N_3(L,m)=a^3-(a-b)^3.
\tag{BR21}
\]
同样取较大的棋盘颜色，得到
\(g_{L,m}^{(3)}(\eta)\ge a_*N_3(L,m)\)，对所有 \(\eta\) 成立。

\(m=2\) 时，
\[
 N_3(L,2)=12L^2-66L+91,\qquad
 \eta_{2L}^{(3)}-\eta_L^{(3)}
 \ge a_*\left(\frac{3}{2L}-\frac{33}{4L^2}
                         +\frac{91}{8L^3}\right).
\tag{BR22}
\]
沿倍增求和得
\[
 \boxed{\quad
 \tau_\infty\ge\frac{v_{L-3}}{L^3}
 +a_*\left(\frac3L-\frac{11}{L^2}+\frac{13}{L^3}\right),
 \qquad L\ge4.\quad}
\tag{BR23}
\]
分子 \(3L^2-11L+13\) 恒正。
这里增益为面积级 \(O(L^2)\)，归一化尾和为 \(O(L^{-1})\)。
但三层隔网的分母是 \(L^3=(R+3)^3\)，不能只比较修正项就声称它优于 BR20 的同 \(R\) 证书。
两个有效下界可以取最大值，不能把它们相加。

一层隔网的大多数平面点不具有完整可观察 star：垂直于平面的两个邻点在隐藏细块内。
把这些点的原热浴得分直接放入 BR15 会失去 \(T\)-可测性，论证即不成立。
三层隔网是以确实改变细块密度为代价恢复面的完整 star，不是免费增加面积预算。

## 5. 相对恢复比例：精确的未解条件

固定 \(w\) 和一个起点 \(L\ge w+1\)，定义
\[
 r_L^{(w)}=\kappa-\eta_L^{(w)},\qquad
 d_L^{(w)}=\eta_{2L}^{(w)}-\eta_L^{(w)}.
\tag{BR24}
\]
有 \(r_L\ge q_\infty\ge0\)、\(0\le d_L\le r_L\)。
在 \(r_L>0\) 时定义 \(\theta_L=d_L/r_L\in[0,1]\)。
若某个 \(r_L=0\)，则已知 \(q_\infty=0\)，无需继续除法。
否则精确递推与极限为
\[
 r_{2L}=r_L(1-\theta_L),\qquad
 q_\infty=r_L\prod_{j=0}^{\infty}(1-\theta_{2^jL}).
\tag{BR25}
\]
因此，除某一层 \(\theta=1\) 使余量直接归零的情形外，
\[
 q_\infty=0
 \quad\Longleftrightarrow\quad
 \sum_{j=0}^{\infty}\theta_{2^jL}=\infty .
\tag{BR26}
\]
证明只用无穷乘积：\(\log(1-\theta)\le-\theta\)；
若 \(\sum\theta<\infty\)，则最终 \(\theta\le1/2\)，并有
\(-\log(1-\theta)\le2\theta\)，故乘积严格为正。

一个明确足够但尚未证明的实际模型估计，是存在 \(\epsilon>0\)，使所有足够大倍增层的
\[
 \bar g_{L,2}^{(w)}
 \ge\epsilon(2L)^3
       \left(\kappa-\frac{v_{L-w}}{L^3}\right).
\tag{BR27}
\]
它要求每次恢复至少固定比例的剩余涨落密度。
BR18、BR22 仅给绝对的线级或面积级恢复。
即使假设 \(q_\infty>0\)，它们对应的相对下界也只是
\(O(L^{-2})\) 或 \(O(L^{-1})\)；沿倍增都可和。
所以这些严格的新估计与正的剩余零原子仍相容，没有隐含证明 BR27。

SB49 的混号 pin 条件协方差平方预算与 BR26 描述的是同一未解消失目标的两个接口。
BR10 使新接口有一个真实有限 Gibbs 条件增益，可逐尺度计算、夹逼并组合；
本稿未把 BR27 作为前提去宣告原模型已成立。

## 6. 用有限 free/wired 数据控制实际边界平均

### 6.1 wired 的明确约定

固定 \(R\)，记 \(A=\partial_oB_R\)，取含 \(A\) 于严格内部的有限立方盒 \(\Lambda\)。
令 \(W=\partial_i\Lambda\) 为盒内有邻点在盒外的顶点集合。

\(\mu_\Lambda^{\mathrm f}\) 是 \(\Lambda\) 上保留所有内部最近邻边的零场自由 Ising 测度。
\(\mu_\Lambda^{\mathrm w}\) 是把 \(W\) 全部识别为一个顶点、仍保留原盒内边的零场 Ising 测度；识别后可有平行边，\(W\) 内的边只产生常数。
等价的自旋构造为：把 \(W\) 固定为全 plus，按有限 Gibbs 规格抽取其余自旋，再将整个配置乘以一个独立均匀的正负号。
这里不是对每个边界簇各自随机翻号。

\(c_R(\eta)=c_R(-\eta)\)，因为同时翻转块内和边界自旋不改变任一边乘积。
故在计算 \(c_R\) 的 wired 平均时，上述整体符号可省略，直接用全 plus 边界。
但比较全部 \(A\)-自旋边缘的 TV 时保留随机整体符号，使两端都是零场分区着色律。

写 \(G_\Lambda^{\mathrm f},G_\Lambda^{\mathrm w}\) 为相应两点函数，并定义有限可计算数
\[
 \varepsilon_{R,\Lambda}
 =\min\left\{1,\frac12
   \sum_{\{a,b\}\subset A}
       [G_\Lambda^{\mathrm w}(a,b)-G_\Lambda^{\mathrm f}(a,b)]
       \right\}.
\tag{BR28}
\]
求和为不同顶点的无序对。
则有
\[
 \|\mu_c^A-(\mu_\Lambda^{\mathrm f})^A\|_{\rm TV}
 \le\varepsilon_{R,\Lambda},\qquad
 \|\mu_c^A-(\mu_\Lambda^{\mathrm w})^A\|_{\rm TV}
 \le\varepsilon_{R,\Lambda}.
\tag{BR29}
\]

### 6.2 有限分区耦合证明

本段复用已审 [AD5–AD11](accepted-domain-response.md) 的分区着色机制，并补上边界分区的比较。
不需要有符号场下的相关不等式。

取一个更大自由盒 \(\Xi\supset\Lambda\)。
其 FK 表示使用 \(p_e=1-e^{-2\beta_c}\)、簇权重 \(2\)。
给定不完全落在 \(\Lambda\) 内的边，外部连接在 \(W\) 上诱导一个分区 \(\pi\)。
盒内边的条件 FK 律正是边界分区为 \(\pi\) 的有限 random-cluster 律。
它介于不作识别的 free 分区和全部识别的 wired 分区之间。

这一顺序可直接从单边热浴构造：条件开边概率为
\(p_e\)（端点已连通）或 \(p_e/(2-p_e)\)（未连通），在其余连接及边界识别上递增。
共用更新和均匀随机数，取有限平稳耦合，得到有序的三种边集及其 \(A\) 上诱导分区。
先按实际外部记录抽取 \(\pi\)，再混合该耦合，并不改变中间实验的边缘律。

给定一对有序 \(A\)-分区 \(\mathcal P_-\preceq\mathcal P_+\)，块数差为 \(m\ge0\)。
每块独立均匀着色后，细分区自旋律在 \(2^{r_-}\) 个赋值上均匀，粗分区的兼容赋值是其中 \(2^{r_+}\) 个。
因此条件全变差恰为
\[
 1-2^{-m}\le m/2
 \le\frac12\sum_{\{a,b\}\subset A}
       [\mathbf1_{\{a\leftrightarrow b\,+\}}
        -\mathbf1_{\{a\leftrightarrow b\,-\}}].
\tag{BR30}
\]
末项因为每合并两个分区块至少增加一对连通顶点。
对耦合取期望并用 \(G(a,b)=\mathbb P(a\leftrightarrow b)\)，得到每一端与中间自旋边缘的 TV 不超过 BR28。
再令 \(\Xi\uparrow\mathbb Z^3\)，按原题自由态定义取局部极限。
有限 \(A\) 上弱收敛就是 TV 收敛，从而得 BR29。
这一步不需要临界唯一性；它只给有限误差上界。

### 6.3 实际条件方差的区间和固定块完备性

定义有限量
\[
 \Omega_R=\max_{\eta\in\{\pm1\}^{A}}c_R(\eta)
          -\min_{\eta\in\{\pm1\}^{A}}c_R(\eta),\qquad
 z_{R,\Lambda}^{b}=\mathbb E_{\mu_\Lambda^{b}}
                           c_R(\sigma_A),\quad b=\mathrm f,\mathrm w.
\tag{BR31}
\]
每个方向 incident 边数是 \(R^2(R+1)\)，故
\[
 0\le\Omega_R\le
 M_R^2,\qquad M_R=R^2(R+1)\|u\|_1.
\tag{BR32}
\]
确实 \(|A_R|\le M_R\)，从而 \(0\le c_R\le M_R^2\)。
一般有界函数的 TV 对偶界与 BR29 给
\[
 |v_R-z_{R,\Lambda}^{b}|
 \le\Omega_R\varepsilon_{R,\Lambda},\qquad b=\mathrm f,\mathrm w.
\tag{BR33}
\]
因此可取
\[
 \underline v_{R,\Lambda}
 =\max\{0,\ a_*R^2(R-1),
       z_{R,\Lambda}^{\mathrm f}-\Omega_R\varepsilon_{R,\Lambda},
       z_{R,\Lambda}^{\mathrm w}-\Omega_R\varepsilon_{R,\Lambda}\},
\]
\[
 \overline v_{R,\Lambda}
 =\min\{M_R^2,
       z_{R,\Lambda}^{\mathrm f}+\Omega_R\varepsilon_{R,\Lambda},
       z_{R,\Lambda}^{\mathrm w}+\Omega_R\varepsilon_{R,\Lambda}\},
 \qquad
 \underline v_{R,\Lambda}\le v_R\le\overline v_{R,\Lambda}.
\tag{BR34}
\]
可以用任何可靠的 \(\Omega_R\) 上界替换精确值。
这里没有声称 \(c_R\) 对 boundary wiring 单调；是用 TV 误差区间，而非用 \(z^{\mathrm f}\le v_R\le z^{\mathrm w}\)。

为证明固定 \(R\) 时区间可以任意收紧，本稿采用一个明确的已发表输入：
Aizenman–Duminil-Copin–Sidoravicius，
[arXiv:1311.1937v3](https://arxiv.org/pdf/1311.1937v3)，
Corollary 1.4/1.5 对三维最近邻反射正性模型给出临界自发磁化为零；
Appendix B Proposition B.1 将其等价地转为临界 Gibbs 态唯一性。
本批读了所用陈述、§3.3 的 Corollary 1.4 完整证明及 Proposition B.1 完整证明；
随机流核心 Theorem 1.2 作为已发表输入，不声称本批完整重证。

唯一性使自由盒与 plus 边界盒在每个固定局部集合上趋于同一态。
wired 的整体随机符号不影响此结论，因为唯一零场态本身翻号对称。
于是固定 \(R\) 时，
\[
 \varepsilon_{R,\Lambda}\longrightarrow0,\qquad
 \underline v_{R,\Lambda},\overline v_{R,\Lambda}\longrightarrow v_R,
 \qquad\Lambda\uparrow\mathbb Z^3.
\tag{BR35}
\]
没有给任何 \(\Lambda\) 距离与误差之间的统一速率。
尤其不能让 \(R,\Lambda\) 未经控制地同步增大。
粗界 \(\Omega_R=O(R^6)\)，而 BR28 有 \(O(R^4)\) 对；
若只用最大 pair gap \(\delta_{R,\Lambda}\)，归一化误差
\(\Omega_R\varepsilon_{R,\Lambda}/R^3\) 的粗上界是 \(O(R^7\delta_{R,\Lambda})\)。
把该路径做成体积次阶估计至少需要相应的定量补强，固定局部唯一性并未提供它。

### 6.4 有限证书的组合方式

若另有经过证明的 \(\kappa\le\bar\kappa\)，则任意有限 \(R,\Lambda\) 给
\[
 \boxed{\quad
 q_\infty\le
 \bar\kappa-\frac{\underline v_{R,\Lambda}}{(R+1)^3}
 -a_*\left\{\frac1{(R+1)^2}
             -\frac{11}{7(R+1)^3}\right\}.
 \quad}
\tag{BR36}
\]
除 \(\bar\kappa\) 和临界参数本身外，右边均为明确有限求和及初等量。
本稿未计算新的临界数值上界，也没有声称已得到数值认证的 \(\bar\kappa\)。
若用 \(\beta_c\) 的可靠区间计算，必须对区间中的所有参数验证相应有限和与误差界；\(c_R,z^b\) 不可凭未证单调性只取一个端点。

更一般地，BR10 允许有限增益证书组合。
例如 \(w=1\) 时，对粗细尺度分别取得 BR34 的区间，可取
\[
 \underline g_{L,2}^{(1)}
 =\max\{a_*(6L-11),
       \underline v_{2L-1,\Lambda_+}
          -8\overline v_{L-1,\Lambda_-}\}
 \le\bar g_{L,2}^{(1)}.
\tag{BR37}
\]
\(\Lambda_+,\Lambda_-\) 可以不同；这里仅使用各自可靠区间。
若直接把偶函数 \(g(\eta)\) 放入 BR29，也可得到另一有限下界，再取最大值。
不能把两个估计相加，因为它们估计同一个增益。

设 \(L_j=2^jL\)，已有 \(j=0,\ldots,J-1\) 的增益下界。
望远镜相加，再把最末尺度后的未计算部分用 BR20 保底，得到
\[
 \tau_\infty\ge
 \frac{\underline v_{L-1,\Lambda_0}}{L^3}
 +\sum_{j=0}^{J-1}\frac{\underline g_{L_j,2}^{(1)}}{(2L_j)^3}
 +a_*\left\{\frac1{L_J^2}-\frac{11}{7L_J^3}\right\}.
\tag{BR38}
\]
这是可接续的、保留真实 Gibbs 律的升级规则。
完整枚举的规模可能指数大；本稿只证明有限可核验性，不宣称高效算法。
在没有新的相对恢复估计时，任意有限次升级都不等于证明 BR26。

## 7. 校准、失败尝试与剩余工作

### 7.1 零耦合的解析校准

在 \(\beta=0\) 的另一参数模型中，\(\kappa=\tau_\infty=1,q_\infty=0\)，
且 [SB 稿 §10 的未编号 β=0 校准](spectral-coercivity-response.md) 给
\[
 v_R=R^2(R+1),\qquad
 \eta_L^{(w)}=\frac{(L-w)^2(L-w+1)}{L^3}.
\tag{BR39}
\]
这只是代数校准，不是临界数值实验。
对于一层隔网，
\[
 \bar g_{L,m}^{(1)}
 =mL\{2m(m-1)L-(m^2-1)\},\qquad
 d_{L,2}^{(1)}=\frac1L-\frac{3}{4L^2}.
\tag{BR40}
\]
每条隐藏细块间不存在的边已正确扣除，量纲与 BR10 一致。
此时 \(r_L=2/L-1/L^2\)，所以
\(\theta_{L,2}\to1/2\)；相对恢复判据确实检测到 \(q_\infty=0\)。
与之相比，BR19 的下界只有 \(O(L^{-2})\)，说明完整 star 见证只捕获实际增益的一部分。

作者的精确有限检查枚举了 36 个 \((w,L,m)\) 几何案例：
\(w=1,L=2,\ldots,8,m=2,3,4\)，以及
\(w=3,L=4,\ldots,8,m=2,3,4\)。
逐点检查完整 star、内缩范围、两个计数和所选 parity 的不相邻性；
另外用有理数验证 98 个薄网格、96 个厚网格尾和恒等式及 \(\beta=0\) 上界兼容性。
脚本及输出身份见来源记录，执行使用 uv run。
没有进行三维临界自旋模拟，亦未通过有限检查代替一般证明。

### 7.2 固定局部恢复不能单独控制体积和

一种诱人的论证是：唯一性使每个固定局部量的远边界预测消失，而 HQ 提供协方差算子有界，所以体积归一化预测也应消失。
仅凭这两种信息，该推理不成立。
取独立标准 Gaussian \(\xi_1,\ldots,\xi_n\)，观测
\(Z_n=n^{-1/2}\sum_i\xi_i\)。
则
\[
 K_n=\operatorname{Cov}(\mathbb E[\xi\mid Z_n])
   =\frac1n{\bf1}{\bf1}^{\mathsf T},\quad
 0\le K_n\le I,\quad (K_n)_{ii}=1/n\to0,
\]
\[
 {\bf1}^{\mathsf T}K_n{\bf1}=n.
\tag{BR41}
\]
每个固定坐标的预测二阶矩趋零，完整和仍被预测出全部方差。
这是有限投影矩阵的反机制，不是原三维最近邻 Ising 的反例；它准确定位“逐局部消失＋算子有界”所缺的统一集体控制。
本稿不把 Gibbs Markov 性缺失的这个 Gaussian 例子冒充对原目标的否定。

### 7.3 本批排除的捷径

- 把混号 pin 响应逐项用无条件二点函数绝对值控制，仍回到 SB48 的过大预算。trace-free 抵消在一般 pin 后不能直接恢复；本稿不重复该界为新进展。
- 把一个固定支持偶函数的远距协方差界套到支持随 \(R\) 增长的边界预测器，需要控制其随支持增长的常数。现有 EL 固定局部结论没有这层统一性。
- 把细边界平均换成独立、free 或全 plus 边界会改变 BR10 中的概率律。BR29–34 给出了可以使用 free/wired 的明确代价。
- 单层平面上不完整 star 的得分不 \(T\)-可测，无法用于 BR13 的投影等式；对得分再取 \(T\)-条件期望也不会自动保留 \(\operatorname{Cov}(F,S)=\mathbb E S^2\)。
- 绝对非零恢复与体积剩余的比例恢复不同。BR20、BR23 的严格正尾和可和，不构成 BR27 或 \(q_\infty=0\) 的证明。
- 临界 Gibbs 唯一性只关闭 BR35 的固定局部极限。本稿既不用动态遍历性替代谱密度零原子问题，也不交换固定局部与增长块极限。

### 7.4 接续方向与范围

最明确的下一步是寻找隔层投影中完整 star 以外的可观察方向，使新得分在实际混号条件律下仍有可控制的 Gram 代价。
若能在有限 free/wired 区间中认证尺度稳定的 BR27，或直接证明 BR26 的相对恢复累计发散，才会消去原零原子。
较弱但有实际价值的推进，是计算某些有限尺度的真实增益并通过 BR38 累积，保留对所有未算尺度的显式保底。

本稿已使 SB 的固定块证书严格变强、可组合，并提供实际边界平均的有限图区间入口。
它没有证明混号 pin 的总平方预算为 \(o(R^3)\)，没有证明 \(q_\infty=0\)，没有得到应力尺度 Ward/OS 所需全部估计，也没有解决原题要求的非高斯、全标度、全矩与 Möbius 共形协变结论。

