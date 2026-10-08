# Ising 3.3.10 第一批：精确局域 DLR 约化与特殊共形应力偶极

日期：2026-10-09（Asia/Shanghai；UTC 2026-10-08）。研究负责人：Lacia。初始读取版本：b8490728fd7e6368fde0f9ba0a750b19ee18b92c。完整题面与输入文件保持原文。

## 结论与本批贡献

**题面指定的三维临界 Ising 非高斯共形标度极限仍未解决。** 本批没有证明固定纯幂、全网格、全部 Schwartz 混合矩的联合收敛，没有构造满足全部要求的实际应力，也没有给出该确切模型的反例。

初始方向是实际格点形变如何产生完整共形 Ward 结构。并行研究及交叉复核得到三项可接续的结果：

| 层面 | 新闭合结果 | 对原题的作用 |
|---|---|---|
| 原始最近邻 Gibbs 代数与矩 | 七点星上全部六族为两个双自旋导数加四个 DLR 接触；一个正 bump 的归一化二阶界即可推出有限扇区的维数二消失 | 约束局域候选和算符匹配，减少独立假设；真实 virial 的局域表示仍需构造 |
| 实际有限几何与概率 | 有限 Möbius 的局部弦长可精确恢复尺度；两步最近邻恢复的误差使固定宏观区域内整个 Gibbs law 相差 O(a) 全变差 | 几何采样与辅助热扰动已经可控，剩下源重采样而非几何近似 |
| 连续插入 Ward 结构 | 在准确接触前提下，SCT 只剩法向应力第一球谐的三分量电荷；给出反例与任意 cutoff 下界 | 用必要的有符号应力偶极估计替换过强的全部绝对尾估计，并明确它仍须由实际格点证明 |

主稿、完整证明与审查见 [README](../README.md)。下面说明结论为何成立、没有跨过哪些前提，以及下一步应投入何处。

## 1. 七点星的精确导数与接触分解

详见 [virial-transfer](../work/virial-transfer.md)；[root 复核](../work/review-virial-transfer.md) 与 [第二次复核](../work/review-virial-transfer-deformation.md) 均已完成。

### 1.1 有限温度下的完整分类

在七点星 $\{0,\pm e_1,\pm e_2,\pm e_3\}$ 上令

$$
d_i=\sigma_{e_i}-\sigma_{-e_i},\quad
s_i=\sigma_{e_i}+\sigma_{-e_i},\quad
p_i=\sigma_{e_i}\sigma_{-e_i}.
$$

对互异的 $i,j,k$，所有全局自旋反演为偶、按立方极向量变换的局域函数，恰由下列六个 multiplet 张成：

$$
\begin{aligned}
A_{0,i}&=\sigma_0d_i,&
A_{1,i}&=\sigma_0d_i(p_j+p_k),\\
A_{2,i}&=\sigma_0d_ip_jp_k,&
A_{3,i}&=\sigma_0d_is_js_k,\\
B_{0,i}&=d_i(s_j+s_k),&
B_{1,i}&=d_i(s_jp_k+s_kp_j).
\end{aligned}
\tag{1.1}
$$

这不是只选取低阶候选：同轴反射的奇子空间由 $d_i$ 唯一张成，横向反射偶代数为 $\{1,p,s\}$，再用横向交换和全局自旋偶性得到全部六族。独立群字符计算也给极向量重数 6。

其中 $A_0,B_0$ 都是显式双自旋平移差。其余四维在普通的平移差商中独立，所以已有“某个四自旋向量不是总格点导数”的代数结论仍成立。

新的输入是原模型在每个完整星形中心的精确条件律：

$$
m_0=\mathbb E[\sigma_0\mid\sigma_{\ne0}]
=\tanh\!\left(\beta\sum_{\nu=1}^3s_\nu\right).
$$

记 $t=\tanh(2\beta)>0$，并令 $P_0$ 表示单点条件投影。投影 $A_\ell$ 落在 $B_0,B_1$ 中；第一列为

