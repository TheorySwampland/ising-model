# 各向异性耦合的有限格点响应

日期：2026-10-07。独立子任务：`anisotropic_response`。本稿未读取其他 research unit。

## 结论边界

本稿证明有限图 Gibbs 响应恒等式、立方对称表示的限制，以及一个**以临界面为正则 $C^2$ 曲面为前提**的二阶曲率命题。它们适用于应力张量构造的前置审计，尚未构造固定三维最近邻临界 Ising 模型的重整化应力张量，更未证明题面的非高斯全标度极限、OS 条件或 Möbius 协变性。

最有用的三个结论是：

1. 相同的一阶各向异性插入不决定二阶度量响应；耦合图的二阶导数产生独立的、可含能量算符的接触项。
2. 若真实三耦合临界面在各向同性点是正则 $C^2$ 曲面，其无迹切向的二阶法向加速度只能是 $c_{\rm crit}\lVert h\rVert^2(1,1,1)$。这个系数不是立方对称性或局部单调性能确定的。
3. 任何立方群等变的、仅以三个轴向最近邻耦合表示局部度量的 $C^1$ 图，其一阶导数都消去非对角剪切 $T_{2g}$。仅从三轴键能量出发，得到的是 $A_{1g}\oplus E_g$，不是完整的五分量无迹应力候选。

下文所有带证明的命题都是独立推导；文末的外部文献仅提供方法背景，不充当前述命题或三维临界极限的证明。

## 1. 有限 Gibbs 响应

设 $G=(V,E)$ 是有限非空简单图，自旋 $\sigma\in\{-1,1\}^{V}$，$B_e(\sigma)=\sigma_x\sigma_y$，$e=\{x,y\}$。采用正指数约定

$$
S(\theta,\sigma)=\sum_{e\in E}K_e(\theta)B_e(\sigma),\qquad
Z(\theta)=\sum_\sigma e^{S(\theta,\sigma)},\qquad
\langle F\rangle_\theta=Z(\theta)^{-1}\sum_\sigma F(\theta,\sigma)e^{S(\theta,\sigma)}.
$$

这里 $K_e$ 已包含逆温度；本稿的 $S$ 是 Boltzmann 指数，若改用 $e^{-S_{\rm action}}$，须整体转换响应符号。有限配置空间保证下面的求导不涉及交换无穷极限。

记

$$
\kappa(F,G)=\langle FG\rangle-\langle F\rangle\langle G\rangle,
$$

以及

$$
\begin{aligned}
\kappa(F,G,H)={}&\langle FGH\rangle-\langle FG\rangle\langle H\rangle
-\langle FH\rangle\langle G\rangle-\langle GH\rangle\langle F\rangle\\
&+2\langle F\rangle\langle G\rangle\langle H\rangle.
\end{aligned}
$$

### 命题 1：含可动观测量的二阶公式

若 $S,F$ 关于参数是 $C^2$，则在任一参数点

$$
\partial_i\langle F\rangle=\langle F_i\rangle+\kappa(F,S_i),
\tag{1.1}
$$

$$
\begin{aligned}
\partial_i\partial_j\langle F\rangle={}&\langle F_{ij}\rangle
+\kappa(F_i,S_j)+\kappa(F_j,S_i)\\
&+\kappa(F,S_{ij})+\kappa(F,S_i,S_j).
\end{aligned}
\tag{1.2}
$$

相应地，$W=\log Z$ 满足

$$
\partial_iW=\langle S_i\rangle,\qquad
\partial_i\partial_jW=\kappa(S_i,S_j)+\langle S_{ij}\rangle.
\tag{1.3}
$$

**证明。** 对定义中的有限和用商法则立即得到 (1.1)。再直接求导协方差并整理各个乘积项，得到

$$
\partial_j\kappa(F,G)
=\kappa(F_j,G)+\kappa(F,G_j)+\kappa(F,G,S_j).
$$

把此式用于 (1.1)，即得 (1.2)；对 $W$ 的一阶公式再用 (1.1) 得到 (1.3)。证毕。

固定自旋标签的观测量有 $F_i=F_{ij}=0$，但随几何源移动插入点、改变平滑测试函数或改变归一化时，这些项一般不能删除。公式本身不声称任何平移 Ward 恒等式：它只描述耦合参数的变化。

