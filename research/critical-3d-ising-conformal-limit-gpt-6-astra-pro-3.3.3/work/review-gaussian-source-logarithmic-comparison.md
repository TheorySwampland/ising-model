# 独立复核：Gaussian 源的对数尺度比较

日期：2026-10-07。Unit：Ising 3.3.3。复核者：主研究会话 Lacia；正文作者为 audit_native_reflection。本次逐行读完并独立重算 [gaussian-source-logarithmic-comparison.md](gaussian-source-logarithmic-comparison.md) 的完整 369 行。冻结版本为 SHA256 cd1a3cc7b8859749f0166a2e688d4fadfa734918270b2f6f7314474ee7380656，Git blob 643e6f11dca64694caf0532582f3bb62423025d3。

**结论：接受正文 A3–A7a 的新比较定理，以及带明示历史输入的 A8–A12 接口。** 没有发现需修复的数学错误。该结果是实际同一临界自由态、同一方差规范、全部实数尺度上的比较；不是固定宽度之间的假设性 Binder 比较。它没有证明正的极限 Binder 缺陷、径向 Cauchy、固定纯幂场极限或共形协变。

## 1. 实际复核范围与来源层次

本复核完整重建了正文 §3 的新论证：有限 signed-field 二阶导数、正锥 quartic 凸性、同规范 Gaussian 卷积包络、两 pin 的 Schur 补、Lee–Yang 有符号测试上界、尺度导数和比率积分。§4–5 的相对响应推论、历史 AP36 的更强直接推论和有符号预算逻辑也逐式重算。

