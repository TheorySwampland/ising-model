# TPL-author-v1：完整非作者、非盲审查

Ising **3.3.9**；2026-10-12 UTC。新数学作者：**/root/repeated_sector_bounds**。本次唯一完整非作者审者：**/root/overlap_subdivision_review**。本 unit root：**/root（Lacia）**。

**最终数学判定：PASS。** 本票完整覆盖 TPL1–27、全部未编号证明、端点约定、原法则、有限量词、来源和整个 author-freeze。0 必改数学、0 blocker、0 候选修补。§9.2 给一项不改变数学或冻结正文的来源定位解释：FC11 提供四权参数化与端场居中步骤；TPL4 的任意两端区域最大性还使用本稿直接写出的 DSS 比较，不能把 FC11 单独转述成已经逐字陈述该任意区域不等式。

这是一张新的整体 TPL 票。旧 RSM、TS、GM、PLM 或其他来源不因此增加票。本次通过的是原实际输出下的两端有效相互作用损失及其原 Gram 乘子、累计界；一般正时间质量和完整 signed moving remainder 仍未支付。

## 1. 精确对象、实际指定与阅读

所有路径以 /workspace/scratch/8adc72944d9b/ 为根；下列两件均为 0 CR、0 NUL、有末尾 LF。

| 对象 | B / LF | SHA256 | Git blob |
|---|---:|---|---|
| two-port-coupling-loss-actual-gram-multiplier.md | 23055 / 528 | 29e665c5509d2a76a5f636bd51012b00ff7e67e92effdbb4a083fd5618c1726f | be30929ede2fbfe69682e872befd50c1dc91a527 |
| two-port-coupling-loss-actual-gram-multiplier-author-freeze.json | 31636 / 525 | 2c4dc637637ecf21232abcfb066f55d8b61348af8c7d9b5fc33de976eb806c29 | 411180d0ae58b4275fef688ec7dc14c87774b8b4 |

作者报告先完成最终自读和 23:38:54.707992 UTC 的 31 路径末守卫，才正式交付。Root 随后才指定本人为唯一完整非作者审者。本人于 23:41:17.308666 UTC 实际核对两件 SHA256/Git 与文本身份匹配，随后首次分别单次完整读主稿 528 LF（8e33fc）及 freeze 525 LF（079874），均无截断。

本人未参与 TPL 形成，没有收到或提供其新公式、证明、修补，也未打开其两个历史 coupling-loss checkpoint 正文。其身份只用于保护。本人的另一条分离 native marks 形成尝试已先保存为独立未闭合节点并暂停；该节点不属于 TPL 数学来源。

本人是旧 RSM、GCL、SCF、CCS 等完整审票作者，也是 NRK、NNK 等 native 路线的数学作者。TPL 作者曾独审本人另件 NRK/NOM 等。Root 正独审 NNK，但其票未交付，本人未打开形成中的 NNK 审票，也未预写 NNK 接收。这些角色全部分开：本票是 TPL 的非作者、非盲完整审查，不声称双方与全部祖先互不相关。

本轮新语义阅读的准确范围见 §9。作者 freeze 内列出的“作者实际读深”是其历史声明，不能作为本人的操作记录。本人未执行数学程序、收到的 helper 或旧诊断脚本。

## 2. 原实验、两端定义和势的非负性：TPL1–4

### 2.1 原观察法与全部坐标

I={i:q_i>0} 包含所有原观察坐标，s_i=√q_i σ_i。零场 spin flip 给 E_0 s=0，因此 A=Cov_0(s) 的对角为 q_i。ρ 是这个完整 A 的范数，显式假设 0<ρ≤1；它没有被仅在有源块成立的适配替代。

给定原 spin，O_t 的 Gaussian 平移密度因子是 exp(z·s−t||s||²/2)。||s||²=Σq_i 与 spin 无关，所以整条过去观察的充分统计量是 O_t，后验只含 z·s。原观察滤过中的 drift 确为 m(z)=E_zs，生成元为 Δ/2+m·∇。这不是辅助参考 Gaussian 的 drift。

q_i=0 时相应物理 spin 和 source 仍存在；不活跃输出可以边际化。无源但被观察的独立块仍在 I、A 和原输出里，必须满足完整 ρ 假设。Σq_i 在固定有限模型中有限，但全文没有使用它的一致上界。

