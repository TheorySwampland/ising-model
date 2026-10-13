# MCS：完整非作者数学独审

Ising 3.3.5，2026-10-13 UTC。审者：**/root/resume_cdf_reception**。

**决定：PASS within the exact frozen finite scope。必须修改的数学项 0，来源项 0，范围内阻塞 0。**
本次是冻结 MCS 新稿的 **1 张新完整非作者数学票**。root 与
/root/resume_slp_reception 均为数学作者，各为 0 票；SLP、PT 或其他
祖先的旧票不移入本稿。原三维临界非高斯共形全标度极限仍为 **OPEN**。

本审查对象为相邻的 [MCS 正文](original-gram-mass-compensated-stopping.md)、
[source](original-gram-mass-compensated-stopping-source.json) 与
[author-freeze](original-gram-mass-compensated-stopping-author-freeze.json)。
完整阅读和逐项身份证据见本审稿相邻的
[review evidence](review-original-gram-mass-compensated-stopping-evidence.json)。

## 1. 独立性、实际读取和精确对象

MCS 冻结来源只列 root 与 /root/resume_slp_reception 为作者。我没有参与
MCS 的构造、证明、修正或冻结前数学核查，也没有将作者侧预核作为本次
审稿的论证。我的另一个真实身份是 RSC2 的共同作者；RSC2 不属于 MCS
的新证明或数学前提，其三件继续只读。更早 CDF 接收准备是 0 票工作，
亦不能替代这次独立审查。

本次唯一向 MCS 作者提出的问题是来源清单的行政编码：
declared_fields 是包含 path 的归一化字段名排序列表，而非字段值字典。
该回答只解释已保存 source 的序列化约定，没有提供或修改本次数学判断。

| 冻结对象 | B / LF | SHA-256 | Git blob SHA1 |
|---|---:|---|---|
| MCS main | 21739 / 462 | afe742919d29c5e2c59c829b6e8326845f2ba50e9949a43aa40a03fa1af09be2 | 0d61fe54b429895fb0f0bd531f6c6c6a679c5aaa |
| MCS source | 73949 / 805 | d84e944fadfbf7522a343648ea0d6ced176fb74663bb79a726a1fdd3e3bb7393 | 5071c12537a7bc65c10f436f5fc9c119603e1917 |
| MCS freeze | 6675 / 143 | 37c9a18dcbd2e2943a3c868c0cb2d365d7468f6928c9c5e2b4062c337e982547 | a15379fbdd168f964270fc8cf5d2d96ddc07f3a3 |

三件共 102363 B、1410 个不同 LF，CR/NUL 均为 0，均以 LF 结尾。
实际完整回显并阅读：main 1–230、231–462；source 1–160、161–320、
321–480、481–575、576–635、636–720、721–805；freeze 1–143。
这些最终计入的输出全部无截断。

作为直接数学输入，我另实际全文读了 SLP 正文 439 LF
（1–220、221–439）与 PT 正文 587 LF（1–210、211–410、411–587）。
SLP 是 original-gram-stopped-likelihood-budget.md，PT 是
original-gram-mass-trace-moments.md。以下分别用其 SLP、PT 公式号定位。
我还全文读了 SLP 实际接受 81 LF、PT 实际接受 135 LF、SLP 外部最终门
127 LF，以及原题 20 LF；这些与 MCS 三件共 2799 个不同 LF。
AGENTS 的 31 LF 已在本审者同一真实会话中完整读取；AGENTS2 未读。

SLP/PT 的实际接受记录说明其冻结 pending/零票文字是原形成状态。
我不改这些历史字节，也不把别人的全文读取归为自己的读取。SLP/PT
其余来源、证据与祖先载体的 JSON 身份解析不称为新的全文数学审读。
本票检查 MCS 全部新论证与明确采用的 SLP/PT 接口，不重新给整个
RP/PG/AM59 祖先链发票。

## 2. 原有限模型、原 Gram law 和严格正质量

MCS2–5 的量词与 SLP1–3、PT6–9 相符。模型是有限 loopless pair
铁磁图，有限非负耦合、零场和自由边界；完整有限非负 source、原有限
rates 及 \(qF\le w\) 保持原样。观察仍覆盖完整
\(I=\{i:q_i>0\}\)，没有把非观察或 source-free 顶点移出原图。

