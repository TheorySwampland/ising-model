# Independent review of the actual metric-field response

日期：2026-10-09。复核者：/root/exchange_stress，非主稿作者。
全文读回并独立重建 [metric-field-response.md](metric-field-response.md)，MF1–MF25。
直接读回 [moment-transfer.md](moment-transfer.md) §3 的完整有限 current 配对证明，
以及 [diagonal-shear-variance.md](diagonal-shear-variance.md) 的双 coset/闭平面切片。
临界 \(G(y)\le C/(1+|y|)\) 的原始适用范围沿用第三批已保存的来源审计，
本次不声称重新打开外部文献。无新算术疑点，未重跑作者的有限枚举。

**结论：MF4–MF7、MF17、MF21–MF25 按主稿所列范围通过。**
原模型 raw innovation 的多项式响应删除仍保留实际场矩前提；
带任意有界 odd-record 乘子的特征泛函版本不需该前提。
非线性结论属于显式固定 odd marginal 的多自旋 action，不能直接用于 physical pair path。
没有需作者修改的数学问题。

## 1. 奇自旋多项式的跨团边与正确末端对数

六邻居上的 spin-odd 函数只含 degree \(1,3,5\) Walsh 单项式，且原零场自由态中均值为零。
对于充分分离的两个平移，每一项是两个各含奇数标签的自旋团的乘积。
实际 Ising 配对上界的每个 perfect matching 都必须至少有一条跨团边：
否则两个奇数团不可能各自在内部配对完。
这条边的二点函数由临界红外界控制为 \(C/(1+|x-y|)\)，
其余二点因子均在 \([0,1]\)。匹配数与局域单项式数有限，故逐项取绝对值给
\[
|\mu(g_xg_y)|\le C_g(1+|x-y|)^{-1}.
\]
有限个重叠距离用有界自旋控制，不依赖分离点推断接触。

配对不等式所需的非负偶矩及递归，已直接从 moment-transfer (M10)–(M13)
的有限 current 换色证明读回。它允许重复标签，不使用 one-bump 矩条件，
也没有从四维高斯化结论导入三维假设。

沿剩余一条 \(e_3\) 线，直径 \(R\) 的 Schur 和为 \(O(\log(2+R))\)，
所以 MF7 的对数是必需的已知预算；不能复用偶双线性源的可和 \(r^{-2}\) 核。
对一般固定局域 spin-odd 函数不切片时，三维相对位移和为 \(O(R^2)\)，
准确给 MF9。这里估计的是零均值函数的普通 covariance，不需另扣未知均值。

## 2. 两个对角反射、闭平面及 arbitrary arrays

取 \(v=e_1-e_2\)、\(w=e_1+e_2\)，
\(\Lambda=\mathbb Zv+\mathbb Zw+\mathbb Ze_3\)。
\(\mathbb Z^3=\Lambda\sqcup(e_1+\Lambda)\)，每个 coset 的表示
\(x=r+nv+mw+\ell e_3\) 唯一。
整数平面 \(v\cdot z=v\cdot r+n\) 把第 \(n\) 层 anchor 精确映到第零层，
保持 \((m,\ell)\)，且把该反射奇函数变号。
六邻居支持的最低投影为 \(v\cdot r+2n-1\)，
故所有 \(n\ge1\) 的端点都在相应闭正半空间，包含 \(n=1\) 的平面接触。

条件于有限反射平面的自旋，两侧最近邻子图独立并互为反射，
因此允许平面端点的完整 RP 给整个切向 covariance 矩阵 \(C_n\preceq0\)。
基反射和普通平移给 \(C_n=C_{-n}=C_n^T\)。
对方向 \(w\) 同理；其反射保持同一 coset 并保持另一方向坐标。
无需半整数对角 bond 平面，也没有要求所有 spin endpoints 自身属于 anchor coset。

有限向量序列的 Fejér 方差给
\(2\sum_{n\ge1}(-C_n)\preceq C_0\)。
有限矩阵迹控制尾和绝对收敛，普通 covariance 的 Fourier 乘子介于 \(0\) 与 \(2C_0\)。
矩阵 Parseval 因而允许每层不同的有限切向系数数组，常数无维数因子。
沿 \(v\) 切一次，再对每个剩余普通方差沿 \(w\) 切一次，常数为四；
两个 cosets 以普通 \(L^2\) 三角平方不等式合并，再付二。
没有相乘两个 OS 形式，也未在第一次限制后要求 source 对第二反射不变。

