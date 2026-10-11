# TR 指定非作者完整审查

Unit：**Ising 3.3.9**。批次：13。作者：trace_response。指定非作者审查：mass_amplitude。日期：2026-10-11 UTC。

**结论：PASS，无需作者修订。** 本审查完整读取 TR1–TR28、正文全部量词和来源说明，以及完整 handoff；重新构造周期散度分解、完整源尾、实际 Lee–Yang 与压力比较、固定纯幂及随机分布传递。核心指数输入直接核读 FSS 原件，不以二点红外界替代。这个结果建立实际线性保留场与原场之间的消失误差；正四阶幅度及完整题面仍 OPEN。

## 1. 冻结身份、独立性与实际读取

以下身份在审查开始和写票前分别由实际磁盘 UTF-8 字节核对，均保持一致。

| 审查对象 | 字节 / LF | SHA256 | Git blob |
|---|---:|---|---|
| [work/trace-response.md](trace-response.md) | 28,209 / 338 | 9ff475dd7bdea43256fe5c2fad0f094500e2dd2081c60f96e8cc14d2443dfeac | 798b6a751a79155e844fafc9ec6486e88da465c8 |
| [msg/trace-response.md](../msg/trace-response.md) | 14,730 / 123 | fe318d0fa461224e3a0a8da514773a7d0e3f0fccb842940f390d00011d3716d3 | 77c9b0a357b9131dde29da6d8a4e45d8d0a7caa2 |

审查人不是两稿作者，也未参与其草稿写作。root 在作者冻结后指定本审查。审查人本批另写的 thermal-mass-input 对仍是独立的次临界谱—临界截断磁化率路线；本票没有以该新稿或其审票作为 TR 前提。两条路线共同使用既有原 Ising 输入，不算来源完全不相交，也不把两个作者共享同一经典定理计为两项新的独立来源。

正文首次工具输出在 §7 附近有一次显示截断，随后完整读回 LF 230–338 补足；正文 LF 1–338 实际覆盖完整。handoff LF 1–123 完整读。对继承 PD 原稿 LF 1–579 分三段全部读，既有 PD 指定审票 LF 1–236 全部读。其余精确范围在 §10 登记。审查人本批此前已完整读当前指南、ENTRY.md、input/problem.md 和 input/README.md；没有打开 AGENTS2，没有修改任何旧冻结文件。

数学 intake 为 36dd5e1c01205d9a62dc71c9704ccd316e4aabaa。本审查只新增本票，不代作者修改、提交或发布。

## 2. TR1–TR6：实际律、指数输入与临界状态识别

TR 的 \(\nu\) 始终是原无限临界自由态 \(\mu_c\) 在固定集合
\[
 S=\{x:x_1+2x_2+3x_3=0\pmod7\}
\]
上的实际边缘。M、A、E 在同一原自旋配置上定义，线性保留场的权重是原物理坐标上的 \(7f(s/N)\)。没有采用自由截断有效势，也没有为 trace 声称新的反射正性。

对任意固定实 Schwartz \(f\) 和实 \(N\ge1\)，取样系数属于 \(\ell^1\)，所以所有原和、迹和及其固定参数指数均为实际有界随机变量。这里源的空间支撑可以无界；只在最后的尺度极限中让 N 增长。

直接核看 FSS printed pp.81–84 后确认：

\[
 \log E_{\mu^{\rm per}_{L,\beta}}
 e^{\sigma(\sum_i\partial_i h_i)}
 \le\frac1{2\beta}\sum_i\|h_i\|_2^2.
\]

这正是 Theorem 2.1/(2.1) 的指数结论。原 Hamiltonian 每条无向最近邻边计一次，故其 J 等于这里的 \(\beta\)。其有限周期盒使用共同单点测度，Ising 的两点单点分布满足条件。原 proof 由正定 Gaussian 核的平移 Cauchy–Schwarz 得到有向 transfer contraction，再用迹 Hölder 去掉一个方向的位移；重复各方向给配分函数最大值。一般单点测度由原文明确的极限步骤纳入。该 proof 没有给任意不均匀背景磁场同一个定理，TR 也没有这样使用。

TR6 的无限状态 passage 独立核得正确。既有 RR19 给原模型 \(m_c^+=0\)。plus/minus 的单调耦合逐点满足非负自旋差，且每点差的期望为零；可数并集使全部点几乎处处相同。任何 Gibbs 律夹在二者之间，所以临界律唯一并等于指定自由态。周期盒局部子极限满足有限范围 DLR，紧性加唯一性使整个周期盒族局部收敛。