固定来源是同伴 Ising 3.3.2 的提交 [091f624db172fa13f313a83af0057b9e04fabb20](https://github.com/TheorySwampland/ising-model/commit/091f624db172fa13f313a83af0057b9e04fabb20)。正文 §1 的完整文件／blob 表以及作者对 RD、GS、H 文件的独立只读核查保留为来源记录。本复核不把作者已经完成的全部 peer 文件核查冒充为主会话对其每个历史依赖的重新证明。

采用的精确外部身份为
\[
\partial_{\log N}H_N(z)=\lambda_ND_N(z)
-N^2\mathscr D(|z|f_N)+\epsilon_N(z),\qquad
|\epsilon_N(z)|\le CN^{-2}|z|^4B_N.
\tag{R1}
\]
其完整原格点差分推导与严格宽度包络属于所引 RD 文本。本文新比较依赖这个身份及其误差界，没有声称从连续平移近似无误差地得到它。

主会话已直接核对 [Ding–Song–Sun v3](https://arxiv.org/html/2107.09243v3) Theorem 1.1、Corollary 1.3 和 Remark 1.4 的实际范围：任意实外场下的两点连通协方差逐项不超过零场值；混号外场沿射线的单调性不能任意假设。下文的 Loewner 比较另有 Schur 证明，未由逐项比较直接升级。

正文使用的历史 AP36 已发表在 gaussian-pinning-residual.md；本次核对其明确结论及直接后果，未重新认证 AP36 之前所有历史推导。A9、AP36 均保持输入标签；A3–A7a 不依赖 A9 或 AP36。

## 2. 正 quartic 的同尺度比较

有限图上固定两点 x,y，令 v 是任意实向量。DSS 给
\[
s\longmapsto\operatorname{Cov}_{sv}(\sigma_x,\sigma_y)
\]
在零处取最大值。有限体积解析性允许二次求导；其二阶导数是
\(\kappa_4(\sigma_x,\sigma_y,M_v,M_v)\)。因此
\[
-\kappa_4(\sigma_x,\sigma_y,M_v,M_v)\ge0.
\tag{R2}
\]
这说明固定前两标记后的四阶缺陷矩阵为 PSD，重复标记也在该恒等式内。将前两标记以非负系数 a,b 求和，得到
\(\mathcal B(a,b,v,v)\ge0\)。

对正锥上的 \(F(g)=\mathcal B(g,g,g,g)\)，沿任意正锥内线段有
\[
D^2F(g)[r,r]=12\mathcal B(g,g,r,r)\ge0.
\]
所以 F 凸。四次齐次性与凸性使其四次方根 q 在正锥上次可加：先将 g,h 分别除以 q(g),q(h)，再以两根值为凸组合权。非零正 g 的根值严格正，是因为普通四点 Lebowitz 符号包含所有重复点项，并给
\[
F(g)\ge2\sum_xg(x)^4>0.
\tag{R3}
\]
同一四点符号另给 q 的逐坐标单调性。此处没有使用高阶实际 spectator 的正号猜测。

有限自由体积极限和源的 \(\ell^1\) 截断均合法：每个 \(M_g\) 被 \(\|g\|_1\) 确定性控制，固定阶累积量在 \(\ell^1\) 中连续。平移不变性只在已经得到的无限自由态中使用。对任意概率卷积 p，有限凸组合和把遗漏尾质量放在恒等平移的逼近给
\[
q(p*g)\le q(g).
\tag{R4}
\]
因此未重新方差归一化的
\(g_{N,i,t}=(1-t)f_N+t\tau_{e_i}f_N\)
满足 \(q(g_{N,i,t})^4\le B_N\)。该式本身还不足以控制有符号差分；正文为它另给共同正包络，没有跳步。

## 3. Gaussian 包络没有更换方差规范

取 \(w_N(u)=e^{-|u|^2/(2N^2)}\)、
\(f_N=b_Nw_N\)、\(b_N=V_N^{-1/2}\)，使原态 \(\operatorname{Var}M_{f_N}=1\)。
均值定理沿长度一的线段及 Gaussian 多项式吸收给统一常数 C，使
\[
0\le g_{N,i,t}\le u_N,\qquad
|N\delta_i f_N|\le u_N,\qquad
u_N=Cb_Nw_{\sqrt2N}.
\tag{R5}
\]
N 可以是任意实数且 \(N\ge1\)；有界格点位移不会破坏同一常数。

令 \(p_N=w_N/\sum w_N\)。逐点完成平方得到
\[
(p_N*w_N)(u)=w_{\sqrt2N}(u)
\frac{\sum_y e^{-|y-u/2|^2/N^2}}
{\sum_y e^{-|y|^2/(2N^2)}}.
\tag{R6}
\]
分子对任意中心 \(u/2\) 都介于 \(cN^3,CN^3\)：下界取该中心附近大小为 N 的整点立方体，上界用壳层求和。分母同样如此。于是
\[
u_N\le C'(p_N*f_N),\qquad q(u_N)^4\le C'^4B_N.
\tag{R7}
\]
整个推导只有 \(b_N\)，没有 \(b_{\sqrt2N}\)。它不需要预先证明宽源方差比或宽源 Binder 比，更没有用待证对数比较证明自己的包络比较。

普通方差也在原规范中受控：
\[
\operatorname{Var}M_{u_N}
\le C'^2\operatorname{Var}M_{p_N*f_N}\le C'^2.
\tag{R8}
\]
第一步用零场两点相关逐项非负；第二步用平移的 \(L^2\) 三角不等式，每个平移后的源方差都是一。无限卷积由 \(\ell^1\) 收敛传递。

另核正文的方向协方差：设
\(v_i=\operatorname{Var}M_{\delta_i f_N}\)，则
\[
\operatorname{Var}M_{g_{N,i,t}}=1-t(1-t)v_i\ge1/2,\qquad
\operatorname{Cov}(M_{g_{N,i,t}},M_{\delta_i f_N})
=(t-1/2)v_i.
\tag{R9}
\]
加上被测试方向中的因子 N，后一量通常为 \(O(N^{-1})\)，并不精确等于零。正文最终版本已明确这一点；后续 UC11 对任意有符号测试成立，所以无需投影该方向。

## 4. 两 pin 的 Loewner 身份与任意有符号方向

该步是本论证的实质，不能用“正场使相关变小”的逐项语言代替。
在辅助有限零场铁磁图中取连接的不同 pin a,b，设 \(g=G_{ab}\in(0,1)\)、\(u_i=G_{ia}\)、\(v_i=G_{ib}\)。令
\(D^{ab}_{ij}=-\kappa_4(\sigma_i,\sigma_j,\sigma_a,\sigma_b)\)。
(R2) 使 \(D^{ab}\succeq0\)，其 pin 块及交叉块为
\[
2g\begin{pmatrix}1&g\\g&1\end{pmatrix},
\qquad 2g(u\ v).
\]
pin 块可逆。条件于 \((\sigma_a,\sigma_b)=(1,\pm1)\) 后，实际均值为
\((u_i\pm v_i)/(1\pm g)\)，实际二阶矩为
\((G_{ij}\pm G_{ijab})/(1\pm g)\)。
独立相减并展开均值乘积，得到
\[
D_{WW}^{ab}
-\frac{2g}{1-g^2}
\{uu^{\mathsf T}+vv^{\mathsf T}
-g(uv^{\mathsf T}+vu^{\mathsf T})\}
=\frac{1-g^2}{2}(C^- - C^+)\succeq0.
\tag{R10}
\]
因子 \((1-g^2)/2\) 正确；若遗漏实际条件均值，该身份会改变。

任意 \(H\ge|h|\) 可由非负 pin 键
\((H_i+h_i)/2,(H_i-h_i)/2\) 实现；额外正的有限 ab 键保证 \(0<g<1\)。相反 pin 产生 h，同号 pin 产生 H，故
\[
C_H\preceq C_h.
\tag{R11}
\]
特别地，若 \(0\le g_0\le u\)，则
\(C_{zu}\preceq C_{zg_0}\preceq G\) 对 \(z\ge0\) 成立。这里没有推出任意混号 h 的 \(C_h\preceq G\)。

另外，DSS 的逐项结论使 \(G-C_{zu}\) 每个条目非负。对任意 \(|r|\le u\)，先使用 (R11)，然后把 r 换成 \(|r|\) 并逐项扩大，得到
\[
0\le r^{\mathsf T}(G-C_{zg_0})r
\le u^{\mathsf T}(G-C_{zu})u.
\tag{R12}
\]
两类不同的正性在这里各用一次，未相互替代。

非负源 U 的 Lee–Yang 乘积
\[
Ee^{zU}=e^{g_Uz^2/2}\prod_j(1+a_jz^2),\qquad
q(u)^4=12\sum_j a_j^2
\]
给出精确导数
\[
\operatorname{Var}_0U-\operatorname{Var}_{zu}U
=2z^2\sum_j a_j^2
\frac{3+a_jz^2}{(1+a_jz^2)^2}
\le \frac{z^2}{2}q(u)^4.
\tag{R13}
\]
Gaussian 因子在方差差中抵消；因为括号有界，级数在固定实 z 区间被可和的 \(6z^2a_j^2\) 控制。固定 \(\ell^1\) 源的自由体积传递合法，负 z 由原态自旋翻转处理。

将 (R5)、(R7) 代入 (R12)–(R13)，被测试源为 \(N\delta_i f_N\)，场为 \(|z|g_{N,i,t}\)。原耗散的 integrand 另带 \(z^2/N^2\)，所以
\[
0\le N^2\mathscr D(|z|f_N)\le C|z|^4B_N.
\tag{R14}
\]
三个方向的求和只有固定常数；没有缺一个 z 或 N。由 (R5)、(R8)，\(\lambda_N\le C\)。结合 RD 的 \(D_N(z)\le B_Nz^4/6\) 和 (R1)，得到正文 A4。

## 5. 对数导数、相对响应与未闭合预算

Lee–Yang 根给 \(0<B_N\le2\) 及
\[
\frac{B_Nz^4}{24(1+z^2\sqrt{B_N/12})}
\le H_N(z)\le\frac{B_Nz^4}{24}.
\tag{R15}
\]
故 A4 除以正的 H，得到
\(|\partial_{\log N}\log H_N(z)|\le C(1+z^2)\)。
在每个固定 N，源及其 N 导数属于 \(\ell^1\)，可对局部矩 Taylor 展开求导；将 A4 除以 \(z^4\) 后令 z 趋零，得到
\[
|\partial_{\log N}B_N|\le CB_N.
\]
积分即为正文 A7a，对全部实 \(M\ge N\ge1\) 成立。这个比较只约束有限对数区间；不能据此令远尾任意两个尺度的差趋零。

对可选的孔洞响应部分，正文明确采用历史
\[
0\le B_N/2-\Gamma_N^{\rm hole}\le C\gamma_N,\qquad
\int_1^\infty\frac{\gamma_N}{B_N}\frac{dN}{N}<\infty.
\tag{R16}
\]
由 \(\partial_{\log N}w_N\le Cp_N*w_N\)、相关正号和 \(L^2\) 三角，\(\log V_N,\log W_N\) 都有统一有界导数，从而 \(\log\gamma_N\) 有界导数。因此正函数 \(\gamma_{e^t}/B_{e^t}\) 对数 Lipschitz；其可积性排除不消失的、彼此可选为不交的固定宽度峰。A10 随即成立，且由 (R16) 对全部允许响应选择一致。

优先权也核对正确：历史 AP36 的
\[
N^{3/4}\log(2+N)B_N\longrightarrow\infty
\]
和 H33 已直接给
\[
0\le1-\Gamma_N^{\rm hole}/(B_N/2)
\le C/(NB_N)=o(N^{-1/4}\log(2+N)).
\tag{R17}
\]
A10 不是首次得到的新非退化定理。正文新增的是只采用相对可积输入时的另一推导，以及独立的对数比较机制。两条推导都允许 \(B_N\to0\)。

最后，对固定 \(z\ne0\)，A12 的格点误差可积，(R15) 使 H 与 B 在该 z 下双边可比。因此“B 的正 liminf”确实等价于 J 的所有晚端点原函数有统一下界。J 的有限 improper 积分足以使该 z 的 H 有正极限，但单个 MGF 值不决定 B 的极限；正文没有做这种跳跃。仅当另有一个聚集于零的可数 tilt 集收敛，才可通过已有整函数紧性及矩传递识别同一标量 law。

**仍缺的实际输入：**控制同一原源的
\(\lambda_ND_N-N^2\mathscr D\)
在无界对数时间区间的有符号累计，达到正文 §5 所需下界或 Cauchy 条件。已证的逐项大小 \(O(B_N)\) 不提供该信息。即使随后证明单源 Binder 非退化，原题还要求固定纯幂振幅、全部测试函数的同一全尺度场以及完整 Möbius 协变。

本复核仅写入 Ising 3.3.3；不修改来源 unit，不以计算哈希或有限数值检验替代上述证明。
