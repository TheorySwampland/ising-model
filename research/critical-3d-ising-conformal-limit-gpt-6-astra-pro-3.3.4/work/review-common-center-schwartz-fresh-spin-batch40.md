# CCS 完整非作者审查：同一原记录的共同随机中心与 fresh Schwartz 向量

2026-10-09 UTC。Ising 3.3.4。审查者：audit_scale。结论：**PASS，零必须修改项、零未决数学缺口，在作者明确的适用域内成立。** 本票只审 CCS1–21 的共同随机中心补全，不给 QST、SFC、QVL、MC、FT、SL 或其他祖先添加独审票，不构成原始非高斯共形极限问题的解决或反证。

## 1. 正式对象、形成角色与阅读边界

主稿 next-batch-common-center-schwartz-fresh-spin.md 为17019 B／199 LF／0 CR，Git blob 900c440bbf635cb33cd516ff22e14312c1da9354，SHA256 1d34f4339a0b7b6eb6f687e352763911fc2d1c323a64d786f1311c0b7b942793。作者账为26221 B／600 LF／0 CR，blob 6827ae1b7c04384d58cd7d34c4018ef6711b0171，SHA256 b54e7803a9d7d1c38d72594851d2dbe68eb5b6b7a155c26ef77671371e41be5b；作者freeze为4696 B／94 LF／0 CR，blob 3bfa9b68542b30d67a1026271076bf4a6636ea4b，SHA256 0d76a64e758aaa8d7c747d08142f10202673835bc4bf33ee8b8673614bfac06c。三原件均完整读回，审查期间不改字节。

Root 给出条件整数平移、好/坏中心分解及四标记先验尾的具体证明纲要；audit_native 先前指出共同 physical-mark-center 路线；audit_response 核验合同、发展和写成 CCS。三者均是已披露的形成贡献者，不作本稿独审。本人在正式冻结前没有收到这些证明发展步骤，没有提出 CCS 公式、修补或证明建议；在作者冻结后完整阅读并独立重构。

本人是旧 QST、MPK 的形成贡献者，亦有 FMV、TH、BK、POS 等旧作者角色及既有 RSO 审者角色。这些角色明确保留：本审不独审本人 QST/MPK/FMV，不为它们生成新票，也不把原作者的 source reading 搬到本人名下。此次对 QST 的重新阅读用于核准直接应用合同，而不是冒称从头独立审查其全部祖先。

本次另实际新读十二个直接来源的1446 LF：SFC主152／完整审91；QST主95／完整审91；MC主199；FT主172及明确标注SELF的伴随说明19；MPK主154；QVL主选段205–283共79及完整审124；SL主选段1–190与其既有审稿选段1–80。九份全文、三份选段。QVL其余正文、OQ/KS/ADS等仅沿实际已审QST合同继承，不把本次接入称作全祖先链独审。FT/MPK是有界去重比较；SL只用其无H依赖的原先验及重复标签Lebowitz代数，不采用其后续H/SQ响应选择结论。

第一次并列显示CCS正文/账/freeze超过外层输出预算，受截部分通过作者账1–170、171–310及完整freeze独立显示补齐，账311–600与正文199 LF原显示完整。另一次QVL选段与完整review的合并显示在review allocation段丢失短句；review23–48实际重新完整读回后才计全文。两次均是读取显示修复，不是数学程序或数学错误；精确读域及原身份在本审来源账分列。

## 2. CCS1–4：保持实际 Q、物理删除图与一套核

固定任意实R≥1，原完整Gaussian源可和，X_R有界、0<V_R<∞。正源Lebowitz及Cauchy给1≤c_R≤3、0≤δ_R≤1；因此B_R=min(1,3(2δ_R−δ_R²)/c_R)非负且随δ_R→0趋零。四物理标记的有序质量是w_aw_bw_xw_yg_G(abxy)/(c_RV_R²)，其总和准确为一。重复标签只在source边界和自旋乘积中XOR，不丢掉物理occurrences。

给定marks，实际两个factorial整数流源为(abxy,empty)，名义NS起点却是(ab,empty)。两个实际答案、既定顺序及原共同停止保持不变。T是名义消源，或下一条删除将分离targets时的回答之前；那条边不读、不删。H_T只删真正已答的物理边，不是另有CP擦除的core。Γ可以保存四marks、完整两流和stopped record；不将其改成原P完成测度或物理pair-pair currents。

