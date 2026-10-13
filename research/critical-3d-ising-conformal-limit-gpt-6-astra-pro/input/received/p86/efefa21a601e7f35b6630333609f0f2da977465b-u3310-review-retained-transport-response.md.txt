# 非作者独审：原保留态循环与标量相位的实际接口

日期：2026-10-09 UTC。Ising 3.3.10，第六批。审阅者：/root/spectral_boundary，与主稿作者 /root/retained_transport 不同。  
审阅范围：[retained-transport-response.md](retained-transport-response.md) 全文 RT1–RT32、全部模型/源/支持量词，以及本次补入 RT12、RT15 的 rough odd-mask 来源说明。  
**结论：批准主稿所列已证结论。没有本次发现而尚未修正的数学问题。**

本次独立重建了原态 sub-Gaussian 上界、真实三点块协方差下界、标量差的严格阶、raw 剪切的分离 OS 使用、步长二奇循环的密度比方向和 \(8a^2\) 归一化，以及两缺陷 witness。没有重跑作者的有限 checker，也没有以该 checker 代替临界解析估计。

批准范围不包含统一非零 \(Z_T\)、完整重叠应力相位替换、对角应力的相应 OS 界、Weyl/trace 或原完整共形标度极限。

## 1. 原态来源及星形零电荷的准确常数

已完整读取主稿和 [retained-ward-response.md](retained-ward-response.md)、[其独审](review-retained-ward-response.md)。本次还完整读回 [series-decoration.md](series-decoration.md) §2：该稿的 SD4–SD12 采用原临界自由态的 signed-source Gaussian domination，使用
\[
L=6I-N,\qquad
\mathfrak E(j)=\langle j,L^{-1}j\rangle,\qquad
E e^{t\sigma\cdot j}\le
\exp\!\left[\frac{t^2}{2\beta}\mathfrak E(j)\right].
\]
这是已有、已审输入；本次没有声称重新阅读其全部 FILS/临界态外部来源或重新证明临界唯一性。

对偶子格上有限 \(g\)，直接计算
\[
(Lg_E)(x)=6g_x\quad(x\in E),\qquad
(Lg_E)(y)=-\sum_{x\sim y}g_x\quad(y\in O).
\]
因此
\[
\Pi\!\left(\sigma\cdot\frac{Lg_E}{6}\right)
=\sum_{x\in E}g_x\left(m_x-\frac{H_x}{6}\right).
\]
总电荷为零。每条 NN 边有一个偶端点，故
\[
\langle g_E,Lg_E\rangle=6\sum_{x\in E}g_x^2,\qquad
\mathfrak E(Lg_E/6)=\frac16\|g\|_2^2.
\tag{RRT1}
\]
条件 Jensen 后的指数常数正是
\(t^2\|g\|_2^2/(12\beta)\)，所以 RT3 的方差 proxy 为
\(\|g\|_2^2/(6\beta)\)。未遗漏原 \(1/6\) 系数，也没有把源变成非零电荷再调用未经核对的 torus zero mode。

RT5 的创新是
\(\sum_Eg_x(\sigma_x-m_x)\)。给定 O 后其均值为零、方差为
\(\sum_Eg_x^2(1-m_x^2)\)。条件正交性及原态平移不变性给
\[
\operatorname{Var}(\sigma\cdot j_g)
=\operatorname{Var}r(g)+\bar v\|g\|_2^2.
\]
这只需要正交，不需要独立。有限系数的 \(L^p\) 上界使所有 \(\ell^2\) 系数可在 \(L^p\) 中延拓；主稿没有把该延拓误写成逐配置绝对收敛。

## 2. 108 个 cosets 和真实三点块的下界

审阅者独立核查了这一新增下界的关键量词。

模 \(6\mathbb Z^3\) 有 \(6^3=216\) 个余类，其中偶宇称恰为 108 个。固定一类 \(C\)，在每个被选偶中心 \(x\) 留下三个变量
\[
B_x=\{x+e_1,x+e_2,x+e_3\}.
\]
不同中心的距离至少六，各自点偏移至多一，所以不同 \(B_x\) 间点距大于二。每个原 retained action 的六邻居星直径至多二，因而至多接触一个待更新块。