结合上一节的有限线 Schur 和，MF7 成立。
复系数由同一实 covariance 的 Hermitian 形式处理。
限制 anchors 在 even checkerboard 只是令其余系数为零，因此同样合法。
这是在完整原态 \(\mu\) 的平移函数族上使用估计，
**并未假设 odd marginal \(\nu\) 自身对 \(e_3\) 平移不变**。
当所选 even anchors 的局域函数只依赖 odd sites 时，最后的 \(L^2(\mu)\) 数值才等于 \(L^2(\nu)\)。

## 3. 真实 midpoint 误差和重叠源接触

每条 NN 边恰有一个 even 端点，所以 MF2 对所有无向边计数一次。
给定 odd record，任意有限 even 子集由原 DLR law 独立，均值为 \(m_x\)；
这给 \(M_a=E[B_a\mid O]\) 及 \(E[I_a\mid O]=0\)。

真实 midpoint 系数为 \(q_i(ax\pm ae_i/2)\)。先只作精确差分解，
主项 \((1-m_x^2)\sum_iq_i(ax)S_i\) 由逐点无迹条件变成
\(q_1g_{13}+q_2g_{23}\)，每个 \(g_{ij}\) 对其两个对角反射为奇。
剩余系数是 \(O(a)\)，作用于固定六邻居 spin-odd 函数；
可以展开在固定 Walsh 基中，而非随 \(x\) 更换用于平稳 covariance 的函数。

主项的平方系数和为 \(O(a^{-3})\)，MF7 付一个对数。
midpoint 余项的平方系数和是 \(O(a^2a^{-3})\)，MF9 另付 \(R^2=O(a^{-2})\)，
所以其方差仍仅为 \(O(a^{-3})\)。乘 \(b_a\) 后代价
\(|b_a|a^{-3/2}\) 被 \(\eta_a\) 覆盖。
这核对了 MF12 真实采样位置的预算；没有把 \(O(a)\) 逐点误差直接当成体积小量。

单点 Bernoulli 恒等式为
\[
E[(\sigma_x-m_x)F\mid\text{outside}]
=(1-m_x^2)\frac{F_+-F_-}{2},\qquad
\frac{F_+-F_-}{2}=\frac{\sigma_x}{2}[F(\sigma)-F(\sigma^x)].
\]
对完整场乘积展开，\(|J|=k\) 项的系数确为
\((-1)^{k+1}2^{k-1}b_a^k\sigma_x^{k+1}\)，与 MF13 一致。
这保留 \(\sigma_x^2=1\) 和任意探针重叠。
一阶项由 MF12 及剩余场乘积的真实 \(L^2\) 范数控制；
所有 \(k\ge2\) 项的局域因子有界，支持 \(O(a^{-3})\)，
在 \(|b_a|\le1\) 时合计 \(O(b_a^2a^{-3})\)。
MF4 的多项式结论因此准确保留有限集合的矩前提。

有界 \(O\)-可测乘子不随 even-site flip 改变。
展开 \(1-e^{-2ib_af(ax)\sigma_x}\)，一阶乘 \(\sigma_x/2\) 后为 \(ib_af(ax)\)，
二阶余项绝对值统一为 \(O(b_a^2f(ax)^2)\)。
MF14 的主乘子模长至多一，故 MF12 直接供给 MF5，不需要场矩。
一般有界 odd-record 乘子的合法性来自条件 kernel 恒等式，
不用对非柱函数假定一个额外的弱收敛。

## 4. 非线性固定-record action 和有限基的量词

给定 odd record，原 even spins 独立，故
\[
E[e^{sB_a}\mid O]
=\prod_{x\in E}\frac{\cosh(\beta H_x+sA_{a,x})}{\cosh(\beta H_x)}
=e^{U_{a,s}}.
\]
只有有限多个因子随 \(s\) 改变。这证明 MF15 的密度逐个 record 归一化，
odd marginal 精确仍为 \(\nu\)，并给文中的实际独立条件均值。
与之不同，physical pair law 的 odd marginal 是 \(e^{U_{a,s}}d\nu\) 再整体归一化。
主稿在后续所有 nonlinear 估计中保持这个区别。

对六邻居 Walsh 空间，先在每个轴的正负端点交换下取不变子空间。
每轴有三种基本类型 \(1,S_i,P_i\)。全局 spin-odd 要求出现奇数个 \(S_i\)：
恰一个 \(S_i\) 有 \(3\cdot2^2=12\) 个基函数，三个 \(S_i\) 再加一个，维数共十三。
取 \(S_3\) 平均后，恰一个 \(S_i\) 按其余两个轴中 \(P\) 的数目分三类，
三个 \(S_i\) 再一类，因此四维标量基恰为 MF18。

