# 二点升级定理的独立复核

日期：2026-10-07。复核人：本单元 literature_route。对象：[two-point-upgrade.md](two-point-upgrade.md)，包括已补明的 \(C=10\) 谱常数及第 7 节稀疏序列的离对角限定。

**结论：通过。** 固定最近邻、各向同性、零场三维临界自由态确实支持稿中使用的反射比较和正谱结构。在全族正探针方差界下，重标度二点函数离原点等度 Lipschitz；若分离涂抹二点极限为 Riesz，就可严格升级为完整角向的点态渐近。任意稀疏子序列只给沿同一序列的局部升级，不能填补其尺度间隙或自动排除近对角质量。

本复核不依赖将非轴向单独相关序列当作正谱矩阵元。以下重新给出足以闭合整个论证的具体正向量、谱界、反射几何和极限量词。

## 1. 输入与结论的对应关系

设 \(\alpha=2\Delta\in(0,3)\)，且
\[
X_a(f)=c\,a^{3-\alpha/2}\sum_x f(ax)\sigma_x,\qquad
g_a(ax)=c^2a^{-\alpha}G(x).
\]

| 输入 | 本稿确实得到的结论 |
|---|---|
| 一个固定正探针的全 mesh 方差界 (V) | 全尺度 \(G(x)\le C(1+|x|_\infty)^{-\alpha}\)；插值在离原点紧集上等度 Lipschitz |
| (V) 加全 mesh 分离涂抹 Riesz 极限 (R) | 所有离原点紧集上一致点态收敛；全部大格点距离、全部角向的渐近 |
| (V) 加指定子序列的 law 极限 | 沿该子序列的局部一致二点收敛；完整二点核无额外标量对角质量 |
| 仅稀疏 \(a_m\) 上每个固定正探针方差有界，另有沿同序列的分离二点极限 | 沿该序列、固定物理环带中的局部一致升级 |
| 仅稀疏 \(a_m\) 上的 law 极限 | 沿同序列的离对角局部 Lipschitz 代表；不据此宣称全尺度渐近或无近对角质量 |

这种区分正确保留了原题尚未建立的精确二点形式及纯幂全族存在性。

## 2. 正谱必须作用于两点之和

固定横向位移 \(b\in\mathbb Z^2\)，记
\[
u_k=G(ke_1),\qquad v_k=G(ke_1+b),\qquad w_k=u_k+v_k.
\]
取横向向量
\[
q=2^{-1/2}(\delta_0+\delta_b).
\]
ADC Proposition 5.3 的正二次型谱表示对这个有限支撑 q 适用。展开四项并使用平移、横向翻转对称性，恰好得到
\[
\sum_{s,t}q_s q_tG(ke_1+s-t)=u_k+v_k=w_k.
\]
因此有正测度 \(\nu\) 满足
\[
w_k=\int_{[0,1]}\lambda^k\,d\nu(\lambda).
\tag{R2.1}
\]
当 \(b=0\) 时 \(q=\sqrt2\delta_0\)，同一等式仍为 \(w_k=2u_k\)，没有重复点归一化问题。

其正性也可直接从有限横向 Ising 转移矩阵核验：转移矩阵写作 \(T=DKD\)，其中 D 为正对角矩阵，而
\[
K(s,t)=\exp\!\left(\beta\sum_i s_it_i\right)
\]
是若干 \(2\times2\) 矩阵的张量积；每个因子的本征值为 \(2\cosh\beta\) 与 \(2\sinh\beta\)，均非负。归一化 \(T/\lambda_{\max}\) 的谱位于 \([0,1]\)，相同向量在两端的矩阵元给正谱权重。横向组合 q 正是产生该相同向量的选择；单独的 \(v_k\) 一般属于交叉矩阵元，不能由这一理由宣称其测度非负。

需要的谱总质量直接由二点函数算出：
\[
\nu([0,1])=w_0=1+G(b)\le2.
\]
这里使用 ADC (5.16) 的精确质量等式和 Ising 自旋界，不需要一般横向 \(\ell^2\) 向量的额外数值估计。

### 临界自由态的传递

若先在 \(\beta<\beta_c\) 应用正谱，临界端点可严格传递。对固定 z，
\[
\begin{aligned}
\lim_{\beta\uparrow\beta_c}G_\beta^{\mathrm f}(z)
&=\sup_{\beta<\beta_c}\sup_\Lambda G_{\Lambda,\beta}^{\mathrm f}(z)\\
&=\sup_\Lambda\sup_{\beta<\beta_c}G_{\Lambda,\beta}^{\mathrm f}(z)
=\sup_\Lambda G_{\Lambda,\beta_c}^{\mathrm f}(z)
=G_{\beta_c}^{\mathrm f}(z).
\end{aligned}
\tag{R2.2}
\]
所用事实是有限自由图相关的 \(\beta\) 连续性、GKS 单调性及自由态的体积上确界。故不需要先假定临界 Gibbs 态唯一。