$$
P_0A_0=\alpha B_0+\gamma B_1,\qquad
\alpha=\frac{t(2+t^2)}{4(1+t^2)},\quad
\gamma=-\frac{t^3}{4(1+t^2)}\ne0.
\tag{1.2}
$$

只涉及 $\tanh(2\beta),\tanh(4\beta)$ 的原因是 $d_i\ne0$ 强迫同轴局部磁场为零。四个残量

$$
E_\ell=A_\ell-P_0A_\ell
=(\sigma_0-m_0)g_\ell(\sigma_{\ne0})
$$

有精确条件平均为零。解完整投影矩阵给出例如

$$
\begin{aligned}
A_1&=-\frac2{t^2}A_0+\frac1tB_0+E_1+\frac2{t^2}E_0,\\
A_3&=-\frac4{t^2}A_0+\frac2tB_0+E_3+\frac4{t^2}E_0.
\end{aligned}
\tag{1.3}
$$

因此整个六维空间是两个双自旋导数与四个 DLR 残量的直和。此处 $\beta$ 可以取实际 $\beta_c$；恒等式不需要知道其数值，不依赖临界极限。

**接触核是线性空间，不能当成点态代数的理想。** 只有外因子不依赖中心自旋时，$\langle E_\ell F\rangle=0$ 才精确成立。若允许任意局部乘法，$\sigma_0-m_0$ 在有限温度下可逆，会把常数 1 也消去。主稿对重叠外插入保留了全部奇数重接触。

### 1.2 对文献探针的实际后果

Meneses 等采用的硬自旋中心差分探针为

$$
\mathcal O_i^{\rm lat}
=\sigma_0d_i\sum_\nu d_\nu^2=8A_{0,i}-2A_{1,i}.
$$

由 (1.3) 精确得到

$$
\mathcal O_i^{\rm lat}
=\left(8+\frac4{t^2}\right)A_{0,i}
-\frac2tB_{0,i}-2E_{1,i}-\frac4{t^2}E_{0,i}.
\tag{1.4}
$$

对沿 $i$ 方向周期平均的一点评，$\overline A_0=0$，且

$$
\overline B_{0,i}
=\sum_{j\ne i}(1-\tau_{-e_j})\overline L_{ij},\qquad
L_{ij}(x)=\sigma_{x+e_i}\sigma_{x+e_j}
-\sigma_x\sigma_{x+e_i+e_j}.
$$

只要测量中心有完整的六邻居条件律，即使横向边界不均匀，仍有

$$
\boxed{
\left\langle\overline{\mathcal O_i^{\rm lat}}\right\rangle
=-\frac2{\tanh(2\beta)}
\sum_{j\ne i}(1-\tau_{-e_j})\langle\overline L_{ij}\rangle .
}
\tag{1.5}
$$

这是一条真正的有限格点 Gibbs 恒等式，无需临界指数、matching 或标度极限。原论文的实际测量中心具备所需六邻居；两名分支独立检查了相关原文和边界布局。单方向积分保留横向导数，因此非零的一点评和 (1.5) 并不矛盾。

在一个已受控、尊重平移差及 DLR 接触的局域算符匹配中，(1.4) 强制该探针在“连续导数加接触”商中的类为零。故“不是逐配置总导数”不能单独证明其对独立 non-descendant virial 类有非零 overlap。该判断**没有**建立所需 matching，也没有无条件推翻论文的数值谱结论，更没有排除全部 virial 扇区。论文已经讨论连续 EOM 冗余；本批的新内容是精确硬自旋 DLR 约束。原文版本与读取范围见 [source record](../input/virial-source.md)。

### 1.3 已推进到可量化的混合插入定理

令 $G(z)=\langle\sigma_0\sigma_z\rangle_{\beta_c}^{\mathrm f}$、
$\mathcal B(R)=\sum_{|z|\le R}G(z)^2$，并用
$\Psi_a(f)=b_a\sum_x\sigma_xf(ax)$。在固定自旋矩界下，任一上述七点星中的一致有界系数族满足