### 接触项的有限格点含义

令源 $h$ 是格点或键中点上的对称矩阵场，并令耦合图在每条键的取样点 $x_e$ 处是局部的：

$$
K_e[h]=k_e(h(x_e)).
$$

在零源定义

$$
A_h=\sum_eDk_e(0)[h(x_e)]B_e,\qquad
C_{h,k}=\sum_eD^2k_e(0)[h(x_e),k(x_e)]B_e.
$$

对源无关的 $F$，(1.2) 化为

$$
D_hD_k\langle F\rangle
=\kappa(F,A_h,A_k)+\kappa(F,C_{h,k}).
\tag{1.4}
$$

后一项是**两个源在同一取样点相遇**的显式响应接触项。若 $h,k$ 在所有键取样点上支集不相交，它逐项为零。若耦合图仅为有限范围局部，则应相应扩大这个邻近对角带。连续极限中的对角分布及其导数需要另行控制。

即使 $K$ 关于独立键源是线性的，连通项自身也有格点碰撞贡献。例如

$$
\frac{\partial^2\log Z}{\partial K_e^2}
=\operatorname{Var}(B_e)=1-\langle B_e\rangle^2.
$$

因此不能把所有接触问题都等同于 $C_{h,k}$。这里识别的是耦合图自身额外产生的一类接触项。

### 命题 2：同一切向的二阶响应不唯一

设两条 $C^2$ 耦合路径在 $t=0$ 有相同的 $K_e$ 和 $K'_e=u_e$，二阶导数分别为 $v_e$ 和 $\widetilde v_e$。则对任一源无关的 $F$

$$
\left.\frac{d^2}{dt^2}\langle F\rangle\right|_{K(t)}-
\left.\frac{d^2}{dt^2}\langle F\rangle\right|_{\widetilde K(t)}
=\kappa\!\left(F,\sum_e(v_e-\widetilde v_e)B_e\right).
\tag{1.5}
$$

特别地，取 $v_e-\widetilde v_e=c$、$\mathcal E=\sum_eB_e$ 和 $F=\mathcal E$，差为 $c\operatorname{Var}(\mathcal E)$。有限实耦合下所有配置都有正概率，而非空简单图上的 $\mathcal E$ 非常数，故 $c\ne0$ 时这个差非零。

**证明。** 两条路径的一阶插入都是 $A=\sum_eu_eB_e$；(1.2) 中的 $\kappa(F,A,A)$ 相消，得到 (1.5)。全同自旋使 $\mathcal E=|E|$；翻转任一有邻边的顶点改变能量，证明非常数及正方差。证毕。

给 $A$ 或 $C$ 加上任意恒等算符常数，均不改变相应连通量。因此真空扣除不能消去 (1.5) 中的能量协方差。二阶响应的规范必须说明耦合图或给出等价的接触项规范。

## 2. 临界面的条件曲率命题

现在仅考虑 $\mathbb Z^3$ 三个轴向的均匀耦合 $K=(K_1,K_2,K_3)$，并记

$$
\mathbf1=(1,1,1),\qquad
H=\{h\in\mathbb R^3:\mathbf1\cdot h=0\},\qquad
P=I-\frac13\mathbf1\mathbf1^{\mathsf T}.
$$

**本节假设不在本稿中证明：** 真实无限体积临界集合 $\mathcal C$ 在 $K_*=\beta_c\mathbf1$ 附近是无边界的嵌入正则 $C^2$ 二维曲面，并在坐标置换 $S_3$ 下不变。有限体积自由能的解析性不提供这个假设。

### 命题 3：无迹各向异性的唯一二阶热曲率

在上述假设下，存在零点附近唯一的 $C^2$ 函数 $r:H\to\mathbb R$，使得

$$
\mathcal C=\{\beta_c\mathbf1+h+r(h)\mathbf1:h\in H\},\qquad
r(0)=0,
$$

并有某个实数 $c_{\rm crit}$ 满足

$$
Dr(0)=0,\qquad
D^2r(0)[h,k]=c_{\rm crit}\,h\cdot k,
\tag{2.1}
$$