### 2.2 完整物理两端区域

B 可以为空、不连通或有任意多环。所需条件仅是：从 B 到其外部的每条正物理边，都接在指定的两个不同端点 a,b。H 必须保留全部 B 内部边及 B-to-port 边，排除原 ab 直边。这保证固定端点后 B 与其余外界分离，又不重复计算 ab 耦合。

四个 Z_B(z;e) 都严格正，其对数在基底 1,ε,η,εη 中的分解唯一。零场 flip 消去两个线性系数；端点的零场相关为 tanh K(0)，故 K_0=atanh g。有限耦合保证完整 spin 支撑，g<1。允许 g=0、无接触和 B=empty，不出现无定义 inverse。

取 Y=σ_a+σ_b，零场下
\[
 E_H(\sigma_i\mid\sigma_a=\sigma_b=+1)
 =\frac{G^H(i,a)+G^H(i,b)}{1+g}=c_i.
\]
这由展开 (1+σ_a)(1+σ_b) 并消去奇阶均值直接得到。旧 TCP3/TS TP3–7 的 α_i、β_i 给同一 c_i=α_i+β_i；正 pin 和 FKG 使 0≤c_i≤1。TPL 不把旧零率 current 消元推广到正率内部。

### 2.3 K 的范围

任意固定内部实场下，H 上两端 spin 的 FKG 相关非负。对四个严格正的两端权，它等价于交叉乘积大于等于反向交叉乘积，因此 K(z)≥0。

把两端外场选为 −ell_a(z)、−ell_b(z)，两端边际恰居中，其 covariance=tanh K(z)。这是在同一个有限 H 上添加确定外场，DSS Corollary 1.3 给 tanh K(z)≤G^H(a,b)=g。atanh 在 [0,1) 递增，遂有 0≤K(z)≤K_0，亦即 TPL4。

这只比较任意场与零场上限，没有比较两个非零场，也没有推断 signed field 随倍率单调。g=0 时 K、e_B 都恒零。TPL1–4 通过；FC11 的准确方法归属另见 §9.2。

## 3. 原 drift、平方影响和自界：TPL5–9

固定两端 spin 后，原全部外部输出只改变这四种 pin 的后验概率 p_e，不能改变条件 B 法。因此 m_B=Σ_e p_ev_e 是原后验的真实混合，而非另选的独立输出平均。

B 上混合 pin 的附加场位于 −b 与 b 之间，b_i=J_ia+J_ib≥0。有限场序给 v_{--}≤v_e≤v_{++}，故 m_B 逐坐标也处于这两端之间。DSS Theorem 1.1 允许任意实背景场 u、非负增量 b；在原输出坐标乘 √q_i 后得到
\[
 0\le(v_{++}-v_{--})_i\le2\sqrt{q_i}\,c_i.
\]
没有要求 u 非负，亦没有在 current support 上使用 FKG。

零场 H 的 B 观察 covariance 是 PSD，且逐项不超过原 A 的 B 主子矩阵。对任意有符号向量先取绝对值，就有其二次型≤ρ||v||²；这里得到的是范数上界，不是声称一个任意 covariance 差为 PSD。

Cov_H(s_B,Y)=(1+g)(√q_i c_i)_i，Var_H(Y)=2(1+g)。对每个单位向量 v 应用标量 covariance Cauchy–Schwarz，再取上确界，给
\[
 (1+g)^2\eta_B\le2\rho(1+g),
 \qquad \eta_B\le\frac{2\rho}{1+g}.
\]
这独立核准 TPL7 的分母和常数，不曾以 Σq_i 代替平方影响。

每个 pin 的 C_e=Cov(s_B|e,z_B) 仍是诱导 B 上任意实场的 covariance。DSS 加零场 domain comparison 给 0≼C_e≼ρId。对四个 Hessian 按其原符号相减，
\[
 \nabla^2e_B=\tfrac14(C_{+-}+C_{-+}-C_{++}-C_{--})
 \preceq(\rho/2)Id.
\]
全空间上的 Taylor 上界可沿 −2∇e_B/ρ 使用，结合 e_B 全局非负即得 ||∇e_B||²≤ρe_B。既未要求 e_B 凸，也没有把仅有上 Hessian 界误当成下界。

