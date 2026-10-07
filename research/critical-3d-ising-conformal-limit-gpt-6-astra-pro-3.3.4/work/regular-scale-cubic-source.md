# 实际正源三次张量在可选尺度上的一致可积与磁缺陷控制

2026-10-07 UTC，第十一批；作者 root。本文是同批平面易感率下界、[MC](mesoscopic-cubic-source.md) 的正源包络及 [OC](observation-critical-transfer.md) 完整 Gaussian Schur 公式的接续。完整题面仍未解决；本文没有取得正四点下界。

本稿补足 MC 条件附录的一部分：在一列由实际二点函数确定的尺度上，行值尾控制可以直接证明，无需作为额外假设；所有物理近对角的平方张量质量也一致消失。由此在这些尺度上，原磁四阶缺陷趋零会迫使完整三次源张量范数趋零，并有显式的 \(1/10\) 幂上界。结论只用于所选择尺度，不把它写成全实尺度定理。

## 1. 实际对象与采用接口

所有无限体积相关函数来自原三维临界、自由、零场、最近邻 Ising 态，记
\[
q(k)=G_\infty(ke_1),\qquad
H_n=\sum_{k=0}^n(k+2)q(k),\qquad n\in\mathbb N.
\tag{RC1}
\]
同批 [平面易感率证明](plane-susceptibility-lower-bound.md) 从 Duminil-Copin–Panis Theorem 1.3/(1.13) 与 MMS 直接给
\[
H_n\ge c\sqrt n.
\tag{RC2}
\]
其同一正 patch Rayleigh 比较给：对每个固定非零非负
\(\rho\in C_c^\infty(\mathbb R^2)\)，实际谱规范
\[
\lambda_N=\left\|\big(\sqrt{\rho_i}G_\infty((0,i-j))
                         \sqrt{\rho_j}\big)_{i,j\in I_N}\right\|,
\quad \rho_i=\rho(i/N),\ I_N=\{i:\rho_i>0\},
\]
满足 \(\lambda_N\ge c_\rho H_{\lfloor N\rfloor}\) 对全部充分大实 \(N\)。具体地，正 patch 的重叠和先给 \(\lambda_N\ge c_\rho H_{\lfloor c_\rho N\rfloor}\)；轴单调性使固定倍数的 \(H\) 比值有界，再把半径换回 \(\lfloor N\rfloor\)。该比较的常数可依赖固定 \(\rho\)，不依赖外盒。本文只需这个下界及 RC2，不需要 \(H_N/\sqrt N\to\infty\)。

外盒记为 \(\Lambda\)，避免与 RC1 的数列混同。沿用 MC 的原完整 Gaussian 源和块方差分母：
\[
X_{N,\Lambda}=\Gamma_{\lfloor N\rfloor}^{-1}
   \sum_{x\in\Lambda}e^{-|x|^2/(2N^2)}\sigma_x,
\quad E_\Lambda X_{N,\Lambda}^2\le V_*.
\tag{RC3}
\]
令
\[
\mu_{N,i}=N^{-2}\rho_i,\quad s_N=N/\sqrt{\lambda_N},
\quad k_{N,\Lambda}(i,j)=s_N^2G_\Lambda((0,i),(0,j)),
\]
\[
d_{N,\Lambda}(i,j,k)=s_N^3
 \kappa_{4,\Lambda}(X_{N,\Lambda},\sigma_{(0,i)},\sigma_{(0,j)},\sigma_{(0,k)}).
\tag{RC4}
\]
三次张量使用有序乘积测度 \(\mu_N^{\otimes3}\)，与 OC/MC 完全一致；重复指标保留。MC9 已证明
\[
0\le-d_{N,\Lambda}(i,j,k)
\le C_\rho\min\{k_{N,\Lambda}(i,j),k_{N,\Lambda}(i,k),
                                  k_{N,\Lambda}(j,k)\}.
\tag{RC5}
\]
其前提是原正自旋线性磁化源；不扩大到一般有符号源或任意奇 \(L^2\) 目标。

## 2. 从实际二点函数选择尺度

