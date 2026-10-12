# 有限磁源恢复障碍：非贡献者完整独审

Ising 3.3.7，batch012，2026-10-12 UTC。审查者 thermal_score012。

**结论：PASS。零项必修的数学、适用范围或极限次序修订。** 本票覆盖冻结 v1 的全部十二节、RO1–RO42 和作者交接。所认可的是明确假设 H2+G 下的有限源恢复障碍，以及不需要 H2 的可数网格编码与有限能量精度限制；完整原题仍 OPEN。

本审查者未参与 recovery-obstruction 的候选或证明形成。先冻结自己的 thermal-score 作者包，之后才首次读取本票对象。root 是 RO 的形成贡献者，未被当作本票的非贡献者审者；作者自查和旧 review 的 PASS 标签均没有代替本次重建。

## 1. 冻结身份、读取范围和真正采用的依赖

输入固定 head 为 f6a7a55ef8675b83486f9123b1b1ed530279616f。以下两项按当前原字节重算，与作者冻结身份吻合，CR 均为零：

| 审查对象 | bytes / LF | SHA256 | Git blob SHA1 |
| --- | --- | --- | --- |
| work/recovery-obstruction.md v1 | 32670 / 602 | dcfef3e9944b2c26d2af620de03d4d247f5af26f0a53bc15f1d0110ff59bbc10 | a7580a807418bf1527201e280ba9179c1637d3f7 |
| msg/recovery-obstruction.md | 16226 / 187 | 77a72f4db064604d4cdd983579ed5d35607d8df5f0d85b54c26a19eb24bf531d | 2e07c5fcaa754d99bc5c42d3e5990c258b2d0d64 |

主稿按 LF1–220、221–430、431–602 全文读取，交接 LF1–187 全文读取。审查实际采用且全文读完的旧输入为：

| 输入 | 本次完整读取 | 采用界面 |
| --- | --- | --- |
| linear-screening 主稿及 review | 483 LF、325 LF | LS36 的完整线性最优值，LS39–44 的 strict signed 余量，显式回归核和多项式尾 |
| boundary-screening 主稿及 review | 359 LF、107 LF | BS3/BS4 的原 trace 与 bulk 联合极限；BS24 法向 \(L^2\) 近似；BS29–30 的全部重复标签、绝对系数配对矩界 |
| information-flow 主稿 | 159 LF | IF1–3 的真实无限平面条件乘积；其完整适用性同时由 LS-review 重建 |
| 3.3.2 conditional-boundary-projection-continuity | 264 LF | CP12 的固定正噪声分母与尾处理，CP14 的观察极限次序 |
| 上项完整 root review 与 peer review | 115 LF、176 LF | 固定连续 decoder 修订；不从弱极限直接推出可变 Borel decoder 收敛 |

三个 CP 文件通过只读 GitHub connector 在上述固定 head 全文获取。本次把实际返回的完整 UTF-8 文本重新计算标准 blob，分别等于 6502f046c222f34dda3718408c8605705b318bc5、8194bd713f80324abc4cc8d76b283f2868547da2、38f6cfb57f98f9cbb134b83b75293793b50c2253，均与 connector 返回值一致。完整元数据见本票交接。

没有把 RO 候选记录中提到的 NC 热浴、plane-rank 秩或 CP 的 BL/PS 祖先扩成新前提；本次没有全文重读这些未直接采用的祖先，也不为它们追加审票。回归核与 strict signed 余量按已完整读的 LS 定理包和完整审查采用。没有声称在本票重新审完 DSS、ADS 或历史 MMS 原始长证明。

## 2. 模型、有限源和三个矩阵

RO1–RO4 保持同一个原三维最近邻临界零场无限自由态、固定 \(c>0\)、\(1/2<\Delta<1\)、全部实 \(a\downarrow0\)。H2 是固定规范下全部紧支撑光滑二阶极限，仍为假设。G 另假定全部固定有限 Schwartz bulk 向量的 Gaussian 法则极限，不能从 H2 单独推出。

