# RUI 完整非作者审查：固定 H 族的原 proper-Q 次三阶根矩

Ising 3.3.4；审者 /root/audit_response；作者 /root/audit_native。结论：**PASS**。完整审查覆盖冻结主稿全部244 LF、RUI1–23及所有未编号证明、重复标签、尺度、源、临界限序和归属条款。必修改0，作者修订请求0，作者新版本0。本次是一份真正的新候选完整非作者审查；CRB、HS、RM及其祖先新增审票0。原题仍OPEN。

## 1. 对象、独立性、读域及核验

被审主稿 next-batch-subcubic-proper-root-moments.md 为16,317B／244LF／0CR，blob268d71ea2043ba1082109563a7bb1bc948ee27d8，SHA256 2f9b33e7749cf5a3b0146c23d077033a4320195c8c85820e1e05e60668d555b2。作者来源账29,102B／559LF，blob33ee6524a5672b6b2be25611863615627c43998c；freeze8,731B／202LF，blob13f6608de8b01ff280049cdd349b941abf60d63f。三件全部正文与字段读完，身份在独立ledger中精确绑定。

Native独立形成同root近对／分离三元组分解、实际RM10付款、小R空尾及subcubic结论。Root提供继续研究的问题及范围提醒；原账明确其并行signed-background讨论未提供RUI步骤。我是刚完成的CRB及此前HS非作者审者，但在RUI正式作者冻结之前未收到其新推导、没有阅读发展稿或提供修补。先前MR作者等角色并不变成RUI形成贡献。Scale的来源结构准备也不是本候选数学审查票。

RUI审查本轮新读前提为RM-v2 LF1–185、完整RM审稿126LF及HS-v2 LF1–62，共373源正文LF；其他真实既有读域保留，不重复计为fresh：CRB全224及本人的完整审稿119；RM余下186–267；HS余下63–214及本人旧完整审稿148；KS全146、critical-rooted全188、P22审LF1–8及120–149。它们不重叠的retained计数为1,097LF。原作者fresh1,016LF属于native，不移给本审者；源账也不把RM审者的primary或其他祖先读域移给我。

九个top sources的原身份逐项匹配。作者账与freeze中递归43个完整identity出现、20个不同path/blob对象全部核同；13个canonical-binding出现对应7个不同历史路径，均只核保存的399c3ff0ed6749a2be6c0d6bb8cd93b88fb415fa完整树283ff39e8690c0d61ec0455054208c90baa3a49b。两个CRB scratch null保留，不倒填后来发表状态。作者helper只哈希而不执行；不会把此metadata核验当数学测试。

首次三件并行显示超出外层输出cap，来源账中段被截去；之后按LF1–285与286–559完整补读，未遗漏条目或把截断输出算全文。主稿244LF和freeze202LF在首次输出中均完整可见。没有shell/Python/写入失败、数学程序、外部primary新取回或仓库写入；最终原作者三件不变。

## 2. RUI1–6：同原概率、同一固定族与结论量词

原状态始终是临界零场free-box极限的齐次最近邻 \(\mathbb Z^3\) Ising；full Gaussian源对每个实R≥1正且可和。故λ_R≥w_R(0)G(0)=1，V_R>0，1≤c_R≤3来自Cauchy和普通四点Lebowitz。四物理标记源和为EX_R⁴，prior分母确为c_RV_R²。

条件current边界为(abxy,0)，只对parity作XOR。K_a、K_b是同一两integer currents正支持union完整分量；标记相消、a=b、a与b连通都不删根。M_w将共同分量计两次。没有将该量当union无重质量，或改用pair-pair、FK、Π、fresh-spin几何。

RUI4逐字是旧HS2的最大确定性H_A族，A是一个固定有限正数，常数不随R、L、history或另选collapse序列变化。空族可理解为对其所有R的陈述真而无应用，不需要给空族的sup指定正值。结论RUI5用阈值Z>L表示平方尾，足够推出Z²的UI；RUI6的p严格处于(2,3)。全文从未用δ_R→0作为这个族内结论的假设，也没有证明全实尺度同样满足固定A。

