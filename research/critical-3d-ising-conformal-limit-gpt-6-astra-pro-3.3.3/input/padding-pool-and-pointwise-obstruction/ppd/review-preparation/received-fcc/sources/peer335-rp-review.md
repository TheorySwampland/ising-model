# 完整非作者审查：原完整 Gaussian 实验中的 root mass 相对传播

2026-10-09 UTC。Unit：Ising 3.3.5。开发编号：47。审查者：/root/gram_pair_review40。作者为 /root/complex_strip_author 与 /root；same_component_moment_check41 的推导和检查属于作者侧。本审查者未参与 RM 作者推导。以下判断覆盖冻结稿 RM1–RM33、全部未编号定义、论证、来源归属与范围说明。

**结论：PASS，未发现必须修订的数学或来源错误。** 本件是一张新的完整 RM 非作者数学审查票；不挪用 MS/RV 的旧票，不增加 FE/ID 或其他祖先的票，不是自然 35 的补充。原三维非高斯共形标度极限问题仍 OPEN。此结论在下述冻结身份上成立，正式交接以前须完成本审稿及 companion source 的最后全文自读回。

## 1. 冻结对象、实际亲读与审查边界

| 冻结对象 | UTF-8 bytes / LF / CR | SHA256 | Git blob |
|---|---:|---|---|
| batch47-root-mass-relative-propagation.checkpoint.md | 28000 / 404 / 0 | 3a8e978d8b30230420e7df557880e588be49189640b1b1e2c7ab9f05279523fb | 2eee0da9310d5cfbf6e2e97ec4a24cca905ec3ae |
| batch47-root-mass-relative-propagation.source.json | 26991 / 376 / 0 | aacd4b7f35815661b16ebbcd0d9f6d881b03b8f7b8ea97529ea333cabcc32f99 | 7fa9e54899237e6339cb7fb05731053223538378 |
| batch47-root-mass-relative-propagation.freeze.json | 13064 / 311 / 0 | ca279bda762f8028b52791800d4f71c965668144aa4908819795c3ae5ca42eab | fdeef2e68439356e720f1bfa6fce90f6fa15b345 |

本人先完整读 main 1–210、211–404，source 1–190、191–376，freeze 1–311；随后再次完整读 main 185–404、1–184。所有这些范围均无截断。此前本人完整 MS 五件、RV 五件及相同身份的必要祖先阅读明确复用，不冒称本次重新全文读了这些祖先。本次另新读 DE 232–371、FD 209–252；仅这两个有界范围，不是全稿。AGENTS.md 全 31 LF 及原题 input/problem.md 全 19 LF 均亲读；未读 AGENTS2.md。

本人新完整读 peer FE main 215 LF、review 139 LF、audit 72 LF，以及 ID main 260 LF、review 146 LF、audit 66 LF。随后通过 GitHub 只读获取六件在固定 commit 3f4424e14234e47fa5fc8c49252d5959a7e515cd 的全 UTF-8，逐字与这些已读缓存比较，六件全部相等。完整取得原文与完整数学审查是不同事项：此处数学上核定的是 RM 所需的 FE 局部计数／完整记录 TV、ID 有限孔洞及原 summable marked mixture 接口；没有为未采用的整个 ID 删除半群及六阶祖先重新投票。

新全文读 batch47-root-source-intake.json 204 LF 与 batch46-root-review-intake.json 209 LF，只核其来源和人员历史。记录内 root 的旧 UC、PM、Nishimori 或 primary 阅读不变成本人的行为。RM source 的 23 个 path/hash 绑定及 freeze 的 25 个绑定共 48 项均逐项核对 bytes、LF、CR、SHA256、Git blob；涉及 24 个不同目标。再计 freeze 本身、两件本人旧 RV 审稿、guide 与 problem，共核定 29 个目标身份。精确范围和每项指针见 plain companion filename：batch47-independent-review-source.json。

## 2. RM1–RM8：完整源、有效支撑和旧恒等式

