# TCM 完整非作者审查：两观察点源容量与原 proper-Q 三阶余项

2026-10-09 UTC。Ising 3.3.4；审查者 /root/audit_scale。**结论：TCM1–20 及其有限图、固定实尺度临界适用域完整 PASS，零必须修改项。** 通过的是含明确未付 \(\Xi\) 的三阶上界，不是三阶矩的一致估计。原始非高斯共形标度极限问题仍 OPEN。

## 1. 对象、独立性与实际来源

审查对象为 next-batch-two-observer-source-capacity-remainder.md，18746 B／185 LF／0 CR，Git blob 12ba67a074063f5e850aa84617e4c9d524317a3d，SHA256 c1565f5917c3ee761f4794627d9189d0b765a18ba27905dc4ecc18bd5a63600b；作者账15752 B／278 LF／0 CR，blob cf6d25c866ad9b7fb0a4552e00fee3e7d5a765af，SHA256 5ec008f3012909e7c468e1e585f42d6340a350df4c04cbfd9bc19e75defa9a76；作者freeze6333 B／147 LF／0 CR，blob d31f7d43d1ba85871b215df892b3c5dc86173a4f，SHA256 0021e5e48f1e07af35a681737bcf3da68cf30b457459a038454cd361e239ac0b。三件均实际全文读取，原字节不动，历史待审状态不回写。

Native 是新 TCM 公式、容量收缩、常数和过限的作者，也是 HM 作者。Root 选择高阶矩问题，收到推导后要求把已付项与余项明确列出；作者记录 root 未供应 TCM 公式或证明步骤。本人仅在更早 HM 探索中答复已有来源定位，没有提供 HM 或 TCM 推导；收到正式冻结 TCM 后才读候选并逐式重构。本票为 TCM 真正非作者审查。本人旧 JPA／DRC／HSA／BAC／BK 等源簇接口、QST／MPK 等形成角色及旧审稿角色保留，不产生对本人祖先的独审票。Peer 3.3.3 的 RM-v2 是此处所用根质量二阶稿，不能与本 unit 其他同缩写对象混同。

实际新读本地数学来源1029 LF：RM-v2主267、完整review126；HM主177、完整review87；KS主146；critical-rooted主188，六件全文；P22 review头1–8及完整KS审段120–149，共38 LF选段。另亲自检索 ADC arXiv v4 的 Appendix A.1–A.2，返回行1404–1486共83行；只采用该选段，不声称全论文审读。七本地对象的身份和五条399c固定树绑定独核。HM现有review归 response，RM现有review归 foundation_audit；此次读取不增加它们或OQ／ADS等祖先的独审票。

KS／rooted所列 ADS 临界连续性、两真空电流非渗流与局部current构造作为已审前件继承，本轮没有重新完整审核 ADS 论文。RM后半PCC／CT／GW的空间与高core推论虽随全文读到，不是TCM新增数学前提；本审不据此接入其全部祖先。源账逐件分开作者历史阅读和本人的新读域，不把metadata检验等同正文阅读。

## 2. TCM1–5：正确的原法则、源权与两观察点前件

有限连通图、正有限铁磁耦合、自由零场和非零非负w确保V>0；Jensen及逐四点Lebowitz给 \(1\le c=EX^4/V^2\le3\)。原Q的四有序物理标记质量和恰是EX⁴除cV²。其条件current源是(abxy,0)，不是(ab,xy)；抵消源不移除相应物理根。Ka包括孤立seed，Ma+Mb可重计同一分量。后续估计只涉及这些完整支撑分量，不改变名义NS策略或停止。

RM12提供真正同Q下的 \(15F_*^2/c\) 和 \(60F_*^2/c\)。完整四标记实验在四个位置置换下对称，因此单根15界也适用于b、x、y。这里仅使用这一概率对称性；不需要后续名义查询算法也对称。Lebowitz对重复标签同样成立，逐三源求和得 \(S_3(z)\le3VF_z\)。

独立从总整数流switching重构TCM4：对任意总流可测H，
\[
g(abxy)E^{abxy,0}[1_{\{a\leftrightarrow z\}}H]
=G_{az}g(bzxy)E^{az,bzxy}H.
\]
新第一色az强制该连接；a=z时为平凡连接。取同一总流中**仍以a为根**的H=Ma²，再用Ma³=Σz wz1{z∈Ka}Ma²，得到原五权重与cV²的精确等式。这保留HM既有归属。其五标记概率Π的归一化是cV²EQMa，不能向Π直接套RM的Q二阶界。

