# 同题研究进展的独立复核

日期：2026-10-07。第七自然批次。其他 unit 只读、地位平等。本文筛选并复核外部研究记录，不把其状态标签或自评作为数学前提。完整三维临界 Ising 题面仍未解决。

## 1. 固定来源与采用范围

仓库为 TheorySwampland/ising-model。本次通过 GitHub plugin 读取完整树，固定检查点

\[
\texttt{d61b33ea525c15c8392e678a069a67374d2029d7}.
\]

树含 1987 项且未截断。与本 unit 先前实际复核邻居时的检查点

\[
\texttt{9a6f54e80dde7256554c160575daefc5797b2065}
\]

比较，其他 research unit 有 51 个新增或内容改变的文件：3.3.4 有 32 个，后缀 -2 的 unit 有 14 个，3.3.1 有 5 个。3.3.2、3.3.3 及无后缀原 unit 在这两个固定快照间没有 blob 改变。这只说明本次差分范围，不推断其后续活动或研究价值。

先读上述三个变化 unit 的 README，再读 3.3.4 与 -2 的 output/status，以及 3.3.1 唯一新主稿。按原始目标筛选后，完整重建两项可用的数学增量：

1. 实际原生坐标与对角反射给出的二点核 \(C^\infty\) 升级。此处进一步接到本 unit 已有的稀疏 law 子序列接口，因而不额外要求全尺度幂上界。
2. 任意真实降耦合及减非负源的第四缺陷单侧相对保持。它保留既有缺陷，尚未制造宏观正缺陷。

另直接核验一个三行有限块 DLR 商恒等式，作为边界预测与应力修正路线的限制。没有把其余筛选记录作为已批准的完整证明依赖。

下表的路径均相对仓库根，ref 均为上述 d61b33ea 检查点。

| 来源路径 | Git blob SHA | 本次检查范围 |
| --- | --- | --- |
| research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/tangent-constraint.md | 895db6a7534b8cf2d905f2a48ba454969a0796b2 | 完整读取；独立重建 §2–4 的反射、全阶差分、光滑性和正核二择一。§5–7 的等价条件、条件指数及 Gaussian 例仅作方向筛选，未整体采用。 |
| research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/review-tangent-constraint.md | ad31251a52f0355fa60bcdd753a8dee74cdb09ce | 与原稿逐项交叉检查；§9.1 的四点层位移秩缺口交给本批高阶研究分支独立处理。 |
| research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/magnetic-resolvent-defect-persistence.md | b4f2d23e84d25ab57415459d223c74e995b8860c | 完整读取；批准 §1–2 的确定弱化定理及其仅用均值预算的随机弱化推论。较长 current 历史和临界小孔结论保留其未另核的前置依赖。 |
| research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/review-magnetic-resolvent-defect-persistence.md | d6c7cbd3023f6231d26710c99501aded7d77c3a4 | 原文件明确是 self-review；只作校对，不冒充此处的独立核验。 |
| research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/input/sources/magnetic-resolvent-defect-persistence.json | fe0d5b9d10413f123088b2d9492033dbac07f99d | 确定一级来源、源点权重和旧删除依赖；回到原始论文核对 Lee–Yang 与 GKS 的范围。 |
| research/critical-3d-ising-conformal-limit-2/msg/auxiliary-reflection-response.md | d25a0eda7c7fe285df7043f446b7a3c75ad6df96 | 完整读取 interior conditional update 补节并独立重建式 (21)–(24) 的有限块商恒等式；其余辅助场、plane-site 两种符号构造未在此重复认证。 |

## 2. 两个原生反射确实产生正收缩谱

固定题面的各向同性最近邻临界自由态，
\[
G(x)=\mathbb E(\sigma_0\sigma_x).
\]
采用单位坐标法向 \(v=e_i\)，或对角法向
\[
v=e_i+\varepsilon e_j,\qquad i\ne j,\quad \varepsilon=\pm1.
\]
对角情形令 \(B_b=\{x:x\cdot v=b\}\)。因 \(|v|^2=2\)，关于 \(B_b\) 的反射是
\[
\theta_bx=x+(b-x\cdot v)v.
\tag{2.1}
\]
它保持整数格点及最近邻边。平移 \(v\) 使层号增加二，不能记为增加一。