有限图是任意有限铁磁耦合图，初态零场。源 X 使用所有 w_x≥0，不随观察集合裁剪。条件 q_iF_i≤αw_i 在 w_i=0 时要求 q_iF_i=0，不能除以 w_i。若 F_i=0，正耦合路径给出的 G_{ix}>0 下界说明 i 不在任何含正源的连通分量内；这些分量在任意混合符号场下仍因子化。根 F_k>0 时，删除其 singleton 不会改变这些其他分量，故其 c_i 和 δ_i^{\{k\}} 都是零。可以在完整记录中保留它们的观测，却不能把其任意大 q_i 计入有效块的 ρ。

在 I_*={q_i>0,F_i>0} 上 f_i=√q_i F_i 严格正，矩阵 \(\mathsf C_0\) 对称且逐项非负。RM8 的求和先用 q_jF_j≤αw_j，再以所有非负源项补足，得到 \(\mathsf C_0f\le\alpha f\)。有限维对称 Schur 检验因此给 ρ≤α。DSS Corollary 1.3 的任意实场协方差上界，加 FKG 下界，给 \(0\le C_{ij}(h)\le G_{ij}\)；对任意有符号向量，用绝对值和逐项比较便得有效块 op≤ρ。PSD 来自每个协方差本身，没有假设 full-minus-deleted covariance 为 PSD。

本人复用已完整核过的 NL/NW/MS 归一化：各域使用 \(2^{-|U|}\) 计数；删顶点和 incident interaction；被删自旋的均值延拓为零。原 \(\mathcal Q_k\) 的 endpoint 权重是 \(w_xG_{xk}/F_k\)，重复 x=k 保留物理 root，singleton 的未归一系数恰 w_k。因此
\[
 A_k=c_k-w_kr_{\{k\}}^2
 =F_kE_{\mathcal Q_k}[R_C^2\phi_k],\qquad
 a_k=F_kp_k
\]
与 RM3 一致。RM4 为同一隐藏 spin sample 的实际完整 Gaussian 记录。RM5 的 β、非负 K，RM6 的 cap 和条件 Doob–Meyer，RM7 的能量估计均正确复用 MS/RV；不是 RM 新发现，也不是把 current 平均移到平方外侧以后重写对象。

## 3. RM9–RM11：χ² 的方向和精确方差余量

删除根后的 rest law 是 ν，原 posterior 的 rest marginal 是 π，两者同场、同 rest 图。把根自旋按归一计数求和，得到
\[
 r^{-1}=\nu(\cosh H_k),\qquad
 d\pi=r\cosh H_k\,d\nu,\qquad
 L=d\nu/d\pi=(r\cosh H_k)^{-1}.
\]
有限耦合、有限实场使它们等价。这里需要的确是 \(\chi^2(\nu\Vert\pi)\)。其精确计算为
\[
 r^2\pi L^2=r\,\nu(\operatorname{sech}H_k)
 =\pi(\operatorname{sech}^2H_k)
 =E_h\operatorname{Var}(\sigma_k\mid\sigma_{\ne k})
 \le v_k.
\]
故 \(r^2\chi^2(\nu\Vert\pi)\le v_k-r^2\)，且后者非负。反向 χ² 不给这条公式。

对任意实单位向量 u，rest weighted spin \(s_i=\sqrt{q_i}\sigma_i\) 满足
\[
 u\cdot\delta_{\rm out}
 =\pi[(L-1)(u\cdot s-\pi(u\cdot s))].
\]
在 π 下 Cauchy–Schwarz，随后用 actual posterior covariance 的主子块 op≤ρ，给
\[
 |u\cdot\delta_{\rm out}|^2
 \le \rho\chi^2(\nu\Vert\pi).
\]
取 u 的上确界并乘 r²，得到 RM11。这个检验覆盖负坐标的 u、空 rest 有效块、未观察根及 q_i=0。没有把 π 与 ν 的协方差错误比较，也不需另一个 cosh 不等式。

## 4. RM12–RM18：同一 D 的抵消、条件传播和常数二

