# 中心化键能量、前向锚点与标量后裔

日期：2026-10-07，第九批。模型固定为题面的三维零场最近邻临界 Ising 无限自由态。坐标记为 \(e_0,e_1,e_2\)。

**状态。** 完整推导已经 root 全文独立复核，见 [review-energy-descendant.md](review-energy-descendant.md)。无条件部分只用实际红外界、普通 Lebowitz 界和已构造的原生正转移：

\[
\left|
\mathscr D_x\mathscr E_y
\operatorname{Cov}(B_i(x),B_j(y))
\right|
\le
C_{\mathscr D,\mathscr E}
(1+|x-y|_\infty)^{-2-m-n}.
\tag{ED1}
\]

这里 \(\mathscr D,\mathscr E\) 是任意预先固定的格点差分乘积，总阶数分别为 \(m,n\)。进一步证明整个中心化键能量向量具有 \(L^1\) Fourier 协方差密度，并满足实际半阶红外型二次形式上界。其严格普通谱下界和 §9 的统一自响应下界复用 [bulk-improvement.md](bulk-improvement.md) 命题 1.1 的有限能量定理，非本稿新发现。

在另行明示的 **(HQ) 条件**下，本稿将共同中心对称的 \(Q\) 估计传给共同前向锚点的 \(d_{ij}=B_i-B_j\)，得到

\[
|\operatorname{Cov}(d_{ij}(x),d_{k\ell}(y))|
\le Cr^{-4},
\qquad
|\operatorname{Cov}(d_{ij}(x),B_k(y))|
\le Cr^{-3},
\quad r=1+|x-y|_\infty.
\tag{ED2}
\]

本批 [symmetric-contact.md](symmetric-contact.md) 已独立重建并批准实际 (HQ)，所以这两个指数及后文相应推论现已是本 unit 的实际格点结论。正文仍在每个使用处明示 (HQ)，保留准确的依赖层。精确标量后裔、局部改进项、完整源预算及响应保持恒等式在后文给出。

## 1. 约定与已有输入

写

\[
B_i(x)=\sigma_x\sigma_{x+e_i},\qquad
\epsilon_i(x)=B_i(x)-m_c,\qquad
m_c=\langle B_i(x)\rangle_{\mu_c}.
\]

平移和立方对称使 \(m_c\) 与 \(x,i\) 无关。对格点函数或可观测量族，

\[
\tau_w f(x)=f(x+w),\qquad
\nabla_w=\tau_w-I,\qquad
D_i^-=I-\tau_{-e_i}.
\tag{ED3}
\]

所有差分都未除格距。一个固定差分字是
\(\mathscr D=\prod_{a=1}^m\nabla_{w_a}\)，其中阶数与各整数方向先固定；也允许在前面附加固定平移。常数可以依赖这些数据。有限步采样的所有位置将在相应 cutoff 等一的区域中。

无条件实际输入为

\[
G(z)\le C(1+|z|)^{-1},
\tag{ED4}
\]

\[
0\le
\operatorname{Cov}(\sigma_a\sigma_b,\sigma_c\sigma_d)
\le G(a-c)G(b-d)+G(a-d)G(b-c).
\tag{ED5}
\]