每个 \(f_j\) 光滑、紧支撑且与平面严格分离。每个固定网格只涉及有限个 bulk 自旋，所以
\[
 r_{a,u}=\frac{e^{u\cdot\mathbf U_a}}{Z_a(u)}
\]

是原状态的正、有界、有限局部磁源 tilt。它改变的是离面外场；最近邻耦合、参考态及规范没有变化。源方向 \(u\) 可以任意带符号。

在同一参考平面律 \(\pi\) 下，条件期望
\[
 \Lambda_{a,u}=E_\mu[r_{a,u}\mid\mathcal B]
\]

确实是其完整平面边缘的 Radon–Nikodym 密度。对平面可测有界测试 \(F\)，两边与 \(F\) 积分都等于 \(E_\mu[r_{a,u}F]\)，这直接证明 RO5；未假定一个未知极限平面试验。

RO6 的 \(V\)、\(C^{\rm ref}\)、\(L\) 都是有限实对称矩阵。\(L\) 是 covariance Hilbert 投影的 Gram，允许奇异。LS 的 strict signed 结论给
\[
 u^{\mathsf T}(C^{\rm ref}-L)u=R_\Delta(f_u)>0
 \quad\text{对每个 }u\ne0.
\]

这里线性独立性恰保证 \(f_u\ne0\)，有限源族的共同紧支撑和正离面距离保持 LS 的全部条件。有限维单位球紧性于是给 \(\lambda_{\min}(R)>0\)。没有从核逐点正性错误推断所有 signed 源严格正。

我也核对了 LS39–44 的实际理由：每个非零切向频率上的余量是连续正速率测度下 Laplace 变换的方差。若方差为零，解析性和无穷处消失使该 Laplace 变换恒零；变换唯一性及切向 Plancherel 排除非零源。该输入不需要 Gaussian bulk 法则。

## 3. RO10–RO12：所有源的指数尾和紧参数统一

固定非负 \(g\ge\sum_j|f_j|\) 后，H2 使 \(E\Phi_a(g)^2\le V_g\) 对全部 \(0<a\le a_0\) 成立。欧氏范数满足
\[
 |f_u|\le\sum_j|u_j||f_j|\le |u|g.
\]

零场的 even-spin correlations 非负，signed 系数的偶矩展开可以先取绝对系数，再使用 BS29–30 的完整配对上界。因此
\[
 E(u\cdot\mathbf U_a)^{2k}
 \le(2k-1)!!(|u|^2V_g)^k.
\]

所有奇矩由整体翻转对称性为零。每个固定网格的有限自旋和有界，故可以先在该网格逐项求和指数级数，得到
\[
 Ee^{s u\cdot\mathbf U_a}
 \le e^{s^2|u|^2V_g/2}.
\]

这重建 RO10；没有把绝对包络方差换成 signed 源自身方差。\(Z_a(u)\ge1\) 是均值零和 Jensen 的直接后果。

条件 Jensen 给
\[
 E_\pi\Lambda_{a,u}^4
 \le E_\mu r_{a,u}^4
 \le Ee^{4u\cdot\mathbf U_a}
 \le e^{8T^2V_g}=K_T,\qquad |u|\le T.
\]

RO11 中指数的 \(8\) 来自 \(4^2/2\)，没有少付归一化或条件四矩。它是实际原源的四矩上界，完全不需要四个独立半空间副本的 Gaussian 极限。

RO12 也不是仅逐参数的形式微分。有限 \(r\) 下，
\[
 e^{b\sum_j|U_{a,j}|}
 \le\sum_{\epsilon\in\{\pm1\}^r}
     e^{b\sum_j\epsilon_jU_{a,j}}
\]

配合 RO10 控制每个固定指数强度及附加的任意固定多项式。因而在 \(|u|\le T\) 上，\(\nabla Z_a(u)\)、\(\nabla\log Z_a(u)\) 有统一有限界，且
\[
 \nabla r_{a,u}
 =r_{a,u}(\mathbf U_a-\nabla\log Z_a(u))
\]

