# 原临界电流第四矩、删域平方预算与三阶分量矩过限

Ising 3.3.9；2026-10-12 UTC。唯一数学作者：/root（Lacia）。本稿形成时为完整作者候选、0 张本应用独审票；精确自读冻结、后续指定非作者审查和实际作者接收分别记录，不倒填此历史。它应用已闭合有限 QFM 与已发表 CTP／FE／ID／CT，另行处理随外盒改变的删域核。QFM 的唯一作者为 /root/source_split_review，root 是该有限稿冻结后的完整指定非作者审者，不是其新推导的共同作者。

版本 C4D-author-v2。作者在 v1 冻结并交审后，自查旧 OGM3 时发现 §7 将原 Gram 权错误记成未定义的 g_CD 平方；本版改为原内积记号下准确的 4 f_k² g_k(C,D)/T0，并同步修正作者记录。这处位于未付范围说明，C4D1–26 及其全部证明不变。v1 主稿与 freeze 保留原字节，0 张通过票；本 v2 仍须完整非作者审查，不以局部补丁票替代。

## 1. 原概率、原率与新应用的准确范围

始终固定原题三维最近邻临界零场自由态。对每个实 \(R\ge1\)，令
\[
\begin{gathered}
w_R(x)=e^{-|x|_2^2/(2R^2)},\qquad
G_c(i,j)=E_c\sigma_i\sigma_j,\qquad F_R=G_cw_R,\\
\lambda_R=F_R(0),\qquad V_R=w_R^{\mathsf T}G_cw_R,\qquad
q_R(x)=w_R(x)/\lambda_R,\qquad W_R=\sum_xw_R(x),\\
A_R(i,j)=\sqrt{q_R(i)q_R(j)}\,G_c(i,j),\qquad
f_R(i)=\sqrt{q_R(i)}F_R(i).
\end{gathered}
\tag{C4D1}
\]
Gaussian 源没有再乘常数，有限外盒也不重算率的分母。由原 CT4 的全实 Gaussian 比较，\(F_R(i)\le\lambda_R\)、\(0<\lambda_R,V_R<\infty\)。固定 \(R\) 时
\(Q_1(R):=\sum_xq_R(x)=W_R/\lambda_R<\infty\)。
本文的 Gaussian 是固定研究探针，不代替原题的全部 Schwartz 测试函数。记 \(Q_s=\{x\in\mathbb Z^3:|x|_\infty\le s\}\)，实半径采用该实际格点集合。

采用 FE／ID 已构造、CTP13 已实例化的实际无限原根律 \(\mathcal Q_{R,k}\)：先按 \(w_R(a)G_c(a,k)/F_R(k)\) 取另一有序端点 \(a\)，再取独立的 sourced current 与全域 vacuum current；\(C\) 是包含物理根 \(k\) 的完整 positive-union 分量。重复端点、零奇边 singleton、正偶数占据和支路全部保留。\(F_R(k)>0\)，每个该律的 \(C\) 几乎处处有限。原两端点律保持
\[
\pi_R(k,a)=\frac{w_R(k)w_R(a)G_c(k,a)}{V_R},
\qquad
\mathcal Q_R=\sum_k\rho_R(k)\mathcal Q_{R,k},
\qquad \rho_R(k)=\frac{w_R(k)F_R(k)}{V_R}.
\tag{C4D2}
\]
这里不是 Gram 偏置 \(\Pi_0\)，也不是碰撞条件律或第一色 native 边缘的替换。

对每个有限 \(C\)，令 \(G_{\mathbb Z^3\setminus C}\) 为真正的自由诱导删域二点函数，并在 \(C\) 上零延拓。定义
\[
\begin{gathered}
B_{R,C}(i,j)=\sqrt{q_R(i)q_R(j)}
\bigl(G_c(i,j)-G_{\mathbb Z^3\setminus C}(i,j)\bigr),\\
M_R(C)=\sum_{x\in C}q_R(x),\qquad
\tau_R(C)=\|B_{R,C}\|_{\mathrm{HS}}^2
=\sum_{i,j}B_{R,C}(i,j)^2 .
\end{gathered}
\tag{C4D3}
\]
二点 GKS 只给逐项 \(0\le B_{R,C}\le A_R\)，不是 \(B_{R,C}\) 半正定。核为对称 Hilbert–Schmidt 核，因为每个条目平方至多 \(q_R(i)q_R(j)\)；\(\tau_R(C)\le Q_1(R)^2\)。对角恒等式是 \(B_{R,C}(i,i)=q_R(i)\mathbf1_C(i)\)。