即

$$
r(h)=\frac12c_{\rm crit}\lVert h\rVert^2+o(\lVert h\rVert^2).
\tag{2.2}
$$

**证明。** 曲面在 $K_*$ 的切平面以及一维法线均在 $S_3$ 下不变。三循环在这条实法线上只能作用为 $+1$：其作用系数的三次方为 $1$。而三循环在 $\mathbb R^3$ 中的实固定子空间恰为 $\mathbb R\mathbf1$。所以法线就是 $\mathbb R\mathbf1$，切空间就是 $H$。

投影 $P$ 限制在切空间上是同构；隐函数定理于是给出所述唯一局部图，且 $Dr(0)=0$。图的唯一性和 $S_3$ 不变性给出 $r(\pi h)=r(h)$。把对称双线性型 $D^2r(0)$ 扩张为

$$
Q(v,w)=D^2r(0)[Pv,Pw],\qquad v,w\in\mathbb R^3.
$$

其矩阵在一切坐标置换下不变，故三个对角元相同，六个非对角元相同，形如 $aI+b\mathbf1\mathbf1^{\mathsf T}$。限制到 $H$ 后第二项为零，得到 (2.1)。二阶 Taylor 公式给出 (2.2)。证毕。

若选取一个同样 $S_3$ 不变的 $C^2$ 定义函数 $\tau$，满足 $\mathcal C=\{\tau=0\}$、$\nabla\tau(K_*)=a\mathbf1$ 且 $a\ne0$，并写

$$
D^2\tau(K_*)|_{H\times H}=b\,\langle\cdot,\cdot\rangle,
$$

则沿临界路径二次求导得到

$$
c_{\rm crit}=-\frac{b}{3a}.
\tag{2.3}
$$

换用同一曲面的其他正则定义函数不会改变该比值：切向的一阶 $\tau$ 导数为零，乘子求导产生的额外 Hessian 项在 $H\times H$ 上消失。这里曲率是相对于物理耦合坐标 $K_i$ 而言；对耦合坐标本身作非线性重参数化，数值当然会改变。

### 响应公式中的热项

在一个立方对称的有限盒或周期盒中，令

$$
\mathcal E_i=\sum_{e\parallel e_i}B_e,\qquad
\mathcal E=\mathcal E_1+\mathcal E_2+\mathcal E_3,\qquad
A_h=\sum_ih_i\mathcal E_i.
$$

沿各向异性坐标取直线的条件临界路径

$$
K(t)=\beta_c\mathbf1+th+r(th)\mathbf1
$$

有 $S'(0)=A_h$、$S''(0)=c_{\rm crit}\lVert h\rVert^2\mathcal E$。对固定 $F$

$$
\left.\frac{d^2}{dt^2}\langle F\rangle_{K(t)}\right|_{t=0}
=\kappa(F,A_h,A_h)
+c_{\rm crit}\lVert h\rVert^2\kappa(F,\mathcal E).
\tag{2.4}
$$

若任取临界路径，其切向为 $h$、二阶切向加速度为 $w\in H$，则还须加入 $\kappa(F,A_w)$。对立方不变的 $F$，各轴的 $\kappa(F,\mathcal E_i)$ 相同，故 $\kappa(F,A_w)=0$；此时同一切向的二阶标量响应不依赖这项切向重参数化。

在各向同性有限体积测度下，若 $F$ 立方不变，则还有严格的选择定则

$$
\kappa(F,A_h)=0,\qquad
\kappa(F,A_h,A_k)=q_F\,h\cdot k,
\quad h,k\in H,
\tag{2.5}
$$

其中

$$
q_F=\kappa(F,\mathcal E_1,\mathcal E_1)
-\kappa(F,\mathcal E_1,\mathcal E_2).
$$

证明只需置换不变性令相应矩阵的对角元相同、非对角元相同。这是有限模型的精确对称结论，与临界面的正则性假设无关。

### 为什么对称性和单调性不能补足曲率

对任意实数 $c$，曲面

$$
\frac13\mathbf1\cdot(K-K_*)-\frac c2\lVert P(K-K_*)\rVert^2=0
\tag{2.6}
$$

