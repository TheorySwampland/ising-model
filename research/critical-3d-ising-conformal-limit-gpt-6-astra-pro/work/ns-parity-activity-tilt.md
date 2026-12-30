# 原始 NS parity 活动的局部降耦合恒等式与低活动尾界

2026-10-08，Ising 3.3.1，P19 候选研究稿。本文只接续原始 Gaussian pair-pair NS 概率律；P18 的正文与发布回执均不改动。有限定理允许任意有限自由铁磁图；无限临界结论严格限于每个固定尺度下的有限边支撑扰动与有限扰动参数。本文没有证明正的端口容量、实际残图上的正预测平均或非高斯幅度。

## 1. 本轮问题与既有方法归属

本轮尝试从原始 NS 随机 ports 的厚度及同一记录的协方差保留出发，推进 P18 的联合余项。得到的是一条精确的降耦合记录恒等式，以及原始概率下的 exposed-parity 低活动尾界。恒等式保留实际查询集 F 和实际残图 H，不以全图替代 H；从它到容量或残图保留仍有明确缺口。

“内部活动的热倾斜乘以 complement/full partition ratio，再利用 GKS 判定比值方向”是已有机制。own [current-contact-b444-intake/intake-revised.md](current-contact-b444-intake/intake-revised.md) 的 SH3、SH5 已重建该机制；那里采用完整四源 collision component、factorial-current 活动和第四 deficit 归一化。本稿将其重新组合到 peer NS6 的原始 pair-pair stopping parity 记录，采用原始 Gaussian 宏观端点事件的二点乘积归一化。没有将 deficit-normalized contact law 换名当成原始 NS law，也不作机制或热倾斜方法的首创声明。

## 2. 有限模型、原始源概率与宏观事件

设 \(\mathcal G=(V,E)\) 为有限、无自环的自由图，原始耦合为有限 \(J_e>0\)，记
\[
t_e=\tanh J_e\in(0,1),\qquad
Z_q(D)=\sum_{\substack{\zeta\subseteq E(D)\\\partial\zeta=\varnothing}}
       \prod_{e\in\zeta}q_e .
\tag{AT1}
\]
这里 \(q\) 表示一组 high-temperature edge parameters；\(Z_q\) 是 even-parity polynomial，不含 factorial-current 的 cosh 因子。所有删边图保留全部顶点。

固定非零 \(w\ge0\)，通过整个扰动保持原系数。记
\[
M_w=\sum_xw_x\sigma_x,\qquad
V_q=\langle M_w^2\rangle_q>0.
\tag{AT2}
\]
原始 \(Q_t\) 独立选两组 ordered source pairs：
\[
Q_t(a,b,c,d)
=\frac{w_aw_bw_cw_d\,G_t(a,b)G_t(c,d)}{V_t^2}.
\tag{AT3}
\]
每组随后取该源边界的原始 current。重复源取消 parity charge，但物理 marks 保留。以下使用 NS4 的一个预先固定 vertex/incident-edge order；同一 order 用于所有 q。

取四个确定的顶点集合 \(A_1,\ldots,A_4\)，令
\[
E_*=\{a\in A_1,\ b\in A_2,\ c\in A_3,\ d\in A_4\},\qquad
w_i=w\,\mathbf1_{A_i},\qquad
C_{ij}(q)=\langle M_{w_i}M_{w_j}\rangle_q.
\tag{AT4}
\]
独立 ordered pairs 直接给
\[
Q_q(E_*)=\frac{C_{12}(q)C_{34}(q)}{V_q^2}.
\tag{AT5}
\]
假设原始 \(C_{12}(t)C_{34}(t)>0\)。本稿的条件概率只除以这个原始宏观事件的质量；没有 collision conditioning 或 deficit 分母。降低耦合后的二点乘积可以为零，届时下述原始法恒等式仍以零右端解释，不使用零质量条件法。