$$
\left|\left\langle
a\sum_xh_i(ax)V_i^a(x)\prod_r\Psi_a(f_r)
\right\rangle\right|
\le C\left[
\sqrt{a\mathcal B(C/a)}+\frac{|b_a|}{a^2}
\right].
\tag{1.6}
$$

证明分两部分。对导数先分部求和多得一个 $a$，对双自旋原像使用四点 Lebowitz 上界，得到方差 $Ca\mathcal B(C/a)$。对接触逐项写 $\Psi_a(f_r)=F_{r,x}+\sigma_x b_af_r(ax)$；只有奇数重中心项存活，单重总量为 $a\cdot a^{-3}b_a$，高重项更小。这个论证容许外涂抹支持重叠。

所以最初得到的通用充分输入为

$$
\mathcal B(R)=o(R),\qquad b_a=o(a^2),
\tag{1.7}
$$

以及上述矩界。题面纯幂的接触项是 $O(a^{1-\Delta_\sigma})$。若另有严格幂界 $G(z)\le C(1+|z|)^{-q}$，导数混合插入部分的速率为：

| 二点指数 | 导数部分速率 |
|---|---|
| $1<q<3/2$ | $O(a^{q-1})$ |
| $q=3/2$ | $O(\sqrt{a\log(1/a)})$ |
| $q>3/2$ | $O(\sqrt a)$ |

普通红外上界的 $q=1$ 单独只给有界，不给消失。接续审查找到了更强的闭合连接：这些 bubble 与全部固定矩输入可以由**同一个正 bump 的归一化二阶界**推出，无需分别假设。

具体地，若一个固定非负 $f_0$ 在某小立方体上严格为正，且在任意给定网格集合 $\mathcal A$ 上有

$$
\sup_{a\in\mathcal A}\langle\Psi_a(f_0)^2\rangle<\infty,
\tag{1.8}
$$

则正配对计数和固定半径比较给
$\chi(C/a):=\sum_{|z|\le C/a}G(z)\le Ca^3/|b_a|^2$。红外内外分割给
$\mathcal B(R)\le C[H+\chi(R)/H]\le C\sqrt{\chi(R)}$。另一方面，以精确格点平移的 $f_0$ 覆盖宏观小盒，再用 Ising 高阶配对不等式，可控制全部固定 Schwartz 绝对矩。后者附有完整有限图的电流路径重染证明，没有借用四维 triviality。

因此有强化的有限星形定理：

$$
\boxed{
\left|\left\langle a\sum_xh_i(ax)V_i^a(x)
\prod_r\Psi_a(f_r)\right\rangle\right|
\le C\left[
\frac{a^{5/4}}{\sqrt{|b_a|}}+\frac{|b_a|}{a^2}
\right]\longrightarrow0
}
\tag{1.9}
$$

只需 (1.8) 与窗口 $a^{5/2}\ll|b_a|\ll a^2$。题面的固定纯幂恰在 $1/2<\Delta_\sigma<1$ 时落入此窗口，任意稀疏子序列上的速率为
$O(a^{(2\Delta_\sigma-1)/4}+a^{1-\Delta_\sigma})$，没有对中间网格作额外假定。

若 (1.8) 对全部充分小网格成立，则 MMS 单调性把 $\chi(R)\le CR^{3-2\Delta_\sigma}$ 进一步变成
$G(z)\le C(1+|z|)^{-2\Delta_\sigma}$，可以使用上表的更强速率 $q=2\Delta_\sigma$。该严格点态界在这里是条件性推论，不是独立输入。证明见 [bubble bridge](../work/bubble-from-spin-normalization.md)、[Schwartz moment transfer](../work/moment-transfer.md) 和 [独立接口审查](../msg/bubble-interface-audit.md)。

**本批未证明 (1.8) 在所需纯幂下成立，未证明真实 virial 余项具有该七点支持与有界系数。** 新定理减少了有限扇区排除的前提，没有制造全模型的正异常维数定理。

### 1.4 Ward 得分不能套用维数二结论

对一般归一化 $a^{3-\delta}\sum hV$，接触预算为 $Ca^{-\delta}|b_a|$，导数方差为 $Ca^{5-2\delta}\mathcal B(C/a)$。维数二的 $a\sum$ 与维数四的 $a^{-1}\sum$ 差了 $a^2$。