质量至多 2 的谱测度在紧区间 \([0,1]\) 上弱紧；每个 \(\lambda^k\) 连续，取子列即可把所有整数 k 的矩传到 (R2.1)。谱测度可以在端点积聚；这不影响以下差分估计。

## 3. 谱差分界的独立常数

对 \(k\ge1\)，令 \(m=\lfloor k/2\rfloor\)、\(r=k-m\ge k/2\)。有
\[
\lambda^r(1-\lambda)\le\frac1{r+1},\qquad 0\le\lambda\le1,
\]
所以
\[
k\lambda^k(1-\lambda)\le2\lambda^m.
\]
对 (R2.1) 积分得到
\[
w_k-w_{k+1}\le\frac2k w_m.
\]

坐标 MMS 单调性给 \(v_k-v_{k+1}\ge0\)、\(u_k-u_{k+1}\ge0\)，轴向比较给 \(v_m\le u_m\)。于是
\[
0\le v_k-v_{k+1}
\le w_k-w_{k+1}
\le\frac4k u_{\lfloor k/2\rfloor}.
\tag{R3.1}
\]
这一步只在正谱 w 上积分；没有对可能有符号的 v 谱测度取正不等式。

取 \(k=n-1,n\)，其中 \(n\ge3\)。由于
\[
\left\lfloor\frac{n-1}{2}\right\rfloor
\ge\left\lfloor\frac n4\right\rfloor,\qquad
\frac4{n-1}+\frac4n\le\frac{10}{n},
\]
轴向单调性给出显式界
\[
G(x-e_1)-G(x+e_1)
\le\frac{10}{n}G(\lfloor n/4\rfloor e_1)
\tag{R3.2}
\]
对所有 \(x=(n,b)\) 成立。横向 b 可以任意；无需假定 b 小，也没有对 b 的谱总变差作不可控估计。

因此主稿 (3.4) 有一条独立且数值常数明确的正谱证明。它不依赖 ADC (5.45) 的印刷比值，也不需要把 DCP 脚注 4 中单独非轴向序列的写法解释为已证明正测度。

## 4. 任意坐标方向的一步 MMS 几何

经格点翻转与置换，设 x 的坐标非负，\(x_j=n=|x|_\infty\ge1\)。对 \(i\ne j\)，记 \(x_i=k\in[0,n]\)，并取
\[
L=n-k,\qquad \Pi=\{u:u_j-u_i=L\}.
\]
这是保留整数格点及最近邻边的合法对角反射面。反射为
\[
(R_\Pi u)_j=u_i+L,\qquad
(R_\Pi u)_i=u_j-L.
\]
逐项代入得到：

| 待反射点 p | \(p_j-p_i\) | \(R_\Pi p\) |
|---|---:|---|
| \(x+e_i\) | \(L-1\) | \(x+e_j\) |
| \(x-e_j\) | \(L-1\) | \(x-e_i\) |

原点的坐标差为 0。若 \(L>0\)，原点和两种 p 都位于 \(\Pi\) 的同一侧，所以 MMS 的正确方向为
\[
G(x+e_i)\ge G(x+e_j),\qquad
G(x-e_j)\ge G(x-e_i).
\]
第二式与坐标单调性合用时取 \(k\ge1\)，以保持 \(x-e_i\) 的第 i 坐标非负。

边界情形也已充分处理：

- \(L=0\)，反射面过原点，两点由坐标交换得到，所需比较为对称性等号；
- \(k=0\)，\(G(x-e_i)=G(x+e_i)\)，用第一式及主方向单调性即可；
- \(i=j\)，夹逼就是主方向的坐标单调性；
- 最大坐标并列时任选一个 j，上述 \(L=0\) 情形保证仍成立；
- 恢复原坐标符号后，向外主方向为 \(e=\operatorname{sgn}(x_j)e_j\)，被比较的 \(x\pm e_i\) 仍全被覆盖。

故确实得到
\[
G(x-e)\ge G(x\pm e_i)\ge G(x+e),
\]
从而
\[
|G(x\pm e_i)-G(x)|
\le G(x-e)-G(x+e).
\tag{R4.1}
\]
主稿采用一步主方向夹逼，而非需要沿多个坐标走一条可能靠近原点的路径，这个改进在几何上成立。