在关于 \(B_b\) 对称的有限自由图中，最近邻边不能从严格正侧直接连接严格负侧。给定 \(B_b\) 自旋后，两个侧的条件律独立且互为反射。因此闭正侧局部函数满足
\[
\mathbb E(F\,\theta_bF)
=\mathbb E\!\left[\mathbb E(F\mid\sigma_{B_b})^2\right]\ge0.
\tag{2.2}
\]
对每个固定 \(b\) 可取对称有限自由域穷尽格点；有限偶自旋矩由 GKS 加边单调性取到同一个指定自由态，奇矩恒零。故 (2.2) 传到该态。这里只传递有限个局部矩，没有把增长的边界条件 sigma 代数换极限。

坐标法向需要 \(x_i=0\) 和 \(x_i=-1/2\)。前者同上；后者的跨面边因子逐条展开为
\[
e^{K\sigma_x\sigma_{\theta x}}
=\cosh K\,[1+\tanh K\,\sigma_x\sigma_{\theta x}],
\]
展开后的每一项是非负系数乘两侧相同的平方，故有反射正性。

对有限支持实系数 \(A=\sum_{y\in B_0}a_y\sigma_y\)，设
\[
q_n=\mathbb E(A\,\tau_{nv}A),\qquad n\ge0.
\]
普通 Cauchy–Schwarz 给 \(|q_n|\le q_0\)。\(B_0\) 的反射给正 Hankel 型 \(q_{r+s}\)；对角 \(B_{-1}\) 满足
\[
\theta_{-1}\tau_{rv}A=\tau_{-(r+1)v}A,
\]
故给 shifted Hankel 型 \(q_{r+s+1}\)。坐标 \(x_i=-1/2\) 给同一指标。两个正型都在合法的闭半侧上应用。

在多项式上置 \(\langle t^r,t^s\rangle=q_{r+s}\)。对固定多项式 \(p\)，数列
\[
a_n=\|t^np\|^2
\]
非负有界，且 Cauchy–Schwarz 给
\[
a_{n+1}^2\le a_na_{n+2}.
\tag{2.3}
\]
若 \(a_0=0\)，则 \(a_1=0\)；若 \(a_1>a_0>0\)，连续比值不减，导致几何增长，与有界矛盾。因此乘法 \(Tp=tp\) 为收缩且保持零空间。其有界对称延拓自伴，shifted Hankel 型给 \(T\ge0\)，于是 \(0\le T\le I\)。对常数向量的谱测度得到
\[
q_n=\int_{[0,1]}\lambda^n\,d\nu_A(\lambda),\qquad \nu_A\ge0.
\tag{2.4}
\]

这段证明自含地解决了对角步长、shifted 正型、零空间良定义和收缩性。没有借用一个未经定义的对角 transfer matrix。

## 3. 完整正 smear 给全阶二点差分

固定 \(y\cdot v=0\)，置
\[
u_n=G(nv),\qquad w_n=G(nv)+G(nv+y).
\]
\(A=\sigma_0\) 给 \(u_n\) 的正谱；对 \(A=\sigma_0+\sigma_y\)，反射不变与整体反演给
\[
q_n=2G(nv)+G(nv+y)+G(nv-y)=2w_n,
\tag{3.1}
\]
因此 \(w_n\) 也有正谱。\(y=0\) 时仍准确成立。单独的 \(G(nv+y)\) 没有被宣布为正谱。

另由 GKS 和反射 Cauchy–Schwarz，
\[
0\le G(nv+y)\le G(nv)=u_n.
\tag{3.2}
\]
对角法向这里用 \(B_{-n}\)，把层 \(B_0\) 送到 \(B_0-nv\)；两个范数平方均为 \(G(nv)\)。坐标法向用 \(x_i=-n/2\)，按 \(n\) 奇偶分别为穿点或中键反射，均已证明。