的 \(L^2\) 范数一致有界。沿 \(u,v\) 之间的线段积分，得到 \(\|r_{a,u}-r_{a,v}\|_2\le C_T|u-v|\)。球为凸集，积分路径没有越出控制范围。

对同一网格的平面条件期望以及任意固定观察核作 \(L^2\) 收缩，得到对应 likelihood 的相同 Lipschitz 控制。再由统一二矩和 Cauchy–Schwarz，二阶 Gram 在固定紧参数对上等度连续。固定有限参数网把逐参数极限提升为紧集上一致极限；网只依赖误差精度和参数紧集，不随 \(a\) 无限变化。

## 4. RO13–RO14：真实平面试验只确定到二阶 Gram

IF 的无限平面条件乘积已在本次完整读毕并重建。它先在任意固定平面图样与远外界上使用 signed-background 有限比较，将每个固定局部目标的远边界影响压到临界正边界磁化，再由其消失构造可测半空间核。先替换两侧有限条件核，后平均可能相关的远外界，才得到真实无限态的两侧条件乘积。

所以此处每个固定 \(a\) 的有限源可直接应用该原模型恒等式；不需要同时选择未经估计的外盒 \(N(a)\)。反射性给
\[
 E_\pi[\Lambda_{a,u}\Lambda_{a,v}]
 =\frac{E_\mu e^{u\cdot\mathbf U_a+
                         v\cdot\theta\mathbf U_a}}
        {Z_a(u)Z_a(v)}.
\]

G 的联合有限维收敛和正包络指数统一可积性，使分子趋于
\[
 \exp\{\tfrac12u^{\mathsf T}Vu+\tfrac12v^{\mathsf T}Vv+
                    u^{\mathsf T}C^{\rm ref}v\}.
\]

两项归一化恰消去前两个自方差，得到 RO14 的 \(e^{u^{\mathsf T}C^{\rm ref}v}\)。反射源同样是固定 Schwartz bulk 测试；联合指数尾由 \(g+\theta g\) 包络和二阶 Cauchy–Schwarz 支付。

这只识别二阶 Gram。三页以上的给定平面独立副本不是原三维空间中的两侧，G 没有提供其联合极限。主稿没有推断 lognormal likelihood 的联合分布、全部高阶 Gram 或完整平面 Gaussian shift 试验，范围正确。

## 5. RO17：正 Gaussian 噪声下的高矩投影连续性

CP12 的原命题处理固定有界连续目标；不能直接以其旧句子容许网格依赖的所有 Borel decoder。RO17 的独立扩展是本稿真正需要的步骤。

对一般 \((F_n,X_n)\Rightarrow(F,X)\)、\(\sup E|F_n|^{2+\delta}<\infty\)，固定维数 \(m\) 和固定正 \(\epsilon\)，令
\[
 p_n(y)=E\varphi_\epsilon(y-X_n),\qquad
 b_n(y)=E[F_n\varphi_\epsilon(y-X_n)].
\]

对 \(F_n\) 作连续有界截断后用联合弱收敛，再以一致可积性去截断，证明 \(b_n\) 逐点收敛。\(p_n\) 的逐点收敛直接来自有界连续核。Gaussian 核一阶导数在全空间有界，且 \(\sup E|F_n|<\infty\)，所以两族在紧集等度连续，进而局部一致收敛。

极限 \(p(y)>0\) 处处成立，但只在每个固定紧集有正下界。投影能量为 \(\int b_n^2/p_n\)，紧集内可直接传极限。尾部必须另付：
\[
 \frac{b_n(y)^2}{p_n(y)}
 \le E[F_n^2\varphi_\epsilon(y-X_n)].
\]

积分到 \(|y|>M\)，使用独立噪声表示和 Hölder 得
\[
 \int_{|y|>M}\frac{b_n^2}{p_n}
 \le (E|F_n|^{2+\delta})^{2/(2+\delta)}
       P(|X_n+\epsilon\eta|>M)^{\delta/(2+\delta)}.
\]

