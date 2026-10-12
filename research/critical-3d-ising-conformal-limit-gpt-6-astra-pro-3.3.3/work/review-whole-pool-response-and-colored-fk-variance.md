# WPV-v1：整个原池响应与 colored-FK 方差的完整非作者审查

Reviewer：`/root/main_frontier_audit`。对象为 root 与 selected 共同作者的冻结 WPV-v1；正文 31,245 B / 393 LF，SHA256 `b7941fb5b97caba1e8db3112dbe66c681061b2596ce5154ea25d48678e5aa001`，Git blob `70955b7d265d7c08499f22e7b78818a1eb3715eb`。作者 freeze 为 `73d71693d0357960fa03fa0b7e22fd2bf360300ecd9330459413fb2a8d8752d0`。本报告审的是全部原稿，含 WPV1–34、每个未编号证明、10 组完整请求、角色和来源作用域，不是摘要或种子稿审查。

## 1. 完整结论与独立身份

**PASS within the manuscript's stated scope。必改 0，阻塞 0，未解决数学问题 0。** 本报告只产生本人对 WPV-v1 的一份完整非作者票；不增加 BFV、RPF、FNC 或其他旧稿的票。没有提出候选修补或给作者补入新证明。原始 critical Z3 固定纯幂、全实 mesh、全部 Schwartz 混合矩、唯一非 Gaussian 共形极限的目标仍 **OPEN**。

成立的是：在原两组 ordered priors、原整数 currents、原普通完成、原池和实际非负有界密度上，对完整 unit-noise 双池乘积系数 \(\mathcal J\) 建立上界。有限图保留精确 \(L_E\)；原 critical Gaussian family 上才替换为 \(\sqrt2/p_{\rm D}\)。若 \(\upsilon_R+\delta_R\to0\) 且完成成本固定，这个完整系数消失。在 Binder-collapse family 上，固定正质量下的正归一系数因此要求正的原 colored-FK 方差预算。

此结果没有给整个最优非线性预测或 selected \(U^2\) 上界，没有证明原模型满足方差塌缩，没有支付正 \(\mathcal J\) 或无条件方差下界。主稿对此限制的表述正确。

本人先冻结自己的 WPV 旧来源准备，SHA256 `2b9fcb31fa48e48b586f85e05b1a47765aede9de12e6746a7c5345e5d0e48500`；root 实际接收后才正式交候选。本次读取前已知宽泛主题，不称 blind。Root 与 selected 都是作者；root formation 92 LF 是本次正式 handoff 后读取的当前共同作者材料，没有被倒写为候选前独立来源。本人旧 BCR/RPF 等完整审查身份只按原对象和时间保留。

## 2. 原实验、真实 selector 和信息字段（WPV2–5）

有限图合同是 connected、loopless、free、zero-field、共同有限 \(J>0\)、非零 \(w\ge0\)，以及 \(\lambda>0\)。\(V\ge\sum w_z^2>0\)，故完整 ordered \(\pi(a,b)=w_aw_bG(a,b)/V\) 正常归一。两对 generating/target marks 都用此 prior，保留所有物理重复。条件于 generating pair，原 currents 的源分别为 \(a\triangle b\) 与空源。重复 generating mark 只消掉 parity source，仍保留其实际完整 raw component。

WPV3 与 RPF2 逐项一致：实际 answered decrement、原 \(\gamma_k\chi_k\)、whole-chi 和 normalized minimum-hit projection 都留在普通完成记录中；\(\omega_k\) 在 auxiliary mass 为零时取零。实际 telescope 给 \(0\le j^{\min}\le j^\chi\le1_{A_s}\xi\le B\)。不是把 LH 非归一 mass 又乘一次，也没有用 auxiliary future 代替实际 future。

原 cap/guard、晚时域、排除 prospective target-separating answer 与保留 allowed crossing answer，沿用 IRM/RPF 的确切合同。这里的 \(B\) 是已给出的合法界；增长 \(B_R\) 后文不隐藏。没有从任意整数可预测 mask 推出 parity 可测性。

WPV4 正确保留两份 revealed integer arrays，并用其各自边界生成真残源：第二残源在 proper prefix 可以非空。普通完成后两份残源才为空，原 revealed positive support 仍在完整 \(K_G\) 内。原图 kernel 不是删边图上的 fresh kernel。