实际 critical 应用取
\[
w=w_L,\qquad w_L(x)=e^{-|x|_2^2/(2L^2)}
\]
及 P18 NC4–NC6 的四个固定宏观窗口。此时 \(w_i\) 是 Gaussian 的窗口限制，不是用 bump 本身替换原始源。P18 的 bump 只用于证明同一 regular scale class 上 \(Q_t(E_*)\ge p_0>0\)。

## 3. 同一个 stopping parity cylinder

记
\[
\alpha=(a,b,c,d,F,\eta_1,\eta_2),\qquad H_\alpha=\mathcal G\setminus F.
\]
\(\eta_i\) 包含每条 queried edge 上的 parity，特别包含两色均为零的记录。NS4 的停止规则只读已有 marks 和这些 parity。NS5 使残余源向量为零；NS6 的 cylinder property 因而对每组 positive q 给
\[
Q_q(\alpha)
=\frac{w_aw_bw_cw_d}{V_q^2 Z_q(\mathcal G)^2}
 \left(\prod_{e\in F}q_e^{\eta_1(e)+\eta_2(e)}\right)
 Z_q(H_\alpha)^2.
\tag{AT6}
\]
不同 q 下合法的组合查询历史相同。正概率 fibers 才被条件化；零权项由有限非负和解释。这里暂时没有 queried padding \(\xi\)。

取逐边 \(0\le s_e\le t_e\)，先在全部 \(s_e>0\) 时推导，并在有限图上由多项式连续性包括零参数端点。定义
\[
\Lambda_{s,t}(\alpha)
 =\prod_{e\in F}\left(\frac{s_e}{t_e}\right)^{\eta_1(e)+\eta_2(e)},
\]
\[
R_F(q)=\frac{Z_q(\mathcal G\setminus F)}{Z_q(\mathcal G)},\qquad
\rho_{s,t}(\alpha)=\frac{R_F(s)}{R_F(t)}.
\tag{AT7}
\]
零参数端点采用 \(0^0=1\)。两处 \(H_\alpha\) 都是同一条原始记录的真实删边图。比较式不是在 q 改变后重新选一条有利记录或删除集。

逐项取消 AT6 的因子，得到
\[
Q_t(\alpha)\Lambda_{s,t}(\alpha)\rho_{s,t}(\alpha)^2
=\left(\frac{V_s}{V_t}\right)^2Q_s(\alpha).
\tag{AT8}
\]
有限图只有有限多个 parity stopping records，故所有随后求和与导数都是有限运算。

## 4. Parity partition ratio 的正确单调方向

对任意固定子图 D，令 \(\pi_q^D(e)\) 为其 genuine vacuum parity 中 e 为 odd 的概率；若 e 不在 D，定义为零。把 even polynomial 按是否含 e 分开。对于 \(e=uv\in E(D)\)，
\[
Z_q(D)=Z_q(D\setminus e)
 \bigl(1+q_e G_{q,D\setminus e}(u,v)\bigr),
\]
\[
\pi_q^D(e)
=q_e\partial_{q_e}\log Z_q(D)
=\frac{q_e G_{q,D\setminus e}(u,v)}
       {1+q_e G_{q,D\setminus e}(u,v)}.
\tag{AT9}
\]
这是 parity occupation，不能用 spin bond correlation 直接替代它。

GKS 给
\(0\le G_{q,D\setminus e}(u,v)\le G_{q,\mathcal G\setminus e}(u,v)\)。
右端分式随该 correlation 增加，所以
\[
0\le\pi_q^D(e)\le\pi_q^{\mathcal G}(e)
\quad\text{对每条 e，包括删去的边}.
\tag{AT10}
\]
因而对固定 F，
\[
q_e\partial_{q_e}\log R_F(q)
=\pi_q^{H_\alpha}(e)-\pi_q^{\mathcal G}(e)\le0.
\]
沿任意逐边降参数的路径积分，得到
\[
\boxed{\rho_{s,t}(\alpha)\ge1.}
\tag{AT11}
\]
若某个 \(s_e=0\)，先取正参数下降到它，再用 \(Z_q(D)\ge1\) 和有限多项式连续性通过该端点。
这里用的是确定图上的 GKS 和 partition derivative；没有假设 current support 具有 FKG，也没有假设第四 deficit 随确定删边单调。

