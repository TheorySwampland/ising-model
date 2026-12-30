# 第 33 批 AMT：实际单源事件转移与反射补偿的唯一完整独审

Unit **Ising 3.3.10**。Reviewer：**/root**。日期：2026-10-12 UTC。**结论：scoped PASS，无数学 R1。** 本票绑定下面的完整初冻，覆盖 Sections 1–7、AMT1–32、两个有限/无限适用范围、条件重叠推论及全部未编号论证。作者是 **/root/native_response_continuation**；本票是一个完整非贡献者审查。原始三维非高斯共形标度极限问题仍为 **OPEN**。

## 1. 初冻身份、成立结论和独立性

被审 [AMT 主稿](../work/actual-mark-event-transfer.md) 为 **36,442 UTF-8 B / 370 LF**，Git blob **aae636b72982fdfb21d3e4ffb48ba03fe90986ae**，SHA256 **28beb6e12db2e18c3ed234ad7a129712d9330cb15836315e4c6ec9852508582b**。我核验了它与 scratch `actual-mark-event-transfer-initial-freeze.md` 完全同字节，实际全文读了 LF1–130、131–255、256–370，没有未补齐的截断段。审查期间没有改动主稿。

通过范围包括：实际物理折叠的完整几何 lift 上，从同时 q/t 双源实验到 q 单源实验的事件概率下界；在明确未证明的 H2 与混合平方因子化假设下，全部实数 mesh 的慢平滑正交叠事件及其单源投影；以及一个合法有限最近邻诱导图上的逐簇净响应负号反例。后两者的量词不同，未混为原无限模型或原场极限的反例。

我提出研究问题、接收作者的来源/主张概要并要求冻结完整候选，未提供 AMT 推导、补洞、修正或候选文本。审查不对身份盲目，但我不是本稿形成贡献者。以往 ORM 作者、MCD 审查者、RWM 共同作者等角色只属于那些对象。RWM32 及其初冻后扩展不是 AMT 前提，作者也没有参与它们；本票不增加任何旧对象的审票。

## 2. 实际来源读取和证据边界

我另全文读了候选 source JSON **497 LF**（1–250、251–497）及 initial-freeze JSON **77 LF**。前者为 **22,040 B**，blob `22a28023c0725c0ada35578761bec1c8d6570a5c`，SHA256 `677255ccad172b5248b32f90839d1262e0bf18f66c574c3e2440d5f41e68f7fb`；后者为 **3,652 B**，blob `d2a5cc2bf99b9fec38f5b78ca53e8befe80c42d7`，SHA256 `bf8907f830e2a8bd50fc77a149866873c379ed560414878d400a0559ac9c694e`。这些记录和哈希用于身份/来源，不代替证明。

下列 3.3.7 直接来源均由我通过 GitHub plugin 在不可变 commit **c436a282bd67687ab5ae9d507c321c206772d59b** 重新取得，工具报告的 blob 与本地原字节 hash 相符。主稿第 7 节及 source JSON 保留完整 SHA256；这里准确记录我自己的本次阅读，而非复用作者的阅读声明。

| 来源 | 字节 / LF；Git blob | 本 reviewer 实际读取与采用 |
| --- | --- | --- |
| [AMJ][AMJ] | 35,348 / 392；`9ff3f54b0a4d94c39cd212bdf6eaec25899aa234` | 全文 1–140、141–280、281–392；实际同时 lift、归一化四标记极限、H2/因子化、慢平滑及能量边界。 |
| [AMJ 完整审票][AMJR] | 47,587 / 228；`d1743e4f5cc37bdee86c5acb5e255821d1d2c4a9` | 全文 1–120、121–228；其审票是有归属的 AMJ 来源事实，不是 AMT 票。 |
| [CC][CC] | 32,822 / 475；`0f31bc91afb452a16bf23c863f7caef3dbb7d0ac` | 1–180；完整所需 partition log-supermodularity、allocation FKG、偶单项式 domain order 和固定 cylinder passage；未称新全篇审计。 |
| [FPO][FPO] | 17,466 / 241；`8ec41c4143ed843ff67edec48c243e3d3f9c810a` | 1–75；完整正源 FPO6 证明，未采用一般有符号协方差 order，未新读后部反例。 |
| [MIO][MIO] | 29,990 / 379；`42c26b53e10d47258a852008b3836532f2900898` | 1–127、271–379；单源/同时律、完整簇与非恒定边缘权重。没有读 128–270 的独立 overlap 证明，未采用其额外点态 envelope。 |
| [FCS][FCS] | 37,217 / 422；`b27882ccca618b9bbcddd89154c21323a71d9fd4` | 全文 1–140、141–280、281–422；中段工具省略的部分另实际读 175–230 补齐。完整 exterior、rung 补偿和 selector 限制。 |
| [FSC][FSC] | 22,279 / 232；`c5144a3e973a41a3ca59ea42ceac1e444940565d` | 全文 1–120、121–232；实际折叠 sector kernels、有限分量与条件公平颜色、例外集和极限范围。 |