\(\mathscr D\) 保留四 marks、两完整 integers 及实际 record；\(j,E,W_E,Z\) 都在 pre-color 阶段可测。\(\mathscr A\) 另固定 \(q,\Omega\)，只用于积分。原观察者没有获得此 enlarged latent field。作者特意定义的 \(E_N\) 是在每份 pre-color 数据及其 \(E\) 保持不动时对整个物理 kernel 积分，不是只给定 total \(N\) 后重平均其他资料；这排除了一个可能的条件化歧义。

## 3. 四个符号和绝对值上界（WPV6–9）

固定 \(\mathscr A\) 后，augmented components 的第一符号 \(\epsilon_C\) 仍独立公平，第二符号是 \(q_C\epsilon_C\)。证明不预设 \(q\) 在给定 \(\Omega\) 后独立。令四线性系数为 \(a,qa,b,qb\)，其中 \(a_C=W_C\)、\(b_C=W_{C\cap E}\ge0\)。

逐项展开四线性乘积：有奇数次出现的 component index 期望为零；其余由三种 pairings 给出，但同一 index 出现四次被数了三次而真实四阶符号矩为一。因此必须减掉 \(2\sum_Ca_C^2b_C^2\)。这恰好产生 WPV7 的三个乘积／平方和该减项，系数没有缺失。

写 \(u_C=a_Cb_C\)。后面三个项的 diagonal 完全消掉；不同无序 pair 的系数是 \(2(1+q_Cq_D)\)。所以它们等于 \(4\sum_{C<D,q_C=q_D}u_Cu_D\ge0\)，且不超过 \(2(\sum_Cu_C)^2\)。逐 component 用 \(a_C\le\sqrt{Va_\star}\)，得到 \(2Va_\star W_E^2\)。第一项的绝对值则不超过 \(V|d|W_E^2\)。这证明 WPV8–9 的全部点态常数。

再把同一实际 \(j/(\lambda VW_E)\) 留在积分里，三角不等式给 \(|\mathcal J|\le E_{\overline P}[Z(|d|+2a_\star)]\)。没有先取正号、没有移除 \(j\) 的相关性，也没有把 whole-pool coefficient 换成 root coefficient。

\(W_E=0\) 时全部 \(b_C=0\)，故 numerator 也为零，约定一致。在真正 supported prior 上 \(w_a>0\) 且 \(a\in E\)，所以该零事件实际上没有质量。Isolates、零权 components 与重复 physical marks 都未被删除。

## 4. 有限负号校准的实际范围（WPV10–11）

三点 path 上 \(a=b=0\) 的原 prior 原子严格为正，两条边上两 currents 均取零也是合法正概率原子。SP 原 nominal rule 起始两电荷为空，故实际 ordinary trace 为空，\(A=E=\{0\}\)；这不是人为改写 stopping convention。

三个 raw components 的指定颜色 \((+,-,-)\) 有正概率。第二边的原 \(1-e^{-2J}\) coin 开放而第一边因异色不适用，恰有两个 augmented components。代入 WPV7，\(F=1-(w_1+w_2)^2\)。\(R\ge2\) 时 \(w_1+w_2\ge2-5/(2R^2)\ge11/8>1\)，所以确实为负。整个计算只用解析不等式。

此原子无 answered decrement，两个 stipulated completed densities 都为零。因此它说明条件 \(F\) 不能逐原子假定非负，支持绝对值步骤；它不是正质量 IRM 平均或实际 critical 模型的反例，也不推翻另行证明的 averaged mixed positivity。作者所限反例范围准确。

## 5. 完整 base field 与真正 source bias（WPV12–16）

CFK 的原 augmentation coin 是 \(1-e^{-2J}\)，base equal-color FK 参数是 \(1-e^{-4J}\)，两者没有混用。Base law 的 physical marginal 是两独立原 Ising replicas；完整 \((q,\Omega)\) 条件下的 first-component signs 合同是已读 CFK 的实际合同。

WPV12 是 \((a,b,q,\Omega)\) 的输出测度，和隐藏 generating marks／currents 后的 \((q,\Omega)\) marginal。精确因子 \(w_aw_b/V\) 乘原 augmented connection indicator 保留 diagonal；再求和为 \(\rho\mathcal B_G\)。它不是整个整数样本空间的 density identity。Target prior 仅在这些未选边际中归一为一，不能在 \(Z\) 中消掉。