还有后续 infinite passage 所需的统一界。设只在有限边集 B 上改变参数。单独改变一条边时，令 \(h=G_{q,D\setminus e}(u,v)\in[0,1]\)，则
\[
\frac{1+s_e h}{1+t_e h}
\ge\frac{1+s_e}{1+t_e}.
\]
边不在 D 时相应比值为一。逐边相乘，定义
\[
c_B(s,t)=\prod_{e\in B}\frac{1+s_e}{1+t_e}>0,
\]
便有对每个子图 D、每条记录统一的
\[
c_B(s,t)\le\frac{Z_s(D)}{Z_t(D)}\le1,\qquad
\boxed{1\le\rho_{s,t}(\alpha)\le c_B(s,t)^{-1}.}
\tag{AT12}
\]
该常数允许依赖固定扰动边集和参数；不宣称它在 \(L\to\infty\) 时一致。

## 5. 原始宏观源法中的精确恒等式与低活动尾

在 AT8 上先乘 \(\mathbf1_{E_*}\)，再对全部 stopping records 求和。使用 AT5，恰好得到
\[
\begin{gathered}
E_{Q_t}\!\left[
 \mathbf1_{E_*}\Lambda_{s,t}\rho_{s,t}^2\right]
=\frac{C_{12}(s)C_{34}(s)}{V_t^2},\\
\boxed{
E_{Q_t}\!\left[\Lambda_{s,t}\rho_{s,t}^2\mid E_*\right]
=\frac{C_{12}(s)C_{34}(s)}
        {C_{12}(t)C_{34}(t)}
=: \mathcal R_{E_*}(s,t).
}
\end{gathered}
\tag{AT13}
\]
所以 normalized source-law likelihood 本身是
\[
\frac{Q_s(\alpha\mid E_*)}{Q_t(\alpha\mid E_*)}
=\frac{\Lambda_{s,t}(\alpha)\rho_{s,t}(\alpha)^2}
       {\mathcal R_{E_*}(s,t)}
\tag{AT14}
\]
（此式只在分母 \(\mathcal R_{E_*}>0\) 时使用）。AT13 在右端为零时仍有效。把 \(E_*\) 取为全部 source tuples，得到同一个原始 \(V_t^2\) 法上的无条件版本：
\[
E_{Q_t}[\Lambda_{s,t}\rho_{s,t}^2]=(V_s/V_t)^2.
\]

现固定确定的 \(a_e\ge0\)、有限 \(u\ge0\)，置
\[
s_e(u)=t_e e^{-u a_e},\qquad
N_a(\alpha)=\sum_{e\in F}a_e\bigl(\eta_1(e)+\eta_2(e)\bigr).
\tag{AT15}
\]
双 odd 边在 \(N_a\) 中计两次；double-zero queried padding 不计入。参数 a 不得在看到 \(\alpha\) 后再选择。AT11、AT13 给
\[
\boxed{
E_{Q_t}[e^{-uN_a}\mid E_*]
\le \mathcal R_{E_*}(s(u),t).
}
\tag{AT16}
\]
右端可再与一取最小值，虽然 GKS 已保证它不超过一。对任意确定 \(q\ge0\)，
\[
\boxed{
Q_t(N_a\le q\mid E_*)
\le\min\{1,e^{uq}\mathcal R_{E_*}(s(u),t)\}.
}
\tag{AT17}
\]
这是原始 conditional-on-endpoints 概率的低活动尾界。推导只是
\(e^{-uN_a}\ge e^{-uq}\mathbf1_{\{N_a\le q\}}\)。
它没有把大活动事件假定为正容量事件。