为独立核对用到的**物理非负源四阶 Wick 上界**，我还在固定 commit **070dcdf05c3784093e896738009e50a0c6670f56** 新取并核验 Defect 的原始 [WI][WI] 和 [SEP][SEP]。WI 原字节为 **17,165 B / 305 LF**，blob `8adf595f9eb316e9908855e0260afdfddfed08c1`，SHA256 `7b5ba93b5eca62cfcf38e7c35c34d876277e7de94e107fab28d1a7bae787ad3c`；实际全文读 1–155、156–305。SEP 原字节为 **11,241 B / 303 LF**，blob `4b31d0e121b4678328a042b8ca4518afc62bb4b0`，SHA256 `2a3c6eef0db2f492692cfa6b7361482433ebbaad7b013b422488c223f8add4f5`；实际读 1–180，包含所需有限群正性、保持 Gibbs normalizers 的 clock 比较和 replica law，未称后 181–303 已读。SEP 的原 CR 字节保留在 hash 中。

这是 reviewer 新做的有界原始证明核验，不回填成 AMT 作者的新阅读，也不升级为对 WI/SEP 全部结论或其审票的新独审。没有声称重新全文审查外部经典 primary papers、ADS、FE 或所有来源祖先；FSC 明示的临界唯一性/有限能量背景保留其原有来源层级。

仅用于检查未付目标的本 unit 来源为：ORM **22,312 B / 255 LF**，blob `70a39d1e8d71c65b0d6f69ce7b51ae5dd2b0264c`，SHA256 `a8404386f5d1f804ff9109b7127d15e8171f5320bf6a4f4ee0e3e59228bd5137`；本次新读 1–75、185–241，历史完整阅读/作者角色保留。NCO **37,756 B / 462 LF**，blob `bf5f42cc22f1237ab6aac4946ca192d583b8768f`，SHA256 `ee094d5b955af7ef037787af04105dec6678c8c0a32b78ce7e283c4fd2cc677a`；本次新读 1–71、307–372，历史全文阅读保留。二者不是 AMT 事件不等式或有限反例的数学前件。

## 3. AMT3–8：实际完整 lift 与三个归一化常数

对每个固定有限非负源，正权支持至少两个点。物理折叠是 \(q=(\sigma-\theta\sigma)/2\)、\(r=(\sigma+\theta\sigma)/2\)，不是额外的随机染色模型。\(D\) 是 q-active set；完整几何 \(\omega=(D,\eta^q,\eta^t)\) 的底律是 \(\rho(dD)\varphi_D^q\varphi_{D^c\cup P}^t\)。q sector 的半空间边为 \(2\beta\)；t sector 的半空间/半空间至平面边为 \(2\beta\)，平面内部边为 \(\beta\) 且只计一次。该耦合表由原物理配分式得到，不把 t law 换成仅半空间的普通 FK。

