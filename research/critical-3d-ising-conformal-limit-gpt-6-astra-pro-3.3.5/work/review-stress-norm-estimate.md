# 真实应力源 Wick 障碍的独立复核

日期：2026-10-07。对象：
[stress-norm-estimate.md](stress-norm-estimate.md)。
复核者：本单元 Ward 路线。先独立重推有限盒条件分子、转移向量及 Perron 加权，再核对作者稿的编号。

**结论：有限盒 (N8)–(N15) 与无限 strip (N16)–(N25) 通过。** 特别是无限 strip 的结论使用实际 Perron 真空加权，未把裸观测向量的本征值错误地当成物理相关函数的唯一谱。本文没有再次枚举配置；作者精确脚本提供另一类独立核对，而一般参数的论证已自足。

## 1. 方形层态与未归一化条件分子

令
\[
E(s)=(s_a+s_d)(s_b+s_c),\quad
D(s)=s_a-s_d,\quad D_2(s)=s_b-s_c,\quad A(s)=D(s)D_2(s).
\]
只要 \(D(s)\ne0\)，就有 \(s_a+s_d=0\)，故 \(E(s)=0\)。因此对包含 \(D\)、\(A\) 或 \(D'=Ds_bs_c\) 的求和，可以在其非零支撑上移除层内因子，而不是对所有层态错误地令 \(E=0\)。

一对自旋的直接求和是
\[
\sum_{s_a,s_d}(s_a-s_d)
e^{\beta(s_at_a+s_dt_d)}
=2\sinh(2\beta)(t_a-t_d).
\tag{R1}
\]
其余两自旋无插入时各贡献 \(2\cosh\beta\)；分别插入 \(s_b,s_c\) 时各贡献
\(2t_b\sinh\beta,2t_c\sinh\beta\)。所以作者稿的
\[
\lambda_A=4\sinh^2(2\beta),\quad
\lambda_1=8\cosh^2\beta\,\sinh(2\beta),\quad
\lambda_2=8\sinh^2\beta\,\sinh(2\beta)
\tag{R2}
\]
均正确。

这里算的是**未归一化分子**。若给定中央层 \(t\) 后，单侧条件配分函数为 \(Z(t)\)，中央边缘权重为
\(Z_3^{-1}e^{\beta E(t)}Z(t)^2\)。
两侧的条件平均各除以 \(Z(t)\)，恰与边缘权重的平方抵消。因此
\[
\langle A(s)A(u)\rangle
=Z_3^{-1}\sum_t e^{\beta E(t)}
[\lambda_AA(t)]^2,
\]
而不是直接把分子当成条件平均。

## 2. 三层有限盒的精确系数

\(A\) 仅在四个条纹态上非零，每个 \(A^2=16,E=0\)；
\(D\) 在八个态上非零，每个 \(D^2=4,E=0\)。因此
\[
m_A^2=\frac{64\lambda_A^2}{Z_3},\qquad
\langle D(s)D(u)\rangle=\frac{32\lambda_1^2}{Z_3}.
\tag{R3}
\]
横向方形对称使跨层矩阵具有 \(g_0,g_1,g_2\) 三种条目。
\[
\langle D(s)D(u)\rangle=2(g_0-g_2),\qquad
\langle D(s)D_2(u)\rangle=0.
\]
两边 \(D,D_2\) 的自配对相同，且同层 \(\langle DD_2\rangle=\langle A\rangle=0\)。
故正确 Wick 参考为
\[
N_W(A)=\langle D(s)D(u)\rangle^2
=\frac{1024\lambda_1^4}{Z_3^2}.
\tag{R4}
\]
没有额外缺失的二或四。

代入 (R2)：
\[
\frac{m_A^2}{N_W(A)}
=\frac{Z_3}{16}\frac{\lambda_A^2}{\lambda_1^4}
=\frac{Z_3}{4096\cosh^8\beta}.
\tag{R5}
\]
三层盒有 \(12\) 个点、\(20\) 条边。高温展开的空偶图给
\(Z_3\ge2^{12}\cosh^{20}\beta\)，故比值至少为
\(\cosh^{12}\beta>1\)，对每个 \(\beta>0\) 成立。

另外以 \(\beta=\tfrac12\log2\) 代入本征值可得
\(\lambda_A=9/4,\lambda_1=27/4,\lambda_2=3/4\)。
它们与作者的有理数记录及乘 \(e^{8\beta}=16\) 后的整数转移本征值
\(36,108,12\) 相容。这一核对不替代上述一般参数证明。

## 3. 无限 strip 的三个普通向量本征关系

对称转移矩阵是
\[
T(s,t)=e^{\beta E(s)/2}e^{\beta s\cdot t}e^{\beta E(t)/2}.
\]
中间矩阵是四个
\(\begin{pmatrix}e^\beta&e^{-\beta}\\e^{-\beta}&e^\beta\end{pmatrix}\)
的张量积，两个单站本征值为 \(2\cosh\beta\)、\(2\sinh\beta>0\)；
两侧正对角共轭因此保持正定。

利用第 1 节的非零支撑性质，\(TA=\lambda_AA\)、\(TD=\lambda_1D\)、\(TD'=\lambda_2D'\) 对全部层态成立：最终出现 \(E(s)\) 的因子也只需在输出向量非零处检查。普通计数内积给
\[
\|A\|^2=64,\quad\|D\|^2=\|D'\|^2=32,\quad(D,D')=0.
\tag{R6}
\]
最后一个等式直接来自对 \(s_bs_c\) 的独立符号求和。