## 6. 完整 padding record 的额外 likelihood 不能丢掉

原始完整 NS law 还要按 NS9–NS11 加 queried padding。令
\[
D_\alpha=\{e\in F:\eta_1(e)=\eta_2(e)=0\},\qquad
\xi_e\mid\alpha\sim\operatorname{Bernoulli}(t_e^2)
\]
相互独立。写 \(\bar Q_t\) 为 \((\alpha,\xi)\) 的完整概率律。

若比较同一完整记录在 s、t 下的权重，除了 AT8，还必须乘
\[
B_{s,t}(\alpha,\xi)
=\prod_{e\in D_\alpha}
 \left(\frac{s_e^2}{t_e^2}\right)^{\xi_e}
 \left(\frac{1-s_e^2}{1-t_e^2}\right)^{1-\xi_e}.
\tag{AT18}
\]
于是
\[
\bar Q_t(\alpha,\xi)\Lambda_{s,t}\rho_{s,t}^2 B_{s,t}
=\left(\frac{V_s}{V_t}\right)^2\bar Q_s(\alpha,\xi).
\tag{AT19}
\]
对每个固定 \(\alpha\)，\(E_{\xi,t}[B_{s,t}\mid\alpha]=1\)。
由于 \(E_*,N_a,\Lambda,\rho\) 都只依赖 parity record，边缘化 \(\xi\) 后 AT13–AT17 才直接保留。它们在完整原始 NS law 下也成立，含义是对 padding 已作平均。

对于依赖真实 ports 的额外统计 f，例如 P18 的容量与 \(\lambda_*\)，不能在
\(E[f\Lambda\rho^2B_{s,t}]\) 中把 \(B_{s,t}\) 删掉。它既不逐点大于一，也不在看到 f 后仍有条件均值一。因此本稿没有由 AT16 自动推导 port-capacity 或 retention 的倾斜比较。

## 7. 可局部核验的 query score 恒等式

定义固定参数 t 上的 edge derivative
\[
\mathcal D_a=\sum_e a_e t_e\partial_{t_e}.
\]
对 AT13 在 \(u=0\) 作有限图上的右导数。AT7、AT10 给
\[
\left.\frac{d}{du}\log\rho_{s(u),t}(\alpha)\right|_{u=0}
=\sum_ea_e[\pi_t^{\mathcal G}(e)-\pi_t^{H_\alpha}(e)].
\]
\(\Lambda=e^{-uN_a}\)，而右端 \(\mathcal R\) 的导数为
\(-\mathcal D_a\log(C_{12}C_{34})\)。因此
\[
\boxed{
E_{Q_t}[N_a\mid E_*]
=\mathcal D_a\log\!\bigl(C_{12}(t)C_{34}(t)\bigr)
+2E_{Q_t}\!\left[
 \sum_ea_e\{\pi_t^{\mathcal G}(e)-\pi_t^{H_\alpha}(e)\}
 \,\middle|\, E_*\right].
}
\tag{AT20}
\]
两处 log derivatives 使用不变的 source coefficients \(w_i\)。特别
\[
\mathcal D_a\log C_{ij}(t)
=\frac1{C_{ij}(t)}
 \sum_{e=xy}a_e\,\frac{t_e}{1-t_e^2}
 \operatorname{Cov}_t(M_{w_i}M_{w_j},\sigma_x\sigma_y)\ge0.
\tag{AT21}
\]
因 \(J_e=\operatorname{atanh}t_e\)，确实
\(t_e\partial_{t_e}=t_e(1-t_e^2)^{-1}\partial_{J_e}\)。
非负性来自 \(w_i,w_j\ge0\) 与 GKS 对 spin products 的 covariance 不等式。AT20 的后项也逐记录非负。

