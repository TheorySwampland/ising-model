# 特殊共形通量的独立复核

日期：2026-10-09。复核者：本 unit 的 deformation 分支。被审主稿：[special-conformal-flux.md](special-conformal-flux.md)，完整读取第 1–8 节。没有修改该分支的主稿或重新运行已有有限检验；复核以独立计算主恒等式、反例和 Green 核的符号为主。结论：在所列连续插入前提下，主要命题通过。提出的两处范围补充已由作者写回并经读回确认。

## 1. 电荷与偶极的系数

在主稿的接触 convention 下，$\partial_i(G_{ij}v_j)=-\sum_a\delta_{x_a}(v_a\cdot\partial_a+\Delta\omega_a)S$，因为对称 $G$ 消去 $\partial_i v_j$ 的反对称部分，CK 方程把对称部分变为 $\omega_v\delta_{ij}$。故包围全部插入的外向电荷为 $C_v=-\mathcal D_vS$，负号正确。

球面上 $K_b(rn)=r^2[2(b\cdot n)n-b]$，而面元为 $r^2d\Omega$。直接相乘得到

$$
C_{K_b}=2r^4 b\cdot M-r^2b\cdot P.
$$

只有在平移电荷 $P=0$ 后，才能取 $C_{K_b}=2r^4b\cdot M$。主稿已按反馈在 distributional-annulus 段显式保留此假设，并写出 $P\ne0$ 时额外的 $b\cdot P\int\eta_Rr^2$。在此假设下，tracefree shell kernel 与体积面元相乘确实得到 $2\int\eta_Rr^4b\cdot M$，没有少一个 $r$ 或 $a^3$。

把法向应力当作球面标量以后，$M$ 是其 $l=1$ 投影。尺度电荷只读 $l=0$；这两个约束不同。连续分布版本通过光滑径向平均实现，不需要将一个任意分布硬限制到球面。

## 2. 外部阻碍与任意 cutoff

对主稿 $H^q$，独立收缩得

$$
n_iH^q_{ij}=r^{-4}[q_j-3n_j(q\cdot n)],\qquad
H^q_{nn}=-2r^{-4}(q\cdot n).
$$

因此 $M=-8\pi r^{-4}q/3$，$C_{K_b}=-16\pi b\cdot q/3$。平移电荷的两项分别为 $4\pi q$ 与 $-4\pi q$；旋转、尺度电荷的被积函数为奇函数。与 $\tfrac13\partial_i\partial_j(q\cdot\partial)r^{-1}$ 的表示直接相符，故源外散度和迹确实为零。

在 $n=e_3$ 的基中，$H^q$ 的对角元为 $(q_3,q_3,-2q_3)r^{-4}$，非对角元只有 $H_{13}=q_1r^{-4}$、$H_{23}=q_2r^{-4}$。于是

$$
|H^q|^2=r^{-8}(2|q|^2+4(q\cdot n)^2)\le6|q|^2r^{-8}.
$$

对在内球等于 SCT 加相似变换、外部紧支的 $w$，穿孔域分部积分的内边界法向带负号，故 $\int H^q:\mathcal C(w)=-C_w=+16\pi b\cdot q/3$。取 $q=b/|b|$ 即得主稿任意 cutoff 的下界 $16\pi|b|/(3\sqrt6)$，符号和常数均通过。这确实排除通过扩大或改变 cutoff 形状，使相应绝对值预算趋零的尝试；不排除实际 Ising 插入的有符号抵消。

对光滑 TT 例子，独立使用 $P_{ik}P_{il}=-\nabla^2P_{kl}$ 和 $P_{ii}=-2\nabla^2$ 核对 tracefree 性。将 $u$ 的首项取为 $r$，在正第三轴直接求导给 $r^{-3}\operatorname{diag}(3,-3,0)$，所以主稿的绝对尾界确实不满足，所有电荷却因全空间光滑守恒无迹而为零。这个反例只否定某个过强充分条件的必要性，未声称 Ising 实现。

## 3. 接触的联动不变量