固定 \(0<\theta\le1/2\)。本节及后文的比较常数均允许依赖这个固定 \(\theta\)、固定 \(\rho\) 和原临界态；不声称对 \(\theta\) 趋向零一致。当 \(\theta<1/2\) 时，由 RC2，
\(H_n/n^\theta\to\infty\)；选取依次严格超过此前最大值的纪录指标即可。当 \(\theta=1/2\) 时分两种情况：若 \(\sup_n H_n/\sqrt n=\infty\)，同样有无穷多个纪录指标；若该上确界为有限 \(A\)，则 RC2 直接给 \(H_m/H_N\le (A/c)\sqrt{m/N}\)，可取全部大整数。两种情况下均得到一列整数 \(N_j\to\infty\) 及一个固定有限 \(C_\theta\)，满足
\[
\frac{H_m}{H_{N_j}}\le C_\theta\left(\frac m{N_j}\right)^\theta
\quad(1\le m\le N_j).
\tag{RC6}
\]
无界情形的纪录尺度可取 \(C_\theta=1\)；有界情形只需常数有限，并不预先知道它的数值。最后去掉有限个小尺度。这个选择使用原无限临界二点函数，不依赖外盒、观测强度或三次优化器；对不同固定 \(\rho\) 可用同一列，只改变各自常数。端点的两分法由非作者 ghost_geometry11 提出，root 独立重算后纳入；没有假定 \(H_N/\sqrt N\) 严格发散。

以下固定一个这样的 \(N=N_j\)。MMS 给 \(q\) 单调递减及
\(G_\infty((0,i-j))\le q(|i-j|_\infty)\)。对 \(r\ge1\)，
\[
q(r)\sum_{k=0}^r(k+2)\le H_r,
\qquad q(r)\le C H_r/(r+1)^2.
\tag{RC7}
\]
对 \(r=0\)，用 \(q(0)=1\le H_1\) 单独处理。若 \(r\le N\)，RC6、RC7 与 \(\lambda_N\ge c_\rho H_N\) 给
\[
k_{N,\Lambda}(i,j)
\le C_\rho\left(\frac{N}{1+|i-j|_\infty}\right)^{2-\theta}.
\tag{RC8}
\]
自由态有限盒的逐项支配 \(G_\Lambda\le G_\infty\) 只用于正核。若 \(r>N\)，轴单调性和 RC7 在 \(N\) 处给 \(k_{N,\Lambda}\le C_\rho\)。观测窗口的直径至多 \(C_\rho N\)，将常数放大后 RC8 仍成立。故 RC8 覆盖全部对角及非对角坐标，不要求实际纯幂二点律。

## 3. 离散行值尾：包括单点与小阈值

定义沿上述尺度的行值尾
\[
r_\theta(M)=
\sup_{j,\Lambda,i\in I_{N_j}}
\sum_{\ell\in I_{N_j}}\mu_{N_j,\ell}
 k_{N_j,\Lambda}(i,\ell)
 \mathbf1_{\{k_{N_j,\Lambda}(i,\ell)>M\}} .
\tag{RC9}
\]
只保留充分大的 \(N_j\)，使所有原观测对象已定义。令 \(p=2-\theta\in[3/2,2)\)。先取 \(M\) 大于 RC8 常数。大值事件必有
\[
1+|i-\ell|_\infty<L=N(C_\rho/M)^{1/p}\le N.
\]
若 \(L<1\)，事件为空。若 \(L\ge1\)，二维壳计数、\(\mu_Ns_N^2=\rho/\lambda_N\) 和 MMS 给
\[
\begin{split}
\sum_\ell \mu_{N,\ell}k_{N,\Lambda}(i,\ell)
       \mathbf1_{\{k_{N,\Lambda}(i,\ell)>M\}}
&\le\frac{C_\rho}{H_N}
   \sum_{z\in\mathbb Z^2:\,|z|_\infty<L}
           G_\infty((0,z))\\
&\le C_\rho\frac{H_{\max(1,\lfloor L\rfloor)}}{H_N}
\le C_\rho(L/N)^\theta.
\end{split}
\tag{RC10}
\]
当 \(1\le L<2\) 时，\(H_1/H_N\le C_\theta N^{-\theta}\) 由 RC6 保证；因此该行也控制单点贡献。一般 \(L\) 的整数取整不会引入新的尺度因子。

对余下有界的 \(M\ge1\)，原一致行和界吸收常数。于是
\[
\boxed{\quad
r_\theta(M)\le C_{\rho,\theta}
M^{-\theta/(2-\theta)},\qquad M\ge1.
\quad}
\tag{RC11}
\]
这是 MC21 的真实模型版本，但只沿 RC6 所选择尺度。没有把全尺度的有界行和直接称为一致可积。

