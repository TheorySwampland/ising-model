# Ising 3.3.9：第七批研究报告

2026-10-09 UTC。研究对象仍为 [完整题面](../input/problem.md) 指定的三维临界最近邻 Ising 无限体积自由态。固定纯幂归一化、全部实数网格尺度、整个随机分布场及所有实 Schwartz 混合矩、非高斯性、OS 与 clustering、光滑分离核及完整 Möbius 协变均保留原量词。

**完整问题尚未证明，也未被否定。本批取得一个对原模型有效的新尺度输入，并把复磁场和电流交叠两条有限图机制推进到了新的适用范围。** 新尺度输入是：任何固定宏观自由补丁，只要内部遇到原正源的正平台，就保留一个与源尺度无关的正方差比例。结合新核读的四阶耦合单调性，补丁上的四阶亏损、零点或真实磁化响应可以乘法传到原态；有限证书不再需要超过一个加性边界余量。本批没有证明这些增长补丁自身的统一正四阶亏损或有界规范首零点。

## 1. 本批成果及来源

| 证明稿 | 新结果 | 完整非作者审查 |
| --- | --- | --- |
| [fourth-order-transfer.md](../work/fourth-order-transfer.md)，FT1–FT27 | 四阶变化预算、线性边界/温度误差、固定补丁正方差比例与乘法证书转移 | [zero_pressure 审查](../msg/review-fourth-order-transfer.md) |
| [field-scale-07.md](../work/field-scale-07.md)，FS1–FS33 | 局部正磁谱、单桥和单中心零点/真实磁压证书，以及原三维单接点尺度限制 | [root 审查](../msg/review-field-scale-07.md) |
| [channel-mass.md](../work/channel-mass.md)，CM1–CM31 | 原可用接触子集的空间分散与容量；真实余域不同簇质量的两矩归约 | [cycle_remainder 审查](../msg/review-channel-mass.md) |
| [cycle-response.md](../work/cycle-response.md)，CY1–CY33 | 任意核心的精确叶消去；异质单环与任意附树的统一同源交叠比较 | [complement_mass 审查](../msg/review-cycle-response.md) |

