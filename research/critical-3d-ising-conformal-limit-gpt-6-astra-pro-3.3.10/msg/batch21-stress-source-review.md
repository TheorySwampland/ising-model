# Batch 21 SSH：完整非贡献者独立数学审查

日期：2026-10-12 UTC。审查者：/root/native_review。作者：/root/stress_route。

**最终 verdict：PASS，绑定下列 30,890 bytes / 725 LF 修订冻结稿。**
此 PASS 采用 SSH1–28 的有限恒等式、界及其指定自由态解释，并采用
SSH29 作为明确未证前提时的 SSH30 单帽、单个实际剪切分量推论。
**SSH29 本身、实际临界应力的半阶收益、完整 SF16/CS33 和原题均未获证明。**
初读发现的一处有限外盒几何缺口已经由作者按审查要求修正；
修订范围、反例、逐字节回验及完整复读记录见第 2 节。
没有其他待修数学项。

## 1. 独立角色、权限及审查对象

我未参与 SSH 证明的形成、路线选择或正文撰写。本轮先从冻结正文
独立阅读全文，再读取实际 operative 原源，重建每条新推导；
没有把作者自查、父智能体检查、旧稿审票或来源报告中的 PASS
当作本次独立审查。提出冻结后的有限几何修订属于审查行为。
此前本人对 NSR 的审查不作为 SSH 的证明或审票。

已遵守根 AGENTS.md、既有本 unit ENTRY 的任务、资源和独立复核约束，
本轮复核了根规则、ENTRY 的相关任务/权限/接续范围以及完整
input/problem.md。未读取 AGENTS2.md。这里只写本文件；
正文、根文件、导航、其他 unit 均由我保持只读。没有远端或论坛写入。

对象始终是原题指定的三维临界、零场、单位最近邻耦合自由态。
SSH 的 \(S\) 是固定的源顶点集，不是前批 NSR 的随机原生奇边分量。
本审查不把单个 HT vacuum 的边界奇偶律、source-plus-vacuum
双 current 的分量律和原自旋 OS Gram 混为同一对象。

## 2. 冻结身份、发现的修订及最终绑定

主稿路径：
[stress-source-halforder.md](../work/stress-source-halforder.md)。

| 身份 | 初始完整审读稿 | 最终完整复读稿 |
|---|---|---|
| 字节 / LF | 30,754 / 723 | 30,890 / 725 |
| Git blob | 974cffb528b1946b7266f68485ef09deb30af418 | b6bc6d59699948955495d37cb3f65471fe985289 |
| SHA256 | beb3f4ff3b9dfda2d05ff1c33531c0a0c467532fe484900603643d3ea58c387e | efbb8c450a73feef3b1780c55fa5f2603d9b5e8f830ce67d2a8e5ea5d92b0568 |
| 阅读覆盖 | 全部 LF1–723，包括无编号段落、ledger、未解范围 | 全部 LF1–725，完整再次读取，不仅查看 diff |
| 方程标签 | SSH1–30 | SSH1–30，各出现一次，数值公式未改 |

这些身份由我对实际文件读取、wc、SHA256 和 git hash-object 核对。
初始正文另保留为本轮内存中的完整字符串；新稿删除下面唯一新增
字符串后，与旧正文严格逐字节相同。新增字符串恰出现一次，
文件增长 136 bytes / 2 LF；没有采用只看作者描述的 diff 认证。

### R1：单盒也必须有完整 exterior collar——已关闭

