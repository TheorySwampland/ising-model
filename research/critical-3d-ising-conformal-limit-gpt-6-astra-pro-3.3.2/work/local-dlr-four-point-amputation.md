# 有限图 DLR 对一腿四点截肢的局部控制

日期：2026-10-06。归一化分支的独立工作稿，供另一分支审查。只写本 scratch 文件；其他 unit 均只读。

## 0. 本批次结论和研究边界

本稿证明两个无条件有限图结论，均允许图的其余部分存在任意重叠圈和任意非负两体耦合。

* 一个度至多二的顶点，其一腿四点截肢的任意三源分量非负；源不含该顶点时，该分量精确为零。源含该顶点时，有一个显式 GKS 协方差公式。
* 一个恰有三个正耦合邻居的顶点，对“这三个邻居恰为三源”的一腿四点截肢分量严格为正，并等于一个三次单项式的线性回归残差方差乘正系数。该结论还有只依赖局部耦合的正下界。

这没有证明一般图的逐项三源 cone，没有证明任意源的一腿传播不等式，也没有证明任何未知临界指数中心下的尺度单调性。特别地，本稿没有给出实际三维临界 Ising Gaussian 方差中的 \(v_N-u_N\) 新控制。已有 \(v_N>c>0\)、体积中心接触项正性以及精确 Laplace 结构，并不使 \(\dot k_N=2(v_N-u_N)\) 获得符号，也不使 \(\int(k_{e^t}-\kappa)\,dt\) 收敛。

本批次最初拟议的 massive lattice Green 正混合排除机制，已完整存在于原 unit 的 `normalization-cycle-obstruction.md`，包括精确格点 RP/MMS、正轴向 transfer、临界易感度和相关 DCP 数值下界的核对。已停止该重复方向；本稿不再次制造慢变或周期比较模型，也不把那些比较模型称为 Ising 反例。这些构造没有被核验为指定最近邻 Ising 的 Gibbs 态；本稿不从它们推断原生四点量。

## 1. 定义和最基本的局部残差恒等式

设 \(\mathcal G=(V,E)\) 为有限简单图，

\[
\mu(\sigma)=Z^{-1}\exp\!\left(\sum_{ij\in E}J_{ij}\sigma_i\sigma_j\right),
\qquad \sigma\in\{-1,1\}^V,\quad 0\le J_{ij}<\infty.
\]

零场保证所有奇数次矩为零。令

\[
G_{ij}=\mathbb E[\sigma_i\sigma_j],\qquad Q=G^{-1},
\]

\[
D^{abc}_z=-U_4(z,a,b,c)
=G_{za}G_{bc}+G_{zb}G_{ac}+G_{zc}G_{ab}
-\mathbb E[\sigma_z\sigma_a\sigma_b\sigma_c],
\qquad \Gamma^{abc}=QD^{abc}.
\tag{1.1}
\]

这里“截肢”仅指矩阵 \(Q\) 作用在第一个空间指标；它不是对两个自由指标组成的四点核做 PSD 判断。有限耦合给出全支撑；对任何非零实向量 \(r\)，线性多项式 \(r\cdot\sigma\) 不恒为零，故 \(r^TGr>0\)，逆矩阵确实存在。

固定顶点 \(x\)，定义

\[
m_x=\mathbb E[\sigma_x\mid \sigma_{V\setminus\{x\}}]
=\tanh\!\left(\sum_{i\sim x}J_{xi}\sigma_i\right),
\quad \epsilon_x=\sigma_x-m_x,
\quad \tau_x=\mathbb E[1-m_x^2]>0.
\tag{1.2}
\]

对任意只依赖其余自旋的函数 \(H\)，条件期望直接给出 \(\mathbb E[\epsilon_xH]=0\)。因而

\[
\mathbb E[\epsilon_x\sigma_z]=\tau_x\mathbf1_{z=x},
\qquad \mathbb E[\epsilon_x^2]=\tau_x.
\tag{1.3}
\]

