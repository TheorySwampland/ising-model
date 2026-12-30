# 原 Gaussian 观测完整残余的固定三次截断与高次数尾

2026-10-08 UTC，Ising 3.3.4，第十三批。作者：posterior13。新证明；等待非作者独立复核。原 EG／GLM 工具及其发表版本已经另作 [独立解析审核](review-complete-posterior-tools.md)。本稿只写完整 Gaussian 线性残余的高次数尾，不把协调者正在研究的三次四点预算计为本稿作者的结果。

**结果。** 在原三维临界 Gaussian bulk 磁源及同一 SQ 序列上，实际观测强度取 \(\alpha_R=R^{-\varepsilon}\)，\(\varepsilon>0\) 固定。完整 Gaussian 后验相对其完整线性最优预测的带密度分子，去掉三次 Hermite 层后，其所有五次及以上层合起来满足
\[
\frac1{\alpha_R^3V_R}
\int\frac{|h_R-\mathsf H_3h_R|^2}{\ell_R}\,d\gamma
\le C_\varepsilon R^{-\varepsilon}.
\tag{PT0}
\]
这里 \(\ell_R\) 是原完整 microscopic Gaussian 记录相对于独立 noise law 的 likelihood，\(h_R=n_R-\ell_R\,b_R\cdot y\) 保留完整分母及完整线性修正，\(\mathsf H_3\) 是 noise law 下的齐次三次 Hermite 投影。实际观测、磁源、SQ 序列都不改变。较强 Gaussian 精度只在证明内部作为辅助实验。

这给一个固定次数的完整 numerator 尾预算；仍须独立控制三次层，才得到完整非线性能量上界。该上界本身不提供正非线性增益，也不提供正 Binder 振幅或原题的共形标度极限。

## PT1. 有限原先验与精确残余

先取任意有限、零场、有限耦合的 pair-ferromagnetic Ising 先验。目标
\[
X=\sum_xa_x\sigma_x,\qquad a_x\ge0,\qquad
V=EX^2,\quad G_{ij}=E\sigma_i\sigma_j,\quad F_i=EX\sigma_i.
\]
有限 observation set 为 I。\(Z_i\) 为独立标准 Gaussian noise，独立于全部自旋。对 \(S=\operatorname{diag}(s_i)\ge0\) 定义
\[
Y=\sqrt S\,\sigma_I+Z,\quad
A=\sqrt S\,G_I\sqrt S,\quad v=\sqrt S\,F_I,
\quad b=(I+A)^{-1}v.
\tag{PT1}
\]
零精度坐标可去掉。\(b\cdot Y\) 为完整 Gaussian 线性最优预测，\(q=v^T(I+A)^{-1}v\)。定义标准 noise law \(\gamma\) 上的函数
\[
L_{S,\sigma}(y)=\exp\{\langle\sqrt S\,\sigma,y\rangle-\tfrac12\operatorname{Tr}S\},
\]
\[
\ell_S=EL_{S,\sigma},\qquad
n_S=E[XL_{S,\sigma}],\qquad
m_S=n_S/\ell_S,\qquad
h_S=n_S-\ell_S\,b\cdot y.
\tag{PT2}
\]
先验及 X 同时 spin-flip 对称／反对称，故 \(\ell_S\) 偶，\(n_S,m_S,h_S\) 奇。精确正交性给
\[
P_G-q=\int |h_S|^2/\ell_S\,d\gamma.
\tag{PT3}
\]

设 \(\mathsf H_d\) 表示标准 Gaussian 空间中齐次 Hermite chaos 投影，阶数以多重指标总次数计。精确的一次层消失：
\[
\int n_S(y)y_i\,d\gamma=v_i,\qquad
\int\ell_S(y)(b\cdot y)y_i\,d\gamma=[(I+A)b]_i=v_i.
\]
因此
\[
\mathsf H_1h_S=0,\qquad
h_S=\mathsf H_3h_S+\sum_{\substack{d\ge5\\d\ {\rm odd}}}\mathsf H_dh_S.
\tag{PT4}
\]
这里的投影是 noise-law Hermite 分子投影，未把 \(n_{\le3}/\ell\) 宣称为三次原预测器。