给定完整 \(\mathscr F=\sigma(q,\Omega)\)，两副本的平方条件期望分别都是 \(\sum a_C^2\)，cross 条件期望为 \(\sum q_Ca_C^2\)。因此 WPV13 是在完整 field 上直接验证的恒等式；没有用“小 field 的 L2 较小”去限制更大 field。

令 \(H=(M_1^2+M_2^2)/(2V)\)。条件 Jensen 给 \(E\rho^k\le EH^k\)。两个原 base spins 独立，原非负 source Wick 界给 \(E M^{2r}\le(2r-1)!!V^r\)。二项展开和 \((1-z)^{-1/2}\) 两个级数相乘，得到精确 \(k!\) ceiling。\(k=2\) 另保留真实四阶矩，给 \(E\rho^2\le2-\delta\)。Cauchy 的 \(EM^4\ge V^2\) 与四阶铁磁不等式一起给 \(0\le\delta\le1\)。因此 WPV14 全部范围成立。

一副本在 fixed components 上的四阶矩是 \(3(\sum a_C^2)^2-2\sum a_C^4\)。与 \(EM^4/V^2=3-2\delta\) 对比，得 \(t=E T_4=3\upsilon/2+\delta\)。另一方面 \(P_+=(M_1+M_2)/2\)、\(P_-=(M_1-M_2)/2\) 使用互不重叠的符号集合，给出 \(4E[P_+^2P_-^2\mid\mathscr F]/V^2=\rho^2-d^2\)。未条件化后用两副本独立性，精确得到 WPV16 的 \(1-\delta\)，故 \(s=E d^2=\upsilon+\delta\)。由 \(\upsilon\le1-\delta\) 得 \(s\le1\)、\(t\le3/2\)、\(s\le t\le3s/2\)。

这些原 base moments 不是 selected averages。所需 BFV 部分在 WPV 中完整重证；BFV 的新 fragment identity 不是 whole-pool 上界的替代证明，FNC/HV 的 theorem 也不是此链必需输入。

## 6. Source-biased Cauchy 的每一因子（WPV17–18）

\(|d|\le\rho\)、\(a_\star^2\le T_4\le\rho^2\) 都逐配置成立，包括 countable supremum。隐藏 marks 后的 source bias 保留一份 \(\rho\)：\(E_{\overline P}d^2=E_{\mathcal B}\rho d^2\)，而不是 \(E_{\mathcal B}d^2\)。

第一 Cauchy 用 \(|d|\) 与 \(\rho|d|\)，第二用 \(\sqrt{T_4}\) 与 \(\rho\sqrt{T_4}\)。它们分别给 \(\sqrt{sE\rho^2d^2}\) 与 \(\sqrt{tE\rho^2T_4}\)。两个末因子均不超过 \(E\rho^4\le24\)，所以正是 \(E_{\overline P}d^2\le\sqrt{24s}\)、\(E_{\overline P}a_\star^2\le\sqrt{24t}\)。

然后才在同一 \(\overline P\) 上分别与 \(Z\) 做 Cauchy，使用 \(E_{\overline P}Z^2=E_P[j^2W_E^2/\lambda^2]\le B^2L_E^2\)。由此 \(|\mathcal J|\le BL_E24^{1/4}(s^{1/4}+2t^{1/4})\)。没有独立性假设，没有把原 conditional completion 换成均匀选择。整个 \(\mathcal J\) 的上界由四符号展开新支付，不依赖反转 RPF 的下界。

## 7. 对数增强及常数（WPV19–23）

由正项 Tonelli 和每阶 \(k!\) 界，\(E[\rho^3e^{\rho/2}]\le\sum_{k\ge0}(k+3)!/(k!2^k)=6/(1-1/2)^4=96\)。交换与常数正确，无需先假定 exponential integrability。

对 \(0\le X\le\rho^2\)、\(EX\le x\)，在 \(\rho\le L\) 上贡献至多 \(Lx\)，其余至多 \(E\rho^31_{\rho>L}\le96e^{-L/2}\)。\(x=0\) 时 \(X=0\) a.s.；\(0<x\le3/2\) 时 \(L=2\log(96/x)>0\)，且尾项恰为 \(x\)。所以 \(f(x)=x[1+2\log(96/x)]\) 成立。