都是 $S_3$ 不变的正则光滑曲面，具有任意指定的曲率 $c$。其定义函数关于各个 $K_i$ 的偏导数在足够小邻域内均为正。因此局部坐标单调性同样不能决定曲率的符号或数值。这些曲面只是逻辑反例，未声称来自 Ising 临界集合。

若完全没有可微性，则连二阶热泄漏的说法也不能先验使用。例如

$$
\frac13\mathbf1\cdot(K-K_*)-c\lVert P(K-K_*)\rVert=0
$$

在 $0<c<1/\sqrt6$ 时仍可取为局部坐标严格单调的 $S_3$ 不变 Lipschitz 图，却在各向同性点有尖点。此例说明有限格点的一阶标量选择定则 (2.5) 与无限体积临界面的光滑性是两件独立的事。

### 命题 4：有限体积标量校准曲面及其歧义

令 $F$ 是固定的立方不变观测量，并假设在有限各向同性模型的耦合 $\beta\mathbf1$ 处 $\kappa(F,\mathcal E)\ne0$。水平集

$$
\langle F\rangle_K=\langle F\rangle_{\beta\mathbf1}
$$

局部是解析的、$S_3$ 不变的正则曲面。其图函数 $r_F$ 的曲率为

$$
c_F=-\frac{\kappa(F,A_h,A_h)}{\lVert h\rVert^2\kappa(F,\mathcal E)},
\qquad 0\ne h\in H.
\tag{2.7}
$$

**证明。** 有限配分和是实解析的且分母正；沿共同耦合变化的导数是 $\kappa(F,\mathcal E)$。隐函数定理适用。水平集上的二阶响应为零，再用 (1.2) 和 (2.5) 得到 (2.7)。证毕。

$F=\mathcal E$ 总满足非退化条件。但这只是一个能量水平集，不能据此称它为临界面。第 5 节给出 $F=\mathcal E$ 与 $F=M^2$ 得到不同曲率的精确有限体积反例。把这类 $c_{F,L}$ 用作真正的重整化条件，需要额外证明跨尺度的一致极限以及该极限与临界集合的关系。

## 3. 三轴耦合缺失的剪切通道

设 $\mathcal P_3$ 是带符号置换矩阵组成的立方群。它在对称矩阵上的作用为 $H\mapsto QHQ^{\mathsf T}$，在三个无向轴耦合上的作用只保留轴的置换 $K\mapsto P_\pi K$；轴反射不会改变对应的无向键能量。

对称矩阵空间有以下三个显式不变子空间：

| 通道 | 矩阵形式 | 维数 |
| --- | --- | ---: |
| $A_{1g}$ | $\lambda I$ | 1 |
| $E_g$ | $\operatorname{diag}(h_1,h_2,h_3)$，$\sum_i h_i=0$ | 2 |
| $T_{2g}$ | $H_{11}=H_{22}=H_{33}=0$ | 3 |

这里标签只为标记立方群表示；对任意三维连续旋转不变性的假设都未使用。

### 命题 5：最近邻度量图的一阶秩限制

令 $K$ 是单位矩阵 $I$ 附近从正定对称矩阵到三轴耦合的 $C^1$ 映射，且

$$
K(QgQ^{\mathsf T})=P_\pi K(g),\qquad Q\in\mathcal P_3.
$$

则存在常数 $a,b$ 使

$$
DK(I)[H]
=a\,\operatorname{tr}(H)\mathbf1
+b\left(\operatorname{diag}H-\frac13\operatorname{tr}(H)\mathbf1\right).
\tag{3.1}
$$

特别地，$DK(I)$ 在 $T_{2g}$ 上恒为零；对无迹度量源，一阶像的维数至多为二。

**证明。** 取任意非对角基矩阵 $H^{ij}=e_ie_j^{\mathsf T}+e_je_i^{\mathsf T}$。只反射第 $i$ 轴的 $Q$ 在耦合空间上作用为恒等，却令 $H^{ij}$ 变号。微分等变关系给出 $DK(I)[H^{ij}]=-DK(I)[H^{ij}]$，故它为零。三个这样的基矩阵张成 $T_{2g}$。

