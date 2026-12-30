# 第 29 批：双根簇分解与实际命中源集的加权支付

2026-10-09 UTC。Unit 仍为 Ising 3.3.4。**原始非高斯共形标度极限命题仍 OPEN，未证明也未反驳。** 本批接续已发表并完整回读的第 28 批，在原 NS 法则、原完整 Gaussian 源及同一个保留停时上，证明无命中部分的系数一支付、奇数命中的精确消失，以及实际命中源集相关平方的联合预算。

采用的两件新数学稿分别是 [DRC canonical v2](../../../minimum-lift-source-budget/review/preparation/source-copies/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/double-root-source-hit-payment-batch29.md) 和 [HSA](../../../minimum-lift-source-budget/review/preparation/source-copies/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/hit-source-anchor-payment-batch29.md)，各有 native 的完整非作者审查：[DRC review](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/review-double-root-source-hit-payment-batch29.md)、[HSA review](../../../minimum-lift-source-budget/review/preparation/source-copies/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/review-hit-source-anchor-payment-batch29.md)。作者均为 scale；native 未参与两稿形成。上游作者身份、原稿版本与实际读取范围保留，不重复增加祖先审票。root 负责接续、完整主稿／审稿阅读和本汇总，不另记数学独审票。

## 1. 远端接续与原始目标

固定内容 intake 为 a2987e7758971981e5e54d410fc81885e17b1cd6，完整 tree 5a8b6d9376fe6e0ec936f057ae774ae08b990cb9，共 7,807 非目录叶，本 unit 564 叶。写前另读 2b620d5b55b7a68ec1c95d42840a9966be1b39fc 的完整 tree 14b00db9c3ecc2eb1aa1bff60cf74b2b98a70487，本 unit 仍逐 mode/type/blob 相同。未来实际发表父提交必须再次核对，不把这些快照当作持续不变的 main。

上一批研究提交 623608795e7525dbb01cbb314119e248f7d548cd，实际父 193c65493c751d726509ced94a1d6fed3457bd2f；33 个改变文件、27 新增、零删除，7,767→7,794 叶。全部 33 原始正文共 1,172,113 字节已逐字、字节数、LF/CR、Git blob、SHA256 全等回读，完成于 03:29:54.598450 UTC。其独立回执 a2987e77 的实际父为 0afe8224e3f75770ee7a3dade2fef47bfcbbdc0b；30,032 字节、672 LF、0 CR 完整回读于 03:32:36.146612 UTC，blob b2a7788568176ee5d2d6ec72bbad69ac8a56c45e。详见已发表回执与[本批远端地图](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/input/remote-main-intake-batch29.md)。

原题以完整题面及 Precision A为准：固定临界自由最近邻零场三维 Ising、固定 \(\Delta_\sigma\in(1/2,1)\) 与 \(c_{\rm norm}>0\)，
\[
\Phi_a(f)=c_{\rm norm}a^{3-\Delta_\sigma}\sum_x\sigma_xf(ax)
\]
须沿全部实 mesh 收敛到唯一温和随机场，所有固定实 Schwartz 混合矩收敛；同一最终场非 Gaussian，满足完整 scalar OS、欧氏不变性和聚类；分离点核光滑、二点规范化为 \(|x-y|^{-2\Delta_\sigma}\)，对所有有限可容许 Möbius 变换含 SCT 协变。本批只推进其中实际非高斯幅度的原电流接口，不把它当作已完成其余联合义务。

## 2. 模型、实际源与同一个原历史

有限证明先取连通、无自环、零场自由铁磁图，所有边有共同有限 \(J>0\)，\(t=\tanh J\in(0,1)\)。临界应用固定 \(J=\beta_c\)，不代入数值温度。\(g_H(A)\) 表示实际自由相关；物理重合标签以对称差消去，\(g_H(\varnothing)=1\)。

