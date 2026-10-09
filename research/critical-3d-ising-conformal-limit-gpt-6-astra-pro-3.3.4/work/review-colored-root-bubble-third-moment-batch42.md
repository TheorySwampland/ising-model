# CRB 完整非作者独立审查：同 proper-Q 的根着色三矩与静态泡图

Ising 3.3.4；审者 /root/audit_response；作者 /root/audit_native。结论：**PASS**。本审查覆盖冻结主稿全部224 LF、CRB1–22、全部未编号证明、边界、限序与归属。数学、法则、尺度、来源范围的必修改均0。新增的是一份CRB完整非作者审查；祖先新增审票0。原始三维临界非Gaussian共形标度极限仍OPEN。

## 1. 精确对象、角色和实际读取

审查主稿 next-batch-colored-root-bubble-third-moment.md 为18,921B／224LF／0CR，Git blob c0fef609e7f2159b1a5b83e183e11b78c0201e52，SHA256 0e1424f9150c7c8ceb9f6a8329329d28e916562f05b8273a8efca8850156b2fc。作者来源账为25,678B／512LF，blob082dc2edb28dfc44310b78a276845976b6bc32e7；freeze为7,351B／163LF，blobdce44fe5f11c0c7d2154407145d0fe5d53514621。三件均全文读取，全部身份在伴随来源账绑定；原件没有修改。

Native 独立形成根着色恒等式的本次应用、原四标源收缩、36+9分类和泡图上界。按冻结原账，root提出后继研究方向，收到公式后选择成稿路线并要求明示泡图与对数边界，没有提供CRB公式或修补；root后到的signed-drift／交叉项探索不作为本稿前提。我在CRB冻结前未收到发展证明，未参与形成，也没有给作者新推导建议。

我此前为MR作者、HS/HM/DCI的既有非作者审者，TCM是已完整读取的前提而非我独审。MR的旧pair-source颜色接口作为背景，不使我成为CRB作者；同样不能把本审查计算为MR自审或任何祖先新票。Scale的TCM数学审查及其后纯格式核对保持原角色。作者稿与原账中的pending／null均保留其历史含义，后到本PASS另行记录。

本轮新读的直接来源是：普通Wick修复主稿全174LF、完整审稿全224LF；RM-v2 LF1–145；KS全146LF；critical-rooted LF35–149；P22审稿LF120–149；HS-v2 LF1–62；MR LF1–150，合1,046个源正文LF。另保留已有真实读域：RM全267及审126、rooted全188、P22审1–8及120–149、HS-v2全214、DCI全264、TCM-v2全185、HM全177。它们不全算本轮fresh，也不继承native的1,409LF计数。MR本轮只记录新读150LF和原作者角色，不为本审查额外扩张其历史全文计数。

12个直接源身份全部实核。原账9项canonical绑定逐项与保存的399c3ff0ed6749a2be6c0d6bb8cd93b88fb415fa完整树匹配；3项scratch前件的canonical_binding=null原样保留。作者freeze列出的supporting及10件predecessor身份亦实核，作者helper仅查字节、未读取为证明或执行。没有新external primary阅读；旧源稿及原ledger的primary读域不转记成我的新读域。后到六peer报告及EH读取不作CRB新前提。

## 2. CRB1–5：原图、源和 proper-Q 归一化

有限loopless图、有限非负铁磁耦合、零场free boundary足够；零边可删、图可断开。w≥0且非零给V≥Σw_z²>0。Cauchy给EX⁴≥V²，普通四点配对支配与非负源收缩给EX⁴≤3V²，所以1≤c≤3。F*≥max w_z>0。图中与源无关的独立分量允许存在，不除以其F值。

四个ordered physical marks的权重总和恰为EX⁴=cV²。parity边界用XOR，但a,b仍是physical roots；a=b及四标全消去时均保留singleton／完整组件。断图中若源A在某connected component有奇数电荷，则g(A)=0，该tuple不抽取不存在的conditional sourced current。全文后续用无除法形式包括它，没有把零质量source-law任意定义后使用。

