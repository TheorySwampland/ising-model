# 原源权重分数阶偶通道判据的独立复核

日期：2026-10-07，第七批。复核者为根研究进程，独立于 [deletion-transfer.md](deletion-transfer.md) 的作者分支。完整读取主稿及其 pinned peer 的 annealed-deletion-response 主证明，重新打开 DSS v3 原文，逐项重算实际源、辅助谱及两个极限顺序。

**结论：新判据的证明通过。** 所需的临界融合小量仍未证明；本稿批准的是从明确原模型响应上界到不消失四点缺口的定量桥，以及缺口消失时必须出现的响应饱和。对可能在小网格漏采样的紧支撑 \(g\)，统一结论须从某个 \(N_g\) 开始；作者已在 §2 明确补入这个自然范围，根任务读回核准。所有充分大尺度与仅受控子序列给“全部”或“至少一个”非高斯极限的区别也已写明。

## 1. DSS 最大值怎样合法地产生矩阵正性

根任务独立读取 [Ding–Song–Sun v3](https://arxiv.org/html/2107.09243v3) 的 Corollary 1.3 (1.4)：在同一个有限铁磁图上，任意符号外场下的单个 connected covariance 不超过零场值。因有限图 log partition 对全部有限外场解析，给定 \(a,b\) 的 covariance 在零向量有局部最大值；其 Hessian 恰为
\[
[\kappa_4(\sigma_a,\sigma_b,\sigma_x,\sigma_y)]_{x,y}.
\]
因此对所有实方向是半负定。以 \(w_aw_b/(2V)\ge0\) 求和，才得到 \(L\succeq0\)。这不同于把每一矩阵条目的有限场比较直接宣布为 Loewner 比较。

Lebowitz 给 \(L_{xy}\ge0\)；\(\sigma_x^2=1\) 精确给 \(L_{xx}=F_x^2/V\)；矩阵 Cauchy 给 \(L_{xy}\le F_xF_y/V\)。所有步骤包括重复标签，并可先固定源、有限观测坐标，再取指定自由态极限。这里不对无限体积压力求导。

所以 peer 的正矩阵变换与 purity 上界可独立复用：
\[
A=DLD\succeq0,\quad\operatorname{Tr}A=1,\quad
\operatorname{Tr}A^2
\le V^{-1}\sum_{x,y}w_xw_yL_{xy}=\delta.
\]
没有使用逐个删除图的虚假 Loewner 单调性。新 §§2—6 只需这些自旋矩公式；peer 的具体 current 删除解释有明确归属，但无需构造新的无限 current 律来支持本批结论。

## 2. 辅助 Dirichlet 谱不改 Ising 状态

固定源是 \(w_{N,x}=g(x/N)^2\)，所有 \(G,F,V,C\) 始终来自实际无限临界自由态。有限盒的作用仅为定义 \(H_N=N^2\Delta^D\)。正弦谱
\[
4N^2\sum_i\sin^2[\pi k_i/(2(m_N+1))]
\]
在整个允许 \(k\) 范围满足 \(\lambda_k\ge c_R|k|^2\)，并非只在低频作渐近替换。因此其分数阶 heat trace 统一小于 \(C_{R,s}t^{-3/(2s)}\)。

在 \(H_N^s\) 的本征基中，\(A_N\) 的对角元是和为一的非负权重。Jensen 给 \(e^{-tE}\le\operatorname{Tr}(Ae^{-tH^s})\)，Hilbert–Schmidt 给后者至多 \(\sqrt\delta(\operatorname{Tr}e^{-2tH^s})^{1/2}\)。平方并取 \(t=(1+E)^{-1}\) 后，指数正是 \(3/(2s)\)。没有要求 \(A\) 与 \(H\) 可交换。

维数来源完全显式：在 \(d\) 维，此步骤的指数变成 \(d/(2s)\)。没有移植二维 crossing 或四维交点估计。

## 3. 正响应分解的符号与两倍因子

四阶 cumulant 展开给
\[
C(x,y)=\operatorname{Cov}(M^2,\sigma_x\sigma_y),\qquad
-\kappa_4(M,M,\sigma_x,\sigma_y)=2F_xF_y-C(x,y).
\]
因此
\[
A=uu^T/V-DCD/(2V).
\]
\(C\) 逐项非负、对角为零；没有证明它作为矩阵半正定，也不需要这个性质。

\(H^s\) 的 killed-walk 积分表示给所有非对角元非正。于是取 trace 时负号恰变成正的 \(\mathcal T\)，且没有对角热响应项。主稿使用有序对之和；\(s=1\) 改写为无向边之和时因两次出现消去 \(1/2\)，得到 \(N^2/V\) 的准确前因子。

正性保留了实际增长源权重 \(\sqrt{w_xw_y/(F_xF_y)}\)，没有重新把剩余域当成一个规范化后的新源。忽略这个权重或把减号改成加号都会改变结论。

## 4. 几何项不使用未知临界指数

\(u_x=g_x\sqrt{F_x}\)、\(F_x=\sum_zG(z)g_{x+z}^2\)。把 \(\sqrt{F_x}\) 视为向量 \((\sqrt{G(z)}g_{x+z})_z\) 的 \(\ell^2\) 范数，反三角不等式精确给主稿 (4.3)。每个向量有限支持，不需要 \(G\) 可求和。

光滑 \(g\) 的一步差为 \(O(N^{-1})\)，其平方由固定正紧支撑 envelope 的 \(CN^{-2}\) 倍支配。将两项梯度和分别重排，都成为该 envelope 磁化与原 \(M_N\) 或其一步平移的 covariance。旧正探针方差比较给它们 \(O(V_N)\) 上界；因此总 Dirichlet 梯度和为 \(O(N^{-2}V_N)\)。乘 \(N^2\) 即得统一几何能量。

\(g\) 的支撑距辅助盒边界有固定物理裕度，足够大的 \(N\) 下零延拓没有未估计边项。谱凹性把一阶界传到每个 \(0<s<1\)。从而
\[
\delta_N\ge c_{g,s}(1+\mathcal T_{N,s})^{-3/(2s)}.
\]
反向解这个不等式给 \(\mathcal T\ge c'\delta^{-2s/3}-1\)，方向正确。它只说明缺口消失必须让正分数阶响应发散；没有把响应有界宣布为必要条件。

## 5. 单热尺度、饱和与不交换极限

\(R_{xy}=VL_{xy}/(F_xF_y)\) 是对角为一、逐项位于 \([0,1]\) 的正矩阵；故 \(\eta=2(1-R)\) 是其单位 Gram 向量的距离平方，\(0\le\eta\le2\)、\(\eta_{xx}=0\)。这不是普通自旋两点 Hilbert 距离。

按 heat kernel 作原源权重平均，精确式为
\[
\operatorname{Tr}(AP_t)=b_N(t)-\mathcal F_N(t)/2.
\]
几何界给 \(1-C_gt\le b_N(t)\le1\)。Hilbert–Schmidt heat trace 估计给主稿 (5.6) 的 \(t^{3/2}\) 和 (5.7) 的 \(t^{-3/4}\)，两处指数分别来自平方前后，彼此一致。

当 \(\delta_{N_j}\to0\) 时，对每个固定 \(t>0\) 有 \(\mathcal F_{N_j}(t)-2b_{N_j}(t)\to0\)。不需要假设 \(b_{N_j}(t)\) 自身收敛；上下界足以在随后 \(t\downarrow0\) 时把 liminf 与 limsup 同时夹到 2。每个固定有限 \(N\) 的 \(P_{N,t}\to I\) 则给 \(\mathcal F_N(t)\to0\)。因此不交换极限结论具有准确量词。

对 \(0<s<1\)，Tonelli 将非负核积分与有限和交换，得到
\[
\mathcal T_{N,s}=\frac{s}{2\Gamma(1-s)}
\int_0^\infty\mathcal F_N(t)t^{-1-s}\,dt.
\]
固定 \(N\) 时，零端的 \(O_N(t)\) 与无穷端的统一有界性均足够。要排除 Gaussian 分支，需要另外证明跨 \(N\) 的小时间增益；逐个 \(N\) 连续性不足。

## 6. 融合指数的充分性是原格点估计

若仍未证明的 \(\eta_N(x,y)\le C\min((|x-y|/N)^\alpha,1)\) 对某个 \(0<\alpha\le2\) 成立，则非负性、对称性和 \(2u_xu_y\le u_x^2+u_y^2\) 把热/分数阶平均约化为单行 kernel 的位移矩。

辅助 generator 为 rate one per nearest-neighbor edge 的 walk；在时间 \(N^2t\) 有精确二阶位移 \(6N^2t\)。凹性与截断给
\[
\mathbb E\min((|X_{N^2t}-x|/N)^\alpha,1)
\le\min((6t)^{\alpha/2},1).
\]
杀死只减少非负和。积分 \(\int_0^\infty t^{-1-s}\min((6t)^{\alpha/2},1)dt\) 对 \(0<s<\alpha/2\) 收敛，常数与网格无关。这一短证避免额外引用未审的分数阶点核界，也没有在微观距离处作连续近似。

因此该融合上界确实足以产生严格四点幅度。但它仍是新的实际格点输入，不能由分离点核光滑、固定窗口 overlap 唯一性、\(0\le\eta\le2\) 或有限源零点简单性代替。

## 7. 来源与采用边界

本次完全重建的是 DSS Hessian 所需的有限矩阵输入，以及主稿全部新 §§2—6。Peer 的完整 replica-zero current identity 没有成为这些证明的前提；作者在 §7 只独立核对其零点阶数的代数后果，归属和范围正确。

若响应上界在全部充分大尺度成立，正探针方差双边界与全矩传递会给每个 \(\Gamma\) tangent 的严格第四缺口；若只在一组无界尺度成立，只保证至少一个这样的 tangent。两者都还不能补足固定纯幂规范、规律唯一性或特殊共形协变。Gaussian 检测继续使用已修复的 Lee–Yang Gaussian-spectator 链。

没有必要为已在正文闭合的有限矩阵和指数运算重复大规模枚举。原源权重、分数阶符号、辅助边界及极限次序是本次实际检验对象。
