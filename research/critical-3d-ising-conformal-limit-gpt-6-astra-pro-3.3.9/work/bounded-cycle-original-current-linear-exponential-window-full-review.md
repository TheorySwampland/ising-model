# BCX-author-v1：完整非作者、非盲审查

Ising **3.3.9**；2026-10-12 UTC。唯一数学作者：/root/source_split_review。冻结后指定的唯一完整非作者、非盲审者：本线程 **/root（Lacia）**。

**完整判定：PASS。** 覆盖 BCX1–29、全部未编号证明、原概率/退化/来源/角色及整份 author-freeze。数学必改0，blocker0，候选修补0。只有这一张完整新票；不按章节拆票，也不增加祖先票。必须保留固定环数、bare Q 与原 Gram/实际输出的不同范围。

## 1. 冻结对象、指定顺序和实际读取

两件均在 /workspace/scratch/8adc72944d9b/，均0CR、0NUL、有finalLF。

| 文件 | Bytes / LF | SHA256 | Git blob |
|---|---:|---|---|
| bounded-cycle-original-current-linear-exponential-window.md | 24616 / 318 | c6c0036d66bcc80f31f910acd46aab504629055299ebfdfe049d732ac6912e31 | 7425e3bb040930d69d97ebfc7dad6b3cae9b416a |
| bounded-cycle-original-current-linear-exponential-window-author-freeze.json | 37935 / 321 | fd236bd3bd777ecf96d2e013b470b193f3e3c3902a9a0b3a8943956ae9fee83f | 9177aa092978c83ec091bbd05427a23c26b69b40 |

作者22:34:47.060717 UTC整体末守卫并正式交付后，本人才接受本BCX完整审查指定。本人另一JVO候选已于22:37:32.535691 UTC整体冻结；其形成未用BCX正文。本BCX指定在两次冻结之后、首次打开BCX前生效。22:38:04.920748 UTC先核精确两件身份，再首次读正文。

本人实际完整读取main318为1–165、166–318；freeze321为1–130、131–245、246–321。全部输出无截断。22:38:59.576799 UTC核75旧input路径、main、freeze共77个不同路径及90个描述符，0 mismatch。此行政核验不增加77份全文阅读。

本人未参与BCX形成，未给其新公式、证明步骤、修补或候选编辑，未打开145LF形成checkpoint。此前收到的是范围进度和冻结后的结果摘要。本人是旧FLE/WPT/DHT等审者及来源采用者；作者是这些旧稿作者。本人同时是已冻JVO作者，作者现受指定审JVO；两新稿的形成、数学和审查各自分立，互不成为未冻结前提。非盲、非作者身份据此披露，不声称与全部祖先毫无关系。

## 2. 原完整法则与全部退化：BCX1–8

PASS。删除零耦合边后完整物理顶点仍在，正耦合块中的theta严格处于(0,1)。对根只要求F_k>0，允许q_k=0；其所属块才参与本bare-Q环数。不同正块的零场相关为零，且两份current在其他块精确因式分解归一化，所以它们不可能进入根分量。这不是忽略原完整谱帽；无关源为零但被观测的块仍属于BCX2完整矩阵。

根的原端点混合w_xG_kx/F_k、两份factorial integer current、完整并支撑和重复x=k的物理根均保留。概率无需活跃Gram根。全部pin是有序occurrence，同址仍是多个标签。边界有限、源分区为零的零项不另作概率。

主定理常数C_r(n)=4^r binom(2n+3r+2,r)，K_0=1及K_r=[4(3r+2)]^r适用于n≥1；零阶单独准确为1。证明确实只需qF≤w和非负性；完整rho≤1作为原共同合同保留，而非暗中换成source-active帽。r=0、单点、全零率、q_k=0均没有除率的步骤。

## 3. 精确奇偶分解与原源分母：BCX9–14

审者独立按每条边的奇/偶整数和重建：
sum_even J^n/n!=cosh J，sum_odd=sinh J。因此source partition为prod cosh J乘z_D。自旋高温展开同样给G_uv=z_{u triangle v}/z_empty，空偶图确保z_empty≥1。固定spanning tree后非树边有r个自由二值，叶消元唯一决定树边，偶数边界保证最后根约束；两个边界空间均有2^r元素，包括重复端点。

简单u到v路径的对称差映射为双射，逐边theta因子精确多出已选重边的theta^-2≥1，因此
\[
G_{uv}\ge\prod_{e\in\gamma}\theta_e .
\]
零耦合已经分块，不会除0；空路径给G_uu=1。没有未经证明的比较定理藏在此步。

给定两个原奇偶图后，各边整数计数条件独立。j_e>0边必出现；j_e=0时两份current都为偶，二者同时为零概率正好cosh(J_e)^-2，故并支撑出现概率theta_e²。该Bernoulli描述只发生在精确条件分解里，原law没有被替换。