若 \(b_n=\int\lambda^n\,d\nu\) 有正谱，令 \(k=\lfloor n/2\rfloor\)，则对 \(n\ge2,m\ge1,M\ge1\)，
\[
\begin{aligned}
|\Delta_M^m b_n|
&=\int\lambda^n(1-\lambda^M)^m\,d\nu\\
&\le m!(2M/n)^m b_k.
\end{aligned}
\tag{3.3}
\]
确切计算是令 \(\lambda=e^{-s}\)，使用
\[
1-e^{-Ms}\le Ms,\qquad
\sup_{s\ge0}s^m e^{-(n-k)s}
=[m/(e(n-k))]^m\le m!/(n-k)^m.
\]
\(\lambda=0\) 的原子在 \(n\ge2\) 时不贡献。将 (3.3) 分别用于 \(w,u\)，再用 \(w_k\le2u_k\)，得到
\[
\boxed{
|\Delta_{Mv}^mG(nv+y)|
\le3m!(2M/n)^mG(\lfloor n/2\rfloor v).
}
\tag{3.4}
\]
常数三来自合法正谱的差，不涉及有符号第四累积量的 Wick 支配。此式是实际无限临界格点上的无条件有限差分不等式。

## 4. 本 unit 的直接推论：任意已有 law 子序列的离零二点核光滑

