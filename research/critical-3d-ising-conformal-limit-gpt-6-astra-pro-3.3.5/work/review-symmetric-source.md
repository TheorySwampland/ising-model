# Review of the newly synchronized symmetric-contact source

日期：2026-10-07。第九批后续来源对照。完整读取完成记录：
**2026-10-07 12:56:38 UTC**。

**结论：新同步 -2 正文的协方差定理与本 unit 已完成的独立重建相符；对其轴向补充逐式核算，未发现数学缺口。**
当前通过范围为下列固定正文式 (1)–(60) 的协方差、源约定和轴向结论。
其 review 的批准标签不是本稿的证明输入。
热变形、严格非高斯或全场 law 等历史长链没有由本次对照重新批准。

## 1. 时间、归属和固定来源

本 unit 的 [symmetric-contact.md](symmetric-contact.md) 最初以
\(731a34cea511eda2cdbad84cda6fa59755af6209\) 为完整远端快照，
从已同步的 anisotropic-bond-variance 及本 unit 原生正转移出发重建 HQ。
当时已经读过论坛 comment 6037030556 的方向报告，但固定远端树内没有其接触协方差主稿和 review。
该完整重建先行完成，交由独立分支和 root 核算，并报告冻结版本
\(0232f99ce85a47a1cd952bef9d4b386a23e19856\)。