两份奇偶权相乘为theta^(eta1+eta2)/(z_{kx}z_empty)。乘原G_kx=z_{kx}/z_empty恰消去源分母，得BCX14的z_empty^-2和全部4^r通道。没有对G_kx取统一下界，没有删绕环通道。若x≠k，eta1仅有两个奇点；每个其连通分量的奇点数为偶，故k和x必在同一个强制分量。x=k时根单点和vacuum通道仍有效。

## 4. 最小连接见证数：BCX15–19

这是本稿新增的主要组合步骤，完整核查如下。

先收缩每个强制分量的一棵树，再删产生的自环，可得收缩图环数不增。原j=0随机边即使变为平行边也按物理身份分别保留，独立开边概率不变。随机自环不影响连接、其状态和恰为1。根类含k,x，n个pin像与根类的实际不同terminal数s≤n+1。s=1时空边集是唯一inclusion-minimal见证，单独有效。

对s≥2，每个minimal见证是树且没有nonterminal叶。依次去掉K的nonterminal叶，再压缩degree-two nonterminal链，任何minimal见证对该链只能全用或全不用，否则有nonterminal末端可删。链边身份保留，因此原见证注入压缩后见证。两条平行边压成自环时，原minimal树不能把该非terminal回路全用，压后同样不能选自环；不存在遗失额外合法见证。

操作保持terminal连通图。剩余b个nonterminal度至少3，s个terminal度至少1，loops按度2计。对环数r'≤r及边数m'，
\[
b-s\le\sum_v(\deg v-2)=2r'-2,\qquad
m'=s+b-1+r'\le2s+3r'-3.
\]
该计算允许多重边、自环和压缩后没有nonterminal。s=1已经单独处理，未把其退化错误代入。

每个minimal terminal树可扩张为全图spanning tree。因原树已含所有terminals，新增枝只能附着，不能以两个连接点创造环；剪去不含terminal的末枝准确返回原minimal树。因此spanning-tree到terminal树的剪枝为满射，minimal数至多spanning-tree数。后者每个补集有r'条有身份的边，至多binom(m',r')。