对角矩阵部分的微分是从三轴置换表示到自身的线性等变映射，其矩阵三个对角元相同、非对角元相同，故形如 $uI+v\mathbf1\mathbf1^{\mathsf T}$。按迹与无迹部分重写，正是 (3.1)。证毕。

此命题适用于均匀度量源；若每条轴向键只依赖附近单个度量取样值，同一个论证逐点成立。引入源的空间导数、更多位移的自旋对或其他复合观测量，则超出了该限制的假设。

即使一阶微分已经固定，二阶还存在任意标量自由度。例如

$$
K^{(\lambda)}(g)=K^{(0)}(g)+\lambda\operatorname{tr}((g-I)^2)\mathbf1
\tag{3.2}
$$

仍然等变，具有相同的 $K(I)$ 与 $DK(I)$，但

$$
D^2K^{(\lambda)}(I)[H,J]-D^2K^{(0)}(I)[H,J]
=2\lambda\operatorname{tr}(HJ)\mathbf1.
$$

因而二阶响应相差 $2\lambda\operatorname{tr}(HJ)\kappa(F,\mathcal E)$。纯非对角剪切的一阶键插入可以完全为零，二阶响应却非零。这不是已构造了应力两点函数的证据，而是二阶耦合图包含信息的最直接例子。

### 可以保留零源模型的修正

一阶秩限制不禁止在**同一个零源最近邻模型**中定义更丰富的局部探针。对 $i\ne j$，令

$$
Q_{ij}(x)=\frac14\big(\sigma_{x+e_i}-\sigma_{x-e_i}\big)
\big(\sigma_{x+e_j}-\sigma_{x-e_j}\big).
\tag{3.3}
$$

它在自旋翻转下为偶，且在轴反射下获得正确的 $s_is_j$ 符号，坐标置换只置换两个指标。因此 $(Q_{12},Q_{13},Q_{23})$ 提供一个 $T_{2g}$ 探针。向 Boltzmann 指数加入 $\sum_{x,i<j}h_{ij}(x)Q_{ij}(x)$，在 $h=0$ 时恰好返回原模型。

展开 (3.3) 后出现位移 $e_i\pm e_j$ 的自旋对。不同自旋子集的 Walsh 单项式在有限配置空间上线性独立，因此在含这些点的正常有限区域内，它不属于常数与轴向最近邻键能量的线性张成。这说明恢复剪切访问确实需要扩大源探针空间。此构造没有证明 $Q_{ij}$ 的应力归一化、尺度维数或非零连续极限。

## 4. 算符混合的精确限制

### 线性标量禁配不等于消除了标量后裔

在各向同性点，严格保持立方协变的 $E_g$ 或 $T_{2g}$ 场不能直接加一个标量场乘以固定非零常数张量，因为这两个空间没有立方不变向量。恒等算符和无导数能量标量因此不能作为这种线性混合项。

但标量经过差分后可以进入这些通道。设 $\phi(x)$ 是任意自旋翻转为偶的局部立方标量场（例如对称化的局部能量；此处不是特指辅助磁化变量），在无限格点或周期盒上定义交换的中心差分

$$
D_i\phi(x)=\frac12\big(\phi(x+e_i)-\phi(x-e_i)\big),\qquad
\Delta_D=\sum_iD_i^2.
$$

则

$$
\left(D_i^2-\frac13\Delta_D\right)\phi\quad(i=1,2,3),
\qquad
D_iD_j\phi\quad(i<j)
\tag{4.1}
$$

分别具有 $E_g$ 与 $T_{2g}$ 变换律。这里前一组三个分量之和为零。故仅以立方群投影不能排除标量后裔。

更强的精确歧义是

$$
I_{ij}[\phi]=D_iD_j\phi-\delta_{ij}\Delta_D\phi.
\tag{4.2}
$$

由于差分交换，逐配置恒有

$$
\sum_iD_iI_{ij}=0,\qquad
\sum_xI_{ij}(x)=0
\tag{4.3}
$$

（后一式在周期盒或有限支集情形成立），而

$$
\sum_iI_{ii}=-2\Delta_D\phi.
\tag{4.4}
$$

所以守恒关系和常数源响应不能单独区分 $T$ 与 $T+\lambda I[\phi]$；迹条件提供额外约束。对非恒定紧支源，离散分部求和给出