给定其他全部奇自旋后，有限保留 Gibbs 密度的确因子化成这些块的乘积。这使用准确的 \(\sum_{z\in E}\log 2\cosh(\beta H_z)\) 条件作用量，不是根据普通二点相关或子格间的原 NN 独立性来猜测块独立。每一个 \(r_y\) 也至多涉及一个块，所以所有 \(g_y\)，包括不在所选 coset 的系数，仍被正确纳入条件函数 \(F_x\)。

三个点 \(x+e_1,x+e_2,x+e_3\) 的共同偶邻点只有 \(x\)：前两点的共同邻点是 \(x\) 与 \(x+e_1+e_2\)，后者不邻接第三点。故 \(F_x\) 的顶次三变量 Walsh coefficient 只能来自 \(g_xr_x\)，没有其他 \(g_y\) 可以将它消去。

设三个冻结的负方向邻居之和为 \(A_x\)。逐个三变量符号相加给
\[
\widehat F_x(\{1,2,3\})=g_xc_\beta(A_x),
\]
其中 \(c_\beta\) 正是 RT8 的四点差。对 \(A_x=\pm1\)，
\[
c_\beta(\pm1)
=\frac{\tanh(4\beta)-2\tanh(2\beta)}8
=-\frac{\tanh^3(2\beta)}
{4[1+\tanh^2(2\beta)]}\ne0.
\tag{RRT2}
\]
这一步不能把任意冻结的 \(A_x=\pm3\) 都替换为同一个非零常数；主稿没有这样做，而是保留了一个有正概率的 \(A_x=1\) 事件。

原单自旋条件概率下界 \(p_\beta\) 经条件平均仍适用于给定其他奇自旋的单点条件律。再逐点分解有限事件，可得任意三点模式至少 \(p_\beta^3\)。这同样给冻结事件 \(A_x=1\) 至少一个具体三点模式的概率下界 \(p_\beta^3\)；这些负方向邻居均不属于任何被留下的 \(B_y\)，所以它确实是被条件记录中的事件。

对于任意八点函数 \(F\)，
\[
\begin{split}
\operatorname{Var}_{P}(F)
&=\sum_sP(s)|F(s)-E_PF|^2\\
&\ge p_\beta^3\min_c\sum_s|F(s)-c|^2\\
&\ge8p_\beta^3|\widehat F(\{1,2,3\})|^2.
\end{split}
\tag{RRT3}
\]
weighted mean 与 uniform Walsh mean 不同也不影响第一行的下界。条件独立使各块方差相加；随后对外记录取期望，准确得到
\[
\operatorname{Var}_\nu r(g)
\ge8p_\beta^6\gamma_\beta^2\sum_{x\in C}g_x^2.
\]
每个 coset 都有这条不等式；把 108 条相加再除以 108，得到 RT10 的
\[
\kappa_\beta=\frac{8p_\beta^6\gamma_\beta^2}{108}.
\]
此步骤不需要不同 cosets 相互独立。真实原态的全 signed coefficient 下界成立，随后由 \(L^2\) 截断延拓；复系数用实虚部的方差之和处理。

主稿正确区分：下界只依赖有限能量及原局部规范，上界在本任务中引用原临界自由态的 Gaussian domination。RT10–RT11 没有被当成临界自旋或空间应力谱的质量隙，也不意味着精确有限范围 covariance、CLT 或 Gaussian 法律。

## 3. 原 \(\Psi\)、\(\Phi\) 与线性奇场的准确尺度

把 \(\sum_E H_x f(ax)/6\) 改按奇端点求和，准确得到 RT12。六个邻居的对称平均使括号中常数抵消，一阶 Taylor 项也抵消，剩余为一个 \(O_{\mathcal S}(a^2)\) 采样源。

**本次要求的来源澄清已补入并读回。** 乘上 \(\mathbf1_O\) 后的整格源不是 uniformly smooth。SD11–SD12 本来就明确允许任意 rough source envelope。若
\[
|j_x|\le A(1+|ax|)^{-N},
\]
则 \(\|j\|_1=O(Aa^{-3})\)、\(\|j\|_2^2=O(A^2a^{-3})\)，SD6 取 \(\varepsilon=a\) 给
\(\mathfrak E(j)=O(A^2a^{-5})\)。奇子格 mask 不增加这两个界。