初稿在 §2 只对出现的嵌套 \(L<L'\) 明说较大盒严格位于
\(\Lambda\) 内，但单盒 SSH4–19 随后直接使用
\(E_L^{\rm out}\) active graph 连通和所有偶边界分母为正。
仅有 \(D_L\subset\Lambda\) 不足以推出这两件事。

具体取 \(L=1\)、\(c_x=(1/2,1/2,3)\)，
\[
 D_1=\{0,1\}^2\times\{2,3,4\},\qquad
 \Lambda=\{0,1\}^2\times\{-5,\ldots,5\},\qquad
 \theta(z_1,z_2,z_3)=(z_1,z_2,-z_3).
\]
源可取在负侧的 \((0,0,-1),(1,0,-1)\)。
外盒具有所需切向方形对称和法向反射对称，\(D_1\) 也严格在正侧，
但移去其内边后，外图上下两块断开。
\(A=\{(0,0,2),(0,0,4)\}\) 是偶边界集，内配分为正，
外配分却为零，因为两个外部连通块各有一个奇源。
这说明单盒正分母的几何条件需要明写；不是临界模型或尺度结论的反例。

我在最终审票前将该问题及最小修正发给作者和 parent。
作者接受反例并仅在现稿 LF112–113 增加：

> For every radius \(L\) used below, require \(D_{L+1}\subset\Lambda\);
> thus \(D_L\) has one complete exterior collar inside \(\Lambda\).

这给每个所用内盒完整的一层外部连接，并保留原有 source-side
与嵌套源外置条件。所有实际帽应用和先取外体积极限的构造都能选择
这样的自由外盒；没有增加未证临界估计。修正后我完整重读 725 LF，
并重新核验外层连通、所有分母、有限能量及外体积论证，R1 已关闭。
初始 723 LF 版本没有获得无修订 PASS；本票仅绑定表中的新版本。

## 3. 来源固定版与实际阅读深度

本轮所有下列 GitHub 原源均通过只读 fetch_file 获取，固定 commit 为
**d3ed66b5ab9f5fe5c5f0a5b5e4f31d2943701db2**；
工具返回的 blob 均与列明身份一致。正文已有的作者阅读声明
与下表本人的实际阅读范围分开，不代为认证作者未展示的阅读历史。
跨文件输出中两个被截断片段已随后定点补读，
分别为 batch-48 的中段及 SK 的 M0 段；没有把截断当完整阅读。

| 原源 | Git blob | 本次实际阅读全文/范围及使用深度 |
|---|---|---|
| [CF：current-fusion-response.md](https://github.com/TheorySwampland/ising-model/blob/d3ed66b5ab9f5fe5c5f0a5b5e4f31d2943701db2/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/current-fusion-response.md) | bd902462ce68d91e63f4829f3084a753d159d99c | LF1–555，含完整 CF1–27 及 CF15–18 的全部实际插入推导。采用 CF15–18，核对 CF12 两项及 CF16 的外部奇偶说明。未采用未读后段的 current 事件极限来代替 SSH28。 |
| [SF：source-frequency-response.md](https://github.com/TheorySwampland/ising-model/blob/d3ed66b5ab9f5fe5c5f0a5b5e4f31d2943701db2/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/source-frequency-response.md) | 2fd40c7707b8a1ccbc154c54df3d5022e3136a19 | 全部 577 LF。实际帽及原源、SF7–12 的 Gevrey amplitude/tail 推导、SF14–16 的真实 projection 和额外条件逐项重建。 |
| [CS：cubic-stress-response.md](https://github.com/TheorySwampland/ising-model/blob/d3ed66b5ab9f5fe5c5f0a5b5e4f31d2943701db2/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/cubic-stress-response.md) | ec795479574c975df5d4bf39faf27baa7f34d07a | LF1–210、369–800。实际 tensor/source frame、CS17–33 的 mask、谱阈值、源范数和全四导数目标均覆盖；未把未读 scalar-classification 中段称为本次全审。 |
| [GT：gram-stress-response.md](https://github.com/TheorySwampland/ising-model/blob/d3ed66b5ab9f5fe5c5f0a5b5e4f31d2943701db2/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/gram-stress-response.md) | 83a6ad842895e50aa3177008988a791f42a38f09 | 全部 737 LF。实际复 Gram、原 unordered-pair 系数、range/伪逆、GT27–29 范围完整对照。SSH2 另以有限 Hilbert 线性代数独立重证。 |
| [ST：shear-transverse-response.md](https://github.com/TheorySwampland/ising-model/blob/d3ed66b5ab9f5fe5c5f0a5b5e4f31d2943701db2/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/shear-transverse-response.md) | 12893bf6d604f50a27b4e1c8ba760129756e5738 | LF1–185，ST1–19 及下节开头。核对实际 Q12 符号、五次 joint mass、已有 body 预算和未证边界；不宣称重新完成 ST1–45 全部证明。 |
| [WM：ward-matching-response.md](https://github.com/TheorySwampland/ising-model/blob/d3ed66b5ab9f5fe5c5f0a5b5e4f31d2943701db2/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/ward-matching-response.md) | e1ae97ef5265ca174a2da040232b3f767c233050 | LF1–370。WM9–17 的实际中心、factor two、full/connected/Wick 分解及 WM1–20 所需证明读完；后段 Ward 条件不作为 SSH 的已证结论。 |
| [MCC：marked-current-coordinate-concavity.md](https://github.com/TheorySwampland/ising-model/blob/d3ed66b5ab9f5fe5c5f0a5b5e4f31d2943701db2/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/marked-current-coordinate-concavity.md) | 86d0f16336222865464e8bca02c16ef1ad3c6186 | 全部 629 LF，MCC1–47 及无编号正文。用于 SSH §9 的精确进展/范围核对；特别核对原 pair normalizer、marked curvature、12 和 3t 常数及 moving-matrix 未解范围。没有把它用作 SSH29 前提。 |
| [MCC 报告：output/batch-48.md](https://github.com/TheorySwampland/ising-model/blob/d3ed66b5ab9f5fe5c5f0a5b5e4f31d2943701db2/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/output/batch-48.md) | 1103e2b03fe6516754f1eaa889c2c03639a0e637 | 全部 245 LF。仅定位其采用主稿及边/三角单割点范围；报告的审票叙述不是本票的证明。 |
| [AN：sct-annulus-response.md](https://github.com/TheorySwampland/ising-model/blob/d3ed66b5ab9f5fe5c5f0a5b5e4f31d2943701db2/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/sct-annulus-response.md) | ae92dbb0c8db014ba6f5d4a268658d9a80ed0b7a | LF1–335。额外追读 AN1–13：原复 OS 约定、中心化二源范数、真实跨面距离、AN10 的固定纯幂/点态上界前提与 AN11 的 R 幂次。 |
| [DO：diagonal-os-response.md](https://github.com/TheorySwampland/ising-model/blob/d3ed66b5ab9f5fe5c5f0a5b5e4f31d2943701db2/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/diagonal-os-response.md) | fc15d04a61a85a048f4346d6f7bac748339fa43f | 全部 316 LF。核对 DO24 的原 tensor、完整端点、复系数、pointwise tracefree 和坐标面范围；主稿引用的 raw body 幂次正确。DO 的早期 D/SB/SC 祖先没有被称为本次全部重审。 |
| [SK：sct-kernel-response.md](https://github.com/TheorySwampland/ising-model/blob/d3ed66b5ab9f5fe5c5f0a5b5e4f31d2943701db2/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/sct-kernel-response.md) | ab6a66483a2f77c5729476148818ce14c04bb6f7 | LF1–380、454–715。额外追读原 grids/源系数、完整帽几何、Fourier 接口、SK22–30 的 recentering 与全部保留项；未读段不作为新审证书。 |

本票不是这些既有来源的第二张独立审票。MCC 的 RP/TG/DC
祖先、ST 的早期谱祖先、DO 的 D/SB/SC 祖先，以及 SK/SF 的更早
完整 Möbius/Ward 稿都没有被本票宣称“全链重新证明”。
SSH 的新有限公式所需代数在下文重建；原有解析输入只按上表的
实际对象、声明前提及使用范围采用。没有新外部定理、数值试验、
参数扫描或旧 checker 被用来支付任何未证条件。

## 4. 有限原态、实际 Q12 与边界奇偶分解

### 4.1 原自旋源和复 Gram

源乘积的有序双和先合并为不同顶点的 unordered pairs。
\(\sigma_u^2=1\) 使同点项在中心化中严格消失，故 SSH1 的系数
\(b_a^2[f(au)g(av)+f(av)g(au)]\) 正确，没有额外二倍或
\(a^3\)。CS 的固定 pair mask 与固定有限谱投影只是这些系数的
有限线性变换，仍在同一自旋代数内。

采用 \((A,B)_\theta=\mu_\Lambda[(\theta\overline A)B]\)，
第二槽线性。反射不变性给
\((A_j,\theta Q_x)_\theta=\mu_\Lambda[\overline{A_j}Q_x]\)。
有限 NN ferromagnet 的 site/bond RP 用在原完整端点的严格半空间：
bond 面可展开跨面正系数乘积，site 面可条件于面自旋得到平方和。
因此原 Gram 为 Hermitian PSD，OS Cauchy–Schwarz 合法。

若 \(\alpha\in\ker M\)，原源 \(A_\alpha\) 是 OS null，
所以 \(\alpha^*r=0\)；有限维中 \(r\in\operatorname{ran}M\)。
取 \(\zeta=M^+r\)，\(\sum_j\zeta_j[A_j]\) 与
\([\theta Q_x]\) 在每个原生成向量上有同一内积，故正是其正交投影，
平方范数为 \(r^*M^+r\)。这独立证明 SSH2，含冗余生成族和 \(M=0\)。

### 4.2 完整 edge partition 和零 sector

边划分为不交的 \(E_L\) 与 \(E_L^{\rm out}\)，而不是把边界顶点
拆成两个自旋。总 parity 为 \(B\)、物理源在盒外时，
内边 parity 恰为偶集合 \(A\subset\Sigma_L\)，外边 parity 为
\(A\triangle B\)。配置的限制/拼合互为逆，权重相乘，直接给 SSH4。
\(B=\varnothing\) 给 SSH5 的真实 vacuum 边界概率。

修订后的完整 exterior collar 使外层 NN 连通；每个内边界点
向该层有外向边，外盒其余顶点也可在内盒外走到该层。
内图是连通长方盒。有限连通图中任意偶 parity 可用配对路径的
对称差实现，且 \(\tau>0\)；所以所有实际分母和允许的
charged 分子为正。奇 parity、源落在不活跃顶点等不允许 sector
仍是零，没有用 \(0/0=0\) 扩大定理。
空边集的空 parity 权为 1；这些约定与分解相容。

嵌套 \(L<L'\) 时，\(D_{L'}\setminus D_L\) 的整层连通，
且每个 \(\Sigma_L\) 顶点以外向边附着。因而
\(F_{L,L'}=E_{L'}\setminus E_L\) 的 active graph 连通，
\(A\triangle B'\) 对每对允许偶 \(A,B'\) 都可实现；
SSH20 不是仅在某个未说明子 sector 上的 Markov 核。

### 4.3 实际物理插入的系数与符号

对长度二路径 \(\gamma=\{e,f\}\)，直接切换两个 HT edge bits：
\[
 \tau^{|\eta|}t_{\eta_e}t_{\eta_f}
   =\tau^{|\eta\triangle\gamma|},\qquad
 \partial(\eta\triangle\gamma)=B\triangle\{u,v\}.
\]
故加权求和后得到 CF15/SSH7 的两自旋插入恒等式；
也与 CF 中先 factorial current insertion、再条件于 parity 的证明一致。
对每个 plaquette diagonal 平均两条路径，四项是
\(t_at_b+t_ct_d-t_at_c-t_bt_d\)，即 SSH6 的乘积。

当两组相对边 parity 都不同，正号恰对应局部奇点 \(\{1,2\}\)，
负号恰对应 \(\{0,3\}\)；其余 pattern 为零。
因此 \(\kappa_\beta=\beta(\tau^{-1}-\tau)^2/4\) 和
\(|P_x|\le\kappa_\beta\) 都正确。实际 observable 是
\(\beta(\sigma_1\sigma_2-\sigma_0\sigma_3)/2\)，与 CF、WM、CS、
GT 的符号和中心一致。这是 full insertion，没有以只含 joint cut
的 connected formula 代换；CF12 的 occupation 项未被遗漏。

将 HT 权按内外边分解，得到
\[
 E_{\pi_L}J_{B,L}=G_\Lambda(B),\qquad
 E_{\pi_L}[u_LJ_{B,L}]=\mu_\Lambda(Q_x\sigma_B).
\]
所以 \(J_{B,L}\) 的质量是 \(G_\Lambda(B)\)，归一化 sourced
边界概率的密度才是 \(J_{B,L}/G_\Lambda(B)\)。
SSH9 没丢掉源相关因子；线性中心化后有符号或复的 \(J_{j,L}\)
也没有被重新解释成概率。\(B=\varnothing\) 时 \(J=1\)。

## 5. 剪切字符、局部代表和原 OS quotient

### 5.1 切向字符与复数约定

两个切向半整数反射分别交换两条 diagonal，给 \(Q_x,P_x\)
负号；交换两条切向坐标保留它们，给正号。
这确定八元方形群的真实一维字符
\(\chi(\rho_1)=\chi(\rho_2)=-1,\ \chi(s)=1\)。
法向反射只移动物理 plaquette，不在 Q12 上添加切向负号。

内盒、外盒和 vacuum 权的群不变性使
\(u_L(gA)=\chi(g)u_L(A)\)；非平凡字符正交于常数，所以
\(E_{\pi_L}u_L=0\)。群平均是 \(L^2(\pi_L)\) 中自伴正交投影，
因此只投影 \(J\) 的边界参数就给 SSH12。原源和原 Gram 没有改动，
固定任意源也不必在该字符下对称。

全程保留
\[
 r_j=\langle J_{j,L}^{\chi},u_L\rangle,\qquad
 \alpha^*r=\langle J_{\alpha,L}^{\chi},u_L\rangle
           =\overline{\mu_\Lambda(Q_xA_\alpha)}.
\]
这核对了 SSH12、SSH17、SSH23 中的共轭位置。

### 5.2 代表函数确实属于原局部自旋代数

SSH13 的分母逐点至少 \((1-\tau)^{m_L}>0\)；
分子绝对值至多 \((1+\tau)^{m_L}\|h\|_\infty\)。
因此代表函数是 \(D_L\) 自旋的有界函数，也有有限 Walsh 展开，
且 SSH15 的 \(e^{2\beta m_L}\) 正确。

原自旋密度写成相同的 normalized uniform spin sum 乘
\(\prod_{e\in E_\Lambda}(1+\tau\sigma_e)/Z_0\)。
乘 SSH13 后恰消去内边因子；余下均匀自旋求和提取
\(Z_L^{\rm out}(A\triangle B)\)，直接得到 SSH14。
所有边界顶点只计一次，分子和分母使用相同的 \(2^{-|\Lambda|}\)，
没有隐藏的二次幂因子或改变自旋边缘律。

对复 \(h\)，SSH14 给
\(E_{\pi_L}[\overline h J_{\alpha,L}]
 =\mu_\Lambda[\overline{\mathcal R_{L,h}}A_\alpha]\)。
它等于原 OS pairing
\((\theta\mathcal R_{L,h},A_\alpha)_\theta\)。
严格侧分离、OS Cauchy–Schwarz、反射不变性以及
\(\|h\|_\infty\le\pi_{L,\min}^{-1/2}\|h\|_2\)
依次给 SSH16 第一行；有限 \(L^2\) 对偶上确界给第二行。
这不是普通自旋方差代换。

### 5.3 null descent、range 和真实投影代价

SSH16 证明更强的
\(\alpha\in\ker M\Rightarrow J_{\alpha,L}=0\)：
不仅字符投影为零，而且每个允许 boundary parity 上都为零，
因为 \(\pi_L(A)>0\)。故 \(C_L^\chi\) 在 \(\ker M\) 上为零，
其 range 也在 \(\operatorname{ran}M\) 内，定义在原 quotient 上。

特别有
\[
 \mathfrak c_L
 =\sup_{\alpha^*M\alpha>0}
       \frac{\alpha^*C_L^\chi\alpha}{\alpha^*M\alpha}
 =\|\mathcal J_L:V\longrightarrow L^2_\chi(\pi_L)\|^2 .
\]
在 \(\operatorname{ran}M\) 用 \(M^{1/2}\) 改变量即得到 SSH17 的
\(M^{+/2}C_L^\chi M^{+/2}\)；没有给小特征值假设下界。
上式也证明该数与冗余生成族无关。零/空源空间约定代价为零。

对每个生成源，\((A_j,\mathcal J_L^*u_L)_\theta=r_j\)，所以
\(\mathcal J_L^*u_L=P_V[\theta Q_x]\)。取范数证明 SSH18。
分子 \(\widehat Z^\chi\) 的字符投影允许把群不变的
\(Z_L^{\rm out}(A)\) 提出；将 \(J^\chi\) 的两个分母与
\(\pi_L\) 的一个外配分相约，只剩
\(Z_L^{\rm in}(A)/(Z_0Z_L^{\rm out}(A))\)，正是 SSH19。
该矩阵的 PSD 性来自同一个 boundary Gram；
它不是原 spin covariance，也不是可按场单调性比较的正 field tilt。

## 6. 嵌套 transfer、一次收缩与有限能量

### 6.1 两个方向必须使用 K 和 K*

固定较大内边 parity \(B'\)，小内边的条件分布是 SSH20。
其行和为 1 来自
\[
 Z_{L'}^{\rm in}(B')
  =\sum_A Z_L^{\rm in}(A)
              \mathcal Z_{F_{L,L'}}(A\triangle B').
\]
vacuum 联合权是
\(Z_L^{\rm in}(A)\mathcal Z_F(A\triangle B')
 Z_{L'}^{\rm out}(B')/Z_0\)。
对任一变量求和得到相应边界边缘，故 SSH21 的第一边缘确是
\(\pi_L\)，并使 \(K:L^2(\pi_L)\to L^2(\pi_{L'})\) 成为 contraction。
从这个同一联合概率计算的 adjoint 正是正文显示的 Bayes 核。

条件化局部 P 给 \(u_{L'}=Ku_L\)。
对物理源在 \(D_{L'}\) 外的 \(J\)，插入 adjoint 权并消去
\(Z_{L'}^{\rm in}\)、\(Z_{L'}^{\rm out}(B')\)，剩下
\[
 (K^*J_{B,L'})(A)
 =\frac{\sum_{B'}\mathcal Z_F(A\triangle B')
                  Z_{L'}^{\rm out}(B'\triangle B)}
        {Z_L^{\rm out}(A)}
 =J_{B,L}(A).
\]
这里必须保留带源分子和原分母；没有把源 kernel 错写成前向 K，
也没有把其 total mass 设成 1。源进入所用 annulus 时不能使用此式，
主稿在应用时保留了所需的源外置。

K 对群等变，K* 同样等变，故它们分别与两端字符投影交织。
由 adjoint 恒等式得到 SSH23，复物理源 pairing 的方向如第 5 节所列。
这证明实际响应不随 cut 改变。

### 6.2 一次 annulus 因子，含 η=0

在字符子空间上 \(K\) 与 \(K^*\) 的范数相同。
对 u 应用 K，对每个实际源线性组合应用 K*，分别给
\[
 \|u_{L'}\|^2\le\eta^2\|u_L\|^2,\qquad
 C_L^\chi\preceq\eta^2 C_{L'}^\chi.
\]
同一个原 M 的 quotient supremum 给 SSH24 的第三式。
迭代前向 u，再用最后一层的 SSH18 和
\(\|u_{L_0}\|\le\kappa_\beta\)，即得到 SSH25。
从 source 端向内估计或从中间 cut 分开，得到同一个乘积，
不能把同一 annulus 的两次估计再相乘。

若某个字符空间为零或某个 \(\eta=0\)，该 annulus 的
内侧 source image 与外侧 u image 都为零，物理 pairing 因此为零。
没有除以 \(\eta\)。只有 \(\eta>0\) 时才使用
\(\mathfrak c_{L'}\ge\mathfrak c_L/\eta^2\)。
\(m=0\) 的空乘积取 1，SSH25 回到单层界。

补偿约束 \(\mathfrak c_{L_0}\le\mathfrak X_m\) 真实成立。
因此 \(\eta\) 的好收缩不能单独支付 source fee；
\(\mathfrak X_m\) 仅是足够的上界预算，既不等于投影范数，
也没有被主稿说成 SF16 的必要条件或应力正下界。

### 6.3 finite-energy minorization 的常数和力度

允许 parity 在 F 上有一个权至少 \(\tau^{|F|}\) 的实现，
而配分至多 \((1+\tau)^{|F|}\)。
小内盒与 annulus 边数之和恰为 \(m_{2L}\)，所以 SSH26 的
\(\varepsilon_L=(\tau/(1+\tau))^{m_{2L}}\) 是每一个 K 元素的
统一正下界，包含两个空 parity。对较大边界概率平均给
\(\pi_L(A)\ge\varepsilon_L\)，并有 \(K(B',A)\ge\varepsilon_L\pi_L(A)\)。

令 \(\Pi h=E_{\pi_L}h\)，则
\(\widetilde K=(K-\varepsilon_L\Pi)/(1-\varepsilon_L)\)
仍是行随机核，在 \(\pi_{2L}\) 下仍给边缘 \(\pi_L\)。
Jensen 给其 \(L^2\) 范数至多 1；字符函数均值零，
故 \(Kh=(1-\varepsilon_L)\widetilde Kh\)。
这核验了 SSH27 中是 \(1-\varepsilon_L\)，而不是把
TV 收缩无根据地当作同样的 \(L^2\) 结论。
再结合 SSH16 即给 source cost 的显示上界。

对于当前半整数 plaquette 中心及整数 \(L\ge1\)，内盒尺寸为
\(2L\times2L\times(2L+1)\)，实际内边数甚至可直接数得
\(m_L=24L^3-4L\)。所以主稿使用的 \(m_L\asymp L^3\)、
\(e^{C_\beta L^3}\) fee、\(\sum_j\varepsilon_{2^jL_0}<\infty\)
和数值包络乘积 \(\prod_j(1-\varepsilon_{2^jL_0})>0\) 均正确。
这只描述有限能量保证的弱力度，不限制实际 \(\eta\) 可能的更快下降。
该数值包络的讨论也没有把固定有限源非法放在无限增长盒的外部。

## 7. 原自由无限态、固定有限源及不交换伪逆极限

先固定 \(x,L,L'\)、物理源列表及所有原系数。可沿同时具有所需
法向/切向对称和完整 collar 的自由外盒耗尽；这是原 free-box
state 的 cofinal 外体积过程，不是另选半空间态。
任意固定有限 spin polynomial 的期望都取原题规定的局部极限。
具体地，有限偶单项式的域单调性可由原自旋的非负 covariance
（AN5 的有限 allocation）逐条恢复新增 ferromagnetic 边得到；
其有界递增极限在每个 cofinal 自由盒序列相同，奇单项式恒为零。
有限 Walsh 展开于是给这里所用任意局部函数同一个自由态极限，
不要求另加临界 Gibbs 态唯一性。

SSH13 的代表函数在此过程中固定、有界、局域；
将 \(h=\mathbf1_A\) 代入 SSH14，正是 SSH28 的两式。
因此每个 \(\pi_L^\Lambda(A)\) 和每个
\(\pi_L^\Lambda(A)J_{B,L}^\Lambda(A)\) 都收敛。
取一个更大的固定局部盒作纯 vacuum K 的 minorization，
给极限 \(\pi_L(A)\ge\varepsilon_L>0\)，所以 ratio 的极限合法。
这里为 \(\pi_L\) 使用的 auxiliary vacuum 盒不需要对物理源应用
SSH22；只有实际 transfer 源恒等式才要求源在较大盒外。
没有借辅助 vacuum 论证放松源 transfer 的几何。

边界状态空间有限；所以这些收敛足以定义同一个极限
\(\pi_L,J_{B,L}\) 和它们的二阶矩。
K、u 与有限内边权不依赖外盒；联合概率、adjoint 权和字符投影
据此保留。SSH28 没有定义一个未经证明的“无限配分函数”，
也没有用 HT tail-state 唯一性或无限半空间条件独立。

固定系数时中心化常数 \(G_\Lambda(e)\) 也收敛，原 \(A_j\)、M、r
都通过有限局部矩获得指定极限。但这不意味着 \(M_\Lambda^+\)
在 rank 变化时连续。本稿正确的路线是：在无限 spin state
重新使用原 RP 与 SSH14–16，证明新的 null descent/range；
然后对得到的有限 M 取 quotient 和伪逆。
SSH24 的标量 cost 不通过不可靠的伪逆逐项极限来认证，
而由已通过极限的源二次型和相同 quotient supremum 重得。

SF/CS 的选定有限源族可以在每个固定 \(a,R\) 的无限态 Gram
形成之后选择。选择后，它仍是有限确定系数的 spin polynomial
族，上述已对任意此类族成立的恒等式适用。没有把一个随外盒
变化的谱投影传过体积极限。

最后才允许 \(a\downarrow0\)，源维数与 \(L(a,R)\) 随之变化；
之后保留 \(\lim_{R\to\infty}\limsup_{a\to0}\)。
本文没有声称 mesh 与自由外盒可同步，也不涉及完整 current
或完整 observation record 的 TV 极限交换。

## 8. SSH29 的条件、正确格距幂与全 mode 求和

### 8.1 实际单帽几何与 L 的选择

SF LF212–227 / SK LF302–334 的第三法向帽有完整 spin endpoints
到其合法平面的正物理间隙；以格点单位为 \(cR/a\)。
每个充分小的原实 mesh 都可取一个 dyadic 整数
\(L_m\asymp R/a\)，比较常数固定且足够小，使
\(D_{2L_m}\) 仍严格在 stress 一侧。
最近的 dyadic 整数只损失固定倍数，未抽取特殊 mesh 子序列。
固定 \(a,R,x\) 后再选更大的外盒，修订后的 collar 一并满足。

V 必须就是该 cap、该 \(a,R\)、该保留 \(K(a)\) 的实际 SF 源 span；
使用 CS 时要保留其原 pair mask、所选有限谱投影和 bounded-frame
前提。它不能换成同维数的任意空间。SSH29 的 C 必须对所声称的
全部大固定 R、小原 mesh、保留频率数以及共同紧源族统一。
原态 Gram 小特征值与源维数都保留在 \(\mathfrak c_L\) 内。

### 8.2 平方预算为什么需要 L^{-6}

SSH29 与 SSH25 条件地给
\[
 \|P_V\theta Q_x\|_\theta\le C L_m^{-3}.
\]
此 cap 的 plaquette centers 个数至多 \(C(R/a)^3\)，
raw stress 没有 \(a^3\)，所以对支撑于该 cap 的 H，
\[
 2\sum_x |H_{12}(ac_x)|\,\|P_V\theta Q_x\|_\theta
 \le C\|H_{12}\|_\infty(R/a)^3 L_m^{-3}
 \le C\|H_{12}\|_\infty .
\]
这就是 SSH30，factor two、平方/范数及三维格距幂全部一致。
若只给 \(L^{-5}\) 的平方预算，这个 triangle 推导仍会有
\(L^{1/2}\) 损失；不能把旧 body bound 改写成新 pointwise
\(L^{-5/2}\) 插入定理，更不能从旧 DO24 推出 SSH29。

### 8.3 Gevrey amplitudes、复模式与额外物理条件

SF10 在取空间差分之前已经给
\(\partial_s^\alpha(\kappa B_{\rm rec})\) 的
\(C|p|A^{|\alpha|}(|\alpha|!)^2\) 统一 amplitude 界。
在最大 Fourier 坐标分部积分 m 次，无边界项；
取 \(m=\lfloor c\sqrt{\|n\|_\infty}\rfloor\)，\(n=0\) 直接用
amplitude 界，即得到现稿的
\(\|K_{n,12}^{\gamma,\epsilon}\|_\infty
\le C|p|e^{-c'\sqrt{\|n\|_\infty}}\)。
模式层数为 \(O((1+j)^2)\)，故该序列绝对可和。
这证明条件性 component norm 总和对保留 \(K(a)\) 一致有界，
不会重新产生 rank 或 mode-count 因子。

SF15 的实际复 stress vector 是
\(\theta\overline{T_a^0(K_n)}\)。应用 SSH30 时取
\(H=\overline{K_{n,12}}\) 即可，sup norm 和支撑不变；
不必假设某个 source-specific 复空间 V 对共轭封闭。
SSH 中的复 Gram、adjoint 和 norm 约定因此与 SF 相容。

仍须区分三个范围：

1. 上述证明只针对第三法向正帽的实际 Q12 分量。其他分量、
   其他帽没有自动得到 SSH29；主稿没有宣称完成全 tensor。
2. SF16 的整个 retained-mode 总和与 CS33 的完整 retained
   space/四个 source derivatives 是不同强度的目标；
   单 component 结果不是它们的无条件证明。
3. 要从足够的 projected norms 推出实际 SCT shell 消失，
   还须原源范数、SF tails 和 CS preprocessing 的原条件。
   AN10 另假设 \(b_a=c_\Phi a^{3-\Delta}\) 及
   \(G(x,y)\lesssim(1+\|x-y\|_\infty)^{-2\Delta}\)；
   它与真实跨面距离才给
   \(b_a^2a^{-6}(a/R)^{2\Delta}=c_\Phi^2R^{-2\Delta}\)。
   只有 M0 的稀疏 mesh 版本不自动给这个全 R 幂次。
   紧源族必须把 \(\sup_{\mathcal K}\) 放在 mesh limsup 内，
   并使用同一相应 envelope/space 量词。

所以半阶实际收益没有被有限能量估计或 \(\mathfrak c_L<\infty\)
支付。SSH29 是比现有 bound 更强、明确未证的充分条件。

## 9. MCC 接收范围核对

SSH §9 对新 MCC 的描述与固定主稿匹配：
MCC8 是任意所述有限 ferromagnetic 图上的二元坐标曲率恒等式，
MCC9 是原 unmarked 通道的条件协方差恒等式；
新的非负递增 mark 符号定理经三角基例和单割点拼接证明，
范围是边/三角块图，不能以 FC 的 C4 零场支配充当新曲率基例。

MCC32 先在原 component 平均之后支付 score square；
MCC33–39 恢复原 Gram 双分量和以及每个实际输出 normalizer。
在原 rate adaptation 和 operator norm 前提下，
MCC36/39 给 \(12T_0\) 的 squared-gradient 上界，
MCC40–43 用实际 innovation、entrywise drift/deficit 符号给
两项 \(3tT_0\) 的积分梯度和均方连续性。积分界没有被改说成
指定时刻的 \(O(t)\) 梯度界。

这些量使用固定 \(B_C(0)\)、双 current 顶点分量及物理场导数；
SSH19 使用单 HT 的边界 parity、真实复 source numerators
和 charged 外配分的倒数。它们不具有未经证明的同一 mark/law。
MCC47 的 moving covariance difference 仍未支付。
因此 SSH 没有忽略 MCC 的真实新增结果，也没有用该结果替换
\(\mathfrak c_L\)、证明 cubic-box 的 signed character 比较或支付 SSH29。

## 10. SSH1–30 逐项覆盖表

下表是上面完整重建的索引；它不以仅看标签的检查代替正文审查。

| 公式 | 独立核验内容 | 判定 |
|---|---|---|
| SSH1 | 原 centered unordered quadratic sources；同点项精确消失；CS 固定线性操作仍在原代数 | PASS |
| SSH2 | 原 OS positivity、null orthogonality、r 的 range、复伪逆投影及 M=0 | PASS |
| SSH3 | 有限 edge-subset partition、不可行 parity 为零、空集权 1 | PASS |
| SSH4 | 内外边不交而边界自旋共享；XOR 源及精确拼合；修订 collar 支持正分母 | PASS（R1 已修） |
| SSH5 | 单 vacuum HT 的 normalized boundary marginal；不是双 current component law | PASS |
| SSH6 | 两条实际 diagonal、四路径系数、符号、κ 常数和有界性 | PASS |
| SSH7 | HT path-toggle / CF15 插入；完整 physical response 和 G(B) 正规化 | PASS |
| SSH8 | 内核 u 与 charged exterior ratio J；所有使用的分母有正性 | PASS |
| SSH9 | 保留质量 G(B) 的同一源 pairing；未重归一化 signed source | PASS |
| SSH10 | 原 complex 系数和 scalar centering；均值零与 r 的共轭位置 | PASS |
| SSH11 | 真正切向 shear 字符、vacuum 不变性和零均值 | PASS |
| SSH12 | 正交字符投影仅作用于 boundary 参数；原源/Gram 保持 | PASS |
| SSH13 | 正分母的原局部 spin representative；完整端点在合法侧 | PASS |
| SSH14 | density cancellation、统一 \(2^{-|\Lambda|}\)、无额外边界自旋 | PASS |
| SSH15 | numerator/denominator 的有限能量上界及 \(e^{2\beta m_L}\) | PASS |
| SSH16 | 真实 OS CS、复 h 的对偶、πmin 和全部 null descent | PASS |
| SSH17 | C 为原 boundary Gram；cost 的 quotient norm、range、冗余族和零空间 | PASS |
| SSH18 | \(P_V\theta Q=\mathcal J_L^*u_L\) 及 operator norm 上界 | PASS |
| SSH19 | 单个 reciprocal exterior partition、完整 signed/complex numerators | PASS |
| SSH20 | 嵌套 annular edge graph、所有偶 sectors 可行、行和 1 | PASS |
| SSH21 | 同一 vacuum 联合概率、两边缘、带 π 权的 adjoint | PASS |
| SSH22 | 内核向外 K、物理源向内 K*；source outside larger box 的条件 | PASS |
| SSH23 | 复 Hilbert pairing 与 cut 不变性；原物理 pairing 是其共轭 | PASS |
| SSH24 | 字符范数、matrix Loewner、同一 M quotient 和 η=0 | PASS |
| SSH25 | dyadic product 仅计一次、κ 初始界、empty product 和补偿约束 | PASS |
| SSH26 | 逐 entry positive minorization、边数相加、空 parity、π 正下界 | PASS |
| SSH27 | residual Markov 的 \(L^2\) Jensen、source dimension/小特征值独立、仅指数坏 fee | PASS |
| SSH28 | 固定 bounded local representatives 的原 free-state 极限；ratio 与 null 重新构造 | PASS |
| SSH29 | 正确声明为统一的未证 scale hypothesis；实际 V、x、a、R、K 与源族 | PASS 作为条件的陈述；未证明条件成立 |
| SSH30 | 单 cap 实际 Q12、raw factor two、L^{-6} 平方预算和三维帽计数 | PASS，条件于 SSH29 |

## 11. 最终采用边界与工作收据

最终新稿的全部 725 LF、SSH1–30、所有无编号 lemma/解释、
来源 ledger 与 OPEN 段落已经读完并完成上述重建。
唯一所需修订 R1 已由作者写入并经完整复读及逐字节逆向检查关闭。
审查只证明这里明确记载的有限/无限态恒等式和条件性推论可以采用；
不是原任务的解决证书。

可采用的新接口是：真实 shear 插入经过单 HT 的空间边分解，
在原 OS quotient 上得到一个保留实际源的 boundary map；
内核与源插入分别经 K、K* 传递，给一次 annular contraction
乘 reciprocal-partition source cost 的准确上界。
有限能量目前只使这项 cost 有限，没有使它具有所需临界尺度。

未证的仍是原态 SSH29、完整 signed stress/全部帽和分量、
共同有限非零 Ward 幅度、trace/Weyl、目标固定纯幂及全实网格、
全部 Schwartz 混合矩、非零非高斯完整 OS/Möbius 联合极限。
本票没有把有界辅助量、旧 DO/ST body 预算或新 MCC 块图结果
当作这些未证项的证明。

本轮没有数学数值重算或旧 checker 重跑。执行的 byte/hash、
行数、标签及单处逆 diff 检查只是冻结与覆盖核验。
本地快照没有 DO 文件；该来源实际通过上述固定 GitHub 版成功
获取并完整读取，没有把本地不存在的结果记为一次成功读取。
本文件是本人唯一写入成果，尚未进行任何发布动作。
