# SFR 作者交接：实际场中的双 current、偶 ghost 消去与空间协方差

## 1. 身份与完整目标

本件是 Ising 3.3.9 第十二批的作者交接。唯一对应主稿是 [work/spatial-field-response.md](../work/spatial-field-response.md)，372 LF、25,922 字节，SHA256 为 99e9398587e47b69c1c776364c547d3fee42af1823e280ab8c2f3b6e4d1274af，git blob 为 fbbf83d0c3a8588b92fc46051f74888a8629f34d。正文 SFR1–SFR30 的推导及边界均已作者完整自读；本交接本身不充当非作者审票。

基线为 60ba64860e3fa9414f83d673532a0076c490d4d3；本批只读数学 intake 为 bc175f5bff3d515466877fba44e8a886c1953bf3。作者本批重新全文读取 AGENTS.md、ENTRY.md、input/problem.md、input/README.md，没有读取 AGENTS2，也没有改变旧稿、README、其他 unit 或已保存并发成果。

题面仍是实际三维最近邻单位耦合临界自由态：固定纯幂规范、所有实网格而非子列的完整随机分布与混合矩极限，至少一个实 Schwartz 的非高斯见证，以及题面要求的 OS、聚类、分离点光滑性、二点规范和完整 Möbius 共变。这里只为正磁场构造空间响应接口，绝不把题面的实 Schwartz 非高斯见证另加为正源条件。

本批完整输入的身份如下；正文与这些完整输入的目标一致。

| 路径 | 字节 / LF | SHA256 | git blob |
|---|---:|---|---|
| ../../AGENTS.md（仓库根） | 997 / 30 | afe333ebbc3f829b825e8687cf14fe4281a03f577c9cb0444e46990ce3ec6a92 | a25aef365903faa0f4faed1f8b6255385620b25d |
| ENTRY.md | 5,905 / 67 | 3aa0e08aa216d7a380e05b1222dd7e20c742b3cf318e83fcb1edb48d8e5f8ab5 | 8f3e0c438be4ef4963542abbe0f5c38c6df8a8f9 |
| input/problem.md | 2,354 / 18 | 331b5e45222299eabc7162dc4603c882bae5ebcbda9097b5e1d1ba71caa91634 | 30a1064c0386821a8a3653fa52eb0e8791b92a76 |
| input/README.md | 2,496 / 23 | f894a8ef63fc2cf26f1d469f4daa3a2276bfa63571f2b41d31eb212a75e6db71 | 69e53a77f359b2027ca5153d3973fc1c6820a008 |

## 2. 新支付的精确有限图接口

令实际有限简单图上的耦合 \(J_e\ge0\)，实际指数场 \(b_i\ge0\)。总二点函数记为 \(G_b\)，connected covariance 记为 \(\Gamma_b\)。在 augmented graph 中，每个物理顶点恰有一条强度 \(b_i\) 的 ghost 边；同一物理顶点上的多份场贡献须先相加。

对于两个 currents 的物理部分，源分别为 \(\varnothing\) 与 \(B_{xy}=\{x\}\mathbin\triangle\{y\}\)，定义
\[
A_1=\partial_E n^1,\qquad
A_2=\partial_E n^2\mathbin\triangle B_{xy}.
\]
令 \(C_x\) 是物理并支撑中包含 \(x\) 的分量，\(\mathcal A_{xy}\) 表示 \(C_x\) 避开 \(A_1\cup A_2\)。物理 current 的分布不是零场分布，而是
\[
R_b^B(n)=
\frac{w_J(n)\prod_{i\in\partial_E n\triangle B}\tanh b_i}
{Q_B(b)},\qquad
Q_B(b)=Z_b(B)\big/\prod_i\cosh b_i.
\]
正文保留了这个完整归一化。在其独立乘积律下，SFR10 给出
\[
\Gamma_b(x,y)
=G_b(x,y)\,
E\!\left[1_{\mathcal A_{xy}}
\exp\!\left\{-2\sum_{z\in C_x}\log\cosh b_z\right\}\right].
\]
这是实际场的 connected covariance 恒等式。两份 current 都必须在 \(C_x\) 上没有正偶 ghost 数，因而指数有因子 2。奇 ghost 与物理支撑的相互依赖完整保留在 \(R_b^B\) 与 \(\mathcal A_{xy}\) 中。