QST直接提供几乎处处有限T、有限F_T、实际普通方差损失ell_T∈[0,1]及E_Q ell_T≤B_R。这里只继承该原law合同，不宣称ET有限。对固定F，MC机制及QVL的明确edge-deletion专门化给上、下两真正自由态边际的一套source-adapted核K_{R,F}；QST以同一个固定F的极限joint law和可和源使它同时对所有确定|h|≤Aw_R成立。CCS没有给每个中心、probe、cutoff重新选择coupling。

已选的K_{R,F}只依赖固定R及有限F。有限边集可数，先抽Γ再附加K_{R,F_T(Γ)}给可测joint extension；完整currents虽然非有限对象，不妨碍核仅经可数F_T取值。其上边际对每个Γ都是μ_G，故上spin独立全部Γ；其下条件边际是μ_{H_T}。本审核了MC的颜色机制及QVL edge说明：同上簇的下child独立公平，按正source质量选择继承child，跨上簇用不相交随机性，所以上颜色仍独立公平。误差协方差entrywise非负给同时probe上界；它不是G_G−G_H的PSD声明，也不是每个spin坐标的martingale。

固定F的临界核已由QST/QVL的有限盒紧性、真实有限Gibbs tilt与固定可和源passing构成。CCS在此既有fixed-R法则内推理，不新增外盒/停止/源的联合极限，不要求FK簇有限性或统一寿命矩。a=b导致T=0、x=y无目标分离、零profile与空删除F均沿原合同有效。

## 3. CCS5–10：任意整数中心的条件边际界

A_R是Γ可测、几乎处处有限的Z³值变量，不能看新抽的σ或τ。固定K≥0时q_R(K)=Q(|A_R|∞>KR)是原Q概率，不是改变源或中心窗口条件化后的概率。前面的有限R估计不需要tightness；其后序列结论另行需要CCS18。

半开单位cubes C_j给每个z/R唯一标签；nearest integer q_{j,R}逐坐标舍入，误差至多1/2。对z/R∈C_j，
\[
 |z-q_{j,R}|_2\le\sqrt3(R+1)/2\le\sqrt3R,\qquad
 1_{C_j}(z/R)\le e^{3/2}w_R(z-q_{j,R}).
\]
这里恰用R≥1与指数1/(2R²)，q必须是整数而R不必是整数。完整上态平移不变，故平移Gaussian的方差仍V_R；下图不要求平移不变，也没有被平移。

对任意整数A和有限F，先展开真实lower二阶矩、逐项取绝对系数，再用0≤G_{G-F}(u,v)≤G_G(u,v)，可得
\[
 E_{\mu_{G-F}}M_{f((\cdot-A)/R)}^2
 \le E_{\mu_G}M_{|f((\cdot-A)/R)|}^2
 =E_{\mu_G}M_{|f(\cdot/R)|}^2.
\]
最后的等号是integer translation，不能换成lower态平移或非整数中心。SFC分块Minkowski再给右侧平方根至多C_f√V_R，C_f=e^{3/2}Σ_j sup_{C_j}|f|。Schwartz的值衰减已经足够，|f|无需平滑。此界对所有A/F一致，是之后bad-center事件能直接付费的实际条件边际输入。

固定K，令a_{j,K}=sup_{u∈C_j,|v|∞≤K}|f(u−v)|。因为|u−v|∞≥|j|∞−1/2−K，任意N>3给a_{j,K}≤C_{f,N,K}(1+|j|∞)^{-N}；在有限靠近区域增大常数即可。三维壳计数确保Σ_j a_{j,K}<∞和S_{f,K}(M)↓0。常数可依赖K；作者未将此结论错误推广到无界平移族的一致尾。

Cutoff I_{R,M}围绕原source原点，在good事件|A|∞≤KR上，对原第j块有|f(z/R−A/R)|≤a_{j,K}。沿CCS6先付每个平移Gaussian边际，再Minkowski求和，给上下两边际各自的CCS10。固定R，所有这些shifted Schwartz系数绝对可和，故L²和是真实完整spin functional；random A下也因上述一致条件二阶矩可积。没有引入新的平移源缺陷、不同Q或新的coupling。

## 4. CCS11–14：真正的同一joint-law三项估计

在I_{R,M}内，|z/R|₂≤√3(M+1/2)，所以对**每个**A，
\[
 |f((z-A)/R)1_{I_{R,M}}(z)|
 \le\|f\|_\infty e^{(3/2)(M+1/2)^2}w_R(z)
 =A_f(M)w_R(z).
\]
该constant没有A或K依赖。条件于Γ后A及F_T固定，可在既有K_{R,F_T}中使用确定系数合同。因为一套核已同时支持每个h，这不把一般random/adaptive probe未经证明塞入无条件定理。