采用 FSC 实际 sector completion 后，条件于完整几何，各有限 FK 分量拥有独立公平颜色，两个 sector 的颜色也条件独立。固定有限源只与有限多个正质量分量相交；源质量始终是同一 \(w\)。所以
\[
E(Q^2\mid\omega)=M_q=\sum_CW_C^2,\quad
E(R^2\mid\omega)=M_t=\sum_TW_T^2,\quad
E(Q^2R^2\mid\omega)=M_qM_t.
\]
它们分别在 \(W_*^2,W_*^2,W_*^4\) 内，令 \(z_q=EQ^2\)、\(z_t=ER^2\)、\(Z=EQ^2R^2\)。三个数有限且严格正：指定两个正权源点分别 q-active/t-active 的有限物理自旋模式有正概率，并可指定避免源抵消的符号。这也是要求至少两个正权点的原因；单点时 \(q_xr_x=0\)，不能使用 \(Z^{-1}\)。

完整 lift 的密度分别为 \(W_C^2\mathbf1_{E_C}/z_q\) 和 \(W_C^2W_T^2\mathbf1_{E_C\cap E_T}/Z\)，相对底律及可数分量标记。不同 \(E_C\) 并不互斥；归一化使用的是总质量平方和，而不是把分量事件当成分割。Tonelli 给两个概率律的总质量一。求和掉 T 后，对 q 单源完整几何/标记律的准确密度是
\[
X=\frac{z_q M_t}{Z}
 =\frac{M_t}{(1-\delta)z_t},\qquad
\delta=1-\frac{Z}{z_qz_t}.
\]
这一步既没有把双源 q marginal 识别成单源律，也没有保留一个错误的独立 t-law。\(X\) 可能为零，因此不宣称反方向的绝对连续性。

## 4. AMT9–13：opposite allocation order 与密度二阶矩

先在反射对称有限 free induced 图证明。CC 的分配权是准确的
\(Z_q(D)Z_t(D^c\cup P)/Z_\Lambda\)。域的配分函数 log-supermodularity 包括每个孤立自旋的因子 2；对补域作同一格运算后仍成立，故该实际 \(D\) law 满足 FKG。不能从未归一化的两个权重直接声称 independent allocation。

\(A(D)=E(Q^2\mid D)\ge0\) 随 D 增大。对 \(m=1,2\)，\(B_m(D)=E(R^{2m}\mid D)\ge0\) 随 D 增大而减小：展开得到正系数的 t-sector 偶自旋单项式；增加 t-domain 及其正边时 GKS 保证单调。重复 physical labels 合并为偶/奇次数不会破坏此论证，源点 inactive 时其项直接零。两个 sector 条件独立，opposite FKG 因而给
\[
E(Q^2R^{2m})\le E(Q^2)E(R^{2m}),\qquad m=1,2.
\]
这不是声称所有有符号 q/t observables 都有同样 order。固定有限源下各式为有界物理自旋多项式，沿原共同 free exhaustion 逐项过极限即可；没有构造任意预先指定无限 D 的额外极限。\(m=1\) 连同 \(Z>0\) 给准确的 \(0\le\delta<1\)。

条件公平颜色给 \(M_t^2\le E(R^4\mid\omega)\)。乘非负 \(M_q=E(Q^2\mid\omega)\)，利用 sector 条件独立，再用 \(m=2\) 的 FKG 界：
\[
E_{\mathbb B}M_qM_t^2
 \le E Q^2R^4
 \le z_q E R^4
 \le3z_qz_t^2.
\]
最后一步只对 \(R=\frac12\sum_xw_x(\sigma_x+\sigma_{\theta x})\) 使用**非负物理源**四阶 Wick 上界；从未对有符号物理源 Q 使用它。为核对该输入，我在原 WI/SEP 中重构了有限 \((\mathbb Z_4)^V\) replica 的正 character 比较：\(\theta\pm\phi\) 的正确 parity-matched lift 给平方和正性，指数展开保留 \(Z_JZ_\kappa\)，不遗漏归一化。WI 的 labeled pairing 递推在四阶 \(m=2\) 时系数 \(c_2=1\)，较低 remainder 为零，直接得到 \(W_J-G_J\ge0\)，重复标签合法。对非负源展开并取固定-source free limit 得上述 \(3(ER^2)^2\)。未将高阶 Wick remainder 误称单个高阶 cumulant。