为独立核生成元，逐个 pin 有
\[
 \mathscr L\log Z_B(z;e)
 =\tfrac12\sum_{i\in B}q_i+\tfrac12\|m_B\|^2
       -\tfrac12\|v_e-m_B\|^2.
\]
按 e_B 的四个对数系数相加，前两个共同量都取消，恰得 TPL9 的 1/8 和两正两负平方。对每个坐标 l≤m≤u，
(l−m)²+(u−m)²≤(u−l)²；丢掉两个已知带负号的平方后，再用 TPL6，得到 Le_B≤η_B/2。

这个计算没有逐项丢掉正量来取得上界，也没有声称 Le_B≥0。未观测坐标和无两端影响的观测分量在共同 trace 取消中照常保留。TPL5–9 全部通过。

## 4. 全部有限时间的原指数矩：TPL10–12

令 d(s)=1−ρp(T−s)/2，严格条件 pρT/2<1 保证它在整个区间为正。直接求导得
\[
 b'=-(\rho/2)b^2,\qquad
 a'=-(\eta_B/2)b,\qquad
 b(T)=p,\quad a(T)=0.
\]
对原创新过程应用 Ito，指数的 drift 除以该指数为
\[
 a'+b'e_B+b\,Le_B+\tfrac12b^2\|\nabla e_B\|^2\le0.
\]
初始 e_B(0)=0，所以初值是 (1−pρT/2)^{−η_B/ρ}。这证明 TPL10 指数界及其在中间时刻、原观察滤过下的条件版本。普通 Ito 给均值界 η_BT/2。

固定有限模型内 e_B≤K_0，且 TPL8 给全局有界的一阶导数。a,b 在上述闭区间有界，故所用随机积分 square-integrable，期望确为零。这里用于合法性的有限 K_0 可以随模型变；它没有进入维数一致的最终系数。

取 p=1/(ρt) 时 pρt/2=1/2，适用于每个有限 t>0，而不需要 tρ<1。于是 log E exp(e_B/(ρt))≤(η_B/ρ)log2≤2log2，均值≤ρt/(1+g)。这是原 P_t 的指数矩，不是局部参考输出或重新分配率的矩。

t=0 单独使用 e_B(0)=0，不令 p=∞。无活跃内部观察时函数直接为零；η_B=0 时非负性与指数界也给实际几乎处处为零。ρ=0 则 A_ii=q_i 迫使所有率为零，只允许 raw zero，不构造归一化活跃模型。TPL10–12 通过。

## 5. 变化测试和原一次 Gram：TPL13–20

### 5.1 实际密度和测试域

本人直接重读 RSM1–145，包含完整 RSM6–8 的专用系数证明。其前提在 TPL1 中保持：DSS/FKG 仅给 covariance 逐项上界，再经绝对值二次型给 C(z)≼ρId。因此
\[
 \nabla^2[-\log p_t]=t^{-1}Id-C(z)
 \succeq(t^{-1}-\rho)Id.
\]
所用 LSI 系数正是 2t/(1−ρt)，严格要求 0<tρ<1。RSM 的辅助不变半群仅用于证明该经典系数，未被当成原 O_t 通道。

对有限维 smooth tensor W，E||W||²和E||∇W||²有限就是这里采用的有限能量域。先对 ||W||²+ε 作熵计算，再 cutoff 和下半连续通过，允许零点和一般有限能量 W。原有限 e_B 有界，故左侧本来可积。正文没有在 ρt=1 端点断言有限系数。

熵变分式在 p=1/(ρt) 下给
\[
 E[e_B\|W\|^2]
 \le\frac{2\rho t^2}{1-\rho t}E\|\nabla W\|^2
       +\eta_Bt\log2\,E\|W\|^2.
\]
其第二项由 η_B≤2ρ 上控为 β_ρ。两个系数及零测试约定均正确。TPL13–14 通过。

### 5.2 Q_k、B_C、T_0 和共同分母

TPL15 是原 sourced-plus-vacuum 的完整正支撑根组件法。把原 endpoint 权 w_xG_xk/F_k 与源 current 的 normalizer 相消后，外域两条 vacuum 都保留，给准确的 [Z_{V\C}(0)/Z_V(0)]²。normalized spin partition 没有额外 2 的体积因子。重复 x=k 的物理根及 W_kk({k})=1 均保留，positive even counts 没被抹掉。