端点重复也在此范围内。实际红外与 MMS 的三维临界适用范围已核对
[Aizenman–Duminil-Copin, v4, §5.1 和 Theorem 5.6](https://arxiv.org/html/1912.07973v4)：
\(\chi_R\le CR^2\) 后由 MMS 平均取得 (ED4)。不使用四维 triviality 或错误的 actual-spectator 比较。

对每个原生法向
\[
v\in\{\pm e_i,\ \pm e_i\pm e_j:i\ne j\},
\]
完整半空间柱函数的 Hilbert 商中已有正自伴收缩 \(0\le T_v\le I\)，表示整体平移 \(v\)。该构造见
[normal-extension.md](normal-extension.md) §2、
[normal-regularity.md](normal-regularity.md)。
本稿在各法向自己的 OS 空间中分别使用它；不同法向的转移算子不相乘。

先前
[fusion-response.md](fusion-response.md)
及其
[独立审查](review-fusion-response.md)
已有实际各向异性键差的全阶融合估计。本稿不改动这些冻结证明。

## 2. 局部能量源的完整方差界

由 (ED4)、(ED5)，对任意方向 \(i,j\)，

\[
|\operatorname{Cov}(\epsilon_i(x),\epsilon_j(y))|
\le C(1+|x-y|_\infty)^{-2}.
\tag{ED6}
\]

远离时所有端点距离只相差有限格距；有限个重叠或相邻情况由自旋有界性吸收到常数。

令 \(h=(h_0,h_1,h_2)\) 是任意实有限 source，全部锚点位于一个直径至多 \(cR\) 的盒中，\(R\ge1\)。记
\[
\epsilon(h)=\sum_{x,i}h_i(x)\epsilon_i(x).
\]
取绝对值后作有限盒 Schur 求和，得到
\[
\operatorname{Var}\epsilon(h)
\le C_cR\sum_{x,i}|h_i(x)|^2.
\tag{ED7}
\]
因为
\[
\sup_x\sum_{|y-x|_\infty\le c'R}
(1+|x-y|_\infty)^{-2}\le C_cR.
\]

系数允许变号，各方向 profile 可以不同。复源通过复化给相同类型界。最近邻源作任意原生反射或有限平移以后仍满足同一估计：其普通方差保持不变，且支集直径不变。

(ED7) 是局部源界，带明确的 \(R\) 因子。本稿不会由此宣布完整能量协方差是一个有界的全空间 \(\ell^2\) 算子。

## 3. 两小盒与中心化正转移

设 \(r=y-x\ne0\)，\(R=|r|_\infty\)。取一个主坐标 \(a\) 使 \(|r_a|=R\)，其余坐标为 \(b,c\)。符号 \(\eta_a,\eta_b,\eta_c\) 取相应分量符号，零分量的符号任取。令

\[
v_0=\eta_a e_a,\qquad
v_1=\eta_a e_a+\eta_b e_b,\qquad
v_2=\eta_a e_a+\eta_c e_c.
\tag{ED8}
\]

它们是 unimodular 原生整数基，且 \(v_\alpha\cdot r\ge R\)。扩大锚点盒

\[
U^*=x+Q_{R/20},\qquad V^*=y+Q_{R/20}
\]

内任意两个源的所有端点，在每个法向上均相隔至少 \(4R/5-2\)。充分大的 \(R\) 下，统一保留 \(cR\) 间隙。

固定一个法向 \(v\)，在低侧扩大盒上方选一个整数反射平面 \(\theta\)。令 \(d_v=|v|^2\in\{1,2\}\)，取
\[
L_v=\left\lfloor\frac{R}{8d_v}\right\rfloor.
\]

任意有限 profiles \(h,g\) 分别支撑在两个扩大盒中，令
\[
A_h=\epsilon(h),\quad A_g=\epsilon(g),\quad
F_h=\theta A_h,\quad G_g=\tau_{-L_vv}A_g.
\]
高侧内移以后仍与平面相隔 \(c'R\)。临界中心化在平移、反射下保持一致。因此
\[
\operatorname{Cov}(A_h,A_g)
=(F_h,T_v^{L_v}G_g)_\theta.
\tag{ED9}
\]

普通 Cauchy–Schwarz、反射不变性和 (ED7) 给
\[
\|F_h\|_\theta\le CR^{1/2}\|h\|_2,\qquad
\|G_g\|_\theta\le CR^{1/2}\|g\|_2.
\tag{ED10}
\]

把低侧所有源锚点向外移动 \(-v\)，反射后恰是正向 \(v\) 平移。故低侧 \(q\) 阶向外差分插入 \((T_v-I)^q\)。谱估计
\[
\sup_{0\le t\le1}t^{L_v}(1-t)^q
\le\left(\frac{q}{eL_v}\right)^q
\]
与 (ED10) 给出

\[
\left|
\sum_{u,z}\overline{h(u)}^{\mathsf T}
[\nabla_{-v,u}^{\,q}C_\epsilon(u,z)]g(z)
\right|
\le C_qR^{1-q}\|h\|_2\|g\|_2,
\tag{ED11}
\]
其中
\(C_\epsilon(u,z)_{ij}=\operatorname{Cov}(\epsilon_i(u),\epsilon_j(z))\)。

\(q=0\) 用谱上界一。高侧向外差分给相同的右端估计。反方向的固定阶差分可平移基点后改写成向外差分。先固定全部阶数，再扩大 \(R\)，所有有限平移均留在预设扩大盒中。

这是真正允许不同两侧 profiles 的算子双源界，不是单一 profile 的变差估计。中心化的常数也没有在反射转移中丢失。

## 4. 有限秩截断与全部两端点差分

取两个光滑 cutoff 的格点采样 \(\chi_x,\chi_y\)，支撑分别在半径 \(R/100\) 的盒中，在半径 \(R/200\) 的盒上等于一。定义

\[
K(u,z)=\chi_x(u)C_\epsilon(u,z)\chi_y(z).
\tag{ED12}
\]

它是普通
\(\ell^2(\mathbb Z^3;\mathbb C^3)\)
上的有限秩算子。无需事先定义有界的全空间 \(C_\epsilon\) 算子。

对 \(\nabla_v^q K\) 作离散 Leibniz。每项是 \(j\) 阶 cutoff 差分、一个 \(q-j\) 阶核差分和另一端零阶 cutoff。cutoff 系数贡献 \(C_jR^{-j}\)，(ED11) 贡献 \(C_{q-j}R^{1-q+j}\)。任意输入及输出向量均可作为局部 profiles，因此

\[
\|\nabla_v^qK\|+
\|K(\nabla_v^*)^q\|
\le C_qR^{1-q}.
\tag{ED13}
\]

伴随算子交换源、目标方向和盒，可用于核对右端估计。所有差分支集保持在扩大盒中。

对于固定整数 \(s\)，在普通格点空间中定义
\[
A_{R,s}
=I+R^{2s}\sum_{\alpha=0}^2
(\nabla_{v_\alpha}^*\nabla_{v_\alpha})^s.
\tag{ED14}
\]
这是对每个固定 \(R\) 有界、正且可逆的算子。其每一项都是平移后的纯 \(2s\) 阶差分，所以 (ED13) 给
\[
\|A_{R,s}K\|+\|KA_{R,s}\|\le C_sR.
\]

在条带 \(0\le\Re z\le1\) 中对
\(A_{R,s}^{z}K A_{R,s}^{1-z}\)
逐矩阵元使用三线定理，两个边界只是以上端点算子的酉共轭。于是
\[
\|A_{R,s}^{1/2}K A_{R,s}^{1/2}\|\le C_sR.
\tag{ED15}
\]

这一插值完全发生在普通 \(\ell^2\) 中，没有额外 OS 正性假设。

令 \(\mathscr D=\prod_{a=1}^m\nabla_{w_a}\)。在 torus 上作
\(q_\alpha=p\cdot v_\alpha\bmod2\pi\) 的 unimodular 换元，每个主值 \(q_\alpha\in[-\pi,\pi]\)。任意固定方向都是这个整数基的整数线性组合，因此
\[
|\widehat{\mathscr D}(p)|
=\prod_a|e^{ip\cdot w_a}-1|
\le C_{\mathscr D}|q|^m.
\]
对于 \(2s>3+2m\)，点测试代价为
\[
\begin{aligned}
\|A_{R,s}^{-1/2}\mathscr D^*\delta_x\|_2^2
&\le
C_{\mathscr D,s}R^{-3-2m}
\int_{\mathbb R^3}
\frac{|\xi|^{2m}}{1+c_s|\xi|^{2s}}\,d\xi\\
&\le C_{\mathscr D,s}R^{-3-2m}.
\end{aligned}
\tag{ED16}
\]

两端阶数为 \(m,n\) 时取 \(s=\max(m,n)+2\)。结合 (ED15)、(ED16)，得到
\[
R^{-(3+2m)/2}\,R\,R^{-(3+2n)/2}
=R^{-2-m-n},
\]
即 (ED1)。

cutoff 在全部固定差分采样点等于一，左端正是实际原核的差分。选择这些点以后再扩大 \(R\)，便保证支集条件。有限个小 \(R\) 用有界自旋和固定有限差分系数吸收到常数中。

结论没有共同阶乘常数或共同解析半径。它是所有固定阶分别成立的实际格点估计。

## 5. 能量协方差的实际谱密度

### 5.1 Dyadic 构造排除隐藏的零频原子

定义矩阵序列
\[
C(r)_{ij}=\operatorname{Cov}(\epsilon_i(r),\epsilon_j(0)).
\]
取一个光滑 dyadic 格点分割 \(1=\sum_{\nu\ge0}\chi_\nu\)，其中 \(\chi_0\) 为固定有限局部项，而 \(\nu\ge1\) 的支集满足
\(|r|_\infty\asymp R_\nu=2^\nu\)。令 \(C_\nu=\chi_\nu C\)。

(ED1) 及离散 Leibniz 给每个固定 \(q\) 和坐标方向 \(e_a\)
\[
\|C_\nu\|_{\ell^1}\le CR_\nu,\qquad
\|\nabla_{e_a}^{\,q}C_\nu\|_{\ell^1}
\le C_qR_\nu^{1-q}.
\tag{ED17}
\]

令
\[
\vartheta(p)=
\left(\sum_{a=0}^2|e^{ip_a}-1|^2\right)^{1/2}.
\]
在主值 torus 立方体上，它与 \(|p|\) 可比。选择
\(|e^{ip_a}-1|\ge\vartheta(p)/\sqrt3\) 的坐标，离散分部求和得到
\[
\|\widehat C_\nu(p)\|
\le C_qR_\nu(1+R_\nu\vartheta(p))^{-q}.
\tag{ED18}
\]

对于 \(q>3\)，积分右侧给
\[
\|\widehat C_\nu\|_{L^1(\mathbb T^3)}
\le C_qR_\nu^{-2}.
\tag{ED19}
\]
所以这些 Fourier 多项式在 \(L^1\) 中绝对求和，得到矩阵函数
\[
F_\epsilon(p)=\sum_{\nu\ge0}\widehat C_\nu(p).
\]

它的 Fourier 系数准确等于完整 \(C(r)\)。这是完整谱表示，不只是 \(p\ne0\) 处的一个代表；(ED19) 排除了附加的零频原子或其他奇异谱质量。

### 5.2 点态谱上界与正性

对 \(p\ne0\)，以 \(R_\nu\vartheta(p)\le1\) 与 \(>1\) 分开求和 (ED18)，得
\[
\|F_\epsilon(p)\|\le C\vartheta(p)^{-1}.
\tag{ED20}
\]

同样，对任意固定多重指标 \(\alpha\)，先对
\(r^\alpha C_\nu(r)\) 使用 (ED17) 的乘积版本，可得
\[
\|\partial_p^\alpha\widehat C_\nu(p)\|
\le
C_{\alpha,q}R_\nu^{1+|\alpha|}
(1+R_\nu\vartheta(p))^{-q}.
\]
选择充分大的固定 \(q\) 后求和，得到
\[
\|\partial_p^\alpha F_\epsilon(p)\|
\le
C_\alpha\vartheta(p)^{-1-|\alpha|},
\qquad p\ne0.
\tag{ED21}
\]
因此谱密度在去掉零频点的 torus 上光滑。

实际普通协方差使每个有限源的 Fourier 二次形式非负。由于上述 \(L^1\) 函数已恢复全部 Fourier 系数，三角多项式测试的稠密性给
\(F_\epsilon(p)\succeq0\) 几乎处处；去零频处的连续性又使该处逐点非负。

还可复用 [bulk-improvement.md](bulk-improvement.md) 命题 1.1 的更强下界。对任意有限最近邻实 source \(h\)，每条正向标记边只出现一次，故其收集后平方和恰为 \(\sum_{x,i}|h_i(x)|^2\)，且
\[
\operatorname{Var}\epsilon(h)
\ge c_\beta\sum_{x,i}|h_i(x)|^2,
\qquad
c_\beta=\frac{e^{-24\beta_c}}{85}>0.
\]
该方差常数与源幅度及支撑无关；有限能量证明中的幅度限制只影响特征函数估计的 \(t\) 区间。对实虚部相加可得复 source 版本。用同一 Fourier 测试论证得到

\[
\boxed{
c_\beta I\preceq F_\epsilon(p)
\preceq C\vartheta(p)^{-1}I
\quad\text{几乎处处。}
}
\tag{ED22}
\]

没有给零测集上的零频纤维强行赋值。

### 5.3 对任意有限源的半阶预算

采用
\(\widehat h(p)=\sum_xe^{-ip\cdot x}h(x)\)
及相应 Fourier 约定，(ED22) 给

\[
\boxed{
\operatorname{Var}\epsilon(h)
\le
C\int_{\mathbb T^3}
\vartheta(p)^{-1}|\widehat h(p)|^2
\,\frac{dp}{(2\pi)^3}.
}
\tag{ED23}
\]

这是无条件实际模型的全有限-source 二次形式界。右端对有限源可积，但并不是有界 \(\ell^2\) 乘子，因而与 §2 的警告一致。

若 \(h_i=\sum_a\nabla_{e_a}^*u_{ia}\)，Fourier Cauchy–Schwarz 给
\[
\operatorname{Var}\epsilon(h)
\le
C\int\vartheta(p)
\sum_{i,a}|\widehat u_{ia}(p)|^2\,dp.
\tag{ED24}
\]
若 \(h_i=\sum_{a,b}\nabla_{e_a}^*\nabla_{e_b}^*v_{iab}\)，则
\[
\operatorname{Var}\epsilon(h)
\le
C\int\vartheta(p)^3
\sum_{i,a,b}|\widehat v_{iab}(p)|^2\,dp
\le C'\sum_{i,a,b}D(v_{iab}),
\tag{ED25}
\]
其中 \(D(f)=\sum_{x,a}|\nabla_{e_a}f(x)|^2\)。最后一步只用 torus 上 \(\vartheta\) 有界。这些是有符号 source 的真实二次形式估计，不能由对系数逐项取绝对值的形式梯度计数替代。

## 6. 条件输入、对称场与标量能量

从本节开始，凡涉及更强 \(Q\)、前向锚点或改进场的指数与 Dirichlet 接触结论，均额外假定冻结稿
[dirichlet-fusion-transfer.md](dirichlet-fusion-transfer.md)
中完整双源假设 **(HQ)**：

\[
\left|
\operatorname{Cov}(Q(h),Q(g))
-\kappa\langle Ph,Pg\rangle
\right|
\le C_H D(Ph)^{1/2}D(Pg)^{1/2}.
\tag{HQ}
\]

该输入本身仍未作为本 unit 已批准的实际定理。本稿采用的是已独立复核的条件传递步骤，不以论坛摘要替代完整来源。

定义
\[
K_i(x)=\frac{B_i(x)+B_i(x-e_i)}2,\qquad
E(x)=\frac13\sum_iK_i(x)-m_c,\qquad
Q_i(x)=K_i(x)-m_c-E(x).
\tag{ED26}
\]
于是 \(Q=PK\)、\(\sum_iQ_i=0\)，其中
\(P=I-\boldsymbol1\boldsymbol1^{\mathsf T}/3\)。

无条件的 (ED1) 立即传给 \(E\)-\(E\)、\(E\)-\(\epsilon\) 等有限线性组合。由 (HQ) 条件传递，已有
\[
Q\!-\!Q:\ r^{-5-m-n},
\qquad
Q\!-\!\epsilon:\ r^{-7/2-m}
\tag{ED27}
\]
的全部固定阶版本。

后文会遇到不同方向组成的固定差分字。它们也在同一个条件传递证明的范围内：把其中点测试的
\(|e^{ip\cdot w}-1|^m\)
替换成
\(\prod_a|e^{ip\cdot w_a}-1|\le C|q|^m\)。
带 Dirichlet 权重的积分仍由
\[
R^{-5-2m}\int
\frac{(1+|\xi|^2)|\xi|^{2m}}
     {1+c|\xi|^{2s}}\,d\xi
\]
控制，只需 \(s\ge m+3\)。两端版本取
\(s\ge\max(m,n)+3\)。单 \(Q\) 的目标端差分可由平移不变性移到 \(Q\) 端，作为这个固定差分字处理。这一步无需新的概率输入。

因此 (ED27) 也控制 \(Q\)-\(E\)、\(E\)-\(Q\) 的任意固定两端差分，总阶数每增加一便再获得 \(r^{-1}\)。

## 7. 前向锚点的精确标量后裔

由 (ED26) 与 (ED3)，逐配置准确有
\[
K_i-m_c=(I-\tfrac12D_i^-)\epsilon_i.
\]
所以
\[
\epsilon_i=E+Q_i+\tfrac12D_i^-\epsilon_i.
\]
再把右端最后一个 \(\epsilon_i\) 代入同一个恒等式，得到有限的精确展开
\[
\boxed{
\epsilon_i
=
E+Q_i+\frac12D_i^-(E+Q_i)
+\frac14(D_i^-)^2\epsilon_i.
}
\tag{ED28}
\]

这里没有使用无限逆算子，没有在 \(p_i=\pi\) 附近除以一个消失的平均乘子，也没有把最后一项当作不存在。

对 \(i\ne j\)，记
\[
\begin{aligned}
q_{ij}&=Q_i-Q_j,\\
L_{ij}&=\tfrac12(D_i^--D_j^-),\\
J_{ij}&=\tfrac12(D_i^-Q_i-D_j^-Q_j),\\
R_{ij}&=\tfrac14[(D_i^-)^2\epsilon_i-(D_j^-)^2\epsilon_j].
\end{aligned}
\tag{ED29}
\]
则
\[
\boxed{d_{ij}=q_{ij}+L_{ij}E+J_{ij}+R_{ij}.}
\tag{ED30}
\]

这识别了前向公共锚点额外携带的第一阶标量能量后裔 \(L_{ij}E\)。恒等式在全部格点、所有碰撞位置和每个自旋配置上成立；它本身不需要 (HQ)。

### 7.1 条件协方差层与精确余项

额外假定 (HQ)，令
\[
H_{ij}=d_{ij}-L_{ij}E=q_{ij}+J_{ij}+R_{ij}.
\tag{ED31}
\]
由 (ED1)、(ED27) 逐项计算，得到：

| 配对 | 每端额外固定差分之前的上界 |
|---|---:|
| \(q\)-\(q\) | \(Cr^{-5}\) |
| \(q\)-\(J\) | \(Cr^{-6}\) |
| \(J\)-\(J\) | \(Cr^{-7}\) |
| \(q\)-\(R\) | \(Cr^{-11/2}\) |
| \(J\)-\(R\) | \(Cr^{-13/2}\) |
| \(R\)-\(R\) | \(Cr^{-6}\) |
| \(H\)-\(H\) | \(Cr^{-5}\) |
| \(H\)-\(E\) 或 \(H\)-\(\epsilon\) | \(Cr^{-7/2}\) |

每个表项都来自准确的有限差分算符。例如 \(R\)-\(R\) 使用实际能量核的四个差分；\(q\)-\(R\) 使用条件 \(Q\)-单键混合核的两个差分。任意另外固定的两端总差分阶 \(m+n\)，会在这些指数上再增加 \(m+n\)。

令
\(C_E(x,y)=\operatorname{Cov}(E(x),E(y))\)。
由 (ED30)、(ED31)，

\[
\boxed{
\operatorname{Cov}(d_{ij}(x),d_{k\ell}(y))
=
L_{ij,x}L_{k\ell,y}C_E(x,y)
+\mathcal R_{ij,k\ell}(x,y),
}
\tag{ED32}
\]
\[
|\mathscr D_x\mathscr E_y\mathcal R_{ij,k\ell}(x,y)|
\le C_{\mathscr D,\mathscr E}r^{-9/2-m-n}.
\tag{ED33}
\]

因为交叉项 \(LE\)-\(H\) 为 \(r^{-9/2}\)，而 \(H\)-\(H\) 为 \(r^{-5}\)。标量项本身被实际 (ED1) 控制为 \(r^{-4}\)，这证明 (ED2) 的第一项及其全阶版本。

类似地，用一次
\(\epsilon_k=E+Q_k+\tfrac12D_k^-\epsilon_k\)，得

\[
\boxed{
\operatorname{Cov}(d_{ij}(x),B_k(y))
=
L_{ij,x}C_E(x,y)+\mathcal S_{ij,k}(x,y),
}
\tag{ED34}
\]
\[
|\mathscr D_x\mathscr E_y\mathcal S_{ij,k}(x,y)|
\le C_{\mathscr D,\mathscr E}r^{-7/2-m-n}.
\tag{ED35}
\]

这证明条件 \(d\)-单键的 \(r^{-3}\) 全阶界。

(ED32)、(ED34) 是有精确受控余项的实际核分解，并未宣称标量项非零、具有精确幂律或达到这些上界。它们只说明，给定已证明的估计层，唯一可能在所列较慢量级出现的项已经被隔离出来。

### 7.2 局部改进

\(H_{ij}\) 是一个明确的有限程真实键可观测量：从 \(d_{ij}\) 减去 (ED31) 的标量后裔，不需要任何不可观测的连续场。条件 (HQ) 下，
\[
|\mathscr D_x\mathscr E_y
\operatorname{Cov}(H_{ij}(x),H_{k\ell}(y))|
\le C_{\mathscr D,\mathscr E}r^{-5-m-n},
\tag{ED36}
\]
\[
|\mathscr D_x\mathscr E_y
\operatorname{Cov}(H_{ij}(x),B_k(y))|
\le C_{\mathscr D,\mathscr E}r^{-7/2-m-n}.
\tag{ED37}
\]

未经这个实际减项，不能把共同中心 \(Q\) 的 \(r^{-5}\) 直接赋予前向 \(d\)。所有改进指数在本稿中继续明确依赖 (HQ)。

## 8. 改进场的双源接触形式与反射预算

为了同时处理三个无迹分量，定义
\[
O=P\epsilon,\qquad
\mathcal L=\tfrac12P D^-\boldsymbol1,\qquad
\mathcal H=O-\mathcal L E,
\]
其中 \(D^-=\operatorname{diag}(D_0^-,D_1^-,D_2^-)\)。于是
\(H_{ij}=\mathcal H_i-\mathcal H_j\)。矩阵版 (ED28) 为
\[
\mathcal H=M Q+R\epsilon,
\quad
M=P+\tfrac12P D^-P,
\quad
R=\tfrac14P(D^-)^2.
\tag{ED38}
\]

### 8.1 条件接触界保留同一个系数

以下仍额外假定 (HQ)。其条件 \(Q\)-\(\epsilon\) 点核 \(r^{-7/2}\) 在三维绝对可和，故交叉谱密度 \(F_{Q\epsilon}\) 在整个 torus 连续且有界。

写
\[
\delta_i(p)=1-e^{-ip_i},
\quad D(p)=\operatorname{diag}\delta_i(p),
\quad
M(p)=P+\tfrac12P D(p)P,
\quad
R(p)=\tfrac14P D(p)^2.
\]
有 \(\|D(p)\|\le\vartheta(p)\)、
\(\|R(p)\|\le C\vartheta(p)^2\)。
(ED38) 的协方差密度准确为
\[
\begin{aligned}
F_{\mathcal H}
={}&M F_QM^*
+M F_{Q\epsilon}R^*
+R F_{\epsilon Q}M^*
+R F_\epsilon R^*.
\end{aligned}
\tag{ED39}
\]

(HQ) 给
\(F_Q=\kappa P+O(\vartheta^2)\)。
能量谱 (ED22) 给
\[
\|R F_\epsilon R^*\|\le C\vartheta^3\le C'\vartheta^2.
\]
交叉谱有界给中间两项 \(O(\vartheta^2)\)。接触部分满足
\[
M\kappa P M^*-\kappa P
=
\tfrac\kappa2 P(D+D^*)P
+\tfrac\kappa4PDPD^*P
=O(\vartheta^2),
\]
因为
\(\delta_i+\overline{\delta_i}=|1-e^{ip_i}|^2\)。

所以
\[
\boxed{
\|F_{\mathcal H}(p)-\kappa P\|
\le C\vartheta(p)^2.
}
\tag{ED40}
\]
它等价于对全部有限源的双 Dirichlet 接触余项界
\[
\left|
\operatorname{Cov}(\mathcal H(h),\mathcal H(g))
-\kappa\langle Ph,Pg\rangle
\right|
\le C D(Ph)^{1/2}D(Pg)^{1/2}.
\tag{ED41}
\]

这不是从点核 \(r^{-5}\) 不加检查地推出二次频率余项；那个边界指数本身可能产生对数。这里实际使用了精确局部展开、(HQ) 的原二次余项、绝对可和交叉核和新的能量谱界，保留了同一个接触系数 \(\kappa\)。

### 8.2 反射预算直接从实际源证明

\(\mathcal H\) 不具有 \(Q\) 那样简单的中心反射变换。因此不能只凭 (ED41) 就把反射后的 \(\mathcal H(h)\) 假装成同一个普通 profile 的源。

取一个原生反射，假设 (ED38) 展开的全部自旋端点都严格位于正半空间。由准确的源伴随式，
\[
\mathcal H(h)=Q(M^*h)+\epsilon(R^*h).
\]

对第一个项，中心对称 \(Q\) 的 (HQ) 反射界与有限差分乘子的有界性给
\[
\|Q(M^*h)\|_\theta^2
\le C_H D(M^*h)\le C D(h).
\]
对第二个项，实际普通能量谱界给
\[
\operatorname{Var}\epsilon(R^*h)
\le C\int\vartheta^{-1}\vartheta^4|\widehat h|^2\,dp
\le C D(h).
\]
普通 Cauchy–Schwarz 控制其 OS 范数，再用三角不等式，得到

\[
\boxed{
\|\mathcal H(h)\|_\theta^2\le C D(h).
}
\tag{ED42}
\]

所有实际送入 \(Q\) 的 profile 仍有限支撑，且展开支集的正侧条件已明确；没有对非中心场擅自假定新反射协变。对 \(H_{ij}\) 的有限源有同样结论。

## 9. 精确的实际耦合实现与非零自响应

### 9.1 任意对称无迹源的精确实现

令 \(h=(h_0,h_1,h_2)\) 为任意有限实 profile，逐锚点满足 \(\sum_i h_i=0\)。定义实际前向键系数
\[
g_i(x)=\frac{h_i(x)+h_i(x+e_i)}2.
\tag{ED43}
\]
有限求和换元给逐配置恒等式
\[
\boxed{
\sum_{x,i}g_i(x)\epsilon_i(x)=Q(h).
}
\tag{ED44}
\]

因此相应实际有限耦合变形的指数密度、全部观测响应、反射范数和所有混合 OS 内积都完全相同。若某个 \(Q(h)\) 对指定分离 packet 的响应非零，这个实现准确保持该数值及归一化无关的证书比值，不产生近似误差。

它不制造尚未证明的分离非零响应。用途是把已经选定的对称 source 落实成明确的真实最近邻耦合，而不在锚点转换中丢失它。

由于逐点 \(\sum_i h_i=0\)，系数的前向迹为
\[
\sum_i g_i(x)
=\frac12\sum_i\nabla_{e_i}h_i(x).
\tag{ED45}
\]
这是一项明确的一阶标量耦合 profile。其空间总和为零，但并非逐点为零。

若把 \(g\) 再逐点投影成 \(Pg\)，准确改变的可观测量为
\[
\boxed{
\epsilon(Pg)
=
Q(h)-\frac12\sum_x
\left[\sum_i\nabla_{e_i}h_i(x)\right]E_{\rm out}(x),
\quad
E_{\rm out}=\tfrac13\sum_i\epsilon_i.
}
\tag{ED46}
\]
这又给出锚点转换过程中标量泄漏的一个完全源级公式。未经核算不能删去它。

### 9.2 非零紧支约束源

若还要求 \(g\) 逐点无迹，只需给对称 profile 加上精确约束
\[
\sum_i\nabla_{e_i}h_i=0.
\tag{ED47}
\]

对任意有限标量 profile \(\varphi\)，取
\[
\begin{aligned}
h_0&=(\nabla_{e_1}-\nabla_{e_2})\varphi,\\
h_1&=(\nabla_{e_2}-\nabla_{e_0})\varphi,\\
h_2&=(\nabla_{e_0}-\nabla_{e_1})\varphi.
\end{aligned}
\tag{ED48}
\]
差分交换使迹约束和 (ED47) 逐点成立。取一个单点 \(\varphi\) 已给非零有限例；取
\(\varphi_R(x)=R\phi(x/R)\)、非平凡 \(\phi\in C_c^\infty\)，给有界的宏观 profile，且
\[
D(h_R)=O(R),\qquad
\|\nabla h_R\|_\infty=O(R^{-1}).
\]
(ED43) 仍逐点无迹，并精确实现同一 \(Q(h_R)\)。

相反，若只用两个方向的共同 profile
\(h_i=f,h_j=-f,h_k=0\)，(ED47) 要求
\[
(\tau_{e_i}-\tau_{e_j})f=0.
\]
有限支撑下，这迫使 \(f=0\)：它使 \(f\) 沿无限方向 \(e_i-e_j\) 恒定。对 \(\ell^2\) profile 也一样。因此非零的紧支两方向共同 profile 不能同时满足这个额外约束。可选择三方向 profiles，或保留 (ED45) 所需的明确标量调整；不能用一个不存在的紧支解消掉泄漏。

这里只讨论这两个精确约束。再加其他 Hessian 或反射兼容条件的可解性由 root 的互补研究单独处理，不能从 (ED48) 自动推出。

### 9.3 严格非零的普通自响应

(ED43) 在有限 profile 类上是单射：若
\(h_i(x)+h_i(x+e_i)=0\) 于全部 \(x\)，则沿每条无限坐标线交替的有限支撑序列只能为零。

因此非零的有限 \(h\) 给至少一个非零 \(g_e\)。设 \(S\) 包含全部源边端点，\(M_S\) 为与 \(S\) 相接的最近邻边数。有限能量给任意外部配置条件下、每个内部自旋赋值 \(\eta\) 的下界
\[
\mu_c(\sigma_S=\eta\mid\sigma_{S^c})
\ge 2^{-|S|}e^{-2\beta_cM_S}.
\tag{ED49}
\]
因为任意两个内部赋值的条件哈密顿量之差至多 \(2\beta_cM_S\)。

不同无向键的 Walsh 单项式 \(\sigma_u\sigma_v\) 在均匀自旋 law 中相互正交，且都正交于常数。因此对每个实常数 \(t\)，
\[
\mathbb E_{\mu_c}
\left|\sum_e g_eB_e-t\right|^2
\ge
e^{-2\beta_cM_S}
\left(\sum_e g_e^2+t^2\right).
\]
取 \(t=\mathbb E_{\mu_c}\sum_e g_eB_e\)，得到
\[
\boxed{
\operatorname{Var}_{\mu_c}Q(h)
\ge e^{-2\beta_cM_S}\sum_e g_e^2>0.
}
\tag{ED50}
\]

有限 source 的真实 Gibbs 微分因而给
\[
\left.\frac{d}{d\lambda}
\mathbb E_{\beta_c+\lambda g}Q(h)\right|_{\lambda=0}
=
\operatorname{Var}_{\mu_c}Q(h)>0.
\tag{ED51}
\]
对充分小实 \(\lambda\)，全部耦合仍非负，实际自由穷竭密度与有限指数倾斜准确一致。

以上给出一个不依赖颜色选择的直接有限集复核。复用 [bulk-improvement.md](bulk-improvement.md) 命题 1.1 还给支撑一致的更强版本
\[
\boxed{
\operatorname{Var}_{\mu_c}Q(h)
=\operatorname{Var}_{\mu_c}\epsilon(g)
\ge c_\beta\sum_e g_e^2>0,
\qquad h\ne0\text{ 为有限 source。}
}
\tag{ED52}
\]
这个既有有限能量下界并非本稿新发现。它说明精确重锚点确实保留普通非零自响应；自响应与源重叠，不是 N/F 所需的分离 packet 正幅度，也不构成新的临界非高斯证书。

若另加 (HQ)，还可定位其普通接触系数的严格正性。令
\(A(p)=\operatorname{diag}((1+e^{-ip_i})/2)\)，则精确中心对称恒等式给
\(F_Q(p)=P A(p)F_\epsilon(p)A(p)^*P\)。由 (ED22)，
\[
F_Q(p)\succeq c_\beta P A(p)A(p)^*P.
\]
(HQ) 使左端在 \(p\to0\) 时趋于 \(\kappa P\)，而 \(A(p)\to I\)，故
\(\kappa\ge c_\beta>0\)。这仍只是普通接触纤维的结论，未给分离反射范数的下界。

## 10. 尺度预算、接触项与原题边界

对有界系数、\(O(R^3)\) 个锚点和固定比例反射间隙，条件 (HQ) 下的绝对点核给

| 实际 source | 反射范数平方的已证明上界 |
|---|---:|
| 原前向键差体源 \(d(h_R)\) | \(CR^2\) |
| 改进体源 \(H(h_R)\) | \(CR\) |
| 中心对称源 \(Q(h_R)\) | \(CR\) |

后两项还可直接由相应 Dirichlet 源界获得。若 \(R\asymp a^{-1}\)，最好的这一组上界仍为 \(O(a^{-1})\)，尚非有限应力范数。

(ED30)、(ED44)、(ED46) 是全配置精确恒等式，因而在碰撞及有限接触位置也成立；但本稿未构造它们的连续场极限、指定重整化系数或穷尽所有允许的算符混合。离碰撞幂界不会自动识别这些接触分布的缩放极限。

保留的实际进展为：

1. 没有额外幂律或 law 前提的中心化能量全固定差分层；
2. 由该层推出的全谱 \(L^1\) 表示和半阶有符号源预算；
3. 明示 (HQ) 下带受控余项的前向键标量后裔分解；
4. 有明确有限程定义、同一接触系数及 Dirichlet 反射预算的改进场；
5. 准确保持全部响应的真实前向耦合实现，以及非零紧支三方向约束源。

实际 (HQ) 已在本批独立证明并批准。仍缺的是原题的非零固定幂全序列极限、真实分离响应的正幅度、有限重整化应力范数、Ward 作用及共形识别。本稿没有以普通自响应的严格正性替代其中任何一项。
