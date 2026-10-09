# SD / FF / OQ 接续：空间去权、有限删边相关与原 proper Q 占据

2026-10-09 UTC。Unit 仍为 **Ising 3.3.3**。本批完整采用 SD、FF、OQ 三份冻结主稿和各自真正的完整非作者审查，均 PASS、零剩余必改；另外接入 peer 3.3.4 的 DRC/HSA 完整来源及三份更晚报告的限定读域。原“三维临界 Ising 模型的非高斯共形标度极限”联合目标仍 **OPEN**。

本批的原模型增量是：在完整立方格几何上，有限删边的相关损失可相对原相关控制；原 proper \(Q\) 的加权查询时钟可在给定初始目标后直接支付。因此得到保留多项式核心折扣的真实原律信息界。空间去权另给球内与缓慢衰减权的缺陷敏感估计。这些是不同合同，不能从一个估计抽掉折扣、再沿用另一个估计的小缺陷因子。

## 1. 原目标、原法则和已付接口

原对象仍是 \(J=1\)、零磁场、最近邻 \(\mathbb Z^3\) 临界自由态。原题要求固定 \(\Delta\in(1/2,1)\) 和固定非零纯幂振幅、全部实 mesh 的唯一非零实 \(S'\) 场、全部混合 Schwartz 矩、规定的二点规范、Euclidean/OS/反射正性与聚类、分离点光滑相关、同一场的非 Gaussian 性及完整 Möbius/SCT 协变。逐尺度方差规范或一条高斯坍缩假设分支不能替代这份合同。

使用既有原全 Gaussian 源
\[
w=w_R,\quad X=\sum_xw_x\sigma_x,\quad
W=\sum_xw_x,\quad V=EX^2,\quad F_z=\sum_xw_xG_{zx},\quad F_*=\sup_zF_z,
\]
\[
c=EX^4/V^2=3-2\delta\in[1,3],\qquad
\pi_{xy}=w_xw_yG_{xy}/V,\qquad \alpha=W^2/V.
\]
原 \(\mu\) 先取生成对 \(ab\sim\pi\)，再取整数电流 \((ab,0)\)；\(P=\mu\otimes\pi_{xy}\)。Proper \(Q\) 的四标记权和实际电流源是
\[
Q(a,b,x,y)=\frac{w_aw_bw_xw_y g(abxy)}{cV^2},
\qquad (abxy,0).
\]
实际决策仍按原 nominal \((ab,0)\) NS 同步规则；残余第一、第二色都按真实答案更新，允许多点源。停止时刻 \(T\) 不回答分隔目标的边，所有此前允许的末次答案及 overshoot 保留。没有改为 TIP 的第一色优先 pair invariant。

\(B_k\) 是一致 CP 规则从 \(B_0=G\) 得到的辅助核心；实际图、真实第二色、源和查询决策没有随核心消去而重置。\(C_k\) 是查询前核心补偿量，\(D_k\) 是实际下一查询的 KL 费用，\(I_k\) 表示核心内部非桥查询。有限几何首先限于完整矩形自由盒，临界通过固定源、固定有限删除和原自由态构造；不移植到任意初始有洞图。

来源：[SD](../work/spatial-deweighting-of-native-core-information.md)、[SD 审稿](../work/review-spatial-deweighting-of-native-core-information.md)、[FF](../work/relative-finite-fault-correlations-and-core-kl.md)、[FF 审稿](../work/review-relative-finite-fault-correlations-and-core-kl.md)、[OQ](../work/original-query-occupation-and-polynomial-core-cost.md)、[OQ 审稿](../work/review-original-query-occupation-and-polynomial-core-cost.md)。CP/KR/CO、CK/UG/DG、NS/FRA/WS 的已有身份和角色全部保留在原稿源账内。

## 2. FF：相对原相关的有限故障比较

设完整矩形自由盒 \(G\subset\mathbb Z^d\)、\(d\ge2\)、统一 \(t=\tanh J\in(0,1)\)，删除有限边集 \(F\)，\(H=G\setminus F\)。偶源 \(A\) 必须在 \(H\) 的每个连通分量上可行。FF1–12 证明
\[
g_H(A)\le g_G(A)\le K_t^k g_H(A)\le K_t^{|F|}g_H(A),
\qquad
K_t=\frac{1+t^{-2}}{1+t^4},
\]
其中 \(k\le |F|\) 是完整盒 cycle space 向故障边坐标限制的秩。

证明使用与源无关的固定 plaquette 限制基。完整矩形盒的 cycle space 由盒内 plaquette 生成。任一源配置唯一分解为 \(H\) 的同源配置与一个基向量选择 \(b\)；这个纤维双射同时适用于源分配和真空分配。若选中 \(j\) 个基 plaquette，故障坐标 incidence 计数将边数增量夹在 \([-2j,4j]\)。纤维权因子夹在
\[
(1+t^4)^k,\qquad (1+t^{-2})^k.
\]
用真正的源/真空比值得到上式，未漏掉真空分母，也未把一幅图的未归一化源权当成 Ising 相关。

单方格删一边的相邻端点相关比恰为 \(K_t\)，所以该有限盒统一常数有精确达到例。它不声称是无限临界格上的最优常数。一般长圈的一条边删除不能得到只依赖故障数的同一结论；这说明完整立方几何是前提，而非无限临界例外已经被否定。

固定有限 \(F\) 和固定可行源时，先让包含一份有限可行源见证的完整盒增加，再通过归一化自旋相关的自由态极限。无限格结论使用 \(|F|\)，没有虚构无限 cycle 秩或无限 partition function。

## 3. FF：核心 KL 的对数代价与真实目标熵

UG/DG 的恢复图在第 \(k\) 个实际内部非桥查询后只多出一个故障。记 \(N_k\) 为此前内部故障数，\(\kappa_* >0\) 为原补偿增量下界。FF 与 CK 的两后源 secant 结合给
\[
C_k\ge\kappa_*N_k,\qquad
\frac{D_k}{1+C_k}
 \le 2B_{xy}\,\mathrm{TV}_k,\qquad
B_{xy}=\log(1/G_{xy})+h_t,
\]
\[
h_t=(\log K_t)\max(1,\kappa_*^{-1}).
\]
当前未回答边带来的 \(N_k+1\) 保留。这里不需要 prospective covariance guard、源数上界或 CO 认证；一致 CP 的原图恢复合同仍需满足。外部查询与允许桥的两个实际核相同，费用为零。该比较不改变实际源或第二色条件律。

原目标对概率有一个精确逆相关均值：
\[
E_\pi G_{xy}^{-1}=\alpha=W^2/V.
\]
若原 target-only 普通损失子测度 \(\nu\le\pi\) 的质量为 \(l\le\delta\)，Jensen 给
\[
J_\pi:=\int B\,d\pi\le h_t+\log\alpha,\qquad
J_\nu:=\int B\,d\nu\le l[h_t+\log(\alpha/l)].
\]
\(l=0\) 先单独处理，不使用 \(0\log0\) 或 \(0\cdot\infty\) 替代论证。FF 的普通损失测度不是 HSA 的 history×target×auxiliary 振幅。

因此保留源平方的真实费用满足
\[
E_Q\sum_{k<T} I_k s_{B_k}^{\,2}\frac{D_k}{1+C_k}
 \le \frac{2}{c}J_\nu.
\]
对 CO 认证核心、真正查询前 \(Z_k<M\) 的限制以及确定非负空间函数 \(f\)，
\[
E_Q\sum_{k<T}I_k1_{\{Z_k<M\}}
 f(z_k)^{2/3}e^{-2C_k/3}\frac{D_k}{1+C_k}
\le
2\left(\frac{J_\nu}{c}\right)^{1/3}
  \left[2\Delta_{\rm deg}MW\,A_R(f)J_\pi\right]^{2/3},
\]
其中
\[
A_R(f)=\frac1V\sum_z f(z)F_z.
\]
\(\Delta_{\rm deg}\) 是图最大度，与原场标度维数 \(\Delta\) 无关。\(f=w\) 时 \(A_R(w)=1\)。

完整 Gaussian 的全部实 \(R\ge1\) 下，\(W_R\asymp R^3\)、\(\alpha_R\le C_0R^3\)，得到空间粗系数 \(R^2\) 与两项对数：
\[
C_JM^{2/3}R^2 l^{1/3}
 [1+\log(C_0R^3/l)]^{1/3}
 [1+\log(C_0R^3)]^{2/3}.
\]
如要把 \(l\) 换成 \(\delta\)，先增加常数使 \(h_t\ge1\)，再使用相应单调性。旧 DG 同一左侧的 \(R^3l^{1/3}\log(e/l)^{1/6}\) 界仍可并取最小值；新对数指数较大，不能宣称对所有缺陷尺度都更优。

## 4. SD：球内真实去权与缓慢衰减的全空间权

SD 将空间问题约化到同一 \(A_R(f)\)，不改变目标先验或 killed reference。其输入是原临界全图 GW/WS 的全实尺度估计，不是随机删域的平移不变性。

对全部实 \(R\ge R_0\)、\(L\ge1\)，
\[
A_R(1_{\{|z|\le LR\}})\le C_{\rm ball}L^2.
\]
证明先对混合 Gaussian 卷积配方，再使用一致平移 Gaussian 和以及 GW 的 \(\lambda_{bR}\le C_\lambda b^2\lambda_R\)。明确可用
\[
C_{\rm ball}=2e^{7/2}K_0C_\lambda,\qquad
K_0=2^{3/2}(2+\sqrt\pi)^3.
\]
无需 \(H\) 或 SQ 假设。

对 \(\epsilon>0\)，定义
\[
\psi_\epsilon(u)=
\begin{cases}
1,&u\le1,\\
u^{-2}(1+\log u)^{-1-\epsilon},&u>1.
\end{cases}
\]
球界的 dyadic 求和给
\[
A_R(\psi_\epsilon(|z|/R))
 \le C_{\rm ball}\left(5+\frac4{\epsilon\log2}\right).
\]
采用的是左侧 \(\psi_\epsilon^{2/3}\) 权。没有 \(\epsilon=0\) 的有限统一常数，也没有声称该端点不可能。

把已独审 SD 的球估计直接代入已独审 FF 上节通式，得到本报告的立即推论：
\[
\begin{aligned}
&E_Q\sum_{k<T}I_k1_{\{Z_k<M,\ |z_k|\le LR\}}
 e^{-2C_k/3}\frac{D_k}{1+C_k}\\
&\quad\le
2c^{-1/3}(2\Delta_{\rm deg}MW C_{\rm ball})^{2/3}L^{4/3}
 l^{1/3}[h_t+\log(\alpha/l)]^{1/3}[h_t+\log\alpha]^{2/3}.
\end{aligned}
\]
\(l=0\) 时左侧为零。该代入只组合两个现成合同，未新增一张独审票；条件包含 CO 认证与查询前似然上界。空间粗阶变成 \(R^2L^{4/3}\)，同时仍有 \(e^{-2C/3}/(1+C)\)。若另限制查询前 \(C\le A\)，可乘 \((1+A)e^{2A/3}\) 转成球内真正无权 KL；高 \(C\) 部分尚未由此支付。

## 5. OQ：在实际目标条件下闭合原源和

定义
\[
D_{xy}^{\rm tar}=E(X^2\sigma_x\sigma_y)
 =\sum_{a,b}w_aw_b g(abxy)>0.
\]
其正性由非负偶相关与对角项保证，虽插入的自旋乘积本身未逐点非负。Proper \(Q\) 的真实目标边际和目标条件生成先验为
\[
q_{xy}^{\rm tar}=\frac{w_xw_yD_{xy}^{\rm tar}}{cV^2},
\qquad
Q(a,b\mid x,y)=\frac{w_aw_b g(abxy)}{D_{xy}^{\rm tar}}.
\]
所有形式标签重合保留。它既不是 \(\pi\)，也不是按 \(VG_{xy}\) 归一的条件先验。

记 \(K_a,K_b\) 为原采样整数电流 \(n_1+n_2\) 正支撑上的根分量。OQ 的 rooted-origin 归纳使用两个 nominal 源向量：一个新活跃点若没有旧查询正边 incident，则只能来自初始 \(a,b\)；任一色的下一正答案把新边接到已 rooted 部分；双零答案不产生正边分量。任意多点残余源、允许桥、切换活跃点及末次允许答案都包含。因此
\[
\sum_{k<T}f(z_k)\le
\Delta_{\rm deg}\left(\sum_{z\in K_a}f(z)+\sum_{z\in K_b}f(z)\right)
\]
对任意非负 \(f\) 成立。这里是原整数正支撑，没有 FK 或 Bernoulli 扩大。\(a=b\) 的 nominal 源为空，时钟为零。

普通 current switching 在任意可行偶源 \(A\) 上给
\[
g(A)P^{A,0}(a\leftrightarrow z)=G_{az}g(A\triangle a\triangle z).
\]
物理 \(a\) 不必仍出现在模二源集合中。固定总整数电流的 allocation 边界纤维等势，且共同真空分母保留；\(a=z\) 是恒等式。

在 \(A=abxy\) 上求原生成源和恰好回到同一个真实分母：
\[
\begin{aligned}
&D_{xy}^{\rm tar}\,
 E_Q\left[\sum_{z\in K_a}w_z\mid x,y\right]\\
&=\sum_{z,b}w_zw_bF_zg(bzxy)
 \le F_*\sum_{z,b}w_zw_bg(bzxy)
 =F_*D_{xy}^{\rm tar}.
\end{aligned}
\]
对 \(b\) 对称，故
\[
\boxed{\quad
 E_Q\left[\sum_{k<T}w(z_k)\mid x,y\right]\le2\Delta_{\rm deg}F_*.
 \quad}
\]
这是本批新的条件化源和与原 nominal 查询合同。普通 \(\mu\) 的单根 \(F_z^2/V\) 占据属于已有机制，OQ 明确归属。

对任何非负初始目标函数 \(B\)，
\[
E_Q\sum_{k<T}w(z_k)B_{xy}
 \le2\Delta_{\rm deg}F_*E_{q^{\rm tar}}B.
\]
不能把右侧换成 \(E_\pi B\)，也不能再对晚期历史或四个标记同时条件化而沿用此常数。

## 6. OQ：去除指数参考折扣后的中间信息界

FF 的逐查询比较与上一条件时钟直接结合，不要求 CO 认证或似然上界：
\[
\boxed{\quad
E_Q\sum_{k<T}I_k\,w(z_k)\frac{D_k}{1+C_k}
 \le4\Delta_{\rm deg}F_*E_{q^{\rm tar}}B.
\quad}
\]
这里保留位置权 \(w\) 和 \(1/(1+C)\)，没有小 \(\delta\) 因子。它不能用于删除 FF 缺陷敏感估计中的指数折扣、同时保留 FF 的 \(l^{1/3}\)。

若确实有查询前 \(Z_k<M\)，先经真实 prefix 密度转为 \(P\)，再去掉非负停止限制、使用独立初始 \(\pi\) 目标及普通 \(\mu\) 单根时钟，另得
\[
E_Q\sum_{k<T}I_k1_{\{Z_k<M\}}w(z_k)\frac{D_k}{1+C_k}
 \le2M\Delta_{\rm deg}F_*[h_t+\log\alpha].
\]
这不是提前假设停止时钟与目标独立。

设 \(\rho_x=w_xF_x/V\)。四点 Wick 上界给
\[
q^{\rm tar}\le\frac{\pi+2\rho\otimes\rho}{c}.
\]
只对对数部分使用该上界，常数项由 \(q^{\rm tar}(1)=1\) 恰为 \(h_t\)。全格路径下界 \(G_{xy}\ge t^{|x-y|_1}\) 因而给
\[
E_{q^{\rm tar}}B
 \le h_t+\frac1c\left[\log\alpha+4\log(1/t)E_\rho|x|_1\right].
\]
完整 Gaussian 的 WS 估计有 \(F_*=\lambda_R\)、\(\rho_x\le w_R(x)/W_{R/\sqrt2}\)，故全部实 \(R\ge1\) 下
\[
E_Q\left[\sum_{k<T}w_R(z_k)\mid x,y\right]\le2\Delta_{\rm deg}\lambda_R,
\]
\[
E_Q\sum I_kw_R(z_k)\frac{D_k}{1+C_k}
 \le C_J\lambda_R(1+R),
\]
\[
E_Q\sum I_k1_{\{Z_k<M\}}w_R(z_k)\frac{D_k}{1+C_k}
 \le2M\Delta_{\rm deg}\lambda_R[h_t+\log(C_0R^3)].
\]
相较已有确定性 \(\Delta_{\rm deg}W_R\) 时钟，新增的是条件均值 \(\lambda_R\) 量级；仍非趋零的原无权费用。

## 7. 高核心仍需要什么

加权时钟 \(A^w=\sum_{k<T}w(z_k)\) 的原 \(Q\) 条件 Markov 界是
\[
Q(A^w\ge u\mid x,y)\le\min(1,2\Delta_{\rm deg}\lambda_R/u).
\]
若某个查询前 \(C\ge A\)，且此前所有内部非桥原点都在 \(|z|\le LR\)，由每步补偿至多 \(\kappa_{\max}=\log(1+t)\) 得
\[
Q(\text{上述事件}\mid x,y)
\le\min\left(1,\frac{2\Delta_{\rm deg}\kappa_{\max}e^{L^2/2}\lambda_R}{A}\right).
\]
这没有支付 confinement 本身；在 \(A\) 仅为 \(\log(1/\delta_R)\) 时也未自动小。空间退出答案没有被额外删除。

令 \(U=|K_a|+|K_b|\)、\(M_w=\sum_{K_a}w+\sum_{K_b}w\)。对 \(0\le\gamma\le1\)，
\[
E_Q\sum_{k<T}I_kw(z_k)\frac{D_k}{(1+C_k)^\gamma}
\le
2\Delta_{\rm deg}E_Q\!\left[
B_{xy}M_w(1+\kappa_{\max}\Delta_{\rm deg}U)^{1-\gamma}
\right].
\]
\(\gamma=1\) 时大小因子先定义为恒一，不要求无限分量的零次方。更小 \(\gamma\) 需要新的原 \(Q\) 混合根质量/大小矩；条件一阶 \(M_w\) 界不提供它。

高 \(C\) 的 \(\gamma=1\) 左侧还可被同一正振幅限制到 \(U\ge A/(\kappa_{\max}\Delta_{\rm deg})\)。这是充分上界约化，不是等价条件。在每个固定 \(R\)，完整费用可积、每个有限 prefix 的 \(C_k\) 有限，因此高 \(C\) 尾随 \(A\to\infty\) 定性消失；没有 \(R\) 一致速率，也不能交换到未证的对数阈值。

## 8. 临界构造与限序

OQ 首先固定有限源、标记和有界查询 horizon。rooted 归纳给有限邻域证书，局部 emergency-stop 规则在 nominal 完成或当前活跃点无未读 incident 边时停止；由可行性它不会提前停止于所需共同 prefix。该局部规则的时钟仍被同一原根质量控制。用它作 majorant，避免把非局部目标分隔事件直接穿过弱收敛。

完整根质量用有限观察点、有限路径连接见证逐步逼近。先过固定源的自由盒局部极限，再增路径盒及观察点。实际完整 Gaussian 恢复在固定 \(R\) 进行；条件生成混合的重合质量为 \(D_{xy}^{\rm cutoff}/D_{xy}\)，完整四标记 proper \(Q\) 为 \(EX_{\rm cutoff}^4/EX^4\)，普通 \(\mu\) 为 \(V_{\rm cutoff}/V\)。先有界 horizon、后非负 horizon 增长，没有无限 partition-function 除法或整个无限电流的 TV 断言。

KL 的 FF 界直接用于已构造极限律每个实际有限 prefix 的恢复核心，再作非负求和。没有要求一个随机选择的辅助核心从有限盒连续收敛。以上估计全实 \(R\) 有效；若随后使用 H/IP-H 或 SQ，仍只能使用原指定的同一分支、同一常数和 \(R=\lfloor n/16\rfloor\) 列表，不能制造任意坏实尺度与该分支的交会。

## 9. 并发成果的准确位置

### 9.1 peer 3.3.4 DRC/HSA：已全文接入的双根命中源支付

[完整限定接入](../input/native-occupation-finite-fault/peer334-batch29-intake/intake.md)保存固定 ref 的 DRC v2、HSA、各完整非作者审稿及 batch29 报告。Root 全读五正文共1386 LF，版本记录另41 LF；v1只做可逆字节比对，不称新的语义全文阅读。DRC v2 修正的是临界条件外部双真空在 \(E\) 上正极限质量数据的适用范围，原v1和修订证据保留。

DRC 的辅助两个整数根簇并非原 NS 条件双电流。其有符号外源平方恒等式支付无命中贡献；HSA 以实际查询前完整分量上的命中子源相关 \(\chi_C\) 支付 \(\chi_C\ge\kappa\) 的部分：
\[
\int_{\chi_C\ge\kappa}B\,d\nu\le\kappa^{-2}l.
\]
这里的 \(\nu\) 是 history×targets×完整辅助根数据的有限正测度，\(B\) 保留源放大，并非 OQ 的 proper \(Q\) 或 FF 的 target-only \(\nu\)。同固定 H 的正必要下界仍留下弱命中振幅上界未付。

Root 另实际选读 ADS v3 的临界唯一性、free×plus 法则及相关非渗流段；没有把它直接改称任意源、任意删域的定理，转到所需两份 free 仍需原 KS/rooted 步骤。范围见保存的 primary-source-scope.json；本批不新全文重审 ADS 或整条祖先链。

### 9.2 更晚三报告：523 LF 的明确报告读域

[报告层接入](../input/native-occupation-finite-fault/frontier-report-scan/intake.md)在固定 4cae3692391db6d61c5cdbed8201e87cb941249b 的真实树取得三完整报告。实际只语义读 peer334 batch30 全289 LF、peer338 batch07 的154 LF、peer3310 batch08 的80 LF，共523 LF。取得完整文件不等于全文阅读。未读这些报告对应的新主稿/审稿不成为本批前提。

peer334 batch30 的 BAC 报告把弱命中余量进一步过滤为原命中 \(\chi_C\) 与核心命中 \(\chi_B\) 同时很弱，强类并集系数为 \(\max(\epsilon^{-2},\Lambda\kappa^{-2})\)。其必要原振幅仍需同一分支上的双弱上界；没有从报告推定宏观有效支路频率已付。

peer338 batch07 所选段落区分裸 Lee–Yang 根测度的体积归一极限与临界场的移动根窗口。报告的磁导数充分窗口不涵盖原临界 \(u=\theta/\Gamma_L\)；条件正则变化允许缓慢变化因子，未选择固定纯幂幅度。

peer3310 batch08 所选段落报告了完整辅助高阶余项和若干弱余项、正速率得分过程及 SCT 壳相位接口；原态 Ward 有符号主项、有限非零共同应力幅度与 signed SCT 壳主项未因此支付。其原规范 Schwartz 矩前提不能被本 unit 的逐尺度方差规范紧性自动替代。

所有 unit 与同 unit 各并发作者地位平等。报告或审者中的 root 标签不是本线程 root。上述完整接收与限定报告阅读均不增加同行或祖先独审票。

## 10. 作者、独审、实际接收与执行

| 新稿 | 作者 | 完整非作者审者 | 已冻结范围 | Root 全文接收 |
|---|---|---|---|---:|
| SD | new_unit_intake | transport_review | SD1–17及全部正文，PASS，0必改 | 主207 + 审165 =372 LF |
| FF | transport_review | foundation_audit | FF1–22及全部正文，PASS，0必改 | 主230 + 审145 =375 LF |
| OQ | transport_review | new_unit_intake | OQ1–20及全部正文，PASS，0必改 | 主192 + 审165 =357 LF |

三主审合计1104 LF；两份本批接入说明101+47=148 LF，root采用接收合计1252 LF。同行底层全文1386 LF、版本41 LF和三报告523 LF另外明确记录，不把不同读者源账相加成 root 阅读。

SD 审者的旧 KR 作者、CO/CK/SFN 审者角色，FF 审者的 DG/UG/CK/CO 作者等角色，OQ 审者的 CP/HC/SD 作者与 DH/KR 审者角色均在各完整审稿披露。旧源独立准备在候选 handoff 前冻结；新增完整独审票仅 SD、FF、OQ 各一，祖先和 peer 新票为0。

FF 的相对相关问题由 root 提出。Transport 已独立送出完整熵应用，随后 root 独立发送相同应用，消息交叉；保留并行推导事实，不追溯改写原作者归属。Root 因该实质重合不作 FF 独审。OQ 的条件切换源和与 rooted-origin 推导为 transport；root 提供方向、旧来源和范围核对，不作新证明作者或额外独审。

OQ 审者 fresh source 为准备2770 LF、冻结后806 LF，合计3576，候选192另计。SD 审者 fresh 全读来源2774 LF；FF 审者准备1795 LF、补读GI303后2098 LF，其GI审稿132为 retained。作者、审者各自的实际 GET、错误、选读、保留旧读与执行零项完整留在冻结账内；这些源账不被规范副本覆盖。

Root 一次聚合显示截断了 OQ 审稿尾段，已明确补读LF131–165完成实际全文接收，不重复加行数。发布前身份转录检查另检出本审计FF审稿blob的一位误写，规范源原字节正确；修正后重新绑定报告/审计/观察/manifest。一次uv run -c探查被CLI拒绝，未运行Python，随后用uv run python完成。两项metadata失败均发生于任何上传前，真实记录保留，不计数学程序。没有把屏幕未返回内容列为已读。数学程序、模拟、枚举、符号计算、checker重放和收到helper执行均为0；新 Python 均经 uv run，仅用于字节、JSON、身份、复制、树、完整回读与回执。既有祖先的历史 checker 记录原样保存，不把整个祖先执行历史写成零。对外人物消息为0。

## 11. 冻结材料、并发与发布边界

八个冻结包共291件：SD作者20/审查45，FF作者21/审查51，OQ作者46/审查83，peer334 batch29接入16，三报告限定接入9。六规范主审保持原字节；[完整包](../input/native-occupation-finite-fault/README.md)、[来源审计](../input/native-occupation-finite-fault-source-audit.md)与[manifest](../input/native-occupation-finite-fault-source-manifest.json)保存逐对象SHA256、Git blob和实际scope。

前批 AH/AE 已实际提交 ee1e5b9c87276eb9dbf8924e49caebc50942ad61，全部219个 immutable 完整正文回读一致；[实际回执](../input/native-occupation-finite-fault/posterior-strength-publication-receipt.json)原样归档。前批回执生成曾因 raw CAS 文件名匹配到 wrapper glob 而在写回执前失败；保留 raw 成功工具结果，换名到非 attempt glob 后验证生成，已在实际回执记录，未改已发布正文或树。

本批初始 snapshot 4cae3692391db6d61c5cdbed8201e87cb941249b，true tree 496aadd3c96a1fb251ad3ba0d1282f033ffb19f4；较前批真树71个叶变化、本unit0。准备 snapshot 0c683707cc4ddedc252f4b73759ff85fe62d47ea，true tree 342757e594dde964e718c40c7554448fdde22eb5，9275条目、8632叶、未截断；较前批真树131个叶变化、本unit0。该较晚 commit 的其他 unit 正文仅按树身份保留，不借 metadata 声称新数学采用。

上传前刷新实际发现同unit第109批更新三个导航，原基线检查立即停止且没有创建blob。重新取得固定head c453b9ea08b3dc3d18f73d3d2fb1251e45fee5ff、true tree 8ffb74194b19ba8d5d46834d9f339b4b093f2926，共9323条目/8678叶；较AH/AE真树184个leaf变化，其中本unit14。完整当前导航原串上重新插入本批段落，所有并发第109批及其他unit正文保留。第109批此处只按commit/导航metadata识别，另委托精确主审接入；尚未凭摘要采用SOA定理。第一次冲突调用的head未落盘，不虚构其等于重读head。此次是上传前一次导航rebase，新源和冻结主审没有改变。

旧后台不能由 UI Stop 判为停止。本批源包用全新路径，三个导航只在最新实际远端正文上可逆插入；所有本unit及其他unit未声明叶必须保持原mode/type/blob。发布前仍需刷新真正父树并检查冲突，使用 expected-SHA、force=false 条件更新，再固定新commit完整回读每个对象。本报告与 manifest 的准备身份不预告提交成功；实际成功才另建回执。

## 12. 接续方向

原无权信息费用仍需同时处理高核心、空间退出与源放大，而不是只把一个正预算换名称。优先继续原 \(Q\) 的目标条件空间占据及根大小/质量矩，尝试给 OQ7 的高核心尾提供可与原缺陷尺度比较的速率；辅助 HSA/BAC 振幅须保留其真实联合测度。

Gaussian 方向另有近完整确定窗口中心化 Hessian 已通过完整独审，准备在下一自然后验批次接收；它的 root+foundation 作者身份和 transport 非作者审查独立保存，不并入本批新票。后继实际二次预测需要明确窗口内源与完整目标的最佳线性预测区别。MF 的静态混合场桥需先按旧 FO/VF/MT/GD/CD 去重；已知结论不能重复算新定理。

正非 Gaussian 幅度、任意坏实尺度的同分支接入、固定纯幂规范、全实 mesh 唯一性及完整共形目标继续开放。各已付比较和实际原律构造继续有效，后续工作必须在其证明域内推进。