原 \(Q_k\) 保留完整 source-plus-vacuum 两整数 current，含正偶占据、
完整组件、重复物理端点及 \(W_{kk}(\{k\})=1\)。零相关通道的处理是
原未归一化零项，不除以 \(G_{xk}=0\)。这一步使用 SLP/PT 明述的旧
RP law，不制造另一个组件分布。

对活跃根 \(q_k>0,F_k>0\)，每个支持组件含物理根 k，故
\[
 (B_C)_{kk}=(B_D)_{kk}=q_k,\qquad
 M_C+M_D\ge2q_k>0,\qquad g_k(C,D)\ge q_k^2>0.
\]
最后一步仅用零场删除差的逐项非负性；不需要 \(B_C\) 半正定。
同样 \(P_{kkk}=2f_kq_k>0\)，所以 \(T_0>0\)。
展开完整张量均值的 Hilbert–Schmidt 平方，恰得到 MCS4 的
\(\Pi_0=4f_k^2Q_k(C)Q_k(D)g_k(C,D)/T_0\) 归一化。
两个 Q 在加 Gram 权前相乘，不能据此声称 \(\Pi_0\) 下 C、D 独立。

无活跃根时本定理不构造归一化 \(\Pi_0\) 或 \(T_0^{-1}\)。
\(F_k>0,q_k=0\) 的裸 Q 仍有意义，却不属于活跃 Gram 根。
正耦合连通块内两点相关严格正；若该块某点 \(F=0\)，非负 source
与相关之和迫使整个块没有正 source。支持的 source-root 组件不进入
这样的独立块，故该块在分配函数比值及 score 差中确实抵消，其 B 行
也为零。PT 的活跃块费用因而适用于 MCS 的原完整观察，而没有增加
无关 source-free 块上的谱帽。

## 3. 从有限 Bayes 重建同一实际观察和似然方向

固定初始 \(U=(k,C,D)\) 后，原自旋和 raw Brownian 的 law 没有改变。
这是初始 U 与原实验独立的用途，并非两个组件彼此独立。
原有限信号字母表中每个 atom 的平方范数都是 \(q_\Sigma\)，于是
固定信号的 Wiener likelihood
\[
 \exp\{s\cdot O_t-t\|s\|^2/2\}
\]
混合后只依赖 \(O_t\)。有限 Bayes 直接给
\(E[s\mid\mathscr F_t^O]=\mu(O_t)\)。
独立初始扩滤过保留此条件期望。塔性质给
\(W=O-\int\mu(O_u)\,du\) 的鞅增量，其二次协变为 \(tI\)，故连续鞅
刻画给出该滤过中的 Brownian；条件于每个支持 U 亦然。
文中提供通常完备、右连续滤过。raw noise 与 innovation 没有被混同。
[SLP §2；MCS6]

全观察空间上的两个确定时间密度为
\[
 p_t=\varphi_t e^{-tq_\Sigma/2}\zeta_\Lambda,\qquad
 p^0_{C,t}=\varphi_t e^{-t(q_\Sigma-M_C)/2}
                         \zeta_{\Lambda\setminus C}.
\]
因此 deleted/original 的方向确为
\[
 \Lambda_C(t)=e^{tM_C/2}R_C(O_t)=p^0_{C,t}(O_t)/p_t(O_t).
\]
同一个有限 Wiener 混合也证明它是确定时间观察滤过上的
Radon–Nikodym 导数，而非只凭端点密度猜测路径性质。

令 \(U_C=\zeta_{\Lambda\setminus C}\)、\(V=\zeta_\Lambda\)。
从 \(\Delta U_C=(q_\Sigma-M_C)U_C\)、\(\Delta V=q_\Sigma V\)
和 \(\nabla\log V=\mu\) 直接消去商式中的交叉导数，得到
\[
 (\tfrac12\Delta+\mu\cdot\nabla)(U_C/V)
 =\frac{\Delta U_C}{2V}-\frac{U_C\Delta V}{2V^2}
 =-\tfrac12 M_C R_C,\qquad \nabla\log R_C=-d_C.
\]
于是 MCS7 的 \(-M_C/2\) 漂移和 \(-d_C\,dW\) 符号准确。
这完整重建了本稿所用 SLP5–7，而没有改变原输出分母。