在 \(L^2(\mu)\) 中，将 \(\epsilon_x\) 正交投影到全部单自旋的线性张成空间，得到

\[
\operatorname{Proj}_{\mathrm{span}\{\sigma_z:z\in V\}}\epsilon_x
=\tau_x\sum_zQ_{xz}\sigma_z.
\tag{1.4}
\]

其平方范数为 \(\tau_x^2Q_{xx}\)，所以

\[
0<\tau_xQ_{xx}\le1.
\tag{1.5}
\]

(1.2)–(1.5) 都是直接 DLR 和有限维正交投影恒等式，不以任何一般 M-matrix 声称为前提。

## 2. 度至多二：任意三源的局部分量均非负

### 定理 2.1

若 \(x\) 的邻居为 \(u,v\)，允许其中一条或两条耦合为零，则

\[
m_x=A\sigma_u+B\sigma_v,
\]

\[
A=\frac{\tanh(J_{xu}+J_{xv})+\tanh(J_{xu}-J_{xv})}{2}\ge0,
\quad
B=\frac{\tanh(J_{xu}+J_{xv})-\tanh(J_{xu}-J_{xv})}{2}\ge0.
\tag{2.1}
\]

若只有一个邻居，则取 \(B=0\)；孤立顶点取 \(A=B=0\)。令 \(\tau=\tau_x\)。精确逆协方差行是

\[
Q_{xz}=\tau^{-1}
\big(\mathbf1_{z=x}-A\mathbf1_{z=u}-B\mathbf1_{z=v}\big).
\tag{2.2}
\]

对任意三源 \(a,b,c\)，包括重复指标，

\[
\Gamma^{abc}_x\ge0.
\tag{2.3}
\]

当 \(a,b,c\) 两两不同且 \(x\notin\{a,b,c\}\) 时，\(\Gamma^{abc}_x=0\)。当三源为两两不同的 \(x,b,c\) 时，

\[
\boxed{\displaystyle
\Gamma^{xbc}_x=
\frac{2AB}{\tau}
\operatorname{Cov}(\sigma_u\sigma_v,\sigma_b\sigma_c)\ge0.}
\tag{2.4}
\]

### 证明

(2.1) 由四种邻居配置直接验证；非负性来自 \(\tanh\) 的奇性与单调性。将 (1.3) 写成行向量等式，

\[
(e_x^T-Ae_u^T-Be_v^T)G=\tau e_x^T,
\]

右乘 \(Q\) 即为 (2.2)。因此 \(\tau\Gamma^{abc}_x\) 等于 \(-\operatorname{cum}(\epsilon_x,\sigma_a,\sigma_b,\sigma_c)\)。若三个源都不含 \(x\)，每个出现 \(\epsilon_x\) 的期望均由条件均值为零而消失。

若三源为 \(x,b,c\)，且 \(b,c\ne x\)，(1.3) 给出

\[
\begin{aligned}
\tau\Gamma^{xbc}_x
&=-\mathbb E[\epsilon_x\sigma_x\sigma_b\sigma_c]+\tau G_{bc}\\
&=-\operatorname{Cov}(1-m_x^2,\sigma_b\sigma_c)\\
&=2AB\operatorname{Cov}(\sigma_u\sigma_v,\sigma_b\sigma_c).
\end{aligned}
\]

最后一步使用 \(m_x^2=A^2+B^2+2AB\sigma_u\sigma_v\)。GKS 单项式协方差非负给出 (2.4)。它也允许 \(b,c\) 与 \(u,v\) 重合。

重复源无需条件计算。若源为 \(a,a,b\)，\(\sigma_a^2=1\) 直接给出

\[
D^{aab}_z=2G_{ab}G_{za},\qquad
\Gamma^{aab}=2G_{ab}e_a\ge0.
\tag{2.5}
\]

这包括 \(a=b\)，并覆盖所有重复模式。证毕。

### 所用 GKS 特例的自包含证明