### DCP 显示式的几何匹配

另按主稿设置 \(x_1=n\)、\(p=x-e_1\)、\(\mathcal R_n(u_1,u_\perp)=(2n-u_1,u_\perp)\)。对 \(n\ge3\)，
\[
p\in\Lambda_n,\qquad
p_1=n-1>\lfloor n/2\rfloor,\qquad
\mathcal R_n p=x+e_1,\qquad
|p-\mathcal R_n p|=2.
\]
这满足 DCP (1.17) 的规定区域，距离因子 2 可以吸收入常数。独立证明 (R3.2) 则使本文使用的特殊情形不依赖该显示式的简略谱说明。

## 5. 方差界、插值与近对角预算

全 mesh (V) 允许对每个大整数 L 选择 \(a=1/L\)。由正探针在单位盒上大于等于 1，
\[
\Gamma_L^2\le CL^{6-\alpha}.
\]
重叠计数给
\[
\Gamma_L^2\ge(L+1)^3\chi_L.
\]
对 \(|x|_\infty=n\)，所有 \(|y|_\infty\le\lfloor n/3\rfloor\) 满足 \(G(y)\ge G(x)\)，所以
\[
G(x)\le C(1+|x|_\infty)^{-\alpha}.
\tag{R5.1}
\]
小距离是有限个点，可由 \(G\le1\) 调整常数吸收；没有漏掉尺度范围 \(1/L\ge a_0\)。

结合 (R3.2)、(R4.1)，得到
\[
|G(x\pm e_i)-G(x)|
\le C(1+|x|_\infty)^{-\alpha-1}.
\]
乘以 \(c^2a^{-\alpha}\) 后，远离原点的格点边差为 \(O(a)\)。多线性插值的偏导数是平行格点边差商的凸组合，因此在任一固定离原点环带中一致有界。

主稿 (1.4) 是对两个端点均在 \(\{|u|_\infty\ge\delta\}\) 上的整体 Lipschitz 界。该区域不凸，但其证明没有忽略这一点：若端点相距小于 \(\delta/2\)，连线及所交单元仍远离 0；若相距至少 \(\delta/2\)，两个端点的 \(C\delta^{-\alpha}\) 值界直接给所需 Lipschitz 估计。因而全域措辞正确，不仅是在同一个单元内成立。

### 全 (V) 下确实没有额外二点对角质量

本结论可不依赖其他文件而直接核验。对固定有界物理区域 B，预极限二点正测度为
\[
\mu_a=c^2a^{6-\alpha}
\sum_{x,y}G(y-x)\,\delta_{ax}\otimes\delta_{ay}.
\]
限制 \(ax,ay\in B\) 且 \(|a(y-x)|_\infty\le\varepsilon\)，由 (R5.1) 得
\[
\begin{aligned}
\mu_a\{ax,ay\in B,\ |a(y-x)|_\infty\le\varepsilon\}
&\le C_Ba^{3-\alpha}
 \sum_{|z|_\infty\le\varepsilon/a}(1+|z|_\infty)^{-\alpha}\\
&\le C_B(\varepsilon+a)^{3-\alpha}.
\end{aligned}
\tag{R5.2}
\]
因为 \(0<\alpha<3\)，先 \(a\to0\) 再 \(\varepsilon\to0\) 使预算归零。这支持主稿第 6 节从离对角 H 扩展到完整二点核的结论。该预算实际使用全尺度 (R5.1)，不应挪用到只有稀疏序列局部控制的情形。

## 6. 从分离涂抹识别点态极限

等度有界和 Lipschitz 性允许在
\[
K_j=\{u:1/j\le|u|_\infty\le j\}
\]
上作 Arzelà–Ascoli 对角抽取，得到任意趋零格距序列的局部一致子极限 H。

对固定分离的 \(f,h\in C_c^\infty\)，所有支撑差 \(v-u\) 位于一个远离 0 的固定紧集。精确等式
\[
\mathbb EX_a(f)X_a(h)
=a^6\sum_{x,y}f(ax)h(ay)\,g_a(a(y-x))
\]
中的规范幂正确。把 \(g_a\) 替换为 H 的误差，由该紧集上的一致误差乘以
\[
a^6\sum_{x,y}|f(ax)h(ay)|
\]
控制，而后者一致有界。剩下的是固定连续紧支撑被积函数的普通 Riemann 和，故极限为
\[
\int f(u)h(v)H(v-u)\,du\,dv.
\]

