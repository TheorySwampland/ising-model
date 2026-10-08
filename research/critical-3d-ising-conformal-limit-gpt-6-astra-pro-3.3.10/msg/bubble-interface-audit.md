# 二阶矩到 bubble 的独立接口复核

任务范围：不读取其他分支的新推导，不修改主稿，不重跑旧检查。以下结论从原模型的二点函数、一个非负涂抹的二阶矩和已核对的 IR/MMS 输入独立推出。

## 结论

接口成立。设

\[
G(z)=\mathbb E_{\mu_{\beta_c}^{\mathrm f}}\sigma_0\sigma_z,\qquad
\chi(R)=\sum_{|z|_\infty\le R}G(z),\qquad
B(R)=\sum_{|z|_\infty\le R}G(z)^2,
\]

\[
\Phi_a(f)=c a^{3-\Delta}\sum_x\sigma_x f(ax),
\quad c>0,\quad \tfrac12<\Delta<1.
\]

若一个固定非负紧支 \(f\) 在某个球上至少为一，且 \(\mathbb E\Phi_a(f)^2\) 一致有界，则：

* 全部充分小格距 \(a\) 上有矩界时，\(\chi(R)\le C R^{3-2\Delta}\) 对所有大 \(R\) 成立。
* 仅用原模型点态 IR，便得 \(B(R)\le C R^{2-2\Delta}\)。
* 再用原模型 MMS 单调性，实际上有 \(G(z)\le C(1+|z|_\infty)^{-2\Delta}\)，从而得到第 4 节的更强 bubble 界。
* 仅沿任意序列 \(a_k\downarrow0\) 有矩界时，对每个固定 \(C_0>0\) 仍有
  \[
  \boxed{a_k B(C_0/a_k)\le C\,a_k^{\Delta-1/2}\longrightarrow0.}
  \]
  因此 \(\sqrt{a_k B(C_0/a_k)}=O(a_k^{(2\Delta-1)/4})\)。

同一个固定 bump 可以控制任意固定 \(C_0\)；不必增加“每个放大的测试函数都有矩界”的独立假设。其证明只需原态平移不变性、非负二点函数和 Cauchy–Schwarz，见第 2 节。

## 1. 内球配对

取 \(\rho>0\) 与 \(x_0\)，使

\[
f\ge1\quad\text{于 }x_0+[-2\rho,2\rho]^3.
\]

这是原假设中的正半径球的一个内立方体。写 \(b_a=c a^{3-\Delta}\)。平移不变性给

\[
\mathbb E\Phi_a(f)^2
=b_a^2\sum_zG(z)
\sum_x f(ax)f(a(x+z)).
\tag{A1}
\]

所有项非负。若 \(|z|_\infty\le\rho/a\)，则每个满足

\[
ax\in x_0+[-\rho,\rho]^3
\]

的 \(x\) 都使两个 \(f\) 因子至少为一。这样的 \(x\) 有至少 \(c_\rho a^{-3}\) 个，且常数对小 \(a\) 一致。因此

\[
\mathbb E\Phi_a(f)^2
\ge c^2c_\rho a^{3-2\Delta}\,
\chi(\lfloor\rho/a\rfloor).
\tag{A2}
\]

上界 \(M\) 于是给

\[
\boxed{\chi(\lfloor\rho/a\rfloor)
\le C_M a^{-(3-2\Delta)}.}
\tag{A3}
\]

只有非负性允许丢掉配对区域之外的项；对可能变号的任意 \(f\) 不能直接使用这个证明。

若矩界对全部充分小 \(a\) 成立，给定整数 \(R\) 取 \(a=\rho/(R+1)\)，则 (A3) 与单调性立即给

\[
\chi(R)\le C(1+R)^{3-2\Delta}.
\tag{A4}
\]

零场自由态自旋反演对称，均值为零；这里的二阶矩同时也是方差。不需要另行采用连续场极限或正的极限方差。

## 2. 一个 bump 覆盖任意固定宏观半径

仅沿序列应用 (A3) 时，半径最初是 \(\rho/a_k\)。为得到任意固定 \(C_0/a_k\)，可直接在同一原态使用块和的 \(L^2\) 范数。