旧平移得分 $P_j=(\sigma-m)d_j/[2(1-m^2)]$ 确实属于本批的纯接触空间，但其维数四插入要产生平移源接触，通常应保留有限非零作用。仍需证明它与实际应力散度、源反项的正确抵消。不能把维数二的 $o(1)$ 除以 $a^2$ 后当成新的 $o(1)$。完整独算在 [ward-normalization-audit](../msg/ward-normalization-audit.md)。

## 2. 有限 SCT 的真实格点校准

详见 [geometric-deformation](../work/geometric-deformation.md) 与 [独立复核](../work/review-geometric-deformation.md)。

对于

$$
g_t(x)=\frac{x-t|x|^2b}{1-2t\,b\cdot x+t^2|b|^2|x|^2},
\qquad
\Omega_t(x)=\frac1{1-2t\,b\cdot x+t^2|b|^2|x|^2},
$$

精确弦长关系为

$$
|g_t(x)-g_t(y)|=|x-y|\sqrt{\Omega_t(x)\Omega_t(y)}.
\tag{2.1}
$$

一阶最近邻边长应变恰为中点 $2b\cdot x$。若耦合真的只依赖原始边长，Gibbs action 的一阶变化就是带该权的能量插入，不能从响应中删掉。只移动坐标而保持耦合则不改变带标号图的 law，却改变自旋源；这也不是已经证明共形对称。

### 2.1 四阶局部恢复与全变差比较

写 $u=\log\Omega$，$P_a$ 为六邻居平均，$s_a$ 为 incident log-length 的平均。由 (2.1) 精确有

$$
s_a=\frac{I+P_a}{2}u.
$$

简单尺度校准会留下二阶热项。用两步局部恢复

$$
\widehat u_a=\frac{3I-P_a}{2}s_a
=u-\frac14(P_a-I)^2u
\tag{2.2}
$$

后，固定无极点紧集内每点及每边误差为 $O(a^4)$。校准耦合
$K_e=k(\log(|g(x)-g(y)|/a)-(\widehat u_a(x)+\widehat u_a(y))/2)$，其中 $k(0)=\beta_c$ 且 $k$ 在 0 附近局部 Lipschitz，故 $K_e-\beta_c=O(a^4)$。

若只在固定宏观区域的 $O(a^{-3})$ 条边上修改，$\epsilon_a=\sum_e|K_e-\beta_c|=O(a)$。对整个微观配置、先有限体积后无限体积，

$$
e^{-2\epsilon_a}\le
\frac{d\mu_a^{(2)}}{d\mu_c}
\le e^{2\epsilon_a},
\qquad
\|\mu_a^{(2)}-\mu_c\|_{\rm TV}=O(a).
\tag{2.3}
$$

这项真实概率比较不使用任何临界指数或能量衰减。三点弦长比例还可精确读取 $\Omega(x)$，让辅助耦合完全等于 $\beta_c$；“三点尺”是坐标量尺，没有增加 Ising 相互作用边。

有限 SCT 的前三阶耦合响应在改进校准中精确消失；第四阶通常非零。简单校准的二阶误差来自局部尺度采样，三维平坦拉回的 $2\Delta u+|\nabla u|^2=0$ 表明它不是实际曲率项。

### 2.2 为什么这一步没有完成共形 Ward

使用真实 Weyl 尺度或精确三点尺时，移动网格的源等于原 law 下的 $\Phi_a(U_gf)$，
$U_gf=\Omega_g^{3-\Delta_\sigma}f\circ g$；两步局部恢复时，源之差有确定性 $O(a^{4-\Delta_\sigma})$ 界。所需的下一步是

$$
\left\langle\prod_r\Phi_a(U_gf_r)\right\rangle
-\left\langle\prod_r\Phi_a(f_r)\right\rangle\longrightarrow0.
\tag{2.4}
$$

