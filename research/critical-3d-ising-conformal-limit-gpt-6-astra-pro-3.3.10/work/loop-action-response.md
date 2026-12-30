# 有向环流到双线性剪切：真实耦合路径与非线性边界反项

日期：2026-10-09。第三批分支：/root/exchange_stress。上一批固定来源为
[dcf15c5](https://github.com/TheorySwampland/ising-model/commit/dcf15c53ab9b5da2c509c1e71ac56d37c896b5ef)。
已重新完整阅读 ENTRY、两个输入文件和 root AGENTS；没有读取 AGENTS2 或修改其他 unit。

本文给出一个明确的双自旋剪切候选，以及它与实际 plaquette 响应之间的唯一剩余函数：
完整密度比减去对数密度比。其有限应变恒等式准确成立。
同时证明在实际原 Gibbs 态中，该非线性余项有严格非零的外壳条件投影；
相应补偿必含至少四次自旋成分，不能只靠外壳双自旋耦合完成。
这没有证明余项在固定宏观自旋源下不消失，也没有构造满足 Ward 的应力。

## 1. 固定约定与真实铁磁路径

采用 Gibbs 权 \(e^{K(\sigma)}\)，其中
\(K=\beta\sum_{\{u,v\}:u\sim v}\sigma_u\sigma_v\)，\(\beta>0\) 有限。
在足够大自由盒的内部取 \(ij\) 平面 plaquette
\[
p_0=x,\quad p_1=x+e_i,\quad
p_2=x+e_i+e_j,\quad p_3=x+e_j.
\]
令 \(\pi:p_k\mapsto p_{k+1}\)，\(T_\pi\) 把旧自旋移到新顶点：
\((T_\pi\sigma)_{p_k}=\sigma_{p_{k-1}}\)，下标模四。
定义
\[
\Delta_p^+=K(T_\pi^{-1}\sigma)-K(\sigma),\quad
\Delta_p^-=K(T_\pi\sigma)-K(\sigma),\quad
S_p=e^{\Delta_p^+}-e^{\Delta_p^-},\quad
D_p=\Delta_p^+-\Delta_p^- .
\tag{L1}
\]
所以 \(S_p\) 的符号与上一批 [交换主稿](exchange-stress.md) 完全相同。

给定 core 四点以外的全部自旋，写
\[
A_k=\sum_{\substack{y\sim p_k\\y\notin\{p_0,p_1,p_2,p_3\}}}\sigma_y .
\]
四个外场各取 \(\{-4,-2,0,2,4\}\)，对应四组互不重合、每组四个的外壳自旋。
内部四条边被循环整体保持，故
\[
\Delta_p^\pm
=\beta\sum_{k=0}^3 A_k(\sigma_{p_{k\pm1}}-\sigma_{p_k}),\qquad
D_p=\beta\sum_k A_k(\sigma_{p_{k+1}}-\sigma_{p_{k-1}}).
\tag{L2}
\]

两条路径
\[
K_{s,\pm}=K+s\Delta_p^\pm,\qquad 0\le s\le1,
\tag{L3}
\]
都是实际 pairwise ferromagnetic Ising 模型：原外部键以系数 \(1-s\) 保留，
相应重连键以系数 \(s\) 加入，内部和未受影响的键不变。
重连键的图坐标 \(\ell^1\) 长度至多二；这里不声称中间图仍为最近邻立方图。
带符号的 \(D_p\) 是两条合法单侧铁磁路径切向量之差，
不把这个差本身称为一个在零耦合边上允许负率的铁磁路径。

令 \(\mu_{s,\pm}=e^{s\Delta_p^\pm}\mu/
\langle e^{s\Delta_p^\pm}\rangle_\mu\)。由于 \(|\Delta_p^\pm|\le32\beta\)，
这些局域倾斜可先在有限自由盒构造，再在固定 \(s\) 下由有界密度通过题面自由极限。
在固定网格上，Schwartz 自旋和绝对收敛，所有下列源恒等式也可由有限源截断传递。
参数微分仅涉及有界局域函数，故在固定网格上无隐藏的微分/体积极限交换。

准确的能量响应积分为
\[
\boxed{\quad
\langle S_p F\rangle_\mu
=\int_0^1\operatorname{Cov}_{\mu_{s,+}}(F,\Delta_p^+)\,ds
-\int_0^1\operatorname{Cov}_{\mu_{s,-}}(F,\Delta_p^-)\,ds .
\quad}
\tag{L4}
\]
它来自分别微分 \(\langle F\rangle_{\mu_{s,\pm}}\)；
端点 law 是 \(T_{\pi^{\pm1}}\) 对原 law 的推前。
原自由态的反射对称性还给 \(\langle D_p\rangle_\mu=0\)。
因此 \(D_p\) 正是两条零参数、已中心化概率切向量之差。
(L4) 的中间态不能未经估计换成 \(\mu\)。

## 2. 中间外壳边缘确实改变

条件配分函数记作
\[
Z_0(A)=\sum_{\sigma_0,\ldots,\sigma_3=\pm1}
\exp\left\{\beta\sum_k\sigma_k\sigma_{k+1}
+\beta\sum_k A_k\sigma_k\right\},\qquad
z_{s,\pm}(A)=\frac{Z_{s,\pm}(A)}{Z_0(A)} .
\tag{L5}
\]
\(Z_{s,\pm}\) 使用 (L3) 的同一条件能量。
例如正向路径的场系数是
\((1-s)A_k+sA_{k-1}\)。循环换元给
\[
z_{0,\pm}=z_{1,\pm}=1.
\tag{L6}
\]
但是中间 \(z_{s,\pm}\) 一般不等于一。实际外壳及其余外部自旋的边缘满足
\[
\frac{d\mu_{s,\pm}^{\,\mathrm{out}}}{d\mu^{\mathrm{out}}}
=\frac{z_{s,\pm}(A)}
{\mathbb E_\mu z_{s,\pm}(A)} .
\tag{L7}
\]
所以端点保留外壳，并不意味着整条 pairwise 插值保留外壳。

若希望保持 (L3) 的 core 条件插值同时固定外壳边缘，唯一的外壳作用反项，
模一个仅依赖 \(s\) 的常数，是
\[
B_{s,\pm}(A)=-\log z_{s,\pm}(A).
\tag{L8}
\]
它给出的条件归一化密度
\(\widehat R_{s,\pm}=e^{s\Delta_p^\pm}/z_{s,\pm}(A)\)
确实逐个外壳保持条件总质量一，但 (L8) 一般是多自旋作用。
本文没有把加上它后的 law 称为 pairwise ferromagnetic 模型。

更显式地，令
\[
C_\pm(A)=
\mathbb E_\mu[\Delta_p^\pm\mid \sigma_{\mathrm{out}}],
\qquad
C(A)=C_+(A)-C_-(A)=
\mathbb E_\mu[D_p\mid\sigma_{\mathrm{out}}].
\tag{L9}
\]
则 \(\partial_s\log z_{s,\pm}|_{s=0}=C_\pm(A)\)。
下一节证明 \(C\) 不为零，且不能是外壳双自旋多项式。

## 3. 一个在实际 \(\beta_c\) 态中严格非零的外壳投影

写
\[
q=A_0-A_2,\qquad r=A_1-A_3 .
\]
由 (L2)，
\(D_p=\beta[q(\sigma_1-\sigma_3)-r(\sigma_0-\sigma_2)]\)。
当 \(\sigma_0=-\sigma_2\) 时，内部四边能量
\(\beta(\sigma_0+\sigma_2)(\sigma_1+\sigma_3)\) 消失。
分别对两个相反自旋纤维求和，得到
\[
\begin{split}
\sum_\sigma(\sigma_0-\sigma_2)e^{K_{\rm core}}
&=16\sinh(\beta q)\cosh(\beta A_1)\cosh(\beta A_3),\\
\sum_\sigma(\sigma_1-\sigma_3)e^{K_{\rm core}}
&=16\sinh(\beta r)\cosh(\beta A_0)\cosh(\beta A_2).
\end{split}
\]
因此
\[
\boxed{\quad
C(A)=\frac{16\beta}{Z_0(A)}
\left[
q\sinh(\beta r)\cosh(\beta A_0)\cosh(\beta A_2)
-r\sinh(\beta q)\cosh(\beta A_1)\cosh(\beta A_3)
\right].
\quad}
\tag{L10}
\]

取可实现的外场 \(A=(4,2,0,0)\)，令 \(u=e^{2\beta}>1\)。
十六个内自旋的直接求和，或上式及条件配分函数，给
\[
\boxed{\quad
\kappa_\beta:=C(4,2,0,0)
=\frac{8\beta(u-u^{-1})^3}
{4u^{-3}+5u^{-1}+3u+3u^3+u^5}>0 .
\quad}
\tag{L11}
\]
在核验参数 \(u=2\) 时，\(\kappa_\beta/\beta=27/65\)；
但 (L11) 的严格正性对所有 \(\beta>0\) 成立，特别包括实际 \(\beta_c\)。

另一方面，RN 换元对给定外壳准确保持条件质量：
\(\mathbb E[S_p\mid\sigma_{\mathrm{out}}]=0\)。
因此非线性余项 \(N_p=S_p-D_p\) 满足
\[
\mathbb E[N_p\mid\sigma_{\mathrm{out}}]=-C(A).
\tag{L12}
\]
选定十六个外壳自旋的一个具体符号配置，实现 (L11) 的外场。
原最近邻模型的有限能量界给这个事件 \(\mathcal E\) 的概率至少
\[
p_\beta^{16},\qquad p_\beta=(1+e^{12\beta})^{-1}.
\]
它不依赖体积或任何临界混合估计。于是实际自由态中
\[
\boxed{
\|N_p\|_2\ge\kappa_\beta p_\beta^8,\qquad
|\langle N_p\mathbf1_{\mathcal E}\rangle|
\ge\kappa_\beta p_\beta^{16}.
}
\tag{L13}
\]
把外壳指示函数展开成 Walsh 单项式，系数绝对值和为一，
可知至少有一个外壳偶自旋单项式与 \(N_p\) 的配对非零，
绝对值至少为右侧同一常数；奇单项式由全局自旋反转对称性配对为零。

这是原模型上的局域下界，足以排除逐配置小量、普通局域 L2 小量，
以及把 \(N_p\) 当作对外壳自动为零的 core DLR 接触。
这里外壳距 core 只有若干格距；(L13) **不**是固定宏观分离源的下界，
不能据此断言后文归一化和的宏观混合插入不消失。

### 3.1 反项至少含四次自旋，不能仅调外壳 pair couplings

\(C(A)\) 在四个场群的循环置换下不变，在反射 \(k\mapsto-k\) 下变号，
在 \(A\mapsto-A\) 下不变。它还对每组四个外壳自旋的任意内部置换不变，
因为仅依赖组和 \(A_k\)。

假设它是任意外壳双自旋加常数的函数。对组内置换平均、再用全局偶性，
它必须是常数、\(A_k^2\) 和 \(A_kA_l\) 的线性组合。
进一步循环平均后，只剩
\[
1,\qquad \sum_k A_k^2,\qquad
\sum_kA_kA_{k+1},\qquad A_0A_2+A_1A_3 .
\tag{L14}
\]
这些全都反射偶，不能等于反射奇而由 (L11) 非零的 \(C\)。
因此 \(C\) 的外壳 Walsh 展开必有偶数次、至少四次的非零项。
这是所有外壳配置上的代数命题；实际有限能量保证也不能只在原态的零概率例外上逃避它。

如果正向 (L8) 在零参数的导数只有 pair couplings，
反射后的负向导数也会只有 pair couplings，
二者之差就会把 \(-C\) 写成 (L14) 类型，矛盾。
故给定凸插值的外壳固定反项，在任一方向上都不能仅为外壳双线性作用。
该结论允许多自旋补偿，也不排除改变 core 条件路径后的其他构造；
它没有声称所有可能的 pairwise 重网格化均不可能。

## 4. 真实能量切向量给出一个明确的双线性剪切候选

固定 \(h\in C_c^\infty(\mathbb R^3)\)，写
\[
h_x=h\!\left(a(x+(e_i+e_j)/2)\right).
\]
定义有向边流
\[
J_i(x)=h_x-h_{x-e_j},\quad
J_j(x)=-h_x+h_{x-e_i},\quad J_l(x)=0\quad(l\ne i,j).
\tag{L15}
\]
它准确满足 \(\sum_l[J_l(x)-J_l(x-e_l)]=0\)。
令 \(\mathsf A_h\) 为反对称最近邻矩阵，
\((\mathsf A_h)_{x,x+e_l}=J_l(x)\)，反向取负。
令 \(\mathsf N\) 为完整三维最近邻邻接矩阵。所有涉及 \(\mathsf A_h\) 的和有限。
外部能量公式 (L2) 直接给
\[
\sum_xh_xD_x
=\beta(\mathsf N\sigma)^{\mathsf T}\mathsf A_h\sigma
=\frac{\beta}{2}\sigma^{\mathsf T}
[\mathsf N,\mathsf A_h]\sigma .
\tag{L16}
\]
这确实来自 (L3) 两条真实耦合路径的线性切向量，而非连续自旋作用量假设。

以下 stress-like 张量是明确的有界双线性格点量：
\[
\boxed{
\begin{aligned}
Q^0_{ll}(x)&=\frac{\beta}{2}
[1-\sigma_{x-e_l}\sigma_{x+e_l}],\\
Q^0_{kl}\!\left(x+\frac{e_k+e_l}{2}\right)
&=\frac{\beta}{2}
[\sigma_{x+e_k}\sigma_{x+e_l}
-\sigma_x\sigma_{x+e_k+e_l}],\qquad k<l,\\
Q^0_{lk}&=Q^0_{kl}.
\end{aligned}}
\tag{L17}
\]
对角量放在顶点，非对角量放在相应 plaquette 中心；
实际自旋依赖物理半径至多 \(a\)。定义 \(T_a^0(k)\) 时，
对角测试在 \(ax\)，非对角测试在真实 plaquette 中心，
并按完整 \(k,l\) 张量收缩，因此非对角对称分量出现两次。
这里没有把半格位置未经估计挪回同一顶点。

相容的离散对称应变是
\[
\begin{aligned}
e^a_{ll}[h](ax)
&=\frac{J_l(x)-J_l(x-e_l)}{a^2},\\
e^a_{kl}[h]\!\left(a(x+(e_k+e_l)/2)\right)
&=\frac{
J_l(x+e_k)-J_l(x)+J_k(x+e_l)-J_k(x)}
{2a^2},\qquad k<l .
\end{aligned}
\tag{L18}
\]
迹在每个顶点准确为零。

令 \(\mathcal D_a(h)=(2a^2)^{-1}\sum_xh_xD_x\)。
由 (L16) 或直接按相距二步的自旋对合并，
\[
\boxed{\qquad \mathcal D_a(h)+T_a^0(e^a[h])=0
\quad\text{逐配置成立。}\qquad}
\tag{L19}
\]
为核对因子，\([\mathsf N,\mathsf A_h]\) 的 \(x,x+2e_l\) 系数是
\(J_l(x+e_l)-J_l(x)\)；同一 \(kl\) plaquette 的两条对角线系数相反，
正对角系数是 (L18) 分子的和。矩阵二次型把无向自旋对计两次。
对角矩阵元为流的散度而为零，(L17) 的常数也因应变迹为零而准确消失。
这分别固定了 (L17) 的 \(\beta/2\)、(L18) 的非对角 \(1/2\) 及 (L19) 的负号。

### 4.1 连续测试的一致性及已支付预算

设 \(v_h=(\partial_jh)e_i-(\partial_i h)e_j\)，
\(e(v)_{kl}=(\partial_kv_l+\partial_lv_k)/2\)。
中央混合差分给
\[
e^a[h]=e(v_h)+O_{\mathcal S}(a^2)
\tag{L20}
\]
于各分量的真实位置；对二次 \(h\) 所在完整 stencil，误差准确为零。
特别地，局部刚体旋转的反对称梯度不给这项裸能量应变。

这里不能仅由 (L20) 删除未归一化的体积和。
令 \(G(z)=\langle\sigma_0\sigma_z\rangle_{\beta_c}^{\mathrm f}\)，
\(\mathcal B(R)=\sum_{|z|\le R}G(z)^2\)。
本 unit 第一批已核对的四自旋协方差界，对所有有限距离 bilinear 的平移均适用；
对 \(O(a^2)\) 系数作两次求和给
\[
\boxed{\quad
\|T_a^0(e^a[h])-T_a^0(e(v_h))\|_2
\le C_h\sqrt{a\,\mathcal B(C_h/a)} .
\quad}
\tag{L21}
\]
均值准确为零：原自由态的三个对角均值相等，两个测试都无迹，
而非对角 plaquette 的两条对角线由反射具有相同均值。
协方差的绝对值由两个平移的 \(G\) 乘积控制，Cauchy–Schwarz 后的相对点和
正是 \(\mathcal B\)；平方系数 \(a^4\) 乘第一个体积和 \(a^{-3}\) 给前面的 \(a\)。

(L21) 保留本分支最初采用的绝对协方差预算，作为历史路径。一个正 bump 的目标归一化二阶矩前提若成立，
第一批 [bubble 转移](bubble-from-spin-normalization.md) 给其趋零，
甚至任意稀疏网格上的上界 \(C a^{5/4}/\sqrt{|b_a|}\)。
再用同一个 bump 供应的固定 Schwartz 矩，(L21) 可与任何固定源乘积配对。
普通三维红外端点在这一绝对值求和方法中只保证右边有界；
这个旧方法的不足已由下述有符号方差论证绕过，不再是当前应变替换步骤的缺口。

本批 [diagonal-shear-variance](diagonal-shear-variance.md) (D11) 已在实际临界自由态中证明，
对角系数逐顶点无迹、非对角系数取真实中心的任意有限 signed tensor \(E\) 满足
\[
\|T^0(E)\|_2^2\le C\sum_x\left[
\sum_l|E_{ll}(x)|^2+
2\sum_{k<l}|E_{kl}(x+(e_k+e_l)/2)|^2\right].
\]
该结论由两个整数对角 site 反射下的 \(Z_{ij}(x)
=\sigma_{x-e_i}\sigma_{x+e_i}-\sigma_{x-e_j}\sigma_{x+e_j}\) 普通有符号方差界，
结合本批 plaquette shear 的普通方差界获得；不是把多种 OS 形式相乘。
几何由 root 提出，证明由 reflection_stress 完成；
另有 [独立复核](review-diagonal-shear-variance.md) 核对完整 (D1)–(D12)。

在这里 \(E=\delta E_a=e^a[h]-e(v_h)\) 满足这个逐点迹条件：
(L18) 的迹是准确的离散 \(\operatorname{div}J=0\)，
连续迹是 \(\operatorname{div}v_h=0\)，两者都在同一顶点取值。
每个非对角误差仍留在自己的真实 plaquette 中心，没有位置迁移。
由 (L20) 及固定扩大紧集内 \(O(a^{-3})\) 个格点，
\(\sum_x|\delta E_a|^2\le C_h a^4a^{-3}\)。因此现在无条件得到
\[
\boxed{\quad
\|T_a^0(e^a[h])-T_a^0(e(v_h))\|_{L^2(\mu_c)}
\le C_h\sqrt a .
\quad}
\tag{L21a}
\]
(L21a) 不要求 spin normalization、one-bump bound 或 bubble 小量。
对一般外部变量只能写成
\(C_h\sqrt a\,\|F_a\|_2\) 的配对界；固定归一化场乘积的统一混合常数仍需矩前提 M。

### 4.2 与本批独立 shear 估计对齐

[shear-spectral-estimate](shear-spectral-estimate.md) 所研究的真实 observable 是
\[
Q_{kl}(x)=\sigma_x\sigma_{x+e_k+e_l}
-\sigma_{x+e_k}\sigma_{x+e_l}.
\]
因此在相同 plaquette 中心准确有
\[
Q^0_{kl}=-\frac{\beta}{2}Q_{kl}\qquad(k<l).
\tag{L22}
\]
其 signed variance 和法向 \(e_k,e_l\) 的 OS Dirichlet 估计，
在已列明的前提和复核范围内可乘常数 \(\beta^2/4\) 后用于本候选的非对角部分。
这里的 OS 结论没有覆盖本候选的对角部分，也没有得到指定 \(Q_{kl}\) 的第三法向 Dirichlet 界。
对角无迹部分的普通方差现由上一节引用的 (D2)、(D11) 补足，不能自动提升为 OS Dirichlet 界。
本稿 (L19)–(L21) 不依赖新增谱结论；加强的 (L21a) 使用的是其普通有符号方差部分，
没有使用接触乘子消失或 OS Dirichlet 部分。后者的 [独立审查](review-shear-spectral-estimate.md) 另行保存。

## 5. 这个具体候选剩下的正是完整非线性 RN 余项

定义
\[
\mathcal A_a(h)=\frac1{2a^2}\sum_xh_xS_x,\qquad
\mathcal N_a(h)=\frac1{2a^2}\sum_xh_x
\bigl[e^{\Delta_x^+}-e^{\Delta_x^-}
-(\Delta_x^+-\Delta_x^-)\bigr].
\tag{L23}
\]
由 (L19)，不需要概率估计便有
\[
\boxed{\qquad
\mathcal A_a(h)+T_a^0(e^a[h])=\mathcal N_a(h).
\qquad}
\tag{L24}
\]
这次 \(Q^0\) 和右侧函数均已明确，不是把一个未知应力的 Ward 左边重新命名。

在上一批的连续 Schwartz 矩半范数条件下，任意固定重叠源乘积
\(F_a=\prod_r\Psi_a(f_r)\) 已满足
\(\langle[\mathcal A_a(h)+\mathcal P_a(v_h)]F_a\rangle
=O(a^2+b_a^2a^{-3})\)。
结合无条件的应变一致性 (L21a)，并用上述矩条件供应 \(\sup_a\|F_a\|_2<\infty\)，
\[
\begin{split}
\left\langle[\mathcal P_a(v_h)-T_a^0(e(v_h))]F_a\right\rangle
={}&-\langle\mathcal N_a(h)F_a\rangle\\
&+O\!\left(
a^2+b_a^2a^{-3}+\sqrt a
\right).
\end{split}
\tag{L25}
\]
此处 \(T_a^0\) 仍用 (L17) 的真实分量位置；
若要与另一个统一顶点的离散应力散度逐项比较，还需相应测试位移的控制。

对这个 bare 候选，新的明确动力学义务是
\(\langle\mathcal N_a(h)F_a\rangle\to0\)，
或者识别其不消失部分并给出明确的候选重整化。
(L13) 说明局部归一化前的余项没有普通小量，也不是纯 core 接触；
它不能代替这项宏观混合估计的正面或负面证明。
若将 (L4) 作为后续工具，必须保留整个实际缺陷态路径；
若固定外壳，则须保留 (L8) 的真实多自旋反项。
两者都是与已知函数连接的可接续任务，不应再无证据线性化指数。

## 6. 核验与来源范围

新有限核验见 [loop_action_response.py](../check/loop_action_response.py)
及 [结果](../check/loop_action_response.json)。
它只检查新增的条件投影、对称类型、配分函数与 bilinear 应变因子，
没有重跑上一批 RN/Ward 枚举，也不检验临界指数或连续 Ward 消失。
所有 \(\beta>0\) 的非零性由 (L10)–(L11) 的解析公式承担。

本文有限 Ising、条件配分函数、变量换元和群对称论证全部自足。
使用的既有输入是本 unit 第一批 bilinear covariance/bubble 历史预算和 Schwartz 矩传递，
第二批环流/平移源匹配，以及本批实际无迹 tensor 的有符号方差 (D11)。
其完整来源、假设和独立复核保留在所链接主稿；(L21a) 无条件，(L25) 仍以 M 为前提。
本批 root 另行研究稠密分离循环的全局 Gibbs 信息距离与平滑场差，
其定理不作为本文边界反项或应变恒等式的前提，也不在此重复证明。