定义明确的图形核
\[
\Gamma_b^{\rm odd}(x,y)
=G_b(x,y)R_b^{\varnothing,B_{xy}}(\mathcal A_{xy}),\qquad
D(b)=2\sum_i\log\cosh b_i\le\sum_i b_i^2.
\]
则 SFR12–SFR13 是逐项的相对误差界：
\[
e^{-D(b)}\Gamma_b^{\rm odd}\le\Gamma_b
\le\Gamma_b^{\rm odd},\qquad
0\le\Gamma_b^{\rm odd}-\Gamma_b
\le(e^{D(b)}-1)\Gamma_b.
\]
该界也适用于实际协方差极小及观察点任意远的情形。正文没有声称 \(\Gamma_b^{\rm odd}\) 是某个自旋律的协方差、PSD 核或 Lee–Yang 对象。

同一构造还给出 SFR14 的完整支撑耦合：实际 augmented double-current 支撑，与在同一物理 currents 上只保留奇 ghost 边的支撑对，失配概率至多 \(1-e^{-D(b)}\)。域是任意两组可归一化的偶物理源；不是把实际自旋律耦合到零场自旋律。对任意有号测试 \(u,v\)，SFR16 明确使用绝对值源的零场方差：
\[
\left|u^{\mathsf T}(\Gamma_b^{\rm odd}-\Gamma_b)v\right|
\le(e^{D(b)}-1)
\sqrt{\operatorname{Var}_0(M_{|u|})
\operatorname{Var}_0(M_{|v|})}.
\]
这里依次使用逐项正差、实际 covariance 的 Cauchy–Schwarz 和同图非负场的 GHS；没有从逐项次序推断 Loewner 次序。

## 3. 空间路径界、尖锐校准与实际源场窗

令
\[
d_b(x,y)=\min_{P:x\leadsto y}
\sum_{z\in P}\log\cosh b_z
\]
取所有简单物理路径，包含端点；对角使用单点路径。SFR19 由 SFR10 的实际事件直接推出
\[
\Gamma_b(x,y)\le G_b(x,y)e^{-2d_b(x,y)}.
\]
均匀实际场 \(q\) 时，有限图的衰减因子是
\(\operatorname{sech}^{\,2(d_H(x,y)+1)}q\)。固定 \(q>0\) 后通过实际自由盒及正场唯一性，得到原晶格上距离 \(\|x-y\|_1\) 的同式。这里仍保留总正场二点函数 \(G_q\)，不能改写成 \(G_0\)。

因子 2 由一个完全解析、无数值的真实两自旋例子校准。仅在 \(u\) 施场 \(q\)，边耦合 \(J>0\)，在 \(v\) 无场。求和消去叶子后
\[
G_b(u,v)=\tanh J,\qquad
\Gamma_b(u,v)=\tanh J\,\operatorname{sech}^2q.
\]
该例中奇 ghost 集合为空，路径界及相对误差下界均取等号；\(2\log\cosh q=q^2+O(q^4)\)，总二次成本的首项也精确。因此证明是双 current 机制的直接检查，不依赖扫描的无反例结果。

回到实际原临界模型，令 \(f\ge0\) 为固定非零 Schwartz，\(w_N(x)=f(x/N)\)，
\[
V_N=\operatorname{Var}_{\mu_{\beta_c}^{\rm f}}
\sum_x w_N(x)\sigma_x,\qquad
S_N=\sum_xw_N(x)^2,\qquad n=\lceil N\rceil .
\]
沿用已支付的旧 MW 源几何：
\(S_N\asymp_f N^3\)，\(V_N\asymp_f N^3\chi_n\)，\(\chi_n\to\infty\)。
任意实际有限最近邻自由子图 \(H\)、保留耦合 \(0\le J\le\beta_c\)、限制源 \(0\le w^H\le w_N\)，在裸场
\[
b_x=\frac{t w^H(x)}{\sqrt{V_N}}
\]
有
\[
D(b)\le \frac{t^2S_N}{V_N}
\le C_f\frac{t^2}{\chi_n}.
\]
所以图形核对实际场 covariance 的相对误差和完整支撑失配概率在 \(0\le t\le T_N\)、\(T_N^2=o(\chi_n)\) 上一致趋零。该结论与外盒深度及观察点无关，适用于所有充分大的实 \(N\)，没有取源尺度子列。

对原正源加权方差，SFR25 给出
\[
0\le
\frac{v_{H,b}^{\rm odd}(w^H)-v_{H,b}(w^H)}{V_N}
\le \exp(t^2S_N/V_N)-1.
\]
这控制的是图形核与实际场方差的差；不是实际场方差与零场方差的差。若改用保留方差 \(v_{H,0}(w^H)\ge\eta V_N\) 的补丁自身规范场 \(s w^H/\sqrt{v_{H,0}(w^H)}\)，成本必须改为 \(s^2S_N/(\eta V_N)\)。

