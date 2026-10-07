# 二点分布到一致点态：MMS 与反射差分

日期：2026-10-07。固定模型仍是题面的三维最近邻、单位铁磁耦合、零场、临界自由态。以下给出严格的**条件升级定理**，不预设应力张量、连续旋转、CFT 或高阶核的正则性。

## 1. 结论与所用输入

记
\[
G(z)=\mathbb E_{\mu_{\beta_c}^{\mathrm f}}\sigma_0\sigma_z,\qquad
\alpha=2\Delta,\qquad0<\alpha<3,
\]
\[
X_a(f)=c\,a^{3-\alpha/2}\sum_{z\in\mathbb Z^3}\sigma_z f(az),
\qquad c>0.
\tag{1.1}
\]

原题位于 \(1<\alpha<2\)；[exponent-obstruction.md](exponent-obstruction.md) 已进一步证明，若这种固定幂全族紧，则必须 \(\alpha\le3/2\)。这里的正则性推导本身不需要那项指数障碍。

**第一项结论。** 若一个固定非负 \(\rho\in C_c^\infty\)、\(\rho\ge1\) 于 \([-1,1]^3\)，满足
\[
\sup_{0<a<a_0}\mathbb E X_a(\rho)^2<\infty,
\tag{V}
\]
则重标度格点二点值
\[
g_a(az)=c^2a^{-\alpha}G(z)
\tag{1.2}
\]
的标准多线性单元插值 \(\widetilde g_a\) 在每个远离 \(0\) 的紧集上一致有界、等度 Lipschitz。具体地，存在常数 \(C\)，对 \(\delta>0\) 和足够小 \(a\le\delta/16\)，
\[
\sup_{|u|_\infty\ge\delta}|\widetilde g_a(u)|
\le C\delta^{-\alpha},
\tag{1.3}
\]
\[
|\widetilde g_a(u)-\widetilde g_a(v)|
\le C\delta^{-\alpha-1}|u-v|_\infty,
\qquad |u|_\infty,|v|_\infty\ge\delta.
\tag{1.4}
\]
常数可依赖 (V) 的数据、\(c,\alpha\) 及固定模型，不依赖 \(a,u,v\)。

正探针 law 紧性已经足以推出 (V)，因为铁磁四点界与 Paley–Zygmund 给出固定正概率的方差尺度尾。这里只使用这一已完整证明的接口，不先假定矩收敛。

**第二项结论。** 若再有全部分离紧支撑实测试函数的二点极限
\[
\mathbb E X_a(f)X_a(h)\longrightarrow
\int_{\mathbb R^3\times\mathbb R^3}
f(u)h(v)|u-v|_2^{-\alpha}\,du\,dv,
\qquad
\operatorname{dist}(\operatorname{supp}f,\operatorname{supp}h)>0,
\tag{R}
\]
则对每个紧集 \(K\subset\mathbb R^3\setminus\{0\}\)，
\[
\boxed{\quad
\sup_{az\in K}
\left|c^2a^{-\alpha}G(z)-|az|_2^{-\alpha}\right|
\longrightarrow0.
\quad}
\tag{1.5}
\]
事实上 \(\widetilde g_a\to|u|_2^{-\alpha}\) 在这些紧集上一致成立。

因此，原题的固定幂 smeared Riesz 二点部分一旦成立，就能严格推出完整角向的点态渐近
\[
\boxed{\quad
\lim_{R\to\infty}
\sup_{\substack{z\in\mathbb Z^3\\|z|_\infty\ge R}}
\left|c^2|z|_2^\alpha G(z)-1\right|=0.
\quad}
\tag{1.6}
\]
这个结论没有在本稿无条件证明 Riesz 二点极限；它将该极限的一个原本仅为分布性的输入提升为点态结果。

## 2. 从正探针方差到格点上界

为使量词完整，先简述已有上界的证明。取整数 \(L\) 和 \(a=1/L\)，并记
\[
\Gamma_L^2=\mathbb E\left(\sum_{z\in[-L,L]^3}\sigma_z\right)^2,
\qquad
\chi_L=\sum_{|z|_\infty\le L}G(z).
\]

由 \(\rho\ge1\)、\(G\ge0\) 及 (V)，
\[
\Gamma_L^2\le C L^{6-\alpha}.
\]
精确重叠计数给
\[
\Gamma_L^2
=\sum_{|z|_\infty\le2L}
\left[\prod_{i=1}^3(2L+1-|z_i|)\right]G(z)
\ge(L+1)^3\chi_L,
\]
所以 \(\chi_L\le C L^{3-\alpha}\)。

