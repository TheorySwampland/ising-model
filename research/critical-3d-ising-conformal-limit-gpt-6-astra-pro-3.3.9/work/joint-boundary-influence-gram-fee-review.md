# BIP：整边界影响与原实际 Gram 费用的完整指定审查

Unit **Ising 3.3.9**；2026-10-12 UTC。审者：**/root/source_split_review**。新稿数学作者：**/root/repeated_sector_bounds**。本票是一张指定完整非作者、非盲数学审查，覆盖 BIP1–24、全部未编号证明、来源／角色／范围及完整作者 freeze。**完整判定：PASS；0 必改、0 blocker、0 候选修补。** 最终自读及精确身份在交付消息独立记录。

## 1. 精确对象、真实角色和实际阅读

| 对象 | Bytes / LF / CR | SHA256 | Git blob |
| --- | ---: | --- | --- |
| joint-boundary-influence-gram-fee.md | 25,443 / 334 / 0 | 123dd387898a66c16899bd6302d51ca0a62a00ed8f378e5bc6ba1664817b09b6 | 69fcc8a725ab97aa689925fc1dcd658cbf3d5171 |
| joint-boundary-influence-gram-fee-author-freeze.json | 24,546 / 354 / 0 | 96f4ce5583bcde578ff0c80d4ed04797d0be4123315448bfc8c0596935d8ac3e | 6ae806cbc20d1e4aa0f053826f295cf7b1f5c790 |

作者在 root 已授权其自主形成后继并交完整非作者审查的任务下交付本稿；作者报告当时 root 出现 stream disconnected 后，把这份正式冻结对象交本审者完成指定审查。本审者在此前只提供旧来源 locator／读深及避免重叠的信息，没有给 BIP 公式、证明步骤或修补，没有打开 BIP 形成中的正文或 checkpoint。收到精确最终身份后，本人才首次打开上述两件。

本人是旧 QTM/QFM/WPT/GMR/CGE 作者和 NMT/NSM/NCP 审者；本稿作者刚担任本人另一份冻结 CGE 的完整非作者审者，本人已实际全文接收那张 CGE 票。这一交叉关系如实披露。CGE 不是 BIP 前提，两张票的作者形成与对象分开。本票是**一张 BIP 非作者、非盲完整审查**，不称为与全部旧证明链毫无关系的外部盲审，不把旧票或 CGE 接收累计为新票。

本人实际全文读 BIP 主稿 **1–120、121–240、241–334**，freeze **1–130、131–260、261–354**；六段均完整返回，无截断。2026-10-12T16:20:03.112107+00:00 行政核对 main、16 件直接绑定来源和 5 件保护对象，共 **22 个不同路径**，bytes/LF/CR、SHA256、Git blob 全部相符。保护对象的字节读取不冒充数学正文阅读；本人没有语义读取未冻结 checkpoint、CIG 正文／未交最终身份审票或新的 SCF/calibration。

以下从原有限定义重建全部 BIP1–24。必要闭合 CBG 输入的 main 426 LF、review 286 LF、actual acceptance 91 LF 已由本人在本轮完整读取；后文单列全部来源的实际读深，不借作者或 root 的阅读。

## 2. BIP1–5：全源、原率、完整 current 与共同实际输出

固定有限 loopless 图及有限 \(J_e\ge0\)。本文实际使用的是原零场自由 pair-Ising 概率。保留
\[
s_i=\sqrt{q_i}\sigma_i,\quad
F_k=\sum_xw_xG_0(x,k),\quad f_k=\sqrt{q_k}F_k,\quad
A=\sqrt QG_0\sqrt Q,\quad \rho=\|A\|_{\rm op}.
\]
固定集合的观察矩证明不使用 \(w\) 或 \(q_iF_i\le w_i\) 推导谱界；应用到适配类时保留这些原条件，完整空间 \(\rho\le1\) 是另一个明确条件。特别不能把一个无源、仍有观察的独立块在 Schur 论证中消掉。每个零率位置仍可有源，参与 \(X,F\) 与原端点混合。

对固定 \(x,k\)，两 current 的权归一化分母分别为 \(Z_V^{x\triangle k}(0)\) 和 \(Z_V(0)\)。完整联合根分量恰为 \(C\) 时，两色跨 \(C\) 的边都为零，内部权给 \(W_{xk}(C)\)，补域两 current 都为偶源，给 \(Z_{V\setminus C}(0)^2\)。乘回 \(G_0(x,k)=Z_V^{x\triangle k}/Z_V\)，得到
\[
\widehat Q_{xk}(C)=W_{xk}(C)
   [Z_{V\setminus C}(0)/Z_V(0)]^2.
\]
各 \(C\) 分解全部底层记录，故总和是 \(G_0(x,k)\)。原 source 混合除以 \(F_k\)，准确给 BIP2。不同连通块的零通道不归一化；\(x=k\) 时源抵消但根仍被标记，单点、正偶边、vacuum 环及全部支路都保留。这里没有用 native 奇边分量代替原完整正支撑。

BIP3 的响应／原 Gram 恒等式是已闭合 RP/CBG 输入：
\[
-\kappa_{4,0}(X,s_i,s_j,s_k)
  =2f_kE_{Q_k}B_C(i,j),\qquad
T_0=4\sum_kf_k^2\|E_{Q_k}B_C\|_{\rm HS}^2.
\]
所有 \(i,j,k\) 有序并可重复。\(B_C\) 的每项非负来自原自由零场 GKS 域比较，不需要 \(B_C\succeq0\)。活跃根 \(f_k>0\) 有 \(q_k>0,F_k>0\)；两组件都含 \(k\)，所以 \(B_C(k,k)=B_D(k,k)=q_k\)，
\[
g_k(C,D)\ge q_k^2,\qquad T_0>0.
\]
因此 BIP3 的 \(\Pi_0\) 是原概率，权含一次 \(g_k\)，不是 \(g_k^2\)，均值留在范数平方内部。无活跃根时只保留零 raw tensor，不造归一化 \(\Pi_0\) 或 \(\mathcal L\)。