因此 RT12 的曲率源取 \(A=O(a^2)\)，其全部固定 \(L^p\) 代价为 \(O(|b|a^{-1/2})\)。主项由 RT4 给
\(O(|b|a^{-3/2})\)。对 \(\Phi-\Xi\)，将同一个条件投影去掉便得到 \(\sigma\cdot j_g\)，上界不变。RT13 的两个差均成立，无需 \(M\)。

对非零 Schwartz \(f\)，偶子格 Riemann 和给
\[
\sum_Ef(ax)^2\sim\frac12a^{-3}\int f^2.
\]
RT10 的正下界与曲率误差的 reverse triangle inequality 因而给 RT14。后者比主项小一个完整 \(a\) 因子，不会在全实网格极限中取消下界。它只说明实际误差的阶，没有证明误差的尺度极限。

同一 rough envelope 以 \(A=O(|b|)\) 用于 \(2b\mathbf1_Og\)，证明 RT15。将 RT16 的差拆为
\[
[\Psi(g)-\Xi(g)]e^{i\Psi(f)}
+\Xi(g)[e^{i\Psi(f)}-e^{i\Xi(f)}]
\]
后，第一项用 \(L^1\)，第二项用两个 \(L^2\)，得到
\[
O(|b|a^{-3/2}+b^2a^{-4}).
\]
任意 retained multiplier \(H\) 只需 \(|H|\le1\)；重叠源和非独立性均不会改变该估计。目标纯幂下分别为
\(a^{3/2-\Delta}\) 和 \(a^{2-2\Delta}\)，整个所需窗口消失。

全部固定多项式矩传递继续以 \(M\) 为前提；它不由 RT13 的小差本身产生。

## 4. Raw 剪切相位替换使用的是原 OS 空间

主稿 RT17 只取原 \(Q^0\) 的非对角分量，且说明完整张量收缩的因子二已吸收进 profile。审阅者已阅读其已审原剪切来源及 ST 的第三法向 body proof：前两个法向有 Dirichlet bound，第三法向有固定 smooth positive-gap body 的 \(O(a^{-1})\) 平方 OS 预算。

把物理平面 \(c\) 取整为格点 site plane \(x_l=n_a\) 时，偏移只有 \(O(a)\)。固定 gap 保证原 stress 的全部端点仍在负侧，\(\Psi\) 中 \(m_x\) 的 NN collar 仍在正侧；平移后的 smooth source family 有共同支撑、共同 gap 和所有所需导数界，所以原 body estimate 的常数统一。由同一个 OS 空间的有限项 triangle inequality 得 RT18。

本批另一分支的 [shear-spectral-boundary.md](shear-spectral-boundary.md) 给更广的全 profile Dirichlet 接口，但 RT18 不依赖这一新稿；其旧输入已经充分。没有引入循环证明。

\(\widehat S=\Pi S\)，而 \(H[e^{i\Psi}-e^{i\Xi}]\) 是 O-measurable，所以
\[
\nu[\widehat S H(e^{i\Psi}-e^{i\Xi})]
=\mu[S H(e^{i\Psi}-e^{i\Xi})].
\]
这只使用 conditional expectation，完全不需要 \(\Pi\) 与反射交换或在 OS 范数中收缩。

该正侧相位差连同 \(H\) 是原 \(\mu\) 的正半空间外态。原反射不变性与普通 Cauchy–Schwarz 给
\[
\|Y\|_{\rm OS}^2\le\|Y\|_2^2,\qquad
\|H(e^{i\Psi}-e^{i\Xi})\|_2
\le\|\Psi-\Xi\|_2.
\]
与负侧 raw stress 的 \(O(a^{-1/2})\) OS 范数相乘，准确得到
\(O(|b|a^{-2})=O(a^{1-\Delta})\)。任意正侧有界记录可由正侧柱函数在 \(L^2\) 中逼近；原 RP 和 OS 完成允许这一外态范围。