MMS 比较给
\[
G(|z|_1e_1)\le G(z)\le G(|z|_\infty e_1),
\]
且轴向两点序列非增。若 \(|z|_\infty=n\)，则所有
\(|y|_\infty\le\lfloor n/3\rfloor\) 都满足
\[
G(y)\ge G(|y|_1e_1)\ge G(ne_1)\ge G(z).
\]
将其在这个盒内求和，得到
\[
\boxed{\quad
G(z)\le C(1+|z|_\infty)^{-\alpha}.
\quad}
\tag{2.1}
\]

此处要使用所有足够小格距上的 (V)，因为证明对任意整数 \(L\) 选择 \(a=1/L\)。第 7 节另给一个不把稀疏序列插值成全尺度上界的局部版本。

## 3. 任意坐标方向的相邻差如何落入合法反射几何

### 3.1 所用 MMS 形式

在实际无限各向同性最近邻模型中，若格点原点和格点 \(p\) 在一个合法反射面的同一侧，则把 \(p\) 反射到另一侧不会增大 \(G(p)\)。这里使用两类保留格点的反射面：

1. 坐标面 \(u_i=k+\tfrac12\)，其中 \(k\in\mathbb Z\)；
2. 对角面 \(u_j-u_i=L\)，其中 \(L\in\mathbb Z\)，相应反射为
   \[
   (u_j,u_i)\longmapsto(u_i+L,u_j-L).
   \]