联合弱收敛保证 \(X_n\) 紧；固定 Gaussian 卷积保持紧性。因此尾对 \(n\) 一致消失，极限变量由截断继承同一高矩界。先紧集极限、后去 \(M\)，完全证明 RO17。目标可有符号，概率空间可变，所需独立噪声在主稿已写明。

交叉内积可对两个目标的和差极化；其 \(L^{2+\delta}\) 界由三角不等式保持。此论证不能在未经新估计时令 \(\epsilon=\epsilon_n\downarrow0\) 或 \(m=m_n\uparrow\infty\)：导数、紧集分母及尾控制均依赖所固定的观察设置。

## 6. RO18–RO23：最优可变 Borel 恢复风险

BS24 的法向 \(L^2\) 近似在固定平滑参数上先取网格极限，随后去平滑；BS4 因而由 G 支付原 \((\mathbf U_a,\mathbf T_a)\) 的联合 Gaussian 极限。其证明只需全部固定有限 bulk 测试的联合收敛，不额外假定原平面观察代数收敛。

对固定 \(u\)，G 与 RO10 的指数统一可积性给 \(Z_a(u)\to e^{u^{\mathsf T}Vu/2}\)。因此
\[
 (r_{a,u},\mathbf T_a)\Rightarrow
 (e^{u\cdot\mathbf U-u^{\mathsf T}Vu/2},\mathbf T),
\]

且 \(\sup E r_{a,u}^4<\infty\)。这正好满足 RO17 的高矩假设。有限维 Gaussian 条件积分给
\[
 \Gamma_u(Y)
 =\exp\{u^{\mathsf T}B^{\mathsf T}(C+\epsilon^2I)^{-1}Y
                         -\tfrac12u^{\mathsf T}I_{h,\epsilon}u\}.
\]

\(C\) 可以退化，\(\epsilon^2I\) 使显示的唯一逆矩阵严格可逆。对两个参数作 Gaussian 指数积分及 RO17 极化，得到
\[
 E[\Gamma_{a,u}\Gamma_{a,v}]
 \longrightarrow e^{u^{\mathsf T}I_{h,\epsilon}v}.
\]

条件 expectation 的 tower 性在含独立噪声的共同参考空间给
\(\Gamma_{a,u}=E[\Lambda_{a,u}\mid Y_a]\)。它不是不同概率空间上两个无关 posterior 的形式相等。

RO21 可用二次变分直接核对：
\[
 u^{\mathsf T}I_{h,\epsilon}u
 =\sup_b\{2b^{\mathsf T}Bu-b^{\mathsf T}Cb-\epsilon^2|b|^2\}.
\]

去掉非正噪声项并扩大到完整 trace Hilbert 线性空间，其上确界为 \(u^{\mathsf T}Lu\)。所以 \(0\preceq I_{h,\epsilon}\preceq L\)；没有倒置可能奇异的 \(L\)。

最优 Borel decoder 的平方风险，由条件期望的 Hilbert 正交投影恰为
\[
 D_{a,h,\epsilon}(u)
 =E\Lambda_{a,u}^2-E\Gamma_{a,u}^2
 =\chi^2(\pi_{a,u}\Vert\pi)
   -\chi^2(\nu_{a,u}\Vert\nu_{a,0}).
\]

允许每个 \(a,u\) 单独优化全部 Borel \(H\) 是合法的，因为最优值在取极限前已经等于这个能量差。没有把弱收敛直接与全 Borel 下确界交换。两项 Gram 的一致极限于是完整给 RO23，且紧参数一致性由第 3 节实际支付。

## 7. RO27：任意输出核的 TV 截断证明

这是独立于平方损失的必要转移，不能只凭 data processing 的名字断言。对一般二点试验取真实 \(\Lambda=dP_1/dP_0\)，假定 \(E_{P_0}\Lambda^4\le K\)，并取任意有界可测版本
\[
 H=\Lambda\wedge b,\qquad 0\le H\le b.
\]