本稿证明，在这些原实际律和每个实尺度上，
\[
E M_R(C)^4\le224,\qquad E\tau_R(C)^2\le124/3,
\tag{C4D4}
\]
并保留下述更强的共同预算。数字来自有限 QFM，不声称 sharp。新增用途包括原分量三阶混合矩的 UI／过限，以及原 pair 法删域核在远观察坐标的全实尺度空间尾。本稿不支付原临界正四阶 spin 振幅、不构造唯一的原 spin 场，也不把这些 raw-law 费用移到 \(\Pi_0\) 或实际观测后的 \(P^{-3}\) 联合 Gram 质量。

## 2. 固定源外盒中的有限输入

固定实际 \(R,k\)，取自由外盒 \(H\uparrow\mathbb Z^3\)，最终 \(k\in H\)。采用 CTP8 的原限制源及原率
\[
w_{R,H}=w_R\mathbf1_H,\quad q_{R,H}=q_R\mathbf1_H,\quad
F_{R,H}=G_Hw_{R,H},\quad
A_H=\sqrt{Q_{R,H}}G_H\sqrt{Q_{R,H}} .
\tag{C4D5}
\]
所有有限向量／核都在 \(\mathbb Z^3\) 零延拓。由 CTP9–10，
\(0<F_{R,H}(i)\le F_R(i)\le\lambda_R\)、
\(q_R(i)F_{R,H}(i)\le w_R(i)\)，且正权 Schur 给
\(\|A_H\|_{\mathrm{op}}\le1\)。具体权为
\(f_H(i)=\sqrt{q_R(i)}F_{R,H}(i)>0\)（\(i\in H\)），有 \(A_Hf_H\le f_H\)。
此处没有要求统一于 \(R\) 的外盒阈值。

写
\[
v_{H,k}(i)=\sqrt{q_R(i)}G_H(k,i)\mathbf1_H(i),\qquad
\theta_{r,H,k}=\frac{v_{H,k}^{\mathsf T}A_H^rf_H}{F_{R,H}(k)} .
\tag{C4D6}
\]
原有限逐项适配给 \(0\le\theta_{r,H,k}\le1\)，\(r=0,1,3\)。
对于原有限 \(\mathcal Q^H_{R,k}\) 及
\(B_{H,C}=A_H-\sqrt{Q_{R,H}}G_{H\setminus C}\sqrt{Q_{R,H}}\)，
\(\tau_H(C)=\|B_{H,C}\|_{\mathrm{HS}}^2\)，闭合 QFM26、QFM28 和其中明确归属旧 RP8 的一次迹恒等式给
\[
\begin{aligned}
E_H[M_R(C)^4+6(\tau_H(C)-2)^2]
&\le200\theta_{3,H,k}+24,\\
E_H[M_R(C)^4+6\tau_H(C)^2+24M_R(C)^2]
&\le200\theta_{3,H,k}+48\theta_{1,H,k},\\
E_H[M_R(C)^2+\tau_H(C)]&=2\theta_{1,H,k}.
\end{aligned}
\tag{C4D7}
\]
有限概率使用本盒自己的 \(F_{R,H}(k)\)；它不是无限律条件于 \(C\subset H\)。QFM 主稿、冻结、完整指定审票与实际作者接收已闭合；这不是本应用的新审票，也不重审其全部祖先。

## 3. 随外盒变化的删域核：真正的固定尺度过限