令L=2s+3r，m'≤L且r'≤r≤L/2，遂
\[
N_{\min}\le\binom{m'}{r'}\le\binom L{r'}\le\binom Lr
 \le\binom{2n+3r+2}{r}.
\]
这是有效上界，虽不锐；不需图大小、degree-two长度或耦合下界。没有把不同见证当作互斥，也没有暗中要求K是simple graph。BCX16–19完整PASS。

## 5. Euler提升和所有有序pins：BCX20–22

条件连接事件的每个开边实现都包含minimal见证；有限union bound为每个见证付prod theta_e²。提升时选中见证触及的完整强制分量，保留该分量全部j_e>0边及其j_e重数，随机见证边重数2。这样辅助multigraph连通并含k,x与所有pins。

所有未选强制分量没有k或x，故其内部weighted奇度为空；选中的总奇度仍仅k,x，或重复端点时为空。随机边双重不会改变奇度。Euler trail/circuit因而存在；见证为空时仍有根强制分量或根单点。辅助图只是权重证书，原抽样仍在原条件和中。

实际完整奇偶prefactor还含被遗漏强制分量的theta因子，都≤1，所以“prefactor乘见证概率”≤W_*。其他随机边都在原条件概率中求和为1，没有支付遗漏成分的虚假独立分区。

沿Euler遍历按首次到访安排每个有身份pin；同址occurrences可同一时刻连续排列，根pins可放起点。把trail切成n+1段后，loop erasure仅删除权重≤1的边乘积；每段用BCX12得到相应G。因此某个完整排列的相关链支配W_*，所有排列之和更大。重复标签、重复源、零率物理gate和空段均保留。

同一排列可服务多个见证；所需见证数已经单独乘入。再乘4^r通道和z_empty^-2≤1，得BCX22。若pin跨正块，左边连接概率0且每个整条相关链跨块为0，式子仍成立。此证明无current-support FKG或未知高阶cumulant符号。

## 6. 原源响应链、常数和真实指数：BCX23–27

对每个有序pin展开非负局部标记，乘原w_x/F_k并求原端点x，相关链末端恰归并成原F。每个排列对应
\[
[(G D_{b^{(\pi(1))}})\cdots(GD_{b^{(\pi(n))}})F]_k .
\]
这准确证明BCX23；保留每个物理窗口的位置、同址occurrence和零率gate，没有把任意新标记当成新source experiment。所有b=q时n!项相同。

原qF≤w经非负G相乘给GQF≤Gw=F，迭代给(GQ)^nF≤F；无须在零源块除F。对r≥1，
\[
\binom{2n+3r+2}{r}
\le\frac{(2n+3r+2)^r}{r!}
\le\frac{(3r+2)^r(n+1)^r}{r!}
\le(3r+2)^r\binom{n+r}{r}.
\]
最后一项使用逐因子n+j≥n+1，j=1,…,r。r=0取常数1。因此BCX7全部系数成立，粗常数无最优性暗示。

零阶为1，逐阶界仅用于n≥1。先有限非负指数和，再单调收敛；r+1个几何级数的非负Cauchy product给binom(n+r,r)，严格0≤lambda<1，得到BCX8/26实际期望。lambda=0准确给1；不存在从有限低阶矩推指数或形式heat展开。

统一r≤r0可从一开始以r0控制通道、witness和degree bound。tail/UI由同一个实际原Q下的指数期望控制：
\[
E[M^a1_{M>L}]
\le E e^{\lambda M}\sup_{x>L}x^a e^{-\lambda x}\to0
\]
对每个固定a>0及0<lambda<1成立。各b≤q窗口的固定混合幂由M的相应固定幂支配；没有迁移到Pi0或native法则。BCX23–27完整PASS。

## 7. 阈值、真正范围与未付接口：BCX28–29

本人刚在FLE审查中实际全文重读并接受WPT main440、freeze162、review132、actual acceptance78；这条旧闭环的原有限路径族和真实UI/端点发散可直接复用。它属于每个r_k≤r0的类，所以lambda≥1类sup无穷。BCX28是旧WPT的包含推论，0新祖先票；不是exact-r≥1的阈值锐度，也不推出Gram或时间锐度。

BCX23的源响应链没有给循环版median删除矩阵或原根指标A^aP比较。原Pi0若使用必须保持一次g、原全T0、相同根及全部重复/对角，但本稿没有迁移bare-Q指数到它。旧GL的归一化通道比较及未归一化总质量也未因奇偶计数得到循环扩展。

结论允许固定环数核心、任意subdivision、任意挂树和观察位置，不要求源/率均匀。常数随环数增长；这里未证明这种增长必要，更没有反证一般all-r指数。原三维盒子的环数增长使其不属于固定r0一致类。一般actual第一质量、signed moving Hessian/MC9、原正第四幅度及全部原问题保持OPEN。

## 8. 来源读深、先行信用与完整封口

| 来源 | 审者本次真实范围 |
|---|---|
| BCX main/free | 全部318/321LF，前述完整分段，未截断。 |
| FLE五核心 | 刚由本人完整读1096LF、唯一审查及采用；本BCX不再加票，也不重新宣称逐件新读。 |
| WPT四核心 | 前述FLE阶段本人刚完整812LF重读，保持相同原字节。 |
| ALB | 本人既往实际完整493/297/58LF范围保留；本次不新称整链重读。BCX9–27自足复核。 |
| PG main | 本次新读278–312/689LF，区分factor-incidence cycle rank和这里的物理图cycle rank。 |
| UR main | 本次新读1–135及455–539/539LF，合计220LF；不是作者的完整539LF。核UR6/7/四根表示障碍的范围，未新读UR完整审票或接收。 |
| FCM main | 本次新读1–160/499LF。核等正源、原global rates、有界连通块大小及实际mass–curl范围；未新读余下339或完整审票/接收。 |
| 145LF形成checkpoint和其余保护路径 | 身份/来源记录，未新增审者全文读取，不作BCX隐含数学前提。 |
| 外部primary或一般高阶理论 | 本次未新开论文；BCX有限组合和指数级数证明完整重建，不借用未读外部定理。 |

UR/FCM的有限实际成果范围保留，原作者与贡献者按正文署名不变。读取其main中历史pending措辞不用于推断目前没被采用。这里的有界查重不等于全库或全球priority结论。作者的实际UR539、FCM160和其旧来源读深不转记给本人；身份检查与语义阅读严格分开。

逐项最终覆盖BCX1–29及所有未编号文字：原合同、exact parity/source cancellation、multigraph minimal-witness count、Euler权、ordered/local marks、原适配链、全部常数、真实指数/UI、退化和阈值域、source/formation角色全部PASS。0必改、0blocker、0候选修补。主稿和freeze原字节不变。

本次仅新写这份完整票及其review-delivery；不修改任何冻结候选/来源、canonical/staging、其他unit、共享或remote。没有数学程序、数值、模拟、CAS、current枚举或checker；uv Python仅用于文本/JSON/字节/行数/hash/时钟。AGENTS2正文未读。最终完整self-read、末守卫及正式交付将在写成后实际完成，实际作者须本人读最终两审件再独立接收，root不预签其动作。