此后 root 刷新到
[c8122636e77087a92b4aa7dbf967804f406776ad](https://github.com/TheorySwampland/ising-model/commit/c8122636e77087a92b4aa7dbf967804f406776ad)，
告知 -2 正文现已同步。本分支才通过 connector 取得以下完整文本。
本稿记录这个**后来读取的来源对照**，不把后来读到的主稿倒写成先前证明的输入，
也不把已知论坛方向下的独立重建称为对同行结果的首创。

路径前缀均为 research/critical-3d-ising-conformal-limit-2/msg/：

| 文件 | Git blob | 字节／行数 |
| --- | --- | --- |
| anisotropic-contact-covariance.md | b40f98171767a6d13992d307873b901de4184b8b | 37,239／628 |
| anisotropic-contact-covariance-review.md | 25723314cc9e57e100a8c8f8433086dcbe091f7b | 20,798／228 |
| anisotropic-bond-variance.md | e80b702f0c254b1489578fbf64ff6c1c4af44558 | 17,424／315 |

每个返回 blob 均与这一 ref 的未截断递归 tree 一致；原字节也逐项核对。
永久来源定位和读取范围见
[source-pins-c812-contact.json](../input/source-pins-c812-contact.json)。

旧 AV 主稿 blob 为
\(d7020bc36ae9b33cae84aad01cbba7a2eeb441eb\)，16,618 字节。
完整字节比较确认：**旧正文就是新正文的完整前缀，唯一变化为末尾追加 806 字节的接触结果说明。**
因此本批先前重建使用的矩阵切片证明没有被后来悄然更换。
旧 AV review 的 blob
\(8782208fe50f9f60d02f9bfbe838ef4f179f5e86\)
在新 tree 中也保持不变。

## 2. 结论和实际源对象一致

同行用坐标编号 \(0,1,2\)，本稿用 \(1,2,3\)；重新编号后
\[
K_i(x)=\tfrac12[B_i(x)+B_i(x-e_i)],\qquad Q=PK
\]
完全相同。两个普通 covariance multiplier 是同一有界卷积算子的版本。
同行式 (30)、(42) 分别为
\[
\|\mathsf F(k)-\kappa P\|
\le C\sum_i(1-\cos k_i),
\]
\[
|\operatorname{Cov}(Q(h),Q(g))-\kappa\langle Ph,Pg\rangle|
\le C\sqrt{\mathcal D(Ph)\mathcal D(Pg)}.
\tag{SS1}
\]
这正是本 unit 的 SC2、SC3。两者都给
\(\kappa\ge\operatorname{sech}^4(6\beta_c)>0\)。
原点本质极限的唯一性还说明两稿的 \(\kappa\) 必须相等。

同行先陈述本质一致的原点极限，再在量化证明中固定闭角代表。
本 unit 先建立全闭角连续代表，最后得到逐点版本。
这些代表选择不改变协方差或 (SS1)。

(SS1) 的 Fourier 权重恰为平方格点梯度的一半：
\[
\int\sum_i(1-\cos k_i)|\widehat h(k)|^2
\,\frac{dk}{(2\pi)^3}=\frac12\mathcal D(h).
\]
常数吸收这个 \(1/2\) 后，同行式 (42) 的规范正确。

固定正物理反射间隙使两反射锚点支持严格分离，contact 项逐格点精确消失。
同行据此得到 symmetric \(C_c^1\) 源的平方 OS 范数 \(O(N)\)。
midpoint \(C_c^2\) 系数相对 endpoint-average 的误差为 \(O(N^{-2})\)，
普通 bond covariance 的双和为 \(O(N^4)\)，故 remainder 方差 \(O(1)\)，
保留平方 OS 范数 \(O(N)\)。
common-anchor outgoing \(C_c^1\) 仅有 \(O(N^{-1})\) 系数误差，
相应 remainder 方差 \(O(N^2)\)，所以这一证明只给 \(O(N^2)\)。
midpoint 的实际均值显式扣除，三种约定没有被混用。

## 3. 两条长链的关键差异核对

### 3.1 普通矩阵切片确实可用于 symmetric 键

中心对称键在坐标符号反射下不产生锚点移动。
交换 \(i,j\) 的对角反射使 \(S_{ij}=K_i-K_j\) 变号，
其 normal support 仍只有中心及两侧一层。
因此滞后 \(n\ge2\) 的负矩阵项、两个例外短滞后、
带任意实切向系数的 slicing 和第二次 slicing 均与旧 AV 相同。
最后仍是 body-diagonal line 上由 infrared／Lebowitz 给出的可和核。
同行没有假设分量依赖的平均算子与 \(P\) 交换。

### 3.2 lag two 与本稿 lag four 都保留了支撑距离

同行在闭半侧 OS 空间取 \(X_a\) 的中心为 \(e_j\)，
支撑落在 \(0,1,2\) 三层，得到
\[
c_{n+2}[b]=(F_b,T_j^nF_b)_\theta,\qquad n\ge0.
\tag{SS2}
\]
site RP 允许 plane spins，有限平面条件化给闭半侧正性；
bond RP 给 \(T_j\ge0\)。null descent、dyadic contraction 均在实际自由态完成。

本 unit 选择中心 \(2e_j\)，从 lag four 开始作矩阵联合谱分解，
故高谱权为 \(\lambda^{-4}\)；同行使用 lag two，
高谱权为 \(\lambda^{-2}\)。
这是合法起始位置不同，不是忘记了两个支撑层。

对角方向 \(v=e_i-e_j\) 的一步正性由真正的 site plane \(q=1\) 给出。
\(S_{ij}\) 中心移至 \(v\) 后支撑层为 \(1,2,3\)，对角反射为奇，
所以同行准确取得 \(-c_{n+2}\) 的正 Hausdorff 序列。

### 3.3 谱纤维、\(\lambda=1\) 与低谱修正

同行从 (SS2) 的全部 Hausdorff differences 出发：
测试任意切向三角多项式，在同一个满测集上得到
\[
c_n(k')=\int_{[0,1]}\lambda^{n-2}\,d\mu_{k'}(\lambda),
\qquad n\ge2,\qquad \mu_{k'}([0,1])\le C|a|^2.
\tag{SS3}
\]
只有可数个 difference 条件；矩唯一性和多项式稠密性给可测核。
对每个好纤维，bounded normal density 的 Riemann–Lebesgue 引理给
\(c_n(k')\to0\)，从而排除 \(\lambda=1\) 原子。
这与本 unit 用正 Poisson 测度排除 Dirac 原子的办法兼容。

在 \(\lambda=1/2\) 分谱后，高谱 Poisson 部分正且随 normal 角减小。
短滞后必须补偿 \(1+2\lambda\cos\omega\)，同行式 (19) 完整保留了它。
低谱满足
\[
\sum_{n\ge2}n^2\,2^{-(n-2)}=22,
\]
因此 remainder derivative 的三个代价为 \(2+4+44=50\)，
得到 \(|R'|\le50C|a|^2\sin\omega\)。
这个常数对切向纤维一致。
减去 \(A\sum_j(1-\cos k_j)P\) 才得到 Loewner 递减；符号正确。

### 3.4 零频和 alias 没有直接代入坏纤维

本 unit 的统一闭角连续构造较早完成；
同行先用正 mollification 将分布单调性转成 Lebesgue 点次序，
由一个接近 essential supremum 的内点夹住整个小角，得到本质一致 corner limit。

量化阶段，normal 坐标远离零时 Poisson 的前两阶导数对其他坐标一致有界。
由此在其余两个坐标不为零的矩形内取得连续代表。
在 index-two 子格上，准确 alias 是
\[
H(\alpha,\eta,\zeta)
=\frac12\!\left[
f_{ij}\!\left(\frac{\eta+\alpha}{2},
              \frac{\eta-\alpha}{2},\zeta\right)
+f_{ij}\!\left(\frac{\eta+\alpha}{2}+\pi,
              \frac{\eta-\alpha}{2}+\pi,\zeta\right)
\right].
\tag{SS4}
\]
两个预像、系数 \(1/2\) 以及高频 alias 都保留。
同行先取好且非零的 \(\eta\)，在 \(\alpha=0,2t\) 使用连续代表；
再沿好 \(\eta\to0\) 取极限，未把 Hausdorff 表示直接限制到坏纤维 \(\eta=0\)。

高频 corner 的偶周期性令一阶导数在 \(\pi\) 为零；
逐个坐标的二阶界已足够给 \(O(t^2)\)，不需要混合二阶导数。
这等价于本 unit 在 \(s=1-\cos k\) 的高端 Lipschitz 控制。
遂得受控两坐标的 pair flatness，常数对第三坐标好纤维一致。

最后的闭角右极限由 bounded Loewner monotonicity 存在。
保持非零坐标的导数界对其余趋零坐标一致，
所以右极限与固定这些正坐标相容，pair flatness 可以通过到零剩余坐标。
这是修补 third-coordinate 推导所需的真正边界论证，正文已经给出。

### 3.5 正矩阵确实控制了第三坐标

同行定义
\[
\mathsf A(k)=\kappa P-\mathsf F(k)
+A\sum_r(1-\cos k_r)P\succeq0.
\]
在 \(k=t e_l\) 上，用受控 pair \((i,l)\)、\((j,l)\) 给两个差分极化的
\(O(t^2)\) bound，再由
\[
u_{ij}=u_{il}-u_{jl},\qquad
\langle u_{ij},\mathsf A u_{ij}\rangle
\le2\langle u_{il},\mathsf A u_{il}\rangle
+2\langle u_{jl},\mathsf A u_{jl}\rangle
\]
补齐第三坐标。
本 unit 用同一 trace-free 平面上的正 frame 恒等式；
两种方法依赖的是同一个正矩阵，不能用三个无关标量界代替。
三个差分二次型经极化确定二维 trace-free 空间上的全对称矩阵，故算子范数界成立。

contact 系数下界也一致：先条件化有限偶端点，再对每个端点条件化其有限奇邻居，
两次真实 DLR 方差下界各给 \(\operatorname{sech}^2(6\beta_c)\)。
每条物理边只计一次，得到平方系数和的 \(\operatorname{sech}^4\) 下界。
它并不声称任意离散对称平均都保留全部系数范数。

## 4. 新增轴向补充：完整局部复核

同行式 (47)–(60) 比先前论坛报告和本 unit 的 HQ 主陈述多出以下轴向信息。
本次独立重算如下。

### 4.1 canonical axis 的 Hausdorff measure 可合法取得

令 \(\mathsf F_j(t)=\mathsf F(t e_j)\)，使用前述闭角代表。
对 \(\delta\le|t|\le\pi\)，normal derivative 的一致界及 tangential corner limit
给 equicontinuity，从而在该 compact normal 区间一致收敛。
对 \(|t|\le\delta\)，HQ 同时把好纤维和 axial limit 控制在
\(\kappa P+O(\delta^2)\) 内。
先取小 \(\delta\)，再让两个切向坐标趋零，得到整条 normal circle 上的一致通过。

因此 Fourier 系数与所有 matrix Hausdorff inequalities 可以取极限：
\[
C_n^{(j)}=\frac1{2\pi}\int e^{int}\mathsf F_j(t)\,dt
=\int_{[0,1]}\lambda^{n-2}\,dM_j(\lambda)\succeq0
\quad(n\ge2).
\tag{SS5}
\]
矩阵测度由标量测度极化和矩唯一性构造。
\(\lambda=1\) 原子必须在这个新 axis measure 上重新排除，
不能仅由每个逼近测度没有原子推出；
同行确实重新用了连续 axial density 的 Riemann–Lebesgue 引理。

这些 \(C_n^{(j)}\) 是 canonical transverse zero mode 的 Fourier 系数，
不是三维点核在 \(ne_j\) 的值，也没有假定横向 covariance 绝对可和。

### 4.2 Abel 先于二次可微性

轴向 density 在零点连续，故 Abel 和收敛。
对 \(n\ge2\)，\(C_n^{(j)}\succeq0\)，所以 Abel 权增加时矩阵和单调，
得到
\[
\sum_{n\ge2}C_n^{(j)}
=\tfrac12[\kappa P-C_0^{(j)}-2C_1^{(j)}].
\tag{SS6}
\]
取有限维 trace 才取得绝对算子范数可和；
随后 Fourier 级数一致代表该连续 density。
这避免预先假设绝对收敛。

于是
\[
2\sum_{n\ge2}(1-\cos nt)C_n^{(j)}
=\kappa P-\mathsf F_j(t)-2(1-\cos t)C_1^{(j)}.
\tag{SS7}
\]
左侧正，右侧由 HQ 为 \(O(t^2)P\)。
先取任意有限部分和除以 \(t^2\)，再令 \(t\to0\)，
得到 \(\sum_{n=2}^J n^2C_n^{(j)}\preceq CP\)，常数与 \(J\) 无关。
正性与 trace 给
\[
\sum_{n\ge2}n^2\|C_n^{(j)}\|<\infty,\qquad
D_j:=\sum_{n\ge2}n^2C_n^{(j)}
=\int_{[0,1)}
\frac{4-3\lambda+\lambda^2}{(1-\lambda)^3}\,dM_j(\lambda).
\tag{SS8}
\]
核在零处为 \(4\)，准确对应 lag two。

高谱部分的 inverse-third kernel 为
\[
\frac{1+\lambda}{\lambda(1-\lambda)^3}.
\]
它减去 (SS8) 的核恰为 \(1/\lambda\)，在高谱半区可积；
低谱核一致有界，因此同行式 (51)、(52) 的可积内容等价。
Poisson loss quotient 的分母 \(2(1-\cos t)\) 也正确。

### 4.3 二阶系数和尾衰减

(SS8) 足以使两次微分后的 Fourier 级数一致收敛，故
\[
\mathsf F(t e_j)=\kappa P+t^2B_j+o(t^2),\qquad
B_j=-C_1^{(j)}-D_j.
\tag{SS9}
\]
lag-one 项没有消失，\(B_j\) 不必具有指定符号。
Hausdorff representation 还给 \(C_r^{(j)}\succeq C_n^{(j)}\) 对 \(2\le r\le n\)，从而
\[
n^3\|C_n^{(j)}\|
\le8\sum_{r=\lceil n/2\rceil}^{n}r^2\|C_r^{(j)}\|
\longrightarrow0.
\tag{SS10}
\]
这是零模式系数的实际衰减，仍不是三维点核声明。

交换其他两轴的 stabilizer 在 trace-free 平面上有两条一维特征线，
而 \(|Pe_j|^2=2/3\)。
因此
\(R_j=(3/2)(Pe_j)(Pe_j)^{\mathsf T}\)
是正确的正交投影；
共同的两个实系数 \(b_L,b_T\) 给
\(B_j=b_LR_j+b_T(P-R_j)\)。

### 4.4 局部 counterterm 和横向先取极限

\[
\mathsf J(k)=\kappa P+2\sum_jB_j(1-\cos k_j)
\]
的实空间 bilinear form 为
\[
\kappa\langle Ph,Pg\rangle+
\sum_{x,j}(\nabla_jh_x)^{\mathsf T}B_j(\nabla_jg_x).
\]
系数没有遗漏 \(2\) 或 \(1/2\)；kernel 只支持零位移及六个最近邻。
因此距离大于一的两系数支持之间，它精确消失。

固定 \(N\) 时，归一化横向方形系数的 squared Fourier transform 是 product Fejér kernel。
利用 §4.1 的一致纤维通过，只涉及有限多个 normal 系数，同行式 (59) 成立：
\[
J_N:=\lim_{L\to\infty}\|H_{N,L}\|_{\theta_j}^2
=\sum_{n,m}h(n/N)^{\mathsf T}C_{n+m}^{(j)}h(m/N)\ge0.
\]
positive support gap 给 \(n+m\ge2\delta N\)，固定和只有 \(O(N)\) 个 ordered pairs。
由 (SS8)，
\[
0\le J_N
\le C_hN\sum_{r\ge2\delta N}\|C_r^{(j)}\|
\le\frac{C_h}{N}\sum_{r\ge2\delta N}r^2\|C_r^{(j)}\|
=o(N^{-1}).
\tag{SS11}
\]
这是有限观测量先取 \(L\to\infty\) 的结果，并未定义 unsmeared infinite-plane 场。

## 5. 已证边界和下一步真正缺失的量

上述新轴向结论可以保留，但以下边界必须保持：

1. (SS8) 的有限 inverse-third moment 在切向动量趋零时尚无一致可积性。
   无权 density 的一致收敛不自动提供该矩的统一尾控制。
2. 减去 \(\mathsf J\) 后只证明全局 \(O(|k|^2)\) 和每条轴上的 \(o(t^2)\)；
   没有三维联合 \(o(|k|^2)\) 或完整二阶 Taylor 展开。
3. (SS11) 没有给随 \(N\) 一致的横向收敛率，不能把先取的 \(L\to\infty\) 换成 \(L\asymp N\)。
   固定紧三维 profile 的平方 OS 上界仍为 \(O(N)\)。
4. covariance 的正 contact 系数既不证明 Gaussian law，也不在缺少高矩统一可积性时识别任意弱极限的二阶矩；
   disjoint reflected support 恰好杀掉该 contact。

这些限制在新同步主稿和 review 中都已明确，属于开放量而非本次发现的未披露证明缺口。
本 unit 后续可把 HQ 作为已独立重建且与完整同行稿相符的实际输入，
并将 (SS8)–(SS11) 记录为已复核的轴向续接接口。
原来的 \(731a\) 来源记录及先前“当时未取得全文”的事实应保留为历史记录，
当前已经读到全文的状态由本稿单独补齐。