固定有限 \(C\)。自由二点函数的单调穷尽在全域及固定删域分别给
\(G_H(i,j)\to G_c(i,j)\)、
\(G_{H\setminus C}(i,j)\to G_{\mathbb Z^3\setminus C}(i,j)\)。
后者亦在 FE／ID／CT 的有限洞构造中已有。为了在同一记录空间上比较，\(B_{H,C}\) 对任意有限 \(C\) 都按删去 \(H\cap C\) 定义，即使 \(C\not\subset H\) 也有意义。因此
\[
\|B_{H,C}-B_{R,C}\|_{\mathrm{HS}}\longrightarrow0
\quad\text{对每个固定 }R,C .
\tag{C4D8}
\]
证明不是把逐点收敛直接称为算子收敛：两个非负条目都至多
\(\sqrt{q_R(i)q_R(j)}\)，故差的平方被可和的
\(q_R(i)q_R(j)\) 控制；对可数 \((i,j)\) 用 dominated convergence。
相同论证给 \(A_H\to A_R\) 的 Hilbert–Schmidt、从而算子范数收敛。
所以 \(A_R\) 为正半定收缩，且由逐项求和 \(A_Rf_R\le f_R\)。

又因 \(F_{R,H}(i)\to F_R(i)\)、\(F_{R,H}(i)\le\lambda_R\) 和 \(\sum_iq_R(i)<\infty\)，
\[
f_H\to f_R,\quad v_{H,k}\to v_{R,k}:=(\sqrt{q_R(i)}G_c(k,i))_i
\quad\text{于 }\ell^2,\qquad F_{R,H}(k)\to F_R(k)>0.
\]
有限次算子乘积遂给
\[
\theta_{r,H,k}\to\theta_{r,R,k}
:=\frac{v_{R,k}^{\mathsf T}A_R^rf_R}{F_R(k)},
\qquad 0\le\theta_{r,R,k}\le1 .
\tag{C4D9}
\]
这里 \(f_R\in\ell^2\)，例如 \(\|f_R\|^2\le\lambda_RW_R\)；没有使用临界幂律或 SQ 包。

CTP13 给 \(\mathcal Q^H_{R,k}\to\mathcal Q_{R,k}\) 在完整两色整数分量记录上的 TV。对于 C4D7 的每个被积函数 \(g_H(C)\)，有固定 \(R\) 的统一确定上界，因为
\(M_R(C)\le Q_1(R)\)、\(\tau_H(C)\le Q_1(R)^2\)；
由 C4D8 又有每个固定有限 \(C\) 的 \(g_H(C)\to g(C)\)。
在有限律的支持外把其中 \(M_R(C)\) 仍解释为全集合质量即可，不需要那里满足有限图迹恒等式。于是
\[
\begin{split}
|E_{\mathcal Q^H_{R,k}}g_H-E_{\mathcal Q_{R,k}}g|
&\le
2\sup_{H,C}|g_H(C)|
 \|\mathcal Q^H_{R,k}-\mathcal Q_{R,k}\|_{\mathrm{TV}}\\
&\quad+E_{\mathcal Q_{R,k}}|g_H(C)-g(C)|
\longrightarrow0 .
\end{split}
\tag{C4D10}
\]
第二项用实际律下 \(C\) 几乎处处有限及 bounded convergence。若 TV 采用总变差质量而非概率距离的约定，前面的 2 可以去掉，对结论无影响。这一步不声称删域核对全部 \(C\) 一致收敛，不定义无限 partition quotient，不交换无限阶场导数。先固定 \(R\) 的确定界允许增长；尺度一致常数来自有限 C4D7。

令 \(\theta_{r,k}=\theta_{r,R,k}\)、\(M=M_R(C)\)、\(\tau=\tau_R(C)\)，得到
\[
\boxed{\begin{aligned}
E_{\mathcal Q_{R,k}}[M^4+6(\tau-2)^2]&\le200\theta_{3,k}+24\le224,\\
E_{\mathcal Q_{R,k}}[M^4+6\tau^2+24M^2]
&\le200\theta_{3,k}+48\theta_{1,k}\le248,\\
E_{\mathcal Q_{R,k}}[M^2+\tau]&=2\theta_{1,k}.
\end{aligned}}
\tag{C4D11}
\]
这也证明 C4D4 的原根部分；\(E\tau^2\le248/6=124/3\)，不要求 \(\tau-2\) 有固定符号。