对于 MW35–MW36 所需的真实均匀补丁场 \(q_N=A_Nt/\sqrt{V_N}\)，\(A_N=\|w_N\|_\infty\)，先有完整成本 \(A_N^2t^2|H|/V_N\)，只有额外满足 \(|H|\le C N^3\) 才得到 \(O(t^2/\chi_n)\)。保留正方差份额仍须另证。均匀场施于整座无限晶格时 \(\sum b_i^2=\infty\)，这一全局误差界不能越过外体积极限。

SFR17 保留更局部的真实条件分量质量：
\[
\frac{\Gamma_b(x,y)}{\Gamma_b^{\rm odd}(x,y)}
=E^{\rm odd}\exp\{-2\Lambda_b(C_x)\},
\qquad \Lambda_b(C)=\sum_{z\in C}\log\cosh b_z.
\]
若将来取得该条件物理分量的空间场质量控制，可直接使用。对本稿的局域规范场，任何分量却已满足确定性上界 \(2\Lambda_b(C)\le t^2S_N/V_N\)。因此在 \(t=o(\sqrt{\chi_n})\) 区间，偶 ghost 消去本身不能支付固定相对 covariance 损失；固定损失必须同时出现在保留的奇 ghost 图形核中。这是明确的机制边界，不是实际磁化或方差近线性的结论。

## 4. 原模型极限的顺序

SFR29–SFR30 先固定每个实 \(N\) 及有限 \(T\)，再把全 Schwartz 源截到真实自由盒。遗漏源的确定性 \(\ell^1\) 范数趋零，源变量由固定 \(W_N<\infty\) 控制；零场有限柱函数收敛加有界正倾斜，支付实际前两矩及其在 \(t\in[0,T]\) 上的一致收敛。分母由自旋反演对称性至少为 1。

随后可在每个实 \(N\) 选择足够大的实际自由盒，使物理加权场方差逼近原临界自由态的局域源倾斜，误差不超过任取 \(\varepsilon_N V_N\)。再合成已与外盒深度无关的有限图估计，得到 SFR30。在 \(T_N^2=o(\chi_n)\) 下总误差趋零。本稿没有支付外盒深度的定量选择率，也没有声称一个独立的无限体积奇 ghost 核存在；有限图形近似已经足够作该陈述。

任意实 Schwartz 观察源可在 SFR16 的绝对值源方差界下采用同一固定源极限。该扩展不声称有号方差与绝对值源方差可比，更不把非高斯目标缩到正观察源。

## 5. 新来源的实际读域与身份

### 5.1 Ott 原文