FKG 给 \(C_{kx}\ge0\)，且
\[
 D_k=w_k(v_k-r^2),\qquad
 A_k=D_k+\sum_{x\ne k}w_xC_{kx}.
\]
因此 \(0\le D_k\le A_k\)。以 DSS 得 \(c_i\le F_i\)，有
\[
 K_{\rm cov}\le\alpha(A_k-D_k),\qquad
 K_{\rm sing}\le\rho D_k\le\alpha D_k.
\]
两式使用同一个 D；相加恰消去它，而不是给两个各自的 A 费用。再加 root 项 q_kv_kA_k 得 RM14。F_k≥w_k；w_k>0 时 q_k≤α，w_k=0<F_k 时 q_k=0，故最后是 2α，所有 root 边界合法。

设 \(b_k=\alpha+q_k\)。有限图各场下 A、β、K 都有确定界；乘有限时域的有界指数因子后，随机积分部分是真鞅。\(e^{b_kt}A_k(t)\) 的漂移非负，A 的漂移非正，给 RM15。令
\[
 Y_t=e^{q_k\int_0^t v_k(u)\,du}A_k(t).
\]
其漂移介于 −αY_t 与零之间。两个条件不等式除以 \(\mathcal F_s\)-可测的初始因子即 RM16。不能把随机 \(\int_s^T v_k\) 移出条件期望，也不能用零场平均 root variance 替代它。

从条件身份的 s=0 情形和 \(EA_T\ge a_ke^{-b_kT}\)，得到 \(E\int K\le a_k(1-e^{-b_kT})\)。RM7 再给 β 能量不超过 \(a_k^2(1-e^{-b_kT})\)。用 \(\beta_{ki}=2F_k\sqrt{q_i}E_{\mathcal Q_k}[R_C^2\phi_k\delta_i^C]\) 除以 \(4F_k^2\)，恰得 RM17 的 \(p_k^2/4\)。时间因子出现一次；current mean 保持在平方内。p_k=0 时 A、β、K 均零，但 c_k=S_k 可能正；F_k=0 时不定义归一 Q，只保留未除法零式。

RM18 可直接用两自旋关联 θ 手算：F=1+θ，r_single(0)²=1−θ²，a=θ(1+θ)，p=θ；weighted G 的顶特征值是 α。零场 δ 和三阶 cumulant 为零，root drift 为 αθ，另一个 site 的 covariance drift 为 αθ，合为 2αθ。因而 K/A=2α/(1+θ) 在 θ>0 时趋向 2α。这个家族证明通用相对漂移常数的尖锐性；θ=0 不作 0/0 运算，也不据此否定原格上的平均四阶预算。

## 5. RM19–RM20：旧原 law 与 Gaussian calibration 的准确归属

本人新读 DE 232–371 中 Gaussian 正谱中心最大值及旧 ID 采用段，也新读 FD 209–252 的原 q 与有限／完整 posterior 范围。对每个先固定的实 R≥1，保留原 \(w,\lambda,q,F,V,X\)。高斯 Fourier 权非负与自旋 covariance 正谱使 \(F_i\le F_0=\lambda\)；原 lattice w_0=1 给 λ≥1，G≥0 给 F_i>0。有限 free 图的相关受原 G 控制，所以 \(F_i^H\le F_i\)，同一 q 在所有 H 均满足 α=1。没有 λ_H，也无全场 X 的不可见部分替换。