M_w=M_a+M_b故意重复计算共同分量。这不是union-mass，也不是fresh FK mass或pair-pair实验。后续几何矩与实际NS政策独立；原law边界与RM/TCM/DCI一致。静态fraktur B=Σ_{u,v}w_uw_vG_uv²在此单独定义，不等于旧calligraphic B(δ)或ordinary deletion loss。

## 3. CRB6–8：同一整数支持上的颜色与一般源切换

先抽原Q marks及两integer currents，再条件于其完整positive-support union给每个component独立fair sign。这个Markov extension严格保留原边际。只在条件期望中使用Rademacher cancellation，不声称η本身是Ising spin或FK颜色，也不把额外sign记作原NS可见记录。

对even formal list B，某component所含出现次数为奇时，该component的一个fair sign使条件色矩为0；所有分量偶数时乘积恒1。这正是B-boundary subcurrent可行性：在occupied total multigraph的每个component，boundary必须偶数，反之可沿其spanning tree实现偶边界。重复physical labels按component内出现次数mod2参与；其physical weights与root不删。

独立重构CRB7时，固定total integer current N，将每条边的N_e个副本视为可区分。满足first-color boundary A的着色，其second boundary自动0，因为∂N=A。若B在N上可行，固定一个B-boundary副图，沿它逐副本交换两色，得到boundaries(A△B,B)的可逆映射。各色factorial sums等价于N的共同权重乘边副本选择数，故该映射保留总factorial权。右侧所有配置自动B可行。除以(Z0)²而非ZA Z0，恰得

\[
g(A)E^{A,0}1_{\mathcal F_B}=g(A\triangle B)g(B).
\]

如果A在底图某component不可行，B与A△B不可能在那里同时偶数，故右边也0；这证明无除法版的全部源域。B为空或形式标签成对消去时，两边都退化为g(A)，没有例外。此证明使用完整integer support，正偶数counts不可漏掉。只有正质量A才进一步除以g(A)得到CRB8。

一般switching与fair-component coloring是旧机制；本次应用从主稿的factorial计数直接可重构，不依赖MR pair-source law等同于四source Q，也不用旧coupling的额外allocation结论。

## 4. CRB9–10：条件色三矩和原七标签收缩

固定currents，以root component质量m0=M_a、其他质量m_j写Y_col=ε0m0+Σ_jε_jm_j。展开ε0Y_col³后，存活项只有m0³，以及在三个位置中选一处root、另两处同一其他component的3m0Σ_jm_j²。所有质量非负。因此

\[
E_{\rm col}[\eta_aY_{\rm col}^3]
=M_a^3+3M_a\sum_{C\ne C_a}m(C)^2\ge M_a^3.
\]

这里的正性在平均颜色后；逐色样本η_aY_col³可以为负，稿中没有错误地逐样本比较。正交叉项被舍弃是合法上界步骤，不意味着该项为零或已在别的signed drift中付清。

B=(a,u,v,z)、A=(a,b,x,y)的XOR给A△B=(b,x,y,u,v,z)。乘原四标w_aw_bw_xw_y g(A)/(cV²)及三个observer weights，g(A)准确消去，留下g6(bxyuvz)g4(auvz)和七个physical weights。a的parity在第一factor取消，但w_a仍留在第二factor的源和中。

初始g(A)=0的tuple，在CRB7无除法式中整个product为0；物理标签的任意重复均已经允许。因此CRB10不是以改变五标law取得的等式，也没有隐藏Π normalizer。真正共同分母始终cV²。

## 5. CRB11–13：仅普通Wick，不恢复失效spectator式

重新读取的gaussian-detection-repair §4及完整旧审稿§6允许普通有标号配对支配；旧高阶defect与实际低阶Ising spectator的普适上界仍明确撤销，CRB没有使用它。