同一核包络还排除这些尺度上的全部物理近对角。直接对 RC8 作二维壳求和，对每个 \(L\ge0\) 有
\[
\sup_i\sum_{|i-\ell|_\infty\le L}\mu_{N,\ell}k_{N,\Lambda}(i,\ell)
\le C_{\rho,\theta}\left(\frac{L+1}{N}\right)^\theta.
\tag{RC11a}
\]
\(L>N\) 时用完整行和界即可。若 \(D_{N,L}\) 是 MC10 的任意一对距离不超过 \(L\) 的三元组并集，则在第一对事件上用
\(d^2\le C_\rho k(i,j)k(i,k)\)，一次 RC11a、一次完整行和界，再对三种配对求并，得到
\[
\boxed{\quad
\|d_{N_j,\Lambda}\mathbf1_{D_{N_j,L}}\|^2
\le C_{\rho,\theta}\left(\frac{L+1}{N_j}\right)^\theta.
\quad}
\tag{RC11b}
\]
所以 \(\lim_{\eta\downarrow0}\limsup_j\sup_\Lambda
\|d_{N_j,\Lambda}\mathbf1_{D_{N_j,\eta N_j}}\|^2=0\)。
这确实排除了该列上仍可能落在中间格点距离的平方质量；MC12 的全尺度估计本身没有给这项物理距离量词。

若沿用 MC18 的完整线性空间与 far-triple 正交压缩，其同一证明还给
\[
0\le\alpha^{-3}(Q^G_3-Q^G_{3,\mathrm{far}})
\le C_{\rho,\theta}\left[\alpha+
                   \left(\frac{L+1}{N_j}\right)^\theta\right].
\tag{RC11c}
\]
这里取的是压缩 Schur 算子的逆，仍不是先求逆再压缩。该式只属于原 Gaussian 记录。

## 4. 正张量范数由原磁四阶缺陷控制

按 MC22 的两条边求和机制，RC5 与 RC11 给
\[
\boxed{\quad
\|d_{N,\Lambda}\mathbf1_{\{|d_{N,\Lambda}|>M\}}\|^2
\le C_{\rho,\theta}M^{-\nu},
\qquad \nu=\frac{2\theta}{2-\theta}>0,\quad M\ge1.
\quad}
\tag{RC12}
\]
具体地，大于 \(M\) 的 \(|d|\) 迫使三条 pair kernel 全部大于 \(M/C_\rho\)；以
\(d^2\le C_\rho k(i,j)k(i,k)\)
求和，得到两次 RC11 的乘积，再用
\(\sum_i\mu_{N,i}\le C_\rho\)。小于固定阈值的 \(M\) 用一致张量范数界补上。这里是平方密度的一致可积，不是四点核的任意 Hilbert–Schmidt 假设。

取一个固定非负光滑 \(h\)，在 \(\operatorname{supp}\rho\) 上等于一。令
\[
A_{N,\Lambda}
=-\kappa_{4,\Lambda}(X_{N,\Lambda},T_{N,\Lambda}(h),
                     T_{N,\Lambda}(h),T_{N,\Lambda}(h))
=\sum_{i,j,k}\mu_i\mu_j\mu_k[-d_{N,\Lambda}(i,j,k)] .
\tag{RC13}
\]
同一正源锥上的 WT/MC24 不等式给
\[
A_{N,\Lambda}^4
\le D_\Lambda(X_{N,\Lambda})\,D_\Lambda(T(h))^3,
\qquad D_\Lambda(T(h))\le2\|h\|_{\mathscr H_N}^4\le C_\rho.
\]
用原有限盒磁缺陷
\[
\delta_{N,\Lambda}
=\frac{D_\Lambda(X_{N,\Lambda})}
       {2(E_\Lambda X_{N,\Lambda}^2)^2},
\quad D_\Lambda(X)=-\kappa_{4,\Lambda}(X),
\tag{RC14}
\]
及 RC3，得到
\(A_{N,\Lambda}\le C_\rho\delta_{N,\Lambda}^{1/4}\)。
这个 \(\delta\) 与不除 \(\Gamma_{\lfloor N\rfloor}\) 的完整 Gaussian 源完全相同。

按 \(|d|\le M\) 与补集拆分范数，由 \(-d\ge0\) 得
\[
\|d_{N,\Lambda}\|^2
\le M A_{N,\Lambda}+C_{\rho,\theta}M^{-\nu}
\le C_{\rho,\theta}\big(M\delta_{N,\Lambda}^{1/4}
                                    +M^{-\nu}\big).
\tag{RC15}
\]
对 \(0<\delta\le1\) 取
\(M=\delta^{-1/[4(1+\nu)]}\)；若 \(\delta=0\)，先用 \(A=0\) 再令 \(M\to\infty\)。因此
\[
\boxed{\quad
\|d_{N_j,\Lambda}\|^2
\le C_{\rho,\theta}\,
 \delta_{N_j,\Lambda}^{\,\zeta_\theta},
\qquad
\zeta_\theta=\frac{\theta}{2(2+\theta)}.
\quad}
\tag{RC16}
\]
例如 \(\theta=1/3\) 给 \(\zeta_\theta=1/14\)；端点两分法允许直接取 \(\theta=1/2\)，得到
\(\|d_{N_j,\Lambda}\|^2\le C_\rho\delta_{N_j,\Lambda}^{1/10}\)。
不声称更强幂；这不是最优性结论。