## 4. 保留原两端点混合及其实际源系数

C4D2 的混合全程保持原 \(V_R\)。由于条目非负，
\(\sum_kw_R(k)v_{R,k}=f_R\) 逐项，Tonelli 给
\[
\sum_k\rho_R(k)\theta_{r,R,k}
=\psi_{r,R}:=\frac{f_R^{\mathsf T}A_R^rf_R}{V_R},
\qquad 0\le\psi_{r,R}\le1.
\tag{C4D12}
\]
末界也直接来自 \(\|A_R\|_{\mathrm{op}}\le1\) 与
\(\|f_R\|^2=\sum_iq_R(i)F_R(i)^2\le\sum_iw_R(i)F_R(i)=V_R\)。
混合 C4D11 因而不是只留下一个粗常数，而是
\[
\boxed{\begin{aligned}
E_{\mathcal Q_R}[M^4+6(\tau-2)^2]&\le200\psi_{3,R}+24,\\
E_{\mathcal Q_R}[M^4+6\tau^2+24M^2]&\le200\psi_{3,R}+48\psi_{1,R},\\
E_{\mathcal Q_R}[M^2+\tau]&=2\psi_{1,R}.
\end{aligned}}
\tag{C4D13}
\]
全部有序通道、重合端点、真正的 \(F_R(k)\) 和 \(V_R\) 均未改变。没有已证理由让 \(\psi_{3,R}\) 沿全部尺度趋零或保持正下界；本稿不加此结论。

## 5. 已有 pair 均值恒等式与远观察坐标的 Hilbert–Schmidt 尾

先明确先行归属。原两端点完整分量的删域均值恒等式及其 GKS 上界已经是 NW18／GE2 的结果；这里仅按本稿实际无限律实现，并使用它证明以下空间应用。QFM17 的原有限根响应
\[
E_{\mathcal Q^H_{R,k}}B_{H,C}(i,j)
=-\frac{\kappa_{4,H}(X_{w_{R,H}},\sigma_k,s_i,s_j)}
       {2F_{R,H}(k)}
\le\frac{f_H(i)v_{H,k}(j)}{F_{R,H}(k)}
\]
按 C4D8–10 逐个固定 \(i,j\) 过限，再作 C4D2 的正混合，给
\[
E_{\mathcal Q_R}B_{R,C}(i,j)
=-\frac{\kappa_{4,c}(X_{w_R},X_{w_R},s_i,s_j)}{2V_R}
\le \frac{f_R(i)f_R(j)}{V_R}.
\tag{C4D14}
\]
这里 \(s_i=\sqrt{q_R(i)}\sigma_i\)，\(X_{w_R}=\sum_xw_R(x)\sigma_x\) 在固定 \(R\) 绝对有界。涉及源求和的四阶 cumulant 极限由 \(\sum_xw_R(x)<\infty\)、有界自旋和有限自旋矩收敛证明；无需新高阶 Ursell 单调性。亦可直接将 GE2 的有限原 pair 恒等式按 ID10 过限。对其上界，展开 \(X_{w_R}^2\) 为非负偶乘积并用 GKS，得到
\(E[X_{w_R}^2\sigma_i\sigma_j]\ge V_RG_c(i,j)\)。
这些是旧响应的明确归属，不把它重称为本稿发现。

定义 \(P_{M,R}\) 为 \(\ell^2(\mathbb Z^3)\) 中限制到 \(Q_{MR}\) 的正交投影，并设
\[
\tau_R^{\mathrm{out}}(M,C)
:=\|B_{R,C}-P_{M,R}B_{R,C}P_{M,R}\|_{\mathrm{HS}}^2
=\sum_{i\notin Q_{MR}\ \mathrm{or}\ j\notin Q_{MR}}B_{R,C}(i,j)^2 .
\tag{C4D15}
\]
它衡量核的观察坐标尾；即使 \(C\subset Q_{MR}\)，补域响应也未必在这个盒外为零。不能把它与事件 \(C\not\subset Q_{MR}\) 认作同一个量。