非负非零源 \(w\) 给 \(V=\sum_{x,y}w_xw_yg_G(x,y)>0\)。原 \(\mu\) 先按 \(w_aw_bg_G(a,b)/V\) 抽生成标记，再抽实际 sourced-plus-vacuum 两色电流，使用既有同步 NS 查询规则。第一残余源可含任意多个点；不能换成只跟踪一对电荷的 TIP。原 \(P\) 另加独立原目标 prior，proper \(Q_1\) 有其四源 prior 和共同预分离停时；这些法则均与下面的节点辅助电流不同。

固定实际前缀、目标 \(x,y\) 及下一非桥边 \(e=uv\)。\(C\) 是含这条未回答边的查询分量，\(D=C-e\) 连通，\(S\) 是实际第一色源在 \(C\) 内的限制，有限且偶。以下局部公式取 \(x,y\in C\)；其他目标 sector 在第 5 节按零局部贡献处理。此处其他分量因子从局部响应／kernel 比中消去；这不允许删去 JPA 全局联合振幅中的外部分量因子。记
\[
\begin{gathered}
\alpha=g_D(S),\quad \beta=g_D(S\triangle uv),\quad
\alpha'=g_D(S\triangle xy),\quad
\beta'=g_D(S\triangle uv\triangle xy),\\
\gamma=g_D(uv),\quad g=g_D(xy),\quad
h=g_D(uv\triangle xy),\quad \mathcal C=h-\gamma g\ge0,\\
d=1+t\gamma,\qquad N=\alpha+t\beta,\qquad
N'=\alpha'+t\beta',\qquad s=g_C(S)=N/d>0.
\end{gathered}
\tag{B29.1}
\]
这里 \(uv\)、\(xy\) 都按源集合对称差解释。精确一边展开给
\[
p=t\beta/N,\qquad q=t\beta'/N',\qquad r=N'/N,
\quad
J_{xy}=r|q-p|=\frac{t|\alpha\beta'-\beta\alpha'|}{N^2},
\quad \Delta_{xy}=\frac{t\mathcal C}{d}.
\tag{B29.2}
\]
\(J_{xy}\) 是加权局部 variation，\(\Delta_{xy}=G_C(x,y)-G_D(x,y)\) 是普通协方差删除损失。固定前缀的可行源有有限路径见证，故所除相关严格正；这里没有统一源相关下界。

## 3. 双根簇与外部可行性平方

在 \(D\) 上另取两个独立**整数**电流，源为 \((uv\triangle xy,\varnothing)\)。令 \(E=\{u\not\leftrightarrow v\}\)，并在 \(E\) 上记录两完整正支撑根簇 \(C_u,C_v\) 及两色在所有关联边上的整数计数，\(U=C_u\cup C_v\)。这是节点辅助法则，不是原探索电流在该前缀的条件分布。

每个支撑分量所含形式源出现次数为偶。因此在 \(E\) 上，每个根簇各含一个形式目标出现，全部四个形式根均在 \(U\)。证明保留重合标签：\(x=y\) 时 \(E\) 为空；\(xy=uv\) 时辅助源虽为空，两形式根簇仍可不同。残余源命中数则按真正集合 \(S\) 计，不按形式标签重数计。

给定一个在 \(E\) 内且有正质量的完整整数根数据，跨出 \(U\) 的两色计数全为零，所有辅助源都在内部。外部条件律恰为 \(D\setminus U\) 上两独立真空电流。于是外部源可行事件的条件概率为
\[
f^2,\qquad f=g_{D\setminus U}(S\setminus U).
\tag{B29.3}
\]
这包括外图断开、外源不可能及外源为空的情况，分别按真实自由相关取零或一；并未省掉外域源因子。

