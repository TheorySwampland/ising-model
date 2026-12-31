# Ising 3.3.9 第十一批：多端口、五度背景与体积阶恢复预算交接

作者：cycle_scale。正文：[multi-port-budget.md](../work/multi-port-budget.md)，编号 MP1--MP35。本稿完成作者全文自读后冻结，等待 root 指定的 patch_response 作非作者全文审。没有自行提交或发布，没有修改旧稿、README、其他 unit 或并发分支文件。

## 1. 可采用的核心结果

本批把「少端口无法产生原尺度增量」推进成了一个真正保留全部实际源、体积阶端口和体积阶独立环的原晶格模型障碍，并给出恢复所需的源附近正密度预算。

固定 \(0\ne f\ge0\)、\(f\in C_c^\infty(\mathbb R^3)\)，所有充分大的实数 \(N\)，\(n=\lceil N\rceil\)，仍以原无限临界自由态的完整源
\[
V_N=\left\langle\left(\sum_x f(x/N)\sigma_x\right)^2\right\rangle_{\beta_c}^{\rm free}
\asymp_f N^3\chi_n
\]
归一。任意真实有限自由 nearest-neighbor 子图、任意外层深度、任意 \(J_e\in[0,\beta_c]\)、任意实际源限制 \(0\le w_N\le f(\cdot/N)\) 都在下列量词内。

1. **严格原耦合输入，MP2--MP7。** FSS 原始规范给 \(\beta_c\le\mathcal W/6\)。自含返回概率尾界加一次 exact integer/Fraction 证书给 \(\mathcal W<153/100\)，故
   \[
   \beta_c<51/200<\operatorname{arctanh}(2499/10000),\qquad
   \tanh\beta_c<2499/10000<1/4.
   \]
   未使用模拟 \(\beta_c\)、小数 Watson 表值或临界指数。
2. **真实任意场五度背景，MP8--MP13。** 对任意有限最大度 \(\le5\) 图 \(Q\)，精确删顶点 cavity 递归证明所有有限实场下
   \[
   0\le\operatorname{Cov}_{Q,\mathbf h}(\sigma_x,\sigma_y)
   \le B_Q(x,y),\qquad
   \sup_x\sum_yB_Q(x,y)\le12499/4<3125.
   \]
   晶格嵌入还给 \(B_Q(x,y)\le3125\rho^{\|x-y\|_1}\)，\(\rho=2499/2500<1\)。由此得到任意真实源、任意进一步源场的统一 subGaussian 界。没有把混合场 covariance 未经证明地换成零场 correlation。
3. **多端口条件源与局部预算，MP14--MP24。** 若 \(H\setminus S=Q\) 最大度 \(\le5\)，设真实 \(g_0=E_H(M_w\mid\sigma_S)\) 及
   \[
   a_s=w_s+\sum_{j\in Q:j\sim s}J_{sj}\sum_{x\in Q}w_xB_Q(x,j).
   \]
   条件源的单坐标振幅 \(\le2a_s\)。对实际 \(S\) 边缘律应用
   \(\operatorname{Cov}(\ell-g_0,\ell+g_0)\ge0\)，\(\ell=\sum a_s\sigma_s\)，得到
   \[
   v_H\le3125\sum_Qw^2+\sum_{s,t\in S}a_sa_tG_H(s,t),
   \quad
   \frac{v_H}{V_N}\le\frac{C_f}{\chi_n}+\frac{C_f}{N^3}\sum_{s\in S}a_s.
   \]
   新证 \(a_s\le(\kappa*w)(s)\)，其中 \(\kappa\) 是明确固定指数衰减核。远处质量有完整有限截断误差
   \[
   \sum_{s\notin K_N^{+L}}a_s\le C_fN^3\epsilon(L),\quad
   \epsilon(L)=C_\kappa\sum_{j>L}(4j^2+2)\rho^j\to0.
   \]
   因而 \(v_H\ge\eta V_N\) 强迫某固定 \(L(f,\eta)\) 内
   \(|S\cap K_N^{+L}|\ge c_{f,\eta}N^3\)。不存在用远处巨大 \(|S|\) 冒充源尺度贡献的缺口。
4. **有体积阶环的匹配背景及恢复下界，MP26--MP29。** 匹配为所有偶棋盘顶点 \(x\) 到 \(x+e_1\) 的边。删除它后每点度数五，保留全部顶点与源；每条被删边有三步 retained detour，图仍三维连通。边长 \(q=2L+1\ge3\) 的立方盒补图双连通，保留恰 \(5/6\) 原边，唯一 block 的环秩
   \[
   R=\tfrac32q^3-\tfrac52q^2+1.
   \]
   但完整实际源仍满足 \(v/V_N\le C_f/\chi_n\)、\(D/V_N^2\le C_f/\chi_n^2\to0\)。任意有限 outer graph 删相同匹配仍是五度背景。若恢复匹配边集 \(E\)，取 \(S\) 为其互不重叠的端点，得到
   \[
   v_{H_E}/V_N\le C_f(\chi_n^{-1}+|E|/N^3).
   \]
   特别是恢复 \(o(N^3)\) 条边不能保留原方差；强局部版要求源附近恢复正体积密度的边。