固定有限支撑的 \(h_i\) 嵌入大 torus 后，其散度源和平方预算完全稳定，指数为有界 cylinder function，故可先去 torus 体积。对 \(\ell^1\cap\ell^2\) 原函数，截断的是 \(h_i\)，其散度误差的 \(\ell^1\) 范数不超过原函数尾的两倍；源指数在固定实参数下对构型一致收敛。平方预算也收敛。因此 TR6 不需要另用 Corollary 2.5 的非零总源/ergodicity passage。

特别是有限 torus 上的散度总和严格为零。TR 并未把完整周期 mask 源误判为零总源，其可能非零的总和由下一节的余项支付。

**判定：TR1–TR6 通过。**

## 3. TR7–TR12：两项分解与完整 Schwartz 预算

逐一核对七个残基：
\[
 a=(3,-3,-2,-1,0,1,2),\qquad
 a(r+1)-a(r)=(-6,1,1,1,1,1,1).
\]
最后一项确为 \(a(0)-a(6)=1\)。故它正好等于 \(1-7\mathbf1_{\{r=0\}}\)，且 \(\|a\|_\infty=3\)。均值零不是 product rule 的必要条件，但正文的均值陈述也正确。

令 \(w=f(\cdot/N)\)，直接展开可得
\[
 \partial_1(aw)(x)
 =\{a(r+1)-a(r)\}w(x)
   +a(r+1)\{w(x+e_1)-w(x)\}.
\]
所以 TR8 的符号和 shift 完全正确：
\[
 M_N-A_N=\sigma(\partial_1 h_N)-\sigma(v_N).
\]
第一项由 TR6 得参数 \(9\beta_c^{-1}\sum_xw(x)^2=O(\mathfrak q(f)^2N^3)\)。

第二项只含一阶慢变差分。沿一个晶格步的中间点，其 \((1+\|x\|_\infty/N)^6\) 权与起点统一可比，因为 \(N\ge1\)。因此
\[
 |v_N(x)|\le C\mathfrak q(f)N^{-1}
                    (1+\|x\|_\infty/N)^{-6}.
\]
半径 R 盒源的方差至多
\(|\Lambda_R|\chi_{\lceil2R\rceil}\le CR^5\)。
按半径 \(2^{j+1}N\) 的盒源包络展开，对各盒用 \(L^2\) 三角不等式，范数预算为
\[
 C\mathfrak q(f)N^{3/2}
        \sum_{j\ge0}2^{-6j}2^{5j/2}<\infty.
\]
平方即 TR9 的 \(V_c(|v_N|)\le C\mathfrak q(f)^2N^3\)。这里只用截断磁化率的上界，没有从二点 Fourier 形式推断逐点红外上界。

TR10 也独立确认：有限零场偶自旋矩非负，对指数展开逐项取系数绝对值，给有号源到非负绝对值源的比较。之后仅沿这个非负源的真实正磁场射线用 GHS，负实参数由 spin reversal 处理。固定源自由盒极限、再去固定 N 的 \(\ell^1\) 尾，使比较进入指定无限律；这不是 mixed-sign background 上的 GHS。

对可能相关的两项用最优 Hölder，其 subGaussian 参数的平方根可相加。于是 TR11 的 \(O(N^3)\) 参数与 TR12 的全部固定 \(L^p\) 界成立。高阶矩由指数尾积分支付，未从方差比较越级推出。

一般固定实周期 mask 的补充也成立：单胞上 \(1-m\) 的均值为零，可解 \(-\Delta b=1-m\)，令 \(a_i=\partial_i^*b\) 得 \(\sum_i\partial_i a_i=1-m\)。原函数有界，乘法余项仍只含一阶慢变源差。常数允许依赖固定周期；作者没有声称对增长单胞统一。

**判定：TR7–TR12 通过。全部 N 均可取实数，不用整数尺度子列。**

## 4. TR13–TR17：真实 retained criticality 与精确密度

闭星几何 PD1–PD2 已完整核读。每个原点有唯一距离至多一的保留中心，至多七个点共享该中心。

删去其余边可得原 NN 相关至少 \(t_c=\tanh\beta_c\)。GKS 乘积
\((\sigma_0\sigma_x)(\sigma_x\sigma_{c(x)})\) 给
\(G_c(c(x))\ge t_cG_c(x)\)。逐个 x 求和时中心至多重复七次且只移动一层边界，因此
\[
 \chi_n^S\le\chi_n\le (7/t_c)\chi_{n+1}^S.
\]
当 x 自身是中心，相关因子为 1，仍满足所用较宽界。于是实际 retained susceptibility 发散；这与已消去 Q 条件背景的高温混合不是同一个陈述。