由单源密度定义，\(E_qX=1\)，且
\[
E_qX^2=\frac{z_q}{Z^2}E_{\mathbb B}M_qM_t^2
 \le\frac{3}{(1-\delta)^2}.
\]
这支付完整几何上非恒定 reweighting 的二阶成本，不依赖 W_* 的大小，也不需要先取任何 mesh 极限。有限对称 free induced 图在任意固定 \(\beta>0\) 也满足该部分证明。

## 5. AMT14–15：可测投影、事件和软测试

对任意双源 Borel 事件 E，\(B_E\) 是在同一几何中存在一个正质量完整 t 分量 T 使 \((\omega,C,T)\in E\) 的 q-record 事件。有限分量构成可数集合，每个分量存在事件及固定 T 的截面都可测；故这是可数并而非无法控制的一般投影，可测性成立。零质量 T 不进入存在量词。

在每个 \((\omega,C)\) 上对 T 的双源质量求和，受 \(X\mathbf1_{B_E}\) 控制；Cauchy–Schwarz 给
\[
P_{qt}(E)\le E_q[X\mathbf1_{B_E}]
 \le\frac{\sqrt3}{1-\delta}\sqrt{P_q(B_E)},
\quad
P_q(B_E)\ge\frac{(1-\delta)^2}{3}P_{qt}(E)^2.
\]
所有量都在正确完整 lift 上。对 \(0\le h\le1\)，以 \(h^2\le h\) 得相应软测试版本。E 为空、概率零或 \(X=0\) 时不等式仍合法；不需要除以零事件概率。

\(B_E\) 通常依赖完整 \(\omega\)，并非只依赖 C。故这条转移不保持“仅条件于 C”时 FCS 的原外部 Gibbs law；不能随后无代价地条件化 \(B_E\) 或选择 T 而丢弃 likelihood。主稿明确保留该限制。

## 6. AMT16–21：四标记矩、正确幂和 L2 对角近似

该部分另外假设同一固定 \(c>0\)、\(1/2<\Delta<3/4\) 的 H2 在所有实数 mesh 对每个实 compact smooth test 成立，且 \(\delta_a\to0\)。这里的 \(\delta_a\) 是混合 q/t 平方 deficit，不是 ordinary fourth deficit、matching 量或 ORM response。Gaussian bulk 假设 G 仅是 AMJ 给出的一个足够条件；本票不把 G、H2 或固定纯幂归一化说成已证。

固定非零 \(f\ge0\)、\(K=\operatorname{supp}f\Subset\{u_1>0\}\)。各被标记完整分量的**源支持部分** \(\nu_{a,C}\)、\(\nu_{a,T}\) 是 K 上概率测度；不是断言整个 FK 几何在 K 中，也不给平面顶点源质量。AMJ 的 (2,2) Borel moment-measure 极限，在原归一化下为 \(k_-\otimes k_+\)，
\[
z_\pm=\tfrac12[Q(f,f)\pm Q(f,\theta f)],\quad
k_\pm(u,v)=\frac{f(u)f(v)}{2z_\pm}
(|u-v|^{-2\Delta}\pm|u-\theta v|^{-2\Delta}).
\]
\(z_->0\) 来自同侧点的严格反射距离差，有限性来自 \(2\Delta<3\)。H2 已含归一化常数 c，不能在 \(z_\pm\) 再乘 \(c^2\)。\(\int k_\pm=1\)，收缩第二坐标给第一强度 \(m_\pm\)；所得跨 sector 第一强度乘积不等于整个联合几何 law 独立。