5. **真正集体响应与其四阶边界，MP30--MP35。** 对有 \(v_+\ge\eta V_N\) 的真实 endpoint，全部匹配恢复支付 \((v_+-v_-)/V_N\ge\eta-o(1)\)。旧 Lee--Yang/Jensen 加真实 GHS 响应给
   \[
   m_+(z)-m_-(z)\ge z\left(\frac{\eta}{1+\eta z^2/3}-r_-\right),\quad z>0,
   \]
   \[
   p_+(z)-p_-(z)\ge\tfrac32\log(1+\eta z^2/3)-r_-z^2/2.
   \]
   对 \(T_N^2=o(\chi_n)\)，五度背景的磁化和压力占 endpoint 的比例在 \(0<z\le T_N\) 一致趋零。MP34 保留该集体压力的真实非负逐边能量响应积分恒等式。它不依赖一般 EF13，也不证明原四阶正幅度。

## 2. 两个易误读处

MP17 的条件残差和压力夹逼均使用同一个真实零场边缘律以及同一个 \(g_0\)：
\[
E_H(M_w-g_0)^2\le3125\sum_Qw^2,\qquad
0\le\log E_He^{hM_w}-\log E_He^{hg_0}
\le3125h^2\sum_Qw^2/2.
\]
证明是对每个 pin 配置下的中心残差应用统一任意场 subGaussian 界，再积分；并未换成新的 pin 混合律。\(g_0\) 通常非线性，没有声称 Lee--Yang，压力夹逼不能直接微分。原场 \(h=z/\sqrt{V_N}\) 下误差是 \(C_fz^2/\chi_n\)。

MP29 的 \(N^3\) 恢复门槛不是旧 MT32 的有效平方种子计数 \(N^3/\chi_n\) 换常数。它使用混合场下五度背景的局部源传输和完整实际 covariance 来控制**全部保留方差**。但 MP35 仍只有
\[
3\sum_e(\Delta v_e/V_N)^2\le C_f\chi_n/N^3\to0.
\]
即使 \(\sum_e\Delta v_e\) 为原尺度，也没有授权把右侧改成 \(3(\sum_e\Delta v_e)^2\)，没有证明全部 \(\Delta D\) 小，更没有得到正的原非高斯幅度。MP32 的正响应也可以仅由 Gaussian 方差恢复支付。

## 3. 原始来源与精确计算

采用的新外部输入仅为原始 FSS 1976 的红外规范与相变上界。原作者 PDF：
https://math.caltech.edu/SimonPapers/65.pdf

DOI：10.1007/BF01608557。本地 acquisition 文件 /workspace/scratch/4c66b6323be0/multi-port-fss76.pdf，1,404,869 B，SHA256 108b70f69d707c77c46bb4d4870c9df43be635394d3013be043f8f1a566178e1。完整读了 printed page 81 的模型规范、全部 Section 2（Theorems 2.1--2.3 及证明）、Theorem 3.1 及其完整证明、pp.85--86 的非零场/自发磁化解释。PDF pages 3--8 即 printed pp.81--86 已本地渲染逐页读；不把 web screenshot 占位输出算作已读图片。

规范核对的实质是：每个最近邻无序对计一次、\(J=\beta\)，离散 Laplacian 的 Fourier 符号有因子 \(2\)；Theorem 3.1 的 \(I(3)=\mathcal W/3\)，单分量 Ising 给 \(\beta_c\le I(3)/2\)。只在严格超过阈值时使用正磁化，然后取临界下确界。原文的小数值及非严格阈值句子都未被当成额外证明。也没有对非 reflection-positive 的匹配删边图强用原始 IR。

本批唯一新的数学计算是 root 已同意的固定 Watson 证书，标准库整数与 Fraction 实现，通过 uv run python 执行一次。其具体风险是粗解析尾界余量是否足以把临界传输严格放在 \(1/4\) 下。正文 MP3--MP6 给解析尾和确切有限头，输出给全部 101 项 closed-walk count、分母、正有理余量，所有判定使用整数。没有图搜索、浮点判号、数值积分或旧 checker 重跑。随后的读取、哈希和控制字节检查不是重新执行该数学计算。