$$
\sum_{x,i,j}h_{ij}(x)I_{ij}[\phi](x)
=\sum_x\phi(x)\left(\sum_{i,j}D_iD_jh_{ij}(x)-\Delta_D\operatorname{tr}h(x)\right),
$$

这也明确展示了为什么只测均匀各向异性不足以固定局部改进项。自由边界有限盒上的分部求和还须保留边界项，不能套用周期求和消失式。

### 立方表示也不能单独识别连续自旋二

即使假设以后得到了旋转群表示，$E_g$ 和 $T_{2g}$ 标签也不独占连续自旋二。可以不用任何角色表，直接展示四次调和多项式中的同型子空间。记 $r^2=x_1^2+x_2^2+x_3^2$，定义

$$
p_i(x)=x_i^4-\frac67r^2x_i^2+\frac3{35}r^4.
$$

直接求导有 $\Delta p_i=0$，而 $p_i-\frac13\sum_jp_j$ 形成二维的 $E_g$ 子空间。若 $i,j,k$ 互异，则

$$
q_{ij}(x)=x_ix_j(x_i^2+x_j^2-6x_k^2)
$$

满足 $\Delta q_{ij}=0$，且三个 $q_{ij}$ 具有 $T_{2g}$ 变换律。因此四次调和多项式也提供这两个立方表示；投影本身没有确认自旋二、尺度维数三或守恒性。

相反，$E_g$ 的二次乘积已经允许一个标量：$h\cdot k$。它同时允许无迹分量 $h_ik_i-(h\cdot k)/3$。故一阶的非平凡表示选择定则与二阶能量接触项完全相容。

实际的应力构造至少需要分别控制两个通道的归一化、同表示算符及后裔混合、非恒定源响应、守恒接触项和迹。立方对称性不提供 $E_g$ 与 $T_{2g}$ 重整化因子的相等性；在尚未证明连续极限及相关谱信息前，也不能用预期的尺度维数差宣布混合项自动消失。

## 5. 有理精确枚举

脚本为 [`../check/anisotropic_response.py`](../check/anisotropic_response.py)。从仓库根运行：

```bash
uv run research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/check/anisotropic_response.py
```

图是 $\{0,1\}^3$ 上的自由边界最近邻立方体，共 $8$ 个点、$12$ 条边、$256$ 个自旋配置。取 $\beta=\tfrac12\log2$；它不是 $\beta_c$ 的代入或估计。每个配置的 Gibbs 权重正比于 $2^{n_+}$，其中 $n_+$ 是同号键数，因此可以完全使用整数和 `Fraction` 运算。

取 $h=(1,-1,0)$、$A=\mathcal E_1-\mathcal E_2$、$M^2=(\sum_x\sigma_x)^2$。比较

$$
K^{\rm linear}(t)=\beta\mathbf1+th,\qquad
K^{\rm bent}(t)=\beta\mathbf1+th+\frac12t^2\mathbf1.
$$

直接对每条键的权重展开二阶 Taylor 多项式，再独立做配分和商的级数除法；该路线不调用用于核对的协方差或三阶累积量函数。实际运行结果全部精确通过：

| 量 | 精确值 |
| --- | ---: |
| 整数权重配分和 $\sum_\sigma2^{n_+}$ | $36450$ |
| $\langle\mathcal E\rangle$ | $76/15$ |
| $\operatorname{Var}(\mathcal E)$ | $4352/225$ |
| $\operatorname{Var}(\mathcal E_i)$ | $2816/675$ |
| $\operatorname{Cov}(\mathcal E_i,\mathcal E_j)$，$i\ne j$ | $256/225$ |

| 观测量 $F$ | 直线二阶响应 | 弯曲路径二阶响应 | 二者之差 $\kappa(F,\mathcal E)$ | 水平集曲率 $c_F$ |
| --- | ---: | ---: | ---: | ---: |
| $\mathcal E$ | $-16384/1125$ | $1792/375$ | $4352/225$ | $32/85$ |
| $M^2$ | $-57245696/455625$ | $-13308416/455625$ | $976384/10125$ | $55904/85815$ |