对 \(d^2\) 取 \(x=s\)，对 \(T_4\) 取 \(x=t\)，再与先前 \(\sqrt{24x}\) 上界取 minimum，得到 WPV21–22 的 \(h\) 及外面的 square roots。没有把 bound for \(T_4\) 当作 \(a_\star\) 的一次方矩。

在明确范围上 \(f'(x)=2\log(96/x)-1>0\)。\(f(cs)=cf(s)-2cs\log c\le cf(s)\)，其中 \(c=3/2\)、\(s\le1\) 保证 \(cs\le3/2\)。因此两条独立 envelope 的 minimum 正是 WPV23 的 \(C_4\)、\(C_{\log}\) 系数。\(s=0\Rightarrow t=0\) 的零约定成立，\(f(s)\to0\)；小 \(s\) 量级为 \(\sqrt{s\log(1/s)}\)。标准 cutoff 方法与 selected 对当前实验的具体应用信用分开保留。

## 8. 真正的原池二阶成本（WPV24–27）

GM6 的固定物理 tuple 恒等式保留 joint two-hit indicator 和非负 \(B_K(u,v)^2\)，并无 distinctness 限制。乘原 generating \(\pi(a,b)\) 后，源 correlation 正确消掉；两右项分别求 \(a,b\) 和，给 \(2G(u,v)F_uF_v/V\)。再按原未平移 \(w_uw_v\) 求和就是 WPV25。\(u=v\)、与 generating mark 碰撞时原倍数也正确；这里没有进行 IIC 或相对 root 极限。

实际 critical homogeneous \(G\) 为 covariance 的 positive definite 函数，lattice Gaussian Fourier transform 非负，所以 \(G*w_R\) 正定且绝对值不超过其零点；再由逐项非负得到 \(0\le F_u\le\lambda_R\)。此 GM5 合同对全实 \(R>0\) 成立。它没有被搬到任意有限盒、删图或变化 coupling 上，亦不是 SSG31 的反向下界。

SP/PPD coarse parity record 下，queried double-even 两整数零计数概率各是 \(\operatorname{sech}J\)，故 union-positive 概率 \(p_{\rm D}=\tanh^2J\)。每个 exterior pool vertex 有一条原 queried anchor edge；其真 bit 开放便进入 \(T\)。于是 \(E_\xi W_T\ge p_{\rm D}W_E\)，条件 Jensen 后是 \(E_\xi W_T^2\ge p_{\rm D}^2W_E^2\)。再用真实 \(T\subseteq K\) 和 WPV25，才得 \(L_E\le\sqrt2/p_{\rm D}\)。

这里的 padding 在 coarse 未选 law 上积分，不能在 full integer record 下重新声称 bits 随机。实际 \(j\) 没有进入该 pool norm；\(j\le B\) 只在后面的原测度 Cauchy 中使用。Target prior 在未选边际／原 nominal pool norm 中归一，并未在实际 \(Z\) 中去掉。

代入有限 \(L_E\) 公式就得到 WPV1、27。\(p_{\rm D}=\tanh^2\beta_c\) 是固定原模型常数，\(R\ge1\) 每一实值使用相同界，无需 Binder collapse 或新的 susceptibility-rate 假设来先取得此不等式。

## 9. 固定质量、可变成本与 liminf（WPV28–30）

\((\sqrt2\,24^{1/4})^4=96\)，故把 WPV1 与 \(t\le3s/2\) 联用再四次方，得到 \(s\ge p_{\rm D}^4|\mathcal J|^4/(96B^4C_4^4)\)，不是相反方向。假设 \(B>0\) 明示，\(B=0\) 后面另处理。

对 WPV29，先以任意正 slack 同时取得最终 \(m_R\ge m_0-\varepsilon\)、\(\mathcal J_R/m_R\ge j_0-\varepsilon\)，相乘后用 WPV28；最后让 slack 和 \(\delta_R\) 消失，便得所写 all-real liminf。它需要 actual positive normalized coefficient，bare positive completion mass 不够。

WPV30 每处除以真实 \(m_R\)，保留 \(B_RL_{E,R}/m_R\)。固定 model 上 unnormalized 衰减的充分成本是 \(B_R\sqrt{f(s_R)}\to0\)，normalized 则需 \((B_R/m_R)\sqrt{f(s_R)}\to0\)。增加 intensity 还要保留后面的 \(\alpha_R\)。没有声称仅 \(s_R\to0\) 能压过任意增长成本。\(m=0\) 时非负 \(j\) a.s. 为零，只形成零 unnormalized measure；不定义 \(\mathfrak F/m\)。

## 10. 原 Gaussian 观察、分母与最优预测边界（WPV31–33）

\(\sqrt{w_z/W_E}\) 的系数向量 norm 为一，逐 observation 仍是原 \(\sqrt{\alpha w_z/\lambda_R}\) profile；聚合只是记录可测统计量。条件于 record 和 spins，两个噪声独立标准 Gaussian，信号是 \(\sqrt{\alpha/(\lambda_RW_E)}M_{E,i}\)。没有输入 latent currents、\(q\)、\(\Omega\) 或池外 spins。

Noise 平均只留下两个信号乘积，所以 \(\int U\widetilde S_1\widetilde S_2d\mathfrak F=\alpha\mathcal J_R\)，单位、\(V\)、\(\lambda_R\)、\(W_E\) 都正确。Coefficient 本身不依赖 \(\alpha\)。

同样固定 record/spins，试验平方的条件期望是两个 \(1+\alpha M_{E,i}^2/(\lambda_RW_E)\) 的乘积，至少一。原 supported law 上 \(W_E>0\)，故 \(D_R\ge m\)。PPD 原 pool moments 另保证该分母有限。把 conditional expectation 在 \(\mathfrak F/m\) 下定义、但 energy 用 \(\mathfrak F\) 积分，Cauchy 的精确 lower certificate 仍是 \((\alpha\mathcal J_R)^2/D_R\)，没有多出或丢掉 \(m\)。

由 \(D_R\ge m\) 可上界这个特定 certificate 为 \(\alpha^2\mathcal J_R^2/m\)。固定正质量与有界 intensity 时它可随 \(s_R\to0\) 消失；\(\mathscr E_{\rm nat,pool}\ge\text{certificate}\) 本身不给 \(\mathscr E_{\rm nat,pool}\) 上界。也没有给 \(\int U^2d\mathfrak F\) 上界。全文保留了这两个不同结论方向。

## 11. 完整连接、全 source 与全实尺度（WPV34 和 Section 10）

先固定 finite source 和 finite physical marks，CFK F15–16 用 current generating functions 和 finite-edge tightness 构造真实无歧义 critical integer laws。随后 F17–18 将 raw-component exit 通过原 source-biased augmented marginal 转给已有 base colored-FK 非贯通；先固定 exit box，再增大外盒，最后送 exit box 到无穷。不是从 cylinder TV 直接通过完整 connection。

有限完整 component 的内部整数和完整零边界是 finite-edge 事件；极限 components 有限使这些 countable complete-record masses 总和为一，才得到 F19 的完整记录 TV。Coloring 用真实 complete raw components；augmented 输出的 density 还需要 base complete FK root components 的独立通行和固定 source 的有界密度截断。CFK main/review 对这些步骤分别证明，WPV 的采用顺序与其一致。

真 residual finite-deletion kernel 沿用 SSG/原 ordinary completion 合同；不需要新的 growing-hole uniformity。Infinite background 的实际 completion/selector 在 law 构造后直接定义，不把 numerical cap、likelihood threshold 或被选 density 通过未付的弱收敛。

固定 \(R\) 后 \(w_R\in\ell^1\)。两对 marks 全在 \(A\) 的概率是 \((V_A/V_R)^2\)，条件 current law 与 source coefficients 无关。因而真实两-prior tail 是 \(1-(V_A/V_R)^2\)，不是单 prior 的 \(1-V_A/V_R\)。这是同一背景、共同 appended maps 的比较；不比较两个重新定义了 caps 的实验，也不是 growing-volume 全整数配置 TV。

在同一 complete partition 上，逐 component 的平方差至多 \(2W_R(a_C-a_C^A)\)，求和得 \(2W_R\varepsilon_A\)；sup 差也被此界控制。四次方差用 \(4W_R^3(a_C-a_C^A)\) 求和。Signed quadratic numerator 用同一绝对界。加上 \(V_A\to V_R>0\)，WPV34 正确支付 \(\rho,d,T_4,a_\star\)，不需 supremum attained。

四符号级数的绝对总量被 \(W_R^4\) 控制，pair 项非负；Tonelli／dominated convergence 合法。另有直接 \(|F|\le W_R^2W_E^2\)，故所需 ratio 至多 \(BW_R^3/(\lambda_RV_R)\)，不存在隐藏的 inverse-pool moment。Gaussian 聚合由 squared coefficient norm 一在条件 L2 下构造，信号绝对可和；PPD 原 pool moment 提供积分平方的控制。

这些都是 fixed \(R\) 的原 law、full source、selector 和 observer 先构造的结论；之后才让 \(R\to\infty\) 遍历全部实值。WPV14 和原 Gaussian pool norm 每个实尺度均有效，没有 integer-only、subsequence、IIC、moving root 或 source-window 替代。

## 12. 来源、信用及非数学接收精度

本人本次完整读了 main393、roles65、request23、execution21、readback11、opening23，以及 root formation92／freeze58。作者 source-manifest 全36 records/all fields 已结构读；作者 integrity 只读全部非重复 headers 与7 packet headers，没有把179旧子记录核验或语义阅读继承为本人行为。收到 helper290 LF 只核字节，不读作程序、不执行/import/source。

34 个 source objects 与本人已冻结 prep 逐字身份吻合；其中19个旧数学正文／完整审稿共4474 LF 原已亲自完整读取，本次按需重读795 LF，范围逐文件记于 coverage。另2个当前 root formation 对象正式 handoff 后全读。没有用作者或旧 reviewer 的读域冒充自己的读域。

Root 的 four-sign／whole-pool source-biased chain 与 selected 的有限负号校准、log cutoff 应用、展开和限序补充均清楚标明。旧 SSG 的 new-proof author 仍为 selected；root 旧协调身份没有被新 WPV coauthorship 回写。经典方法不冒称新方法，也没有对未读 MCE/MGC/RG 或全库文献做 novelty 认证。

唯一接收精度事项是 root handoff 写 opening24 LF，而实际作者文件与作者 freeze 都是 **23 LF**；本人已报告，root 已承认协调计数笔误。这不是候选字节 mismatch、数学问题或作者修补请求；所有 frozen objects 保持原字节。

BFV 的独立审查在本次早期 intake 尚未正式交给本人。随后 root 只通报已冻结、正在接收的 status，并未随该消息交付其正文；本审查未把那个状态算成已读 source 或票。若正式晚到交付，实际读取与身份另立 post-intake 记录，不回写 prep／作者形成／早期 intake。

在本报告全部数学判断完成之后、最终冻结之前，root 正式交付 BFV 完整旧审。本人随后全文读其 review163、scope85、execution65、readback51、opening13、failure158；必要 metadata 范围逐件记入 post-intake-bfv-review/reception.json。2026-10-12T07:31:08.994688 UTC 自写 UV 核9个指定成员、freeze 本身、8个保留副本与2个 WPV 原 source 对应，全部0差异。该 scoped PASS 属于 source_response 的原 BFV 一票，本人新增 BFV 票0；它与本次已独立核过的完整字段矩、原 source-bias、GM/SP 及不反转根下界方向一致，没有改变 WPV 数学或增加修补。194子绑定、200/206原审者深查及root240检查未继承；BFV作者接受此刻未正式交给本人。

## 13. 验证与最终边界

实际 intake 已核 WPV45 bound／46 fileset、36 original/copy／明确 original binding、34 个本人先前 exact-source matches、12 个 retained 对象及7个旧 freeze header，全部0差异。深层作者179与本人prep100全体子绑定没有新重演；对应完整当前读域和字节对象覆盖另表给出。数学检查全部解析，没有运行数学程序或任何收到 helper。

本报告认可的是所写 finite 与 original critical/all-real whole-pool coefficient 上界、其 log strengthening 和有条件 necessary variance floor，以及明列 nonconclusions。没有剩余必改／阻塞，也没有从本票增加一个原题已解或任一未读后续候选的结论。最终只读 freeze/postcheck 的实际时间和全部绑定身份以最终冻结工具结果为准。