代码 [multi-port-watson.py](../tools/multi-port-watson.py)：4,335 B / 114 LF，SHA256 090e1385971942ab2bfe35c4dba96911e1463a866b3ec0a8b1fae7b80f04f90f，Git blob b3e16c289d4ad3098c0505d8044be865d0fe3449。

结果 [multi-port-watson.json](../output/multi-port-watson.json)：53,312 B / 988 LF，SHA256 0cee51b730865a28ab08ed6e46b8f7bdd2e00a69b4c128efc959248854d0dc99，Git blob 4396eebe34e0c2266e47a8758f6c8b05fe93b7e1。记录结论为 PASS；脚本运行报告的输出路径只是本次本地位置，不是数学前提。

## 4. 旧接口及他 unit 阅读边界

采用的旧 own 接口：MP1 的原临界 \(V_N\asymp N^3\chi_n\)、\(\chi_n\to\infty\)、\(\chi_n\lesssim n^2\)，MT30 的全空间实际源势，正源 GHS/Lebowitz，旧 real-response / MS10.12 的 Lee--Yang Jensen 下界，MT8 和 MT32 的实际逐边第四种子与累计预算。MT30 的新全空间构造继续明确归属 multi_terminal；CS13 的真实 FKG 条件压缩机制也明确作为已有方法保留。新贡献是它对 unrestricted-cycle 的五度 remainder 的合法 extension 与 dense matching 原尺度后果。

本批完整读了 root 定向建议的 3.3.6 文件：
https://github.com/TheorySwampland/ising-model/blob/3f4424e14234e47fa5fc8c49252d5959a7e515cd/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/batch16-cycle-retained-margin-counterexample.md

实际取得全文并按字节核得 23,164 B，SHA256 98111d27e882778e97aaf72c5a9929b7f36f3e2c89e658ec6f803130f5efb337，Git blob 477564ffdcf2c7bec3574ac93a51dd503ac5ac8f，与 root 提供身份一致。独立重构其 §§2--5 的 finite-cycle 二点/transfer-matrix 公式与 rational remainder 符号；其 256-cycle、\(\tanh J=31/32\)、全源证明的是 strengthened \(E+D_0\le2K\) 失败，不是 bare \(E<2K\) 或本原临界三维反例。后段 ancestry/gluing 的旧来源未继续展开，因此不采用。该文件只是本批失败边界的对照，没有成为 MP 定理前提。

一次 GitHub contents URL 的返回仍被 plugin 规范化为 Markdown；最初当 JSON 解析的尝试失败，随后直接核原始 Markdown 字节并成功匹配 blob。它不是连接错误、权限拒绝或数学验证失败。建议的 3.3.3 与 3.3.5 其余文件本支未读、未采用；不存在仅由标题引入结论。

## 5. 冻结与建议审查重点

正文 [multi-port-budget.md](../work/multi-port-budget.md) 身份：33,114 B / 513 LF，SHA256 a1e51ad40c4f5eb395ae550f9336ddf2685a62d9194877bca6431d6835461779，Git blob c61f2228aa7f1c81ebc3e0d18a8ad682bc50abd7。作者完整自读后仅在冻结前明确了 Fourier 两积分平均、固定正源端口下计数和负场响应的符号表述；没有改动其数学依赖。

请指定非作者重点核：

1. MP2 原始 IR 因子 \(1/6\) 与 MP4 的两块积分尾；有限头只需独立付该一个确切风险，不需再扫有限 Ising 图。
2. MP9 cavity telescoping 的 earlier-neighbor 正移、later-neighbor 负移，删顶点递归中的每个 source 标签只能沿 simple path 出现，以及 \(\phi'_J\le\tanh J\) 在任意混合场下的合法性。
3. MP15 pin 翻转的因子 \(2J\)、MP16 的真实边缘 FKG、MP17 同一 \(g_0\) 同一 law 的 uniform mgf 积分。
4. MP20 全空间卷积次序、任意 outer depth、MP22--MP24 的先固定 \(L\) 再取所有实 \(N\) 的局部密度量词。
5. 棋盘 staggered matching、三步 detour、奇边长立方盒的恰 \(5/6\) 边计数及双连通证明；不要误读成平行 slab 模型。
6. MP31--MP35 为已保留方差 endpoint 的实际 field comparison 和 collective integral；没有推导非高斯幅度或一般 EF13。

root 已指定后续由我全文独立审 patch_response 的已冻结 magnetic-window；会在本四件冻结交接后开始，另写 review-magnetic-window.md，不修改被审稿。完整原题所要求的纯幂归一化、所有实网格尺度唯一极限、非高斯、OS/clustering、光滑分离核及全部 Möbius covariance 仍未完成。本批给出可继续的体积阶结构预算和真实场集体响应入口。
