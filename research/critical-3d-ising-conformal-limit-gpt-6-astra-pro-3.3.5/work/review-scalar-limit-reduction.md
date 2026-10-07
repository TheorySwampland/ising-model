# 固定幂全极限归约的独立复核

日期：2026-10-07，第八批。复核者：root。已完整阅读 [scalar-limit-reduction.md](scalar-limit-reduction.md) 及其调用关系，独立重算核心估计。结论：以同一个固定 \(c_0>0,\Delta\in(1/2,1)\) 的非零全实格距强 law 极限为唯一未证输入时，主稿所列全部标量 OS、矩收敛、分离解析、精确 Riesz 二点及一次规范化均通过。该输入本身没有被证明。

## 1. 全尺度量词与 (P)

强 \(\mathcal S'\) 求值连续，所以全 law 收敛给一个固定正 plateau 在实数上的 law 紧性。主稿没有直接在非度量空间里反向使用未说明的 Prokhorov 定理。

对该 probe 的非零方差 \(V_a\)，Wick 和 Paley–Zygmund 给
\[
\mathbb P(|\Phi_a(f_0)|\ge\sqrt{V_a/2})\ge1/12.
\]
若 \(V_a\) 沿某列发散，这与实数紧性矛盾。因此方差在全部小格距有界。

对每个大整数 \(R\) 取 \(a=1/R\)，取得块方差 \(R^{6-2\Delta}\) 上界。计数 \((R+1)^3\chi_R\le\Gamma_R^2\) 的方向正确；小盒内 \(|u|_1\le |z|_\infty\) 的 MMS 比较给 \(G(u)\ge G(z)\)，继而得到全距离 (P)。每个大 \(R\) 都被原输入允许，稀疏子列则没有这个权限。

单元比较中的物理距离上界给正确方向
\[
a^{-2\Delta}(1+|x-y|_\infty)^{-2\Delta}
\le C|u-v|^{-2\Delta}.
\]
它包括相同格点单元，因而控制所有近对角质量。局部可积条件 \(2\Delta<3\) 在题面范围成立。没有仅用字面自相关项消失来排除二点 atom。

## 2. 完整测试空间和跨阶正则性

以绝对值采样系数作正包络，可先用 Cauchy–Schwarz，再对 \(2n\) 个带重复标签的场作普通 Wick，得到
\[
\mathbb E\left|\prod_{i=1}^n\Phi_a(f_i)\right|
\le C^n\sqrt{(2n-1)!!}\prod_i p_4(f_i)
\le C_1^n\sqrt{n!}\prod_i p_4(f_i).
\]
末一步使用 \((2n-1)!!\le2^n n!\)。这里不要求 \(|f_i|\) 光滑。更高固定矩给每个乘积一致可积，故原 full law 的全固定阶矩确实沿全部格距收敛。

对三维 Hermite 算子 \(H=-\Delta+|x|^2+1\)，
\[
p_4(h_\nu)\le C\lambda_\nu^3
\]
可由普通二阶 Sobolev 嵌入应用到 \((1+|x|^2)^2h_\nu\)，再用升降算子的总阶六控制。它没有依赖多点阶数 \(n\)。

完整 Hermite 张量估计把每个系数加权到 \(\lambda^5\)，Cauchy–Schwarz 的余量是
\(\sum_\nu\lambda_\nu^{-4}<\infty\)；三维本征值重数为二次增长，所以确实收敛。其 \(n/2\) 次幂只增加 \(C^n\)。故
\[
|S_n(F)|\le D^n\sqrt{n!}\left\|\prod_iH_i^5F\right\|_2
\]
对预极限也有共同常数。有限张量稠密及这一共同界给完整 Schwartz 分布收敛。

每个 \(H_i^5\) 的展开阶数、次数和系数数量均固定。整体微分阶至多 \(10n\)，每块坐标次数至多十。主稿采用
\[
(1+|X|)^{-12n}\le\prod_i(1+|x_i|)^{-12}
\]
逐块吸收次数；余下每块 \((1+|x_i|)^{-2}\)，平方在三维可积。这保持 \(D_1^n\) 而非一个未受控的随 \(n\) 常数。因此
\[
|S_n(F)|\le D_2^n\sqrt{n!}|F|_{12n}
\le e^{D_2}(n!)^{3/2}|F|_{12n}
\]
的幂、阶数和跨阶量词全部正确。最后不等式来自指数级数的一项 \(D_2^n/n!\le e^{D_2}\)。

root 亲自读取 [Adamo–Moriwaki–Tanimoto v2 的 HTML §2.5](https://arxiv.org/html/2407.18222v2#S2.SS5)，其式 (23) 给固定 \(s,C_1,C_2\) 的 OS0′ 线性增长形式，Remark 2.17 区分它与另一 Laplace 型正则条件。主稿所读 PDF 的式号不同，已经如实分列。该二维文献只用于核对精确定义；三维估计由以上直接计算提供。未把其 VOA 结论移植到 Ising。

## 3. 全尺度相似群与严格正二点幅度

[旋转独审](review-rotation-transfer.md) 已确认 R2 在任何已有实际 law 子列上成立，且作用于完整 law。原 full law 因而 Euclidean 不变。

逐配置恒等式
\[
\Phi_{\lambda a}(f)=\lambda^{3-\Delta}\Phi_a(f(\lambda\,\cdot))
\]
两边都由同一个 full law 输入决定极限。Schwartz dilation 保持有界集，所以其强对偶连续。得到的全 \(\lambda>0\) law 尺度协变不是样本逐点恒等式，也没有用稀疏尺度轨道替代。

完整二点已经没有接触；旋转与尺度协变在连续代表上给
\[
k(u)=A|u|^{-2\Delta}.
\]
有限 \(A\ge0\) 来自固定离原点值。若 \(A=0\)，每个实 Hermite probe 都几乎处处为零。可数共同满概率事件和 Schwartz 稠密性强迫整条 tempered 分布为零，矛盾。因此 \(A>0\)。

一次选 \(c=c_0/\sqrt A\) 确实为全部格距的同一个有限正常数，未作逐尺度再规范。取 \(a=|z|^{-1}\) 并在单位球面用全 mesh 局部一致二点极限，进一步给
\[
c^2|z|^{2\Delta}G(z)\to1
\]
的所有方向一致远场渐近。这依赖 full law 输入，不是此前任意子列的结论。

## 4. 完整 RP 和聚类

任意仿射平面的 RP 由 Euclidean 等距共轭坐标平面取得。主稿定义的 \(\mathcal R_H\) 只包含一次复共轭、几何反射和逆序，没有再重复取共轭。

对一般 OS 测试序列，先在每个坐标的严格正侧紧支乘积盒上作 Fourier 张量逼近。有限纯张量对应真正的场多项式 RP；完整 Schwartz 矩连续性传递有限矩阵的全部项。尾截断与向内平移再包含边界平坦的通常正时间测试空间。这补足了仅声明多项式 RP 与完整 OS 测试形式之间的接口。

(P) 给正 Schwartz probe 的远隔协方差趋零。已有 [cluster-transfer.md](cluster-transfer.md) 以有限 FKG 的单自旋差控制，把它传到有界 Lipschitz 柱函数；共同亚 Gaussian 尾允许固定多项式幅度截断。平移不变性使截断误差与平移参数无关。

对任意完整 Schwartz \(F,G\)，有限 Hermite 张量和在对应随机多项式的 \(L^2\) 中收敛，因为 \(S_{2m},S_{2n}\) 连续。平移在这个 \(L^2\) 上酉，误差仍一致，故完整 tensor clustering 成立。主稿没有从此额外声称所有点核具有同一个点态聚类速率。

## 5. 原题没有被缩小

本条件链补齐的是题面列明的 regularity、Euclidean invariance、symmetry、reflection positivity 和 clustering，外加全矩、分离实解析与单位 Riesz 二点。高阶 Möbius 协变并未由相似群推出。

单位二点的 inversion 恒等式以及奇阶恒零，可以各自直接验证。一般 Möbius 分解如果经过中间无穷点，可先在中间均有限的稠密构型上使用，再以最终有限定义域的连续性延拓。这只处理二点和零的奇阶，没有处理高阶偶核。

三个未证输入仍针对同一个实际模型、同一个固定规范和同一个全极限：非零固定幂 full law 本身、严格四阶非 Gaussian 缺陷、全部合法高阶 Möbius 协变。三者共同成立才完成原题。完整应力张量的存在并非被偷偷加入其中任一已完成项，也未被这个归约构造出来。