## 4. 手工核对幂次漂移与条件鞅合法性

单组件平方的相对漂移是 \(-M_C+\|d_C\|^2\)，扩散项是
\(-2d_C\)。同一个 W 上相乘，交叉变差为 \(4h\)，故
\[
 \frac{dK}{K}=(-\mathfrak m+Y+4h)\,dt-2(d_C+d_D)\cdot dW.
\]
若改用两个独立噪声，恰会失去这里的交叉项，文中没有这样做。

对确定实数 \(p\ge1\)，K 严格正，故 \(x^p\) 的 Itô 公式合法。
新增二次变差漂移为 \(2p(p-1)(Y+2h)\)，相加得到
\[
 a_p=-p\mathfrak m+p(2p-1)Y+4p^2h.
\]
由 \(2h\le Y\)，
\[
 a_p\le-p\mathfrak m+p(4p-1)Y=-p\mathfrak m+c_pY.
\]
这是 MCS9–10 的精确系数。它不假设 h 的符号或移动删除差的
半正定性，且未宣称 \(c_p\) 最优。

有限自旋保证 \(|d_{C,i}|\le2\sqrt{q_i}\)。因此
\[
 Y\le8q_\Sigma,\qquad
 \|-2p(d_C+d_D)\|^2\le64p^2q_\Sigma.
\]
每个固定有限模型、每个支持 U、每个有限 t 的 Novikov 条件因而
被 \(e^{32p^2q_\Sigma t}<\infty\) 支配。MCS11 是区间 \([0,t]\)
上的真正正鞅，而不仅是局部鞅。这个有限模型合法性界没有被当作
模型类上的统一费用。

相对扩散系数是 \(-2p(d_C+d_D)\)，所以其随机指数的二次变差补偿
正是 \(-2p^2\int\|d_C+d_D\|^2\)。随机指数解给
\[
 K_v^p=\mathcal E^{(p)}_v\exp\{\textstyle\int_0^v a_p\}
 \le\mathcal E^{(p)}_v\exp\{c_pJ_v-p\mathfrak m v\}.
\]
这验证了 MCS11–12，包括符号、系数及随后有界停止所需的条件期望。

## 5. 非单调补偿过程的正预算首达

对初始可测有限 \(b(U)\ge0\)，
\(\mathcal F_p(v)=J_v-\mathfrak m v/(4p-1)\) 连续且适应。
它可能下降，不能使用 J 的单调性代替它的首达性质。
但给定 U 后阈值固定，连续过程到闭上水平集的首达是停时。
正 b 从阈值下开始，在每个有限首达恰等于 b；未命中前严格低于 b。
b=0 的 MCS13 确实在 0 立即停止。无穷首达和 t=0 也包括在内。

因此对有界 \(\theta=t\wedge\sigma_{p,b}\)，
\[
 c_pJ_\theta-p\mathfrak m\theta=c_p\mathcal F_p(\theta)\le c_pb.
\]
在上一节的真正鞅上条件有界 optional sampling 给
\(E[\mathcal E^{(p)}_\theta\mid U]=1\)，故
\[
 E[K_\theta^p\mid U]\le e^{c_pb(U)},\qquad
 E K_\theta^p\le E_{\Pi_0}e^{c_pb(U)}.
\]
条件 \(L^p\) 单调性给第一矩系数 \(c_p/p=4p-1\)。
原 U law 和同一原观察一直保留。此处未对停止后的端点宣称新的密度。

旧能量首达 \(\sigma_b^J\) 不晚于补偿首达，因为
\(\mathcal F_p\le J\)，任何补偿命中都需要 J 已达到 b。
若 b>0 且 \(T=\sigma_b^J<\infty\)，连续性给 \(T>0,J_T=b\)，而
\(\mathcal F_p(T)=b-\mathfrak m T/(4p-1)<b\)，故新首达严格晚于 T。
比较时仍允许新首达为无穷；后续长时论证才进一步证明固定模型下有限。
在旧停止规则上丢掉负质量项，也给相同 \(e^{c_pb}\) 费用；
p=1 时恰恢复 SLP 的 \(e^{3b}\)。[MCS13–16]