TCM5无需更高阶链猜想。先在pair az+vacuum中switch at u：
\[
G_{az}P^{az,0}\{u,v\in K_a\}
=G_{au}G_{uz}P^{au,uz}\{v\leftrightarrow u\}.
\]
以物理根集{a,u}和{u,z}应用已证RM6。各单源sector中的这两个根集都连到u，故其两项分别以one-hit switching化为 \(G_{uv}G_{av}/G_{au}\) 与 \(G_{uv}G_{vz}/G_{uz}\)。乘原系数正得TCM5两条链。连通正耦合使分母正；所有重合标签在未除分母版本兼容，包含a=z、u=v及observer本身为root。

亲自读取的[ADC v4](https://arxiv.org/html/1912.07973v4) Proposition A.3 (A.10–A.12) 给同一pair-source两观察点机制；其紧邻文字明确将一般更高链视为未由该证明获得。TCM没有把该未证推广作为前提。主文同时给出上述RM6有限推导，所以不依赖网页排版中后续proof的哑指标混写；本审没有据此宣称一般高矩不可能。

## 3. TCM6–8：共同双真空资料上的精确包含排除

固定可行even A、B和包含其源的物理根集RA、RB。RA/RB还可有抵消标签或相互重合。rA(K)须先检查K避开RA，才计算删域A相关比；否则整个表达式定义为0。空源相关为1，删域不可能源为0，GKS删边／删点比较给0≤rA,rB≤1。删点可视为删掉所有入射边后丢弃孤立spin，未丢额外normalizer。

对S={u}、{v}或{u,v}，在同一双真空整数流中记录完整组件并集C(S)=K。K可连通，也可有两个不同分量。若K避开两根集，所有边界边两色均0、两色内部均无源；给定该精确组件并集的内部factorial权与四种源sector完全相同。外部因子从 \((Z_{G\setminus K}^0)^2\) 变为 \(Z_{G\setminus K}^AZ_{G\setminus K}^B\)，全图分母从 \((Z_G^0)^2\) 变为 \(Z_G^AZ_G^B\)。商恰是rA(K)rB(K)，没有外域vacuum误替、奇图近似、crossing权或自旋计数缺项。

单源sector只须避开自己的RA或RB；不能额外要求避开另一个根集。作者已明确这一点。因而三种sector的“所有S均不命中相应roots”概率分别是E00 rArB(C(S))、E00 rA(C(S))、E00 rB(C(S))。对u、v作包含排除，定义h=rA+rB−rArB=1−j，可直接核出
\[
J_{AB}-J_A-J_B
=-1+E^{00}h(C_u)+E^{00}h(C_v)-E^{00}h(C_u\cup C_v)
=E^{00}[j(C_u\cup C_v)-j(C_u)-j(C_v)].
\]
此计算在u=v时仍成立：同分量的修正就是−j(Cu)。不同分量可以依赖，rA/rB亦可依赖；没有独立性步骤。舍去同分量负项、再取不同分量正部才得TCM8，不是声称一般两observer源支配。

当A=az、B=zb，pair currents使每个对应sector里的相关物理root union连到共同z，才可以把这些事件写为两observer命中共同z分量。一般A/B只给命中指定root union，不保证该union连通，也不保证两observer互相连通。主文准确保持该范围。

## 4. TCM9–14：五源求和后的容量及正部顺序

在TCM4混合sector中，{u,v∈Ka}包含于JAB：a在RA，且pair az连接a和z。这是明确的单向放大。JA等于pair az+vacuum的同Ka两命中；JB是四物理B位置所在分量union的两命中。没有用JB冒充原Ka。

固定K时，乘G_az后对a求和的两项恰为Fz与 \(1_{z\notin K}E_{G\setminus K}(X_{\setminus K}\sigma_z)\)。另乘g(bzxy)后对b,x,y求和，保留的指标需**四个物理位置全部在K外**，即所写 \(S_{3,z}^{\setminus K}\)。源XOR抵消不能解除这个物理避根条件。两组求和只共享确定z、K，不是在宣称随机独立。乘wz再求和得到TCM12，故每个source-correlation比率确实消去；cV²的原最终概率归一仍然存在。

以删域GKS及非负w逐系数比较，Fz−Fz删除和S3−S3删除均非负。又
\[
\mathcal J_w(K)\le\sum_z w_zF_zS_3(z)
\le3V\sum_z w_zF_z^2
\le3V^2F_*.
\]
该界允许K含z、空源、物理重复及w部分为0；V仍因w非零而正。容量没有源normalizer的逆数，但其正确规模并未自动获证。

必须先对TCM7的**有符号等式**乘全部原五源及两observer权重求和，再用TCM12。若从已取正部的TCM8出发，无法把正部移到源平均外而得到相同较小余项。作者采用的是正确的前一种顺序。对同一vacuum配置，
\[
\sum_{u,v}w_uw_v[\mathcal J(C_u\cup C_v)-\mathcal J(C_u)-\mathcal J(C_v)]
=\sum_{C,D}m(C)m(D)[\mathcal J(C\cup D)-\mathcal J(C)-\mathcal J(D)].
\]
分量对有序；对角是−m(C)²J(C)，不同分量还可有负交互。舍弃这些负项后恰由定义的Xi控制。Xi不是“逐source先取正部”对象，二者只存在相应大小关系，主文未等同。

每个不同分量正部至多J(C∪D)≤3V²F*；ΣC,D m(C)m(D)=W²，所以Xi≤3V²F*W²。这个固定源有限性界通常不能供所需V²F*³尺度。正部使Xi非负，但并不证明其随R消失或可被低阶预算支付。

## 5. TCM15–19：原法则下两个确实已付项

第一项IA保留G_az，套TCM5后对a收缩为Fu；b,x,y收缩为S3(z)。两observer交换给系数2，逐Lebowitz变成6V。再依次
\[
\sum_z w_zG_{vz}F_z\le F_*F_v,\quad
F_uF_v\le F_*^2,\quad
\sum_{u,v}w_uw_vG_{uv}=V
\]
得IA≤6V²F*³。没有对Π的二阶矩作任何假设，也没有把剩下的u、v相关拆为独立因子。

第二项IB先对原a求和得Fz，并在使用RM前上界为F*。剩余标记(b,z,x,y)的系数恰是其原四阶相关乘四权重，颜色互换将(0,bzxy)变成(bzxy,0)不改变总支撑；其总质量是cV²，故是**真正重新标记的Q**，不是Π。

逐配置每个完整支撑分量中的first-current源个数为偶数；正式四个物理位置按重数的奇偶与其XOR边界相同。因此每个碰到RB的分量至少含两个物理occurrences，至多两个不同分量。即使所有源均抵消、两次重复落同一点，也仍有这两个occurrences；它们没有凭空从根集中消失。若k≤2、各质量di和偶数multiplicity ni≥2，则
\[
(\sum_{i=1}^{k}d_i)^2\le2\sum_i d_i^2
\le\sum_i n_i d_i^2
=\sum_{r\in(b,z,x,y)}M_r^2.
\]
单分量或单顶点情形也成立。随后对四个root各用同Q的15/c界，cV²乘4·15/c=60V²，得IB≤60V²F*³。没有遗漏归一c，也没有把最多两个components误变为仅两个正式root terms。

所以除cV²得EQMa³≤66F*³/c+Xi/(cV²)。a、b的原Q对称与非负实数(s+t)³≤4(s³+t³)再给528/c和8Xi/(cV²)。重叠根本来可双计，无需新修正。原图仅一个vertex、所有couplings为空的退化连通情形亦不引入除零，或可直接由这些未除式核准；作者不依赖至少两不同sites。常数未标为最优。

## 6. HM路径校准的用途严格局部

路径a-u-z-v-b上，A=az、B=zb；树上源固定各边奇偶，factorial current在条件parity后逐边独立。奇边必有正count；两色均偶的边双零概率是cosh(J)^{-2}，故full union占据概率t²，包含全部正偶装饰。

混合sector四边均由至少一色强制占据，所以共同z两observer命中概率1。仅A有源时，u强制命中而v只需跨zv，概率t²；仅B有源时对称也是t²。TCM7的有符号修正于是1−2t²，在声明的0<t<1/√2为正。同vacuum组件项始终非正，故不同vacuum组件的修正必须承担正量。这确实禁止把局部interaction恒等式的修正普遍丢掉。

此例本来是HM成果，TCM只是将它对照新identity，不再次认领为新反例。它既未证明源平均后Xi的宏观正频率，也未否定Xi≤CV²F*³，更未否定原Q三阶矩。共同z的这个事件与TCM4同一总流中的根a不同，主文没有偷换；也没有声称该path是完整critical cubic上的实际NS可达retained历史。

## 7. 固定源与完整分量的临界通过

此处等式不能仅用有限path witness的一侧liminf证明。KS§2先由固定有限T-join parity tilt给任意两组固定finite even sources的实际法则，其密度上下界依赖所选路径但有限；对两色分别tilt后添加同一独立t_e²装饰，再toggle有限边。已继承的critical double-vacuum所有组件有限性因此保持。TCM所用(A,B)、(A,0)、(0,B)、(0,0)均在这个范围；不要求source位置统一密度常数。

Rooted§4的可数资料论证于是可用于Cu、Cv的固定有限集合：其完整有限支撑组件vertex/edge资料，加上所有边界边两色为零，是有限cylinder。支持资料可以用odd parities及有限独立装饰表示，因此不需错误地仅凭奇图决定完整integer support。每个atom概率收敛，极限总质量为1，故这些有限根资料的law按TV收敛。没有宣称整个无限integer configuration的TV收敛。单点组件、u=v、两根同组件都在可数空间中。

固定资料K或Cu∪Cv有限，删点图可由删掉该有限集合的所有入射边构成，再扔掉独立isolated spins。KS的有限positive local Gibbs tilt给真实free exhaustion极限；外源feasibility在足够大盒稳定。初始全图每个finite even源相关严格正，靠固定有限路径见证，故rA/rB的分母有正极限。固定K上的比率收敛且均在[0,1]。将变动的bounded integrand与根资料TV结合：先取承载几乎全质量的有限atom集合，再逐atom过限，即可得到exact TCM7，不必假设所有K同时uniform convergence。

先保持w及observer finite support，只有有限source/observer组合；上述通过得TCM9–14各个exact表达式。固定R再移去source和observer cutoff。F/S3相关系数非负、≤1，w_R可和；每个source-resolved修正绝对值≤3，所以七重权重给3W_R⁷的一致可积支配。对TCM13更直接地按u,v重写：给定两根资料，先让source responses逐项收敛，连续的positive-part也收敛；其绝对值被常数W_R⁵控制，再以Σu,v w_uw_v=W_R²做DCT。并非假设截断后的signed interaction单调。

此界也控制有限host的逐步通过；对实际临界全Gaussian标记混合，Ma≤W_R，四阶源归一正且收敛，因而原Q下三阶左侧通过。根组件资料TV或HM已经证明的same-root switched等式均可实施，不能把RM在Π下使用作为替代。

付费项的F*过限也不需要全图最大值随盒变化的额外一致结论：finite free covariance逐点≤完整critical covariance，故任意截断／有限host的Fu≤完整F_R(u)≤λ_R；可先用此确定上界再过限。完整齐次态中，正covariance谱测度与离散Gaussian的非负periodized Fourier transform给
\[
F_R(u)=\int \cos(k\cdot u)\,\widehat w_R(k)\,\mu_G(dk)
\le\int\widehat w_R(k)\,\mu_G(dk)=F_R(0)=\lambda_R.
\]
这是RM继承的既有Gaussian convolution maximum，非TCM新定理。故每个实R≥1均得TCM20。所有outer/source limits已在固定R完成；W_R⁷可随R增长，不被误作统一误差或高矩尺度界。

## 8. 最终采用与未付量

可采用的新内容是两observer source-root包含排除恒等式、真实五源收缩后的 \(\mathcal J_w\) 及有序distinct-components \(\Xi_G(w)\)、四物理位置parity给予的正确根union上界、以及 \(66/c,528/c\) 两项常数的有限图／逐固定R结果。整数component factorization、pair-source两visit、properQ二阶矩、HM精确switching与临界fixed-source构造都保留祖先归属。

要得到统一三阶矩仍须真正证明 \(\Xi_R\le CV_R^2\lambda_R^3\)。这种额外界一旦成立，再用c≥1便得EQ(Mw/λ)³有界，从而其平方一致可积；TCM自身未做到。它不支付inverse-source历史占用，不移除时钟/likelihood flags，不引入P completion或其它FK law，不证明宏观正capture、非高斯幅度、全尺度唯一性或共形协变。将“source分母已消去”写成“总预算已付款”仍然错误，稿内没有这样声称。

完整数学判定为**PASS，无修订请求**。本次数学程序、枚举、模拟、符号程序、旧checker、收到helper执行及repo／其他unit写入均0。外部仅有一次实际ADC指定URL的只读获取，阅读选定83行；未保存完整外部论文或伪造raw身份。元数据用本人新写且仅经uv启动的程序核准；原作者截断补读历史另存，不归本人。主审、来源账、freeze读回并核身份后才作正式冻结交付。