DRC v1 的临界段曾把外部双真空断言写成“每个固定数据”。独审指出：为证明总质量一的根数据 TV，稿子在 \(E^c\) 也定义了重复根簇数据，但此时目标源可能仍在外部。canonical v2 唯一增加 31 个 ASCII 字节，将断言明确限为 \(E\) 上有正极限质量的数据。所有用于估计的 integrand 在 \(E^c\) 上已为零，公式与常数均不变。[原 v1](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/double-root-source-hit-payment-batch29-v1.md)、两份作者源账及[精确可逆修订](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/input/double-root-source-hit-payment-versions-batch29.json)均原串保留。

SFN 已有的源可行性切换恒等式与上述条件分解给出
\[
h\,\mathbb P_{\rm aux}(E)=\mathcal C,\qquad
\alpha\beta'-\beta\alpha'
=h\,\mathbb E_{\rm aux}
\left[1_E(-1)^{|S\cap C_u|}f^2\right].
\tag{B29.4}
\]
符号不可删：两根簇各命中奇数源时贡献为负。总命中数 \(|S\cap U|\) 若为奇数，因 \(S\) 偶，外源必为奇数而 \(f=0\)。所以**所有奇数命中项精确消失**，不限于单次命中。

## 4. 无命中项由普通损失以系数一支付

在 \(S\cap U=\varnothing\) 上，符号为正，GKS 删除比较给 \(0\le f\le \alpha\le s\)。因此其未归一化 minor 贡献 \(M_{\rm avoid}\) 满足
\[
0\le M_{\rm avoid}\le\alpha^2\mathcal C,\qquad
\frac{tM_{\rm avoid}}{N^2}
\le\frac{t\mathcal C}{d^2}
=J_{xy}^{\rm vac}
=\frac{\Delta_{xy}}d.
\tag{B29.5}
\]
\(J^{\rm vac}\) 是同一查询边空第一源的确定性比较量，不是改抽原探索源后的新实验。定义保持全部放大的非负余量
\[
\Xi_{xy}
=\frac{th}{N^2}\,
\mathbb E_{\rm aux}\left[
1_E1_{\{|S\cap U|\ge2\}}f^2
\right].
\]
奇数项本来为零；三角不等式遂给
\[
0\le J_{xy}\le J_{xy}^{\rm vac}+\Xi_{xy}
\le\Delta_{xy}+\Xi_{xy}.
\tag{B29.6}
\]
没有把一次辅助“命中”概率当作真实成本；\(th/N^2\) 与外部 \(f^2\) 全部保留。目标重合、零 \(\mathcal C\)、空源、非分离强制桥给相应零项或真空等式。会分离目标的答案在共同停时前不读取。

## 5. 原目标权重和原时域中的累计量

令 \(\sigma\le T\) 是共同树上的停时，\(T\) 为原正常完成／回答目标分离边之前的共同停时；\(0\le z_k\le1\) 为原信息可预测掩码。停时和掩码可以保留原目标，但不能由后来辅助根数据选择。对固定完整 \(\mu\) 记录逐个目标取同一个允许的前缀，定义
\[
\mathfrak J_z^\sigma=
\frac1V\mathbb E_\mu\sum_k\sum_{x,y}
w_xw_y1_{\{k<\sigma\}}z_kJ_{xy,k},
\quad
\mathfrak X_z^\sigma=
\frac1V\mathbb E_\mu\sum_k\sum_{x,y}
w_xw_y1_{\{k<\sigma\}}z_k\Xi_{xy,k}.
\tag{B29.7}
\]
只在上述非桥局部量有效的 sector 记项，其余置零。权重里没有额外初始 \(G_G(x,y)\)：它从原目标 prior 与 \(a_k=r_k/G_G(x,y)\) 的响应密度中恰好相消。