对每个固定 \(\epsilon>0\)，光滑有界 \(\phi_\epsilon\) 与其平方对应有界连续两/四坐标测试。因此实际 \(Y_{a,\epsilon}\) 的一、二阶矩有 AMT20 的全部实数 mesh 极限，未直接在弱极限上取奇异对角。K 紧且与平面有正距离，反射核有界；局部奇异平方可积恰由 \(4\Delta<3\) 支付，故 \(k_\pm\in L^2(\mathbb R^6)\)。对 K 的有限体积用 Cauchy–Schwarz 得 \(m_\pm\in L^2\)。零延拓后的近似恒等在这些 L2 空间中强收敛，给
\[
\ell=\int m_-m_+>0,\quad b_0=\iint k_-k_+<\infty.
\]
\(m_+\ge(z_-/z_+)m_-\) 和 \(\int m_-=1\) 给 \(\ell\ge z_-/(z_+|K|)>0\)。有限随机变量的 \(EY^2\ge(EY)^2\) 先取固定 \(\epsilon\) mesh 极限、再取 \(\epsilon\downarrow0\)，得 \(b_0\ge\ell^2>0\)。没有用到 MIO 的额外点态 envelope，也没有假定极限几何唯一。

## 7. AMT22–23：慢尺度、全部实数 mesh 与常数 48

对固定 \(\epsilon_n\downarrow0\)，AMT20 的两个全实数极限各给一个全区间阈值；取更小共同 \(a_n\)，使两个误差均不超过 \(1/n\)、\(a_n<a_{n-1}/2\)（从第二项起），且 \(a_n\le\epsilon_n/[n(1+R_\phi)]\)。源至少两个正权点也可并入该阈值。定义 \(\epsilon(a)=\epsilon_n\) 于 \((a_{n+1},a_n]\)，每个足够小实 a 都被覆盖，且该 a 位于其固定 \(\epsilon_n\) 的有效区间。这不是 mesh 子列抽取。

由此 \(\epsilon(a)\to0\)、\(\epsilon(a)/a\to\infty\)、两个实际矩分别趋于 \(\ell,b_0\)。非负 Y 满足
\[
P(Y\ge\ell/2)\ge\frac{[(EY-\ell/2)_+]^2}{EY^2},
\]
其中分母最终严格正。于是双源 liminf 至少 \(\ell^2/(4b_0)\)。对每个 mesh 先用已证事件转移，再用 \(\delta_a\to0\) 得
\[
\liminf_{a\downarrow0}P_{q,a}(B_a)
\ge\frac13\left(\frac{\ell^2}{4b_0}\right)^2
=\frac{\ell^4}{48b_0^2}>0.
\]
liminf、平方和正收敛系数的结合方向正确。这是实际 q 单源几何中存在同几何 t 完整分量的重叠事件，不是独立 t 抽样，也不移除事件条件化的源偏置。

在固定 mesh，q/t 源支持点互斥且相隔至少 a；\(\epsilon<a/R_\phi\) 时实际 Y 恒零。所证 schedule 与此一致。弱极限或 \(\delta_a\to0\) 没有提供移动核所需的速度：四标记误差带 \(\epsilon^{-6}\)，一阶带 \(\epsilon^{-3}\)，还需各 pair-intensity 的收敛率。因此不推出给定幂尺度、任意中间尺度或最近邻接触正概率。

## 8. AMT24–28：合法十顶点图和严格负净响应

我直接逐坐标重建了诱导图。平面点为 \(i=(0,0,0)\)、\(j=(0,1,1)\)；正半边为 \(u=(1,0,0)\)、\(y=(1,1,0)\)、\(v=(1,1,1)\)、\(c=(2,1,0)\)，再加入四个反射点。最近邻诱导边恰为两条四边路径 \(i-u-y-v-j\) 及其反射，以及叶边 \(y-c\)、\(\theta y-\theta c\)。i、j 不相邻，没有额外 chord；共十顶点、十边。这是原最近邻 lattice 的合法有限反射对称 free induced domain。

对标记 q 分量 \(C=\{c\}\)，FCS 的外部 law 删除两个叶点并在 \(y,\theta y\) 间加入强度 \(\beta\) 的 ferromagnetic rung，因为 \(h_C(y)=\beta\)。原 free Ising 中每个叶点求和仅贡献 \(2\cosh\beta\)，它们不改变剩余八环边缘。因此对 \(W=(\sigma_i+\sigma_j)^2\)，原图与未补偿删除图的期望相同，准确地有 \(d_W(C)=0\)。