对无x1重复的even list，x1是first-current source，其component须有另一个奇源，故对其他formal positions的connectivity作union bound。pair-switching把g(A)P(x1↔xj)变成G_1j g(A△x1△xj)。重复其他标签只造成非负过计。若x1本身重复，在递推和中任选其重复位置j，G_1j=1且删除这两个出现不改left moment，已单独支配左边。不可行left为0，GKS保证right非负。归纳后得到包括全部重复的普通配对式，在k=2和3的用途充分。

P_k是一个有k个internal formal positions的open path，其k+2个位置各贡献一次w。P0=V。求端点v0得F_{v1}≤F*，留下P_{k−1}，所以P_k≤(F*)^kV。没有无权row-sum或空间可和性前提；源权0时相应项0。

## 6. CRB14–16：手工核对36+9与常数

两个Wick factors共有15×3=45项，图论分类在七个formal positions上完成，不假定物理位置互异。a,b,x,y的形式度都是1，u,v,z的形式度都是2。每项是连接四个degree-one位置的两条open paths，另可能有仅含observer的alternating cycle。

固定四点factor的一个pairing，设其边为a−i与j−k。三名observers不足容纳长度≥4的alternating cycle；唯一cycle是两种pairing都取j−k形成的double edge。此时六点factor剩下b,x,y,i，i可与三个source positions之一配对，剩余两source再配成一边，故每个固定四点pairing有3个bubble项。三个四点pairings共9项。每项full index sum准确为P1 P0 fraktur B，≤V²F* fraktur B。

剩余每个固定四点pairing的12项无cycle，共36项；三个observers全分布于两条open paths。若分别k与3−k个内部positions，full sum=P_kP_{3−k}≤V²(F*)³。形式components分开后，各位置独立求和使乘积因子化；不同formal positions碰到同一物理顶点只是这些求和里的合法项，不把它们预先identify，不需要对角修正。

故45项总上界为36V²(F*)³+9V²F*fraktur B；结合条件色矩并除以正cV²得到M_a常数36、9。对非负s,t有(s+t)³≤4(s³+t³)；Q在ordered a,b交换下不变，所以E M_w³≤8E M_a³。于是M_w常数288、72，a=b／共同component时仍成立。整段是纸笔分类，没有程序枚举。

## 7. 固定源到原临界law：支持TV、颜色kernel与尾

KS §2把任意固定even sources写成有限路径XOR，对两vacua分别作有界parity tilt，再加相同double-even decoration，只改有限边。这给原临界固定source laws的所有support components有限；tilt常数可随路径长度指数增大，不是uniform-mark输入。critical-rooted §§3–4的countable finite-root-data argument给固定有限seeds的完整decorated support TV。CRB所用只是连通partition与root mass，不需要全无限integer数组TV。

固定finite marks与finite observers后，完整rooted support有限a.s.；其每个finite atom由有限incident边资料决定，概率收敛且limiting countable law总质量1，故TV。为每个已知component加独立fair color是Markov kernel，不增加TV；于是所用finite color moments也通过。无限格点可依固定vertex enumeration给components选least vertex配置独立sign，是同一current realization的可测附加随机化，不重抽currents。这里不需在不同外盒之间构造support单调耦合。

随后才固定任意real R≥1，令w_R为完整未截Gaussian，W_R<∞。固定tuple下root mass与|Y_col|≤W_R，原mark numerator由四重w乘积支配，CRB10七标签和由W_R⁷支配；c_RV_R²=EX_R⁴>0。源截断改变mark numerator与normalizer均由绝对可和dominated summation控制；finite observer截断亦有确定性尾。两者在fixed-source outer limit之后移除。无需把可能很大的fixed-path tilt常数对marks积分。

因此所得不是某个未识别有限盒expectation极限，而是由原固定source laws按完整四标prior混合的实际Q_R矩及其着色extension。若要同时移除cuts，可先分别控制有限index子和再用w七重尾统一支配；没有uniform-growing-R假设。

原homogeneous critical covariance有正spectral measure；lattice Gaussian的Fourier transform由Poisson正和给严格非负。平移卷积的Fourier phase绝对值≤1，所以F_{R,u}≤F_{R,0}=λ_R，GKS保证非负。有限free-box且截断的F逐点≤full original response，故可在passage前统一以该fixed-R λ_R替代F*。泡图由非负和通过。任意删图没有被赋予同一平移谱结论。