这里先取紧支光滑测试函数，其支集避开 $g(\infty)$，使全部拉回支集及两步采样点处在同一个固定无极点邻域，并按主稿约定延零。改变 Gibbs law 后的混合矩比较还需要相应统一绝对矩界。

零或小耦合响应不能证明源的重采样比较。固定有限盒上的同密度格点置换若一致逼近一个光滑映射，Riemann 和强迫它保体积；一般 SCT 的 $\Omega^3$ 不恒等于 1，故这种简单置换路线受阻。无限格只对向前映射局部一致控制并不足以推出相同结论，主稿保留了固定有界盒及流留域条件，避免从无穷远填孔的漏洞。

有限极点及 $g(\infty)$、测试函数延零、采样邻域和 compact cutoff 的流时间范围均已在独立审查后写明。几何近似已闭合；(2.4) 仍是实际源输运或不均匀网格粗粒化问题。

## 3. 特殊共形只剩一个三分量应力偶极

详见 [special-conformal-flux](../work/special-conformal-flux.md) 与 [独立复核](../work/review-special-conformal-flux.md)。

设已经得到对称的应力插入 $G_{ij}(z;X)$，并具有固定 convention 的 canonical contacts：

$$
\partial_iG_{ij}=-\sum_a\delta_{x_a}\partial_{x_a,j}S_n,\qquad
G_{ii}=-\Delta_\sigma\sum_a\delta_{x_a}S_n.
\tag{3.1}
$$

这是条件，尚未由原 Ising 构造。对 CK 场 $v$，外向电荷为
$C_v=-\mathcal D_vS_n$。若 $S_n$ 平移不变，平移电荷为零，在包围所有插点的球上，$K_b=2(b\cdot z)z-|z|^2b$ 给

$$
\boxed{
\mathcal D_{K_b}S_n
=-2r^4b\cdot
\int_{S^2}n\,G_{nn}(rn;X)\,d\Omega .
}
\tag{3.2}
$$

向量 $r^4\int nG_{nn}$ 与包围半径无关。尺度 Ward 只读标量零次球谐，SCT 读取第一次球谐，两者确实不同。用光滑径向壳平均可使 (3.2) 对分布应力成立，而无需把一般分布限制到球面。

因此，已有的绝对尾充分条件可以缩到三个**有符号**壳投影。它在连续 Ward 前提下是正确的剩余义务，但本批尚未得到其原模型上界。

### 3.1 为何弱聚类或巧妙 cutoff 不能代替它

显式张量

$$
H^q_{ij}(z)=r^{-4}\left[
q_in_j+q_jn_i+(\delta_{ij}-5n_in_j)(q\cdot n)
\right]
\tag{3.3}
$$

在源外对称、守恒、无迹，全部相似群电荷为零，但

$$
C_{K_b}[H^q]=-\frac{16\pi}{3}b\cdot q.
$$

它是已有 Bowen–York $Q$ 张量的归一化变体，原始来源已核对；本批新使用的是其对当前 SCT 缺口的精确见证。它以 $r^{-4}$ 衰减，故定性 $o(r^{-3})$ 也不能强迫 SCT 电荷消失。

进一步，对原点邻域等于 $K_b$ 加任意相似生成元、外部紧支的任何平滑拼接 $w$，令 $\mathcal C(w)$ 为对称无迹梯度，则

$$
\int r^{-4}|\mathcal C(w)|\,dz
\ge\frac{16\pi}{3\sqrt6}|b|.
\tag{3.4}
$$

故改变 cutoff 形状、非径向拼接或减去刚体运动，不能仅靠几何把这个临界模式的绝对值预算降到零。主稿也给出全空间光滑 TT 张量：所有电荷均零，却不满足旧的绝对尾条件，证明新投影目标严格更弱。

### 3.2 正确接触仍然不够

若 (3.1) 含余项 $E,Z$，真正进入 CK Ward 的是
$A_v=\langle E,v\rangle+\langle Z,\omega_v\rangle$。给应力加紧支对称接触反项会同时改变散度和迹，并保持 $A_v$ 不变。不能只把迹接触调零而不核对散度。Möbius 测试只读取 divergence 到二阶、trace 到一阶的 jets，主稿给出完整联动计算。