写Gd={|A_R|∞≤KR}、Bd=Gd^c。归一后的完整差分解为Gd上的compact difference、Gd上的两个tail及Bd上的完整difference。第一项L²范数至多A_f(M)√E_Q[1_Gd ell_T]≤A_f(M)√B_R。Good两尾由CCS10各付e^{3/2}S_{f,K}(M)；不需要乘一个错误的independence因子。

Bad部分的关键是条件于全部Γ仍有
\[
 E(|M_{f_{R,A_R}}(\sigma)|^2\mid\Gamma)\le C_f^2V_R,\qquad
 E(|M_{f_{R,A_R}}(\tau)|^2\mid\Gamma)\le C_f^2V_R.
\]
故分别乘1_Bd再平均得到每个bad marginal的L²范数≤C_f√(V_R q_R(K))。不能只凭无条件spin二阶矩和中心tightness得到这个乘积；稿内确实证明了所需统一条件界。Minkowski给CCS12中精确的1、2e^{3/2}、2三个系数，所有core-tail交叉和上下尾相关均由三角不等式处理，没有被丢弃。

有限确定family逐坐标应用后，欧氏三角不等式给CCS13–14：误差上界为A_*(M)√B_R+2e^{3/2}S_{*,K}(M)+2C_*√q_R(K)。同一joint law用于所有coordinates、K及M，所以对确定右侧取infimum合法；不是选择有冲突的couplings。Σ_i C_fi²统一控制两个向量的二阶矩，未假设不同coordinates独立。全零family或零Lipschitz常数不导致任何除零。

## 5. CCS15–18：必须是共同中心的整向量独立性

给定γ令A_R(γ)=a。对σ∼μ_G，将整个configuration作整数平移T_a，所有coordinates同时变成未居中的profiles。因此对每个bounded Borel Ψ，
\[
 E[\Psi(\widetilde Y_G^A)\mid\Gamma=\gamma]
 =\int\Psi((M_{f_i((\cdot-a)/R)}(\sigma)/\sqrt{V_R})_i)\,\mu_G(d\sigma)
 =E_{\mu_G}\Psi(Y_G^0).
\]
右侧与γ无关，证明的是完整向量的条件分布恒定及其独立性；不是把同一σ上的居中变量与未居中变量逐点认同。整数A可数且已由Γ确定，条件运算及全向量measurability没有额外选择问题。

该coupling的上向量边际恰是原未居中的μ_G law，下向量边际恰是原Q平均下的fresh μ_{H_T}平移probe。因此CCS14直接给W2距离（不是距离平方）≤epsilon_R。与有界Γ可测Z、固定Lipschitz Φ相乘，先用上向量精确独立性，再Lipschitz和Cauchy–Schwarz即得CCS17。允许unbounded Lipschitz Φ，因为线性增长和统一二阶矩已保障可积。Proper Q本就是概率，没有漏乘c、mismatch mass或条件event分母；B_R只在Q平均后出现，不是任意固定history的统一bound。

对实际R_n→∞、δ_Rn→0族，固定K/M先令n→∞，使compact项消失；固定K再M→∞使S_{*,K}消失；最后K→∞用CCS18付bad-center项。三个步骤次序正确，不需要未证的uniform-in-K Schwartz尾、H/SQ、纯幂或未删field收敛。即使实际不存在这种deficit-collapse族，该条件命题仍准确，并未宣称存在。任意更早实际common stop的普通损失逐路径被ell_T支配；对它的真实physical graph重用已选有限F核可继承结论，不产生expected supremum或全停止族联合控制。

共同中心是此**固定未居中joint reference**独立性论证的必要结构。若每个coordinate另用A_i，消掉A_1后仍剩相对A_i−A_1，cross covariances一般依赖它们；逐coordinate平移不变不足以证明向量独立。稿内没有把这个限制夸成所有特殊不同中心选择均不可能。中心依赖fresh upper spin时，固定γ后的中心不再确定，上述条件分布等式亦无从套用；作者明确排除此种选择。

## 6. CCS19–21：四个原始物理marks的全实尺度尾

对任意B⊂Z³，以原properQ的CCS2求Q(a∈B)。Lebowitz含重复物理labels的三个pairing上界，每项对另外三个marks求和都**恰为**
\[
 V_R\sum_{u\in B,v}w_R(u)w_R(v)G_G(u,v).
\]
例如G_ab G_xy项直接拆两个和；G_ax G_by与G_ay G_bx只是交换哑变量，不要求Q下marks独立。除c_RV_R²后得3/c_R乘cross variance/V_R。这里只用SL5–6的原prior和四点不等式，无需SL后续H-envelope。B任意、physical重复、source XOR消失、空名义run全部仍在原有序和中，没有遗漏原子或多余归一化。