这证明CRB17–18的每个真实R版本和其全部常数；不证明outer-box/source-scale固定比例速率、uniform R third moment、全数组TV或Π与Q一致。

## 8. CRB19–21：H_A包络与真实对数损失

HS-v2已读定义与CRB19逐项相同：一个固定finite A，内区G(d)≤Aλ_R R^−3/2(1+|d|∞)^−3/2，外区≤Aλ_R R^−3。若H_A非空，d=0已迫使A>0；负A的空族不会产生实际应用。不能随R任选A_R再沿用uniform constants，也未假定H_A包含所有大real scales。

以d=u−v完成平方，w_R(u)w_R(u−d)=exp(−|d|²/(4R²))exp(−|u−d/2|²/R²)。每轴shifted Gaussian sum在R≥1下≤CR，half-lattice shift不影响常数，给CR³乘外Gaussian。内区将G²包络代入后R³与R^−3消掉，留下CA²λ_R²Σ_{|d|∞≤R}(1+|d|∞)^−3；shell size O((1+n)²)使其≤CA²λ_R²(1+log R)。d=0及非整数R都包括。

外区用G²≤A²λ_R²R^−6，convolution前因子CR³与完整Gaussian差变量和CR³抵消，得CA²λ_R²。因而CRB21保留了完整尾和log，而非把临界endpoint指数误作严格可和指数。只能推出H_A上的normalized third moment O_A(1+log R)，unbounded H_A本身不去掉log。

## 9. CRB22、UI及原事件的边界

对原proper marked-current law中的任意event E，Holder准确给

\[
\frac{E_Q[M_w1_E]}{\lambda_R}
\le
\left(\frac{288+72\,\mathfrak B_R/\lambda_R^2}{c_R}\right)^{1/3}
Q(E)^{2/3}.
\]

E可以包括由原marks／currents产生的nominal history或retained flags；这里没有改变事件law或删除一个flag后索取其费用。如果某个具体time cost要用该式，仍须先有它由该root variable支配的同law定理。RM旧二矩另给√(60/c_R)√Q(E)，因此取两真实bound的minimum合法，不是比较不同experiments。

若一个指定实际scale family上sup_R fraktur B_R/λ_R²有限，则c_R≥1使normalized root三矩统一有界，随后E[Z²1_{Z²>K}]≤E Z³/√K给normalized square的UI。这是有明示静态前提的corollary。只有H_A时额外log^(1/3)不能在无量化关系的两参数scale/tail limit中删除；第二矩也只自动给Z本身UI而非Z²。

本稿没有将fraktur B比值已界定为“必然不可控”，也没有证明全real uniform third moment。它可以与TCM/DCI的不同上界并列，不能声称因此有Xi、Y或L_H−L_G的预算。正宏观捕获、逆源occupation、原非Gaussian幅度、固定纯幂全网格唯一场及Möbius协变均仍未付。

## 10. 来源、执行、最终结论

本review来源账完整保留作者ledger与freeze的原UTF-8，使原headers、source arrays/order、roles、actual_reading、null、pending、developmental search及execution历史都可逐字恢复。我的新读与保留读域在独立字段列明，不给作者primary或旧review自述扩大读取者。九个历史绑定只核原399c树，不填写未来current intake／publication parent。

全部审查为解析重构。数学程序、pairing enumeration、simulation、symbolic program、old checker和received helper执行0；Python仅自写uv metadata。没有运行作者helper，没有新external browsing，没有repo/旧冻结对象写入。metadata核验与文本写入不算数学测试。审查过程中没有必修请求、数学修补或作者新版本，原作者三件保持最初身份。

最终完整PASS只覆盖准确冻结的CRB1–22及其声明范围。它付出同proper-Q下显式静态泡图的真实第三根矩上界，保留uniform ratio这一未付输入及H_A对数损失；不把着色辅助实验、pair-source MR、switched Π、fresh spins或原NS记录彼此替换。