完成平方得到
\[
 2E_{P_1}H-E_{P_0}H^2-1
 =\chi^2(P_1\Vert P_0)-E_{P_0}(\Lambda-H)^2,
\]

而尾满足 \(E(\Lambda-H)^2\le K/b^2\)。即使 \(P_0\) 有零测集，也只需在那里选任意有界版本，所有后续 TV 估计仍成立。

设任意恢复核 \(\mathsf R\) 的两项 TV 误差至多 \(e\)。约定 \(\|P-Q\|_{\rm TV}=\sup_A|P(A)-Q(A)|\) 时，值域为 \([0,b]\) 的函数积分误差至多 \(be\)，而 \(H^2\) 的误差至多 \(b^2e\)。因此
\[
 2E_{P_1}H-E_{P_0}H^2-1
 \le 2E_{Q_1}\mathsf RH-E_{Q_0}\mathsf R(H^2)-1
                       +(2b+b^2)e.
\]

核内 Jensen 给 \(\mathsf R(H^2)\ge(\mathsf RH)^2\)。记 \(\Gamma=dQ_1/dQ_0\)，再完成平方：
\[
 2E_{Q_1}\mathsf RH-E_{Q_0}(\mathsf RH)^2-1
 =\chi^2(Q_1\Vert Q_0)-E_{Q_0}(\Gamma-\mathsf RH)^2
 \le\chi^2(Q_1\Vert Q_0).
\]

\(Q_1\ll Q_0\) 和有限二矩由正向观察核及条件收缩保证。合并以上三式，对任意核取下确界，正是 RO27 的分母 \(b^2+2b\) 与尾 \(K/b^2\)。

整个证明没有要求 \(Q_0\mathsf R=P_0\)，也没有使用恢复输出 likelihood 的四矩。恢复核可依赖 \(a,u,h,\epsilon\)，可随机化；唯一必须的是同一个核服务两个参数 \(0,u\)。infimum 不必达到，因为不等式先对每个核成立。

## 8. RO29–RO31：紧参数环及观察次序

对 \(\delta\le|u|\le T\)，矩阵序给
\[
 C^{\rm ref}-I_{h,\epsilon}
 =R+(L-I_{h,\epsilon})\succeq R.
\]

所以
\[
 e^{u^{\mathsf T}C^{\rm ref}u}
   -e^{u^{\mathsf T}I_{h,\epsilon}u}
 \ge e^{\delta^2\lambda_*}-1=d_*>0.
\]

四矩常数 \(K_T\) 与这个 \(d_*\) 都不依赖观察设置。选择
\[
 b_*=\max\{1,\sqrt{2K_T/d_*}\}
\]

确保 \(K_T/b_*^2\le d_*/2\)。紧参数一致的 RO23 允许先对环取 infimum，再取全实网格 liminf，代入 RO27 得
\[
 \liminf_{a\downarrow0}\inf_{\delta\le|u|\le T}
 \mathfrak d_{a,h,\epsilon}(u)
 \ge \frac{d_*}{2(b_*^2+2b_*)}=c_*>0.
\]

常数对每个固定有限观察设置相同，但达到接近极限所需的网格阈值可以依赖 \(h,m,\epsilon\)。因此这不是对 \(h_a,m(a),\epsilon(a)\) 的联合一致定理；主稿明确保留了这一差别。

进一步采用 \(h_j^{(R)}=\chi_Rp_{f_j}\)。LS 的多项式尾阶 \(4-2\Delta>2\) 允许选 \(2<m<4-2\Delta\)，从而在 covariance Hilbert 范数去掉 cutoff。只需 \(r\) 个源特定观察即可逼近源族的完整 trace 线性回归。

对每个方向 \(u\)，在上节变分式中试探 \(b=u\)。先 \(\epsilon\downarrow0\)、再 \(R\to\infty\)，试探值趋于 \(u^{\mathsf T}Lu\)。RO21 给相同上界。固定 \(R\) 的去噪极限存在，因为二次型随噪声减小单调且受 \(L\) 控制。有限维极化给矩阵收敛，即使 \(L\) 奇异也无问题。