逐项 \(B_{R,C}(i,j)^2\le A_R(i,j)B_{R,C}(i,j)\)、C4D14 和 \(A_Rf_R\le f_R\) 给
\[
\begin{split}
E_{\mathcal Q_R}\tau_R^{\mathrm{out}}(M,C)
&\le \frac2{V_R}\sum_{i\notin Q_{MR}}f_R(i)(A_Rf_R)(i)\\
&\le\frac2{V_R}\sum_{i\notin Q_{MR}}f_R(i)^2
\le\frac{2\lambda_R}{V_R}\sum_{i\notin Q_{MR}}w_R(i).
\end{split}
\tag{C4D16}
\]
所有求和通过 Tonelli；对角项仍在。该论证不靠 \(B\) 的正半定性。

为完整给出分母和 Gaussian 尾，利用 \(G_c(z)=G_c(-z)\ge0\)，
\[
\begin{split}
F_R(x)
&=w_R(x)\sum_zG_c(z)w_R(z)
           \cosh(x\cdot z/R^2)
\ge\lambda_Rw_R(x),\\
V_R&\ge\lambda_R W_{2,R},\qquad
W_{2,R}:=\sum_xw_R(x)^2\asymp R^3 .
\end{split}
\tag{C4D17}
\]
这也是全实 Gaussian 方差比较的一种直接证明；不主张相较 CT／OL 的首次性。对 \(R\ge1,M\ge2\)，盒外有 \(|x|_2^2>M^2R^2\)，故
\[
\sum_{x\notin Q_{MR}}e^{-|x|_2^2/(2R^2)}
\le e^{-M^2/4}\sum_xe^{-|x|_2^2/(4R^2)}
\le C R^3e^{-M^2/4}.
\]
Gaussian 求和上下界均由格点立方体计数或一维积分比较得到，常数与 \(R,M\) 无关。于是
\[
\boxed{\quad
\sup_{R\ge1}E_{\mathcal Q_R}\tau_R^{\mathrm{out}}(M,C)
\le C e^{-M^2/4}.
\quad}
\tag{C4D18}
\]
它是原 pair 法的结论，不是所有远物理根 \(k\) 的一致条件尾，也不涉及正时间的场依赖删域核。

又 \(0\le\tau^{\mathrm{out}}\le\tau\) 和 C4D4 给
\(E(\tau^{\mathrm{out}})^2\le124/3\)。对 \(1\le p<2\)，Hölder 插值为
\[
\sup_{R\ge1}E_{\mathcal Q_R}(\tau_R^{\mathrm{out}}(M,C))^p
\le (Ce^{-M^2/4})^{2-p}(124/3)^{p-1}.
\tag{C4D19}
\]
\(p=1\) 即 C4D18。没有从这个二阶上界推出 \(p=2\) 的空间消失、\(\tau^2\) 的 UI 或删域核的强连续空间紧性；还可能缺少局域坐标正则性。GE 已在其指定 Gaussian／SQ、有限外盒／观察窗口及外盒极限顺序合同内给出更强的原 pair 静态删域平方指数尾，本稿不否定或重付该限定成果；C4D11–19 的合同不采用 SQ 或两点纯幂包。

## 6. 真正的三阶占据量 UI 和改进空间误差

在同一两色完整记录内，仍令 \(S\) 为第一色 marked odd-edge component，\(T\) 为第一色 complete positive-support component。CTP18 的原耦合有
\(S\subseteq T\subseteq C\)，包括重复物理 mark 的 singleton。
对 \(E\in\{S,T,C\}\)，原根律及原 pair 律均满足
\[
\begin{gathered}
E M_R(E)^4\le224,\qquad
E[M_R(E)^p\mathbf1_{\{M_R(C)>K\}}]\le224K^{p-4}
\quad(0<p<4),\\
E M_R(E)^p\le14^{\,4-p}224^{\,p-3}
\quad(3\le p\le4).
\end{gathered}
\tag{C4D20}
\]
前两式由同一记录 \(M_R(E)\le M_R(C)\) 及 C4D4；末式保留已闭合 QTM／CTP 的三阶常数 14，再作 Hölder。特别三阶真实质量尾至多 \(224/K\)，而第四阶自身 UI 仍不能由第四矩上界推出。

