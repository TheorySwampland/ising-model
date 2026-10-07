# 中心化能量与前向标量后裔的独立复核

日期：2026-10-07，第九批。复核对象是
[energy-descendant.md](energy-descendant.md) 的完整 ED1–ED52。
本次由 root 逐节重算，未以作者总结或数值吻合代替证明。

**结论：通过。** 能量全固定差分层、全谱表示、精确锚点展开和有限源实现不需额外标度假设。ED2、ED27、ED32–ED42 使用的唯一新增输入 HQ，已在本批
[symmetric-contact.md](symmetric-contact.md) 独立重建并经
[review-symmetric-contact.md](review-symmetric-contact.md) 全文复核。因此这些推论现在也是实际临界自由格点态的结论。保留主稿中 HQ 的显示位置，便于追踪证明依赖。

## 1. 局部方差与实际正转移

普通 Lebowitz 加实际三维红外界给
\[
|C_{\epsilon_i\epsilon_j}(x,y)|\le C(1+|x-y|)^{-2}.
\]
同一有限源盒直径为 \(O(R)\) 时，绝对值 Schur 行和是 \(O(R)\)，故
\[
\operatorname{Var}\epsilon(h)\le CR\|h\|_2^2.
\]
这里是有限盒算子界；它不蕴含全空间能量协方差的有界 \(\ell^2\) 范数。主稿后面的局部化恰好只需要这个正确版本。

对两个相距 \(R\) 的小盒，三个原生法向构成 unimodular 基，且每个方向有同阶正间隙。分别在每个法向自己的正转移空间中，
\[
\|T^{\ell}(I-T)^q\|\le C_qR^{-q},\qquad \ell\asymp R.
\]
两端源范数各为 \(O(R^{1/2}\|h\|_2)\)，所以带任意两端 profile 的纯方向差分核范数为
\[
CR^{1-q}\|h\|_2\|g\|_2.
\]
中心化后的源仍在同一个完整柱函数 OS 商中；固定范围端点与所有平移都先计入正侧支集。不同法向的转移未相乘，也未假定旋转群已作用在这些格点 Hilbert 空间上。

## 2. 有限秩截断与全部混合差分

主稿先用两侧紧支 cutoff 截断实际核，形成有限秩 \(K_R\)，再在普通 profile 的 \(\ell^2\) 空间中使用
\[
A_s=I+R^{2s}\sum_{\alpha=0}^2
       (\nabla_{v_\alpha}^*\nabla_{v_\alpha})^s.
\]
离散乘积公式逐项给
\[
\|A_sK_R\|+\|K_RA_s\|\le C_sR.
\]
每个 cutoff 差分付 \(R^{-1}\)，其余核差分由前一节的双 profile 估计控制，因此各阶次同为 \(R\)。有限秩保证这一步不需先定义一个全局有界能量协方差算子。

三线插值给
\[
\|A_s^{1/2}K_RA_s^{1/2}\|\le C_sR.
\]
在 unimodular torus 坐标中，阶数为 \(m\) 的任意固定差分字作用于 delta 的成本满足
\[
\|A_s^{-1/2}\mathscr D\delta_x\|_2^2
\le C_{s,\mathscr D}R^{-3-2m},
\quad 2s>3+2m.
\]
固定整数方向的乘子被 \(C|p|^m\) 控制，不要求该差分字只含选定的三个原生方向。两端分别选择这个成本，所得幂为
\[
R\,R^{-3/2-m}R^{-3/2-n}=R^{-2-m-n},
\]
准确给 ED1。有限差分实际采样点均位于 cutoff 等一区域，因而没有把截断核估计误用为原核远处的非局域恒等式。

## 3. 全谱存在及半阶源预算

在半径 \(R\) 的 dyadic 壳上，核的 \(\ell^1\) 大小为 \(O(R)\)，任意 \(q\) 阶差分后的大小为 \(O(R^{1-q})\)。分部求和得到每个壳的 Fourier 界
\[
C_qR(1+R\vartheta(p))^{-q},
\qquad
\vartheta(p)=\Big(\sum_i|e^{ip_i}-1|^2\Big)^{1/2}.
\]
当 \(q>3\) 时，其 torus \(L^1\) 范数为 \(O(R^{-2})\)。dyadic 求和绝对收敛于 \(L^1\)，而且恢复原协方差的全部 Fourier 系数。因此表示没有漏掉零频原子或其他奇异谱成分。

分开 \(R\vartheta\le1\) 与 \(R\vartheta>1\) 后求和，得到
\[
\|F_\epsilon(p)\|\le C\vartheta(p)^{-1}.
\]
给核乘上固定坐标单项式再重复求和，得到主稿全部离零频导数界。协方差对有限三分量 profile 的正性保证密度半正定；不是只检查它的对角元。

既有 [bulk-improvement.md](bulk-improvement.md) 命题 1.1 对全部有限最近邻系数给支撑一致的严格方差下界。与刚建立的全谱表示合用，得到
\[
c_\beta I\preceq F_\epsilon(p)
\preceq C\vartheta(p)^{-1}I\quad\text{a.e.}
\]
本次保留该有限能量输入的原归属。它没有依赖 HQ。

特别地，二阶源 \(h=\sum\nabla_i^*\nabla_j^*v_{ij}\) 满足
\[
\operatorname{Var}\epsilon(h)
\le C\int\vartheta^3\sum_{ij}|\widehat v_{ij}|^2
\le C\sum_{ij}D(v_{ij}).
\]
最后一步用了 torus 上 \(\vartheta\) 有界。它是后文反射预算的关键，不能以未经证明的能量全 \(\ell^2\) 界替代。