## 5. 完整 Gaussian 三次最优类的上界

在 OC 的原 Gaussian 实验上保留全部微观线性坐标和全部对称三次张量。其精确 Schur 公式为
\[
Q_3^G-Q_1^G
=\frac{\alpha^3}{6}
   \langle e_\alpha,\widehat S_\alpha^{-1}e_\alpha\rangle,
\quad \widehat S_\alpha\succeq I,
\quad e_\alpha=d-\alpha U_{1,3}^*(I+\alpha C)^{-1}v.
\tag{RC17}
\]
完整有限算子界与 \(\|v\|\le\sqrt{V_*}\) 给
\(\|e_\alpha-d\|\le C_\rho\alpha\)。直接用
\(\widehat S_\alpha^{-1}\preceq I\) 和
\(\|e_\alpha\|^2\le2\|d\|^2+C_\rho\alpha^2\)，RC16 推出
\[
\boxed{\quad
0\le\alpha^{-3}(Q_{3,N_j,\Lambda}^G-Q_{1,N_j,\Lambda}^G)
\le C_{\rho,\theta}
 \big(\delta_{N_j,\Lambda}^{\,\zeta_\theta}+\alpha^2\big),
\qquad 0<\alpha\le1.
\quad}
\tag{RC18}
\]
此处余项是 \(\alpha^2\)，因为直接使用精确上界；没有把一般双向渐近误差 \(O(\alpha)\) 改称更小。

RC18 是完整三次类的上界，不是整个非线性后验的上界；后者有更多特征。它也不是 Bernoulli/Gaussian 完整三次等价。同行 CM 的原 bulk mask 是另一种观测几何和谱规范，其指定试验的 \(\delta^2\) 相对校准不与本式互相替换。

## 6. 极限顺序、意义和剩余缺口

对每个固定 \(N_j,\alpha\)，先令自由外盒 \(\Lambda\uparrow\mathbb Z^3\)。原 Gaussian 源属于 \(\ell^1\)，有限观察集不变，所有所需固定矩、\(\delta\)、source/Gram 元素以及有严格噪声下界的逆矩阵都收敛。各式在此固定尺度的外盒上一致，故 RC11、RC12、RC16、RC18 传入原无限自由态。随后才令 \(j\to\infty\)，并可选任意 \(\alpha_j\downarrow0\)。

特别地，
\[
\delta_{N_j}\to0
\ \Longrightarrow\
\|d_{N_j}\|^2\to0,\qquad
\alpha_j^{-3}(Q_{3,N_j}^G-Q_{1,N_j}^G)\to0.
\tag{RC19}
\]
反过来，沿这些同一尺度若另证完整张量范数有固定正下界，RC16 就把它定量传给原 \(\delta\)。对归一三次增益的同一推论须保留 \(\alpha_j\to0\)，使 RC18 的 \(\alpha_j^2\) 余项消失；固定强度下一个较小正增益不能据此直接判定非高斯性。与一般有限独立星形图例子相比，这一步已经使用了原临界二点函数确定的空间尺度，不能仅从统一 Gram 逆推出。

本文没有证明该正范数或正增益。所选尺度也不能保证与另一条预先给定的无界尺度序列相交；不能据此宣称全尺度正 liminf、全尺度行尾、固定纯幂规范或唯一场律。在已知 \(H_N/\sqrt N\) 有界的条件分支，RC6 及后续界才对全部大整数成立；实际模型是否属于该分支没有证明。MC 对任意全部尺度的近对排除、本文对特定尺度的物理近对角／行尾／完整三次上界、以及宏观正四点的真正缺失，具有不同量词。

来源为同批平面易感率稿、MC1–MC24、OC18–OC25 及其明确采用的旧 SO/WT 正源接口。root 完整重算本文离散选尺度、行尾和插值；非作者独审另附 [review-regular-scale-cubic-source.md](review-regular-scale-cubic-source.md)。本稿不改写那些冻结文件或声称重新认证其全部历史来源链。有限精确枚举无法证明本次空间一致可积，因此没有添加复制上述代数的测试；证明与独审承担这项验证。