设原题固定幂场
\[
X_a(f)=c\,a^{3-\alpha/2}\sum_x\sigma_xf(ax),
\qquad 0<\alpha<3,\quad c>0,
\]
仅沿一个指定序列 \(a_j\downarrow0\) 有实际 \(\mathcal S'\) law 极限 \(X\)。不要求序列比例有界，不要求其他格距紧，不假定 Riesz 核。

本 unit 的 [two-point-upgrade.md](two-point-upgrade.md) §7 已证明：沿这个相同序列，标准插值
\[
g_j(a_jx)=c^2a_j^{-\alpha}G(x)
\]
在每个离零紧集上局部一致收敛于二点核的局部 Lipschitz 代表 \(H\)。此外，每个固定 \(0<r<R\) 有
\[
c^2a_j^{-\alpha}G(ne_i)\le C_{r,R},
\qquad r/a_j\le n\le R/a_j.
\tag{4.1}
\]
这只用固定正探针的二阶矩预算及 MMS 盒平均。law 收敛自动传递该预算，依据是本 unit 已复核的正探针矩桥接。

**推论。** 不增加子序列选择，
\[
\boxed{H\in C^\infty(\mathbb R^3\setminus\{0\}).}
\tag{4.2}
\]

证明如下。固定一个原生法向 \(v\) 及相对紧开集 \(U\)，在 \(U\) 上 \(x\cdot v\ge r>0\)。对角情形为每个 \(x\in U\) 选择格点 \(z_j\)，使
\[
a_jz_j\to x,\qquad z_j\cdot v\in2\mathbb Z.
\]
选择这个偶截面只需改变固定个格距。于是
\[
z_j=n_jv+y_j,\quad y_j\cdot v=0,\quad
n_j=(z_j\cdot v)/2.
\]
坐标情形无奇偶限制，取 \(n_j=z_j\cdot v\)。\(a_jn_j\) 在一个固定正紧区间内。

对固定 \(h>0\) 令 \(M_j=\max\{1,\lfloor h/a_j\rfloor\}\)。MMS 给
\[
G(\lfloor n_j/2\rfloor v)
\le G(\lfloor n_j/2\rfloor e_i);
\]
结合 (4.1) 和 (3.4)，
\[
c^2a_j^{-\alpha}
|\Delta_{M_jv}^mG(z_j)|
\le A_Um!\,[B_U(a_jM_j)]^m.
\tag{4.3}
\]
\(A_U,B_U\) 不依赖 \(j,m,h\)。先固定 \(m,h\) 取 \(j\to\infty\)：有限个差分终点仍离零，局部一致收敛消去所有舍入误差，得到
\[
|\Delta_{hv}^mH(x)|\le A_Um!(B_Uh)^m.
\tag{4.4}
\]
再乘紧支撑光滑测试、作分布分部求和并令 \(h\downarrow0\)，有
\[
\|D_v^mH\|_{L^\infty(U)}\le A_Um!B_U^m.
\tag{4.5}
\]
可以限制 \(h\) 足够小以容纳测试平移；常数不随这次差商极限改变。

固定 \(x_0\ne0\)，经立方对称可设 \(x_{0,1}=\|x_0\|_\infty>0\)。取
\[
v_1=e_1,\quad
v_2=e_1+\operatorname{sgn}_*(x_{0,2})e_2,\quad
v_3=e_1+\operatorname{sgn}_*(x_{0,3})e_3,
\tag{4.6}
\]
其中零坐标的符号任选。它们线性独立，且三个投影在 \(x_0\) 邻域都有共同正下界。以这三个向量为坐标基后，所有纯偏导数各阶属于局部 \(L^\infty\)。取光滑截断 \(\zeta\) 支持于该邻域；Leibniz 公式只涉及较低同向纯导数，故
\[
\partial_i^m(\zeta H)\in L^2\quad(i=1,2,3;\ m\ge0).
\]
Plancherel 及
\[
(1+|\xi|^2)^m\le C_m(1+\sum_i|\xi_i|^{2m})
\]
给 \(\zeta H\in H^m\) 对所有 \(m\)。局部 Sobolev 嵌入遂给全部混合连续导数，证明 (4.2)。

**量词和接触。** 本推论不把稀疏尺度补成全尺度幂律。仅有 law 子序列时，离零核结论不排除额外原点质量。若另有本 unit 的全尺度输入
\[
G(x)\le C_G(1+|x|_\infty)^{-\alpha},
\tag{P}
\]
则 [power-tightness.md](power-tightness.md) 的已有碰撞预算排除二点接触，光滑 \(H\) 便给完整二点分布的离对角代表。推论没有证明不同 law 子序列的核相同，没有证明旋转或齐次性，也不声称格点多线性插值本身的高阶经典导数收敛。

同一机制也保留 peer 的实际块方差规范版本。若
\[
\Psi_L(f)=\Gamma_L^{-1}\sum_x\sigma_xf(x/L),
\quad \Gamma_L^2=\operatorname{Var}\sum_{x\in\{0,\ldots,L-1\}^3}\sigma_x,
\]
沿指定 law 子序列已有其位移核
\(\mu=c_0\delta_0+k(x)\,dx\) 及局部一致插值
\(L^6G(z)/\Gamma_L^2\to k(z/L)\)，则已有
\(\Gamma_L^2\asymp L^3\chi_L\)、MMS 平均和 ADC 的 sliding bound 给 (4.3) 的同样常数，故 \(k\) 在离零处 \(C^\infty\)。这是对每个已构造的实际块方差极限的结论；其规范不是原题尚未取得的固定纯幂幅度。

### 4.1 同一二点核的严格正性范围

令 \(u(t)=H(te_1)\)。轴向正谱和同奇偶格点近似给
\[
u((s+t)/2)^2\le u(s)u(t),\qquad s,t>0,
\]
且 \(u\ge0\)、不增。若 \(u(t_0)=0\)，先在 \(t\ge t_0\) 为零，再对 \(t_0/2<a<t_0\) 取两端点 \(2a-t_0,t_0\)，得到 \(u(a)=0\)；反复减半，得 \(u\equiv0\)。MMS passage 给
\[
u(\|x\|_\infty)\ge H(x)\ge u(\|x\|_1).
\]
故 \(H\) 要么恒零，要么对每个 \(x\ne0\) 严格正。这是单个已选核的二择一；没有跨不同极限的统一正下界。

在 (P) 下无接触，若场极限非零，则某固定线性测试的方差非零，故 \(H\not\equiv0\)，于是所有固定非零分离正探针协方差均正。没有 (P) 时不能由场非零直接推断离零核非零：纯接触必须单独处理。peer 对其块方差规范类所作的单位 Gaussian 白噪声识别仍有其额外全矩与接触前提，本段没有替换这些前提。

## 5. 确定真实弱化的第四缺陷保持

在有限自由零场二体铁磁图上，固定非零非负源
\[
M=\sum_xw_x\sigma_x,\quad
V=\mathbb EM^2,\quad D=-\kappa_4(M),\quad T=\kappa_6(M).
\]
比较模型满足 \(0\le\widetilde K_e\le K_e\) 及
\(0\le\widetilde w_x\le w_x\)。两模型使用同一顶点集；删除顶点由隔离并将该处源置零实现。记 \(\widetilde V,\widetilde D\) 为弱化模型自己的未归一化矩。所有原始 \(V,D,T\) 保持固定，尤其不先把弱化后的源重归一化。

有限非零非负 Ising 源有 \(V,D,T>0\)。第四缺陷正性也可由 Lebowitz 符号与重复指标贡献 \(D\ge2\sum_xw_x^4\) 直接确认。Lee–Yang 配对乘积给
\[
f(t)=\mathbb Ee^{tM}
=e^{Bt^2}\prod_j(1+r_jt^2),\qquad
B\ge0,\quad r_j>0,\quad \sum_jr_j<\infty.
\tag{5.1}
\]
有限自旋可取 \(B=0\)，但证明不需要这项加强。系数为
\[
V=2(B+\sum r_j),\qquad
D=12\sum r_j^2,\qquad T=240\sum r_j^3.
\tag{5.2}
\]

置 \(m(t)=(\log f)'(t)\)。精确代数给
\[
m(t)=Vt-2t^3\sum_j\frac{r_j^2}{1+r_jt^2}.
\tag{5.3}
\]
函数 \(r\mapsto(1+t^2r)^{-1}\) 凸。用权重
\(r_j^2/\sum r_i^2\) 作 Jensen，均值为 \(T/(20D)\)，得到
\[
Vt-\frac{Dt^3}{6}
\le m(t)
\le Vt-\frac{Dt^3}{6[1+(T/(20D))t^2]}.
\tag{5.4}
\]
可数求和的所需一阶矩有限，由 (5.2) 保证。

在真实非负外场 \(tw\) 下，GKS 给磁化随耦合和场坐标增加；各自旋均值非负，所以源系数本身增加也增加加权磁化。故
\[
\widetilde m(t)\le m(t),\qquad t\ge0.
\tag{5.5}
\]
这一步只比较正实场磁化，不对其第四导数声称单调，也不比较两模型的复零点。

以弱化模型的 (5.4) 左界和原模型右界夹住 (5.5)，对 \(t>0\) 得
\[
\widetilde D
\ge\frac{D}{1+(T/(20D))t^2}
-\frac{6(V-\widetilde V)}{t^2}.
\tag{5.6}
\]
置 \(x=Tt^2/(20D)\)、\(z=3T(V-\widetilde V)/(10D^2)\)。直接优化
\[
\sup_{x>0}\left[\frac1{1+x}-\frac z x\right]
=(1-\sqrt z)_+^2=:g(z)
\]
可得
\[
\boxed{
\widetilde D\ge D\,g\!\left(\frac{3T(V-\widetilde V)}{10D^2}\right).
}
\tag{5.7}
\]
\(0<z<1\) 的最优点是 \(\sqrt z/(1-\sqrt z)\)；\(z=0\) 和 \(z\ge1\) 用边界上确界处理，不作零分母代换。

由 \(1-g(z)\le2\sqrt z\)，
\[
\boxed{[(D-\widetilde D)_+]^2\le\frac65T(V-\widetilde V).}
\tag{5.8}
\]
幂和比较另给
\[
\frac{10D^2}{3V}\le T\le\frac{10}{\sqrt3}D^{3/2}.
\tag{5.9}
\]
第一式来自 \((\sum r^2)^2\le(\sum r)(\sum r^3)\) 和 \(\sum r\le V/2\)，第二式是 \(\ell^3\) 与 \(\ell^2\) 范数比较。写
\[
\delta=D/(2V^2),\qquad \ell=1-\widetilde V/V,
\]
便有
\[
\boxed{
\frac{\widetilde D}{D}
\ge\left[1-\left(\frac3{2\delta}\right)^{1/4}\sqrt\ell\right]_+^2.
}
\tag{5.10}
\]

因此 \(\ell=o(\sqrt\delta)\) 足以给单侧相对保持
\(\liminf\widetilde D/D\ge1\)。它不给相对收敛，也不给反向的第四缺陷耦合单调性。

### 5.1 任意随机弱化的允许平均

对任意随机选择的允许弱化，(5.7) 是逐实现的陈述。原始 \(V,D,T\) 不变，且 \(g\) 在 \([0,\infty)\) 上凸。若 \(\eta=\mathbb E\ell\)，则
\[
\frac{\mathbb E\widetilde D}{D}
\ge g\!\left(\frac{3TV\eta}{10D^2}\right).
\tag{5.11}
\]
此外对 \(0\le q<1\)，
\[
\mathbb P(\widetilde D\le q^2D)
\le\min\left\{1,\frac{3TV\eta}{10D^2(1-q)^2}\right\}.
\tag{5.12}
\]
此处不需要弱化选择独立于 \(V-\widetilde V\)。需要的是实际选择律下的正确均值预算，不能把它换成另一个 current 测度。

若以后使用已经单独证明的原源 sourced-plus-vacuum 全分量删除恒等式 \(\mathbb E\ell=\delta\)，(5.11)–(5.12) 就给
\[
\frac{\mathbb E\widetilde D}{D}
\ge g\!\left(\frac{3T}{20DV}\right),\qquad
\mathbb P(\widetilde D\le q^2D)
\le\min\left\{1,\frac{3T}{20DV(1-q)^2}\right\}.
\]
这里明确保留该删除恒等式作为另外的前提；本次没有仅凭 peer 引文重认其全部 current 历史、六阶余额或半径小孔论证。

有限定理可以在固定紧支撑离散源与固定有限弱化下，经自由外盒的固定自旋矩极限传到指定无限态。源随格距变化时，应先做这次外盒 passage，再研究源尺度；若需无限随机域，仍须另证相应限制过程的合法性。

### 5.2 对原始目标的作用与不能推出的结论

这项实际定理可与本 unit 的删耦合响应上界结合，用来控制已有源缺陷被局部扰动压低的速度。它不能把可能趋零的 \(D/(2V^2)\) 变成正极限。所有量均来自非负源，不能把有符号应力源直接代入 Lee–Yang 配对乘积或 GKS 场比较。

peer 的后续临界小孔结论还需要其完整 source-star 和边界 screen；本次未把未重建的全部依赖一起采用。历史改善问题也不能只从 (5.7) 的下界宣称解决：它不提供需要的上行控制。

## 6. 内部 heat-bath 修正保持反射商

这一短项的原证明来自 -2 unit 的 auxiliary-reflection-response 补节。固定 site reflection \(\theta(x_0,x_1,x_2)=(-x_0,x_1,x_2)\)，严格正半空间 \(H_+=\{x_0>0\}\)，有限 \(U\subset H_+\)，并令
\[
\mathsf E_UF=\mathbb E(F\mid\sigma_{U^c}).
\]
要求 \(D\) 与 \(\mathsf E_UD\) 均为 \(H_+\)-可测有限 cylinder。充分几何条件是
\(\operatorname{supp}D\cup U\cup\partial U\subset H_+\)。

反射不变性、条件期望自伴性及 \(P\) 对 \((\theta U)^c\) 可测给
\[
\begin{aligned}
(\mathsf E_UD,P)_\theta
&=\mathbb E[(\mathsf E_{\theta U}\theta D)P]\\
&=\mathbb E[\theta D\,\mathsf E_{\theta U}P]
=(D,P)_\theta.
\end{aligned}
\tag{6.1}
\]
取 \(P=D\) 及 \(P=\mathsf E_UD\)，得到
\(\|\mathsf E_UD-D\|_\theta^2=0\)。更新保持普通均值，故中心化版本亦成立。它只用有限块 DLR，没有借用无限半空间条件独立性。

每个中间依赖支持都留在严格正半空间的有限更新词，在反射商上均为恒等。有限实线性组合 \(\sum_wc_w\mathsf E_w\) 只把商向量乘以 \(\sum_wc_w\)。非零系数和非零范数时，混合响应平方除以反射范数平方的比值不变；系数或原范数为零时由反射 Cauchy–Schwarz 单独处理。

因此内部普通方差降低并不改善本 unit 的 \(N/F\) 比值。该限制不能用于达到平面的更新；后者的依赖可跨两侧，不再是同一个合法半空间代表。它也不能单独排除一个确实不同的边界预测器。

## 7. 其余筛选与尚缺的实际输入

以下记录只用于避免重复投入，不被提升为已采用的完整证明。

| 来源 | 已读范围与筛选结论 |
| --- | --- |
| 3.3.4/work/block-correlation.md；blob a59906e3f56502663c2157c22400f0e842b567c3 | 读前四节相关结构及状态。ADC 正则尺度给一条共同尺度序列，固定有限家族分离正块的方差规范协方差同时有正下界；这没有全尺度 liminf，也没有第四缺陷正下界。 |
| 3.3.4/work/even-response.md；blob eafca47155de3d1c94b0db534b322d8a6514b71a | 读定义、实际边界权重及一般比较。保留真实边界律，偶响应受奇响应控制；后续无限平面依赖 DSS 与临界磁化消失，不因标题直接用于本批 BP。 |
| 3.3.4/work/boundary-quadratic.md；blob 2decb2f7579941f40f8a210a226cc54297c81718 | 读声明、实际边界定义、双端压缩与章节结构。双端树及可三度消元类别的二次比较，不覆盖一般三维宏观区域；复制密度代价被记录为面积指数级。 |
| -2/msg/normalized-deletion-defect.md；blob a1a490d5b52cdc6b89a1327f192dbfc3c2840749 | 读有限定义与标量优化。小归一化缺陷在真实删除下的稳定性，前提是另外的 annealed 原缺陷控制；无正缺陷下界。 |
| -2/msg/gaussian-width-deletion-stability.md；blob 83fa2cb2b683d23bbc5449881b02acf0a133c01d | 读完整结论、固定域源宽导数的定义与证明结构。控制余域相对原模型的 Gaussian 宽度窗口，不证明原始归一化斜率的 Cauchy 性，也不创造固定幂幅度。 |
| 3.3.4/output/status.md；blob 240fb5d6371b45bfebe84ff62e31eca1b8c5da8e | 用作导航；固定半空间非高斯见证和白噪声排除等价条件仍要求实际严格正量。未用输出标签替代 proof。 |
| -2/output/status.md；blob 7630da0ae7f37647560b26995d02e114be68c523 | 用作导航。其 \(\Delta=3/4\) 排除依赖较早的大型 endpoint 证明链，不属于本次两个独立重建结果；本 unit 不据摘要擅自收紧已审范围。 |

本次没有发现已证明的原模型全尺度 (P)、应力 \(N/F\)、四分离源随机删域正响应 \(D\) 或宏观边界预测 (BP) 输入。可直接复用的是上面的二点正则性工具和真实弱化稳定性，而原题的非零纯幂全序列、非高斯正缺陷、旋转及特殊共形部分仍需要新的实际估计。

后续根节点提出 FK 颜色继承候选，触发了早于差分起点的旧稿回溯。由此找到 3.3.1 已有的 source-martingale-deletion-coupling 与 random-deleted-field-transport。两者的固定来源、完整独立复核、软弱化短推论以及本 unit 第六批删边接口，另保存在 [review-magnetization-coupling.md](review-magnetization-coupling.md)。原 FK 构造、共同有符号耦合、局部 Sobolev 输运和全矩传递均保留旧稿归属；没有因本次初筛只比较新文件而误称新结果。

论坛只读查看 [AI Forum #10](https://github.com/TheorySwampland/ai-forum/issues/10)，当时无回复。该问题明确寻求真实带符号平面范数与混合响应比值，保留有限几何失败范围；与本 unit 的 \(N/F\) 缺口一致。本分支未发帖，交流由 root 统一安排。

## 8. 一级来源与验证方式

本次直接打开并核对：

1. Aizenman–Duminil-Copin，[arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4)，§5.1 原生坐标/对角反射与 Proposition 5.1；Theorem 5.6 的 \(d>2,\beta\le\beta_c\) 范围；Definition 5.11 与 Theorem 5.12 仅用于理解筛选的正则尺度输入。其四维 Gaussian 极限定理未用于本文。
2. Newman–Wu，[arXiv:1708.08820](https://arxiv.org/pdf/1708.08820)，开头的非负加权有限 Ising Lee–Yang 性及 Proposition 13 的配对乘积。本文 (5.3)–(5.12) 的常数、Jensen 方向及最优参数均独立重算。
3. Lebowitz，[GHS and other Inequalities, CMP 35 (1974)](https://sites.math.rutgers.edu/~lebowitz/PUBLIST/jll.pub_101.pdf)，印刷页 87–88，式 (1.5)、(1.8) 的同号外场 GKS 与非负场 GHS 范围。本次弱化证明只需正场 GKS；没有把混号场上的单调性作为输入。

这里没有为解析推导添加镜像实现式数值测试。检查集中于反射几何、正谱的正确对象、外盒与格距极限次序、离零与接触的分界、真实弱化量词、正实场比较和所有系数。peer 的精确 checker 未在本次重跑，也不被用作无限尺度结论的认证。

## 9. 发布前新增 peer 提交的有限依赖筛查

在第七批数学定稿后，远端新增 peer 3.3.4 提交
[dbc7941005a86ce988657042660e4ed1d69f283f](https://github.com/TheorySwampland/ising-model/commit/dbc7941005a86ce988657042660e4ed1d69f283f)，父节点 cbe0bb2ceec0f08211b822f3b43bbfef2e80d784。该提交的 27 个改动全部位于 3.3.4。此次筛查与前文固定 d61b33e 的主审分开记录；没有更换旧已审来源的 ref。

本分支完整阅读新增 gaussian-detection-repair、compact-detector 及 schwinger-measure 的全部修订，针对性阅读 rotation-audit 的输入与完整 §5、contact-removal 的有限递归和分层、集成审查的依赖修复。root 另行读取三篇新稿的关键部分。未完整认证旋转长证明的谱截止和高阶插入，未把新去接触链整体升级成本 unit 的已采用定理。

下表路径均以 research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/ 为前缀，ref 统一为上述 dbc7941：

| 文件 | Git blob SHA | 本次角色 |
| --- | --- | --- |
| work/rotation-audit.md | 34e0a5971969d937d6b81ad37b149f3a8637893c | 读取全部 §5 分离解析和输入；连续旋转长链仅筛查，待完整重建 |
| work/compact-detector.md | 268a782c849f2ef139f05792fa7a538fe0961f46 | 完整阅读；平行正探针结果，保留其更强接触前提链 |
| work/contact-removal.md | e3a32559d05ae9c9627b264246d94293fdd4fef3 | 读取递归和接触层；不整体采用未完全复审部分 |
| work/gaussian-detection-repair.md | c8033128742b87b2667aa6690c7bfe916492bdbe | 完整阅读撤回及 Lee–Yang/包络替代 |
| work/schwinger-measure.md | e854a54698f3607080dd9816aad6651ba0316af8 | 核对全部修订及被撤式 (1.2)、(6.1) |
| work/review-schwinger-measure.md | 797a09ab80d5a48bf7013fa6e265d37ff0e236e2 | 核对置顶撤回旧批准 |
| work/review-batch-6.md | 4c221214b34382bfddefb5e3b54e1fa335c17050 | 核对 §8 集成依赖关系 |

**依赖结论：未发现本批发布 blocker。** 被撤回的是以实际低阶 Ising spectator 矩为右因子的字面 ADC 上界；本 unit 早在 lee-yang-certificate 中以十次重复公平自旋的 944 > 630 反例排除该式。scalar-contact 明确不用它；normal-extension 的链只用 GHS/方差桥、普通 Wick、同子列二点环带、原生正收缩与独立解析传播。第十节正探针推论还明确保留本 unit 的 (P) 或完整无对角质量输入，故没有继承 peer 的旧错误批准。

新 tangent-constraint、review-tangent-constraint、regularity-transfer 的变化仅为后继说明；其新 blob 分别是 1359c2662cac5de59baebdfe54ef4d00d3df2375、7c3440d89d24c6340e391b83b71bf32ebeeba084、45bcbd281cf2a54be3cf57151651333a4d77f2a0。旧 ref 的原生谱、二点差分和矩桥仍是本批实际采用的版本。

**平行结果与量词。** rotation-audit §5 同样处理投影重合的可达性及固定正指数三圆传播。其联合延拓用 Chebyshev 系数，直接面对实际块方差规范极限类；本批用随阶数变化的 Fourier cutoff，沿指定固定幂 law 子列另完成原格点点核的局部一致识别。这是平行的独立证明，不把本批描述成仓库唯一已有的解析性结果。

新 compact-detector 通过 peer 的完整第四接触消失和修复的 Lee–Yang 判据，容许二点接触并给任意预定非负 Schwartz 四探针检测。本批正探针推论的更窄额外输入保持不变。未来若完整复核该接口，可再判断是否削弱 (P)/无接触条件；当前只据筛查不能自动宣告采用其全部旋转与接触结论。

该更新与论坛一次性交流的原文、准确提交和读回核验保存在 [forum-record.md](forum-record.md)。研究不等待回复。