## 6. 零预算首次正时间返回确为停时

另定义
\[
 \sigma^+_{p,0}=\inf\{v>0:\mathcal F_p(v)\ge0\}.
\]
它不是 MCS13 中把 b 设成 0。文中正确给出了一个独立构造。

对于 \(\tau_n=\inf\{v\ge1/n:\mathcal F_p(v)\ge0\}\)，在
\(t\ge1/n\) 时，是否在 \([1/n,t]\) 命中由这个紧区间上的最大值
是否非负决定，故为 \(\mathscr F_t\) 可测。区间连续性使这个最大值
及首达等价严格成立；t<1/n 时事件为空。各 \(\tau_n\) 都是停时。

\(\tau_n\) 递减，其极限恰为正时间命中集的 infimum，空集按无穷
解释。递减停时极限需要右连续性：
\[
 \{\tau<t\}=\bigcup_n\{\tau_n<t\},\qquad
 \{\tau\le t\}=\bigcap_{j\ge1}\{\tau<t+1/j\}\in
                 \bigcap_{j\ge1}\mathscr F_{t+1/j}=\mathscr F_t.
\]
MCS17 已明确提供这一条件，故没有把通常不自动成立的递减极限
停时性质当作无条件事实。

零场给 \(d_C(0)=d_D(0)=0\)。有限分配函数光滑，原观察路径从 0
连续出发，故逐路径 \(Y_v\to0\)，进而
\[
 J_v/v\to0,\qquad
 \mathcal F_p(v)/v\to-\mathfrak m/(4p-1)<0.
\]
支持上的 \(\mathfrak m\ge2q_k>0\) 保证一个严格正的随机初始负区间，
从而 \(\sigma^+_{p,0}>0\) 几乎处处。这里没有统一随机区间长度的断言。

有限首次正返回时由连续性取值恰为 0；之前严格负，未返回则每个
有限正时间仍负。因此
\(\mathcal F_p(t\wedge\sigma^+_{p,0})\le0\)。
与正预算相同的有界停止论证给
\[
 E[K_{t\wedge\sigma^+_{p,0}}^p\mid U]\le1,\qquad
 E K_{t\wedge\sigma^+_{p,0}}^p\le1.
\]
证明这一矩界并不需要预先知道无界 \(\sigma^+\) 的期望或有限性。
[MCS17–19]

## 7. 有限字母表确实证明返回时间有限

对每个固定有限模型，raw Brownian 强大数律给 \(O_t/t\to s\)
几乎处处。有限耦合使每个原自旋构型的 Gibbs 权严格正，因而每个
观察 atom 也有严格正先验。所有观察 atom 范数相同；任一错误 atom
\(a\ne s\) 与真实 atom 的后验比为固定正先验比乘
\(\exp((a-s)\cdot O_t)\)，而
\[
 (a-s)\cdot O_t/t\to(a-s)\cdot s
   =-2\sum_{\{i:a_i\ne s_i\}}q_i<0.
\]
错误 atom 只有有限多个，全部比值趋零，因此 \(\mu(O_t)\to s\)。

补集模型的先验通常不是原先验在补集上的边缘，不能假装二者相等。
MCS20 的论证不需要该等同：补集先验在自己的有限观察字母表上仍
严格正，同一字母表内范数仍相等，而实际路径的补集坐标仍满足
\(O_t/t\to s\)。同一个后验比值论证遂给
\(\mu_C(O_t)\to s1_{I\setminus C}\)，空观察补集则恒为零。
D 同理。这个处理保留了两组件的同一真实观察。