令 \(\tau\) 是原完整 NS 完成时刻，
\[
l=\mathbb E_\mu[1-V_{H_\tau}(w)/V]\le\delta,\qquad
\delta=-\frac{\kappa_4(M_w)}{2V^2},\quad M_w=\sum_xw_x\sigma_x.
\]
这里完整普通损失可含桥损失，不声称非桥项恰好耗尽它。逐节点用 (B29.6)，再以完整普通望远镜支付，得到
\[
\boxed{\mathfrak J_z^\sigma\le l+\mathfrak X_z^\sigma.}
\tag{B29.8}
\]
这是一份所有原历史、目标和根数据共同的预算，不逐源点或逐连接见证重复支付。余量可以取扩展非负值。

## 6. 命中子源的相关平方与真实有限测度

限制到 \(E_{\rm ev}=E\cap\{|S\cap U|\text{为偶数}\}\)。令
\[
W=S\cap U,\qquad S_{\rm out}=S\setminus U,\qquad
\chi=g_C(W)>0,\qquad B=f^2/s^2.
\tag{B29.9}
\]
此处 \(W\) 为偶源，空集允许且 \(\chi(\varnothing)=1\)。\(\chi\) 必须取在**删边前实际分量 \(C\)**，包含尚未回答的 \(e\)；它是目标依赖辅助根簇实际命中的源子集相关。

对每个固定根数据，GKS 在 \(C\) 内拆分两不交偶源，再删边和 \(U\)，得
\[
s=g_C(S)\ge g_C(W)g_C(S_{\rm out})
\ge \chi f,\qquad \boxed{\chi^2B\le1.}
\tag{B29.10}
\]
不要求 \(U\) 是一顶点支路或固定 separator，也不要求 \(S\) 只有两点。

把实际历史、原目标权重和辅助核一起定义为有限正测度：
\[
\int F\,d\nu_z^\sigma
=\frac1V\mathbb E_\mu\sum_k\sum_{x,y}
w_xw_y1_{\{k<\sigma\}}z_k\,\frac{th_k}{d_k^2}
\mathbb E_{{\rm aux},k}\!\left[1_{E_{{\rm ev},k}}F\right].
\tag{B29.11}
\]
同样仅记非桥局部 sector。由 \(h\mathbb P(E)=\mathcal C\)，
\[
\nu_z^\sigma(1)\le l\le\delta,\qquad
\boxed{\int\chi^2B\,d\nu_z^\sigma\le l\le\delta.}
\tag{B29.12}
\]
\(\nu\) 是有限测度，不是归一化概率或重采样后的探索律。辅助数据依赖的 \(0\le A\le\chi^2\) 也可放入积分得到 \(\int AB\,d\nu\le l\)，因为先在每个真实前缀内部积分；不能把随机 \(\chi\) 抽成单一可预测标量 \(\chi_k^2J_k\)。

DRC 带符号等式和非负余量分别变为
\[
\mathfrak J_z^\sigma\le\int B\,d\nu_z^\sigma,\qquad
\mathfrak X_z^\sigma=
\int1_{\{W\ne\varnothing\}}B\,d\nu_z^\sigma.
\tag{B29.13}
\]
第一式一般不是等号：局部辅助期望内可有正负抵消。第二式是原余量的精确表示，没有换成未放大的命中概率。

## 7. 阈值与短连接类的实际支付

对任意确定性 \(0<\kappa\le1\)，记
\(\mathfrak X_{<\kappa,z}^\sigma=\int1_{\{\chi<\kappa\}}B\,d\nu_z^\sigma\)。它只含正偶数命中，是 DRC 余量的子部分。则
\[
\boxed{\int1_{\{\chi\ge\kappa\}}B\,d\nu_z^\sigma\le\kappa^{-2}l,\qquad
\mathfrak J_z^\sigma\le\kappa^{-2}l+\mathfrak X_{<\kappa,z}^\sigma.}
\tag{B29.14}
\]
空命中已在被支付的部分中。固定每个实宽度 \(R\) 后，可取确定性 \(\kappa_R\)；在指定正亏损塌缩分支上，\(\delta_R/\kappa_R^2\to0\) 使这一部分趋零。它本身不控制互补弱相关类。若 \(\delta=0\)，\(\nu=0\) 直接使所有非负积分为零，不需除以亏损。