FE/ID 接口确是旧结果。所需局部整数计数公式 FE15 的删除 interaction 指数是负号，只有一个 g_H(A) 分母；有限 parity paths 给其正下界，FE16 给有限计数 tightness。局部计数 TV 加完整有限 marks 的不逃逸截断，得到原两条 current 的完整记录 TV。RM 只需定性接口，不需 source-path 常数对移动源一致。本人直接核过 [ADC v4 §3.2](https://arxiv.org/html/1912.07973v4) 的两 current 有限源无限体积陈述及 footnote 3；[ADS v3](https://arxiv.org/html/1311.1937v3) 的 C1–C4、Theorem 1.2 与 Corollaries 1.4–1.5 对 nearest-neighbor 三维临界态的适用范围也亲读。它们的整个证明未被重新全篇审计，ADC 的四维 Gaussian 标度结论不是输入。

ID4 的有限 hole 用两颜色 incident-edge 全零事件实现，其概率至少 \(e^{-2\beta_c|E(F)|}>0\)。把这些边的端点加入 physical marks，完整记录便决定条件事件，TV 可在其正极限概率下传递。Spin law 则是有限正 interaction-removal reweighting 后删去顶点。对于 compatible fixed sources，用孔洞外有限 parity paths 保持正 normalizer；不 compatible 的 sector 以未归一零质量处理。这足够构造每个固定有限 C 的真实 free complement。

ID10 的系数 tail 可在固定 R 下按有限 ordered tuple list 截断，故原 summable mixture 的完整记录 TV 正确。ID13 pair-plus-vacuum 的第二 endpoint y=k 的概率是 \(w_kF_k/V\)，条件 x 权重恰 \(w_xG_{xk}/F_k\)。这是 RM20 的 Q，没有同时固定两个 endpoints，没有增加 vacuum，也没有把高斯无穷 support 理解为无穷多个同时存在的 physical slots。反复标签和 singleton 事件是同一 ambient-independent record 函数。旧 DE Section 6 已有这个 fixed-root Q 接口，RM 未重新认领其存在。

## 6. RM21–RM25：有限孔洞的 ℓ¹ 倾斜与实际完整路径密度

对固定有限 C，M 与 M_C 是已定义概率态中的归一指数矩。若 h∈ℓ¹，它们在 \(e^{-\|h\|_1}\) 与 \(e^{\|h\|_1}\) 之间，所以 R_C 有 RM21 的统一于 C 的指数包络。固定阶坐标导数由有界 spins 与分母下界控制。先截断 field 和 source，再过有限 spin cylinder 极限，最后去掉确定性 tail，可同时处理 source covariance 与固定坐标导数。

在 countable finite-record 空间上，Q_H 的 TV 加固定 C 的点态收敛及共同包络，传递 current 平均。可以先取有限记录子集控制尾概率；不需要一个对所有 C 通用的外盒阈值。RM22 的 singleton raw ratio 是插入根后局部 cosh 期望的倒数。有限 spin reweighting 给
\[
 r_k(h)=r_k(0)\,M_{\{k\}}(h)/M(h),
\]
故 raw singleton、S、A、a=Fp 及原 score 恒等式全部同归一传递。没有无限 partition quotient。

对固定 R，Gaussian 权给 \(A_q=\sum_i\sqrt{q_i}<\infty\)。Brownian 最大值的共同有限期望使 \(\sum_i\sqrt{q_i}M_i^T\) 几乎处处有限，uniform absolute convergence 给连续 ℓ¹ 路径。Jensen 使用确定权 \(\sqrt{q_i}/A_q\)；其指数矩上界有限，不需要 M_i 之间的额外耦合假设。A_q=0 使用零场，不作除法。

条件于原 spin sample，漂移向量 √q_iσ_i 的平方范数为 \(\sum_iq_i\)。有限 Gaussian 指数密度及 RM23 的可积包络，使完整密度保持总质量一，并在每个有限路径 cylinder 上给原 shifted Brownian law。再平均原 μ，得到 RM24。该方法定义的是原实验的完整路径测度，terminal field 给同一 posterior μ_h；不是通过假设一套无限维 innovation SDE 来定义实验。

删除 C 的比较实验仍保留全部 output coordinates，仅在 C 上改为无信号。其指数补偿缺少 q(C)，所以
\[
 \frac{L_T^C}{L_T}=e^{Tq(C)/2}\frac{M_C}{M},
 \qquad R_C=e^{-Tq(C)/2}\frac{L_T^C}{L_T}.
\]
RM25 的符号和系数正确。外层期望仍为 actual law，不能换成这个比较 law。

## 7. RM26–RM29：条件身份、原均值内平方和全 V 归一

所有 H 使用相同 q1_H，并在同一 reference Wiener 空间附加 H 外的独立纯噪声。对每条满足 RM23 的路径，有限 spin／hole／source／current quantities 和 L_{H,T} 收敛；共同指数包络的每个固定幂都可积。

确定界逐项成立：中心化 X 至多 2W，两个中心化 spins 各至多 2，故三阶 cumulant≤8W；S≤W、|δ|≤2，给 |β_{ki}|≤12W√q_i。root 项至多 Wq_k，其他 site 的 c_iC_ki 与 Sδ_i² 至多 W 和 4W，合成 K≤5WQ。因此 fixed-coordinate convergence 加 \(144W^2\sum_{i\notin J}q_i\) 的平方尾界，给 β 在 time/path ℓ² 中的强收敛。K 的非负项同样有可求和尾控制。

有限 conditional identity 可乘任意有限坐标、有限过去时刻的 bounded test G_s；把未用纯噪声并入过滤不会破坏它。以 L_{H,T} 转成同一个 reference expectation 后，逐项 dominated convergence 得 RM27。此类测试生成完整过去 path sigma-field，monotone class 扩展到所有 bounded \(\mathcal F_s\) 测试；正密度使完成化不改结论。因此传递的是完整条件身份，不只是从零时刻的无条件均值。

同一办法传递 RM15。RM16 的随机因子被 \(e^{q_k(T-s)}\) 控制，v_k^H 有界且点态收敛，使其时间积分收敛；故精确的条件随机因子版本也传递。未要求 finite-prefix innovations 等于 complete-record innovations，没有声称 countable stochastic integrals 的收敛或构造新的 countable SDE。

先以 fixed-coordinate 方式识别
\[
 \beta_{ki}=2F_k\sqrt{q_i}E_{\mathcal Q_k}[R_C^2\phi_k\delta_i^C],
\]
再利用上述强收敛传递平方及求和。因此 current 平均一直在平方内。每个有限 T 完成以后才对非负时间积分送 T→∞。所有 R 均先固定；W_R、Q_R 和 A_q 的包络可以依 R 增长，不产生 uniform-R current-TV 速度。

原 q 下 α=1，root q_k≤1。非负 Tonelli 求和及
\[
 \sum_kq_kF_k^2p_k^2\le\sum_kq_kF_k^2
 \le\sum_kw_kF_k=V
\]
给 RM29 恰为 \(1-e^{-2T}\)，无漏失 4：β 能量中的 a_k² 已在前一步，root current score 中的 1/4 对应 β=2F√q score。归一量是完整 V，不是 \(\mathcal T_0=6VJ\)。

## 8. RM30–RM33：半凸性与二次小时间界

在有效 observation coordinates \(h_i=\sqrt{q_i}z_i\) 上，a_k>0 意味正组件和至少有一个正系数；全部有限实 z 下 R_C>0，故 A_k>0。其他 source-free 连通块完全因子化并在 ratio 中抵消，其无界率不进入这一步。

每个 log R_C² 的 Hessian 是两份 weighted spin covariance 之差的两倍。两份 covariance 分别 PSD，actual covariance op≤ρ，故
\[
 \nabla^2\log R_C^2
 =2(\mathsf C_{\Lambda\setminus C,h}-\mathsf C_{\Lambda,h})
 \succeq-2\rho I.
\]
对正有限和取 logarithm，Hessian 多出 log-gradient 的加权 covariance，此项 PSD。因此 log A_k 同样下界 −2ρI。此处对系数作导数计算是数学恒等式，没有在预算中改变原 Q。

当 ρ>0，沿 \(\nabla\log A/(2\rho)\) 位移，半凸性给
\[
 \log a-\log A\ge\frac{\|\nabla\log A\|^2}{4\rho},
 \qquad
 \|\beta_k\|^2\le4\rho A^2\log(a/A).
\]
使用 \(\log(a/A)\le(a-A)/A\) 后即 RM31 的两个后继界。没有错误使用凹性方向；实际需要下 Hessian 界和全域上 cap A≤a。ρ=0 时零场有效 covariance 对角是正 q_i，因此有效块没有正率，β=0。a=0 使用先前零支撑解释。

取期望后 \(EA(u)\ge ae^{-bu}\) 给 \(E\|\beta(u)\|^2\le4\rho a^2(1-e^{-bu})\)。时间积分除以 4F²，得 \(\rho p^2\psi_b(T)\)；\(\psi_b(T)=\int_0^T(1-e^{-bu})\,du\le bT^2/2\)。又 ρ≤α、b≤2α，故 ρb/2≤α²。与 RM17 合并得到 RM32 的 minimum；没有把两条界相乘，也没有再平方小时间因子。b=0 的连续取值 ψ_0=0 与零漂移、零有效 score 一致。

同一强 score 极限传递该不等式，原 α=1 给 root \(p_k^2\min\{(1-e^{-(1+q_k)T})/4,T^2\}\)。以 q_k 对未归一 β 能量求和，使用同一 \(\sum q_kF_k^2p_k^2\le V\)，得到 RM33 的 \(\min\{1-e^{-2T},4T^2\}\)。全部常数及 min 的先后方向正确。T=0 恰零；这仍是时间积分的一阶 field derivative 费用，不是即时第四张量界。

## 9. 来源、真实历史和原题缺口

本次官方 primary 阅读均为有界：ADC renderer 284–353、149–205，实际需要 definitions 289–337、footnote 3／无限体积式 338–344 与 model 178–191；ADS renderer 114–231、51–124、189–260，实际需要 C1–C4、Theorem 1.2、nearest-neighbor reflection-positive 条件与 Corollaries 1.4–1.5。没有完整论文 byte identity 或整个非渗流／critical continuity／reflection proof 的新全篇审计声明。DSS Corollary 1.3 复用本人 GL/RV 时对官方 v3 的已记载范围；χ² 证明不引入新的外部相关不等式。

原 main/source 的 unfrozen、pending 等文字是作者交接时的历史状态，后续 root freeze 已明确冻结精确对象；本审查不改旧稿。初稿 354 LF、后加 RM30–RM33 的 404 LF、root 实质共作、child 的两个作者侧全稿核查及各自有限 source 范围均按 source/freeze 保留。本审查不把 root intake 中尚早的 35 状态更新成后来事实，也不采用其 UC／Nishimori 搜索。DE 旧段如实存在历史数学 checker 记载；本人只读该历史文字，从未执行旧 tests 或把其数值当证明。

本人本次有一次组合结果展示限制：FE audit 返回内容被展示层截短，ID audit 结果被略去；两个命令本身成功。随后分别完整展示 1–72 与 1–66，均无截断，补齐真实亲读。FE/ID 主稿与审稿显示完整；六件 remote UTF-8 字节比较成功。除此之外，本次 RM 审查截至写稿前没有工具失败、未解释身份差异、数学程序或旧 checker 运行。作者与 root 记录中的失败归其本人，不冒记成本人行为；本人既往 35/RV/MS 事件保留在其原审稿来源中，不重新清零。

对原题全 19 LF 的重新核对表明，要求仍是指定三维 nearest-neighbor critical free state、一个固定 \(\Delta_\sigma\in(1/2,1)\) 与 c>0、无子列的全部 a↓0 在 \(\mathcal S'\) 中收敛、所有实 Schwartz 混合矩、scalar OS 公理、至少一个非 Gaussian 测试、离对角光滑并规范化的二点函数，以及包括 special conformal transformations 的完整 Möbius covariance。RM33 没有证明这些尚缺环节。RP5 的原 moving Hessian／Gram square 及初始第四能量分母仍未付，任意 marks、源敏感相对四阶张量和正 macroscopic fourth amplitude 也未付；不能把完整 V 的绝对界称为 T0/J 相对闭合。

本次只新写本审稿及 batch47-independent-review-source.json。所有数学手算；工具只用于只读来源获取、文本／JSON／UTF-8／hash／path 元数据与这两件新文本写入。没有 canonical、冻结件、其他 unit、guide 或远端写入；旧后台是否结束、旧未发布工作是否恢复仍 UNKNOWN。完整自读与最终两件身份随正式 handoff 交付，审稿来源不嵌自己的自哈希。