与假设 (R) 比较后，对每个固定 \(r\ne0\)，选质量 1 的两个非负 bump，分别中心位于 0、r，宽度 \(\varepsilon<|r|/4\)。先固定这个宽度取格距子极限；所得积分恒等式对每个这样的 \(\varepsilon\) 成立，再令 \(\varepsilon\to0\)。H 和 Riesz 核在 r 处连续，故
\[
H(r)=|r|_2^{-\alpha}.
\]
这里没有使用随格距变窄的未受控测试函数。

每个局部一致子极限均被这样识别，标准反证抽取即给整个格距族的局部一致收敛。取 \(|u|_\infty=1\)，令 \(a=1/|z|_\infty\)，再乘以有界因子
\[
|z/|z|_\infty|_2^\alpha\in[1,3^{\alpha/2}],
\]
就得到稿中 (1.6)。这是全部壳层的统一误差趋零，所以也控制所有足够大距离的尾部上确界；不是仅沿一条轴或预选射线的渐近。

对未知的 law 子极限，同一分离探针论证仍唯一识别连续的离对角 H，但不把不同 law 子序列之间的 H 判为相同，也不赋予 H 未证的旋转或齐次性质。

## 7. 稀疏尺度的取整、局部控制和边界

设仅在 \(a_m\downarrow0\) 上有各固定正探针的方差界。固定 \(0<\delta<R\)，取 \(\rho_R\ge1\) 于 \([-2R,2R]^3\)，令
\[
L_m=\lfloor R/a_m\rfloor.
\]
因为 \(L_m+1>R/a_m\)，同一重叠计数严格给
\[
\Gamma_{L_m}^2\le C_Ra_m^{\alpha-6},\qquad
\chi_{L_m}\le C_Ra_m^{\alpha-3}.
\]
若 \(n=|x|_\infty\in[\delta/a_m,R/a_m]\)，MMS 比较的小盒半径 \(\lfloor n/3\rfloor\) 不超过 \(L_m\)，其格点数至少为 \(c_\delta a_m^{-3}\)。因此
\[
G(x)\le C_{\delta,R}a_m^\alpha.
\]

令 \(k=\lfloor n/4\rfloor\)。对足够小 \(a_m\le\delta/8\)，
\[
k\ge\frac{\delta}{4a_m}-1\ge\frac{\delta}{8a_m}.
\]
重复上述小盒平均给 \(G(ke_1)\le C_{\delta,R}a_m^\alpha\)，而非通过缺失的全尺度幂律去插值。差分界中的 \(1/n\le a_m/\delta\) 最终给规范后边差 \(C_{\delta,R}a_m\)。

略扩大物理环带即可涵盖插值单元与邻点。全过程只使用这个 m 上的方差界；任意稀疏间隙都没有被填入。之后的分离探针识别也只沿同一 \(a_m\) 进行。

已建议并由作者补入主稿：此处未知 law 极限获得的是**离对角**局部 Lipschitz 二点代表。上述估计没有给 (R5.2) 中随 \(\varepsilon\to0\) 的共同衰减，所以不单凭稀疏方差界宣称没有额外近对角质量。这一限定与全 mesh 结论相容。

## 8. 来源核验与最终范围

本轮直接打开并核验以下原始版本：

- M. Aizenman, H. Duminil-Copin, *Marginal triviality of the scaling limits of critical 4D Ising and \(\phi^4\) models*, [arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4)：§5.1、(5.2)–(5.4) 的反射与轴向比较；Proposition 5.3、(5.16)–(5.17) 的正二次型谱；Proposition 5.9 证明中的 (5.47) 两点和序列。使用的是其中维数无关的格点结构，不是其四维平凡性定理。
- H. Duminil-Copin, R. Panis, *New lower bounds for the (near) critical Ising and \(\varphi^4\) models’ two-point functions*, [arXiv:2404.05700v2](https://arxiv.org/html/2404.05700v2)：反射 \(\mathcal R_n\) 的定义、(1.17) 的几何区域和脚注 4。所需特殊差分界另由本记录的正谱独立推出。

访问日期：2026-10-07。未改动其他研究单元；未进行 Git 提交。

主稿与上述已合并澄清可以冻结。它补上了“实际二点分布极限如何升级为点态”这一严格接口，没有证明精确 Riesz 涂抹极限本身，没有证明高阶离对角光滑性、应力张量存在或非 Gaussian 的正下界。Lipschitz 模也不等于格点差商收敛或 \(C^\infty\) 正则性。