## 3. RUI7–10：Gaussian比较与准确继承RM10

独立完成平方给S_R(d)=exp(−|d|²/(4R²))Σ_u exp(−|u−d/2|²/R²)。每轴任意实中心半径R≥1的区间至少含R个整数，在相应cube内每项≥e⁻³，故下界c₀R³；上界用最近两项加单调Gaussian积分，得C₀R³。常数不依赖half-lattice shift或非整数R。

原covariance的正谱测度与Poisson公式给正的periodized \(\widehat w_R\)。其每项说明 \(\widehat w_{sR}\le s^3\widehat w_R\) 对s≥1；积分得λ_{sR}≤s³λ_R。平移相位模长≤1给F_{R,z}≤F_{R,0}=λ_R。后者不施加到随机删图或finite free box。

因此V_R=Σ_dG(d)S_R(d)下界至少c₀R³Σ_dG(d)w_R(d)，上界至多C₀R³λ_{√2R}≤2^{3/2}C₀R³λ_R。独立的W_R≤CR³给RUI8。H_A的d=0内区式是1≤Aλ_RR⁻³ᐟ²，故λ_R≥R³ᐟ²/A及Z_a≤K_AR³ᐟ²，K_A可增至≥1。RUI9是每个样本的确定性界，不用事件概率。

RM1–185与完整旧review本轮重新读核：RM10的真正prior与RUI2一致，常数确为
\[
Q_R\{u,v\in K_a\}\le\frac{9F_{R,u}F_{R,v}G(u,v)}{c_RV_R}+\frac{6F_{R,u}^2F_{R,v}^2}{c_RV_R^2}.
\]
其推导先switch一次，再以含全部源的physical-root union比较，原四源收缩后才Lebowitz；并非把pair-source两访不等式直接套到properQ。9=3+3+3、6=3×2，u=v与源标记相撞均保留。RM12给15/c_R及双根60/c_R二矩。这里只采用RM10/12及原谱比较；旧RM后段的δ约定、PCC逃逸或初始Lᵖ均不作为RUI输入。

## 4. RUI11–13：近对与对角损失

P_ε是同一个已抽K_a上的非负二次occupation和，ε∈(0,1]、r=εR是实际实数cutoff，不向整数取整或删除对角。因为r≤R，H_A内区包络作用于其全部displacements。Shell数O((1+n)²)与指数−3/2相乘后求和给χ(r)≤CAλ_RR⁻³ᐟ²(1+r)³ᐟ²；r<1时仍包括d=0，且同一式有效。

将原RM10乘w_R(u)w_R(v)并限制|u−v|∞≤r，F≤λ、S_R≤CR³、V≥c₀R³λ给第一项≤Cλ_Rχ(r)，第二项≤Cλ_R²R⁻³(1+r)³。代入χ后得到准确两幂[(1+r)/R]³ᐟ²与[(1+r)/R]³。因ε+R⁻¹≤2，后一幂可以用固定倍数吸收到前者。因此RUI13成立，常数只依A与维数。

这里得到的是实际EP_ε≤C_Aλ_R²(ε+R⁻¹)³ᐟ²。R⁻³ᐟ²这个lattice-diagonal误差仍在，不可先忽略然后声称对所有R统一；主稿下一步恰有独立处理，而不是把源可和性误作此误差不存在。

## 5. RUI14–17：真实距离限制下的颜色收缩

S_ε在同一K_a上计入ordered observers的两两sup-distance都严格大于r的三元组。近对用≤，分离用>，故相等距离不会从后续覆盖中丢失。若三observer都在根分量，a,u,v,z四次出现都在该分量，条件色矩为1；一般条件色矩是componentwise-even可行性指标∈{0,1}。所以RUI15方向正确，是平均颜色后的支配。

