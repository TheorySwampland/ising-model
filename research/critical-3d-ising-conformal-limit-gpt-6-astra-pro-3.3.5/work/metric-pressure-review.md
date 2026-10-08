# MT 独审：真实实倾斜、局部接触压强与完整记录的范围

2026-10-08，第十五批。非作者审查者：native_witness。被审作者：spectral_coercivity。

**结论：PASS，按本文列明的范围。** 完整重构 MT1–MT42 后，未发现剩余数学错误。
MT8–MT34 的新链条确实在原三维临界无限自由态的真实归一化倾斜下成立：
任意边界的弱多体局部核比较支付未知的全局实权，继而给接触方差自平均、
条件 Gaussian 压强差、全部奇记录的 TV 收敛及完整配置的非零 KL/TV 极限。
原应力或预测源的统一 Laplace 有界性没有由此得到。

审查发现并要求修复了两处证明措辞：把 RR 的统一有界性等价误写为已经同时有界；
把互补子集的线性系数和绝对值相同误写为最终 Walsh 系数绝对值相同。
作者已分别修正，公式和其他证明字节未动。当前 PASS 绑定下列最终对象，
而不是最早冻结版本。

| 被审文件 | LF 行数 | bytes | Git blob |
| --- | ---: | ---: | --- |
| [metric-pressure-response.md](metric-pressure-response.md) | 548 | 22892 | fcfc1420c0bf9fe2a6a4f53d795db6b4a767b267 |
| [metric-pressure-source.json](../input/metric-pressure-source.json) | 402 | 25548 | 027a11cd4b48d77f994702759ad349a625e5d67f |

主稿 SHA256 为 77e46b5e481e3b5e92136136ba123e7a8d55abbbdffcc22913b6df784f96c960；
作者来源记录 SHA256 为 10dd780db2a5fcace76fbfcbb61cbdfe687e2ef6d63d273c26467404235f55c8。
旧冻结、逐句修正、读取范围、独立计算及本审稿身份另见
[独审来源记录](../input/metric-pressure-review-source.json)。
这些新文件是本批工作树对象，不把它们冒充已存在于基线 ref。

## 1. 读取范围与外部输入

完整读取最初主稿 548 行及来源记录，重构全部 MT 编号；
随后读取最终来源记录全部 402 行，并对最终主稿作两次唯一文本逆替换。
先精确恢复中间 blob 67dc211e9385e345e3d4637964ef87f96eb7b412，
再恢复最初 blob 11f35233e205f2feafd92eeb4a12be534bf87188。
因此最终对象的数学内容由完整初读和逐字节差异核对共同覆盖。

本审查重新全文读取本单元 RR 主稿 633 行及 RR 完整独审 296 行，
并重新推导用于 MT 的真实奇偶条件公式、同参数压强比较、
预测修正的一致范数误差及六邻居 Walsh 展开。
SS 主稿只读取 1–110 行，核对完整 SS2 陈述。
MT36 保持为采用该继承静态输入后的条件推论；
SS 的 HQ/DR/EL 来源链没有在本次重新全审。
本审查没有采用作者列为方法筛查的 defect、slab、ST 或 BR 结论，
也没有将未重新读取的那些全文或作者计算冒称为独立核查。