选择整数立方体 \(\Lambda_{\ell_a}\) 的一个平移，使其物理位置位于 \(f\ge1\) 区内，且 \(\ell_a\asymp a^{-1}\)。非负二点函数给

\[
\mathbb E\left(\sum_{x\in\Lambda_{\ell_a}}\sigma_x\right)^2
\le b_a^{-2}\mathbb E\Phi_a(f)^2
\le C a^{-6+2\Delta}.
\tag{A5}
\]

平移选择由平移不变性消去。令 \(R_a=\lfloor C_0/a\rfloor\)。把 \(\Lambda_{R_a}\) 分成 \(N=N(C_0,\rho)\) 个互不交的子集，每个子集包含于某个 \(\Lambda_{\ell_a}\) 的平移中；\(N\) 与 \(a\) 无关。对子集用 \(G\ge0\)，对块和用 \(L^2\) 三角不等式，得到

\[
\mathbb E\left(\sum_{x\in\Lambda_{R_a}}\sigma_x\right)^2
\le N^2 C a^{-6+2\Delta}.
\tag{A6}
\]

另一方面，\(|z|_\infty\le R_a\) 时

\[
|\Lambda_{R_a}\cap(\Lambda_{R_a}-z)|\ge(R_a+1)^3.
\]

把它代入块和方差，便有

\[
\boxed{\chi(C_0/a)\le C_{C_0,f,M}a^{-(3-2\Delta)}.}
\tag{A7}
\]

整数取整只改变常数。证明在每个给定 \(a\) 上完成，因此对任意稀疏序列同样成立。

这里实际用了“\(G\) 是平移不变随机场的二点函数”，从而块间有 Cauchy–Schwarz。如果只把 \(G\) 当成没有正定性的任意非负数列，单个球上的质量控制不能自动扩大到所有固定倍数。原 Ising 态没有这个问题。已核对的 MMS 也可另外给相同的固定倍数扩大。

## 3. 点态 IR 给出的两种 bubble 估计

原模型的输入为

\[
0\le G(z)\le \frac{C_{\rm IR}}{1+|z|_\infty}.
\tag{A8}
\]

### 全尺度 dyadic 估计

在 \(2^{j-1}<|z|_\infty\le2^j\) 上，

\[
\sum G(z)^2
\le C2^{-j}\chi(2^j)
\le C2^{j(2-2\Delta)}.
\]

因为 \(2-2\Delta>0\)，几何求和给

\[
\boxed{B(R)\le C(1+R)^{2-2\Delta}.}
\tag{A9}
\]

于是

\[
aB(C_0/a)=O(a^{2\Delta-1}),\qquad
\sqrt{aB(C_0/a)}=O(a^{\Delta-1/2}).
\tag{A10}
\]

这一 dyadic 证明依赖 (A4) 在所有中间尺度成立，不能直接用于任意稀疏序列。

### 单尺度 split 估计

对 \(1\le L\le R\)，三维 IR 给

\[
\sum_{|z|_\infty\le L}G(z)^2\le C L,
\qquad
\sum_{L<|z|_\infty\le R}G(z)^2
\le \frac{C}{L}\chi(R).
\]

因此

\[
\boxed{B(R)\le C\left(L+\frac{\chi(R)}{L}\right).}
\tag{A11}
\]

取 \(L\asymp\sqrt{\chi(R)}\) 即可；若该值超过 \(R\)，直接取 \(L=R\) 并用 \(B(R)\le CR\le C\sqrt{\chi(R)}\)。\(G(0)=1\) 保证 \(\chi(R)\ge1\)，所以没有零点问题。得到普适的单尺度界

\[
\boxed{B(R)\le C\sqrt{\chi(R)}.}
\tag{A12}
\]

把序列上的 (A7) 代入 (A12)，取 \(R=C_0/a_k\)，有

\[
B(C_0/a_k)\le C a_k^{-(3-2\Delta)/2},
\]

\[
\boxed{
a_kB(C_0/a_k)\le C a_k^{\Delta-1/2},\qquad
\sqrt{a_kB(C_0/a_k)}
\le C a_k^{(2\Delta-1)/4}.}
\tag{A13}
\]

这是最简 split 接口。它只使用给定尺度的 \(\chi\) 界，不需要子序列相邻尺度比值有界。它也没有假定点态纯幂渐近式。

## 4. MMS 给全尺度情形更强的点态界