无条件版本为
\[
\boxed{
E_{Q_t}N_a
=2\mathcal D_a\log V_t
+2E_{Q_t}\sum_ea_e[\pi_t^{\mathcal G}(e)-\pi_t^{H_\alpha}(e)].
}
\tag{AT22}
\]
这是 source-normalization 的 exact score accounting。它保留局部 vacuum-parity depletion；没有用总体 RC variance-loss budget 替代该项，也没有反向把活动量下界当作热响应下界。

## 8. 真正 critical fixed-L passage：有限边支撑、有限 u

现在原始模型固定为最近邻 critical free Ising on \(\mathbb Z^3\)，\(t_e=\tanh\beta_c\)，源为完整 \(w_L\)。本节首先固定一个实尺度 L、四个 P18 宏观窗口、一个确定有限边集 B，以及支持于 B 的有限非负 \(a_e\)。参数 \(0\le u<\infty\) 固定，故每条改变后的 \(s_e=t_e e^{-ua_e}\) 仍为正；B 可以随 L 选择，但不能随记录选择。

### 8.1 实际局部 spin laws

通过包含 B、所有有限 source cutoffs 的真正 free outer boxes 取极限。对于任意固定 finite F，两个图
\(\mathcal G_n\setminus F\) 在 t、s 下的 spin laws 均有确定局部极限。具体地，在 t 的删边状态上把 B 中尚存的边降低，采用 bounded strictly positive local density
\[
\frac{\exp[-\sum_{e\in B\setminus F}(J_e-J_e(s))\sigma_e]}
{\left\langle
 \exp[-\sum_{e\in B\setminus F}(J_e-J_e(s))\sigma_e]
 \right\rangle_{t,H}}.
\tag{AT23}
\]
删去固定 F 本身也由有限局部 density 从临界自由态取得。由此不需要对整个无限 parity field 条件化。

有限 partition quotient 的极限可以直接定义为局部 spin expression：
\[
\frac{Z_s(H)}{Z_t(H)}
=
\prod_{e\in B\setminus F}\frac{\cosh J_e}{\cosh J_e(s)}
\left\langle
e^{-\sum_{e\in B\setminus F}(J_e-J_e(s))\sigma_e}
\right\rangle_{t,H}.
\tag{AT24}
\]
这里左侧只是该有限扰动 quotient 的 notation，不是假设无限总体 partition function 有限。全图版本使用 B，残图版本使用 \(B\setminus F\)；二者之比定义 \(\rho_{s,t}(\alpha)\)。AT12 的同一个统一界通过极限。

### 8.2 完整记录与期望

采用 NS §6、NS21–NS23 已建立的 fixed-source marked-record total-variation passage：每个原始 critical fixed-source NS stopping record 几乎必然有限，完整 parity record 与 queried padding 从真正 free outer boxes 收敛。每个固定 \(\alpha\) 的 H、F 都是有限删除对象，AT24 给对应 quotient 的逐记录收敛。

在本节的固定 B、u 下，
\[
0\le\Lambda\le1,\quad
1\le\rho\le c_B^{-1},\quad
0\le N_a\le2\sum_{e\in B}a_e.
\tag{AT25}
\]
因此 \(\Lambda\rho^2\) 有与记录、外盒大小无关的上界 \(c_B^{-2}\)。先截取有限个完整记录，再使用 total variation，便可通过 AT13 的期望；没有未付的 unbounded-core uniform integrability。每个固定记录的
\(\pi_t^{H}(e)\) 由有限残图二点函数通过，且 score 求和至多 \(\sum_B a_e\)。AT20、AT22 可以直接从有限等式取极限，不需要对一个未经证明可微的 infinite-record expectation 求导。

### 8.3 完整 Gaussian 和原始端点事件