仅对原 \(\mathcal Q_R\)，采用已有 CT9／CTP22：
\(\mathcal Q_R(C\not\subset Q_{MR})\le C_{\mathrm{CT}}/M\)，
\(R\ge R_0,M\ge4\)。Hölder 给
\[
\boxed{\quad
E_{\mathcal Q_R}\!\left[
 M_R(E)^p\mathbf1_{\{C\not\subset Q_{MR}\}}\right]
\le224^{p/4}(C_{\mathrm{CT}}/M)^{1-p/4},
\qquad0<p<4 .
\quad}
\tag{C4D21}
\]
\(p=2\) 将 CTP 的平方空间误差从 \(O(M^{-1/3})\) 改进到
\(O(M^{-1/2})\)；\(p=3\) 给新可用的 \(O(M^{-1/4})\) 三阶空间误差。有限 CT6 的未归一化质量／原分母历史仍由 CT 的既有固定尺度过限保留，并非本稿直接宣称所有有限外图的 normalized escape 一致。

定义原耦合的分量测度
\[
\mu_R^E=\sum_{x\in E}q_R(x)\delta_{x/R},\qquad E\in\{S,T,C\}.
\tag{C4D22}
\]
对任意有界 Borel \(f\) 及 \(f_M=f\mathbf1_{[-M,M]^3}\)，
\[
|\mu_R^E(f)-\mu_R^E(f_M)|
\le\|f\|_\infty M_R(C)\mathbf1_{\{C\not\subset Q_{MR}\}}.
\]
对 \(1\le m\le3\)、任意 \(E_1,\ldots,E_m\in\{S,T,C\}\) 和有界 \(f_1,\ldots,f_m\)，对乘积依次换一个因子得到
\[
\begin{split}
\left|E\prod_{\ell=1}^m\mu_R^{E_\ell}(f_\ell)
-E\prod_{\ell=1}^m\mu_R^{E_\ell}((f_\ell)_M)\right|
\le m\!\left(\prod_{\ell=1}^m\|f_\ell\|_\infty\right)
224^{m/4}(C_{\mathrm{CT}}/M)^{1-m/4}.
\end{split}
\tag{C4D23}
\]
它是同一原法、同一样本的混合乘积误差，不使用不同分量间的独立性。连续空间 cutoff 同样成立，将 \(M\) 解释为 cutoff 等于一的内盒。

若某个实尺度序列 \(R_j\to\infty\) 已有这三种随机有限正测度的联合 narrow 分布极限，则所有有界连续测试的混合矩、总次数 \(m\le3\)，沿该序列满足
\[
E\prod_{\ell=1}^m\mu_{R_j}^{E_\ell}(f_\ell)
\longrightarrow
E\prod_{\ell=1}^m\mu^{E_\ell}(f_\ell).
\tag{C4D24}
\]
证明是 narrow 连续映射和下面真正大于一的矩界：
\[
E\left|\prod_{\ell=1}^m\mu_R^{E_\ell}(f_\ell)\right|^{4/m}
\le224\prod_{\ell=1}^m\|f_\ell\|_\infty^{4/m}.
\]
这给 UI，再对连续变量截断后去截断。Fatou／Portmanteau 只给极限总质量第四矩 \(\le224\)，并不给四阶期望收敛。若已有的是 vague 极限，则先用紧支撑连续 cutoff；旧 CT 空间包含与一阶质量界给有限测度 narrow 紧性，C4D23 再控制去 cutoff 的三阶误差。这里不把已有分量测度紧性重称为新构造，不产生全实尺度唯一极限，更不将这些正分量测度认作原有符号 spin 分布场。

## 7. 同一分量的混合费用及尚未支付的原目标