在整个观察坐标上，\(z(t)=ts+W(t)\)，物理场为 \(h_i(t)=tq_i\sigma_i+\sqrt{q_i}W_i(t)\)。这里一份原 Ising 样本同时产生所有信号；固定时刻即原 \(\sqrt{tq_i}Z_i\) 噪声。正率、零率均不重取。令 \(M=\sum_iq_i\)，则
\[
p_t(z)=\varphi_t(z)e^{-tM/2}\zeta_V(z),\qquad
p^0_{C,t}(z)=\varphi_t(z)e^{-t(M-M_C)/2}
                                  \zeta_{V\setminus C}(z).
\]
删去的观察坐标保留为纯噪声，所以
\[
R_C=e^{-tM_C/2}p^0_{C,t}/p_t.
\]
在同一 \(P_t\) 下积分 \(R_C^2R_D^2\) 正好给 BIP5 的
\[
e^{-t(M_C+M_D)}
\int(p^0_{C,t})^2(p^0_{D,t})^2p_t^{-3}.
\]
交叠位置的两次质量费用正确；共同密度第三逆幂没有被删掉。\(t=0\) 用归一化 partition 直接给 \(R_C=1\)，无需把退化零时密度当成 Lebesgue 密度。

**BIP1–5：PASS。** 这是原接口的核实，不把其 current／Gram 定义重计为 BIP 新定理。

## 3. BIP6–12：真正整边界 profile 与 DSS 条件

### 3.1 物理边界和原全域 profile

\(B(C)\) 是补域中有正耦合连到 \(C\) 的所有自旋位置，包括零观察率位置。它不是 \(B_C\) 矩阵，也不是随机典型边界。定义
\[
m_B^+(i)=\sqrt{q_i}E_0[\sigma_i\mid\sigma_B=+],
\quad \Gamma_{\rm pin}(B)=\sum_iq_i
       E_0[\sigma_i\mid\sigma_B=+]^2,\quad
\Gamma(C)=\Gamma_{\rm pin}(B(C)).
\]
原耦合有限，所有有限自旋配置权正，故 \(\pi_B=P_0(\sigma_B=+)>0\)。在 pins 上 \(m_B^+(b)=\sqrt{q_b}\)；它们确实计入 profile。空边界给原零場均值零、\(\pi_\varnothing=1,\Gamma=0\)。

### 3.2 当前直接读取的外部输入