对于无条件式，删除 source cutoff 使用 NS22 的原始 endpoint-and-current total-variation bound
\[
1-\left(\frac{V_{w_L\mathbf1_{\Lambda_K}}}{V_{w_L}}\right)^2\to0.
\]
所有式中的记录统计受 AT25 的固定上界控制。Spin normalizers 的尾部由
\[
|V_w^D-V_v^D|
\le(\|w\|_1+\|v\|_1)\|w-v\|_1
\]
一致控制，适用于任意上述原始或局部降低后的状态。AT21 的有限边 covariance 也由同一个确定 source tail 通过。

条件 \(E_*\) 的四个窗口在固定 L 时有限，所以当 cutoff 已包含所有窗口时，条件端点/current law 不再依赖窗口外的源系数。它确实是完整 Gaussian original law 条件在 \(E_*\) 上的概率律；恢复其原始质量时仍用 AT5 的完整 \(V_t^2\)。原始 \(C_{12}(t)C_{34}(t)>0\)，故条件期望的 passage 没有消失分母。降低后的 \(C_{ij}(s)\) 是同一 \(w_i=w_L\mathbf1_{A_i}\) 在真正局部降低后的 infinite free spin law 中的二点和。

由此 AT13、AT16–AT17、AT20–AT22 全部在这个固定 L 的原始 infinite critical Gaussian NS law 中成立。此后才能改变 L；每个 L 可以有自己的有限 B、a、u，但本稿没有提出跨 L 的一致 source or record convergence rate。

本稿不声称全图 homogeneous 降耦合的 infinite weighted identity，也不把有限支撑的界常数移到无限边集上。

## 9. 实际 queried-core 顶点数的概率界及容量缺口

在 cubic lattice 上，令 \(U\) 是确定有限顶点窗口，只选两端均在 U 的内部边：
\[
a_e=\mathbf1_{\{e\subset U\}},\qquad N_U=N_a.
\]
令 \(O_\alpha=\{e\in F:\eta_1(e)+\eta_2(e)>0\}\)，\(A_\alpha\) 为其全部端点，并保留全部物理 marked singletons。这正是 NS7 的 exposed odd-union。每条 \(O_\alpha\cap E(U)\) 的两端都在 \(A_\alpha\cap U\)，且 lattice degree 为六。因此
\[
N_U
\le2|O_\alpha\cap E(U)|
\le2\cdot\frac{6|A_\alpha\cap U|}{2}
=6|A_\alpha\cap U|.
\tag{AT26}
\]
第一项的二明确包含双 odd 边；第二项的二来自 internal-edge degree counting。若只要求边与 U 相接、允许另一端在外，不能使用这个内部边因子六。

从 AT17 得到真正的原始端点条件概率界
\[
\boxed{
Q_t(|A_\alpha\cap U|\le q\mid E_*)
\le\min\{1,e^{6uq}\mathcal R_{E_*}(s(u),t)\}.
}
\tag{AT27}
\]
所以，只要能在某个确定有限窗口上证明右端小于一，就得到了该窗口中的 exposed-core union 顶点数的概率下界。这个结论没有换成一次 independently augmented current，也不依赖 collision-normalized record law。

它仍没有关闭 P18 的
\[
\mathcal B_L=
E_{\bar Q_t}\!\left[
 \mathbf1_{E_*\cap J^c}
 \kappa_-\kappa_+(1-\lambda_*)^2
\right].
\]
准确边界如下。

1. AT27 的对象是两色 exposed odd-union 的普通并集；它没有把质量分别分配给 \(A_-\cap U_-\)、\(A_+\cap U_+\)。一色 exposed field 也可能包含在另一 marked component 中查询到的 source-free loop，不能仅按颜色将活动量归属于某个物理 port。
2. 许多活动边或许多顶点不能单独控制 positive-cone capacity。Capacity 需要同一记录中一个 normalized positive weight 的 G-energy 上界；AT16 不控制 pair distances 或该能量。
3. \(\rho\) 保留的是局部热改变下的 even partition ratio。它不是 P18 中 covariance retention \(1-\lambda_*\)。本稿没有证明这两者的正量级比较。
4. AT18 的 padding likelihood 解释了为什么不能给依赖 ports 的任意 f 直接搬用未加权的 AT16。另一个独立的 active-boundary/padding 研究稿可以处理 padding 自身，但其是否成立必须按自己的完整证明审阅，不能由本稿代替。