这里仅用零场有限两体铁磁模型的 \(\operatorname{Cov}(\sigma_A,\sigma_B)\ge0\)。取两个独立副本 \(\sigma,\sigma'\)，置 \(t_i=(\sigma_i+\sigma_i')/2\)、\(q_i=(\sigma_i-\sigma_i')/2\)。每个站点的 \((t_i,q_i)\) 在 \((1,0),(-1,0),(0,1),(0,-1)\) 上均匀取值，而双副本相互作用为

\[
\exp\!\left(2\sum_{ij}J_{ij}(t_it_j+q_iq_j)\right).
\]

把指数展开成幂级数，所有系数非负。基准乘积测度下，每个 \(t,q\) 单项式的积分要么为零，要么为非负数，因此在相互作用测度下也有这一性质。又

\[
\sigma_A-\sigma_A'
=2\sum_{\substack{S\subset A\\|S|\text{ odd}}}q_S t_{A\setminus S},
\]

系数全部非负，故

\[
2\operatorname{Cov}(\sigma_A,\sigma_B)
=\mathbb E[(\sigma_A-\sigma_A')(\sigma_B-\sigma_B')]\ge0.
\]

重合指标先用 \(\sigma_i^2=1\) 约去即可。有限图允许绝对收敛展开，故没有极限交换问题。

## 3. 度三：邻居三源的严格正分量

### 定理 3.1

设 \(x\) 恰有三个邻居 \(a,b,c\)，且三个耦合 \(\alpha=J_{xa},\beta=J_{xb},\gamma=J_{xc}\) 严格为正、有限。其余图和耦合只须满足 §1。

令 \(P=\sigma_a\sigma_b\sigma_c\)、\(v_z=\mathbb E[\sigma_zP]\)，并定义它对全部单自旋的线性回归残差

\[
R=P-v^TQ\sigma,\qquad \mathcal R=\mathbb E[R^2]=1-v^TQv>0.
\tag{3.1}
\]

则对三源 \((a,b,c)\)，

\[
\boxed{\displaystyle
\Gamma^{abc}_x=
\frac{-d}{\tau_x}\mathcal R>0,}
\tag{3.2}
\]

其中 \(d\) 是局部条件均值的三次 Walsh 系数：

\[
m_x=A_a\sigma_a+A_b\sigma_b+A_c\sigma_c+d\sigma_a\sigma_b\sigma_c,
\tag{3.3}
\]

\[
\begin{aligned}
d&=\frac14\big[\tanh(\alpha+\beta+\gamma)-\tanh(\alpha+\beta-\gamma)
-\tanh(\alpha-\beta+\gamma)+\tanh(\alpha-\beta-\gamma)\big]\\
&=-\frac{\sinh(2\alpha)\sinh(2\beta)\sinh(2\gamma)}
{[\cosh(2(\alpha+\beta))+\cosh(2\gamma)]
[\cosh(2(\alpha-\beta))+\cosh(2\gamma)]}<0.
\end{aligned}
\tag{3.4}
\]

这里分母中相邻两个方括号表示相乘。

### 证明

零场局部 \(\tanh\) 函数为奇函数，所以在三变量离散立方体上，其 Walsh 展开只有三个一次项和一个三次项，得到 (3.3)。设

\[
h(s)=\tanh(s+\gamma)-\tanh(s-\gamma)
=\frac{2\sinh(2\gamma)}{\cosh(2s)+\cosh(2\gamma)}.
\]

它是偶函数，并随 \(|s|\) 严格递减。\(d=[h(\alpha+\beta)-h(\alpha-\beta)]/4\)，这既证明严格负号，也直接化简为 (3.4)。此外，逐坐标单调性给出 \(A_i+d\sigma_j\sigma_k\ge0\)，从而 \(A_i\ge|d|\)；本证明的严格正结论只需 \(d<0\)。

将 (1.3) 代入 (3.3)，得

\[
\left(e_x^T-\sum_iA_i e_i^T\right)G-dv^T=\tau_xe_x^T.
\tag{3.5}
\]

由四阶 cumulant 定义，

\[
v=G_{bc}G e_a+G_{ac}G e_b+G_{ab}G e_c-D^{abc}.
\tag{3.6}
\]

右乘 \(Q\) 后，(3.5)–(3.6) 给出对所有 \(z\in V\) 的精确身份：

\[
\boxed{\displaystyle
\tau_x Q_{xz}=
\mathbf1_{z=x}-\sum_{i\in\{a,b,c\}}(A_i+dG_{jk})\mathbf1_{z=i}
+d\Gamma^{abc}_z,}
\tag{3.7}
\]

其中 \(\{j,k\}=\{a,b,c\}\setminus\{i\}\)。特别地，

\[
\tau_xQ_{xx}=1+d\Gamma^{abc}_x.
\tag{3.8}
\]

把 \(P=v^TQ\sigma+R\) 代入 \(\epsilon_x\)，并使用 (3.5)，得到正交分解

\[
\epsilon_x=\tau_x\sum_zQ_{xz}\sigma_z-dR.
\tag{3.9}
\]

残差 \(R\) 与全部单自旋正交，故 (1.3) 蕴含

\[
\tau_x=\tau_x^2Q_{xx}+d^2\mathcal R.
\tag{3.10}
\]

联合 (3.8) 即得 (3.2)。若 \(\mathcal R=0\)，全支撑将强迫三次单项式 \(\sigma_a\sigma_b\sigma_c\) 在整个离散立方体上等于一个一次多项式，与 Walsh 基的线性无关性矛盾。因此严格不等式成立。证毕。

### 局部耦合正下界

令 \(A=\{a,b,c\}\) 且

\[
S_A=\sum_{e:e\cap A\ne\varnothing}J_e.
\]

固定其余自旋后，\(A\) 上每种配置的条件概率至少为 \(2^{-3}e^{-2S_A}\)。对任意一次多项式 \(L\)（也可有常数项），均匀三维立方体上有

\[
2^{-3}\sum_{\sigma_A}(\sigma_a\sigma_b\sigma_c-L(\sigma_A))^2\ge1.
\]

将线性回归的全部其余自旋项在条件下视为一个常数，得到

\[
\mathcal R\ge e^{-2S_A},\qquad
\boxed{\displaystyle
\Gamma^{abc}_x\ge\frac{-d}{\tau_x}e^{-2S_A}\ge(-d)e^{-2S_A}>0.}
\tag{3.11}
\]

这是有限图局部的、对其余体积一致的界，只要 \(S_A\) 一致有界。三个耦合都等于 \(J\)、\(t=\tanh J\) 时，

\[
A_i=\frac{t(1+t^2)}{1+3t^2},\qquad
d=-\frac{2t^3}{1+3t^2}.
\tag{3.12}
\]

例如，在最大度六、同耦合 \(J\) 的格点子图中，\(S_A\le18J\)，所以该顶点度三且三源为它的邻居时，(3.11) 是真正的一致正界。这不适用于无限 \(\mathbb Z^3\) 的度六 bulk 顶点；不能据此声称获得临界 Gaussian 归一化所需的宏观源响应控制。

## 4. 一般逐项 cone 的缺口没有消失

### 4.1 度三的非邻居分量精确变成逆协方差符号问题

从 (3.7)，对 \(z\notin\{x,a,b,c\}\)，

\[
\Gamma^{abc}_z=\frac{\tau_x}{d}Q_{xz}.
\tag{4.1}
\]

因为 \(d<0\)，这些分量全部非负等价于该行在所有非邻居位置满足 \(Q_{xz}\le0\)。定理 3.1 只使用投影的平方范数，因此只给 (3.8) 所需的一个对角控制；一个 Gram 矩阵半正定并不自动给它每个非对角项的符号。这里不能将“条件期望单调”或一般 MTP2 直接替换成“Ising 协方差的逆矩阵是 M-matrix”。

这也说明，新结果不是原 unit 的一般 `first-zero-covariance-cone.md` 猜想的证明。该文对最多三个正源把首零点 cone 归约到所有三源 \(QD^{abc}\ge0\)；本稿证明的是部分顶点/源几何下的特定分量。原文的树证明已完整读取；它指向的后续 cactus/cube 稿本批次未重新读取完整证明，故不把那些后续稿作为输入。

### 4.2 消去度二顶点的直接归纳会出现一个减项

将 \(V=\{x\}\cup R\)，令 \(H=G_{RR}\)，且度二局部系数向量 \(c=Ae_u+Be_v\) 视为 \(R\) 上向量。由 (2.1)，

\[
G=\begin{pmatrix}1&c^TH\\Hc&H\end{pmatrix},\quad
\tau=1-c^THc,
\]

\[
Q=\begin{pmatrix}
\tau^{-1}&-c^T/\tau\\
-c/\tau&H^{-1}+cc^T/\tau
\end{pmatrix}.
\]

因此，对任何给定 \(D=D^{abc}\)，

\[
\boxed{\displaystyle
\Gamma_R=H^{-1}D_R-c\Gamma_x.}
\tag{4.2}
\]

当源不含 \(x\)，定理 2.1 给 \(\Gamma_x=0\)，消去不会引入减项。当源含 \(x\)，一般 \(\Gamma_x>0\)，(4.2) 中出现一个非负向量的减项。即使对消去后的模型有 \(H^{-1}D_R\ge0\)，也不能只凭此和 \(\Gamma_x\ge0\) 推出原图的 \(\Gamma_R\ge0\)。这是一条证明路线的精确卡点，不是一般 cone 的反例。

对于源 \((x,b,c)\)，且其余指标在 \(R\)，条件均值线性还给出 \(D_R=A D_R^{ubc}+B D_R^{vbc}\)，其中右边的 cumulant 在边缘模型上计算。度二消去后仍是铁磁两体 Ising 模型，但这一正线性组合本身同样不能抵消 (4.2) 中的接触减项；需要额外定量余量。

### 4.3 避开 \(Q\) 的一腿比较仍未证明

另一个较弱候选是

\[
D^{abc}_x\stackrel{?}{\ge}G_{xy}D^{abc}_y.
\tag{4.3}
\]

在五个指标不同的情况下，令 \(\mathbb E_{y+}\) 表示条件 \(\sigma_y=+1\)。零场对称性给出：偶次矩在此条件下保持不变，而奇次矩等于原测度中再乘 \(\sigma_y\) 的偶次矩。直接展开可得

\[
\begin{aligned}
D^{abc}_x-G_{xy}D^{abc}_y
={}&G_{bc}\operatorname{Cov}_{y+}(\sigma_x,\sigma_a)
+G_{ac}\operatorname{Cov}_{y+}(\sigma_x,\sigma_b)
+G_{ab}\operatorname{Cov}_{y+}(\sigma_x,\sigma_c)\\
&-\operatorname{Cov}_{y+}(\sigma_x,\sigma_a\sigma_b\sigma_c).
\end{aligned}
\tag{4.4}
\]

这里每个单独单项式协方差的非负性并不提供所需的和减差控制。通常 GHS 的 pinned 三点应用给的是诸如 \(D^{abc}_y\ge2G_{ya}G_{yb}G_{yc}\) 的星形下界；将它代入 (4.3) 并不能得到 (4.3) 的右边完整缺陷。本稿没有完成一个保持该完整缺陷的随机流切换注入，也没有找到精确反例。浮点小图探索没有作为证据升级为定理。

## 5. 两个精确有理校验

下面只作代数实现的独立校验；定理的证明是 §§2–3。每条边取 \(\tanh J=1/2\)，则一个配置的未归一化权重可统一取 \(3^{\#\{ij\in E:\sigma_i=\sigma_j\}}\)，所有矩和矩阵操作均为有理数。两张图都含重叠圈。

* 度三图，顶点 \(0,\ldots,5\)，边为 \((0,1),(0,2),(0,3),(1,2),(2,3),(3,1),(1,4),(2,4),(2,5),(3,5),(4,5)\)。取 \(x=0\)、三源 \((1,2,3)\)，有 \(A_i=5/14\)、\(d=-1/7\)，精确算得

\[
\tau_0=\frac{291}{1708},\quad
\mathcal R=\frac{162669}{1856291},\quad
\Gamma^{123}_0=\frac{2236}{30431},
\]

\[
Q_{04}=-\frac{1952}{91293},\qquad
\Gamma^{123}_4=\frac{776}{30431}.
\]

* 度二图，边为 \((0,1),(0,2)\) 加上 \(\{1,2,3,4,5\}\) 上的完全图。取三源 \((0,3,4)\)，有 \(A=B=2/5\)，精确算得

\[
\tau_0=\frac{45}{121},\quad
\operatorname{Cov}(\sigma_1\sigma_2,\sigma_3\sigma_4)=\frac{150}{14641},\quad
\Gamma^{034}_0=\frac{16}{1815}.
\]

同图改取三源 \((3,4,5)\) 后，\(\Gamma^{345}_0=0\)。

可用 `uv run --offline python` 执行以下完整证书；不需要外部数值依赖。

```python
from fractions import Fraction as F
from itertools import product

def moments(n, edges):
    out = [0] * (1 << n)
    for spin in product((-1, 1), repeat=n):
        wt = 3 ** sum(spin[i] == spin[j] for i, j in edges)
        for mask in range(1 << n):
            s = 1
            for i in range(n):
                if mask >> i & 1:
                    s *= spin[i]
            out[mask] += wt * s
    return [F(v, out[0]) for v in out]

def inv(a):
    n = len(a)
    m = [list(row) + [F(i == j) for j in range(n)]
         for i, row in enumerate(a)]
    for j in range(n):
        p = next(i for i in range(j, n) if m[i][j])
        m[j], m[p] = m[p], m[j]
        q = m[j][j]
        m[j] = [x / q for x in m[j]]
        for i in range(n):
            if i != j:
                q = m[i][j]
                m[i] = [x - q * y for x, y in zip(m[i], m[j])]
    return [row[n:] for row in m]

def dot(a, b):
    return sum(x * y for x, y in zip(a, b))

def calc(edges, src):
    n = 6
    M = moments(n, edges)
    def mom(*ids):
        mask = 0
        for i in ids:
            mask ^= 1 << i
        return M[mask]
    G = [[mom(i, j) for j in range(n)] for i in range(n)]
    Q = inv(G)
    a, b, c = src
    v = [mom(z, a, b, c) for z in range(n)]
    d4 = [G[z][a] * G[b][c] + G[z][b] * G[a][c]
          + G[z][c] * G[a][b] - v[z] for z in range(n)]
    return mom, G, Q, v, [dot(row, d4) for row in Q]

edges3 = [(0,1),(0,2),(0,3),(1,2),(2,3),(3,1),
          (1,4),(2,4),(2,5),(3,5),(4,5)]
mom, G, Q, v, g = calc(edges3, (1,2,3))
A, d = F(5,14), F(-1,7)
tau = 1 - A * sum(G[0][i] for i in (1,2,3)) - d * v[0]
rv = 1 - dot(v, [dot(row, v) for row in Q])
assert tau == F(291,1708) and rv == F(162669,1856291)
assert g[0] == F(2236,30431) == -d * rv / tau
for z in range(6):
    rhs = F(z == 0) + d * g[z]
    for i,j,k in ((1,2,3),(2,1,3),(3,1,2)):
        if z == i:
            rhs -= A + d * G[j][k]
    assert tau * Q[0][z] == rhs
assert Q[0][4] == F(-1952,91293) and g[4] == F(776,30431)

edges2 = [(0,1),(0,2)] + [(i,j) for i in range(1,6)
                         for j in range(i+1,6)]
mom, G, Q, v, g = calc(edges2, (0,3,4))
A = B = F(2,5)
tau = 1 - A * G[0][1] - B * G[0][2]
cov = mom(1,2,3,4) - G[1][2] * G[3][4]
assert tau == F(45,121) and cov == F(150,14641)
assert g[0] == F(16,1815) == 2 * A * B * cov / tau
assert Q[0] == [1/tau,-A/tau,-B/tau,F(0),F(0),F(0)]
assert calc(edges2, (3,4,5))[4][0] == 0
print('All rational local identities verified.')
```

## 6. 来源、完整读取范围和历史 scope

* 本稿 §§1–5 的代数、投影、局部 GKS 推导为本分支直接证明。没有借用一个尚未核对的通用逆协方差符号定理。
* 本 unit 已完整核对的 `gaussian-variance-spectral-coercivity.md`、`gaussian-contact-quantitative-lower-bound.md`、`growing-block-normalization.md` 和 `source-audit.md` 保持冻结。它们给出的原生 Gaussian 信息与本稿所缺的居中漂移信息分开列于 §0。
* 原 unit `research/critical-3d-ising-conformal-limit/work/first-zero-covariance-cone.md` 已读取完整证明，读取 pin 为 `498cd1dce9df633c6e676987932835ecd6cf58b2`，blob `f81af58d24963696f402537663cabd1626bf222e`（13572 bytes）。本稿只用其“前三源首零点 cone 与全部一腿四点 cone 关系”来定位任务，不把待证部分当作输入。原 unit `local-lee-yang-response.md` 和 `normalization-cycle-obstruction.md` 也已完整读取。新 peer `fixed-endpoint-path-defect.md` 完整 proof 已按 parent 提供的只读副本核对；其回路/交集缺陷估计并不包含 (4.3) 的完整一腿缺陷转移。
* Alan D. Sokal, **An alternate constructive approach to the \(\varphi^4_3\) quantum field theory, and a possible destructive approach to \(\varphi^4_4\)**, *Ann. Inst. H. Poincaré, Phys. Théor.* **37** (1982), 317–398，primary 扫描：[NUMDAM PDF](https://www.numdam.org/item/AIHPA_1982__37_4_317_0.pdf)。本批次已读取 §5(1a) 的完整相关段落，并对照 PDF 页图（印刷 p.374；PDF index 58）。该段**在 1982 年**建议证明或否证适当格点模型中 \(\Gamma_{ij}\le0\), \(i\ne j\)，并指出当时 Gaussian、至多三点 spin-1/2 Ising 和特定谱情形已知。文中 \(\Gamma\) 是逆传播子，即本稿 \(Q\)，不是本稿 \(\Gamma^{abc}\)。这是严格的历史 scope，不是“截至 2026 仍为公开问题”的文献断言。本稿也不采用该文未证的 Conjecture 3.2。
* Lauritzen–Uhler–Zwiernik 的 2019 年早期 author-uploaded preprint *Total positivity in structured binary distributions*, arXiv:1905.00516，§5.2 的完整相关段落和 cycle Proposition 5.3 已读取：[作者上传全文](https://www.researchgate.net/publication/332832393_Total_positivity_in_structured_binary_distributions)。该早期版本以 cycle 的线性条件均值证明其逆协方差为 M-matrix；其中“一般 MTP2 Ising 不成立”的一句话未随附本稿所需的零场一般图反例或证明，因此本稿不把它升级为零场反例。当前 arXiv v3 的题名和组织已改变，不能不分版本引用该早期段落。此来源只用于阻止 Gaussian/MTP2 条件的偷换；本稿所有正性结论已有自包含证明。

## 7. 回到原问题的下一条严格门槛

此稿新增的是有限图特定局部几何上的真符号和真正下界，不是全序列收敛。下一步若走一般首零点响应路线，至少必须对 (4.1) 中非邻居分量或 (4.2) 中的接触减项提供新的实际 Ising 输入；若走较弱一腿传播路线，须证明 (4.4) 的完整和减差非负。即使得到这些空间 cone，也仍需另行证明宏观 Gaussian 权重下零点响应相对于方差响应的居中分散缩小，才能涉及未知 \(\kappa\) 的有符号尺度积分。固定纯幂归一化、全序列极限和原始非高斯共形标度极限目标均未闭合。