设 \(\ell_C(W)\) 为实际 \(C\) 内边界为 \(W\) 的有限边集 \(\Gamma\) 的最小边数。原有 GKS 连接机制给
\[
\chi\ge t^{\ell_C(W)},\qquad
\boxed{\int1_{\{\ell_C(W)\le m\}}B\,d\nu_z^\sigma
\le t^{-2m}l,\quad m\in\mathbb Z_{\ge0}.}
\tag{B29.15}
\]
这对“存在一个短见证”的整个并集只用一份预算。见证可以离开 \(U\)，可以使用未回答的 \(e\)，不能使用已回答并删去的边。特别 \(W=\{u,v\}\) 的整块辅助幅度由 \(t^{-2}l\) 支付，与 \(D\) 中绕开 \(e\) 的路径多长无关。

沿 \(\delta_R\to0\) 的分支，若
\[
m_R=\lfloor a_*\log(1/\delta_R)\rfloor,\qquad
0<a_*<[2\log(1/t)]^{-1},
\]
则
\[
\delta_Rt^{-2m_R}
\le\delta_R^{\,1-2a_*\log(1/t)}\longrightarrow0.
\tag{B29.16}
\]
\(\chi<t^m\) 蕴含 \(\ell_C(W)>m\)，不反向等同。长总连接可能来自许多相邻源对，并不强迫其中一对宏观分离；这也不是这些辅助数据在原保留区有正频率的定理。

## 8. 同一个 RA 保留区的必要余量下界

保留既有 RA 的初始宏观标记事件、likelihood 带、协方差阈值、前瞻时钟、优先级及最后一次允许的超限回答，不替换为径向或 TIP 法则。令
\[
c=3-2\delta,\qquad K_*=\max\{4t^{-3},3M\}.
\]
BT 所含 HG/EA/两端口类与 TC 真正整分量／一顶点互补源类的并集，共用同一第二色预算，花费至多 \(2K_*l\)；TC 仍需 \(0<b_*\le1\)。在原固定同一 \(H\) 家族、相应足够大尺度及 \(0<\delta\le1/2\) 上，其补集 rest 满足
\[
\mathcal H_{\rm rest}^\sigma
\ge[\alpha_H-(9M+2K_*)\delta]_+,\qquad
\mathcal H_z^\sigma\le\frac2{\sqrt{c\eta}}\mathfrak J_z^\sigma.
\]
因此两种已证形式是
\[
\mathfrak X_{\rm rest}^\sigma
\ge\frac{\sqrt{2\eta}}2[\alpha_H-(9M+2K_*)\delta]_+-\delta,
\tag{B29.17}
\]
\[
\boxed{\mathfrak X_{<\kappa,{\rm rest}}^\sigma
\ge\frac{\sqrt{2\eta}}2[\alpha_H-(9M+2K_*)\delta]_+
-\kappa^{-2}\delta.}
\tag{B29.18}
\]
后式没有额外第二个 \(-\delta\)，因为阈值类已经包含无命中项。下界是放大占用量的必要正下界，不是原 \(\mu\) 下某几何事件的概率下界；不提供任意坏尺度与同一 \(H\) 的交会。

## 9. 真实临界辅助律与限序