将两个端点依次沿对应边移至中心，再逆向操作，分别得
\[
 t_c^2G_c(x-y)\le G_c(c(x)-c(y))
                         \le t_c^{-2}G_c(x-y).
\]
重复端点只是 \(\sigma_x^2=1\) 的恒等式，不产生例外。乘非负系数和求和给 TR14 的常数双侧比较。这里原权被精确重排为 \(\bar w_s\)，尚未被换为 \(7f(s/N)\)。

TR15 的 \(\eta_N\) 来自实际耦合 \(L^2\) 误差，且 MW24–MW27 确实覆盖非负完整 Schwartz 与实 N：
\(V_N\asymp_fN^3\chi_{\lceil N\rceil}\)。
反三角不等式给
\[
 |\sqrt{V_N^S/V_N}-1|
 \le \|M_N-A_N\|_2/\sqrt{V_N}\le\eta_N\to0.
\]
所以这里的渐近等方差比需要 TR11，不能仅由 TR14 推出。

TR17 的 factor seven 也核得准确。闭星内把 \(f(x/N)^2\) 换到中心的总误差为 \(O_f(N^2)\)，由一步差分和完整可积尾支付；原全格点 Riemann 和为 \(N^3\int f^2+O_f(N^2)\)。每星七点，因此
\[
 49\sum_{s\in S}f(s/N)^2
 =7N^3\int f^2+O_f(N^2).
\]
与真实 \(V_N^S/V_N\to1\) 合成给 source-square 比为 \(O_f(\chi^{-1})\) 且双侧可比。seven 是实际密度，不是未知幅度的拟合参数。

**判定：TR13–TR17 通过。**

## 5. 实际线性 Lee–Yang、TR18–TR19 与复响应

A 在实际 \(\nu\) 下的变换，正是原 Ising 模型只在 S 上加入系数 \(7f(s/N)\) 的线性场变换。非负 f 的假设在此明确保留。有限图将零系数加正数后使用多元 Lee–Yang，再去正数，由 Hurwitz 保留两侧半平面无零点。最终 entire function 在零处为 1，故不可能在某开半平面恒为零。

固定源自由盒极限和 \(\ell^1\) 源尾在每个复紧集上一致，因为源随机变量有确定的有限绝对上界。MS10.8 的 bounded-source product 因而适用：配对虚零点的 canonical product 没有额外 Gaussian 二次指数。固定源的指数型、evenness 和零处正规化分别排除该因子、线性因子和任意常数。这里采用的是已有经典 product 合同，并没有新审全部 Lee–Yang 祖先证明。

没有对非线性 \(\Psi\) 或任意 effective-potential 倾斜声称 Lee–Yang。线性实际 retained observable 正是这一新接口区别于旧 PD 的关键。

两个各自方差规范变量的差可写为
\[
 X-Z=(M-A)/\sqrt V+(1-r^{-1})A/\sqrt V.
\]
第二项的 subGaussian 参数平方根为
\(|1-r^{-1}|r=|r-1|\le\eta_N\)，第一项至多 \(\eta_N\)。
故 TR18 的参数 \((2\eta_N)^2\) 正确。每个变量自身参数为 1，来自真实非负源 GHS。

对 \(X^4-Z^4\) 作四项分解，Cauchy–Schwarz 只需差的 \(L^2\) 及两变量的六阶矩；混合六阶项由 Hölder 控制。单位 subGaussian 尾支付这些矩，因此 TR19 确为规范第四亏损误差 \(O(\eta_N)\)。方差比较本身并不足够，正文已实际支付此缺口。

TR23 的指数插值独立推导为
\[
 |E e^{zX}-E e^{zZ}|
 \le |z|\,\|X-Z\|_2
       \sup_{0\le u\le1}\bigl(Ee^{2\operatorname{Re}z[(1-u)X+uZ]}\bigr)^{1/2}.
\]
凸组合的参数至多 1，不需独立，故右侧至多
\(2\eta_N|z|e^{(\operatorname{Re}z)^2}\)。
Cauchy 在稍大固定复紧集上支付固定阶变换导数；真实实轴 normalizer 至少 1，所以 log-response 的固定有限阶差也为 \(O_{f,k,T}(\eta_N)\)。这里没有微分一个压力排序不等式。