于是 \(d_C\to s1_C,d_D\to s1_D\)，
\[
 Y_t\to\mathfrak m,\qquad J_t/t\to\mathfrak m,\qquad
 \mathcal F_p(t)/t\to\mathfrak m(1-(4p-1)^{-1})>0.
\]
Cesàro 极限直接来自有限有界 Y 的收敛。p≥1 保证最后因子严格正。
初始严格负与最终正之间的连续性给有限正返回；同样任何有限正预算
水平最终也会命中。这些结论条件于每个支持 U 成立，初始独立性
保证所用原实验 law 没有改变。[MCS20–21]

该证明没有给统一返回时间尺度、返回时间矩或模型统一的确定正窗口，
也不作任何数学枚举、数值后验实验或模拟。

## 8. 一致可积性只属于已停止的变量

固定 p>1，由上一节之前已经成立的单位 p 矩界，任意 L>0 均有
\[
 \sup_{\text{有限模型},\,t<\infty}
 E[K_{t\wedge\sigma^+_{p,0}}
       1_{\{K_{t\wedge\sigma^+_{p,0}}>L\}}]\le L^{1-p}.
\]
这直接证明文中所说的跨有限模型、跨有限 t 的一致可积性。

在每个固定模型中，返回时间有限且 K 连续，故
\(K_{t\wedge\sigma^+}\to K_{\sigma^+}\) 几乎处处；一致可积性给
\(L^1\) 收敛，Fatou 给 \(E K_{\sigma^+}^p\le1\)。
没有在无界停时上未经检验地声称随机指数期望仍恰为 1，
也没有声称 p=1 单独足够推出该一致可积性或 \(L^p\) 收敛。

## 9. PT 指数费用的全部非负域和准确代入

我完整读了 PT 的定义、带标签抽取、原 Gram 内积、正级数到
PT25/27 的证明。MCS 的应用只使用这些明确的旧有限定理，不新增
PG/AM59 全阶网络或符号优先权。PT 接收中关于 source 四参数缩写的
非负下界说明，在 MCS 中已全部明确保留。

令 \(\eta_*=(\pi^4/12)^{1/3}\)、
\(a_r(\eta)=3\eta^3/(4r^4)\)，
\(B_r(\eta)=1+2\sec^4(r)a_r/(1-a_r)\)。
对 \(0\le\eta<\eta_*\) 可以选
\(0<r<\pi/2\)、\(a_r(\eta)<1\)；η=0 时任一该区间半径均合法。
不包括 η 的端点，也不声称最优半径。

纯 trace 预算
\(b=b_0+(\eta\tau_C^{1/3}+\zeta\tau_D^{1/3})/c_p\)
满足非负性；在 MCS15 中乘 \(c_p\) 后，PT25 恰给
\[
 E K_\theta^p\le25e^{c_pb_0}B_r(\eta)B_s(\zeta).
\]
两侧半径分别合法，因子化来自原 Gram 联合矩和正级数，而非组件独立。

混合预算代入 PT27 的四参数为
\((\alpha,\beta,\eta,\zeta)=(c_pu_C,c_pu_D,c_pv_C,c_pv_D)\)。
所需全部充分条件恰为
\[
 0\le u_C,u_D<\frac{\pi}{2\sqrt2c_p},\qquad
 0\le v_C,v_D<\frac{\eta_*}{2c_p},\qquad
 a_r(2c_pv_C)<1,\quad a_s(2c_pv_D)<1.
\]
于是费用准确为
\[
 10e^{c_pb_0}\sec^2(\sqrt2c_pu_C)\sec^2(\sqrt2c_pu_D)
       \sqrt{B_r(2c_pv_C)B_s(2c_pv_D)}.
\]
系数 10 来自原质量平方费用 4 与 trace 平方费用 25 的
Cauchy–Schwarz。p=1 时逐项恢复 SLP11–12 的参数域。
全零预算仍按所选规则区分立即停止和首次正返回；常数 25、10
可以宽松，没有 sharpness 或正线性质量/trace 指数的声明。
[MCS22–24；PT21–27]

## 10. 原确定时间退出权与四阶张量缺口没有混淆