本人直接打开官方 [Ding–Song–Sun, arXiv:2107.09243v3](https://arxiv.org/html/2107.09243v3)，亲自核对渲染行 48–81 的有限模型、无限场 pin 约定、(1.2)、Theorem 1.1、Corollary 1.3 及两个非单调性说明。本次打开还返回其前后部分，但本票采用范围只取上述明确声明；没有称为外部全论文证明审计或采用后续亚临界空间混合定理。

这里 Theorem 1.1 的 perturbation 取 \(+\infty\) 于整个 \(B\)、取零于其余坐标，background 是每点有限的任意实观察场。其“background 与 perturbation 不能同点同时无限”的条件成立。于是 (1.2) 正是 BIP10 所需的**整边界一次 pin** 影响比较。它允许 \(B\) 有多个顶点，不需要逐 pin 独立，也不声称沿混合正负场 ray 单调。

任意条件 pins 可先删去，把原有限邻接耦合变成其余点的实场。Corollary 1.3 与有限 FKG 给
\[
0\le {\rm Cov}_{H,h}(\sigma_i,\sigma_j)
 \le G_0^H(i,j)\le G_0(i,j).
\]
最后一个不等式为零场 GKS 域比较。补零后的加权 covariance 自身是 PSD；对任意实向量 \(a\)，
\[
a^{\mathsf T}{\rm Cov}_{H,h}(s)a
 \le |a|^{\mathsf T}A|a|
 \le \rho\|a\|^2.
\]
因此 BIP8 是每个条件 covariance 的实际算子范数界；没有把两 posterior covariance 作 Loewner 排序。确定 pins 的 covariance 行列为零，正率 pins 的均值行仍保留。

对任意条件模型及自己的均值 \(u\)，令 \(L(t)=\log E e^{t a\cdot s}\)。每个实 tilt 仍是同一有限 graph 上的任意实场，故 \(L''(t)\le\rho\|a\|^2\)，\(L(0)=0,L'(0)=a\cdot u\)。在 \(0\le t\le1\) 积分得到 BIP9。向量 \(a\) 可以有任意符号，条件均值不能置零。

### 3.3 整边界直径和诱导域比较

对 \(i\notin B\)，DSS 给
\[
E_h[\sigma_i\mid B+]-E_h[\sigma_i\mid B-]
 \le E_0[\sigma_i\mid B+]-E_0[\sigma_i\mid B-]
 =2E_0[\sigma_i\mid B+].
\]
pins 本身的差为 2，故同样成立。有限铁磁 FKG 在同一 \(h\) 下把任意 \(\eta,\xi\) 夹在全加／全减边界之间。乘原 \(\sqrt{q_i}\) 后逐项取绝对值并平方求和得
\[
|m_h^\eta(i)-m_h^\xi(i)|\le2m_B^+(i),\qquad
\|m_h^\eta-m_h^\xi\|^2\le4\Gamma_{\rm pin}(B).
\]
在零场，spin flip 将全加与全减均值互为负数，所以每个 \(\eta\) 的零场向量逐项绝对值被 \(m_B^+\) 控制，范数平方至多 \(\Gamma_{\rm pin}(B)\)。BIP11 的 radius 比 diameter 少一因子 2，取值正确；它没有把任意有场条件均值的范数也声称受同一 radius 控制。

若 \(B\subseteq H\subseteq V\)，给 \(B\) 有限正场，补入 \(V\setminus H\) 为独立零场 spins，再恢复原非负耦合。全部外场非负，GKS 对每个一自旋均值的耦合导数给单调性；pins 场送到 \(+\infty\) 是有限状态极限。于是
\[
0\le m_{H,B}^+(i)\le m_{V,B}^+(i)
\]
在共同坐标成立，外部补零亦成立。按原 \(q_i\) 加权和投影不改变方向。这样补域上比较不同 pins 的直径可以统一用原全图 \(\Gamma(C)\)，删除侧的原 full conditional 均值也可投影用同一量。没有将有场 profile 的域比较偷换成这里零场 plus-pinned 的 GKS 比较。

**BIP6–12：PASS。** 原率、全部 pins 坐标、任意实场和整边界的 DSS 输入均符合实际合同。

## 4. BIP13–16：条件 Jensen、事件熵及第一幂边界费用

原自由零场 \(E_0s=0\)。BIP9 直接给 \(E_0e^{a\cdot s}\le e^{\rho\|a\|^2/2}\)。分解到单一事件 \(E_B=\{\sigma_B=+\}\)，仅用该事件上的条件 Jensen：
\[
\pi_B e^{a\cdot m_B^+}
 \le E_0[e^{a\cdot s};E_B]\le E_0e^{a\cdot s}.
\]
取对数并选 \(a=m_B^+/\rho\)（\(\rho>0\)）得到
\[
\Gamma_{\rm pin}(B)/(2\rho)\le\log(1/\pi_B).
\]
这里没有把多个条件概率相乘，也没有把 typical conditional mean-square 换成 worst-boundary profile；这是标准 sub-Gaussian 条件均值／事件信息费用的具体使用。

每个 \(\{\sigma_b=+\}\) 是原零场下概率 \(1/2\) 的递增事件。反复 FKG association 给 \(\pi_B\ge2^{-|B|}\)，因此
\[
\Gamma_{\rm pin}(B)\le2\rho |B|\log2.
\]
不存在 \(\sum_iq_i\le1\)、最小正率或最小边强度假设。若 \(\rho=0\)，由 \(A_{ii}=q_i\) 得全部率零，profile 直接为零；不使用 \(0/0\)。空边界的两式均取等号。

BIP16 保留旧 CBG 单 pin 界。为核其较小常数，我独立重建：零场诱导图 \(H\) 中
\(v_i=\sqrt{q_i}G_0^H(i,b)\)，
\[
{\rm Cov}(s-v\sigma_b)=A_H-vv^{\mathsf T}\succeq0,
\quad \|v\|^2\le\rho.
\]
其余场和 pins 固定后，选择有限 \(h_b\) 平衡 \(\sigma_b\)；给定其正负的条件均值不依赖该选择。平衡时条件均值差的一半恰为与 \(\sigma_b\) 的 covariance，BIP8 将翻转向量范数界为 \(2\sqrt\rho\)。逐个翻转所有 \(r=|B|\) pins，再用零場 spin flip，将全加均值范数界为 \(r\sqrt\rho\)。每步其余已固定 pins 的差为零，正在翻转的 pin 仍计入；没有除以 \(q_b\)。

两条上界可同时保留，故
\[
\Gamma_{\rm pin}(B)\le
\rho\min\{r^2,2r\log2\}.
\]
\(r=1\) 时旧 \(r^2\) 界较小，\(r\ge2\) 时新第一幂界较小；稿件没有误称每个非空边界的数值都严格改进。

**BIP13–16：PASS。** 新的使用是把原全域 simultaneous-pinning profile 支付为显式事件熵，再用零场 FKG 得第一幂 cardinality；不声称一个新的通用信息不等式。


## 5. BIP17–19：不改变两套概率的准确三重混合

固定 \(C\)，令 \(D_0=V\setminus C\)、\(B=B(C)\)。原全图和原自由补域给两套不同的边界概率：
\[
\alpha_\eta=P_0(\sigma_B=\eta),\qquad
\beta_\xi=P_{D_0,0}(\sigma_B=\xi).
\]
每套概率分别和为一。有限原耦合保证每个边界配置有正概率；证明却不需要其正下界。特别 \(\alpha\ne\beta\) 时没有把它们相消、比较比值或改成均匀边界。

按 Ising Hamiltonian 条件于 \(B=\eta\)。所有跨 \(C,D_0\) 边的 \(D_0\) 端点已固定；它们只给 \(C\) 的边界场。\(D_0\setminus B\) 的条件 Gibbs law 与自由诱导 \(D_0\) 条件于同一 \(B=\eta\) 完全相同。来自 \(C\) 的 partition factor 会改变未条件的边界概率，正是被保留在 \(\alpha\) 中的变化；条件后它是常数。因此完整条件先验精确分解为 \(\mu_C^\eta\otimes\mu_{D_0}^\eta\)。

每个 \(\zeta^\eta\) 都以自己的条件概率先验归一化，pins 观察坐标仅属于 \(D_0\) 一次。由此
\[
\zeta_V=\sum_\eta\alpha_\eta\zeta_C^\eta\zeta_{D_0}^\eta,
\qquad
\zeta_{D_0}=\sum_\xi\beta_\xi\zeta_{D_0}^\xi.
\]
这从有限原律直接验证 BIP18。

令 \(p\ge1\)。对 numerator 用 \(x^p\) 凸性，对 denominator 用 \(x^{-p}\) 凸性，两次都是概率加权 Jensen：
\[
(\sum_\xi\beta_\xi a_\xi)^p
(\sum_\eta\alpha_\eta b_\eta)^{-p}
\le
\sum_{\xi,\eta}\beta_\xi\alpha_\eta a_\xi^p b_\eta^{-p}.
\]
取 \(a_\xi=\zeta_{D_0}^\xi\)、\(b_\eta=\zeta_C^\eta\zeta_{D_0}^\eta\) 即原 ratio 的点态上界。没有 \(2^{|B|}\)、\(1/\min\alpha\) 或 \(1/\min\beta\) 费用。

定义 \(u_\eta=E_{\mu_C^\eta}s_C\)。条件 Jensen 给 \(\zeta_C^\eta(z_C)\ge e^{u_\eta\cdot z_C}\)。实际 planted sample 的边界标签为 \(\nu\)，其概率仍为原 \(\alpha_\nu\)。在这同一标签下先验条件独立且原 Brownian 坐标独立，所以实际输出分解为
\[
P_t=\sum_\nu\alpha_\nu
         P_{C,t}^\nu\otimes P_{D_0,t}^\nu.
\]
先完成这个精确分解，才可分开两个条件期望。因此
\[
E_{P_t}R_C^p\le
\sum_{\xi,\eta,\nu}
\underbrace{\beta_\xi\alpha_\eta\alpha_\nu}_{\text{原三重概率}}
E_{P_{D_0,t}^\nu}
   (\zeta_{D_0}^\xi/\zeta_{D_0}^\eta)^p
E_{P_{C,t}^\nu}e^{-p u_\eta\cdot z_C}.
\]
系数求和为 \(1\cdot1\cdot1\)。\(\eta,\xi\) 是两次 Jensen 的辅助配置标签，\(\nu\) 是原真实样本的边界配置；三者没有被混同。条件输出乘积不表示未条件输出独立，更不表示原 Gram 下 \(C,D\) 独立。

**BIP17–19：PASS。** 这是已闭合 CBG12–14 的准确计算，当前以新 profile 为后续支付参数。

## 6. BIP20–22：同一实际条件输出、innovation 与所有矩常数

### 6.1 为什么条件 likelihood 比没有额外时间或归一化因子

在 \(D_0\) 上，每个 label \(\eta\) 的信号都有相同确定范数
\[
\|s_{D_0}\|^2=M_{D_0}=\sum_{i\in D_0}q_i.
\]
此式包括已固定 pins 的坐标。Gaussian completion 在同一输出空间给
\[
p_t^\eta(z)=\varphi_{t,D_0}(z)e^{-tM_{D_0}/2}
                                  \zeta_{D_0}^\eta(z).
\]
所以 \(\ell_{\xi,\eta}=p_t^\xi/p_t^\eta
=\zeta_{D_0}^\xi/\zeta_{D_0}^\eta\)。所有条件先验给 \(t>0\) 的处处正输出密度；有限 pins 不破坏该共同输出上的绝对连续性。零率位置只添相同纯噪声因子。

对一条完整观察路径，给定常向量信号 \(s_{D_0}\) 的 likelihood 相对 Brownian law 为
\[
\exp\{s_{D_0}\cdot z(t)-t\|s_{D_0}\|^2/2\}.
\]
确定范数使 posterior 仅以当前终点 \(z(t)\) 入账；在 label \(\nu\) 的实际观察过滤下，条件信号均值正是
\[
m^\nu(z(t))=\nabla_z\log\zeta_{D_0}^\nu(z(t)).
\]
因此
\[
\mathcal W^\nu(t)=z(t)-\int_0^t m^\nu(z(v))\,dv
\]
是该过滤中的连续 martingale：条件漂移已被正确减去。其 quadratic variation 为 \(tI\)，有界有限信号保证所需平方可积性，故由 Brownian martingale 表征得到 innovation。它与最初独立于信号的 planted noise 是不同对象。

### 6.2 完整 Itô drift 与指数 martingale

写 \(\Delta=m^\xi-m^\eta\)、\(d=m^\nu-m^\eta\)。由于
\[
\Delta_z\log\zeta_{D_0}^\eta
={\rm tr}\,{\rm Cov}^\eta(s_{D_0})
=M_{D_0}-\|m^\eta\|^2,
\]
两个 label 的信号范数项准确相消。在同一实际 conditional \(\nu\) law 下 Itô 得
\[
d\log\ell_{\xi,\eta}
=\Delta\cdot d\mathcal W^\nu+
 \{\Delta\cdot(m^\nu-m^\eta)-\tfrac12\|\Delta\|^2\}\,dt.
\]
这里的差是 \(\Delta\cdot d\)，不是另取独立 posterior mean，也不是丢掉该 cross term。

BIP11 在原自由补域、当前任意实观察场上给整边界直径；BIP12 再将补域 profile 上界为原全图 profile。于是所有 label 和所有 \(z\) 同时满足
\[
\|\Delta\|,\|d\|\le2\sqrt{\Gamma(C)}.
\]
把 \(p\log\ell\) 写成 martingale 指数与剩余 drift：
\[
\ell(t)^p=
\mathcal E\!\left(p\int_0^t\Delta\cdot
                              d\mathcal W^\nu\right)
\exp\!\int_0^t
 \left\{p\Delta\cdot d+
       \frac{p(p-1)}2\|\Delta\|^2\right\}dv .
\]
从 \(p\ge1\)、两范数界及 Cauchy–Schwarz 得
\[
p\Delta\cdot d+
\frac{p(p-1)}2\|\Delta\|^2
\le4p\Gamma+2p(p-1)\Gamma
=2p(p+1)\Gamma.
\]
在每个有限 \(T\)，随机积分
\(p\int\Delta\cdot d\mathcal W^\nu\) 的二次变差至多
\(4p^2\Gamma T\)。因此 Novikov 的指数期望由
\(e^{2p^2\Gamma T}<\infty\) 支配，\(\mathcal E\) 期望为一。主稿最终句准确指的是这个随机积分的二次变差，不是指数过程自身的二次变差。所有 \(\zeta^\eta(0)=1\)，故 \(\ell(0)=1\)，得到
\[
E_{P_{D_0,t}^\nu}\ell_{\xi,\eta}^p
\le e^{2p(p+1)t\Gamma}.
\]
这对每个实 \(p\ge1\) 和有限 \(t\ge0\) 成立；没有小时间条件或 label 概率分母。

### 6.3 删除侧的两个时间尺度及可异号均值

零场条件均值投影给
\(\|u_\eta\|,\|u_\nu\|\le\sqrt\Gamma\)。
在实际条件 law \(\nu\) 中，\(z_C(t)=ts_C+W_C(t)\)，独立 Gaussian 噪声先准确积分：
\[
E e^{-p u_\eta\cdot z_C(t)}
=e^{p^2t\|u_\eta\|^2/2}
 E_{\mu_C^\nu}e^{-ptu_\eta\cdot s_C}.
\]
以 \(a=-ptu_\eta\) 代入 BIP9，保留此条件模型自己的均值 \(u_\nu\)，得到
\[
E e^{-p u_\eta\cdot z_C(t)}
\le
\exp\left\{-ptu_\eta\cdot u_\nu
+\frac{p^2t}2\|u_\eta\|^2
+\frac{p^2\rho t^2}2\|u_\eta\|^2\right\}.
\]
交叉内积不必非负，安全上界是
\(-u_\eta\cdot u_\nu\le\|u_\eta\|\|u_\nu\|\le\Gamma\)。所以 BIP22 的指数为
\[
\Gamma\{(p+p^2/2)t+(p^2/2)\rho t^2\}.
\]
其中 \(t\) 由 Gaussian 噪声产生，\(t^2\) 由真实条件信号的 Hessian 主控产生。两项均不能通过把实际输出改成纯噪声来删除。

**BIP20–22：PASS。** 条件化、原率、posterior score、共同过滤和 Novikov 均有明确有限依据；计算并未转入 CIG 的 cut-prior 比较。

## 7. BIP23–24：恢复原 Gram 平均与所有有限端点

将 BIP21–22 代入概率总和为一的 BIP19，
\[
2p(p+1)+p+p^2/2=5p^2/2+3p.
\]
因而所有固定集合 \(C\subseteq V\) 满足
\[
\boxed{\;
E_{P_t}R_C^p\le
\exp\left[\Gamma(C)
 \{(5p^2/2+3p)t+(p^2/2)\rho t^2\}\right],
\quad p\ge1,\ t\ge0 .
\;}
\]
这里“固定集合”允许任何有限集合，包括不连通集合；证明时它在取观察期望之前固定。随后可把确定的 bound 代入原初始 current 平均。不适用于在看到同一输出后任意挑选 \(C(z)\) 再无条件沿用该期望界；主稿没有作这种断言。

对两个固定集合，先在**同一** \(P_t\) 下使用 Cauchy–Schwarz：
\[
N_{CD}(t)\le
(E_{P_t}R_C^4 E_{P_t}R_D^4)^{1/2}.
\]
\(p=4\) 的系数为 \(52t+8\rho t^2\)，开平方后准确得
\[
N_{CD}(t)\le
e^{(26t+4\rho t^2)(\Gamma(C)+\Gamma(D))}.
\]
再恢复 BIP3 中所有源、根、两个原 \(Q_k\)、一次 \(g_k\) 以及原 \(T_0\)，得到
\[
\boxed{\;
\mathcal L(t)\le E_{\Pi_0}
 e^{(26t+4\rho t^2)(\Gamma(C)+\Gamma(D))}
\le E_{\Pi_0}
 e^{2\rho\log2(26t+4\rho t^2)(r(C)+r(D))}.
\;}
\]
两个 ratios 并不独立，最后的 \(\Pi_0\) 也未变成独立组件概率。BIP5 原第三逆密度仍是左侧实际对象。\(C=D\) 和 \(C\cap D\ne\varnothing\) 无须另排除；Cauchy–Schwarz 与原有序 Gram 求和均完整覆盖。

若 \(B(C)=\varnothing\)，跨 cut 无正耦合，原先验在 \(C,D_0\) 间分解为各自零场自由 law。spin flip／Jensen 给 \(\zeta_C\ge1\)，所以 \(R_C=1/\zeta_C\le1\)，与 \(\Gamma=0\) 的 bound 一致。包括 \(C=\varnothing\)、\(C=V\)、删去整个独立块，以及零图／零边的适当情形。\(t=0\) 两侧都为一；\(\rho=0\) 给全部 \(q_i=0\)、所有 ratio 为一，但无归一化活跃 Gram。\(p=1\) 时 \(p(p-1)\) 项为零，其余推导合法。零率 pins、任意小正耦合及任意大但有限耦合均无除零步骤。

所有范数和 profile 在单个有限实例中有限；每个有限时间的 stochastic exponential 主控均已支付。不存在从“每个有限实例有界”到“某个增长族上统一有界”的隐藏交换。

**BIP23–24：PASS。** 这是一般有限原模型的显式充分费用接口；给出哪条原 \(\Pi_0\) 的统一指数矩才能支付它，在主稿中保持未解决。


## 8. 增量、物理含义和不得外推的结论

已闭合 CBG 的参数是 \(\rho r(C)^2\)。BIP 的新参数是相同原图、原率下的 \(\Gamma(C)\)，既保留 CBG 原 mixture／likelihood 结构，又有
\[
\Gamma(C)\le \rho\min\{r(C)^2,2r(C)\log2\}.
\]
所以它逐项不劣于先前 squared-boundary sufficient fee，并提供第一幂 cardinality 的较粗可用上界。DSS 的整边界标量比较、CBG 的条件输出计算、一般 sub-Gaussian 事件信息不等式均有各自既有归属；增量是把这些量以原 weighted full-model profile 结合到原 Gram 费用中。没有全库首创或对未读并发工作排除重叠的声明。

这个 profile 不是只在未固定顶点上求和。定义直接包含
\[
\sum_{b\in B(C)}q_b\le\Gamma(C).
\]
因此本票按其真实“整边界 profile”采用；不把它解读成在保持物理边界且跨边耦合趋零时必然趋零的 cut-only 费用。物理边界由正耦合支撑定义，零边会改变边界集合。这一说明仅说明已写定义的范围，不是另一个数学反例或修改要求；CIG 的不同 cut-interaction 估计不参与本票的证明。

对简单环的完整 current 组件，\(r\le2\) 是旧 CBG 的连接支撑几何；BIP可改善某些数值，所有环长统一时间区间的存在本身仍归 CBG22–23。GL 在森林上的全实场 increasing-mark 比较与 \(\mathcal L\le1\)，FC47 在边／三角／chordless 四环单割点拼接图类上的更强点态结论均保持原地位。BIP没有扩展这些 marked comparisons 到一般 graph，也没有证明 posterior current support FKG、\(\mathcal L'(t)\le0\)、每个 \(N_{CD}\le1\) 或 MC 的符号。

对增长图族，尚需实际支付
\[
E_{\Pi_0}\exp[(26t+4\rho t^2)
                   (\Gamma(C)+\Gamma(D))].
\]
已付一个 deterministic set 的矩不代表这份原初始 Gram 费用统一有界；仅把 \(r^2\) 改成 \(r\) 也不能推出三维 current 边界尾。没有把原 \(\Pi_0\) 换成根均匀 law、FK law、典型边界概率或另一个有便利密度的模型。

原临界三维应用继续保留全 Gaussian 源 \(w_R\)、原 \(q_i=w_R(i)/\lambda_R\)、全部原观察坐标和规定的无限自由态。本稿全部数学定理有限；没有证明新的原无限 \(\Pi_0\) 构造或 passage，没有用有限盒 susceptibility 替代原 \(\lambda_R\)，没有尺度一致 fee、正第四振幅、全序列或共形结论。旧固定尺度结果在其原适用域内仍保留，不由这里“本稿未证”而撤销。

同样，固定 \(B_C(0)\) 的 Gram 矩与 moving
\[
H_C(h)={\rm Cov}_{V,h}(s)
 -\widetilde{{\rm Cov}}_{V\setminus C,h}(s)
 -2d_C(h)d_C(h)^{\mathsf T}
\]
不是一个对象。BIP不把前者的 \(\mathcal L\) 估计当成
\(\|E_{Q_k}[R_C^2H_C]\|_{\rm HS}^2\) 的完整预算。原非 Gaussian 共形标度极限的全部量词仍 **OPEN**。

## 9. 本审者实际来源读取及精确范围

下表的 bytes/LF/Git 身份已逐项同本票所绑定 BIP freeze 中的完整 SHA256 descriptor 比较，并在 §1 的 22 路径核验中相符。范围列只记**本审者本人**这次实际读取；除明示旧个人记录外，不借作者、root 或旧审者的读深。页码式范围均指本地实际 LF，不是外部发表页码。

| 来源对象 | Bytes / LF / Git blob | 本审者实际阅读及采用 |
| --- | --- | --- |
| cycle-boundary-actual-gram-payment.md | 35,598 / 426 / bde1cdc0f940c7e8faa743e17df7ffb720faab12 | 本次完整 1–150、151–300、301–426。采用 CBG 原接口、单 pin、两套概率和条件 actual calculus；全部其余文字用于核范围，不增加 CBG 票。 |
| cycle-boundary-actual-gram-payment-author-freeze.json | 27,151 / 433 / 12a13c4d69cba17d07569886923696b58f473cab | 本次字节身份核验；未新读其 433 LF 正文。其绑定对象与历史状态通过已全文读的 CBG review／acceptance 核对，不冒称个人全读该 freeze。 |
| cycle-boundary-actual-gram-payment-review.md | 21,083 / 286 / a8880532d5a7bee1ead7c2db1531342a30af9765 | 本次完整 1–145、146–286。核 root 的指定完整非作者、非盲 CBG PASS 及 source/endpoint 限定。 |
| cycle-boundary-actual-gram-payment-acceptance.md | 10,558 / 91 / 156a12ba64599da48bd16e50fb6a490df7545eb1 | 本次单段完整 1–91，核实际作者本人接收最终 CBG 票及不修订旧稿的范围。 |
| peer_alb_upstream/root-pair-posterior-budget.md | 15,923 / 266 / 016dbf0d0bddadbda6910aa0f24852657732f497 | 本次 1–140，核原 complete current、全部 repeated labels、一次 Gram、原 \(p^{-3}\) 与 moving 区别。本人旧完整 main 阅读已在 GMR 作者 ledger 记录；本次不是重读全部 266 LF。 |
| peer_two_terminal_reference/review-root-pair-posterior-budget.md | 18,961 / 217 / d8ba732cb9a75395b695a3120ae7a3bfea6b6e9e | 本次完整 1–110、111–217，核精确 RP1–10 票、operative 输入和外部祖先读深。本人未因此新读其 NW/NL 全链或 RP 原作者接收。 |
| peer_alb_upstream/gram-likelihood-forest-payment.md | 21,137 / 330 / 3fbd1217a482f7cbcdcbcf95e5a30b98ee68906b | 本次 1–90、240–280 及相关条号导航。核 GL 原对象、GL18–20 点态森林范围；未新全文审 330 LF。 |
| peer_two_terminal_reference/review-gram-likelihood-forest-payment.md | 18,790 / 157 / 69c513289e96d23a1b7ca27691fbcdb6c95a22af | 本次 1–45，只核完整旧票的身份、角色、原 current／output 与 scope，不称本次全读 157 LF。 |
| peer_fc47_reference/four-cycle-current-domination.md | 36,237 / 604 / 738ebd9e701914d40cd3644722b098d3dcb59938 | 本次 1–39、506–604。核四环及单割点小块范围、FC50–57 原源/Gram/实际输出、排除较大二连通块；非 BIP 正证明前提。 |
| peer_fc47_reference/review-four-cycle-current-domination.md | 39,967 / 442 / e17b7608d4da2af7170850af3b74830ac402157a | 本次 1–41、400–442。核旧完整票的身份/角色/终审范围；没有新审其四环代数正文。 |
| peer_fc47_reference/four-cycle-current-domination-author-acceptance.md | 10,523 / 64 / b2c6d51523d0da6a7b392de757c76bdd17dfdd17 | 本次单段完整 1–64。核实际旧作者接收及更强 marked 范围；不移用其更深祖先阅读。 |
| 本 unit work/wired-response.md | 18,746 / 337 / d4395a5ebe78a94055ba97f0dde786d558eca86f | 本次 1–140、140–210，即覆盖 1–210。核完整 source 必须在内部、两次 DSS response 使用、wired 标量预算；未新全读其后续 127 LF 或旧审查链。 |
| 本 unit msg/review-wired-check.md | 11,277 / 155 / 952b56ccd51169873c4ec85e0e08d510a51b27b5 | 本次 1–55。它明确是 static checker／calibration review；不能把其样例验证重新记成一般数学定理独审。未执行 checker 或查看其程序／结果。 |
| 本 unit work/conditional-response.md | 19,903 / 593 / 5eacf6575c55c01304e6e275d8c1cab02b07b778 | 本次 1–145、145–275、565–593，另条号导航。核实际磁性边界 tilt、conditional concentration 旧 3.3.8 归属、reverse entropy 与典型量替换的失败声明。未新审 §8 反例全文或未读 3.3.8 深源。 |
| 本 unit work/joint-boundary-response.md | 19,441 / 311 / c5bb078f6fbbb7f38f7c58fb556e2b76d6d52894 | 本次 1–115，核原稿署名 Lacia/root、物理盒 whole-field coupling、原归一化及明确不估 plus-boundary mean 的范围。其临界空间/reflection 祖先不是 BIP 前提。 |
| 本 unit msg/review-joint-boundary-response.md | 13,243 / 154 / 419152d67bab74519cb260a0116dc22ec054d248 | 本次 1–45，核旧票署名 boundary-scale branch、JB1–24 完整审查声明与共同耦合对象；未把这 45 LF 称为本人的全 154 LF 审查。 |

本表后五个“本 unit”对象的完整前缀为 /workspace/scratch/8adc72944d9b/ising-model/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/。其余对象的完整前缀为 /workspace/scratch/8adc72944d9b/。本表的操作来源和身份仍由 BIP 精确 freeze 绑定，没有对这些 read-only 缓存作任何新写入。

一次同时显示多个比较来源的输出发生总长度截断，落在 FC main 末段与 FC review 前段；该次缺段不算已读。随后单独以足够预算重新返回 **FC main 506–604 和 FC review 1–41**，两个范围均完整读取。其它列明读取不依靠缺失部分，也不把多文件导航当全文读取。

CBG 三件正文／票／接收的直接完整读取，足以确认这里确实复用已闭合的有限 mixture 和观察 calculus。本人还手工重建了当前所用每步，不以旧 PASS 句代替新 profile 的证明。CBG freeze 的整个来源祖先、本票仅比较的 GL/FC/WR/CR/JB 完整证明及其所有审查链没有被重新逐篇审计；它们未读部分不作为 BIP 新定理前提。

DSS 本次为直接官方 statement 核验，具体采用范围已列 §3.2。标准有限 FKG/GKS 作为明确已知定理使用，没有外推为 current-support association。后续亚临界 exponential mixing、CJN 全阶关系、WR/CR 更深磁性输入或 JB reflection/critical scaling 定理均非 BIP 新证明前提。没有全球优先性判断。

来源表中的 “Own earlier” 按**本 unit 的既有工作**理解，不能改写旧稿实际作者：JB 主稿明确署名 Lacia/root，JB review 署名 boundary-scale branch；WR 的 symmetric-boundary branch 和其 checker review 的 magnetic-source branch 也保持各自原署名。本审者把这一精确来源措辞向 BIP 作者核实，作者明确确认：他本轮的贡献是实际全文查重阅读和 BIP 新推导，不是 JB 或旧 review 的形成，并接受本票明示该限定，无须修改冻结候选。这些作者关系不因 BIP 作者本次全读旧稿而合并。旧 CR 所写“已全读 3.3.8”是旧作者历史记录，不是 BIP 作者或本审者在本轮新读了该深源。

## 10. 保护、形成与有限采用边界

BIP freeze 另列的 CIG main／freeze／checkpoint 和 BIP checkpoint 在本票只作字节身份保护。本人没有打开其数学正文，没有读尚未交最终身份的 CIG 审票，也没有使用新的 SCF/calibration。保存的 CGE review 只是另件保护对象；本人先前刚实际全文接收它的事实不会使 CGE 成为 BIP 前提或 BIP 新票。

作者 freeze 所记“新 profile 在 CIG 冻结之后、CGE 指定审查之前形成”是其具体形成记录。本人确认自己的沟通没有 BIP 公式或修补，也没有在候选冻结前读取其正文；不声称由文件 hash 能独立见证另一 agent 的每一个历史推导时刻。Root 的目标和状态沟通、作者 source reading、自己的 CGE review/acceptance 交叉关系都不变成另一张 BIP 审查。

本稿通过的就是有限原法的 profile 费用。主稿与 freeze 中历史“零票待审”继续保持冻结时含义；本票在其后产生一次新的完整判断，不倒填原日期、不把未发生的作者接收或发布写成完成。作者须亲自全文读取本票最终冻结字节，然后另存实际接受／异议记录；root 恢复后的采用阅读和包装另行记录，均增加零票。

## 11. 全部条号、最终判定与执行记录

| 条号 | 完整核查结果 |
| --- | --- |
| BIP1 | 原有限 free zero-field 模型、全源原率、真实完整 \(\rho\)、适配与谱条件分离：PASS。 |
| BIP2 | 两 current 完整联合分量、两份补域偶权、原 endpoint 混合与重复根：PASS。 |
| BIP3 | 全有序张量、均值在平方内、一次 \(g\)、正根对角及 active/inactive：PASS。 |
| BIP4 | 一份原 planted sample、完整原观察坐标、正确 \(tq\sigma+\sqrt{tq}Z\)：PASS。 |
| BIP5 | 同空间 actual/deleted 密度、质量折扣、共同 \(p^{-3}\)：PASS。 |
| BIP6 | 正耦合物理外边界，包括零观察率 pins：PASS。 |
| BIP7 | 原全图全加条件均值 profile，pins 坐标和空边界：PASS。 |
| BIP8 | DSS/FKG/GKS 实际 hypotheses、任意场/pins、绝对值 Rayleigh 谱界：PASS。 |
| BIP9 | 条件模型自身均值、所有实 tilt 的 Hessian 积分：PASS。 |
| BIP10 | 官方 DSS 整边界 perturbation、任意有限背景及 pin 自身：PASS。 |
| BIP11 | FKG 夹逼、直径 \(2\sqrt\Gamma\)、零场半径 \(\sqrt\Gamma\)：PASS。 |
| BIP12 | 非负 pin 场近似、GKS 恢复原耦合、完整原率下诱导域 profile：PASS。 |
| BIP13 | 原零场中心 sub-Gaussian mgf：PASS。 |
| BIP14 | 单事件 conditional Jensen、正确 \(\rho\) 选择和 entropy 常数2：PASS。 |
| BIP15 | 原自由零場 FKG \(\pi_B\ge2^{-|B|}\)，第一幂 cardinality：PASS。 |
| BIP16 | 旧单 pin covariance/平衡/逐 pin 界与两界取 min：PASS，旧归属保留。 |
| BIP17 | 两套不同的原 \(\alpha,\beta\) 边界概率，分别归一化：PASS。 |
| BIP18 | 给定全部 cut 外端点后的精确条件乘积，pins 不重复：PASS。 |
| BIP19 | 两次 Jensen 方向、真实第三标签及 \(\beta_\xi\alpha_\eta\alpha_\nu\)：PASS。 |
| BIP20 | 同范数 likelihood、实际条件创新、完整 Itô drift、整边界 score diameter：PASS。 |
| BIP21 | \(2p(p+1)\Gamma\) drift、正确随机积分 Novikov、有限时域真实矩：PASS。 |
| BIP22 | 条件均值异号、Gaussian 的 \(t\)、真实信号的 \(\rho t^2\)：PASS。 |
| BIP23 | 所有实 \(p\ge1\)、有限 \(t\ge0\)、固定集合后的原初始平均：PASS。 |
| BIP24 | 同输出 Cauchy–Schwarz、26/4 系数、原一次 Gram 和未付指数费用：PASS。 |
| 全部未编号证明、范围及 freeze | 本票各节完整核查，source reading/归属、零端点、有限原法与原问题 OPEN 均保留：PASS。 |

**最终完整数学判断：BIP-author-v1 PASS；0 必须数学修订、0 未解决 blocker、0 候选修补。** 本票没有提供新版本的作者证明，也没有把遗漏的假设默默塞进 theorem。§8 关于 profile 中 pins 费用的说明、§9 对 “Own earlier” 的本 unit 归属解释，均是原定义／旧稿署名已经确定的采用范围；不构成修改冻结候选的要求。

全部数学检查为解析重建、有限条件概率及明确 stochastic-calculus 论证。没有数学程序、模拟、枚举、CAS、quadrature 或 received checker。Python 仅以 uv run --no-project python 做文本／JSON／bytes/LF/CR/SHA256/Git blob 行政核验；未执行旧 checker，即便其历史文本已作为来源范围读取。没有新子代理参与本票。

唯一新写入为本审票；未改变 BIP 两冻结件、任何旧来源/保护记录、snapshot、canonical、其它 unit 或 remote。最终交付前本人实际全文自读本票并再核绑定输入；自己的五项身份及实际自读范围另在交付消息给出，不把自指 hash 写入正文。后续实际作者接收、root 采用、提交及远端读回均须各自发生，不由本票预先宣告。