沿CRB7使用的B=(a,u,v,z)切换时，observer-distance指标只依赖固定物理位置，不依赖current颜色或分量；它可以原样乘进无除法switching式与原七标签源和。原四标prior和分母c_RV_R²不变；标签相撞仍是合法项，observer互撞只使分离指标为0。

对每个CRB普通Wick上包络项保留该限制。36个open diagrams可以去掉所有距离限制，因为源权与G非负，总贡献≤36λ_R³/c_R。9个bubble diagrams的双边一定连接三个observers中的两名；分离事件强制这对距离>r。只去掉另两个距离限制后，其full sum正好因子化为P₁P₀与截断 \(\mathfrak B_R^{>r}\) 的乘积，≤V_R²λ_R\(\mathfrak B_R^{>r}\)。没有对marks作宏观条件化，也没有把某个未被限制的原source pair误当observer bubble。这证明RUI16的36与9。

对r<|d|∞≤R，完成平方与H_A平方包络给C A²λ_R²Σ(1+|d|∞)⁻³。若r≥1，harmonic shell区间界为C[1+log(R/r)]。若0<r<1，d=0已被严格排除，界C(1+logR)≤C[1+log(1/ε)]，因为εR<1。ε=1时内区为空。外区所有d>R的Gaussian尾完整保留并贡献至多CA²λ_R²。

故RUI17的对数只依赖relative cutoff ε，而不依赖未限的R。它没有声称完整bubble比率一致有界；未截断的近对部分由另一条原law估计单独控制。

## 6. RUI18–20：确定性三元组分解及small-R闭合

固定K_a后，M_a³就是所有ordered triple的非负源积和。任何未分离triple有三个unordered observer pairs之一满足≤r；对此union bound，固定close pair后剩余observer在同一K_a求和恰为M_a，得到路径逐样本M_a³≤S_ε+3M_aP_ε。重复observers、singleton均包括，未抽取任何独立新triple或新root。

在M_a>Lλ_R上除以正M_a，得到M_a²≤S_ε/(Lλ_R)+3P_ε；乘尾指标并在非负右端去掉指标后期望，代入RUI13/17与除以λ_R²，恰得RUI19。该步没有从小L²推小平方，也没有把E[M_aP_ε]因子化。M_a=0永远不在L>0的尾事件。

关键统一量词是固定L≥1后按R分支。若R<(L/K_A)²ᐟ³，确定性Z_a≤K_AR³ᐟ²<L，尾为0。在互补分支有R⁻³ᐟ²≤K_A/L；等号半径也合法，Z_a≤L本就不贡献严格尾。即使(L/K_A)²ᐟ³<1而第一分支为空，互补不等式依旧成立。

取ε=L⁻²ᐟ³∈(0,1]，由凸性(a+b)³ᐟ²≤√2(a³ᐟ²+b³ᐟ²)，原对角项和ε项合计≤√2(1+K_A)/L。另一项是[1+(2/3)logL]/L，所以对所有R∈同一H_A都得到C_A log(eL)/L。这里没有要求R随L趋无穷，或只沿某个collapse子列取L；也不需要δ_R logR的额外速率。

## 7. RUI21–23：双根、p矩、UI和原事件

对s,t≥0且s+t>L，max(s,t)>L/2，且(s+t)²≤4max(s,t)²。因此RUI21右端至少包含4max²，证明逐样本式，包括严格阈值边界。原ordered roots交换对称给双根tail由单根L/2尾的8倍控制。L≥2时应用已证式；1≤L<2用旧60/c_R≤60二矩及增加固定C_A，故RUI5第二式无小阈值缺口。共同component或a=b不需独立性。