更强的线性插入反例说明：任意光滑相似协变的 $S_n$ 都可以借显式向量 Green 核、零矩及首矩扣除，补成满足全部 (3.1)、并有 $O(r^{-4})$ 尾的 $G$。选择一个非共形四点函数即可得到准确 contacts 加相似协变却仍有 SCT 电荷的例子。该构造没有 OS-positive 随机场实现，也不满足原题的全部要求；它只否定“这些局部线性条件已经足够”的推理。

## 4. 证据、独立审查与失败记录

三个主稿均附完整推导。源目录固定了实际读取的内部 commit/blob、原始论文版本和采用范围，见 [batch01-source](../input/batch01-source.json)。没有把其他 unit 的标题、摘要或未贯通的长证明链当成已经建立的原模型定理。

后续的单二阶矩加强也已完成独立接口审查。MMS、原模型点态 IR 和经典 Ising 高阶配对界的原始研究来源均逐式核对；其中高阶配对界在本 unit 另给任意有限图的自足证明。所有网格量词及从方差到标准差的幂次均由不同分支独算，root 再检查并合入主稿。

有限核验全部使用标准库和精确整数/有理运算：

- 七点星：128 配置、48 群元素、110592 条等变检查、4608 条条件投影检查、2304 条接触检查；全六基普通平移商秩为 4。
- 几何：28 个弦长、8 个群复合、24 个三点尺度尺、24 条边的四阶级数、160 次低阶多项式差分；八自旋自由盒的 256 配置配分级数。
- 应力：显式 TT 张量的迹、散度和十个电荷，第一球谐，光滑 TT 反例的首项，以及非共形四点样本。

这些检查没有进行临界 Monte Carlo；有理温度和八自旋测试都不是 $\beta_c$ 的数值代用品。星形的解析分类和投影先由一分支发现，再由 root 独立实现及另一分支独立推导；混合插入的 bubble 预算是 root 与原作者共同推导，未冒称独立发现。几何与应力作者交换了完整推导进行审查，实际修正了极点域、流留域、平移零电荷和应力真实支持间隙的表述。

本批保留的失败及路线限制包括：

1. 非总格点导数不能自动视作物理 non-descendant；须同时处理条件接触。
2. 七点星的维数二插入界不能迁移到维数四 Ward 残差。
3. 普通红外端点不足以支付 bubble 小量。
4. 零辅助耦合响应不能替代移动自旋源的 Ward 抵消。
5. 同密度有限盒置换不能实现一般 SCT 重采样。
6. 正确局部 contacts、相似群和弱应力尾仍不足；任意 cutoff 都可能保留 SCT 临界模式。

## 5. 后续投入与完整题面缺口

当前最值得继续的是把已缩小的义务接回原模型，具体条件及极限顺序在 [open-estimate](../work/open-estimate.md)。

有限星形路线现在只剩一个明确的归一化预算 (1.8)，以及实际 trace/virial 余项的表示、支持和混合系数界；不应再把 bubble 和全部固定矩单列为独立估计。依当前证据，局域代数的进一步扩展应由真实余项所需的支持驱动。应力路线必须从正确归一化的

$$
a^{-1}\sum_{x,j}\xi_j(ax)
\left[P_j(x)+\sum_i(Q_{ij}^a(x)-Q_{ij}^a(x-e_i))\right]
$$

入手，证明与源接触的抵消，并在此基础上控制三分量的 SCT 壳投影。固定 $a,R$ 的自由无限体积极限、固定 $R$ 的 $a\downarrow0$、必要时的 $R\to\infty$ 不能互换为一句形式极限。

在完整目标层面，固定纯幂和全网格收敛、所有 Schwartz 混合矩的收敛、非高斯性、OS 条件、分离点正则性、实际守恒应力与有限 Möbius 作用域仍需作为联合证明逐一接通。本批把三处机制问题推进成精确命题，并以单个二阶预算收紧条件依赖；尚未取得一个无条件、足以闭合原题的新临界估计。