已经在原文核对的 MMS 方向是

\[
G(|x|_1e_1)\le G(x)\le G(|x|_\infty e_1),
\qquad k\mapsto G(ke_1)\text{ 单调不增}.
\tag{A14}
\]

令 \(n=|x|_\infty\)，\(m=\lfloor n/3\rfloor\)。若 \(|y|_\infty\le m\)，则 \(|y|_1\le n\)，所以

\[
G(y)\ge G(|y|_1e_1)\ge G(ne_1)\ge G(x).
\]

因此

\[
(2m+1)^3G(x)\le\chi(m).
\tag{A15}
\]

对小 \(n\) 另用 \(G\le1\)，对大 \(n\) 用全尺度 (A4)，得

\[
\boxed{G(x)\le C(1+|x|_\infty)^{-2\Delta}.}
\tag{A16}
\]

这是把已经由目标归一化矩界得到的质量预算转换成点态上界；没有假定应力/向量算符维数，也没有假定共形不变。

直接逐壳平方求和给

\[
\boxed{
B(R)\le C
\begin{cases}
(1+R)^{3-4\Delta},&\frac12<\Delta<\frac34,\\
\log(2+R),&\Delta=\frac34,\\
1,&\frac34<\Delta<1.
\end{cases}}
\tag{A17}
\]

对应预算为

\[
\sqrt{aB(C_0/a)}
\le C
\begin{cases}
a^{2\Delta-1},&\frac12<\Delta<\frac34,\\
\sqrt{a\log(2+a^{-1})},&\Delta=\frac34,\\
a^{1/2},&\frac34<\Delta<1.
\end{cases}
\tag{A18}
\]

仅稀疏序列的矩界没有自动给出 (A4) 在所有中间尺度的幂律，故不能无条件宣称 (A16)–(A18)。若额外知道相邻 \(1/a_k\) 的比值一致有界，则由 \(\chi\) 单调性可补回全尺度 (A4)；此时这些加强又适用。

## 5. 原始来源与模型匹配

已实际阅读 Duminil-Copin–Panis：

[New lower bounds for the (near) critical Ising and φ⁴ models’ two-point functions, arXiv:2404.05700v2](https://arxiv.org/pdf/2404.05700v2)。

PDF 首页为 arXiv v2（2025-01-10），稿面日期 2025-01-13。精确用到：

* 定义 (1.1) 为有限区域内最近邻铁磁相互作用、零外场、区域外无固定自旋项的自由边界测度；其后定义 \(\Lambda\uparrow\mathbb Z^d\) 的自由极限。Ising 单点测度明确是 \((\delta_{-1}+\delta_1)/2\)。
* 式 (1.6) 给 \(d\ge3,\ \beta\le\beta_c,\ x\ne0\) 的点态 \(C|x|^{-(d-2)}\) 上界；这里 \(|x|\) 是 \(\ell^\infty\) 范数。在 \(d=3\) 临界自由态加上 \(G(0)=1\) 正是 (A8)。
* 第 3 页脚注 1 给所有 \(\beta>0\) 的轴向单调性与两个方向正确的 MMS 比较，正是 (A14)。不使用该文尚未证明的临界幂律存在。

这是实际读取的 primary research source；不是从连续 CFT 或 Monte Carlo 输入转移过来的 bound。

该文 Theorem 1.8 还证明 \(d=3,4\) 的总 bubble 在临界点发散。因此 (A13) 的 \(B(R)=o(R)\) 不能被称为“bubble 有限”。结合全尺度 (A17)，\(\Delta>3/4\) 的矩界前提反而与这个已知发散结论冲突；此附带观察不影响上述任一预算证明。

## 接口范围

若星形条件定理要求的附加量仅为 \(a B(C_0/a)\to0\) 或它的平方根，则这项 bubble 假设可以从“原题固定纯幂归一化的一个非负涂抹二阶矩有界”推出，不必再列为独立未闭合动力学输入。星形定理其余支持、系数、归一化和多重接触条件仍按原定理保留。

这里没有证明这样的 \(\Delta>1/2,c\) 与矩界存在，也没有证明非零极限、全序列唯一性或完整共形性。改进的是条件依赖结构：已要求的目标归一化二阶矩足以支付这项特定 bubble 预算。