当 $G\mapsto G+H$ 时，正确联动为 $E\mapsto E+\operatorname{div}H$、$Z\mapsto Z+\operatorname{tr}H$。对固定 $S,\Delta$，其 CK 配对变化

$$
-\langle H_{ij},\partial_i v_j\rangle+\langle H_{ii},\omega_v\rangle
$$

逐分布恒为零。这个证明覆盖任意有限阶局部接触；它没有允许独立重定迹而保持散度不变。主稿也正确把具有非局部尾部的 improvement 留在这一命题之外。

CK 向量场次数至多二、$\omega$ 次数至多一，所以分别只有散度接触的零至二阶和迹接触的零至一阶会进入十个全局电荷。特别地 $z_k\partial_k\delta$ 的 SCT 配对为 $-2b_kz_k$，而尺度测试看不到它。主稿的 finite-jet 审计正确，且没有把十个配对的消失误称为全部局部接触系数的消失。

## 4. Canonical-contact completion 的独立核对

重点检查了主稿最强的反例接口，即任意相似协变 $S$ 都可在线性插入层面补成 canonical divergence/trace contacts，同时仅有 $O(r^{-4})$ 尾。

令 $F_j=f_j-\partial_j\tau/3$。其首矩为

$$
B_{ij}=-\sum_a x_{a,i}\partial_{a,j}S-\frac{n\Delta}{3}\delta_{ij}S.
$$

第二项的负号来自 $\langle\partial_j\tau,z_i\rangle=-\delta_{ij}\langle\tau,1\rangle=+n\Delta\delta_{ij}S$。平移消零矩，旋转使 $B$ 对称，齐次性使 $\operatorname{tr}B=0$。取 $H^0=-B\rho$ 后，$\langle\partial_iH^0_{ij},z_k\rangle=+B_{kj}$，所以 $F'=F-\partial H^0$ 的首矩准确消去。

令 $N=-1/(4\pi r)$、$B_0=-r/(8\pi)$，则 $\nabla^2N=\delta$、$\nabla^2B_0=N$。因此

$$
\mathcal E_{jk}=\delta_{jk}N-\frac14\partial_j\partial_k B_0
=-\frac{7\delta_{jk}+n_jn_k}{32\pi r}
$$

是 $\nabla^2I+\nabla\operatorname{div}/3$ 的分布基本解。Fourier 符号也独立给出 $-|p|^{-2}(I-P_p/4)$，与主稿一致。由此 $G=H^0+L(\mathcal E*F')+\delta\tau/3$ 的散度和迹分别精确为 $f,\tau$。紧支源的零矩、首矩均消失后，卷积为 $O(r^{-3})$，其一阶导数为 $O(r^{-4})$；导数 delta 源不会破坏这次有限矩展开。

四点反例也直接通过：在质心为零时 $A=4\sum_a|x_a|^2$，其 SCT 变分为 $8b\cdot\sum_a x_a|x_a|^2$。故 $\mathcal D_{K_b}A^{-2\Delta}=-16\Delta A^{-2\Delta-1}b\cdot Q$。显示的有理 tuple 给 $A=35$、$Q=45e_1/8$，所以系数 $-90\Delta$ 正确。没有正性/OS hierarchy 的反例声明；它只证明局部线性插入条件与弱尾界不足。

## 5. 已补足的局部性与最终范围

第二项反馈针对格点接口：$Q^a$ 的中心落在 shell，不自动意味着其所依赖的全部自旋都与外插入支集分离。作者已补充 $Q^a(x)$ 的实际物理支持半径最终小于 shell 与自旋测试支集的距离，半径趋零是充分条件。无限程且未受限制的候选不进入该表述。

最终通过的结论仍是一个条件归约：已构造并正确校准的局部对称应力插入，加上平移和迹 Ward 前提以后，只需控制三个有符号法向偶极壳平均。该壳估计在实际临界 Ising 中未证。本文的 geometry 分支也没有以零耦合形变替代该估计；两稿在这一点上边界一致。

原稿引用的两篇 GR 论文未在本次复核中再次独立读取；这里没有依赖其未展示定理，只独立重建了实际使用的显式张量与 Green 核。主稿的来源归属及有限检验报告仍由原分支记录。
