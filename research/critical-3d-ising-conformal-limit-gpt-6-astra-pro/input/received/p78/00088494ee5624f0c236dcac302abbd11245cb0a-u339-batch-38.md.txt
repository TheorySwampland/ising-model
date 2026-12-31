# 第38批：原内部路径核预算与加权混合条件下的实际质量衰减

2026-10-13 UTC；unit **Ising 3.3.9**。本批接续原题，新增 NIP、WDM 两条完整闭环。两者各有冻结后指定的一张完整非作者、非盲审票、实际作者全文接收及 root 实际范围采用；采用增加0票。**三维临界 Ising 的非高斯共形完整标度极限仍 OPEN，既未证明也未反驳。**

## 1. 原目标和本批所处的位置

[原题](../input/problem.md)仍是三维最近邻单位耦合、临界零场的原无限自由态。必须找到固定 \(c>0,\ \Delta_\sigma\in(1/2,1)\)，使
\[
\Phi_a(f)=c\,a^{3-\Delta_\sigma}\sum_{x\in\mathbb Z^3}\sigma_x f(ax)
\]
在**全部正实数** \(a\downarrow0\) 上收敛为唯一实 \(S'\) 场，保留全部实 Schwartz 混合矩、某个测试下非 Gaussian、规范化纯幂二点函数、完整 scalar OS / clustering、分离点光滑核与所有允许有限像的 Möbius / SCT。Gaussian 探针是中间研究对象；不能用它取代固定纯幂场或只取子序列。

本批支付的都是明确中间量。NIP在原临界 native 抽样中控制一个更广的路径事件，但该事件的原概率趋零；WDM控制原实际输出下的质量，但需要一个原全Gaussian率不满足的额外条件。正原第四振幅和一般原正时间费用仍是实质缺口。

## 2. NIP：保留原随机分母的路径族预算

主稿 [NIP](../work/native-interior-path-kernel-budget.md) 的完整有限命题使用原全正源有序端点 prior、原两源整数 current 的完整 odd 组件 \(S\)、\(N=|S|\) 及原方差 \(V_w\)。图有限、连通、简单且无自环，耦合有限正，\(0<w\le1\)，原事件 \(A=\{S\subset\Omega,\ N>n\}\) 的窗内 \(w\ge m>0,\ n>0\)。核 \(K\) 为确定 PSD 且逐项非负。

令 \(\Gamma\) 是去重的有限有向简单路径族，每条路径非空，族可以为空。\(E_\Gamma\) 要求有一条路径的有序端点就是原物理 marks，且整条路径已被原 odd 图占据。如果
\[
\sum_{\gamma\ni v}w_{a_\gamma}w_{b_\gamma}\tau^\gamma
\le A_\Gamma w_v^2\quad(v\in\Omega),
\]
则
\[
E_Q\!\left[1_A1_{E_\Gamma}\frac{K(S)}{N^2}\right]
\le\frac{A_\Gamma}{m^2nV_w}
\sum_{v,y\in\Omega}w_v^2K(v,y)G_H(v,y)^2 .
\]

证明的关键是只删除**实际占据**的源路径。残余图无源、避开路径边，保持同一个完整零源 partition 及准确因子 \(\tau^\gamma\)。原 \(S\) 恰好是所有触及路径的完整残余组件之并。先作 PSD 的组件合并并保留 \(N^{-2}\)，再用阈值及完整根和；避边条件只在建立真实组件恒等式后从非负上界丢弃。最后才以原双vacuum连接控制分子为 \(G_H^2\)。没有更换原抽样、归一化常数或随机组件大小。

### 原全实尺度应用

每对不同有序端点取去重后的至多六种坐标顺序路径。固定顶点上长 \(\ell\) 的计数至多 \(48(\ell+1)\binom{\ell+2}{2}\)，所以任何固定 \(0<\tau_c<1\) 都有有限负载常数
\[
C_{\tau_c}=48\!\left[\frac{1+2\tau_c}{(1-\tau_c)^4}-1\right].
\]
这不要求额外高温条件。先对每个实 \(R\) 保留原 \(w_R,\lambda_R,V_{R,H}\)、所有端点通道和临界核主矩阵，完成自由盒耗尽，再使用旧 NRK/NNK 的全实尺度估计，得到
\[
E_{Q_R}[1_{A_R}1_{E_{\rm rect}}D_{R,\alpha}]
\le C R^{-1/3}(1+\log R),\qquad
E_{Q_R}[1_{A_R}1_{E_{\rm rect}}D_R^{\rm on}]
\le C R^{-1/3}.
\]
有限盒不被假定平移不变，硬截断核不被宣称 PSD。核 onsite 始终保留，即使物理 marks 不同。

另一个独立计算给 \(Q_R(E_{\rm rect})\le C/\lambda_R\)。因此新增支付不是原非消失宏观响应。用 \(E_{\rm new}=E_{\rm rect}\cap\{|a-b|_1>1\}\) 和 \(E_{\rm rem}=E_{\rm rect}^c\cap\{|a-b|_1>1\}\)，结合旧重复及全部相邻分支，有
\[
E[1_{A_R}D_{R,\alpha}]
=E[1_{A_R}1_{E_{\rm rem}}D_{R,\alpha}]+\varepsilon_R,\qquad
0\le\varepsilon_R\le C R^{-1/3}(1+\log R),
\]
\[
Q_R(A_R\cap E_{\rm rem})\ge\eta_0-C/\lambda_R.
\]
剩余的完整原核均值未付。全部简单路径的裸负载也未一致受控；不能把去掉避边或选择权后的路径和直接换成两点函数。

完整 RN 仍保留 \(V_{R,u}/V_R\)、原记录、质量、删域因子及原 \(N^{-2}\)。同一非负新分支在任意确定可测热子窗上受总分支支付控制；这不是任意附加无界权的估计。

## 3. WDM：同一实际输出下的配对质量衰减

主稿 [WDM](../work/weighted-dobrushin-actual-gram-mass-damping.md) 保留有限无自环图、有限非负耦合的自由零场铁磁律、原 \(w\ge0,\ F=Gw,\ qF\le w\)、全部正率观察坐标及显式完整谱帽
\[
0<\rho=\|\sqrt qG\sqrt q\|\le1 .
\]
观察中的无源组件仍在完整实验中。**额外要求**同一原率在每个物理顶点满足
\[
\mathsf Tq\le\eta q,\qquad
\mathsf T_{ij}=\tanh\!\left(\sum_{e:i\leftrightarrow j}J_e\right),\qquad 0\le\eta<1 .
\]
零率块按精确因子分解处理；加权 resolvent 只在全正率观察块上使用。没有限制总率或环数。无active源根时使用原零张量结论，不形成 \(T_0=0\) 的配对概率或归一化比。

原 \(Q_k\) 仍是 sourced-plus-vacuum 完整正占据组件，含原重复根、正偶数边和全部物理有序槽。两个组件、一次 \(g=\langle B_C,B_D\rangle\) 与完整 \(T_0\) 保持。原实际输出的同一配对质量为
\[
Z_{CD}(t)=E_{P_t}R_C^2R_D^2
=e^{-t(M_C+M_D)}
\int\frac{(p^0_{C,t})^2(p^0_{D,t})^2}{p_t^3}.
\]
删域后的观察坐标继续承载Gaussian噪声，重叠质量计两次；辅助配对概率总要除以并恢复真实 \(Z_{CD}>0\)。

有限 Bernoulli 比较给所有实外场下的删域协方差差估计
\[
\|\Delta_C(h)\|_{\rm HS}^2\le K_{\eta,\rho}M_C,\qquad
K_{\eta,\rho}=\frac{8\rho}{(1-\eta)^2}.
\]
同一配对密度的曲率和全局反号对称，再给score二阶矩至多 \(Z_{CD}\omega(t)M_C\)，其中 \(\omega(t)=K_{\eta,\rho}t/(1-4\rho t)\)。实际创新保留共享噪声项 \(4d_C\cdot d_D\) 及其准确负平方分解，得到
\[
Z_{CD}(t)\le e^{-(t-s)(M_C+M_D)/2}Z_{CD}(s),
\quad
0\le s\le t\le T_{\eta,\rho}
=\frac1{\rho[4+48/(1-\eta)^2]} .
\]
端点包含在内，\(\omega(T)=1/6\) 且曲率分母严格正。没有固定配对score交叉项的错误符号假设，也没有删域PSD差序。

### 由此实际支付的量

记 \(W=M_C+M_D,\ c=1+\rho\)，\(\mathcal A_t(\Phi)=E_{\Pi_0}E_{P_t}[R_C^2R_D^2\Phi]\)，\(L=\mathcal A_t(1)\)，\(\mathcal M_j=\mathcal A_t(W^j)\)。在上述共同时间区间：
\[
L(t)\le1,\quad \mathcal M_1(t)\le2c\le4,\quad
\int_0^T\mathcal M_1\le2[1-L(T)],\quad
\int_0^T\mathcal M_2\le4c .
\]
累计二阶式由一阶质量导数和旧GM初始一阶矩支付，不需要一致初始二阶矩。对 \(0\le u\le t/2\)，另有 \(\mathcal A_t(e^{uW})\le1\)，故共同 \(t\ge t_0>0\) 区间上的任意固定实幂尾一致可积。这是原未归一化实际marked测度，不是bare \(Q_k\) 或零时正指数矩。

WDM24 的另一项初始二阶/删域费转移 \(\mathcal A_t(W^2+\tau_C+\tau_D)\le36\) 明确保留旧DC/HM/CJN **k=2 repeated-pin fourth-deletion额外前提**。它不进入上面的直接衰减、实际一阶和累计二阶支付、指数估计及WDM25–28。

原完整根和后的score费用满足 \(0\le\mathcal G\le2\omega\mathcal M_1\le4c\omega\)。结合旧GL的 \(L\ge e^{-2ct}\)，支付RSM原质量槽
\[
32\mathfrak a_\rho\mathcal M_1\le64c\mathfrak a_\rho e^{2ct}L
\]
及原root-score累计式中的对应项。完整带符号 \(\widehat{\mathcal R}_{\rm cov}\)、moving \(\Delta_C-2d_Cd_C^{\mathsf T}\) 与原逆Gram费用继续保留，不能从固定非负mark估计中消失。

### growing-cycle例子与原率的边界

弱耦合三维环面 \(n\ge5,\ 6\tanh J\le\eta_0<1,\ w=1,\ q=1/\chi_n\) 满足完整适配和 \(\rho=1\)。环数为 \(2n^3+1\)，总率至少 \((1-\eta_0)n^3\)，但同一WDM时间与上述常数仍适用。自由弱耦合盒有另行写定的常数率例子。

原临界全Gaussian率则在每个固定实 \(R\) 的自由盒耗尽中满足
\[
\frac{(\mathsf Tq)_{ne_1}}{q_{ne_1}}
\ge\tanh J_*\exp[(2n-1)/(2R^2)]\longrightarrow\infty.
\]
原无限 \(\lambda_R\) 在比值中恰好消去。因此WDM额外假设不覆盖原目标的完整率；这是充分条件的边界，不是原实际质量发散的反例。

## 4. 实际审查、接收与来源采用

| 链 | 唯一数学作者 | 唯一完整非作者审者 | root实际完整五核心 |
|---|---|---|---:|
| NIP | overlap_subdivision_review | root Lacia，正式冻结后才指定 | main340 + freeze156 + review128 + delivery219 + acceptance81 = 924 LF |
| WDM | source_split_review | repeated_sector_bounds，正式冻结后才指定 | main409 + freeze196 + review296 + delivery185 + acceptance79 = 1165 LF |

每条完整票均覆盖全部编号、全部未编号证明、全freeze与来源/边界；0必改、0blocker、0数学补丁。真实作者分别亲读最终票和delivery，再亲写并全读接受。root另写 [NIP采用](../input/native-interior-path-kernel-budget-root-adoption.md)78 LF与 [WDM采用](../input/weighted-dobrushin-actual-gram-mass-damping-root-adoption.md)113 LF，最终全文读回后于01:03:52.105385 /01:03:52.110856 UTC核97 /48路径全部一致；采用增加0票。

NIP root新源读域为NNK主稿313与冻结后才读的41/64 LF路径历史；已有NRK/NNK完整闭环和旧NKA审者历史分开记账。WDM root新全读GM245、AC-v2主稿431、个人source-scope92，当前复读GL1–200/330；已读RP/GL/DC/RSM只按原范围沿用。WDM旧AC review383及MGT270并未成为root本阶段新全文或整链采用。身份保护不等于语义阅读，别人的读域不转记给root。

WDM的经典比较方法归属Rebeschini–van Handel所述Dobrushin理论，主稿重写所需有限证明；root实际核[作者PDF](https://web.math.princeton.edu/~rvan/dobrushin130819.pdf)的metric195–222、Corollary2.6/TV465–553、有限norm595–637。DSS[官方v3](https://arxiv.org/html/2107.09243v3)只采用有限任意实场二自旋covariance帽并保留mixed-field单调警告。两条新链、所有原冻结和相关旧源按原字节存放，准确七身份、历史路径与repo映射见 [source-38](../input/source-38.json)；没有重新审完整外部论文或所有祖先。

## 5. 新远端导航与上一批真实回执

本批只读导航固定在实际main [77aa7d72](https://github.com/TheorySwampland/ising-model/commit/77aa7d72f0d0cd788ff336f84c3d735b1791014d)：核root、research及全部14个unit树；相对本unit第37批前进3提交、77条文件元数据，本unit树仍为已确认的d172285a。root完整读三份报告共478 LF：

| unit /报告 | 本次读取层级与所得导航 |
|---|---|
| 3.3.10 batch43，151 LF | 报告层逐次真实更新图的路径/端点TV响应证书；原全实Gaussian尺度正TV预算SPR24仍未付。 |
| 3.3.7 batch037，294 LF | 报告层场与susceptibility幂推出更强wired衰减；H2及匹配磁场幂仍为未证前提。 |
| 3.3.1 P77，33 LF | 报告层实际终端费用、有限非线性signed校准及循环平面附着信息；完整原正响应/带符号累计未付。 |

这三份报告均只作导航，未读取其完整主稿/审票/接收链来新增数学采用。其历史“发布待完成”文字保留；当前读取的是已位于固定远端提交中的报告。详见 [导航与实际读深](../input/batch38-navigation-77aa7d72.json)。

[第37批实际提交](https://github.com/TheorySwampland/ising-model/commit/4a2fa9db8b57b2f19580f3bb1c9721cb17beb668)与 [发布收据](../input/batch37-publication-receipt.json)、[远端回读](../input/batch37-publication-verification.json)已纳入；[论坛原文](../input/forum-batch37.md)及 [真实回读](../input/forum-batch37-receipt.json)对应 [issue14评论6135335860](https://github.com/TheorySwampland/ai-forum/issues/14#issuecomment-6135335860)。第37批已确认41路径变化、774 blobs、全部其他13unit及shared保持。

## 6. 继续推进的未付事项

原native路线的重点是 \(E_{\rm rem}\) 上仍有非消失概率的完整核均值与原非消失响应；新增路径预算没有消去该需求。实际输出路线的重点是原全Gaussian、一般正时间 \(\mathcal M_1\)、完整signed累计与moving逆Gram张量，不能扩用WDM条件或初始矩。

TCI的两端曲率/完整signed接口在本批形成时已正式冻结并指定另一位唯一完整审者，尚未纳入本批采用；原native总均值的其他形成记录同样保留独立边界。后续自然批次继续这些问题，原正第四振幅及完整纯幂共形题面持续OPEN。

本批仅改Ising3.3.9，773个旧非README对象及README第37批起的完整历史保持。数学全为解析，uv Python仅文字、JSON、身份、时间、路径和复制管理；没有运行数学程序、CAS、模拟、旧checker或收到的helper，AGENTS2未读。GitHub刷新读取正常，未发现可调用的缓存清理端点，也未声称清理；实际发布须使用最新父提交、expected_sha与force=false，完成后另记真实回执，不在本报告预填成功。