因此，一条仍需新输入的具体途径是：在原始端点事件上，以不消失概率同时控制两侧窗口的正权 G-energy，并在同一记录上保留这些 weights 的跨窗口 \(G_H\)-covariance。AT13 提供了可逐项核验的原始 record reweighting；AT17、AT27 提供了可尝试估计的确定 thermal-ratio 右端。本文没有从现有 regular two-point bounds 推出这些联合事件的正下界。这是一次有精确成果的思路评估，不是原始下界的闭合。

## 10. 实际读取范围、来源与审阅角色

本批的 peer baseline 固定为 [82493f8bc3a68db1e1cbff2ad6d7195f9ac1cb04](https://github.com/TheorySwampland/ising-model/tree/82493f8bc3a68db1e1cbff2ad6d7195f9ac1cb04/research)。own P17/P18 的后续采用有各自冻结稿与发布绑定；本稿没有改写它们。

- peer [native-two-parity-stopping-batch14.md](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/native-two-parity-stopping-batch14.md)：本轮重读 NS1–NS13 的全部原始法/查询/padding 论证，并完整重读 §6、NS21–NS23 的 fixed-source / complete Gaussian passage。本稿有限 algebra 直接依赖 NS6；padding 依赖 NS9–NS11。多端口 NS14–NS20 的先前阅读不是新的 probability lower input。
- own [ns-critical-transversal-obstruction.md](ns-critical-transversal-obstruction.md)：采用冻结 P18 的 Gaussian 宏观事件、同一 regular-scale 正质量及 NC17 的精确缺口。P18 author SHA-256 为 62a7614baff27f8d7ee8c04674a44c8f1245838891f9bf47053e011441442db2。
- own [current-contact-b444-intake/intake-revised.md](current-contact-b444-intake/intake-revised.md)：本轮完整重读 §§1–4，尤其 SH3–SH6 的 intrinsic softening、partition ratio 方向、fourth-deficit normalization 及局部 passage。它作为既有机制归属与法则区别，不作为 NS density 或任何未证 capacity 的替代证明。没有把它所列六份 peer 文件的历史全读范围宣称为本轮的新阅读。
- 为 bounded prior-art comparison，对 own 和 3.3.2 / 3.3.3 / 3.3.4 的 work Markdown 搜索了 parity occupation、exposed activity、thermal/stopping 与 Laplace/parity 的交叉文字。实际命中 SH intake 和 source-occupation-resolvent 的验证叙述；只对命中段作对照。这个有限范围的搜索不证明全库或文献中不存在相同命题。
- 同轮曾读取 own thermal-response-metric 的前部作为比较；其文件本身标明了旧确定耦合 deficit monotonicity 的依赖缺口。本稿不采用该方法、CJN monotonicity 或其给出的 integrated response bounds。AT9–AT12、AT20–AT22 由这里写出的有限 parity polynomial、GKS 与 Gibbs derivative 直接推导。

本稿主推导由协作代理 survey_332_333 写出。survey_334_335 在收到公式后独立重构了 \(\rho\) 的方向、macro normalizer 和 score 符号；其另行提出的 active-boundary padding 结果不作为本稿已审输入。根代理要求把无限结果严格限于有限边支撑、区分 parity/padding，并另行准备独立有限校准。survey_early_unit 受委派作这份最终稿的整稿非作者审阅；在其审阅实际完成前，不把该标签当作数学通过。

没有运行新的大规模枚举，没有修改 peer unit 或冻结 P18。以上结果不完成原始 O1–O5 中任何一项。