此处活跃根的含义是 f_k=√q_k F_k>0，与原 RSM1 相同。观察集 I 可以还含 F_k=0 的无源块；这些坐标仍在 A/P_t 中，但不形成该根的 Q_k 或 F_k 倒数。无活跃根只用 raw zero。

B_C 对称且逐项非负来自零场删除比较，不需要 PSD。每个原支持 C、D 都含该根，所以 B_C(k,k)=B_D(k,k)=q_k，g(C,D)≥q_k²。完整 T_0>0，且
Σ_k β_k E_Q⊗Q g=1；β_k 自己不必总和一。两 component 均值仍在平方 normalizer 内。

独立乘开 p_t、R_C²和R_D²，确得 TPL17 的共同 ζ_G^{-3}。两个删除输出保留其纯噪声坐标，原 Σq_i 和外域 partition 均未拆成不同输出实验。TPL15–17 通过。

### 5.3 两种选择及其梯度

TPL18 先在每个 k,i,j 展开 U_k(i,j)²，再反向插入原 g/g，得到准确的一次 Gram 平均。e_{kij} 必须在看到输出之前确定；每个矩阵条目可选不同物理两端区域或零。选 e_{kii}=0 只定义该正 observable，不删除 L、G 或原 tensor 的 diagonal。

TPL19 允许区域由原初始 (k,C,D) 选择。若选择依赖 physical endpoints 或 integer counts，必须保留其在 (k,C,D) 下的原条件分布；这是原初始概率的完整记录扩张，未新增 tilt。有限图的合法区域与两端选择只有有限多种，因此即使计数记录无界，也不会生成一个未受控的无限族新势函数。

选择只能取原物理 G 中的两端区域；current 支撑或删图里才成立的边界条件不够。它也不能依赖已看到的 output。固定记录时 W=R_CR_D 的梯度恰为 −R_CR_D(d_C+d_D)。其值及一阶导数具有固定有限模型的 exponential-linear 包络，可在原 Gaussian mixture 下积分。

对 entry observable 逐条用 TPL14 后求和，对 record observable 逐原非负权用该式后求和，分别得到 J_ent≤αG+βL 和 J_rec≤αP+βL。统一系数不随条目或区域数增长；没有假设这些标签的外层权总和另等于一。TPL18–20 通过。

## 6. 精确 balance、符号和累计系数：TPL21–23

本人直接重读 RSM175–234 的原 balance，并从本稿函数重新计算：
\[
 \nabla\log R_C=-d_C,\qquad
 L\log R_C=-\tfrac12M_C-\tfrac12\|d_C\|^2,
 \qquad LR_C^2=R_C^2(-M_C+\|d_C\|^2).
\]
在 R_C²R_D² 的乘积规则里，交叉梯度项是
4R_C²R_D²d_C·d_D。按完整一次 Gram 求和，得到 L'=-M_1+E_sc+G，且 G 是 Σβ E||∇U_k||²。

所以 G≥0 是求和后的事实，个别 d_C·d_D 可以为负。另一方面
\[
 P=E_{\Pi_0}ER_C^2R_D^2\|d_C+d_D\|^2
   =E_{\rm sc}+\tfrac12G
   =L'+M_1-\tfrac12G.
\]
E_sc、P 均非负。因此 G≤L'+M_1 和 P≤L'+M_1 都成立，没有给单对 contraction 强加符号。

分别积分 TPL20，并对 αL' 分部积分，α(0)=0 消去初始端项。J_ent 尚可保留 −∫αE_sc，J_rec 尚可保留 −(1/2)∫αG；正文是在知道其符号后才舍弃。两个 J 的上界是各自分别成立，不是把它们相加仍付一次同样费用。