令g(u)=exp(−|u|₂²/2)。严格尾B={|z|∞>(M+1/2)R}包含于|j(z/R)|∞>M；半开cube边界不破坏这个包含。因原two-point entries非负，将B增大到该block tail只能增大正系数二阶矩。Cauchy–Schwarz先给
\[
 V_R(w_R1_B,w_R)/V_R
 \le \|M_{w_R1_B}\|_{2,\mu_G}/\sqrt{V_R}
 \le e^{3/2}S_g(M).
\]
该SFC型尾比较只在μ_G边际用integer translated Gaussian的方差，不需要critical covariance衰减指数、不换源、不用初始likelihood矩。Sum-tail常数与所有实R≥1无关。

初始properQ marginal在a,b,x,y交换下对称，即使后续名义NS不对称也不改变这点。因此四次union bound准确给12e^{3/2}S_g(M)/c_R，再用c_R≥1得到全R一致尾；右侧大于1可截为1。固定M0取K=M0+1/2后便可代入CCS13的sqrt(q_R(K))，按原n→M→M0次序通过。可选a、b、x、y之一，或任意Γ可测规则选择其中一个label，因为其尾事件被同一个最大mark事件支配。没有condition away tail、重新weight marks或删掉重复labels，原record law完全不动。

这项组合给所有实R≥1的实际原marks tightness，不给宏观分离、正capture或响应选择后的相同常数。作者准确把旧SL更强但带H/SQ/response-law前件的结论分开；没有把它们默认为本命题的无条件输入。

## 7. 去重、来源核准及剩余问题

本次全文MC核了same-source kernel，QVL选段核了edge deletion和同一critical核，全文QST/SFC及其完整review核了full common stop与deterministic Schwartz完成。SFC明确没有处理random physical-mark-centered probes；CCS新增的是在相同核内以条件统一边际付bad centers、共同整数平移得到固定unshifted joint reference及原四mark尾的组合，不能再将它署名为新coupling、stopping或ordinary-loss定理。

全文FT和明确SELF的19行说明已给其自身positive plateau、source/deletion及空间envelope下更强的local topology；它的扩大区域合同仍需相应source控制。已读文本没有陈列这里fullGaussian、properQ/fullT、单一Γ可测tight中心的同一结论。全文MPK所排的是两种spin tilts到保留全部initial marks的record之共同kernel；CCS先抽record、再接fresh spin，方向相反，既不违反MPK，也不绕过其所排接口。这里是明确有限读域去重，不是全仓或文献首创认证。

作者十二source本地身份、八supporting metadata、两个历史完整树以及七条canonical path/ref/blob/size实际核准；五条scratch null不回填后续发表路径。原作者600 LF来源账以完整有序结构保留，可按原JSON格式逐字节恢复；审者自己的fresh/selected reading另列。原SELF、author pending、历史review角色和失败读取均不改。对supporting metadata只作明示身份/结构核验，不把这些文件及其嵌套祖先的LF计成数学全文阅读。

固定R的真实critical核和可和source始终在先；本稿不构造任意无限删边自由态，不控制ET，不把相对√V_R归一升级到原纯幂。它不产生由原current条件生成的spin，不支付CP额外擦除或P在共同停止后的继续，不去除inverse-source费用，不提供正terminal odd trial、宏观捕获、Binder floor、非高斯性、全尺度唯一性或Möbius/SCT。无限probe family、expected supremum、S′/Sobolev tightness也不由此推出。原始联合问题仍OPEN。

## 8. 最终结论与执行

**CCS1–21完整非作者PASS，无必须修订。** 本结论针对冻结的全部199 LF主文、其实际量词和来源边界；作者三原件保持原串。只有CCS新增一票完整非作者审查，本人的QST/MPK/FMV旧形成角色不消失，其他祖先均零新增票。

数学程序、符号程序、枚举、模拟、旧checker、收到的helper执行、远端请求、external primary检索及仓库/其他unit写入均为0。全部Python只通过uv run --no-project python用于身份、JSON结构、固定树绑定及新scratch冻结。当前两次显示截断的补读与作者自己的两条不同历史failure各自登记，不互相代领。主审、来源账及非递归freeze在正式交付前完整读回并重新核准作者输入身份。