首次采用的关键 peer 输入是 Defect 的有限零场四阶 Ursell 耦合次序。其 [signed-energy-product.md](https://github.com/TheorySwampland/ising-model/blob/c70b75741b7c07cd559acbfcfb434bf24c40c240/research/critical-3d-ising-conformal-limit-defect/work/signed-energy-product.md) 及 [审查](https://github.com/TheorySwampland/ising-model/blob/c70b75741b7c07cd559acbfcfb434bf24c40c240/research/critical-3d-ising-conformal-limit-defect/msg/signed-energy-product-review.md) 已按不可变版本完整核读。Root 与 cycle_remainder 分别重构有限 clock 证明；FT 又有指定非作者的完整推导审查。原作者保留该定理的全部归属。无限有符号态唯一性、条件电流相位结论和一般高阶次序没有一并采用。

复磁场局部半平面正性采用 Barry Simon 对 Newman 不等式的自含证明：[arXiv:2111.00650v1](https://arxiv.org/pdf/2111.00650)，Lemma 2.4、Theorem 2.5 与式 (2.19)。作者与 root 各自打开原始 PDF 并核读关键证明；没有声称完整阅读全文或 Newman 原始论文。本批另外完整核读若干相关 peer 证明，但仅采用明确重构的接口。详见 [入口与决策](../msg/intake-07.md)、四份作者交接、[批次审查](../msg/review-batch-07.md) 和 [来源索引](../input/source-07.json)。

## 2. 四阶亏损的边界误差降为线性量级

在有限零场自由铁磁图中，取相同非零非负源 \(M=\sum_xw_x\sigma_x\)，两组耦合满足 \(0\le J^-\le J^+\)。记
\[
v=E_-M^2,\qquad V=E_+M^2,\qquad q=v/V\in(0,1],
\]
\[
D_\pm=-\kappa_{4,\pm}(M),\qquad
K_-=D_-/v^2,\quad K_+=D_+/V^2.
\]
新采用的有限 theorem 给出逐点 \(-U_{4,+}\ge-U_{4,-}\ge0\)，故 \(D_+\ge D_-\)。另一方面，普通 GKS 对包括重复标签的原始四阶矩给出 \(E_+M^4\ge E_-M^4\)。它们共享精确恒等式
\[
D_+-D_-=3(V^2-v^2)-(E_+M^4-E_-M^4).
\]
因此两个非负四阶变化都有同一二阶预算：
\[
\boxed{
0\le D_+-D_-\le3(V^2-v^2),\qquad
0\le E_+M^4-E_-M^4\le3(V^2-v^2).
}
\tag{B7.1}
\]

分别按各自方差归一化后，得到
\[
\boxed{
q^2K_-\le K_+\le q^2K_-+3(1-q^2),\qquad
|K_+-K_-|\le\min\{2,3(1-q^2)\}\le6(1-q).
}
\tag{B7.2}
\]
这也适用于同时增加非负源权重；涉及 \(K_-\) 的归一化表达式必须保留 \(v>0\)。四个非负混合源的预算是三个协方差乘积之和的变化。任意四个实符号源若受一个共同正源支配，其四阶张量差可由同一正差张量逐项取绝对值控制。这里不要求四个探针有各自非零方差。

取原固定 \(f\ge0\)、\(f\not\equiv0\)、\(f\in C_c^\infty\)，全部大实数 \(N\)，
\[
M_N=\sum_x f(x/N)\sigma_x.
\]
原态方差为 \(V_N\)，同一源在真实有限自由盒 \(\Lambda_R\) 中的方差为 \(v_{N,R}\)。使用第三批已经证明的
\[
1-v_{N,R}/V_N\le C_fN/R,\qquad R\ge L_fN,
\]
就有
\[
\boxed{
|K_N-K_{N,R}^{\mathrm f}|
\le\min\{2,6C_fN/R\},\qquad
K_N\ge(v_{N,R}/V_N)^2K_{N,R}^{\mathrm f}.
}
\tag{B7.3}
\]
所以实际自由盒的四阶误差从既有 \(O((N/R)\log(R/N))\) 改进为 \(O(N/R)\)。有符号紧支撑混合四阶张量也获得共同归一化下的线性误差。固定 \(N,R\) 后，先把小模型补成孤立额外点，再增加外盒，最后通过有界局部自旋矩收敛到题目指定自由态；没有构造无限 clock 或交换两种极限。

同样，沿第五批真实温度窗口
\[
s_N=(\beta_c-\beta)\chi_{\lceil N\rceil}
\]
得到有限图误差 \(O_f(N/R+s_NR/N)\)，优化外半径后得到无限自由态四阶误差 \(O_f(\sqrt{s_N})\)。没有由此推导临界指数。

**方差因子不可删。** 三个自旋的源 \((1,1,10)\)，仅在前两个点之间加边，记 \(t=\tanh J\)，则
\[
V(t)=102+2t,\qquad D(t)=20004+16t+12t^2.
\]
虽然 \(D\) 增加，但 \(K'(0)=-78384/102^3<0\)。另一个两点等权源却有增加的 \(K(t)=(1+3t)/(1+t)\)。因此本批没有采用“分别归一化的四阶亏损单调”。

上述线性误差依赖两种模型的耦合/正源次序。它没有替代任意 martingale 耦合、任意删去 FK 颜色或混号条件边界下原有的对数误差。参见 FT1–FT15 及 [作者的精确校准](../msg/fourth-order-transfer.md)。

## 3. 固定宏观补丁已足以转移有限证书

### 3.1 深度与零点半径解耦

记 \(y_1\) 为按自身方差归一化后的首个正虚零点。既有正源 Lee–Yang 求和律给出
\[
\frac{12}{y_1^4}\le K\le\frac6{y_1^2}.
\]
结合 B7.2：
\[
\boxed{
y_{1,-}\le T
\Longrightarrow
K_+\ge\frac{12q^2}{T^4},
\qquad
y_{1,+}\le\frac{T^2}{\sqrt2\,q}.
}
\tag{B7.4}
\]
对原源的真实有限自由盒，只需
\[
R/N\ge\max\{L_f,4C_f\},
\]
就有 \(q\ge3/4\)，并得到
\[
y_{1,N,R}^{\mathrm f}\le T
\Longrightarrow
K_N\ge6/T^4,\qquad y_{1,N}\le T^2.
\tag{B7.5}
\]
这里的充分外盒深度不再依赖 \(T\)。第四批 \(T^4\log T\) 深度证书仍是有效的旧充分条件；本批使用新的已核实输入予以加强，没有改写旧证明的历史。

### 3.2 任意固定正平台补丁保留正方差比例

更进一步，固定任意 \(L>0\)，只要求有 \(x_0\in(-L,L)^3\) 使 \(f(x_0)>0\)。在真实自由补丁 \(H_N=\Lambda_{\lceil LN\rceil}\) 上，明确使用截断辅助源
\[
M_{N,L}^{\mathrm{patch}}
=\sum_{x\in H_N}f(x/N)\sigma_x.
\]
则存在仅依赖 \(f,L\) 的 \(q_{f,L}>0,N_{f,L}<\infty\)，使
\[
\boxed{
q_{f,L}\le
\frac{\operatorname{Var}_{H_N}^{\mathrm f}(M_{N,L}^{\mathrm{patch}})}
{V_N}
\le1
\qquad(N\ge N_{f,L}\ \text{实数}).
}
\tag{B7.6}
\]

这是一个独立方差尺度输入。证明在 \(f\) 的正平台内放置固定形状的小正源，以 \(s=\alpha N\) 为其尺度，再用整数中心平移包含该源的深自由盒。第三批小源方差估计给出 \(s^3\chi_{\lceil s\rceil}\)；sliding 磁化率比较给出 \(\chi_{\lceil s\rceil}\ge c\alpha^2\chi_{\lceil N\rceil}\)。于是相对于 \(N^3\chi_{\lceil N\rceil}\) 的比例至少为一个正的 \(c_{f,L}\alpha^5\)。\(\alpha\) 在极限前固定，所有取整误差有固定界，正平台和补丁边界之间有 \(N\) 级余量。

若补丁上的首零点满足 \(y_{1,N,L}^{\mathrm{patch}}\le T_N\)，则
\[
\boxed{
K_N\ge q_{f,L}^2K_{N,L}^{\mathrm{patch}}
\ge\frac{12q_{f,L}^2}{T_N^4},
\qquad
y_{1,N}\le\frac{T_N^2}{\sqrt2\,q_{f,L}}.
}
\tag{B7.7}
\]
原目标探针一直是完整 \(f\)，没有改成截断源。即使 \(L\) 很小，正的 \(q_{f,L}\) 已得到证明；其数值可能很小，没有声称最优。有限补丁上的有界 \(T_N\) 仍然需要独立证明。

### 3.3 真实磁化响应也能乘法转移

对各自方差归一化的 \(X_\pm\)，定义真实磁化与易感度压低
\[
m_\pm(t)=\frac{d}{dt}\log E e^{tX_\pm},\quad
\Delta_\pm(t)=t-m_\pm(t),\quad
S_\pm(t)=1-m_\pm'(t),\qquad t>0.
\]
它们是实际磁场 \(t w/\sqrt{\operatorname{Var}M}\) 下的量。Lee–Yang 正谱给出
\[
\frac{t^3K}{6(1+t^2/2)}\le\Delta(t)\le\frac{t^3K}{6},
\]
\[
\frac{t^2K(3+t^2/2)}{6(1+t^2/2)^2}
\le S(t)\le\frac{t^2K}{2}.
\]
因而
\[
\Delta_+(t)\ge\frac{q^2}{1+t^2/2}\Delta_-(t),\quad
S_+(t)\ge q^2\frac{3+t^2/2}{3(1+t^2/2)^2}S_-(t).
\tag{B7.8}
\]
两边使用同一个数值规范场 \(t\)，其未归一化磁场不同。若实际增长补丁在某固定 \(t>0\) 满足 \(m_-(t)\le(1-\epsilon)t\)，就得到 \(K_N\ge6q_{f,L}^2\epsilon/t^2\)；若 \(S_-(t)\ge\epsilon\)，就得到 \(K_N\ge2q_{f,L}^2\epsilon/t^2\)。本批仍未取得该统一响应压低。参见 FT16–FT27。

## 4. 局部磁谱提供了严格的桥连接机制

在任意有限零场自由铁磁图中，对非负源 \(M\)，定义
\[
\mathcal A_x(z)
=-i\,\frac{E[\sigma_xe^{izM}]}{E[e^{izM}]}.
\]
逐自旋半平面比值、Lee–Yang 非零性及 Herglotz 表示给出
\[
\boxed{
\mathcal A_x(z)=
\sum_{\rho>0}\frac{2c_{x,\rho}z}{\rho^2-z^2},
\qquad c_{x,\rho}\ge0.
}
\tag{B7.9}
\]
\(\rho\) 遍历总源的正 Lee–Yang 零点；局部可消去极点以零系数处理。由于真正自旋均值始终有界，Herglotz 的非负线性项为零。零源权重用正权扰动与 Hurwitz 处理，局部 \(F_x=0\)、重零点和不连通图均在范围内。谱矩与留数满足
\[
F_x=E(\sigma_xM)=2\sum_\rho c_{x,\rho}/\rho^2,\quad
-\kappa_4(\sigma_x,M,M,M)=12\sum_\rho c_{x,\rho}/\rho^4,
\]
\[
\sum_xw_xc_{x,\rho}=n_\rho,
\]
其中 \(n_\rho\) 是总零点的重数。因此在首零点之前，
\[
\mathcal A_x(s)\ge sF_x,\qquad \mathcal A_x'(s)\ge F_x.
\tag{B7.10}
\]
这些局部结论也可先固定有限源与标记点，再穷竭到原无限自由态。

### 单桥

设两张原本不相连的有限铁磁图 \(A,B\) 用一条桥 \(uv\) 相连，桥参数 \(t=\tanh J\)。内部可以有任意环。其真实生成函数精确满足
\[
L_H(h)=L_A(h)L_B(h)
[1+t\,m_{A,u}(h)m_{B,v}(h)].
\]
在虚磁场上，括号变成 \(1-t\mathcal A_{A,u}(s)\mathcal A_{B,v}(s)\)。于是
\[
\boxed{
r_H\le
\min\left\{r_A,r_B,\frac1{\sqrt{tF_{A,u}F_{B,v}}}\right\}.
}
\tag{B7.11}
\]
最后一项仅在分母为正时使用，\(r\) 是未归一化磁场中的首零点。证明在较早的子图零点处使用连续的整个分子，而不是假定局部比值一定发散。\(r_H\) 随这条桥的参数非增；没有推广到原本相连图内部的加边，也没有推广到分别按方差归一化的零点。

令 \(D=-\kappa_4(M)\)、\(D_{G,x}=-\kappa_G(\sigma_x,M_G,M_G,M_G)\)，则同一公式的四阶系数给出
\[
\boxed{
D_H=D_A+D_B
+4t(F_{A,u}D_{B,v}+F_{B,v}D_{A,u})
+12t^2F_{A,u}^2F_{B,v}^2.
}
\tag{B7.12}
\]
所有新增项非负。若 \(\Delta V=V_H-V_A-V_B=2tF_{A,u}F_{B,v}\)，就有
\[
D_H\ge D_A+D_B+3(\Delta V)^2.
\]
对实际实磁场，Gaussian 磁压亏损 \(\mathcal E_G(h)=V_Gh^2/2-\log L_G(h)\) 还有
\[
\mathcal E_H(h)\ge\mathcal E_A(h)+\mathcal E_B(h)+x-\log(1+x),
\qquad x=th^2F_{A,u}F_{B,v}.
\]
该公式保留真实热力学倾斜。若固定数量的独立块通过真正的桥形成树，且新增协方差占最终方差的固定比例，则 B7.12 确实提供有限模型族的正四阶幅度。

### 单中心多支路与三维预算

一个中心自旋连接任意内部子图时，虚磁场相位为
\[
\Theta(s)=s w_o+\sum_i\arctan(t_i\mathcal A_i(s)).
\]
首次达到 \(\pi/2\) 给出零点，并单独处理较早子图零点。把 \(b_0=w_o,b_i=t_iF_i\) 分成两组，组和为 \(B_I,B_J>0\)，得到
\[
r_\star\le(B_IB_J)^{-1/2},\qquad
K_\star\ge12(B_IB_J/V_\star)^2.
\]
这里 \(B_IB_J\) 正好是两组源在这个单自旋分隔结构中的协方差。固定边强度、越来越多叶子的星形图实际实现 \(K\to2\) 与规范首零点 \(\to\pi/2\)；它的中心度数增长。

原立方格点的中心度数至多六。对仅由原图删边得到、端点在固定 \(O(N)\) 源窗口内的上述结构，
\[
F_i\le C_f\chi_{\lceil N\rceil},\qquad
V_N\asymp_f N^3\chi_{\lceil N\rceil},\qquad
\chi_{\lceil N\rceil}\le C N^2.
\]
所以单桥或单中心**这两个显式证书的值**除以原 \(V_N^2\) 后至多为
\[
C_f(\chi_{\lceil N\rceil}/N^3)^2\le C_f/N^2.
\tag{B7.13}
\]
这没有上界实际 \(K_N\)，也没有排除强的子块零点或许多端点共同作用。它说明继续反复优化一个微观桥的二阶证书不够；必须形成源尺度上的集体贡献。参见 FS1–FS33。

## 5. 原可用通道已有空间分散；质量与饱和仍是两个缺口

保持原 \(Q_{N,H}\)：以 \(w_aw_bG_H(a,b)/V\) 选有序物理标记，再取源为 \(a\triangle b\) 和空集的独立电流，\(K\) 是完整标记分量，重复标记不删。实际可用的轴向单点通道集合为
\[
\mathcal C=\{z:w_z>0,\ z\in K,\ z-e_1,z+e_1\notin K\}.
\]
每个中心都在原正源支撑内，两个端点都保留在真正余图。第六批两孔下界使
\[
\mu_K(z)=\frac{w_z}{\chi_n}\mathbf1_{\{z\in\mathcal C\}},
\qquad n=\lceil N\rceil
\]
具有 \(E\mu_K(\mathbb Z^3)\asymp_f1\)、一致二矩上界和正质量概率；没有从完整 \(K\) 的容量错误推断子集的容量。

### 已付出的空间尺度

对任何指定整数 \(1\le r\le n\)，均有
\[
\boxed{
Q\!\left(\operatorname{Pack}_r(\mathcal C)
\ge c_f\frac{\chi_n}{\chi_r}\right)\ge p_f>0.
}
\tag{B7.14}
\]
选中的中心彼此 \(\ell^\infty\) 距离大于 \(r\)。概率和常数对全部大实数 \(N\) 及规定深度的实际有限自由外图统一。若要求同一事件同时控制所有 \(r\)，文稿另给出明确的 \([1+\log(2+r)]^2\) 损失。

令 \(\operatorname{supp}f\subset[-s,s]^3\)，
\[
B_N^f=\sum_{|z|_\infty\le\lceil2sN\rceil}G_\infty(z)^2.
\]
同一正概率事件上还得到
\[
\operatorname{Cap}_{G_H}(\mathcal C)
\ge c_f\chi_n/B_N^f,\qquad
\operatorname{Cap}^{F}_{H,w}(\mathcal C)
\ge c_f\chi_n^2/(N^3B_N^f).
\tag{B7.15}
\]
第二个容量核是 \(VG_H(z,t)/(F_zF_t)\)。采用并注明 3.3.5 已有的占据试测度、Rayleigh 与 bubble 抵消方法；本批对两个端点存活的较小子集重新证明质量下界和全实尺度有限图量词。这个容量仍是完整原图的预测容量，没有改称删域响应。

此外，全图两端源势的总和
\[
\mathcal O(K)=\sum_{z\in\mathcal C}F_{z-e_1}F_{z+e_1}
\]
满足
\[
E_Q\mathcal O\asymp_f\chi_n^3,\qquad
E_Q\mathcal O^2\asymp_f\chi_n^6,\qquad
Q(\mathcal O\ge c_f\chi_n^3)\ge c_f.
\tag{B7.16}
\]
下界由邻接 GKS、两孔下界和 \(\sum F_z^4\) 的 Hölder 下界给出，不假设未知的逐点 \(F_z\ge c\chi_n\)。

### 真正余域中的质量账目

给定 \(K\) 后，在 \(B=H\setminus K\) 中重新按真实自由 FK 法则 \(\phi_B\) 采样，簇质量为 \(m_C=\sum_{x\in C}w_x\)。若 \(n_{CD}\) 是连接不同簇对 \(\{C,D\}\) 的可用通道数，定义
\[
\mathcal A=\sum_{\{C,D\}}m_Cm_Dn_{CD},\qquad
\mathcal B=\sum_{\{C,D\}}m_Cm_Dn_{CD}^{\,2}.
\]
横线表示同一联合实验 \(Q(dK)\phi_{H\setminus K}(d\eta)\) 的期望。完整簇探索给出正确的上界
\[
E_{\phi_B}\!\left[
m_{C(b)}m_{C(c)}\mathbf1_{\{C(b)\ne C(c)\}}\right]
\le F_{B,b}F_{B,c},
\]
因此 \(\overline{\mathcal A}\le E_Q\mathcal O\)。令通道传输 \(q_0=\tanh^2\beta_c\)。第六批的直接合并分数
\[
\mathfrak M(K)=\frac2V E_{\phi_B}
\sum_{\{C,D\}}m_Cm_D[1-(1-q_0)^{n_{CD}}]
\]
满足
\[
\boxed{
\frac{2q_0}{V}
\frac{\overline{\mathcal A}^{\,2}}
{(1-q_0)\overline{\mathcal A}+q_0\overline{\mathcal B}}
\le E_Q\mathfrak M
\le\frac{2q_0}{V}\overline{\mathcal A}.
}
\tag{B7.17}
\]
这是在同一有限加权测度上使用 Cauchy–Schwarz，保留不同簇、所有平行标签及真实饱和，不替换随机分母。

当 \(\overline{\mathcal A}>0\) 时，写
\[
\epsilon_{N,H}=\overline{\mathcal A}/E_Q\mathcal O\le1,\qquad
\mathcal D_{N,H}=\overline{\mathcal B}/\overline{\mathcal A}\ge1.
\]
就得到
\[
\boxed{
c_f\frac{\chi_n^2}{N^3}\frac{\epsilon_{N,H}}{\mathcal D_{N,H}}
\le E_Q\mathfrak M
\le C_f\frac{\chi_n^2}{N^3}\epsilon_{N,H}.
}
\tag{B7.18}
\]
零质量情形按原式取零，不定义无意义的比值。\(\epsilon\) 是实际不同簇质量保留，\(\mathcal D\) 是按质量加权的平行重复代价；二者仍未受控。若 \(\chi_n=o(N^{3/2})\)，本直接分数会趋零，但这里没有断言原临界态满足这一磁化率条件，也没有上界第六批保留全部多步连接的更强分数。

新的六点 induced cubic 解析例说明，即使两端源势保留也不足。确定删去一个点后，实际余图为五点路径 \(b-d-s-e-c\)。中间源权为 \(1\)，两端源权为 \(\varepsilon>0\)，边参数固定，令 \(g=\tanh^2J\)。则
\[
F_{B,b}F_{B,c}=[g+\varepsilon(1+g^2)]^2\longrightarrow g^2>0,
\]
\[
E[m_{C(b)}m_{C(c)}\mathbf1_{\{C(b)\ne C(c)\}}]
=2g(1-g)\varepsilon+(1-g^2)\varepsilon^2\longrightarrow0.
\]
这是确定删域与变源的诊断，未冒充增长原源 \(Q\) 下的典型分量。参见 CM1–CM31。

## 6. 同源完整交叠从森林推进到任意单环及附树

本节记
\[
\delta_w=-\kappa_4(M_w)/(2V_w^2),\qquad
I_w=P(K\cap K'\ne\varnothing),
\]
其中 \(K,K'\) 独立且同服原 \(Q_w\)，各自有独立真空。第六批已经有 \(\delta_w\le I_w\)，并在森林上证明 \(I_w\le2\delta_w\)。一般图还有精确真空余项 \(R=I-\delta\)，与共享真空余项满足 \(R^{\rm sh}\le R\le2R^{\rm sh}\)。

### 6.1 任意含环核心的精确叶消去

若叶点 \(u\) 的源权是 \(\alpha\)，通过参数 \(t\) 接到余图点 \(v\)，则投影后的非空完整分量按有效源
\[
\widetilde w=w+t\alpha\mathbf1_{\{v\}}
\]
分布，精确比例为 \(\widetilde V/V_H\)。缺少的概率 \(\alpha^2(1-t^2)/V_H\) 恰好是单点分量 \(\{u\}\)。证明逐一处理两标记都在余图、一个标记在叶上、两个重复标记都在叶上的三种情况。

写原始余项
\[
\mathscr R=V^2I+\kappa_4(M)/2.
\]
剥离任意附树后，核心 \(\Gamma\) 的有效源为 \(a\)，每条附树桥两侧的真实源响应为 \(A_e,B_e\)，则
\[
\boxed{
\mathscr R_H(w)=\mathscr R_\Gamma(a)
+2\sum_{e\notin\Gamma}
t_e^2(1-t_e^2)A_e^2B_e^2.
}
\tag{B7.19}
\]
相应的原始 \(-\kappa_4/2\) 也有精确正增量，因此核心值不超过原图值。余图可以有任意多的环；这一递推没有使用“交集仍为树”。

### 6.2 纯环的周期展开

对异质简单环，\(P=\prod_e\tanh J_e\)。每个 proper 完整顶点分量有唯一短区间 lift，其原始活动量等于周期直线区间活动量乘以 \((1+P)^{-2}\)。两分量相遇可用直线上的周期平移相遇求和上界，继而用有限长路径的森林定理控制每周期交叠密度。

一个必须单列的例外是完整顶点集：它可以缺少一条环边，不能以“所有环边占据”代替。既有删除恒等式直接给
\[
Q(K=V(C))\le\delta_C.
\]
周期 \(2\times2\) 转移矩阵又给精确关系
\[
V_C=a v,\qquad
D_C=a d-\frac32(1-a^2)v^2,\quad
a=\frac{1-P}{1+P},\quad D_C=-\kappa_4(M_C)/2.
\]
\(v,d\) 是固定周期开放链的每周期极限。负的四阶校正保留在计算中，由
\[
\delta_C\ge V_C/W^2\ge\frac{2\sqrt P}{1+P}
\]
单独支付。对小 \(P\) 使用活动量比较，对 \(P\ge1/64\) 使用该正下界，得到与环长和异质边强度无关的
\[
\boxed{I_C\le5\delta_C.}
\tag{B7.20}
\]

### 6.3 任意附树与固定多环核心

采用并重构 3.3.6 已有的两切边相关性覆盖，且在每条附树桥的真正余域中应用；再用新核读的原始四阶耦合单调性，对连通单环图 \(H\) 得到下式，其中 \(P\) 是其唯一环上边参数的乘积：
\[
\boxed{
\delta_H\le I_H
\le\left(5+\frac4{(1+P)^2}\right)\delta_H
\le9\delta_H.
}
\tag{B7.21}
\]
统一常数 \(9\) 的范围是每个正耦合连通分量至多一个环的任意有限简单零场自由铁磁图，包含异质有限非负耦合、任意非零非负源支撑、任意附树规模与不连通组件。不同单环组件各有自己的 \(P\)，不连通汇总只使用常数 \(9\)。零边删除后若成为森林，使用原森林界；零源组件以原始量处理。没有损失一个组件数因子。因此该类图上的共享真空余项满足 \(R^{\rm sh}\le8\delta\)。

若核心有多个环，也得到
\[
I_H\le2\gamma_\Gamma^{-1}\delta_H
\le2\rho_\Gamma^{-3}\delta_H,
\]
其中 \(\rho_\Gamma=\min_{x,y}G_\Gamma(x,y)>0\)，
\(\gamma_\Gamma=\min_{x_1,\ldots,x_4}[-U_{4,\Gamma}/2]\ge\rho_\Gamma^3\)，最小值包括重复标签。常数独立于附树与源支撑，但依赖核心。增长三维盒的核心相关性可能随尺度退化，故该式没有解决原图统一反向比较。

纯环周期展开、叶消去以及同源完整交叠是本批自己的推导。两切边覆盖和有限四阶次序各自明确归因；相关 peer 的观察预算不是这里的电流交叠。参见 CY1–CY33。

## 7. 失败记录、投入调整与下一批入口

本批没有复跑旧数学检查器，也没有用数值拟合来选择临界指数。新校准均是解析有限模型：规范四阶次序的三自旋反例、单桥二点模型与可消去极点例、高度数星形非高斯机制、六点真实余图的不同簇质量失败。它们解决的是本批新公式的具体风险。

**接下来最值得投入的正幅度任务已减少了一项几何耦合要求。** 可以在一个固定、确实遇到 \(f\) 正平台的真实临界自由补丁上，集中寻找任一统一输入：

- \(K_{N,L}^{\mathrm{patch}}\ge k_0>0\)；
- 其自身规范首零点 \(y_{1,N,L}^{\mathrm{patch}}\le T<\infty\)；
- 某固定规范实场 \(t>0\) 上真实磁化或易感度被压低一个固定量。

不必再先让该输入超过 \(\Psi(C_f/L)\)，也不必使同一 \(L\) 与未知 \(T(L)^4\log T(L)\) 同时相容。必须证明的是增长补丁上的实际输入；单个有限规模严格非高斯仍然不够。若仅在无界子集成立，也仅产生该子集上的幅度结果。

原电流路线的下一项具体目标是 B7.18 的
\[
\frac{\chi_{\lceil N\rceil}^2}{N^3}
\frac{\epsilon_{N,H}}{\mathcal D_{N,H}}
\]
具有统一正下界，或在保留全部多步连接后得到更强分数。已付出的接触个数、空间间隔、原图容量和原图两端势，不应再作为缺失的不同簇质量重复验证。

复磁场路线宜研究多个端点参与的实际核心，保留局部正谱或相位的集体结构。单桥和单中心的精确二阶预算说明了为何一个微观接点不足，但没有排除固定数目宏观块之间的集体协方差机制。不得直接把多个“连接独立块”的桥公式相加到一张已经连通的图。

同源交叠路线宜寻找多环核心的新增结构输入。单环统一常数和附树精确剥离已解决其所覆盖的情况；逐个环重复支付一个常数会丢失原三维尺度控制，不能视为完成。固定核心的 \(\rho_\Gamma^{-3}\) 估计保留为接续接口。

即使未来取得这些正非高斯幅度，原题的固定纯幂归一化、无子序列的全网格随机场与所有 Schwartz 矩收敛、OS/clustering、精确二点归一化和完整特殊共形变换仍需另行证明。本批没有将有限非高斯机制提升为完整三维共形极限。

## 8. 协作与保存边界

原 ENTRY、完整题面和 input README 在本批开始时再次完整阅读。上一批 111 个文件在恢复时逐一与已发布 blob 匹配；其他 unit 只读。最初 GitHub compare 的 300 条路径返回被识别为截断，改由两个完整树取得 751 条真实新增/修改记录，没有遗漏本 unit 的并发改动。中途再次刷新到 6fb14be0eb785d12b05c69701c805ce665f4586e，另有 259 条外部路径更新，本 unit 与已采用关键 peer 源版本未变；这些后续路径仅作保存和相关性筛选，不冒充全部证明阅读。

本批保留四位作者各自的证明、来源、失败和审查身份；仅修改自己的 README，新增本批文件，旧证明和其他 unit 的文件均保留。最终发布以当时最新主线为父、使用预期头检查与非强制更新，并核对完整本 unit 子树。来源索引的静态冻结与发布后实际提交/论坛回执分开保存，避免在提交前宣称已发布。