RT19 因而不需要 \(M\)，也没有假定新保留场已经满足连续 OS 公理。多项式版本中，相位差替换为固定乘积差，telescoping 与 \(M\) 通过足够高的固定 moments 给同阶 \(L^2\) 外态差；这个条件没有被省略。

该论证不能用于一般重叠源、任意两侧记录 \(H\)、对角 \(E_g\) 分量，或把普通 \(O(a^{-3/2})\) raw norm 当作 OS norm。主稿在结论和失败范围中都保留了这些界限。

## 5. 步长二奇循环的几何、密度比与 \(8a^2\)

对固定 \(i,j\)，四个 core 点始终在同一奇 coset modulo \(2\mathbb Z^3\)。所有奇 anchors 的和覆盖四个奇 cosets；没有用奇宇称平移把保留记录当成原全格系统。

四个 core 点各有六个偶邻居。相邻两 core 点沿一个坐标相距二，恰共享其中点；共有四个这样的中点，其他 pair 不共享偶邻点。因此受影响偶星数为
\[
4\cdot6-4=20.
\]
审阅者还独立按第三方向层号核查了完整奇 halo 数：在垂直该 square 的第 \(\pm2\) 层各有四个点，第 \(\pm1\) 层各有十二个点，第零层有十二个 even-even 平面坐标点及九个 odd-odd 点，所以总数
\[
2\cdot4+2\cdot12+(12+9)=53.
\tag{RRT4}
\]
这里是普通相对坐标奇偶，不改变整体 O 的固定宇称。

若 \(P\) 将旧 \(\omega_{p_k}\) 移到 \(p_{k+1}\)，其 pushforward 密度是
\(\nu(P^{-1}\omega)/\nu(\omega)\)。所以 RT20 中 \(\Delta^+\) 正确使用 \(H(P^{-1}\omega)\)，而 RT21 的右侧是 \(F(P\omega)\)。负号版本准确相反。有限 core 外部条件律足以证明全部换元，不涉及无穷配分函数。

每个 core 自旋值最多改二，每个值进入六个 \(H_z\)，所以
\[
\sum_z|H_z(P^{\mp1}\omega)-H_z(\omega)|
\le6\cdot4\cdot2=48.
\]
\(\log 2\cosh(\beta H)\) 对 \(H\) 的 Lipschitz 常数为 \(\beta\)，故
\(|\Delta^\pm|\le48\beta\)。完整密度比始终被保留，没有偷换成其对数差。

审阅者直接重建了步长二矩阵。一个 core 自旋在正反循环的线性 source 差，按包含该点的四个 squares 合并后，产生
\[
(A_h^Of)(u)
=\sum_{\ell=i,j}
[J_\ell(u)f(u+2e_\ell)-J_\ell(u-2e_\ell)f(u-2e_\ell)].
\]
其行和是步长二离散 divergence，准确为零；矩阵反对称。故 RT24 与 \(\Xi=2b\sum_O\sigma f\) 的因子二相符。

为核查连续首项，在物理点 \(z=au\)：
\[
J_i(u)=2a\,\partial_jh(z+ae_i)+O(a^3),\qquad
J_j(u)=-2a\,\partial_i h(z+ae_j)+O(a^3).
\]
正反 \(i\) 项给
\(4a^2(\partial_i\partial_jh)f
+8a^2(\partial_jh)\partial_i f\)；
\(j\) 项给相反的 mixed-derivative contact 和
\(-8a^2(\partial_i h)\partial_jf\)。
前者相消，合计 \(8a^2v_h\cdot\nabla f\)。中心对称使剩余是 \(O_{\mathcal S}(a^4)\)，除以 \(8a^2\) 后得到 RT25 的 \(O_{\mathcal S}(a^2)\)。分母不是原步长一的 \(2a^2\)。

## 6. 特征碰撞、全固定阶和原两色循环桥

正反奇循环都保持四个原奇自旋的总和。因此线性 \(\Xi\) 的单循环变化恰为 RT26，且每个差为 \(O(|b|a)\)。先用准确 RT21 换元，再展开外部实特征相位：
\[
|e^{it}-1-it|\le t^2/2.
\]
\(O(a^{-3})\) 个 active squares、\(a^{-2}\) prefactor 和每循环
\(O(b^2a^2)\) 二阶余项合计 \(O(b^2a^{-3})\)。这给 RT27；此时所有密度变化已由准确换元承担，不能另添一个未估计的 tilted-law 常数。