令Z=Z_w≥0。Tonelli逐点积分 \((p-2)Z^2\int_0^Zt^{p-3}dt=Z^p\) 对p>2精确成立，不先假设p矩有限。t<1部分被60控制；t≥1部分由tail界控制为常数乘
\[
(p-2)\int_1^\infty t^{p-4}(1+\log t)dt=(p-2)[(3-p)^{-1}+(3-p)^{-2}]<\infty
\]
当且仅按此论证p<3可用。因此RUI6的每个固定p∈(2,3)常数有限，允许p↑3时发散；没有误述端点。RUI5以L=√K给sup E[Z²1_{Z²>K}]≤C_A log(e√K)/√K→0，这是真正平方UI。

对任意同原Q_R事件E，Hölder分别以(p,p/(p−1))及(p/2,p/(p−2))给RUI23两式，概率幂1−1/p及1−2/p正确。它们是annealed原记录事件界，不是给定targets或history后的条件矩上界。Nominal history/共同stop可以同记录保留；不换law，也不抹掉inverse residual source、B_xy、clock权重或CP flags。具体费用还需它自己的同-law路径支配，本稿只提供被支配质量的事件界。

## 8. 原临界法则、cutoffs及全部限序

RM10在实际critical law的来源已核：固定finite sources、marks和observers，以finite positive witness paths先过free outer boxes，再扩大witness球得所需upper inequality；随后在固定R移除summable源／observer截断。并不靠全无限current-law TV或未证非局部conditional equality。

RUI16的更强色矩接口直接承接已完整独审CRB：先固定有限物理labels，KS／critical-rooted给完整有限rooted-support data及component partition的TV；加fair colors是同一kernel。新的observer-separation指标确定、有界且不随外盒变化，因此该passage原样成立。至少有限的fixed-source tilts可依赖其位置，绝不要求uniform-mark tilt常数。

在每个fixed realR，单根质量和绝对色和≤W_R，P_ε≤W_R²、S_ε≤W_R³，七标签未归一分子和≤W_R⁷；四标prior的未归一分子由四重源积支配，正normalizer c_RV_R²通过。故先固定labels过盒，再移source/observer cuts合法。其后RUI7–22才在已构造的原law族上做deterministic uniform估计；小R分支也不交换外盒与变化R的极限。

不需要一同过限的随机NS stop，因为新moment theorem先属于complete marked-current law；将同一原算法记录/stop作为其函数或既定扩展附着，不改变这些边际与事件Hölder。本文没有对随机删图套原H_A，也没有从bounded finite graph例推出无限critical宏观下界。

## 9. 成果、未付部分与最终处置

RUI实质补上的是：在每个固定H_A上，无δcollapse前提，原properQ normalized root squares的定量统一尾C_A log(eL)/L，以及所有固定2<p<3矩和平方UI。它使用同根近对／分离三元组拆分，既不需要先付完整静态bubble，也不与CRB保留log的上界矛盾。

仍未证明：p=3一致矩、完整bubble比率一致界、任意real-scale／任意collapse序列与固定H_A的交会、inverse-source occupation、signed deletion-capacity drift、正native capture、非Gaussian幅度地板、固定纯幂全mesh唯一场或Möbius共形性。已有all-real RM二矩仍按原范围有效，但不因此把RUI的H_A前提删掉。任意有限A族上的UI不允许无界A_R替换。

完整source ledger保存作者原账和freeze的原UTF8，可逐字恢复全部headers、数组顺序、嵌套历史records、roles、null/pending及作者display记录；审者独立fresh/retained范围另列，不覆盖原字段。首次显示截断及其完整补读如实记录为显示事件，不当作数学失败，也不假称第一次已全读。元数据仅自写uv，数学／枚举／模拟／symbolic／旧checker／收到helper执行0，原件与仓库写入0。

最终处置为冻结的RUI完整非作者 **PASS**，无待修问题。既有CRB包与其整合基础草稿保持原字节；本票不包含任何未冻结的并行signed-background或QVL候选，也不重发CRB/HS自己的审票。