在这个有限维内，所有 \(I-\tau_{ij}\) 的像空间之和的正交补，
等于所有生成换位的共同不变空间；因此它正好张成九维非标量部分。
每个像向量对交换轴 \(i,j\) 为奇，且仍对轴内正负交换不变，
故对另一个对应对角反射也为奇。
选定一次固定基后，\(q_i(ax)\)、\(s\) 只改变有界的系数数组；
固定紧参数集上的一阶导数系数也一致有界。
这足以逐项使用 MF7，不把随空间变化的局域函数误当成同一个平稳函数。

真实 midpoint 与 symmetric-star 近似的均值差及其 \(s\) 导数差，
都在同一固定 odd Walsh 空间中有 \(O(a)\) 系数，使用 MF9。
导数误差一致界给 MF17 第二行；在 \(s=0\) 两端相同，积分得第一行的 \(|s|\)。
所有范数都在原 \(\nu\) 中，这是固定-record action 的实质前提。

## 5. 特征泛函、零因子安全与有限路径尺度

固定 \(a\) 时 Schwartz 求和绝对收敛，MF19 的无限条件乘积也绝对定义，
每个因子 \(z_x=\cos c_x+im_{a,s,x}\sin c_x\) 的模长至多一。
对单个条件自旋，减去其均值后的特征函数与一相差至多 \(C c_x^2\)，
故逐因子 telescope 给总噪声误差 \(C\sum_xc_x^2=O(b_a^2a^{-3})\)。
用 \(|e^{iu}-e^{iv}|\le|u-v|\) 与 MF17，便得到 MF21。
任意有界 record 乘子不改变此预算。

直接求导给
\[
\partial_sz_x-ic_x(\partial_sm_{a,s,x})z_x
=i(\partial_sm)[\sin c_x-c_x\cos c_x]
 +c_xm(\partial_sm)\sin c_x,
\]
绝对值为 \(O(|\partial_sm|c_x^2)\)。
将它乘其余因子再求和，不需要除以 \(z_x\)，所以某个条件特征因子为零也不出问题。
参数只改变有限个因子，求导/无穷乘积交换没有额外困难。
再用 MF17 控制 \(m'\) 到 \(\bar m'\) 的差，准确得到 MF22。
其中 \(C_{a,s}\) 保留为原条件特征乘子；主稿没有把它换成近似相位后再乘潜在很大的 scalar derivative。

在零参数处，\(S_3\) 平均把 \(\sum_iq_iS_{\pi(i)}\) 变为
\((\sum_iq_i)H/3=0\)，所以 MF23 精确成立。
局域二阶 Taylor 界给 \(\bar m'_s=O(|s|)\)，其标量有限基系数也如此。
没有反射奇性可再用 MF7，因此用 MF9 付 \(R^2\)，得
\[
\left\|b_a\sum_{x\in E}f(ax)\bar m'_{s,x}\right\|_2
\le C|b_a||s|a^{-5/2}.
\]
积分 MF22 后即是 MF25 的
\(|s|\epsilon_a+s^2|b_a|a^{-5/2}\)。
对题面纯幂，第二项是 \(s^2a^{1/2-\Delta}\)，
故只能在文中缩小参数条件下推出响应趋零；固定非零 \(s\) 保留 MF21 的 scalar predictor。
这一尺度范围与原稿完全一致。

## 6. 最终范围和接续意义

MF4 删除的是 \(I_a\) 对固定原场乘积的响应，实际 pair 响应留下 \(\operatorname{Cov}(M_a,F_a)\)。
MF5、MF21、MF22、MF25 的特征泛函结论不需 M，
但 nonlinear 部分依赖明确反项保持原 odd marginal；不能迁移到变化的 \(\nu_{a,s}\)。
13 维到 4 维的减少没有证明四个标量格点量匹配为同一个连续 spin operator。
普通 signed \(L^2\) 也没有给所有 composite moments、应力非零归一化或 SCT Ward。

这些限制均已就近保留。该稿确实新增了原模型 fixed-spin-field 的小响应估计与
实际固定-record nonlinear action 的可量化界，不是只重述条件创新分解。
独立审查闭合；不要求补跑有限核验或修改主稿结论。