DRC v2 先在每个固定有限前缀构造实际临界辅助整数电流。所用 KS 与 critical-rooted 两原稿由作者、独审及 root 各按来源账实际读取；root 本轮全文读了 146 LF 与 188 LF。既有临界输入的 [ADS 原文](https://arxiv.org/html/1311.1937v3) 是自由边界与 plus 边界电流之和的无无限分量结论，转到两个 free 电流依赖临界自旋态相等及局部 spin-to-parity／条件整数重数。root 另核所列 primary 定理和部分证明，精确范围见[primary 读取记录](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/input/primary-ads-reading-batch29.json)，不声称整篇审计。

固定有限删边 \(F\) 的双真空电流，等于原双真空在两色整数计数均于 \(F\) 为零这一正概率事件上的条件法则。有限图中其概率至少
\[
\exp(-2J|F|).
\tag{B29.19}
\]
局部整数电流收敛与该正分母识别实际有限删边律；无无限支撑簇的概率一性质保留。加入固定可行偶源时，精确机制是有界 parity 密度倾斜后再作有限路径 toggle 的推前，使用同一独立 \(t^2\) 支撑装饰。不是不同 boundary 法则在不变配置上的直接互相绝对连续，也不是不带密度地翻转真空样本。

因此固定有限源、固定删边图上的完整辅助根簇几乎必然有限。每个完整整数根数据规定有限内部计数与有限边界零计数，是有限 cylinder；这些数据构成可数空间。逐原子收敛到总质量一给这个根数据空间的 TV 收敛。它不是整个无限电流配置的 TV 收敛，不一致于源大小、删除次数、根半径或 \(R\)。

对于 \(E\) 上正极限质量的数据，条件外图是真双真空；固定外源相关收敛。DRC 局部根 integrand 在固定前缀放大因子之前绝对值至多一，故根数据 TV 与逐数据相关收敛给带符号等式和非负比较。无质量原子不需要条件法则。

随后在每个固定实 \(R>0\) 取原完整 \(w_R(x)=e^{-|x|^2/(2R^2)}\)，直接在已构造的临界 \(\mu\) 历史上定义节点辅助核并用 Tonelli 求和。HSA 的阈值直接在这个极限律上定义，不交换有限体积等号处的指示函数。整个证明不需有限期望查询寿命、不假定 \(\Xi\) 一致可积，也不声称有限盒无限时域的无界幅度期望已趋于临界值。详见[独立来源范围备忘](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/input/critical-source-scope-batch29.md)。

## 10. 当前同行前沿如何进入本批

c709→a298 的完整树比较有 339 变化：320 新增、19 修改、零删除；本 unit 34、3.3.1 为 12、3.3.3 为 274、3.3.5 为 19，其余九 unit 叶身份未变。response 完整读取固定 a298 的七份新报告，84,074 字节、1,310 LF；root 完整读取其 164 LF [前沿备忘](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/input/frontier-a298-batch29.md)，不把这视为 root 全读七报告或采用其链接新证明。

| 报告层已推进的内容 | 本批保留的范围 |
|---|---|
| 3.3.1 P34：原 NS 整个 \(T\) 上，两个可行原 post-source 均至少 \(\varepsilon\) 的累计 KL 有 \(\Gamma(A)[1+2\log(1/\varepsilon)]\) 上界 | 证书在实际删后图且覆盖两回答；不等于 HSA 删前图上的辅助命中子源阈值，也不付坏回答补集 |
| 3.3.3 CP/KR/CO：认证 erasure 下完整内部寿命参考占据及物理 FK 支配 | 必须保留内部时钟、认证规则和 \(e^{-2C^B/3}\) 折扣；逆补偿未付，不能直接变为 \(\int B\,d\nu\) |
| 3.3.3 TSD：TIP 原 crossing 法则中的短源、低系数信息支付 | 源对不变量属 TIP；不能移植到本批允许任意有限残余源的原 NS |
| 3.3.3 PAT／DP：后验完整张量的有限强度控制与完整 bulk 尾，扩大后的平面商预算 | SQ／亏损塌缩、源包络和观察量词保留；不自动给线性初始 \(J_3\) 预算或全尺度交会 |
| 3.3.5 B26／27：有限星图完整张量 \(4024J_3\) 预算；实际格点完整移动源对象和显式 cube 相对近似 | 星图不能推到原立方格；完整对象存在、可近似，不等于其所需相对预算已证 |

所以本批不继续笼统把“完整参考占据”“原全 \(T\) 的任何信息子类”“完整后验张量／移动源对象”列为未知。准确缺口是这里的原法则、原权重、原停止和同一 \(H\) 条件下的弱命中振幅。新报告没有被当作 \(\nu\) 的逆权矩上界或 JPA20 的现成证明。

## 11. 已付部分、来源和剩余输入

新结构是 DRC 的完整整数根簇分解、外部平方、系数一无命中支付，以及 HSA 的实际命中偶子源拆分和联合测度预算。SFN 的可行性平方／切换、GKS 连接，RCF 的投影核心源及其短连接机制保留先行归属。HSA 的 \(W=S\cap U\) 是目标依赖辅助命中子集；RCF 的 \(S_B\) 来自真正一顶点分解下的目标盲投影，没有一般序关系，也没有已证所有 RCF 类被 HSA 包含。

DRC canonical 作者账 19 源，HSA 作者账 10 源；连同两审稿及来源备忘共核 74 行，去重后主来源索引为 26 个正文身份，其中 22 已有远端来源匹配 a298 的 68 路径，4 个为本批内部对象。七报告单独列在[前沿来源账](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/input/frontier-a298-sources-batch29.json)，合计 33 个不同正文身份；ADS 按版本 URL 与实际读取段单列，不伪造整篇原文字节身份。

原 v1/v2、完整非作者审查、初期 pending 元数据和原作者／reviewer 源账按原串保留。root 新全文读取两主稿、两独审、KS、rooted 与来源备忘；其他祖先只继承明确已有范围。HSA 主稿和审稿的聚合显示缺段已用专门段落补读；先前聚合来源字段显示也已单独补齐，不把截断输出算作完整阅读。

仍待证明的具体足够输入是，在原 rest 测度与同一 \(H\) 塌缩分支，找到确定性 \(\kappa_R\) 使
\[
\boxed{\delta_R/\kappa_R^2\to0,\qquad
\int_{\{\chi<\kappa_R\}}B\,d\nu_{{\rm rest},R}^\sigma=o(1).}
\tag{B29.20}
\]
更强的 \(\int\chi^{-2}\,d\nu_{\rm rest}=o(1)\) 也足够，但未证。有限总质量 \(\nu(1)\le\delta\) 不支付这些逆权矩；初始源 prior 矩不能直接换成费用选择的整段历史矩。若得到 (B29.20)，才会与 (B29.18) 冲突，排除该指定同 \(H\) 塌缩分支。

任意坏尺度进入一个固定常数 \(H\) 家族的问题仍由 B28 明列，不能因固定 \(R\) 临界构造和源截断已解决而略去。即便之后排除同 \(H\) 幅度塌缩，固定纯幂归一化、全实 mesh 唯一场／全部矩、同一最终场非 Gaussian、完整 OS／聚类及 Möbius／SCT 仍须逐项证明。

后续一顶点支路的辅助根振幅压缩单独形成并审查，不作本批隐含前提。原始问题继续 OPEN。

## 12. 本批执行边界

新数学程序、枚举、模拟、符号计算及旧 checker 重跑均为零。命令只作文字读取、字节复制、原始身份／完整树核对、精确版本与导航差分、相对链接及发布正文验证。第 28 批准备脚本曾把单位相对路径当作 scratch 相对路径而在任何复制前停止，随后新 v2 修正；该元数据历史已记入其 manifest／回执，没有隐藏为数学程序通过。

本 unit 的 564 旧叶中，561 物化旧正文在组装前逐 blob 一致，三件未物化旧叶由 base 保留。本批只允许六个旧导航可逆增补，其余 558 个旧叶完整保护；其他 unit 和根级文件没有写入。发布将重新核 main 和完整树，以 expected_sha、force:false 保留全部未选叶；研究正文逐文件全量 raw 回读一致后，再另发回执并读回其全文。本文记录已完成的前批操作与本批数学采用，不预告尚未执行的本批发表成功。