这些正是 [ADC, §5.1、式 (5.2)](https://arxiv.org/pdf/1912.07973v4) 所述的坐标及对角 MMS 反射。平面过原点时，所需比较也可直接由反射不变性作为等号理解。

坐标反射给 \(G\) 在每个固定其他坐标、非负第 \(i\) 坐标上的单调递减性。坐标翻转对称性允许先把全部坐标取为非负，并在证明后恢复符号。

### 3.2 一个一步夹逼

令 \(x_j=n=|x|_\infty\ge1\)，先令所有坐标非负。固定 \(i\ne j\)，写 \(x_i=k\)，其中 \(0\le k\le n\)。取
\[
L=n-k\ge0.
\]

对角反射 \(u_j-u_i=L\) 将
\[
x+e_i\longmapsto x+e_j.
\]
原点的坐标差是 \(0\le L\)，\(x+e_i\) 的坐标差是 \(L-1\)，都在内侧。因此 MMS 给
\[
G(x+e_i)\ge G(x+e_j).
\]
配合坐标单调性，
\[
G(x)\ge G(x+e_i)\ge G(x+e_j).
\tag{3.1}
\]

若 \(k\ge1\)，同一个反射将
\[
x-e_j\longmapsto x-e_i.
\]
原点和 \(x-e_j\) 的坐标差分别为 \(0\) 和 \(L-1\)，所以
\[
G(x-e_j)\ge G(x-e_i)\ge G(x).
\tag{3.2}
\]
当 \(k=0\) 时，坐标翻转给 \(G(x-e_i)=G(x+e_i)\)，改用 (3.1) 即可。当 \(k=n\) 时 \(L=0\)，反射面过原点，上述成对点由交换坐标得到相同二点值；不需要严格同侧的版本。

对 \(i=j\) 比较本身就是主方向单调性。恢复坐标符号后，结论为：存在沿最大绝对坐标向外的单位格点向量 \(e=\operatorname{sgn}(x_j)e_j\)，使每个 \(i\) 都满足
\[
G(x-e)\ge G(x\pm e_i)\ge G(x+e).
\]
由于 \(G(x)\) 也落在同一区间，
\[
\boxed{\quad
|G(x\pm e_i)-G(x)|
\le G(x-e)-G(x+e).
\quad}
\tag{3.3}
\]

这一步明确处理了零坐标、最大坐标并列以及坐标超平面附近的情形。无需假设被求差分的第 \(i\) 个坐标本身与 \(|x|_\infty\) 可比。

### 3.3 DCP 反射差分恰好适用

经对称性取 \(j=1\)、\(x_1=n=|x|_\infty\)。令
\[
p=x-e_1,\qquad R_n(u_1,u_\perp)=(2n-u_1,u_\perp).
\]
对 \(n\ge3\)，
\[
p\in[-n,n]^3,\qquad
p_1=n-1>\lfloor n/2\rfloor,\qquad
R_np=x+e_1.
\]
因此 [Duminil-Copin–Panis, arXiv:2404.05700v2, 式 (1.17)](https://arxiv.org/pdf/2404.05700v2) 的全部几何条件成立，并给
\[
0\le G(x-e_1)-G(x+e_1)
\le\frac{C}{n}G(\lfloor n/4\rfloor e_1).
\]
结合 (3.3)，
\[
\boxed{\quad
|G(x\pm e_i)-G(x)|
\le\frac{C}{|x|_\infty}
G(\lfloor |x|_\infty/4\rfloor e_1),
\qquad |x|_\infty\ge3.
\quad}
\tag{3.4}
\]

### 3.4 用真正的正谱作独立校验

不必把固定横向偏移的单独序列 \(G(ke_1+x_\perp)\) 当作正谱的对角矩阵元。可改用 [ADC, Proposition 5.3 及证明式 (5.47)](https://arxiv.org/pdf/1912.07973v4) 中明确正的序列
\[
u_k=G(ke_1),\qquad
v_k=G(ke_1+x_\perp),\qquad
w_k=u_k+v_k.
\]
对横向向量 \(\delta_0+\delta_{x_\perp}\) 应用格点转移算子的正谱表示，除去共同因子后有
\[
w_k=\int_{[0,1]}\lambda^k\,d\nu(\lambda),
\qquad \nu\ge0.
\tag{3.5}
\]
这只是格点整数时间谱，不是尺度算子或共形重构的假设。临界自由态可由 \(\beta\uparrow\beta_c\) 取极限得到同一表示：有限体积二点函数关于 \(\beta\) 连续且单调，自由态为其上确界，两个递增上确界可交换；谱测度的质量 \(w_0\le2\) 在紧区间上一致有界。

令 \(m=\lfloor k/2\rfloor\)。对 \(0\le\lambda\le1\)，
\[
k\lambda^k(1-\lambda)\le2\lambda^m.
\]
这是因为对 \(r=k-m\ge k/2\)，
\[
\lambda^r(1-\lambda)\le\frac1{r+1}.
\]
于是
\[
w_k-w_{k+1}\le\frac2k w_m.
\]
MMS 给 \(u_k-u_{k+1}\ge0\)、\(0\le v_m\le u_m\)，故
\[
0\le v_k-v_{k+1}
\le w_k-w_{k+1}
\le\frac4k\,G(\lfloor k/2\rfloor e_1).
\tag{3.6}
\]
将 \(k=n-1,n\) 两项相加，再用轴向单调性，即独立得到 (3.4) 的主方向两步界。对 \(n\ge3\)，有 \(\lfloor(n-1)/2\rfloor\ge\lfloor n/4\rfloor\) 及 \(4/(n-1)+4/n\le10/n\)，故这项谱校验事实上允许在 (3.4) 中取 \(C=10\)。

此核验不使用 [ADC] 印刷式 (5.45) 的比值方向或其后对数表达，也不需要假定 off-axis 单独谱测度非负。它验证的是这里实际使用的有限差分界。

## 4. 统一 Lipschitz 模

由 (2.1) 和 (3.4)，调整常数可得
\[
\boxed{\quad
|G(x\pm e_i)-G(x)|
\le C(1+|x|_\infty)^{-\alpha-1}
\quad (x\ne0).
\quad}
\tag{4.1}
\]
有限个小距离由 \(G\le1\) 吸收。

乘以 \(c^2a^{-\alpha}\)，对物理格点 \(|ax|_\infty\ge\delta\)，
\[
|g_a(a(x\pm e_i))-g_a(ax)|
\le C a\,\delta^{-\alpha-1},
\tag{4.2}
\]
只要 \(a\) 足够小以免相邻点接近原点。

标准多线性插值在每个立方单元内是八个顶点值的凸组合。其第 \(i\) 个偏导数是平行于 \(e_i\) 的四条边差商的凸组合，因此在单元远离原点时，(4.2) 给
\[
|\partial_i\widetilde g_a|\le C\delta^{-\alpha-1}
\]
的分片及弱导数界。单元值由 (2.1) 控制为 \(C\delta^{-\alpha}\)。

对 \(|u|_\infty,|v|_\infty\ge\delta\)，若 \(|u-v|_\infty<\delta/2\)，连接线段及其相交单元在足够小格距时仍距原点至少 \(\delta/4\)，可积分上述分片梯度界。若 \(|u-v|_\infty\ge\delta/2\)，直接用两个端点的值界。两种情况合并即为 (1.3)–(1.4)。

若用最近格点值构成单元常值函数，而非连续插值，则相应模为
\[
|g_a^{\mathrm{step}}(u)-g_a^{\mathrm{step}}(v)|
\le C\delta^{-\alpha-1}(|u-v|_\infty+a).
\tag{4.3}
\]
因此两种插值在远离原点的紧集上相差 \(O(a)\)；格点点值本身不依赖插值选择。

这给出 Lipschitz 正则性，没有声称格点差商点态收敛、连续一阶导数或任意阶导数的一致界。

## 5. 用分离涂抹极限识别每个局部一致极限

由第 4 节和 Arzelà–Ascoli，对任意 \(a_m\downarrow0\) 可以取子序列，使
\[
\widetilde g_{a_m}\longrightarrow H
\]
在 \(\mathbb R^3\setminus\{0\}\) 的所有紧集上一致成立，其中 \(H\ge0\) 局部 Lipschitz。

取固定分离支撑的 \(f,h\in C_c^\infty\)。它们的所有差 \(v-u\) 落在一个远离 \(0\) 的固定紧集中。精确地，
\[
\mathbb E X_a(f)X_a(h)
=a^6\sum_{x,y\in\mathbb Z^3}
f(ax)h(ay)\,g_a(a(y-x)).
\tag{5.1}
\]
在格点上 \(\widetilde g_a=g_a\)，故局部一致收敛及紧支撑 Riemann 求和给
\[
\mathbb E X_{a_m}(f)X_{a_m}(h)
\longrightarrow
\int f(u)h(v)H(v-u)\,du\,dv.
\tag{5.2}
\]
这一识别只需分离测试函数，既没有使用移动到微观尺度的 bump，也没有把点态格点收敛当前提。

与 (R) 比较，得到
\[
\int f(u)h(v)\big[H(v-u)-|v-u|_2^{-\alpha}\big]\,du\,dv=0
\tag{5.3}
\]
对全部这种固定分离探针成立。

固定 \(r\ne0\)。先取分别集中于 \(0\) 和 \(r\)、质量为一且支撑互不相交的光滑非负 bump。对每个固定 bump 宽度，(5.3) 已成立；然后再令该宽度趋零。利用 \(H\) 和 Riesz 核在 \(r\ne0\) 的连续性，得到
\[
H(r)=|r|_2^{-\alpha}.
\tag{5.4}
\]

所以每个可抽出的局部一致子极限相同。若原族在某个远离零的紧集上不一致收敛，取一个误差有固定正下界的序列，再由 Arzelà–Ascoli 抽取并用 (5.4)，即得矛盾。这证明 (1.5) 的全族结论。

注意这里连续性来自已经证明的统一差分界，而非将“核分布相等”直接解释为任意代表的逐点相等。

## 6. 全方向点态渐近和没有精确 Riesz 时的结论

取紧集
\[
K=\{u:|u|_\infty=1\}.
\]
对任意 \(z\ne0\)，令 \(n=|z|_\infty\)、\(a=1/n\)，则 \(az\in K\)。由 (1.5)，
\[
c^2n^\alpha G(z)-|z/n|_2^{-\alpha}\longrightarrow0
\]
在这一整层壳上统一成立。再乘以处于 \([1,3^{\alpha/2}]\) 内的 \(|z/n|_2^\alpha\)，得到 (1.6)。固定归一化常数 \(c\) 被保留，没有重新选择角向或逐尺度振幅。

即使未识别精确 Riesz 核，第一项结论仍有用。若沿某个子序列已有场 law 极限，则 [矩桥接](review-neighbor-moment.md) 给该子序列的二点矩极限。Arzelà–Ascoli 与 (5.1)–(5.2) 说明其离对角二点核有
\[
S_2(u,v)=H(v-u)
\]
的局部 Lipschitz 代表。不同插值子极限给出的连续 \(H\) 必须相同，因为对所有分离探针都代表同一个二点分布；因此沿这个指定 law 子序列的格点二点函数也在远离零的紧集上一致收敛到 \(H\)。

全尺度上界还给 \(0\le H(r)\le C|r|_\infty^{-\alpha}\)。通过单元常值插值或碰撞预算，这个表示扩展为没有额外标量对角质量的完整二点核；该接口亦见 [power-tightness.md](power-tightness.md)。所以这里不以精确 Riesz 形式作为二点离对角连续性的必要前提。

这不保证不同 law 子序列的 \(H\) 相同，也不证明这个未知 \(H\) 具有连续旋转或齐次缩放对称性。

## 7. 稀疏子序列的局部版本

第 2 节的全尺度格点上界不能从任意稀疏子序列插值得到。但是局部一致升级可以沿同一个稀疏序列直接进行。

设只在 \(a_m\downarrow0\) 上有场 law 收敛，或至少每个固定非负紧支撑探针的方差有界。固定 \(0<\delta<R\)，选 \(\rho_R\ge1\) 于 \([-2R,2R]^3\)，并令 \(L_m=\lfloor R/a_m\rfloor\)。同一方差和重叠计数给
\[
\Gamma_{L_m}^2\le C_Ra_m^{\alpha-6},
\qquad
\chi_{L_m}\le C_Ra_m^{\alpha-3}.
\tag{7.1}
\]

若 \(\delta/a_m\le|x|_\infty\le R/a_m\)，MMS 盒内平均比较给
\[
G(x)\le C_{\delta,R}a_m^\alpha.
\]
同样方法用于 \(k=\lfloor |x|_\infty/4\rfloor\)，因为对足够小 \(a_m\)，
\[
\frac{\delta}{8a_m}\le k\le\frac{R}{a_m},
\]
所以
\[
G(ke_1)\le C_{\delta,R}a_m^\alpha.
\tag{7.2}
\]
这里盒内用于求和的小立方体半径至多 \(k/3\)，始终落在 \(\Lambda_{L_m}\) 中。

把 (7.2) 代入无条件差分界 (3.4)，得到
\[
c^2a_m^{-\alpha}|G(x\pm e_i)-G(x)|
\le C_{\delta,R}a_m.
\tag{7.3}
\]
略扩大物理环带以覆盖相邻单元，便得到沿这个序列的局部等度 Lipschitz 性。随后第 5 节按原样识别其局部一致极限。

因此：

- 若同一序列的分离二点极限为 Riesz，就得到同一序列的局部一致点态 Riesz 极限；
- 若只是 law 极限，就得到同一序列的离对角局部 Lipschitz 二点代表和远离原点的局部一致格点二点收敛；这里不单由稀疏序列方差界排除近对角额外质量；
- 没有相邻尺度比控制时，不从这些局部结论推出所有格点距离的统一幂律或 (1.6) 的全尺度渐近。

该序列版本不要求精确 Riesz 上界跨越未受控的尺度间隙，因而不与 [exponent-obstruction.md](exponent-obstruction.md) 的稀疏序列边界冲突。

## 8. 来源、复核重点与未完成事项

已直接读取下列原始论文，而非以搜索摘要为证明：

1. M. Aizenman, H. Duminil-Copin, [arXiv:1912.07973v4](https://arxiv.org/pdf/1912.07973v4)，§5.1 的 MMS 反射、Proposition 5.3 的正谱，以及 Proposition 5.9 证明中的 \(u_k+v_k\) 形式。这里只使用维数无关的格点二点结构。
2. H. Duminil-Copin, R. Panis, [arXiv:2404.05700v2](https://arxiv.org/pdf/2404.05700v2)，式 (1.17) 及脚注 4。第 3.3 节将其规定的几何逐项匹配；第 3.4 节另用明确正的格点谱独立校验所用差分界。

本单元的方差至二点幂上界已有完整证明，其归属和接口见 [exponent-obstruction.md](exponent-obstruction.md) 与 [power-tightness.md](power-tightness.md)。本稿的增量在于：把 MMS 的具体对角反射接到标量差分界，补上任意方向及坐标超平面附近的控制，再用分离探针识别连续子极限。

没有添加数值拟合或镜像测试。需要独立复核的核心是 (3.1)–(3.4) 的反射面与边界坐标情形、正谱究竟作用于哪一个序列、以及先取格距子极限再缩小固定连续 bump 的顺序。

本稿没有证明任何 \(S_n\)（\(n\ge3\)）的离对角连续性或光滑性，没有证明格点二点差商的点态极限，也没有从统一 Lipschitz 性声称 \(C^\infty\) 正则性。正确固定幂场极限及其精确 Riesz 二点形式，仍然是原题待解决的实质输入。