C4D11／13 的共同预算还有一个不需新假设的具体后果：
\[
2\sqrt6\,M^2\tau\le M^4+6\tau^2,
\qquad
E[M^2\tau]\le124/\sqrt6 .
\tag{C4D25}
\]
这是同一 raw-law 分量上的上界。更一般，对 \(a,b\ge0\)、\(a+2b\le4\)，Hölder（余下一个常数因子）给
\[
E[M^a\tau^b]\le224^{a/4}(124/3)^{b/2}.
\tag{C4D26}
\]
零指数按一解释。若 \(a+2b<4\)，可选 \(r>1\) 使
\(r(a+2b)\le4\)，故相应族具有一致 \(L^r\) 界，确实 UI。
边界 \(a+2b=4\) 只给一阶期望上界，不声称 UI。特别对 \(0<p<2\)，
\(E[\tau^p\mathbf1_{\{\tau>K\}}]\le(124/3)K^{p-2}\)。

这些费用没有原 \(\Pi_0\) 的相对权 \(4f_k^2g_k(C,D)/T_0\)（相对根求和及 \(Q_k\otimes Q_k\)，其中 \(g_k(C,D)=\langle B_C,B_D\rangle_{\mathrm{HS}}\)）、没有实际共同输出的 \(P^{-3}\)、也没有 required inverse-Gram / mean-inside-square 配置。相对 \(T_0\) 可趋零时，raw-law 绝对尾不能直接成为相对张量截断。这是明确仍缺的桥梁，不把它写成已由 C4D25 支付。