实际取得并使用的版本是 Sébastien Ott，Sharp Asymptotics for the Truncated Two-Point Function of the Ising Model with a Positive Field，arXiv 1810.06869v2，26 June 2019，[固定 PDF](https://arxiv.org/pdf/1810.06869v2)。

本地原始 PDF 为 /workspace/scratch/4c66b6323be0/sfr-ott2019v2.pdf，726,094 字节，SHA256 a8d7f97a3d798c34f57b75fa44bec6df431022bf31a9b6379c4559fb697e78aa。此缓存不是新主稿或仓库发布物，来源可按固定版本链接重新取得。Poppler 提示一次交叉引用表修复后成功生成文字和图页；没有用修复提示替代实际读页。

本作者本批实际读域为：

- §1.1 的场约定、固定正场量词、有限程最近邻适用域和正场唯一性说明；Theorem 1.2–1.3 的陈述及证明概览。
- §§2.2–2.4 完整相关 current 定义、ghost 表示、switching 陈述及 truncated covariance 公式。
- §3 的完整 Lemma 3.2 证明，以及 Lemma 3.1 的陈述与其仅引用祖先的证明文字。
- Appendix A.1 的完整 Lemma A.1 陈述及条件 parity 证明。
- 印刷页 5、6、7、9、10、26 的实际本地渲染图像全部查看。工具 screenshot 仅返回文字占位的调用不计视觉检查；计入的视觉读取来自上述 PDF 的本地图页。

没有完整读取或采用一般 Ornstein–Zernike 渐近证明、Lemma 3.1 所引祖先 [12]、独立无限 current mixing 的 A.2/A.3 证明，也没有把固定 \(h>0\) 的定理提升为 \(h=h_N\downarrow0\) 时的统一渐近。尝试 v3 HTML 返回 DisabledError，故不是取得的新版本。

实际图像核对发现一个局部显示差异：v2 印刷 p. 6 将正偶 parity 类对应到 \(\cosh J_e\)，但正偶整数的 factorial 权重和应为 \(\cosh J_e-1\)；含零的偶整数才对应 \(\cosh J_e\)。印刷 p. 26 的 Lemma A.1 使用了正确的正偶条件概率。正文 SFR7 从原始 factorial 权重独立计算，完整区分零、正偶、奇，没有采用 p. 6 的该显示式。这里没有把一个显示差异扩大为对全文定理的否决。

有限 switching 与 parity 分解是经典输入。本文的贡献在于将二者完整合成，保留两个 ghost 副本、物理分量、实际场下的全部 normalizers，并在原尺度得到相对估计及边界。没有声称这些经典 ingredients 首次出现，也没有进行完整优先权文献调查。

### 5.2 P332 本批新增 HVB

以下两件都在只读 intake bc175f5bff3d515466877fba44e8a886c1953bf3 取得，并阅读全文；scope 是该 canonical 内容，不能错绑作者的历史原始版本。

| peer 路径（均在 research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/ 下） | 字节 / LF | SHA256 | git blob |
|---|---:|---|---|
| work/homogeneous-field-variance-budget.md | 21,726 / 256 | 526592a87d9884c663a258d2a9a0f3d6d42c9b9f133c3f83ae8722749627fef2 | 80295344bc4374e12394fbf10d6cc5630159e091 |
| work/review-homogeneous-field-variance-budget.md | 34,593 / 358 | 3b84c58f7094f44d6b91a91c1e44bbd3a85b9c017d9f2f1025792961a1275987 | 47b1c6f2cea0a3e67b12291c43617a63df1fb06d |

本作者独立核过 HVB1–HVB17 的实际有限环面插值、平移不变协方差平方权因子、Riccati 方向及固定正场体积极限。其 Riccati 式给磁化下界；平均及较早场方差预算，是在假设同一均匀磁化上界余量之后推出的必要条件。其 Gaussian 源权比 \(\kappa=S/W\to2^{-3/2}\) 不创造该上界余量。

因此 HVB 是本批路线判断的来源上下文，不是 SFR7–SFR30 的证明前提；它没有独立支付正幅度。本作者全文读其审票是采用核对，不是另发该 unit 的正式审票。其未读 MR/RFM/MC 或 primary 祖先，不因这两份全文读取而变成本作者已核来源。

### 5.3 本 unit 旧稿的本批重叠检查

| 旧稿 | 现有身份 | 本批实际 scope 与用途 |
|---|---|---|
| work/magnetic-window.md | 21,184 B / 404 LF；blob e5f3a966d5af1991c197106e07fd68a62fdf6951；SHA256 d12469fbcacb2ee06791d25ab853e24eee982b415fa15d949b07e6a2ff45d9f2 | 作者前批完整证明与指定审查已保存；本批定向新读 LF 300–404，核 MW28–36、源几何接口及来源边界，不冒充本批对所有旧祖先重读。SFR23 归属旧 MW 的 \(S_N,V_N,\chi_n\) 预算。 |
| work/pin-source-response.md | 33,617 B / 530 LF；blob 64b0a19ab1fd3c25c80c35b2c14d9157e1c4f56b；SHA256 3d1d79cb0d4c9da7d38c18252e6c128f73c47dca279b984d5cddf00f9823eaae | 本批 LF 1–125 完整读取，覆盖 PSR1–PSR7 及证明；旧 scalar \(0\le V-v_b\le(E_bM)^2\)、pin/真实场比较只用于排除重复主张。 |
| work/pinned-curvature.md | 旧冻结件，身份沿既有索引 | 本批 LF 1–150 定向读取，核 PC1–PC4 的正钉公式和原有限 GHS 域；不是本批新定理的祖先证明升级。 |
| work/magnetic-amplitude.md | 20,634 B / 310 LF；blob c65abcbe3b924c56fd3aaf15108b8d6e78120d76；SHA256 8aabf077b58a7b48e2003dfb01b94d0c00a9f7779fb6f3b918afc8b192c46d25 | 本批仅按 forest/matrix/concavity/Loewner 关键词定向导航，核旧 MA14–MA19 有限森林边界；没有新全文读票或将其推广到有环图。 |

新有限场证明使用普通 GKS/GHS 的既有有限 pair-Ising 域，不声称本批重新全文审读它们的历史原文。树上的旧矩阵结论也不是将 SFR16 升为一般矩阵次序的依据。

## 6. 未取得的输入、未采用方向与归属

FK 的精确 connected covariance 包含
\[
\phi_b(x\leftrightarrow y,\ x\not\leftrightarrow g)
+\operatorname{Cov}_{\phi_b}
(1_{\{x\leftrightarrow g\}},1_{\{y\leftrightarrow g\}}).
\]
第二项非负，删掉只给下界。本批使用 switching 的完整恒等式解决这个方向风险；没有利用删项得上界，也没有对改变耦合后的正场 covariance 使用单调性。

root 本批报告已全文核 P338 的 magnetic-path-obstruction-batch-11 主稿及其审票，含固定 summable \(b\ge0\) 的 \(\Gamma_b(x,y)\ge e^{-2\|b\|_1}G_0(x-y)\)。本作者没有读那两份全文，不将 root 报告算作自己的 primary/peer 读取，也不依赖该结论。SFR12 的右侧基准是有明确实际场归一化的奇 ghost 图形核，绝不是把 P338 的 \(G_0\) 比较成本由 \(\ell^1\) 擅换成 \(\ell^2\)。

初始文献检索曾定位 Duminil-Copin–Goswami–Raoufi 的正场/有序区 truncated decay、Lebowitz–Penrose 1973 衰减文献以及既有 Ding–Song–Sun 题录。这些仅是定位或旧范围提醒，本批没有通过它们采用未读证明。Ott 的实际读取已足够支付有限 current 推导，不再为固定 \(h\) 定理扩大重复检索。

本分支没有建立任意有号源的 PSD covariance 比较，没有原临界规范场下奇 ghost 集合与物理分量的定量分离，也没有 uniform infinite-field 的条件分量质量预算。有限图的 \(\sum b_i^2\) 控制不能证明这些剩余输入。SFR19 的小场路径衰减仍是二次场率；在 \(q_N=A_Nt/\sqrt{V_N}\)、\(O(N)\) 分离时，已支付的指数仅 \(O_f(t^2/(N^2\chi_n))\)，不构成临界正幅度。

root 独立开展实际场的 odd spin-insertion / 点过程 / Lee–Yang 计数支线。本稿仅为定义物理 current 边缘律而用经典 \(Q_B\) 展开；没有写入 count、Janossy、Poisson/Bernoulli 或零点计数新命题，也不将 root 本批未审稿当作前提。二者接口可以待各自独立审查完成后再组织。

本稿的固定源图形近似允许 Gaussian-compatible 的奇 ghost 集体响应。没有推出固定 Binder 下界、独立零点位置、纯幂指数、完整场或矩极限、OS/聚类或 Möbius 共变。

## 7. 复核重点与可接续出口

指定非作者可以完整重构正文，优先核以下有限步骤及其原尺度边界：

1. 固定 ghost 自旋的配分函数因子 \(2^{|V|}\)，源对角对称差，以及 \(G_b=0\) 时避免除以零的约定。
2. 原始整数 current 的 factorial 权、有限 switching、物理边缘律的 \(Q_B\) 归一化；偶物理源确保 ghost parity 自动满足。
3. \(\mathcal A_{xy}\) 上的分量 parity 为什么强制 \(y\in C_x\)，以及条件 ghost 数的独立性与两个副本共同产生的因子 2。
4. 相对误差及支撑耦合的对象、源域和总成本；有号 bilinear 界仅经绝对值源及实际 covariance Cauchy–Schwarz。
5. 空间路径界含端点；真实两自旋例子的取等号；总正场 \(G_b\) 保留不变。
6. \(V_N\) 与补丁自身方差的裸场分母，均匀补丁的额外体积条件，\(T_N^2=o(\chi_n)\) 的实际 all-real-\(N\) 量词。
7. fixed-\(N\) 外盒极限只涉及实际自旋律，SFR30 是有限图形近似；没有未经证明的无限奇 current 连通性极限。

整个数学稿没有使用数值枚举、参数扫描、符号恒等式 checker、模拟或旧程序复跑；两自旋校准直接解析求和完成。只进行了原文获取、PDF 文字与图像读取、文件完整性与元数据检查，因此没有新数学工具/output artifact 待复跑。

可接续的具体对象是 SFR8 的实际物理 current 律、SFR10 的避奇事件，以及 SFR17 的条件分量场质量。新的空间估计若能控制这些量，可直接和已支付的相对误差合成；单独进一步缩小偶 ghost 的误差不会补足非高斯幅度。