令 \(\theta=t\wedge\sigma\)。在 \(\{\sigma>t\}\) 上
\(K_\theta=K_t\)，在其余事件上非负性只给
\[
 \mathcal L(t)=E K_t\le E K_\theta+
                         E[K_t1_{\{\sigma\le t\}}].
\]
Hölder 能够支付的不同量是
\[
 E[K_\theta1_{\{\sigma\le t\}}]
 \le(EK_\theta^p)^{1/p}\Pr(\sigma\le t)^{1-1/p}.
\]
即使首次正返回使每个固定模型的退出概率随 \(t\downarrow0\) 趋零，
这仍未控制 MCS25 中的原 \(K_t\) 权。没有退出后 \(K_t\) 与
\(K_\sigma\) 的比较，也没有模型统一的退出概率费。[MCS25–26]

确定时间仍有
\[
 p_tK_t=e^{-t(M_C+M_D)}(p^0_{C,t})^2(p^0_{D,t})^2/p_t^3.
\]
原共同分母未换成高斯密度。组件对依赖的停时不能生成一个共同
确定输出处的组件均值平方，也不能令停止端点自动具有所写密度。
SLP §6.2 的 signed moving Hessian
\(\langle H_C,H_D\rangle/g_k(C,D)\)、inverse Gram、MC9/AC23
实际输出费用，即使停止后也未支付。

原题要求同一个未知 \(\Delta_\sigma\in(1/2,1)\)、固定归一化、所有
实尺度的唯一分布极限和所有实 Schwartz 联合矩，并要求非高斯、
OS/RP/clustering、分离点光滑性与包含特殊共形变换的完整 Möbius
协变。MCS 没有声称解决这些要求；原正时间相对四阶预算和原完整题目
均保持 OPEN。其非平凡有限随机窗口是严格有限进展，不替换原目标。

## 11. 独立来源重放、保护和最终处理

本审者新写纯行政核验程序，逐个实际解析 source 所列 17 个原载体，
按其真实字典/list 顺序重建 **1464 个原身份节点**，每个节点都与真实
目标文件的已声明字段比较，而不是只读取作者的 PASS 摘要。
17 个载体各自计数、不同目标数及 descriptor digest 全部相符，
总 digest 为
81d6665cdb746330050f80a0aed3c56cc03b51b277314665cdd871bd4c5e3572。
旧准备记录中另列的 **484 个索引路线** 也重新落到原载体节点和原
保护目标；它们是前述集合内的旧路线，不虚增为额外数学审查。

新 MCS source 的 150 个身份节点及 freeze 的 2 个节点均与实际文件
相符；新 source 的 112 个不同目标和原记录的 descriptor digest
也一致。RP、HM、DC、problem 的四个 canonical 加一个终末 LF 关系
在内存中实际重做，并反查 PT 原 source 中对应 canonical 节点。
未改缓存，也不把本地关系冒称为新的远端读取。

MCS 原 111 件保护及加入新三件后的 114 件均保持原字段和 digest：
原 114 件 digest 为
941d92a23a7623a2214739a2973ce142c2cda2880909d6854752b1b891339d47。
本次另保护只读 RSC2 三件，合计 **117 件**，digest 为
bc7d9c538295a505582fd9f36151f7ca784b197ee74bb21178b8748f0ba8281e。
序列化是按绝对路径排序的八字段 compact sorted-key UTF-8 记录，
每条恰一个 LF。读取保护清单不等于阅读全文集合内每份祖先证明。

本次通过意味着全部新 MCS 论证在明确有限范围内可接受，必须修订
数学项 0、来源项 0，新增完整非作者票恰 1。SLP、PT 的先前票与
root/SLP 作者侧核查各留在自己的历史范围。
没有运行数学程序、模拟、枚举、CAS 或旧 checker；Python 只经
uv 作 bytes/hash/JSON/path/LF 行政核验；没有读取 AGENTS2。

写入只包括本审稿、相邻证据及审者自己的 scratch 行政控制。
MCS 三件、SLP/PT/CDF 等冻结输入、RSC2、导航和其他 unit 保持只读。
本审稿保存后须由本审者实际全文最终读回，再形成其证据；
证据也须实际全文最终读回，最后重核冻结输入和本次两件身份。
外部交接将报告这些真正完成的自读和最后 gate，避免留下未完成的
自读悬空；本文件不预记证据自己的未来哈希、作者接受或发布成功。