## 4. 锚点展开及离碰撞幂

令 \(K_i=(\epsilon_i+\tau_{-e_i}\epsilon_i)/2=E+Q_i\)，则准确有
\[
\epsilon_i=E+Q_i+\tfrac12D_i^-\epsilon_i.
\]
只代回一次，得到 ED28：
\[
\epsilon_i
=E+Q_i+\tfrac12D_i^-(E+Q_i)
 +\tfrac14(D_i^-)^2\epsilon_i.
\]
这是有限程、逐配置恒等式；没有除以在高频消失的平均乘子。

因此
\[
d_{ij}=q_{ij}+L_{ij}E+J_{ij}+R_{ij}
\]
的全部系数、符号和反向移位均正确。在 HQ 给出的全阶
\(Q\)-\(Q\) 的 \(r^{-5}\)、\(Q\)-\(\epsilon\) 的 \(r^{-7/2}\) 层上，逐项增加实际差分阶，得到：

- \(q\)-\(R\) 为 \(r^{-11/2}\)；
- \(R\)-\(R\) 使用能量四阶差分，为 \(r^{-6}\)；
- \(H\)-\(E\) 为 \(r^{-7/2}\)，其中 \(H=d-LE\)；
- \(LE\)-\(H\) 为 \(r^{-9/2}\)。

故
\[
C_{dd}=L_xL_yC_E+O(r^{-9/2}),
\qquad
C_{dB}=L_xC_E+O(r^{-7/2}).
\]
第二式还要把目标单键写为 \(E+Q+\frac12D^-\epsilon\)：其中 \(LE\)-\(D^-\epsilon\) 为 \(r^{-4}\)，确实可并入所列余项。对任意两端固定附加差分，所有余项再获得准确的总阶。

这些是受控分解与上界。它们没有证明 \(C_E\) 的导数非零，也没有宣称其达到某个幂律主阶。

## 5. 同一个接触系数确实保留

矩阵版局部改进为
\[
\mathcal H=M Q+R\epsilon,
\quad M=P+\tfrac12PDP,
\quad R=\tfrac14PD^2,
\quad D_{ii}=1-e^{-ip_i}.
\]
主稿 ED39 保留了两个交叉谱项，顺序与伴随正确。
\(Q\)-\(\epsilon\) 的 \(r^{-7/2}\) 点界使交叉谱有界。于是交叉项均为 \(O(\vartheta^2)\)；而
\[
RF_\epsilon R^*=O(\vartheta^3).
\]
最容易产生伪一阶接触误差的部分是
\[
M\kappa P M^*-\kappa P
=\tfrac\kappa2P(D+D^*)P
 +\tfrac\kappa4PDPD^*P.
\]
由于 \(D+D^*\) 的每个对角元准确等于 \(|1-e^{ip_i}|^2\)，这部分也是二阶。故
\[
F_{\mathcal H}(p)=\kappa P+O(\vartheta(p)^2).
\]
没有从边界指数 \(r^{-5}\) 直接推导一个可能带对数的二次频率余项；真正使用的是精确算子展开和交叉谱绝对可和性。

## 6. 反射、真实耦合与响应范围

\(\mathcal H\) 本身的反射变换不等于中心 \(Q\) 的简单分量置换。主稿正确地先作有限源伴随展开，再逐项用实际半空间范数：
\[
\mathcal H(h)=Q(M^*h)+\epsilon(R^*h).
\]
第一项用中心 HQ 反射预算，第二项用上述能量二阶源普通方差；OS Cauchy–Schwarz 和三角不等式给
\(\|\mathcal H(h)\|_\theta^2\le CD(h)\)。
全部展开端点先要求严格正侧，接触 delta 因支集分离消失。没有给非中心复合场添加未证明的反射协变。

对有限无迹 \(h\)，准确前向系数
\[
g_i=(h_i+\tau_i h_i)/2
\]
保持同一个随机变量 \(Q(h)=\epsilon(g)\)，从而保持全部有限倾斜与响应。它的迹是
\(\frac12\sum_i\nabla_i h_i\)，主稿 ED46 的标量泄漏系数正确。
三方向差分构造同时消去中心迹和这项前向迹；两方向共同 profile 则受无限方向平移不变性限制，有限或 \(\ell^2\) 下只能为零。

有限 Walsh 下界及既有支撑一致的有限能量下界，都证明非零有限 \(h\) 的普通自响应严格为正。这与分离 packet 响应是不同的量，主稿没有作替换。进一步加入精确 Hessian 消去条件时的不可兼容性，由
[source-compatibility.md](source-compatibility.md) 及其独审单独处理。

## 7. 最终采用范围

ED1–ED52 的依赖、常数幂、接触二阶余项及源转换均通过。随着本批 HQ 证明批准，前向 \(d\)-\(d\) 的 \(r^{-4}\)、\(d\)-单键的 \(r^{-3}\)，以及改进场的 \(r^{-5}\)／\(r^{-7/2}\) 和同一 \(\kappa\) 接触界成为实际格点结论。

宏观体源的正间隙反射范数平方，上界仍是前向 \(O(R^2)\)、中心／改进 \(O(R)\)。这是离原题有限应力、Ward 作用、严格分离幅度尚有距离的定量定位，不能用普通接触系数的正性填补。原题的固定纯幂全序列非零极限、严格非高斯性及完整共形协变均未由本稿解决。