## 4. Perron 真空加权是本证明不可省略的一步

令 \(v_0>0\)、\(\|v_0\|=1\)，对应 Perron 值 \(\lambda_0\)。
由正矩阵的简单最大本征值，任何与 \(T\) 对易的层方形对称或整体变号，都固定这个归一化正向量。

当 \(A\ne0\) 时，状态属于唯一的条纹轨道，故
\[
Av_0=r_{\rm st}A.
\tag{R7}
\]
当 \(D\ne0\) 时：

- \(s_bs_c=+1\)：三对一的单翻转或单未翻转轨道；
- \(s_bs_c=-1\)：条纹轨道。

因而点乘后的**物理态**恰为
\[
Dv_0=\alpha D+\gamma D',\quad
\alpha=\frac{r_{\rm one}+r_{\rm st}}2>0,\quad
\gamma=\frac{r_{\rm one}-r_{\rm st}}2.
\tag{R8}
\]
不需要假设 \(\gamma\) 的符号，也没有遗漏其他谱向量。

实际无限 strip Gibbs 相关函数满足
\[
\langle F(0)G(n)\rangle
=(Fv_0,(T/\lambda_0)^nGv_0).
\tag{R9}
\]
详细平衡转移概率
\(T(s,t)v_0(t)/[\lambda_0v_0(s)]\)
直接验证了这一式；它由有限 free strip 的 Perron 极限得到。
结合 (R6)–(R9)，
\[
\mathcal N(n)=64r_{\rm st}^2
(\lambda_A/\lambda_0)^n,
\]
\[
N_W(n)=1024\left[
\alpha^2(\lambda_1/\lambda_0)^n+
\gamma^2(\lambda_2/\lambda_0)^n\right]^2.
\tag{R10}
\]
作者稿已正确处理真空权重，而不是只依据裸向量 \(D\) 写成单本征值相关。

## 5. 分离比率确实在固定 \(\beta\) 下发散

因为 \(0<\lambda_2<\lambda_1\)，(R10) 给
\[
\frac{\mathcal N(n)}{N_W(n)}
\ge
\frac{r_{\rm st}^2}{16(\alpha^2+\gamma^2)^2}
\left(\frac{\lambda_A\lambda_0}{\lambda_1^2}\right)^n.
\tag{R11}
\]
前面的系数对每个固定有限 \(\beta>0\) 都严格正且有限。

\(N\) 层有 \(4N\) 点、\(8N-4\) 条边。高温空偶图下界和
\(Z_N=u^TT^{N-1}u\)、\(u=e^{\beta E/2}>0\)，依次给
\[
Z_N\ge2^{4N}\cosh^{8N-4}\beta,\qquad
\lambda_0=\lim_{N\to\infty}Z_N^{1/N}
\ge16\cosh^8\beta.
\]
而
\[
\frac{\lambda_A\lambda_0}{\lambda_1^2}
=\frac{\lambda_0}{16\cosh^4\beta}
\ge\cosh^4\beta>1.
\tag{R12}
\]
所以 (N25) 的
\(c_\beta\cosh^{4n}\beta\)
下界成立，并非数值拟合。

取偶距离 \(n=2m\)，源分别位于 \(t=m,-m\)，就是关于 \(t=0\) 的实际 site-reflection 配对。整体和横向对称保证 \(\langle A\rangle=0\)，因此相关函数就是中心化反射范数。Perron 严格性又给 \(\lambda_A<\lambda_0\)，所以真实范数本身趋零；发散的是它与更快衰减的 Wick 参考之比。

## 6. 对原三维模型的结论范围

绝对值基线 (N3) 也通过：跨反射面四端点互异，逐键协方差在零与两项交叉二点乘积之间；三维红外 \(G\le C/(1+D)\) 给
\[
m_h^2\le \frac{2C^2}{(1+D)^2}
\left(\sum_e|h_e|\right)^2.
\]
在应力尺度 \(O(1)\) 系数、\(O(a^{-3})\) 条源边和固定物理间隙下，就是
\(O(a^{-4})\)。来源 arXiv:2404.05700v2 的 (1.6) 已在本次相关复核中直接读取，包含 \(\beta\le\beta_c\)。

有限盒与 strip 反例保留了真实最近邻键、正半空间观测量及所需横向方向交换，却没有完整三维体积增长。它们严格排除该模型类中的通用 signed Wick 支配及任意距离统一的有限 \(C_\beta\) 版本；没有否定原完整 \(\mathbb Z^3\) 模型可能具有的额外估计。把该限制写清楚后，作者稿关于方法障碍的结论准确。


## 7. 整合路线的第二次独立核查

同日，整合路线另行完整读取主稿，重推了两对自旋的条件分子、有限盒 Wick 系数、Perron 轨道分解及 partition 的 N 次根下界，并执行 `uv run eg_wick_obstruction.py`。全部 4096 配置的有理数结果及三个耦合值的精确转移本征关系均通过。此核查与前述解析复核一致，没有新增或削弱原模型 N 的结论。