消去八环中四个二度点得到四条有效边，强度 \(\kappa=\operatorname{arctanh}(\tanh^2\beta)>0\)。其能量为 \(\kappa(\sigma_i+\sigma_j)(\sigma_y+\sigma_{\theta y})+h\sigma_y\sigma_{\theta y}\)。平面同号/异号时，对 y 和反射 y 求和分别为
\[
A_h=2e^h\cosh(4\kappa)+2e^{-h},\quad
B_h=2e^h+2e^{-h}.
\]
平面同号和异号各有两个配置，因此其二点函数不是未经归一化的差，而是
\[
G_h=\frac{A_h-B_h}{A_h+B_h}
=\frac{\chi-1}{\chi+1+2e^{-2h}},\qquad
\chi=\cosh(4\kappa)>1.
\]
对每个 \(\beta>0\)，\(G_h\) 随 h 严格增加，且 \(W=2+2\sigma_i\sigma_j\)。所以 \(c_W(C)=2(G_\beta-G_0)>0\)，净贡献 \(d_W(C)-c_W(C)<0\)。该解析结论对原 \(\beta_c\) 自动适用，无需数值估计它。

标记事件也不是零概率的图形幻想。取 \(w_c=w_y=1\)，指定除 \(\theta c\) 外所有物理自旋为正，而 \(\theta c\) 为负；则 c 是唯一 q-active 点，y 是 t-active，C 必为完整 q 单点。把 y 的两条 eligible t-sector incident 边闭合即可使 \(T=\{y\}\)。固定有限物理模式与有限正耦合 FK coin 事件都有正概率；二者源质量正。因此该事件在实际双源 lift 和 C 在单源 lift 下都有正概率。C 与 T 甚至相邻，但不能把这升级成宏观 source family 的最近邻概率下界。

作者报告曾对这十点图在三组有限 \(\beta\) 作浮点枚举 sanity check；我没有运行或阅读该程序/输出，也不以它为通过依据。上面的完整图重建、精确配分和严格符号推导是独立数学核验。没有声称这是完整 \(\mathbb Z^3\) 原状态、AMJ 固定尺度族、平均净响应或原题的反例。

## 9. AMT29–32：正确外部 law 与两个未付桥梁

FCS 对仅按 C 条件化的实际 q 源 law 给准确外部 Gibbs measure：删去 \(C\cup\theta C\)，每条 crossing 原物理边贡献其规定的正反射 rung。对非负平面平方观测，rung interpolation 的每项 covariance 由 GKS 非负，所以 compensation \(c_W(C)\ge0\)。实际混合量是 \(E_{\pi_q}[d_W(C)-c_W(C)]\)，不是删除损失单独的平均，更不能改成双源 law、独立 marked law 或对 \(B_a\) 条件化后仍相同的 exterior。

AMT30 所需正 liminf 保持为显式未证明条件。有限反例排除了普遍的逐 C 非负证明，未排除特定原无限 source family 的平均量正性。事件转移已解决概率 reweighting 的一个部分，未为这份平均 signed net contribution 提供正下界。

与原 native current 路线比较时，ORM 的 \(0\le1-A_R-I_R/V_R\le2u/k(0)\) 和 NCO 的容量 Laplace 上界方向正确。原 ordinary Gaussian mark 权为 \(w_aw_bG(a-b)/V_R\)，对象是完整 odd-current component；AMT 是 compact 半空间源的 q-sector FK，pair weight 带 \([G(a-b)-G(a-\theta b)]/(2z_q)\)。它们的源、归一化、分量和外部图均不同。因此 AMT32 的 \(I_R/V_R\ge c_0P_q(B_a)-o(1)\) 保持为**待证明的比较**，不能从存在重叠推出。

AMJ 连续交叠能量控制的范围为 \(s<3-4\Delta<1\)。它不能直接提供 ordinary walk 所需的 1-capacity，更不能提供匹配 fractional probe 的 \(2\Delta>1\) 能量控制。高阶能量的期望发散也不推出能量几乎处处发散、capacity 为零或 Hausdorff 维数上界。主稿没有作这些反推。

## 10. 假设、量词与例外情形总核对