## PT2. 可供加强精度的有限定量假设

给定 \(0<\eta<1/4\) 与 \(0<\alpha<\eta/3\)，假设
\[
\|A\|\le\alpha,\qquad
T:=\|A\|_{\rm HS}^2\le\alpha^2 H,
\qquad H\ge0.
\tag{PT5}
\]
H 是确定预算，允许随空间尺度增长。若没有信号或 \(V=0\)，全部结论直接为零；以下无需对这些情形作除法。

令
\[
c=\eta/\alpha>3,\qquad \rho=c^{-1/2},\qquad
S'=cS,\quad A'=cA.
\]
加强后的实验仍用同一个原 Ising 先验、同一个 X 和全部 I 坐标。其
\[
\|A'\|\le\eta,\qquad T'=c^2T\le\eta^2H.
\tag{PT6}
\]
用 primes 记 \(\ell'=\ell_{S'}\)、\(f'=\log\ell'\)、\(n'=n_{S'}\)、\(m'=n'/\ell'\)。**b 始终是原弱精度 S 的线性最优系数，不改成 S' 的最优系数。**

原 DSS 外场比较与 FKG 给
\[
B'(y)=\nabla^2f'(y)
=\sqrt{S'}\,\operatorname{Cov}_{\sqrt{S'}y}(\sigma_I)\sqrt{S'},
\qquad 0\preceq B'\preceq\eta I.
\tag{PT7}
\]
原 GLM 正矩，取 \(q=2\)，给
\[
Z_2:=E_\gamma(\ell')^2
\le\exp\{T'/(1-2\eta)^2\}
\le\exp\{\eta^2H/(1-2\eta)^2\}.
\tag{PT8}
\]
这些式子不要求观察维数有界，也不要求原先验是 Gaussian。

## PT3. 带源二次矩：用原外场比较保留 V

在加强 likelihood 的二次倾斜测度
\[
d\nu_2=Z_2^{-1}(\ell')^2\,d\gamma
\]
下，potential Hessian 至少 \((1-2\eta)I\)。因此对于所需函数，
\[
\operatorname{Var}_{\nu_2}g
\le(1-2\eta)^{-1}E_{\nu_2}|\nabla g|^2.
\tag{PT9}
\]
这是原 GLM 两次 Poincaré 论证中的同一个有限强凸估计；这里不需要再给 H 付费。

原目标 X 非负线性。对任意真实 Gaussian 数据 y，DSS 的未归一化 covariance 后果可逐点求和：
\[
0\le\partial_i m'(y)
=\sqrt{cs_i}\,\operatorname{Cov}_{\sqrt{S'}y}(X,\sigma_i)
\le\sqrt{cs_i}\,F_i.
\tag{PT10}
\]
这一步使用原零场 \(F_i\)，而不是随 y 变化的量。原 covariance block 给 \(vv^T\preceq VA\)，故
\[
|v|^2\le\alpha V,\qquad
|b|^2\le|v|^2\le\alpha V.
\tag{PT11}
\]
于是 \(|\nabla m'|^2\le c|v|^2\le\eta V\)。\(m'\) 为奇函数，\(\nu_2\) 为偶测度，其平均为零。PT9 得
\[
\boxed{\ \|n'\|_{L^2(\gamma)}^2
=Z_2E_{\nu_2}(m')^2
\le \frac{Z_2\eta V}{1-2\eta}.\ }
\tag{PT12}
\]
这个源预算直接用 DSS 与 tilted Poincaré，不需要所有偶矩的 Wick majorant。

同理，\(b\cdot y\) 与 \(b\cdot\nabla f'\) 都是 \(\nu_2\) 下零均值的奇函数。其 gradients 分别为 b 和 \(B'b\)，所以
\[
\|(\ell')b\cdot y\|_2^2
\le\frac{Z_2|b|^2}{1-2\eta},
\]
\[
\|b\cdot\nabla\ell'\|_2^2
=Z_2E_{\nu_2}|b\cdot\nabla f'|^2
\le\frac{Z_2\eta^2|b|^2}{1-2\eta}.
\tag{PT13}
\]
即使 b 有负分量，这两式仍成立；这里只使用算子范数，不使用逐项符号。有限模型中相应函数均平滑，m' 有界，\(\nabla f'\) 有界，Gaussian 的线性函数可按 Poincaré 标准 \(L^2\) 域处理。

## PT4. 精确 OU 预像及整个残余的加强矩

对 \(0\le r\le1\) 定义 Gaussian noise operator
\[
(\mathcal P_rf)(y)
=E_Z f(ry+\sqrt{1-r^2}Z).
\]
逐个自旋配置先积分独立 noise，得到精确等式
\[
\mathcal P_\rho\ell'=\ell_S,\qquad
\mathcal P_\rho n'=n_S.
\tag{PT14}
\]
这保留原自旋依赖性。Gaussian integration by parts 另给
\[
\mathcal P_\rho(y_if)
=\rho y_i\mathcal P_\rho f
 +(1-\rho^2)\mathcal P_\rho(\partial_if),
\]
也就是
\[
y_i\mathcal P_\rho f
=\rho^{-1}\mathcal P_\rho
\{y_if-(1-\rho^2)\partial_if\}.
\tag{PT15}
\]
这里 \(y_i\) 在左侧为未积分的输出坐标，在 \(\mathcal P_\rho\) 内为函数的自变量。梯度项的系数和负号不能省略。

由 PT14—15，
\[
h_S=\mathcal P_\rho g,\qquad
g=n'-\sqrt c\,(b\cdot y)\ell'
 +\frac{c-1}{\sqrt c}\,b\cdot\nabla\ell'.
\tag{PT16}
\]
g 奇。用 \((u+v+w)^2\le3(u^2+v^2+w^2)\)、\((c-1)^2/c\le c\) 及 PT11—13，
\[
\boxed{\ 
\|g\|_2^2
\le \frac{3\eta(2+\eta^2)}{1-2\eta}\,VZ_2.
\ }
\tag{PT17}
\]
加强 precision 所带来的 c 因子均与原 \(|b|^2\le\alpha V\) 配合，得到 \(c\alpha=\eta\)。没有观察点数或 \(\sum_i s_i\) 的 trace 损失。

## PT5. Noise \(L^4\) 与完整逆 likelihood 权重

Gaussian hypercontractivity 的所需版本为
\[
\|\mathcal P_{1/\sqrt3}f\|_4\le\|f\|_2.
\tag{PT18}
\]
附录给出标准 OU／log-Sobolev 常数的推导。Hermite 投影与 \(\mathcal P_r\) 交换，并有
\(\mathcal P_r\mathsf H_df=r^d\mathsf H_df\)。

令
\[
t_S=h_S-\mathsf H_3h_S.
\]
由 PT4 和 g 的奇性，\(\mathsf H_0g=\mathsf H_1g=\mathsf H_2g=0\) 中的一次消失可由 PT16 的非零 multiplier 反推；对尾只需 g 的奇性及去掉次数 \(\le3\)。因此
\[
t_S=\mathcal P_\rho\,\mathsf H_{\ge5}g,
\quad
\mathsf H_{\ge5}g=\sum_{\substack{d\ge5\\d\ {\rm odd}}}\mathsf H_dg.
\]
分解
\[
\mathcal P_\rho
=\mathcal P_{1/\sqrt3}\,
 \mathcal P_{\sqrt{3/c}},
\]
且 \(3/c<1\)。PT18 与 Hermite 正交性给
\[
\|t_S\|_4^2
\le\|\mathcal P_{\sqrt{3/c}}\mathsf H_{\ge5}g\|_2^2
\le(3/c)^5\|g\|_2^2.
\tag{PT19}
\]
次数五而不是四使用了原先验的 spin-flip 对称性。

现在保留完整 denominator。Hölder 给
\[
\int |t_S|^2/\ell_S\,d\gamma
\le (E_\gamma\ell_S^{-2})^{1/2}\|t_S\|_4^2.
\tag{PT20}
\]
原 GLM 负矩，取 r=2，及 J 的单调性给
\[
(E_\gamma\ell_S^{-2})^{1/2}
\le \exp\{\alpha^2H[J(\alpha)+1]\},
\quad
J(u)=\frac{-\log(1-u)-u}{u^2},\ J(0)=1/2.
\tag{PT21}
\]
这一负矩没有 \(2\|A\|<1\) 的额外要求；当前很小的 \(\alpha\) 已足以满足原 GLM 的 \(\|A\|<1\)。

合并得到完整有限定量定理：
\[
\boxed{
\begin{split}
\int\frac{|h_S-\mathsf H_3h_S|^2}{\ell_S}\,d\gamma
&\le C_\eta\,\alpha^5V\\
&\quad{}\times
\exp\!\left\{
\frac{\eta^2H}{(1-2\eta)^2}
+\alpha^2H[J(\alpha)+1]\right\},
\end{split}}
\tag{PT22}
\]
\[
C_\eta=\frac{3^6(2+\eta^2)}{(1-2\eta)\eta^4}.
\]
常数来自 \(3\eta(2+\eta^2)/(1-2\eta)\) 乘 \((3/\eta)^5\)。无需优化它。本定理无空间维数限制，不需要 Binder 小性，适用于任意满足 PT5 的原有限零场铁磁先验及非负线性 X。

## PT6. 原临界模型、同一 SQ 序列与多项式强度

现回到题面的无限体积临界自由、零场、最近邻三维模型。取原磁源与原精度
\[
w_x=e^{-|x|^2/(2R^2)},\quad
X_R=\sum_xw_x\sigma_x,\quad
V_R=EX_R^2,\quad
\lambda_R=\sum_xw_xG(0,x),\quad
s_x=\alpha_R w_x/\lambda_R.
\tag{PT23}
\]
原 GLM9—10 在同一 SQ 序列上给一个固定 \(C_{\rm SQ}<\infty\)：
\[
\|\sqrt S G\sqrt S\|\le\alpha_R,\qquad
\|\sqrt S G\sqrt S\|_{\rm HS}^2
\le C_{\rm SQ}\alpha_R^2(1+\log R).
\tag{PT24}
\]
这两个输入已在 [工具审核 RPT5](review-complete-posterior-tools.md#rpt5-原-sq-空间预算和维数依赖) 重新核对；没有重新选择或相交尺度列。

给定 \(\varepsilon>0\)，选择一次固定的 \(0<\eta<1/4\)，使
\[
\frac{C_{\rm SQ}\eta^2}{(1-2\eta)^2}\le\varepsilon.
\tag{PT25}
\]
这是常数选择，不依赖 R。实际强度取
\[
\alpha_R=R^{-\varepsilon}.
\]
在充分大的同一 SQ 尾上，\(\alpha_R<\eta/3\)，而
\[
\alpha_R^2(1+\log R)[J(\alpha_R)+1]=O_\varepsilon(1).
\]
把 \(H=C_{\rm SQ}(1+\log R)\) 代入 PT22，得
\[
\int |h_R-\mathsf H_3h_R|^2/\ell_R\,d\gamma
\le C_\varepsilon\alpha_R^5V_R R^\varepsilon
=C_\varepsilon\alpha_R^3V_R R^{-\varepsilon}.
\tag{PT26}
\]
这证明 PT0 的定量尺度形式。尾控制本身允许任意 \(\varepsilon>0\)；若同时采用原 EG 的 cubic-normalized erasure／Gaussian 转移，则取 \(0<\varepsilon<1\)，因为其误差为 \(O(R^{\varepsilon-1}\sqrt{1+\log R})\)。

加强 precision 是 \(S'=(\eta/\alpha_R)S\)，即辅助强度 \(\eta\) 固定。其 likelihood 二次矩允许增长为小的 R 次幂；原观测中的 \(\alpha_R^5\) 抑制整个高次数尾。证明没有要求辅助固定强度的所有 likelihood 矩沿尺度一致有界。

## PT7. 自由外盒与完整可数观测的合法传递

固定宽度 R、\(\alpha_R,\eta\) 和有限 observation window I。有限自由外盒 H 取
\[
X_{R,H}=\sum_{x\in H}w_x\sigma_x,\qquad I\subset H,
\]
精度参数使用上式固定的无限态 \(\lambda_R\)。finite-free covariance 逐项受无限 covariance 支配；对 signed vectors 先取绝对值，故 PT24 的 norm 与 HS 上界同时控制所有 H 和 I。\(V_{R,H}\le V_R\)。加强后的 cS 仍使用相同先验与相同正 source。

自由 H 递增时，可先以固定有限 source 切开误差，利用 Gaussian source 的确定 \(\ell^1\) 尾；固定部分按 finite-marginal convergence 传递。原 likelihood 是有限 observation 的有限 mixture，n 的 source 误差至多 \(\sum_{x\notin H}w_x\) 乘 likelihood。因而 \(n_H,\ell_H,b_H,h_H\) 和其每个固定 Hermite 投影在所需有限 Gaussian \(L^p\) 中收敛。也可先取收敛子列、再用 Fatou 传递 PT22 的非负积分。没有要求无限外场 Gibbs 态的单独存在。

之后已在指定无限自旋态，令 I 递增到全格点。每个固定 R 的 \(\sum_xs_x<\infty\)，而原 \(\|A\|\le\alpha_R<1/12\) 可通过删掉更多初始 R 保证。GLM 因此给 finite-window likelihood 的某个统一 \(L^q(\gamma)\) 界，q 可取大于四；它们收敛到完整 \(\ell\)，在 \(L^4\) 中也收敛。对 bounded \(X_R\)，其 signed first-moment densities n_I 构成相应的 \(L^2\) martingale，极限为
\[
n=\ell\,E[X_R\mid Y].
\]
这是完整 Gaussian 记录；noise sequence 无需属于 \(\ell^2\)。

在 countable covariance Hilbert 空间，
\[
A_I=P_IAP_I\longrightarrow A\quad\hbox{strongly},\qquad
b_I=(I+A_I)^{-1}P_Iv\longrightarrow b=(I+A)^{-1}v
\]
于 \(\ell^2\)，因为 \(A\) bounded、\(A_I\ge0\) 且 inverse 的范数至多一。Gaussian linear forms \(b_I\cdot y\) 在每个固定 \(L^p(\gamma)\) 中收敛；与 likelihood 的 \(L^4\) 收敛相乘，得到 \(h_I\to h\) 于 \(L^2(\gamma)\)。全空间的固定 Hermite projections 是有界算子，故尾也 \(L^2\) 收敛。取尾的几乎处处收敛子列，配 likelihood martingale 的几乎处处正极限，Fatou 传递完整逆权重积分 PT22。

加强 likelihood 的定量界和所有中间 g 只在有限 I 使用；无需先声称 countable gradient 的逐点存在，也无需构造其未加权导数级数。先固定 R 完成上述限域传递，再取原 SQ 尺度与 \(\alpha_R\) 日程。常数 \(C_\varepsilon\) 不依赖观察窗或自由外盒。

## PT8. 与三次层和完整 erasure 能量的确切接口

PT4 使剩余低层恰为 \(h_3=\mathsf H_3h\)。对齐次三次 chaos，PT18 给
\[
\|h_3\|_4^2\le27\|h_3\|_2^2.
\]
因此完整分母的 Hölder 估计与 PT0 合起来是
\[
P_G-q
\le54(E\ell^{-2})^{1/2}\|h_3\|_2^2
 +2C_\varepsilon\alpha_R^3V_RR^{-\varepsilon}.
\tag{PT27}
\]
本稿没有把 h 的 noise-L² 范数直接当作预测能量，逆 likelihood 因子始终保留。

若另外独立证明同一模型中的
\[
\|h_3\|_2^2\le C\alpha_R^3V_R\delta_R^{2/3},
\tag{PT28}
\]
则原弱精度 likelihood 的负矩在本日程上一致有界，PT27 给完整 Gaussian 非线性增益的上界。PT28 的四点张量和线性修正由协调者另稿研究；不是本稿的既得输入。

令 \(Q_{\le1,E}\) 为每个原 erasure mask 上允许任意 mask-dependent 线性系数的最优能量再平均。它包含 EG 的共同确定系数 benchmark q，所以
\[
0\le P_E-Q_{\le1,E}
\le |P_E-P_G|+(P_G-q).
\tag{PT29}
\]
PT29 的直接使用由协调者在本批讨论中指出；共同 benchmark 本身保留原 SO／PS／EG 的来源。该接口无需先证明 \(Q_{\le1,E}\) 与 q 的能量差可忽略。对 \(0<\varepsilon<1\)，另结合经过审核的原 GLM／EG error，可把 PT27—28 同时转回完整原 erasure 实验。

这里的用途是完整能量上界。原模型的统一正增益、非消失四点振幅、全序列固定纯幂规范、OS／完整 Möbius 协变仍然开放。

## PT9. 来源、贡献与未采用的方法

本稿的非初等有限 Ising 输入是原 Ding—Song—Sun 外场比较。它在 EG／GLM 中的 exact normalized／unnormalized 后果已于本批 [审核 RPT2—4](review-complete-posterior-tools.md) 重建，原 primary 的实际读取范围也列在那里。Likelihood 矩界、tilted Poincaré 以及 SQ 的 covariance-square 预算归于 3.3.3，固定采用 [GLM](https://github.com/TheorySwampland/ising-model/blob/3e02da8521761cc4eb9cde1e75f6026c16565fb2/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/gaussian-likelihood-moment-budget.md) 的已审核发表正文，blob 711bf6e6c0d8a34be51cda78d0d000bd2599c0d1。

新步骤是：提高同一 channel 的精度，利用目标 posterior 在二次倾斜 measure 下的奇性和原 DSS 梯度预算，控制整个线性残余的 OU 预像，再把 noise 高次数尾以负 likelihood 矩传回完整后验能量。标准 Gaussian OU／hypercontractivity 本身不宣称新发现。

最初仅用固定加强倍数 c 可得随截断阶数指数下降的尾，但在 \(\alpha_R^3V_R\) 规范下会要求阶数随尺度增加。改用固定辅助强度 \(\eta\)、实际多项式小强度，允许加强 likelihood 成本缓慢增长，才得到固定三次截断。这个调整是证明的实质量词步骤。

另一条可行预算曾考虑 \(EX^4\le3V^2\) 和 GLM 三次正矩来控制 \(\|n'\|_2\)，但 PT12 的 tilted Poincaré 给更直接的原 V 成本，最终证明不使用那条 Wick majorant。协调者独立探索的所有偶矩／Gaussian determinant 方法也不是本稿前提。

所有数学式均解析推导；没有用有限维数值拟合代替完整尾或临界估计。被引用 peer 文件及旧 own-unit 文件均保持只读。

## 附录：PT18 的标准 Gaussian 常数

写 OU 时间半群 \(Q_t=\mathcal P_{e^{-t}}\)，generator 为
\(\mathcal L=\Delta-y\cdot\nabla\)。对严格正的光滑 u，以不变测度积分，
\[
\operatorname{Ent}_\gamma u
=\int_0^\infty E_\gamma
\frac{|\nabla Q_tu|^2}{Q_tu}\,dt.
\]
\(\nabla Q_tu=e^{-t}Q_t\nabla u\)，加权 Cauchy—Schwarz 给
\[
\frac{|\nabla Q_tu|^2}{Q_tu}
\le e^{-2t}Q_t\!\left(\frac{|\nabla u|^2}{u}\right).
\]
积分后取 \(u=F^2\)，得到
\[
\operatorname{Ent}_\gamma(F^2)
\le2E_\gamma|\nabla F|^2.
\]
这些等式可先对正、有界、光滑 cutoff 使用，随后用标准 \(L^2\) 截断逼近；收敛常数与维数无关。

令 \(F_t=Q_tF\ge0\)、\(p(t)=1+e^{2t}\)。直接微分
\(\log\|F_t\|_{p(t)}\)，其导数为
\[
\frac{p'}{p^2}
\frac{\operatorname{Ent}_\gamma(F_t^p)}{E F_t^p}
 -(p-1)\frac{E F_t^{p-2}|\nabla F_t|^2}{E F_t^p}.
\]
对 \(F_t^{p/2}\) 使用上述 log-Sobolev 界，第一项至多
\((p'/2)E F_t^{p-2}|\nabla F_t|^2/E F_t^p\)。因 \(p'=2(p-1)\)，导数不正。从 p(0)=2 到 \(p((\log3)/2)=4\) 即得 PT18。对 signed F 用 \(|Q_tF|\le Q_t|F|\)，再由密度传到全部 \(L^2\)。