公开数学输入重新打开 Aizenman–Duminil-Copin–Sidoravicius 的原论文
[arXiv:1311.1937v3](https://arxiv.org/pdf/1311.1937v3)：
读取模型约定、Theorem 1.2 及其 remarks、Corollaries 1.4–1.5，
完整 §3.3 和 Appendix B Proposition B.1 的陈述与证明。
该来源支持原最近邻三维模型临界 plus 磁化为零及 Gibbs 唯一性。
Remark ii 关于亚临界 susceptibility 发散的陈述只用于 MT38–40 的范围检验。
没有重新证明随机流核心 Theorem 1.2、原始红外界或 susceptibility 的更早文献；
没有采用未知的临界磁化衰减速率。读取的是工具解析 PDF 文本，未声称视觉逐页核对。

全部继承仓库对象固定到
472fd74f18c1200ea51e901e61199aec39289567，
对应完整 tree 4b884762874c62a115904d4c975912eaa01b67a3。
程序校验实际本地内容的 Git blob 与该 tree 一致。
没有读取 AGENTS2，也没有修改其他 unit 或导航文件。

## 2. MT1–MT5：原变量、无限条件化与全 Schwartz 系数

令 \(\mu\) 为原临界零场、单位最近邻无限自由态。
无迹 \(u\ne0\)、实 Schwartz \(h\ne0\) 固定，\(N\ge1\) 始终允许为实数。
边系数沿无向边只计一次：
\[
 b_{N,\{x,x+e_i\}}=\tfrac12N^{-3/2}u_i
 [h(x/N)+h((x+e_i)/N)].
\]
固定 N 的系数绝对可和。平移求和给
\(\sum_e b_{N,e}=N^{-3/2}(\sum_i u_i)\sum_xh(x/N)=0\)。
原态立方对称使每条最近邻边的均值相同，故 F 中心化。
不能在无穷盒中凭形式相消；这里绝对可和已经保证换序。

给定全体奇自旋，偶自旋独立是原 DLR 的精确结论：
任取有限偶点集 A，A 内没有边；其条件核在给定全部其余自旋时是独立 Bernoulli，
而该核只依赖奇自旋。再条件到 \(\mathcal O\)，得到全部有限维积 law，
从而确定无限积条件 law。这个论证没有假定某种无限棋盘条件化的额外唯一性。

因此 \(M=\mu(F\mid\mathcal O)\)、\(I=F-M\)、
\(V=\mu(I^2\mid\mathcal O)\) 正是 MT2 的量。
以 \(\ell(z)=\log\cosh z\)，\(\ell''=\operatorname{sech}^2\in[0,1]\)，
\(\ell'''\) 在实轴上一致有界，逐点二阶展开得到
\[
 0\le K_N(\lambda)\le\tfrac12\lambda^2\sum_xB_{N,x}^2,\qquad
 |K_N(\lambda)-\lambda^2V_N/2|
 \le C|\lambda|^3\sum_x|B_{N,x}|^3.
 \tag{MTR1}
\]
全 Schwartz 系数给最大项 \(O(N^{-3/2})\)、平方和 \(O(1)\)、
立方绝对和 \(O(N^{-3/2})\)。
先截断可和源，再用逐配置一致收敛即可传到 MT3；
这里不需要原 F 或 M 在 N 上的统一指数矩。

RR 的准确结论是原 F 与 M 的同参数正负 Laplace **有界性等价**。
MTR1 使相应两个 log 的差有统一上下界，不能把这个等价读成已证有界。
主稿第 71 行的修正是必要的范围修复。

## 3. MT8–MT12：任意边界、多体势与外部可测量

取整数 \(a\ge0\)、\(S\subset\Lambda_a\)、\(\|f\|_\infty\le B\)。
先讨论未扰动的有限盒 \(\Lambda_R+x\)。
用共同的单调热浴随机数，可以同时耦合 plus、minus、
任意固定外边界 \(\tau\) 及原 \(\mu\) 的外边界混合：
后两种配置均在前两种之间。
原 \(\mu\) 的外边界可先抽取并冻结；取有限热浴链的平稳耦合即可。

在 \(z\in S+x\) 处，极端自旋不同的概率为
\[
 \frac{\gamma^+(\sigma_z)-\gamma^-(\sigma_z)}2
 =\gamma^+(\sigma_z)
 \le m_c(R-a).
 \tag{MTR2}
\]
最后一步把以 z 为中心的半径 \(R-a\) 盒放入大盒，使用 plus 域单调性。
两个中间配置只要在 S 不同，极端配置也在 S 某点不同。
union bound 给 S 边缘 TV 上界 \(|S|m_c(R-a)\)，
故一般有界 f 的期望误差至多 \(2B|S|m_c(R-a)\)。
f 无须单调；这个常数没有漏算一般函数的 TV 到期望转换。

现在给原规格加入任意实有限范围多体势，令
\[
 \delta=\sup_z\sum_{A\ni z}\|\Psi_A\|_\infty.
\]
固定边界后，有限盒核涉及**所有与盒相交**的势，
而非只计支撑完全位于盒内的势：
\[
 \|U_\Lambda^\tau\|_\infty
 \le\sum_{A\cap\Lambda\ne\varnothing}\|\Psi_A\|_\infty
 \le\sum_{z\in\Lambda}\sum_{A\ni z}\|\Psi_A\|_\infty
 \le|\Lambda|\delta.
 \tag{MTR3}
\]
沿 \(sU_\Lambda^\tau\) 插值的导数是
\(\operatorname{Cov}_{\gamma_s}(f,U_\Lambda^\tau)\)，
绝对值至多 \(2B|\Lambda|\delta\)。
所以 MT8 的两个误差确实相加；全过程不要求扰动后的规格铁磁或可单调耦合。
允许有边耦合稍高于 \(\beta_c\)，也允许 signed 多体项。

对扰动态的真实外部 law 积分，再用 DLR，即得 MT10。
若 g 依赖整个盒外而 \(\|g\|_\infty\le B'\)，则
\[
 \operatorname{Cov}_\nu(f_x,g)
 =\nu[(f_x-\mu f)g]-(\nu f_x-\mu f)\nu g.
\]
第一项先条件到盒外、第二项用 MT10；
两项合计至多 \(4BB'[|S|m_c(R-a)+|\Lambda_R|\delta]\)。
因此 MT11 的 g 确实可为完整外记录的任意有界函数，
无需其支撑或可用状态数有界。

对 \(\sum_xw_{N,x}v_x\)，假设
\(\|w_N\|_1\le C\)、\(\|w_N\|_\infty\le CN^{-3}\)。
距离至多 \(R+a\) 的配对总绝对权至多
\[
 C(R+a)^3\|w_N\|_\infty\|w_N\|_1,
\]
其余配对使用 MT11 和 \(\|w_N\|_1^2\)。
这重构 MT12。允许 signed 权，也允许仅在偶子格取和。
固定 R 后令扰动强度趋零，最后令 R 增长，或选择 \(R^3\delta\to0\)，
是该引理的正确量词；它没有提供任意增长块的临界统一混合率。

## 4. MT13–MT19：未知实权下重新证明 V 自平均

对每个固定 N，\(F_N,M_N\) 都是有界的原配置函数。
所以任意固定实 \(t,\lambda\) 定义的
\[
 \nu_N^{t,\lambda}
 =\frac{e^{tM_N+\lambda I_N}}{\mu e^{tM_N+\lambda I_N}}\mu
\]
是真实概率 law。分母可以随 N 很大，仍不妨碍这一定义。
全局可和指数分解
\[
 tM+\lambda I=\lambda F+(t-\lambda)M
 \tag{MTR4}
\]
提供实际局部势：F 为边势，M 为六个奇邻居上的 star 势。
每点只参加固定数目的 star，且单 star 范数
不超过其六个边系数绝对值之和。
由此在每个参数紧集上，
\(\delta_N^{t,\lambda}\le C_TN^{-3/2}\)。
在有限盒内条件化整个原密度，所有盒外常数约掉，
得到的正是含跨盒 star 的新 DLR 核；未知总配分函数不进入核比较。

这一步尤其没有把 M 所在的真实奇边缘变成另一个原 pair 模型。
新核比较施于完整原配置，之后才使用 O 可测的 V。

带权 Schwartz Taylor 估计对全部实 N 给
\[
 B_{N,x}=N^{-3/2}h(x/N)U_x
 +O(N^{-5/2}(1+|x|/N)^{-8}).
\]
平方后的总误差是 \(O(N^{-1})\)，仍为逐配置一致范数误差。
故 V 由实权 \(w_{N,x}=N^{-3}h(x/N)^2\,1_{\{x\in\mathcal E\}}\)
和固定局部 \(v_x=(1-m_x^2)U_x^2\) 构成，
加一个 \(O(N^{-1})\) 误差。
偶子格的余体积为二，实尺度 Riemann 和给
\(\sum_xw_{N,x}=\|h\|_2^2/2+O(N^{-1})\)。

在真实 \(\nu_N^{t,\lambda}\) 下分别应用 MT10 和 MT12，得到其均值和方差。
令
\[
 a_N(R)=m_c(R-1)+R^3N^{-3/2}+(R/N)^3.
\]
当 \(a_N(R)\le1\)，偏差和标准差合并为
\[
 \nu_N^{t,\lambda}|V_N-\chi|
 \le C_T[N^{-1}+\sqrt{a_N(R)}].
 \tag{MTR5}
\]
当 \(a_N(R)>1\)，V 的确定一致上界给同一形式的粗界。
这解释 MT18 为什么无需额外小参数假设，也确实在所有固定参数紧集内一致。
\(R=\lfloor N^{1/4}\rfloor\) 在充分大 N 时有效；
不用任何未知 \(m_c\) 速率，也不把全部实 N 改成整数子序列。
同一个均值和方差估计，或利用有界性及 L1 收敛，给真实倾斜下 L2 收敛。

严格正的幅度也核对无误。取 \(s_*=\operatorname{sech}^2(6\beta_c)\)。
先逐配置用 \(1-m_0^2\ge s_*\)，再给定全部偶自旋；
六个奇邻居相互独立，各条件方差至少 \(s_*\)。
于是
\[
 \mu U_0^2\ge
 \mu\operatorname{Var}(U_0\mid\hbox{全部偶自旋})
 \ge2s_*|u|^2,\qquad
 \chi=\tfrac12\mu v_0\|h\|_2^2
 \ge s_*^2|u|^2\|h\|_2^2>0.
 \tag{MTR6}
\]
两个方向邻居及偶密度 \(1/2\) 的因子均正确。
这是原条件创新的接触幅度；它没有识别重整化连续应力的非零幅度。

## 5. MT20–MT28：压强差、真实条件创新与指数 UI

在 \(\nu_N^{t,0}\) 下，给定 O 的偶点核仍为原核。
因此
\[
 \Delta_N(t,\lambda)
 =\log\nu_N^{t,0}e^{K_N(\lambda)}.
 \tag{MTR7}
\]
K、V 具有参数紧集上一致的确定界，而 MT18 现在已在这个真实 law 下成立。
指数在所需有界区间上 Lipschitz，给
\[
 \nu_N^{t,0}e^{K_N(\lambda)}
 =e^{\lambda^2\chi/2}
 +O_T(\epsilon_N(R)+N^{-3/2}).
\]
左边至少为一，故取 log 不引入小分母。
这完整重构 MT21；取 \(\lambda=t\) 得 MT22。
两个原 log 可以同时发散，该证明只识别它们的有限差。

RR 的 \(\|M-M^0\|_\infty\le C_hN^{-1/2}\) 直接给
\[
 |\log\mu e^{tM}-\log\mu e^{tM^0}|
 \le |t|\|M-M^0\|_\infty.
\]
所以 MT23 可传到真实二次加四次源，无需其统一 Laplace 界。
仍须保留 RR50 带负公共系数的四次部分。

一般真实 \(\nu_N^{t,\lambda}\) 中，偶点条件场精确为
\(\beta_cH_x+\lambda B_{N,x}\)。
J、W 是从这个核得到的条件均值和方差；
对 \(\tanh\) 及 \(\operatorname{sech}^2\) 作一次带余项展开，
再用 \(\sum|B|^3=O(N^{-3/2})\)，给 MT25。
由真实倾斜下 V 的 L2 收敛，
J 趋于 \(\lambda\chi\) 于 L2，W 的均值趋于 \(\chi\)。
全方差公式因此给 MT26，所控变量确为 I。

给定 O 的实矩母函数满足精确等式
\[
 \nu_N^{t,\lambda}(e^{sI_N}\mid\mathcal O)
 =\exp[K_N(\lambda+s)-K_N(\lambda)].
 \tag{MTR8}
\]
利用 K 的展开，右边在真实倾斜下 L1 趋于
\(e^{\chi(\lambda s+s^2/2)}\)，且有确定上界。
乘任意 O 可测 \(|A_N|\le1\) 后的误差仍至多该 L1 误差。
所以 MT27 的一致性确实允许 A 依赖全部奇记录并随 N 改变；
它不以 M 的紧性或极限为前提。

对任意固定 \(a>0\)，
\[
 e^{a|I|}\le e^{aI}+e^{-aI},
\]
而 MTR8 和 \(0\le K(\lambda)\le C\lambda^2\)
给这些绝对指数矩在每个参数紧集内统一有界。
这同时提供 I 的紧性、稍大参数处的 UI 及任意固定多项式矩 UI。
实矩母函数极限唯一确定 \(\mathcal N(\lambda\chi,\chi)\)，得到 MT28 和全部固定阶矩。
没有对未知 M 的矩母函数实施解析延拓或求导。

## 6. MT29–MT34：全部奇记录 TV 与完整配置 TV

设 \(P=\nu_N^{t,t}\)、\(Q=\nu_N^{t,0}\)。
完整密度 \(L=dP/dQ=e^{tI-\Delta_N(t,t)}\) 精确成立。
在 Q 下条件到 O：
\[
 \frac{d(P|_{\mathcal O})}{d(Q|_{\mathcal O})}
 =Q(L\mid\mathcal O)
 =e^{K_N(t)-\Delta_N(t,t)}.
 \tag{MTR9}
\]
K、\(\Delta\) 在此统一有界；
MT18、21 使最后的密度在 \(Q|_{\mathcal O}\) 下 L1 趋于一。
因此 MT30 是**完整**奇子格边缘的 TV 收敛，
不只是有限个坐标的弱收敛。
关键是对整个 O 的精确密度和 L1 估计，
不能只从 I 的 Gaussian 弱收敛推导这项结论。

对每个固定实 p，直接积分原密度得
\[
 QL^p
 =e^{\Delta_N(t,pt)-p\Delta_N(t,t)}
 \longrightarrow e^{(p^2-p)t^2\chi/2}.
 \tag{MTR10}
\]
负 p 也合法，因为固定 N 时源有界且所有真实密度严格正。
这不是在改变基准 law 后遗漏一个归一化常数。

由 Q 的精确条件消去 \(QI=0\)，
\[
 D(Q\|P)=\Delta_N(t,t).
\]
由 MT26 在 P 下的均值，
\[
 D(P\|Q)=tPI-\Delta_N(t,t).
\]
两者均趋于 \(t^2\chi/2\)；取 p=1/2 给 Hellinger affinity。
这些结果使用精确密度与实际 I 的均值，
并没有对 MT22 的极限压强作任何形式微分。

在 Q 下 \(I\Rightarrow Z\sim\mathcal N(0,\chi)\)，
所以 \(L\Rightarrow e^{tZ-t^2\chi/2}\)。
MTR10 的 p=2 给 \(\sup_NQL^2<\infty\)，
从而 \(|L-1|\) 一致可积：
\[
 \|P-Q\|_{\rm TV}
 =\tfrac12Q|L-1|
 \longrightarrow
 \tfrac12\mathbb E|e^{tZ-t^2\chi/2}-1|
 =2\Phi_{\rm std}(|t|\sqrt\chi/2)-1.
 \tag{MTR11}
\]
最后积分可在事件 \(tZ>t^2\chi/2\) 上作指数倾斜直接计算。
对于固定非零 t，极限严格正。
完整奇边缘的 TV 消失与完整配置 TV 非零相容：
完整密度保留了被条件化的偶点创新。
这两项均比较 P 与 Q，没有比较其中任一个与原 \(\mu\) 的完整 TV。

## 7. MT35–MT40：剩余方差与原模型内的失败机制

原态中 I 对 O 可测量正交，故 MT35 精确。
采用完整已陈述的 SS2 后，MT36 是普通非负方差的相减极限；
该条件使用范围没有溢出到 MT8–34。

真实 P 中条件全方差给
\[
 \operatorname{Var}_P F
 =PW_N(t)+\operatorname{Var}_P(M_N+J_N(t)).
 \tag{MTR12}
\]
即使 \(J_N(t)\to t\chi\) 于 L2，
也只能估计
\[
 |\operatorname{Cov}_P(M_N,J_N(t))|
 \le\sqrt{\operatorname{Var}_P M_N}\,
       \|J_N(t)-t\chi\|_{L^2(P)}.
\]
第一因子目前没有统一预算，乘积未必趋零。
主稿明确保留它是正确的；不能以已有的局部自平均重写全部 tilted variance。
也不能对仅已证的均匀实压强差极限直接求两次导数。

MT38–40 使用同一个原临界 \(\mu\)，改变的只是测试源：
\[
 X_N=N^{-3/2}\sum_x f(x/N)\sigma_x,\qquad
 f\ge0,\quad f\in C_c^\infty,\quad f>0\ \hbox{在原点邻域}.
\]
其局部势强度仍为 \(O(N^{-3/2})\)，因此上述弱局部稳定性适用。
另一方面，公开已知的亚临界 susceptibility 发散，
结合临界两点函数对 \(\beta\) 的铁磁单调性，给原临界 susceptibility 无穷。
在 f 有正下界的内盒选 \(cN^3\) 个 x，
再使 \(|z|_\infty\le c'N\) 保证 x 与 x+z 同在该正区域，
每个系数积至少 \(cN^{-3}\)。
非负两点相关于是给 MT39，其体积因子正确。
由原态翻号对称和 \(\cosh y\ge1+y^2/2\)，MT40 随即成立。

这是真实原模型内对“弱局部稳定性蕴含完整源压强界”的反例。
源是线性磁化，不能当作无迹应力指数尾目标的反例。

## 8. MT41–MT42：精确系数预算与第二处修正

记 \(A=\tanh(2\beta)\)、\(B=\tanh(4\beta)\)，
RR50 的两个公共乘子为
\[
 \alpha=(2A+B)/8,\qquad \gamma=(B-2A)/8.
\]
\(B=2A/(1+A^2)\le2A\)，故
\(\alpha+|\gamma|=A/2\)。
当 \(\sum_jc_j=0\) 时，互补的四元和二元子集满足
\[
 \left|\sum_{j\in J}c_j\right|
 =\left|\sum_{j\notin J}c_j\right|.
\]
相等的是这两个线性和的绝对值；乘上不同公共乘子后，
最终 Walsh 系数绝对值一般不相同。
因此所有二次和四次系数的绝对和恰为
\[
 \mathcal W_\beta(c)
 =\tfrac12A\sum_{i<j}|c_i+c_j|.
 \tag{MTR13}
\]
例如独立有理校准取 \(\beta=\log3/2\)，
\(\alpha=66/205\)、\(\gamma=-16/205\)，直接显示原措辞有误，
但 MTR13 与 MT41 公式正确。

对零和且 \(\|c\|_1=1\) 的向量，正负质量各为 \(1/2\)。
按正负质量配对，可把任意这种向量分解为
\(\pm(e_i-e_j)/2\) 的凸组合。
凸函数 \(\sum_{i<j}|c_i+c_j|\) 在每个该极点取值四，
所以其上界为四且锐；一般范数由齐次性处理。
若 \(c=(u_1,u_1,u_2,u_2,u_3,u_3)\)，
同组配对贡献 \(2\sum_i|u_i|\)，
跨组配对贡献 \(4\sum_{i<j}|u_i+u_j|=4\sum_i|u_i|\)。
相加给 MT42。

这一有限 star 的范数改进不能照同一条件公式迭代到下一层：
真实奇边缘已带有所有消去 star 的多体相互作用。
本审查没有以某个数值 \(\beta_c\) 推断原模型的可迭代收缩。

## 9. 独立有限计算与实际执行记录

审查者另写脚本，从自由 \(3\times2\times2\) 立方格诱导图的全部
4096 原自旋配置直接计算 Gibbs 权，温度取 \(\beta=\log3/2\)，
原权正比于 \(3^{\text{相同端点边数}}\)。
图有 12 个顶点、20 条边、64 个完整奇记录。
采用 signed 有理边源；这个非立方有限盒没有被假称满足无限原态的应力中心化。
没有读取、导入或复用作者的 cube 校准脚本或其计算表。

实际执行命令为
“uv run --offline python batch15_metric_pressure_review_check.py”，结果 PASS。
脚本和结果的完整路径及哈希绑定在独审来源记录。

| 独立校准部分 | 实际范围 | 结论 |
| --- | --- | --- |
| 有理条件与方差塔 | 64 奇纤维的直接均值/方差、4096 I 分解、1 全方差塔，共 4225 条 | 全部精确相等 |
| 六自旋 Walsh | 4 个零和系数模式，各 64 个直接 Walsh 系数，共 256 条；另 8 条范数检查 | 全部有理相等 |
| 真实混合倾斜 | 5 组 signed \((t,\lambda)\)，每组全部 64 奇纤维 | K、J、W 及 640 个条件实 mgf 检查通过 |
| 跨盒 DLR 核 | 两个相邻点为盒，1024 个完整外记录、2 组 signed 参数 | 2048 核比较通过，包含中心在盒外而奇邻居支撑跨盒的 star |
| 完整与奇边缘似然 | 两个正负 t；完整密度、128 奇密度、8 个实 p 矩、双向 KL、真实倾斜方差塔 | 全部通过 |

浮点阶段最大绝对误差 \(1.1102230246251565\times10^{-15}\)，阈值 \(2\times10^{-11}\)。
指数、对数和双曲函数阶段不是认证区间运算。
本校准没有数值代入 \(\beta_c\)，没有计算临界 \(\chi,\kappa,q_\infty\)，
也没有把有限图检查当作 DLR 引理、自平均、UI 或无限极限的证明。
其用途是独立检查条件化方向、跨盒势计数、归一化常数和有限系数。

## 10. 最终判定与接续边界

| 编号 | 独审判定及使用边界 |
| --- | --- |
| MT1–MT5 | PASS；原条件 law、全 Schwartz 可和系数、全部实 N |
| MT6–MT12 | PASS；原临界零磁化为已发表输入，弱 signed 多体核比较独立成立 |
| MT13–MT19 | PASS；真实完整倾斜下 V 自平均及严格正条件接触幅度 |
| MT20–MT28 | PASS；固定实参数紧集上的压强差与条件创新 law；不控制 M 的压强 |
| MT29–MT34 | PASS；完整奇记录 TV 与完整配置 KL/TV，似然 UI 已支付 |
| MT35–MT37 | PASS；MT36 条件采用 SS2，真实倾斜交叉项保留 |
| MT38–MT40 | PASS；原模型的线性磁化源范围检验，不是否定应力目标 |
| MT41–MT42 | PASS；修正互补系数和措辞后，有限单 star 范数恒等式与锐上界 |

下一实质缺口仍是原 \(M_N^0\) 的两个符号实压强预算，
或 MT37 剩余真实预测方差沿所需参数路径的累计控制。
本批没有证明原 Gram residual 指数 UI、非可和相对恢复、\(q_\infty=0\)，
没有得到原磁化的非高斯正见证、重整化应力张量、完整 Ward 恒等式或共形全标度极限。
当前成果可接续为原真实倾斜的一层条件 Gaussian 接触识别，
无需等待或代入这些尚未获得的大尺度结论。