Rouché 段落只在确有非零边界 modulus 时转移零点数；作者未补造统一 contour margin 或首零点单根。第四亏损与 bounded normalized zero 的既有等价可转移证书，但 TR19 并未生成正证书。

**判定：Lee–Yang passage、TR18–TR19、TR23 及固定响应/零点范围通过。**

## 6. TR20–TR22：全实轴真实压力常数

对 centered U、W，Hölder 分解 \(W=U+(W-U)\) 给
\[
 q(t)\le \frac{p((1+\delta)t)}{1+\delta}
                   +\frac{1+\delta}{2\delta}e^2t^2.
\]
令 \(s=(1+\delta)t\)，直接微分这个明确的标量表达式，得到
\[
 \partial_\delta\frac{p((1+\delta)t)}{1+\delta}
 =\frac{sp'(s)-p(s)}{(1+\delta)^2}
 \le B^2t^2/2.
\]
其中
\(sp'(s)-p(s)=\int_0^s u p''(u)\,du\)
在负 s 时仍非负，积分方向也给同一上界 \(B^2s^2/2\)。因此额外代价至多
\[
 \frac12\left[\delta B^2+\frac{1+\delta}{\delta}e^2\right]t^2.
\]
取 \(\delta=e/B\) 得 \( (Be+e^2/2)t^2\)，交换 U、W 得绝对值界。零参数情形可直接由退化 centered 变量处理，或使用正文的连续性说明。

共同原方差分母时，真实正源曲率分别至多 \(1,r_N^2\)，由正实场 GHS 与反演得到全实轴界。于是 \(B=\max(1,r_N)\le1+\eta_N\)、\(e=\eta_N\)，给 TR21 的
\(\eta_N+3\eta_N^2/2\)。
各自方差规范时 \(B=1\)、\(e=2\eta_N\)，给 TR22 的
\(2\eta_N+2\eta_N^2\)。

两侧均是明确的有限空间探针倾斜，TR21 采用同一个原 \(V_N\)，TR22 才分别规范。没有把全空间均匀背景压力混入。由 \(\eta_N=O_f(\chi^{-1/2})\)，\(T_N^4=o(\chi)\) 确实足够使全窗口压力误差消失。该全实轴压力比较与前节固定紧集的导数比较是不同且已分别证明的断言。

**判定：TR20–TR22 通过。**

## 7. TR24–TR26：有号混合源、全实纯幂与 S′

在共同非负参考源方差 \(V_N^0\) 下，MW 的完整衰减包络给
\(V_c(|f_j(\cdot/N)|)\le C_jV_N^0\)。
TR10 支付任意固定实 Schwartz 列表的规范源高矩；TR11 支付每个原源与 retained 源的差。对固定混合乘积逐因子 telescoping 后用 Hölder，差趋零。这里不是分别建立两套互不相关的实验。

对于任意固定候选 c、\(\Delta\in(1/2,1)\)，直接乘原 \(ca^{3-\Delta}\) 得
\[
 \|\Phi_a(f)-\Theta_a^{\rm lin}(f)\|_p
 \le C_{p,c}\mathfrak q(f)a^{3/2-\Delta}.
\]
这个差界本身不需要候选场方差有界，也不选择 c 或 \(\Delta\)。所有 \(a\downarrow0\) 为实网格，线性 retained observable 固定为 \(7\tau_s\)，作用半径零。

Hermite 指数也已独立重构。三维 \(\mathcal H=-\Delta+|x|^2+1\) 的特征值是 \(2|k|+4\)。为控制六阶空间权乘 h 及其一阶导数的上确界，三维 \(H^2\) Sobolev 只需要
\(|\alpha|\le6,|\beta|\le3\) 的 ladder 范数。最高总阶九给比 \(\lambda_k^5\) 更锐的界，正文采用较宽的 \(\mathfrak q(h_k)\le C\lambda_k^5\) 合法。

因此负八阶平方权 \(\lambda_k^{-16}\) 留下 \(\lambda_k^{-6}\)；能级 n 的三维指标数为 \(O((n+1)^2)\)，总和收敛。Tonelli 得 TR26 的 \(O(a^{3-2\Delta})\) 平方范数界。Hermite 展开在 Schwartz 拓扑收敛，加权 Cauchy–Schwarz 给
\[
 |T(f)|\le\|T\|_{-8,\mathcal H}\|\mathcal H^8f\|_2.
\]
bounded lattice coefficients 本来就定义 tempered distributions，故这里控制实际 S′ 随机变量的耦合差，不只是逐探针的形式系数。

某一方若已具有题面所需的律极限，消失耦合误差传给另一方；若某一方还已有全部混合矩极限，则其所需高偶矩有界，加上任意固定 \(L^p\) 差即可传递混合矩。稿件明确保留这项前提，没有由误差界反向制造纯幂紧性或矩有界性。共同极限一旦存在，非高斯见证、OS、聚类及共形性质一致；TR 不证明它们存在。

**判定：混合源及 TR24–TR26 通过。**

## 8. TR27–TR28 与幅度边界

PD29 已完整核读并保留原条件律的实际识别。A 是 S 可测，因此
\[
 g_0(w_N)-A_N=E(M_N-A_N\mid\sigma_S).
\]
条件 Jensen 将 TR11 的参数原样传给这个差，均值为零也保留。

PD37 在 \(R=\infty\) 给 g₀ 与 \(\sum_s f(s/N)\Psi_{s,\infty}\) 的精确权迁移差；PD38–PD39 及其后半增量/实际 trace subGaussian 论证给它 \(O(\mathfrak q(f)^2N^3)\) 参数。两差再用 Hölder 合成，TR28 成立。无需把 \(\Psi_{s,\infty}\) 逐点等同 \(7\tau_s\)，也未把固定有限 R 的剩余误差说成必随 N 消失。

第四幅度边界正确。零场单自旋 \(-\kappa_4(\sigma_s)=2\)，所以 A 的全部相同标签部分恰为
\(2\sum_s(7f(s/N))^4=O_f(N^3)\)。
而 \((V_N^S)^2\asymp_fN^6\chi_{\lceil N\rceil}^2\)，该部分规范后消失。它既不构成总体亏损的正下界，也不排除其他标签的集体贡献。原 trace 的发散 susceptibility、渐近等方差和 Lee–Yang 性质均兼容 Gaussian 极限；作者没有把这些转移结果当正幅度输入。

**判定：TR27–TR28、失败方向及开放边界通过。**

## 9. Primary 新读、缓存与未重审事项

本票新读的 primary 是 FSS：

J. Fröhlich, B. Simon and T. Spencer, *Infrared Bounds, Phase Transitions and Continuous Symmetry Breaking*, CMP 50 (1976), 79–95，DOI [10.1007/BF01608557](https://doi.org/10.1007/BF01608557)，[作者托管 PDF](https://math.caltech.edu/SimonPapers/65.pdf)。

本票通过 web 新打开该 URL 成功。实际逐页公式核查使用已有本地原件：

- /workspace/scratch/4c66b6323be0/multi-port-fss76.pdf：1,404,869 B，SHA256 108b70f69d707c77c46bb4d4870c9df43be635394d3013be043f8f1a566178e1。
- 实际新看四张图 /workspace/scratch/4c66b6323be0/multi-port-fss76-page-03.png 至 page-06.png，即 printed pp.81–84。图由既有批次生成，本票只新看，不伪称重新运行了旧渲染。
- 本票新做文本提取至 /workspace/scratch/4c66b6323be0/batch-13-mass-amplitude/primary/fss1976.txt，实际完整读 LF 106–314。此域含 §2 模型约定、Theorems 2.1–2.3、Lemma 2.4、完整 Theorem 2.1 proof、Corollary 2.5 及其完整 proof；末端开始 Theorem 2.6 陈述。图页补足 OCR 失真的公式。
- 主用只为 Theorem 2.1。Corollary 2.5 用于核查原作者如何区分零模，TR6 自行补足所需状态 passage，不另采用 Corollary 2.5 的假设。
- 未新读 §3 phase transition proof、Watson calculation、Theorem 2.6 proof、Hölder 祖先全文或其余论文段落。没有比对当次 web 下载与整个本地缓存逐字相等的额外声明。

本审查前已读 PDF skill 完整说明，按只读原件工作。继承 ADCS qualitative critical continuity 只按 RR19 已审合同采用，本票未重读其全部原证明，也没有重复作者已失败的 arXiv retrieval。TR handoff 的两个 DisabledError 仍只属于作者的失败记录，不算本审查的 primary reads。

本票没有新的失败来源下载。TR 初次正文显示截断已由实际补读补齐，不能将显示截断误计为完整阅读。审查使用的 FSS 新读、经典接口继承及作者各自来源记录分开登记。

## 10. 继承依赖的确切身份和读取范围

| 对象 | 字节 / LF | SHA256 | Git blob | 本票实际读取 |
|---|---:|---|---|---|
| [periodic-decimation](periodic-decimation.md) | 37,028 / 579 | d317b1509eb0e8b57498b79b140aef7bcfddc2be94e4eb3d71fa707f227d3ccd | 3bf5b071186c27b871150722e05f392ff5f60def | 全文 LF 1–579，采用几何、实际 trace、条件均值、源迁移和 Hermite 接口；没有把全稿阅读扩张成全部祖先的新审计 |
| [PD 指定审票](../msg/review-periodic-decimation.md) | 21,606 / 236 | 2a492db32cc04135a4111028f8ee3c0a7e8cd4f55389fe1040f7139fab927a07 | 7e48e3ce36195f3f486e6e26202086496adcc2eb | 全文 LF 1–236；完整阅读既有审票不是重新运行其旧证书 |
| [magnetic-window](magnetic-window.md) | 21,184 / 404 | d12469fbcacb2ee06791d25ab853e24eee982b415fa15d949b07e6a2ff45d9f2 | e5f3a966d5af1991c197106e07fd68a62fdf6951 | LF 255–304，完整 MW24–MW27 与实 N、完整 Schwartz 源证明；LF304 只开始后续段，后续未用 |
| [real-response](real-response.md) | 18,411 / 362 | a253a6fcedd029ec83259942d397feaa53fd5584b2ce21432f3b19465586b0b8 | 11da5317724ca6acf22f66e39651bbfabae14733 | LF 220–246，RR19 及 ADCS 原来源范围；只用定性临界连续性 |
| [multi-port-budget](multi-port-budget.md) | 33,114 / 513 | a1e51ad40c4f5eb395ae550f9336ddf2685a62d9194877bca6431d6835461779 | c61f2228aa7f1c81ebc3e0d18a8ad682bc50abd7 | LF 1–85，模型约定、MP1 原源预算及旧 FSS 定位；未新读或执行后续 Watson 程序 |
| [magnetic-scale-10](magnetic-scale-10.md) | 24,059 / 384 | da9b0fb8d5d3b24b631ff8999ac02b56c591203ebde1bf9f92a325c2a9cc4445 | 6ea0035516a3711a4d1861556b1c0709b2a3ad57 | LF 51–96，MS10.6–MS10.11 及 MS10.8 完整 bounded-source product scope proof |
| [odd-source-gas](odd-source-gas.md) | 26,256 / 423 | b4680bf505bc9ae80ec99d987a7d5ee3cf3e45a079e72a6d074fcdead97564b5 | 49e08922eb59f3782205d2d406f34d19ac55e7ec | LF 125–211，OSG10 应用、OSG11–OSG16、OSG17 定义起始；采用 OSG13 和明确经典来源合同，不采用未读空间 Poisson 定理 |

上述范围均实际显示并逐段阅读，身份来自磁盘原字节。探索性的旧 infrared-source-reconstruction 只在 TR 作者记录中出现，本审查没有重读，且不是最终 primitive proof 的采用前提。TR 未用 peer 新结果，本票也未引入任何 peer 摘要作为前提。

## 11. 最终判定与验证类型

TR 的最强新贡献成立：对题目指定原无限临界自由态，实际固定线性 retained-spin field 与原场之间具有全实 Schwartz、全实尺度的 volume-order subGaussian 误差；它承接原尺度方差、完整候选场差、实际正源 Lee–Yang、固定响应和明确全实压力窗口。有限缺边外图上的统一版本没有得到证明，稿件也没有这样声称。

正幅度与完整目标依旧未付：没有规范第四亏损的正下界、有界规范首零点、固定非平凡纯幂指数/常数的存在，没有任一方的全网格极限和全部混合矩存在性，也没有由 TR 新证明的非高斯实 Schwartz 见证、OS、聚类、分离点光滑二点规范或完整 Möbius 共变。

**最终数学判定：TR1–TR28 及全部相关源尾、状态、规范、压力与 S′ 接口 PASS，无需作者修订。**

验证类型为非作者解析重构、primary 原件文字与实际页图核读、冻结身份静态核对。**数学程序运行次数为 0**；没有模拟、枚举、有限图搜索、随机电流程序、Watson 复跑或形式化证明运行。uv run Python 仅用于字节/hash/范围元数据；PDF 文本提取不是数学程序。作者文件保持冻结；本票不自称独立审查了自己的 TMI 稿。