于是 RO31 按准确次序
\[
 \lim_{R\to\infty}\lim_{\epsilon\downarrow0}
       \lim_{a\downarrow0}D_{a,h^{(R)},\epsilon}(u)
 =e^{u^{\mathsf T}C^{\rm ref}u}-e^{u^{\mathsf T}Lu}
\]

成立，对非零 \(u\) 严格为正。有限维矩阵收敛也使这个后续极限对紧参数环一致。内层始终只用固定紧支撑光滑观察；非 Schwartz 的 \(p_f\) 没有直接冒充原题测试。RO29 的一般观察下界在之后的观察完善下保留，但不能倒置网格与观察的极限。

## 9. RO32–RO35：预给定可数网格的 Baire 编码

这部分无需 H2/G。给定有界开球 \(W\) 和任意预先指定可数网格序列，每个 \(V_n\) 有限。选择在 \(W\) 内严格正、边界外为零且平坦的 \(h_0\)，则 \(h_0e^v\) 对任意 \(v\in C^\infty(\mathbb R^2)\) 仍是同一紧支撑光滑 bump。

对非零 \(d\in\{-1,0,1\}^{V_n}\)，坏关系
\[
 \sum_{z\in V_n}d_zh_0(a_nz)e^{v(a_nz)}=0
\]

的零集由有限点求值连续性为闭。固定一个非零系数点，取只在该点改变值的光滑扰动 \(w\)。沿 \(v+sw\)，仅此项乘 \(e^s\)，其非零系数使关系不能在任何 \(s\) 邻域恒成立。因此坏集无内点；这个一维扰动可以任意小，适用于 Fréchet 拓扑的每个邻域。

完备可度量的 \(C^\infty\) 空间中，全部 \((n,d)\) 只有可数个，Baire 排除所有坏关系。两个自旋配置差除以二正是这种 \(d\)，所以每个网格的有限映射单射。有限像上的逆可取 Borel，故 sigma-field 等式 RO33 是逐配置事实，适用于任何原自旋分布及所有有限源 tilt。

边界点 \(h_0=0\) 已从 \(V_n\) 排除；空窗平凡。这里没有给一个 bump 对不可数全部实网格同时单射，也没有编码整个无限平面。

最小间隔 \(s_n>0\) 后，\(\epsilon_n=s_n/(2n)\) 的最近点 decoder 在 \(|Z|<n\) 时逐配置正确。条件于每个配置的错误概率统一至多 \(P(|Z|\ge n)\)，从而混合任何源参数分布后仍统一。由同一耦合，整个有限窗试验的 TV 恢复误差受相同概率控制，证明 RO34。

\(2^{N_n}\) 个像值位于长度 \(2A_n\) 的区间，排列后相邻间距平均至多 \(2A_n/(2^{N_n}-1)\)，故最小间隔满足 RO35。Riemann 和给 \(A_n\sim ca_n^{-\Delta}\int h\)、\(N_n\sim|W|a_n^{-2}\)。此上界没有声称是实际 \(s_n\) 的下界或平均分布恢复的充分精度。

## 10. RO37–RO42：有限能量、容量及逐位风险

原平面点只有六个最近邻，条件局部场的绝对值至多 \(6\beta_c\)，因此
\[
 p_*=(1+e^{12\beta_c})^{-1}
 \le P(\tau_z=1\mid\text{其他全部自旋})\le1-p_*.
\]

对任何不包含该位的较小条件 sigma-field 再取条件期望，界保持。对任意有限窗逐位使用熵链式法则，每个条件二元熵至少为 \(\mathsf h(p_*)\)，得到 RO38。没有假定窗内位独立。离面 tilt 在平面没有直接磁源，所以同一有限能量界也适用它；主结论实际只需零源。