| 项目 | 本票准确接受的范围 |
| --- | --- |
| AMT-A 源与体积 | 固定有限非负源，正权支持至少二点；原临界无限状态采用所述 FSC completion。有限对称 free induced 图也成立，任意固定 \(\beta>0\)。 |
| \(\delta\) 与绝对连续性 | \(0\le\delta<1\)，且密度可能为零；只采用同时 law 的 q marginal 相对单源 law 的方向。 |
| 分量可测性 | 实际有限完整分量，可数并；事件保留整个几何，而非只保留抽象 C。 |
| AMT-C 极限 | H2 与混合因子化均额外未证；同一固定 c、Delta、f，所有足够小实数 mesh。没有复用原题待证明结论。 |
| 平滑与归一化 | 仅存在充分慢 deterministic schedule；k 核中无额外 c 平方，源测度为质量一。 |
| 有限反例 | 合法十顶点原最近邻诱导图、正概率真实标记、所有 \(\beta>0\)。不包含原无限平均响应的符号断言。 |
| source/observer/response | 实际 q/t lifts、单 q law、FCS exterior、original Gaussian odd-current 和独立 walk probe 保持各自定义。 |
| 未付目标 | 平均删除损失减补偿、原 native 宏观响应/幅度、固定纯幂全 mesh 场及 Schwartz 混合矩、非高斯、完整 OS/clustering、光滑分离核和 Möbius/SCT 均未因此闭合。 |

## 11. 最终处置与实际接收门槛

**scoped PASS，无数学 REQUEST CHANGES / R1。** 完整冻结的 AMT1–32 按其明确的命题/条件/未付接口分别通过核对；标为待证的 AMT30、AMT32 并未被当作定理认证。审票里的计算是对现有候选的独立重构，没有把缺失引理、初冻后推广或未来研究混入稿件。

通过根据是上述实际模型归一化、FKG/Jensen/Wick 链、可测事件转移、全实数慢尺度和十点图解析证明。已有 source 审票、模型身份、散列或 JSON 解析都不是数学通过依据。各 unit 地位平等，只按假设、证明和来源判定。

本票冻结交接时，作者对**这份最终完整审票**的实际全文接收仍待发生，未预填接收或远端发布。允许作者在真实完整阅读并接受后做可逆 status-only 更新，保留本票绑定的数学初冻。后续作者接收、来源记录、NAV 或 publication integration 均增加零张独审票。本票的最终字节身份及实际完整读回另记在 scratch handoff，避免自引用哈希。原始问题继续 **OPEN**。

[AMJ]: https://github.com/TheorySwampland/ising-model/blob/c436a282bd67687ab5ae9d507c321c206772d59b/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/work/actual-marked-joint-limit.md
[AMJR]: https://github.com/TheorySwampland/ising-model/blob/c436a282bd67687ab5ae9d507c321c206772d59b/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/work/review-actual-marked-joint-limit.md
[CC]: https://github.com/TheorySwampland/ising-model/blob/c436a282bd67687ab5ae9d507c321c206772d59b/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/work/conditional-cumulant.md
[FPO]: https://github.com/TheorySwampland/ising-model/blob/c436a282bd67687ab5ae9d507c321c206772d59b/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/work/folded-product-domination-obstruction.md
[MIO]: https://github.com/TheorySwampland/ising-model/blob/c436a282bd67687ab5ae9d507c321c206772d59b/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/work/marked-independent-overlap.md
[FCS]: https://github.com/TheorySwampland/ising-model/blob/c436a282bd67687ab5ae9d507c321c206772d59b/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/work/folded-cluster-source-law.md
[FSC]: https://github.com/TheorySwampland/ising-model/blob/c436a282bd67687ab5ae9d507c321c206772d59b/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/work/folded-sector-completion.md
[WI]: https://github.com/TheorySwampland/ising-model/blob/070dcdf05c3784093e896738009e50a0c6670f56/research/critical-3d-ising-conformal-limit-defect/work/wick-increment-comparison.md
[SEP]: https://github.com/TheorySwampland/ising-model/blob/070dcdf05c3784093e896738009e50a0c6670f56/research/critical-3d-ising-conformal-limit-defect/work/signed-energy-product.md