RT25 的 \(a^2\) source difference 用 rough SD12 支付为
\(O(|b|a^{-1/2})\)，得到 RT28。任意其他记录 \(H\) 若带入循环，必须计算其有限差分；主稿正确没有把 RT16 的任意 \(H\) 范围外推至此。

在 \(M\) 下，有限乘积展开的任意至少二腿碰撞，因
\(|b|a\le1\) 均由 \(O(b^2a^{-3})\) 支付；剩余 \(\Xi\) moments 已由 RT13 从原场继承。首腿 source 差在 \(M\) 下成本为 \(O(a^2)\)。这证明 RT29，未对线性奇场强加不必要的 Gaussian contact convention，也未删除 RW 原场 hierarchy 已有的 deterministic contractions。

最后用 RW25 的原确定因子 \(e^{q/2}\)、其 \(\gamma_a\) 误差，接 RT16 和 RT28，即得 RT30 所列全部项：
\[
\gamma_a+|b|a^{-3/2}+b^2a^{-4}
+|b|a^{-1/2}+b^2a^{-3}.
\]
每项在 \(b=c a^{3-\Delta}\)、\(1/2<\Delta<1\) 时消失。相等的是原两色循环与原奇循环在这些标量特征响应中的输运，不是两个微观得分逐配置相等，也没有给其与同一 raw stress 的 \(Z_T\) 匹配。

## 7. 两缺陷 witness 的符号和概率范围

负点在移动前相距二，恰共享一个偶中心：十个单负星 \(H=4\) 加一个双负星 \(H=2\)。移动后负点相距四，不共享偶邻点，共十二个单负星。减去相同的全正背景，准确得到
\[
\Delta\Psi/b
=2\tanh(4\beta)-\tanh(2\beta)-\tanh(6\beta).
\]
令 \(t=\tanh(2\beta)\)，二倍/三倍角公式给
\[
\Delta\Psi/b=
\frac{4t^3(1-t^2)}{(1+t^2)(1+3t^2)}>0
\quad(0<\beta<\infty).
\tag{RRT5}
\]
原 \(\Xi\) 的 flat source 则严格守恒。涉及的记录完全包含在 RRT4 的 53 点 halo 内；该模式事件的概率至少 \(p_\beta^{53}\)。因此真实 \(L^2\) lower bound 是
\(|b|d_\beta p_\beta^{53/2}\)，没有漏掉平方根或误用临界采样概率。

固定 smooth plateau 在所有受影响位置等于一即可；小网格下可以做到。此例确实排除 \(\Psi\) 每循环一律 \(O(|b|a)\) 的保守源假设，直接按该假设展开会漏掉 \(b^2a^{-5}\) 的粗碰撞尺度。但它不排除宏观 signed cancellations、\(Z_T\) 匹配或最终 Ward 消失；主稿没有这样外推。

## 8. 最终修订、证据与批准边界

本次唯一要求补入的文字是 RT12、RT15 的 odd-mask 源范围：主稿已明确引用 SD11–SD12 的 arbitrary rough envelope，指出 indicator 不增加 \(\ell^1/\ell^2\) bounds，并给 SD6 的 \(\varepsilon=a\) 能量尺度。审阅者已读回修改；公式、常数和实质结论无需改变。

已读取作者的新 finite-check JSON，确认它记录一次有理数 PASS 及明确有限范围；本次没有重跑，也没有将其视为临界证据。以上下界、反射、归一化和 mesh powers 均由解析重建核实。未采用主稿筛查但未使用的 peer cubic-cumulant/posterior 结论。

批准 RT1–RT32 在当前原模型及其明确条件下成立。它新增了真实保留记录的标量替换、严格误差阶、可分离 shear 相位界和准确的奇循环输运。未关闭统一非零应力幅度、一般重叠和对角 stress 处理、迹/Weyl、SCT connecting region、纯幂矩 \(M\) 或原题全实网格非 Gaussian 共形标度极限。