脚本还检查两个正交无迹方向 $h=(1,-1,0)$ 和 $k=(1,1,-2)$ 的混合三阶累积量为零，且同方向量按 $\lVert k\rVert^2/\lVert h\rVert^2=3$ 比例变化。这核对了 (2.5) 的有限模型选择定则。

这是一份确定性的有限代数核验与反例，不是临界点估计、有限尺度外推或临界面光滑性的证据。它主要验证二阶接触项的系数和符号，以及不同标量校准方案确实给出不同曲率。

## 6. 失败记录与后续分辨问题

| 尝试 | 本稿结论 | 继续所缺的输入 |
| --- | --- | --- |
| 将无迹键能量直接命名为完整应力张量 | 仅访问 $E_g$；命题 5 排除三轴局部图的一阶 $T_{2g}$ | 引入剪切探针并证明两通道进入同一连续张量 |
| 从一阶插入的二点函数读出全部二阶度量响应 | 命题 2 与精确枚举给出非零反例 | 明确耦合图、移动观测量和接触项规范 |
| 只靠无迹性排除热方向混合 | 一阶选择定则成立；二阶允许 $h\cdot k$ 标量 | 临界集合的正则性与真实曲率，或可替代的跨尺度热投影 |
| 任取一个标量条件把二阶响应设零 | 有限体积水平集可解析构造，但不同条件曲率不同 | 可证明的尺度一致性和临界性辨识 |
| 用立方表示投影识别自旋二 | 标量后裔和四次调和例子保留相同表示 | 尺度谱、守恒 Ward 归一化及混合界 |
| 用常数源与守恒约束排除全部改进 | (4.2)–(4.4) 给出精确歧义 | 非恒定源、迹和接触项规范 |

较有分辨力的下一步不是继续增加均匀各向异性导数，而是在零源仍严格等于固定最近邻模型的条件下，同时引入 $E_g$ 和 (3.3) 的 $T_{2g}$ 紧支探针，建立包含 (1.4) 接触项的源泛函。应先寻找一个对尺度一致的局部平移 Ward 缺陷估计；若只有常数源估计，(4.2) 的改进歧义仍未触及。对任何提出的热校准，(2.7) 都给出可精确计算的有限尺度比较量，但其收敛与普适性必须作为新命题证明。

## 来源

以下来源在 2026-10-07 检索；所用摘要与定位信息均来自作者论文页面或论文出版页面。它们没有给出本稿所需的固定三维最近邻 Ising 非高斯共形极限定理。

1. S. Caracciolo, G. Curci, P. Menotti, A. Pelissetto, *The energy-momentum tensor on the lattice*, Nuclear Physics B — Proceedings Supplements **9** (1989), 604–608, [DOI: 10.1016/0920-5632(89)90170-9](https://doi.org/10.1016/0920-5632%2889%2990170-9)。出版摘要提供格点应力构造的方法背景；本稿未把其适用模型或连续极限假设转移到三维 Ising。较早的 scalar-case 条目检索到 Pisa 官方仓库，但全文读取遇到 HTTP 403，因此不援引其中未读的命题。
2. M. Hasenbusch, *Restoring isotropy in a three-dimensional lattice model: The Ising universality class*, [arXiv:2105.09781v2](https://arxiv.org/abs/2105.09781v2), Phys. Rev. B **104**, 014426 (2021)。论文摘要明确研究带附加耦合的广义 Blume–Capel 模型，并通过方向相关长度与有限尺度分析调节各向异性。本稿仅用来确认“数值改善旋转对称性”这一研究背景，未援引其指数估计或将改善模型代替固定最近邻题面。
3. M. A. Yurishchev, *Critical Finite-Size-Scaling Amplitudes of a Fully Anisotropic Three-Dimensional Ising Model*, [arXiv:cond-mat/9612219](https://arxiv.org/abs/cond-mat/9612219)。作者摘要描述周期柱上的转移矩阵有限尺度计算。本稿未从其中提取或假定临界曲面的 $C^2$ 正则性。

有限求和求导、曲面图命题、表示限制、差分恒等式、四次调和例子与枚举结果均在本稿或脚本中完整给出，不依赖上述文献的未证明扩展。