直接求导并在 x=ρt∈[0,1) 使用 3x−2x²≥0，给
\[
 \alpha_\rho'(t)
 =\frac{2\rho t(2-\rho t)}{(1-\rho t)^2}
 \ge4\rho t\ge2\rho t\log2=\beta_\rho(t).
\]
因此剩余的 ∫(β−α')L 非正，恰得
\[
 \int_0^T J_*(t)\,dt
 \le\alpha_\rho(T)L(T)+\int_0^T\alpha_\rho(t)M_1(t)\,dt,
 \qquad 0\le T<1/\rho.
\]
这包含 T=0 的零式。固定模型内 finite spin sums 的包络在紧时间区间具有一致可积 majorant，故微分、原期望和分部积分合法；这些有限合法性常数没有进入显示的统一系数。

右侧保留的是真正正时间 M_1(t)，不是 M_1(0)。O(T²) 终端系数不等于 L(T) 或一般 cubic M_1 已经有界，也不直接支付 full signed moving tensor。TPL21–23 全部通过。

## 7. 原 Gaussian 率及任意两点后验：TPL24–27

### 7.1 全实 Gaussian 与 full norm

本人全文读 Gaussian-root GM 主稿 201 LF、完整旧票 114 LF；这里只使用 GM5 的确定性卷积，不使用其 IIC current law。

令 μ 为原齐次 G_crit 的正谱测度。格点 Gaussian 的 Fourier 变换非负，故 G_crit*w_R 也是正定函数，其绝对值不超过在零点的值 λ_R。原逐项非负性给 0≤(G_crit*w_R)(x)≤λ_R。Gaussian 可和及 G≤1 保证积分交换；w_R(0)G(0)=1 给 λ_R>0。这对全部实 R>0 成立，因而包含本稿的 R≥1。

有限 free-domain comparison 给 F_i^Λ≤(G_crit*w_R)(i)，不会在有限 Λ 误写平移 Fourier 恒等式。原 q_i=w_R(i)/λ_R 因而满足 q_iF_i^Λ≤w_R(i)。w_R 在每个保留顶点严格正，所以有限图即使不连通也有 F_i^Λ≥w_R(i)>0；在所有观察坐标的 f_i 上有 Af≤f，非负对称加权 Schur 给完整 ρ≤1。没有漏掉无源但被观察的独立块，也未重调 λ_R。

### 7.2 真实两 spin marginal

取 B=V\{a,b} 后，任意有限原图自动满足该物理两端条件，包括 B 不连通、原 ab 边存在或 B 为空。完整 posterior 的四个两端边际都正；端点自身观察场和 B 生成的线性场在交叉比中准确取消。于是
Θ_ab(z)=J_ab+K(z_B)，原 J_ab 在差中保持不变。

这只是把原 spin marginal 写成四权参数，不是当前 law 的消元，更没有删除 B 中任何正观察率。端点输出仍在原 P_t 和实际 mixture drift 中。TPL25 通过。

TPL12 给 E e_ab≤ρt/(1+g)≤t。选择 p=1/t 也在 TPL10 的严格区间，因为 pρt/2=ρ/2≤1/2；底数至少 1/2，指数 η_B/ρ≤2，故 E exp(e_ab/t)≤4。该结论对每个有限 t>0、全部有限 Λ、全实 R≥1 与不同 a,b 同时有统一常数。只有两个顶点时 B=empty，损失直接为零；少于两个顶点时这一不同点陈述为空。TPL24–26 通过。

### 7.3 已付有限类的应用

本人全文读取 PLM main312、其完整最终 review249 和实际作者 acceptance80，准确核到同一闭环身份。没有因此把 PLM freeze435、delivery224 或它们全部祖先算作本轮全文阅读。

PLM20 在其原 connected core 加单点附着 pieces 的明确域内给
L_*=c_core²d_*^8、M_*=4c_core²d_*^9，并对全部有限时间成立。它不是一般 cubic box 的同类分解定理。TPL27 只在已有 L_*、M_* 的类上代入，范围正确。

对 0≤t≤T<1/ρ，
α(t)≤2ρt²/(1−ρT)，所以积分系数为 2ρT³/[3(1−ρT)]。在 ρ≤1、T≤1/2 时分别上界为 4T²、(4/3)T³。这核准 TPL27 的所有数值和严格时间条件；同一 record-selected 版本在这类上亦适用。更细的 PLM 费用或原全时范围没有被重新计为 TPL 新定理。

## 8. 全部未编号范围及原题

本稿的变化测试 multiplier 是由新的 e_B drift/平方影响输入和旧熵机制组成；不是重新给旧 LSI、TS spin trace 或 PLM 质量常数投票。两端 posteriors 的单个 interaction coordinate 不能代替全部 induced one-site fields、moving covariance 或 signed Hessian。

尤其没有证明 full signed nonlinear contraction 可由 J_ent/J_rec 支配。B_C 的初始逐项非负不延长为 moving deletion PSD；两端 spin trace 不意味着原 complete current、holes、Pi0 或 moving tensor 有同样投影。一般 actual M_1 和带符号累计余项仍 OPEN。

候选没有构造无限体积 Pi0，没有交换 current/output/volume/mesh 极限。TPL26 统一的有限 Gaussian 声明不能自动成为无限观测实验。Full Gaussian 是本路线原探针；原 input/problem.md 的全实 Schwartz 量词、固定纯幂、全实 mesh、非 Gaussian、完整 Schwinger/OS/clustering 和有限像 Möbius/SCT 要求全部保留。原正归一化第四振幅及完整题仍 OPEN。

## 9. 本人真实来源读深和一项定位解释

### 9.1 本轮读取

| 绑定来源 | 本轮本人实际语义读取 | 使用与未读界 |
|---|---|---|
| RSM main | 1–145、175–234 / 311 LF | 原有限 law、完整专用 LSI/熵系数证明、原 likelihood balance；其余不记本轮全文。 |
| RSM final review / actual acceptance | 仅身份 | 本人为旧完整票作者及已发生的旧接收回读者；不重计阅读或票。 |
| TCP main | 1–95 / 492 LF | TCP3 正系数和零原率消元边界；非本稿 current pushforward 前提。 |
| TCP review / acceptance | 仅身份 | 不称新全文。 |
| TS main | 1–120 / 327 LF | TP1–10、零场两端系数和原域；未全读后半。 |
| TS complete review | 完整 167 LF | 旧完整票及其明确边界；其中历史 discovery script 只见审稿叙述，未打开或运行。未新读 TS 实际作者接收。 |
| FC main | 1–115 / 604 LF，另仅定词 rg 命中行 | FC11 四权/端场居中，见下一节；未读其余完整四环证明。 |
| FC review / acceptance、TG main | 仅身份 | 无新完整语义读取；不从 TG 导入一般图 domination。 |
| Gaussian-root GM main | 完整 201 LF | 初次聚合局部返回受裁切，已用单独完整 cat（9d9256）全部补读；只采用 GM5。 |
| Gaussian-root GM complete review | 完整 114 LF | 核 GM5 的全实确定范围；无 GM 实际接受或全部 CT/GW 祖先的新读。 |
| PLM main / complete final review / actual acceptance | 分别完整 312 / 249 / 80 LF | 实际闭环和 TPL27 常数/原法/有限类。 |
| PLM freeze / delivery | 仅身份和结构字段 | 未记为完整435/224LF阅读，也不继承其来源表。 |
| MP main / review-reception reader | 仅身份 | 作者声明的 bounded deduplication 不变；本人未新读两篇正文，不作 peer theorem 采用或新查重断言。 |
| 两个 TCL 私有历史 checkpoint | 仅身份保护 | 未打开正文，非 TPL 前提。 |
| CBG/CIG/BIP/SCF/CPH/BGL 六件 main | 仅身份 | 不冒认本轮完整阅读，不扩大任何旧票。 |
| NNK 两冻结件、本人暂停的分离 marks checkpoint | 仅独立保护；后者已在暂停时自读 | 不属于 TPL 数学来源，不读取 NNK 形成中的独审票。 |

DSS 的 [官方 arXiv v3](https://arxiv.org/html/2107.09243v3) 本轮实际直接打开，返回并读取可见 0–161 / 369； operative 域是有限设置 48–52、Theorem1.1 61–66、Corollary1.3 72–78 与 signed-scaling 限制 69–81。其完整归纳证明没有新读或重证。该定理允许本稿所用的任意实背景场；不提供 current FKG 或 signed-field 倍率顺序。

经典强凸 LSI 的 Numdam 原论文本轮未另读；采用并独立检查的是已直接读到的 RSM6–8 完整专用 semigroup 系数证明。没有把原论文网页地址当作本人已阅读全文。

精确路径、字节和双 hash 在 delivery 逐件绑定。Guard 的 34 路径数量不是 34 件正文全读；它包括作者的全部 31 路径以及三个完全分开的本人保护件。作者过去自读、检索和另外的 PLM/NRK 角色只按其原声明保留，不由本票假装亲历。

### 9.2 FC11 的精确采用解释

实际 FC 主稿第 105–111 行、FC11 给出四个正权的参数化，以及用端点场 −lambda_x、−lambda_k 使其居中并最小化 partition 的步骤。该条本身没有逐字陈述“任意两端区域 K(z)≤K(0)”这一一般不等式。

因此 TPL 主稿 §1 的“old FC11 principle”与 freeze 的简写，采用为**旧端场居中方法的归属**。TPL4 的上界由本文明确给出的“居中后 covariance=tanh K，再用 DSS Corollary1.3”完整证明支付。不能把它转写成一个无需 DSS 的独立 FC11 定理，也不能把旧居中方法重计为 TPL 新发明。

这是来源定位精确化，不是补加数学前提或候选修补；TPL4 的冻结证明已经包含全部需要步骤。数学通过不依赖修正文稿或回写旧来源。作者实际接收时应确认这一准确含义。

## 10. 全部编号覆盖和最终交付约定

| 编号 | 核查内容 | 判定 |
|---|---|---|
| TPL1 | 完整 norm、真实创新生成元、无源观察块 | PASS |
| TPL2 | 四权分解、全部内部率与原物理边界 | PASS |
| TPL3 | K_0、g<1、正影响 c_i 与 η_B | PASS |
| TPL4 | 任意实场下非负损失与两端居中比较 | PASS |
| TPL5 | 真实 exterior-dependent pin mixture | PASS |
| TPL6 | DSS 非负增量下的逐坐标范围 | PASS |
| TPL7 | covariance Cauchy–Schwarz 和 2ρ/(1+g) | PASS |
| TPL8 | 上 Hessian 界与全局梯度自界 | PASS |
| TPL9 | 原 drift 中四平方及 trace 取消 | PASS |
| TPL10 | 实际均值与全部 admissible 指数矩 | PASS |
| TPL11 | backwards Riccati 系数及 Ito 合法性 | PASS |
| TPL12 | 全部有限 t、零时间及退化情形 | PASS |
| TPL13 | actual density 曲率、严格域与有限能量 LSI | PASS |
| TPL14 | 变化测试乘子及两个精确系数 | PASS |
| TPL15 | 原 source-plus-vacuum 完整组件、碰撞与外域平方 | PASS |
| TPL16 | 原固定 B、T0、一次 Gram 及质量定义 | PASS |
| TPL17 | 全输出共同 P^-3 | PASS |
| TPL18 | 逐条目的精确原 Gram observable | PASS |
| TPL19 | output 前原记录选择及完整条件 law | PASS |
| TPL20 | 两个分别成立的乘子预算，无区域数额外因子 | PASS |
| TPL21 | 原 likelihood balance 与只在求和后使用的符号 | PASS |
| TPL22 | 初始端项、分部积分及两个可保留的负项 | PASS |
| TPL23 | α'≥β 和保留实际 M_1 的累计式 | PASS |
| TPL24 | 原无限 λ_R 的 finite-box 全正率、全实 R 适配 | PASS |
| TPL25 | 真实 posterior 两 spin interaction，非 current 投影 | PASS |
| TPL26 | 原实际均值 t 与指数矩 4 的统一有限声明 | PASS |
| TPL27 | 旧 PLM 域上的 T²/T³ 系数与实际常数 | PASS |

全部未编号证明、真实形成/来源说明和整个 freeze 同在本张票的范围内。**0 必改数学、0 blocker、0 候选 patch；1 个非数学来源定位解释如 §9.2。** 没有私改候选、借增加假设使其成立，或要求作者共同形成新证明。没有 global-first 判断。

23:47:57.689488 UTC，本人按作者全部 29 source/history 加 main/free，以及自己的三保护件，实际核验 34 个不同路径的 bytes、LF、CR、NUL、finalLF、SHA256、Git blob，0 mismatch。这是创建本票前的保护 baseline；新票和 delivery 最终写定后还须各自真实全文自读，并完成包含两者的最后守卫，准确时刻与身份在正式交付报告给出。

本票不预签作者未来全文接收、root采用或出版。作者 freeze 中尚未指定/尚无票的创建时状态保持其历史含义。全部操作只读取已交付对象和上述必要来源、新写 scratch 审稿/行政 JSON；uv Python 仅文本、路径、JSON、时间和身份。未运行数学程序、received helper、CAS、enumeration 或 simulation；AGENTS2 未打开，任何候选、旧冻结件、peer/shared、repo/stage/remote 都未改。