对随机 decoder，\(\tau\to Y\to\widehat\tau\) 是 Markov 链。给定输出，自旋由错误位唯一确定，所以
\[
 H(\tau\mid\widehat\tau)
 =H((E_z)_z\mid\widehat\tau)
 \le\sum_z\mathsf h(P(E_z=1))
 \le N_a\mathsf h(d_a).
\]

最后只用二元熵在整个 \([0,1]\) 上的凹性；无需预设 \(d_a\le1/2\)。与 RO38 相减，data processing 给 RO39 左界。

右界涉及有限值 \(S_a\) 加正 Gaussian 噪声，其微分熵有限。\(S_a\) 是 \(\tau\) 的确定函数，且噪声独立，故
\[
 I(\tau;Y)=I(S_a;Y)
 =h_{\rm diff}(Y)-\tfrac12\log(2\pi e\eta_a^2).
\]

将 \(Y\) 与同均值、方差 \(v=\operatorname{Var}(S_a)+\eta_a^2\) 的 Gaussian 比较，相对熵非负给
\(h_{\rm diff}(Y)\le\tfrac12\log(2\pi ev)\)；这完整证明所用 Gaussian 通道容量上界，不需要假定 \(S_a\) Gaussian。

确定性采样范围
\[
 |S_a|\le C_ha^{-\Delta},\qquad
 \operatorname{Var}(S_a)\le C_h^2a^{-2\Delta}
\]

只用固定光滑紧支撑 \(h\)，不需 H2。因为 \(N_a\sim |W|a^{-2}\)，当 \(\log_+(1/\eta_a)=o(N_a)\) 时容量上界为 \(o(N_a)\)。若一子列 \(d_a\le p_*-c\)，熵在 \([0,1/2]\) 严格增加使 RO39 左界至少为固定正数乘 \(N_a\)，矛盾。这证明 RO41，包括 \(d_a\) 可在其他网格超过 \(1/2\) 的情形。

若 \(d_a\to0\)，RO39–40 给
\[
 \tfrac12\log(1+C_h^2a^{-2\Delta}/\eta_a^2)
 \ge N_a(\mathsf h(p_*)-o(1)).
\]

解出噪声并除以 \(N_a\)，新增的 \(\Delta\log(1/a)+O(1)\) 是 \(o(N_a)\)，所以 RO42 的必要指数精度系数恰为 \(\mathsf h(p_*)\)，没有遗漏二倍因子。极细编码与这个必要条件相容；后者不是充分恢复条件。

## 11. 新增内容、失败范围和最终处置

RO23 与 RO29 超出旧 LS 的固定连续/多项式响应正交：它们处理实际有限磁源、网格可变的最优 Borel likelihood decoder 和任意反向随机核。增量靠正噪声高矩连续性及单独的 TV 截断证明支付，未靠术语重命名。

RO32–42 则把无噪声固定光滑坐标的精确编码风险，与原最近邻有限能量要求的平均逐位精度分开。前者只取预给定可数网格和有限窗；后者允许全实网格但只给必要噪声下界。两者都没有否定固定正噪声、网格先取极限的 RO29。

恢复一个固定 bulk 源的 likelihood 不要求逐位恢复全部平面窗。因此有限能量熵界不能替代原宏观试验恢复估计。RO29 在 H2+G 下成立，也不意味着已经排除了 G：必须另证主稿 §8 所述原试验恢复性质，才能形成矛盾。

本次审查没有发现需要运行新数学程序的具体剩余风险。**本审查新数学程序 0；旧 checker 重跑 0；模拟 0。** 文件读取和哈希计算均属元数据操作。thermal-score 作者分支先前的一次数学校准独立记账，不计为 RO 的执行。未修改 RO 作者包、其他 unit、旧稿、共享汇总或缓存。

**最终处置：冻结 v1 可采用为经过非贡献者完整重建的条件定理包；零项待修。** H2、固定纯幂的强 \(\mathcal S'\) 全实网格场律和全部 Schwartz 矩、严格非 Gaussian、OS/聚类、分离点光滑性及完整有限像 Möbius/SCT 仍 OPEN。