native 容量路线的原随机 \(D_R(S)\) 保留 \(|S|^{-2}\) 及短距样本几何；本稿大质量上尾和删域核上矩不支付它的一阶统一常数。新的 native 下尾候选在本稿形成时另行冻结／另审，没有进入本稿证明。原临界正 spin 四阶振幅、一个固定纯幂规范化、全部实网格且无子序列的 \(\mathcal S'\) 场律、全部实 Schwartz 混合矩、完整 OS／聚类、光滑分离相关核和全部有限像 Möbius／SCT 共变的合取继续 OPEN。上述分量三阶矩和静态核费用不证明该合取，也不反驳它。

## 8. 实际阅读、采用边界和指定审查合同

root 对以下闭合链的实际阅读为全文，不以作者摘要或 PASS 标签代替证明：QFM 主稿 412 LF、冻结 201 LF、本人指定完整非作者审票 205 LF、实际作者接收 81 LF；CTP 主稿 284 LF、冻结 158 LF、完整指定审票 241 LF、本人实际作者接收 104 LF。QFM 的有限新证明属于其作者；CTP 的新应用属于 root；本稿新增的随外盒 HS 核／实际-law 过限及其后果由 root 形成。全部身份另由 author-freeze.json 双 hash 绑定，旧冻结件字节不修改。

| 直接来源 | Git blob | 本次或本会话实际读取与采用边界 |
|---|---|---|
| QFM 主稿 | 9ab176a4ae374e0260e6349207fcc313a6499e85 | 全文 412 LF；有限原根第四矩及共同 \(\tau\) 预算、原响应；其高阶未证探索不采用 |
| QFM 作者冻结 | 2887c01a2e317e4043b9bbd1a6b727bc81e79b42 | 全文 201 LF；真实形成／来源范围，非数学前提 |
| QFM 完整审票 | a7d9c8bab22d97dccccee35aa9b98cd88a36871d | root 自己撰写、全文自读 205 LF；不能给本应用增票 |
| QFM 实际作者接收 | 1a12f498997cb3d24e149fd317d3cfcc3f841c9f | 全文 81 LF；闭合接收证据，非第二张独审 |
| [CTP][CTP] 主稿 | 777f43875e22fcaa91243c75addf1f2bedbebcb4 | 全文 284 LF；原率不变、实际记录 TV、原两端混合、native 包含、旧三阶／平方用途 |
| [FE][FE] 主稿 | ad7106aa37f4f4c93936551281544bfd02c55d45 | 本会话全文 215 LF；固定源完整两色分量记录 TV，常数不转为 uniform scale |
| [ID][ID] 主稿 | 51b5f5bd5bd6abdff94a53ffdcde40e1b77c54e3 | 本会话全文 260 LF；可和端点与有限洞的原 normalizer／实际记录 TV |
| [CT][CT] 主稿 | 2b6493be12992cd915ec327625fee959b443fab1 | 实际 LF1–145／243，含 CT1–9 及完整 escape 证明；后续平面部分未全文读，不采用其未读细节 |
| [GE][GE] 主稿 | b46d023fd437fdfb7aa6296ef3307d62131252c1 | 本稿形成前完整 241 LF；明确 GE2／NW18 先行均值响应，以及 GE 指定 SQ 静态指数尾的范围；后者不作本稿前提 |

root 没有新读 FE／ID／CT 的全部审票／接收和所有论文祖先，也没有全文读取 GE 的完整审票或其 NW 主稿／审票原件；后两者仅通过 GE 的精确引用知道身份。本文 C4D14 的有限输入由已经完整审过的 QFM17 和 GE2 正文重建，采用不依赖把这些未读祖先称为已读。CT 的必要 Gaussian／escape 前提及证明按实际读取范围采用；本文 C4D17 另给足所需 Gaussian 分母证明。GE2 与 SQ 高矩的优先归属保持原状。

QFM 的 CJN／BCS 风险核实在其完整审票中另有真实主源范围：root 实际完整读 BCS arXiv:2609.25348v1 的 Appendix A rendered465–524，并读 CJN v2 的所需定义、受限 Prop2 和相关特定段落，没有读整篇全部证明。本稿不依赖一般高阶 Ursell 耦合单调性；也不把辅助受限命题的反例称为最终高阶定理已被反驳。QFM 的重复钉点证明与本稿的概率过限是分别检查的。

请指定非作者逐式完整重建 C4D1–26 和全部未编号论证，重点为：固定无限 \(\lambda_R\)；真实有限／无限 normalizer；对任意固定有限 \(C\) 的 HS dominated convergence；随 \(H\) 变化被积函数的 TV 分解；原 pair 的 \(\psi_r\)；GE2 先行归属和 mean bound；核观察尾与 component escape 的不同对象；Gaussian 分母；Hölder 指数、三阶 UI 和 narrow/vague 范围；未支付的原相对 \(T_0\) 与正时间费用。任何依赖作者或旧审者角色须如实披露，旧链票数不自动成为本应用票数。

本稿形成阶段只有 root 写新数学正文，无其他人提供本稿新公式、证明或修补。并行作者只通报了各自候选的冻结和范围；root 未将其未审新结果用作前提。没有数学枚举、CAS、浮点扫描、模拟或旧 checker；行政 Python 仅通过 uv 管理文本及身份。AGENTS.md 已全文读且不变 blob 0f0b092d419aeb62b1cccce22a8c66929b38e05a；AGENTS2.md 未读。新文件只在 scratch 形成，既有冻结件、其他 unit、共享规则及 remote 不修改；自然批次采用需真实审查与作者接收闭合。

[CTP]: https://github.com/TheorySwampland/ising-model/blob/c3c95387fe095e459b7f7c7ce5f7ee42219c769b/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/work/critical-current-third-moment-passage.md
[FE]: https://github.com/TheorySwampland/ising-model/blob/19160e9dede421565ba20ad4490b228bbfda5ea0/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/fixed-source-current-exhaustion.md
[ID]: https://github.com/TheorySwampland/ising-model/blob/19160e9dede421565ba20ad4490b228bbfda5ea0/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/summable-critical-current-deletion.md
[CT]: https://github.com/TheorySwampland/ising-model/blob/19160e9dede421565ba20ad4490b228bbfda5ea0/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/component-containment-and-reflected-hilbert-tails.md
[GE]: https://github.com/TheorySwampland/ising-model/blob/c3c95387fe095e459b7f7c7ce5f7ee42219c769b/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/static-exponential-covariance-deletion-tails.md
