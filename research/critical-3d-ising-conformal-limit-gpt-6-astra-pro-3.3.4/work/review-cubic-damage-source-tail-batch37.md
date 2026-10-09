# CDT 完整非作者审查：实际有限删边路由与全部第二源的小源占用

2026-10-09 UTC；Ising 3.3.4。审稿人 audit_response；作者 audit_native。**结论：冻结的 CDT1–21、全部证明和法则／限序通过完整非作者审查，零必修修改。** 本票只审 CDT 新推导，不新增 SC、RSO、CP、KS 或其他祖先票；原作者三件保持原字节。

## 1. 对象、贡献关系与实际读取

主稿 next-batch-cubic-damage-source-tail.md：21359 B /236 LF /0 CR，Git blob e9144dc3eb8948a5e6c375717dde21509d639111，SHA256 dddd315194902a5f5be743408f4d0f1fe0d2b22f08e438f9a875540c82f3a9b7。作者来源账同stem -sources.json：35420 B /742 LF /0 CR，blob a98be7b141add0d3194a970e5a3008edd54ab7b1，SHA684a0257bcc971c459cac5192d9f79e5356984f1abe591704a5acfe41650895f。作者freeze：4924 B /97 LF /0 CR，blob d814a4381f8cd3fee74afa3594b2eb55cffe09ef，SHA2c1cc26e3d50730cacdbd3de25df933947d3b538a2d6fb141a644ed78478d4a8。

我在作者正式冻结后才收到 CDT，未提供其第二源路径见证、外盒几何、三次门槛、宏观标记组合或证明修补。本人是上游 SC 作者，native 是 SC 的既有完整非作者 reviewer；这个交叉角色如实保留，不把本票计成 SC 独立认证。native 同时为 RSO 作者，scale 是 RSO 既有完整 reviewer。root只给低证书研究问题并选择作者已提出的有限盒路线，没有提供CDT证明；scale只作既有来源去重询问，没有参与推导。这一票是 response 对 native 新CDT的真正非作者完整审查。

本任务主稿全部236 LF、freeze全部97 LF完整新读；作者账全部JSON结构及8条完整记录、所有新／继承actual_reading、role、use、pending与元数据边界已读。作者的742 LF结构显示没有截断，不据其嵌套记录把其他actor读域变成我本次新读。

| 直接来源 | 本任务真实读取 | 作用／角色 |
|---|---|---|
| SC main，229 LF | 新选读 LF85–180，共96 LF；保本人原全文作者读域 | 原κ₀／γ的分母、SC13正参数域、三anchor及原Q账；我是其作者，不投祖先独审票 |
| SC完整review，116 LF | 全116 LF新读 | native原独审结论及实际法则／限序／角色 |
| RSO main／完整review，211／120 LF | 复用紧邻本任务的B35完整读回211／120 LF | 其原Q、两色prefix、投影A₁、root clock、已审RM矩／尾及critical输入；不计本CDT fresh LF |
| CP main／完整review | 全271／182 LF新读 | 真正连通保目标核心、单附件分解、common graph/source rule及固定源critical passage |
| KS main | 全146 LF新读 | arbitrary fixed finite even source、实际有限删边及同一nominal规则 |
| critical-rooted main | 全188 LF新读 | 两真free vacua、固定源tilt、有限分量、完整root数据的既有来源深度 |

新来源语义读取为5个全文对象903 LF，加SC选段96 LF，合999 LF；不含CDT自身或元数据，复用RSO331 LF另列。没有新全文读RM-v2及其review，也没有新外部ADS primary阅读；其矩／尾经完整已审RSO合同采用，其finite-component接口经已读KS／rooted／RSO采用。不因CP完整review列了大量祖先而继承其全部来源阅读。

8个直接源身份、8个support元数据及保存完整树均核准。作者账单独的18个不同嵌套本地身份目标保持；若把作者freeze中新增的来源账自身也计入，则本次扫描为34身份声明／19路径，口径不同。CP、CP-review、KS、critical-rooted的4个当前canonical绑定匹配固定2b63完整树；SC、SC-review、RSO、RSO-review沿作者原scratch绑定，不倒填后来的发表。作者fixed_tree_evidence中的7是继承SC旧字段，fixed_tree_scope已明确本CDT只有4；不是7个新source。原98a5历史记录保留。没有请求更新HEAD。

## 2. CDT1–4：原proper Q与删除位置

主稿以实际无限临界自由Z³为主体，有限free box版本另有明确外盒包含条件。四mark先验是 \(w_aw_bw_xw_yg(ab△xy)/(cV^2)\)，实际两流源是 \((ab△xy,\varnothing)\)，nominal policy仍以 \((ab,\varnothing)\)开始。物理标记不因重合消失，只有boundary模二化；Q不是原P双pair先验，也不是成功响应条件律。

正质量前缀包含两个分别记录的parity答案，未读实际源是 \((S_1△xy,S_2)\)。valid CP restriction保留两target后给 \((A_1△xy,A_2)\)。T在目标分离答案前停止；其他允许退出仍计其prequery步。更小的原停止时刻和predictable masks可继续留在d，没有条件化未来成功。x=y费用0，a=b nominal即时停止不构成反例。

原完整两整数流union的 \(K_a,K_b\)各自连通、分别包含a,b；相同component可以重复计数。nominal charge最初在a,b，后续只沿实际已揭示odd边从先前charge传到相邻点，因此全部nominal sources与每次query origin在 \(K=K_a\cup K_b\)。双even回答可能查询非占用边，但不会产生一个不经odd边的新charge。

故每条被删边至少一端在K，另一端至多距K一格。CDT4的6来自立方格每点至多六incidences、每条edge只读一次；\(\sum_{k<T}w(z_k)\le6M_w\)是整个原路径的同一root clock，不是额外Gaussian时钟假设。没有声称每条删边属于current support；主稿特别保留这个区别，正是下一节外盒路由需要的较弱几何。

原完整K和U在固定四标记Q下有限，因KS的任意有限even源tilt及rooted采用的critical two-free finite-component输入；对固定R可数mark混合仍a.s.有限。它们是同一原样本上的隐藏见证，不加入算法滤过。实际未读源由prefix确定、root几何是未来样本数据，这两个角色没有混合。

## 3. CDT5–7：第二投影源与最短vacuum证书

新 \(A_2\subset K\) 的论证正确。若某保留core顶点本来就是nominal第二源，已有包含。否则投影新root z来自某真实one-vertex attachment中奇数个away-from-root第二源；实际第二流没有target shift，因此其在附件的限制以z为odd boundary。z的有限occupied component必须再含至少一个away源。该源在原K，连接边是原第二current的边，故z也在K。同根多个附件先模二合并，cancellation只删点，不破坏包含。

无限附件并非不经证明就可用有限component奇偶：它是原固定finite-source pair的restriction，total components已a.s.有限，第二流component亦有限。这一点由明确采用的KS／rooted／RSO接口保障。没有将A₂包含扩展成所有B或所有附件包含。

在每个实际第二流restriction的component内，A₂的boundary数为偶数；每个含A₂点的component既与K相交，其所有边又是原total-support边，故整个component属于K。各有限component内取树及其A₂边界的unique mod-two子集，合并给B内有限T-join，边数至多 \(|K\cap B|\le U\)。因此最小长度 \(\ell_2\le U\) 无需target connection事件，也无需ζ下界。

最短join是已知B和有限A₂的函数，并非直接选这条隐藏current路径给算法。B连通、A₂可行even，存在有限join；有限join集合可数，长度在非负整数中有最小值，固定枚举打破tie。在实际countable prefix空间上这是可测的prequery选择。A₂空取空join、\(\ell_2=0\)。

原SC归一为 \(\kappa_0=t^{\ell_2}/g_B(A_2)\)，不能漏掉真实source分母。\(g_B(A_2)\le1\)给 \(\kappa_0\ge t^{\ell_2}\ge t^U\)；沿该join的GKS和edge lower bound又给 \(g_B(A_2)\ge t^{\ell_2}\)，故κ₀≤1，\(0\le\log(1/\kappa_0)\le U\log(1/t)\)。方向及两端正确。

CDT引用“原M、ρ”沿SC13精确理解为 \(M>0,\ 0<\rho_{\rm cov}\le1\)，\(\eta=\min(1,\rho_{\rm cov}/(cM))>0\)。γ须确实包括这一**最短**vacuum项，其他正确SC项用max加入；在原retention flags上γ≤ζ。随意选更长join的旧γ不自动满足新的长度预算，本稿明确排除。这里改的是允许选择的可测证书，不改原current law、source或policy。

## 4. CDT8：低证书事件的原占用

若 \(U\le n\)，则 \(t^U\ge t^n\)，γ≥ηκ₀≥ηt^U≥ηtⁿ。因此严格事件 \(\{\gamma<\eta t^n\}\)逐实现蕴含U>n，对任意实n≥0成立，不需对n取整。把事件指示放入原predictable d后，去掉d≤1并用同一个原clock即得
\[
E_Q\sum w(z_k)d_k1_{\{\gamma_k<\eta t^n\}}
\le6E_Q[M_w1_{\{U>n\}}].
\]

没有把隐藏U换为可观测flag，也没有把一个terminal mask移动通过条件期望。只需每个prefix的点态蕴含，随后整体路径求和。若将γ解释成ζ的minorant，d保SC原guards；单纯数值low-tail蕴含用的是显式γ≥ηκ₀。多anchor用max只计同一份budget，不付三次。n=0仍按原蕴含和clock使用；原U至少包含两个物理root的重复计数，故右端是完整root质量预算，不能声称此时γ≥η或左端为空。

低γ尾因此在随λ衰减的指数门槛下得到控制；绝不是已证任意固定ε的 \(\{\gamma<\varepsilon\}\) 频率趋零。

## 5. CDT9–10：真实有限damage外盒路由

本段独立重构如下。K是两个有限连通sets之并，分别包含a,b，sizes之和≤整数u；令 \(d=\|a-b\|_\infty\)。从root到自身component任一点有不超过该component顶点数减一的simple lattice path。故所有K点距a至多u+d−1。每条F边至少一端在K，另一端距a至多u+d。

取整数 \(q=u+d+2\)，闭立方盒 \(Q_q=\{\|z-a\|_\infty\le q\}\)。每条damage边的两端距a至多q−2，因此盒面边以及所有incident于盒面的边均未删除。这两格余量比所需更充足，没有把F误限于occupied edges。a=b、两sets重合或singleton都只使估计更宽。

盒面最近邻图在d=3连通：在任意surface点，先保一个取±q的坐标固定，把另一坐标沿surface移到q；再用该新的q坐标固定，依次将其余坐标移到q，从而到同一corner。所有步均在盒面，且这些边不在F。无需经过体内已删边或假设有正电流占用。

对K中在H连通的v,w，取一条有限H路径；若有出盒部分，按连续outside excursions，将出入盒面的两个端点以surface路径相连。原端点在Q内，有限路径只有有限次这样的替换。所得walk全在 \(H\cap Q_q\)，擦圈后仍连接v,w。对有限H-component同样成立；不需path to infinity。

若v,w在有效CP核心B中，H-component外部的每个删除piece只经一个B顶点相接。任何simple H路径不可能进入一个附件再从不同B点出来；若从同一个root回来则重复root，不是simple。因此擦圈后的路径实际上在B。这个步骤要求真实one-vertex complement，不能换成任意挑出的小subgraph或抽象factorized kernel。CP全稿及独审恰提供此域；断开的其他components不可能参与路径。

于是所有 \(K\cap B\) 中的相关点可在 \(B\cap Q_q\) 中相连。对even finite \(A\subset K\cap B\)，固定一个A点，将其余点的有限盒内B路径并成有限连通图，取树，再取唯一A-boundary子集。树的顶点不超过 \(|Q_q|=(2q+1)^3=(2u+2d+5)^3\)，join边数≤该值减一。A为空单独用空join，不需构造非空树。

这是CDT10的完整体积常数。证明只用了整数u,d；后续实n代入的是上界多项式，不是实际建一个半整数盒。没有隐藏更强的linear-detour定理，也没有把盒内volume改成surface area。

有限free box版本须 \(Q_q\subset G\)，从而替换surface确实存在。任意有限graph或截断外盒不能使用本论证。主临界定理直接在真实无限Z³、固定有限prefix证明，不把该随机包含事件偷偷加在全部有限volumes上。

## 6. CDT11–15：无ζ的三次门槛与原账

实际Q的 \(F_k\)满足上述damage域，RSO的投影第一源 \(A_1\subset K\)，B连通且nominal投影源可行even。注意实际第一流源是A₁△xy，可能不会把A₁在每个样本component内配成偶数；新证明不用该配对，而改在真实**图**B内通过盒面路由。这个替换正是其不需要E或ζ的原因。

设join为J。有限乘积 \(\prod_{uv\in J}\sigma_u\sigma_v=\sigma_{A_1}\)，反复GKS给
\[
s=g_B(A_1)\ge\prod_{uv\in J}G_B(u,v)\ge t^{|J|}
\ge t^{(2U+2D+5)^3}.
\]
真实边二点≥t来自保留那一条边的ferromagnetic domain lower bound；possibly infinite B用固定有限J后free exhaustion。较大指数Φ比CDT10多一，方向因0<t<1正确。A₁空时s=1。

对实n≥0，U≤n时Φ(U,D)≤Φ(n,D)，故s≥t^{Φ(n,D)}；严格事件 \(s<t^{\Phi(n,D)}\) 强迫U>n。D来自原初始marks，是原prefix可观测，不是隐含future root。由clock即CDT12，全feasible A₂，不含1/ζ、1/γ、1/η、1/s。

固定A>0、R>0，原初始flag \(I_{A,R}=1_{\{D\le AR\}}\) 上，U≤n同时给Φ(U,D)≤Φ(n,AR)。所以CDT13合法，n与AR可非整数，无ceil修正。它保原Q、只乘指示，不按好标记条件化后重新归一。

删除该flag时，原丢弃cost≤ \(6E_Q[M_w1_{\{D>AR\}}]\)，再Cauchy–Schwarz得CDT14。固定R的四mark混合保证Q(D>AR)随A→∞趋零，且M_w二阶有限；不能从这句话得到uniform-in-R尾。本稿未采用这样的额外速率。

应用d=m b_F，所有新mask是原prequery可测，原Q/P density为 \(r/(cb_0)\)，P target prior为 \(w_xw_yb_0/V\)，而 \(b_F=\mathcal A_F/r\)。逐项乘积得CDT15的 \(cE_Q=V^{-1}E_\mu\sum_{x,y}w_xw_y\mathcal A_F\) 及原origin权w(z)。每target自身core、两source、stop、filter、初始a,b／D留在求和中，没有新的independent target law。隐藏U只留在上界，不被拿来通过prefix change-of-measure。

## 7. CDT16–18：矩、尾、规范与实尺度

新稿原样采用已完整审过RSO合同：\(E_QM_w^2\le60\lambda_R^2/c_R\) 与 \(Q(U\ge L\lambda_R)\le p_R(L)=\min(1,(2\delta_R+C_*L^{-1/2})/c_R)\)，\(R\ge R_0,\ L\ge16,\ c_R=3-2\delta_R\in[1,3]\)。没有从某个susceptibility exponent重新推这些输入，也没有漏RM convention的factor2。

令n=Lλ_R，Cauchy–Schwarz给 \(6E[M_w1_{\{U>n\}}]/\lambda_R\le6\sqrt{60/c_R}\sqrt{p_R(L)}\)。于是CDT17低γ和CDT18无ζ的小s两式同一右端正确；没有1/η，因为门槛本身带η，或CDT18根本未用连接minorant。CDT13的diameter版本同理；撤掉flag时追加 \(6\sqrt{60/c_R}\sqrt{Q_R(D>AR)}\)，没有少sqrt或c。

这里λ_R是原完整Gaussian在真实homogeneous critical law的最大source potential，与有限free box不能随便混同。Φ(Lλ_R,D)暂时保D，不假设R与λ_R有某个已证增长比。旧RSO／SC在线性门槛上更强，但域窄；本稿三次门槛小得多，其所得改进是全部A₂域。两者没有错误互相取代。

## 8. CDT19–21：真正四源下的宏观标记步骤

CDT19要求四个labels全distinct、D≤AR且a与b,x,y分别相距至少 \(\rho_{\rm sep}R\)，其中A>0、\(\rho_{\rm sep}>0\)固定。这一separation常数与SC covariance常数角色不同，若同符号使用也各沿本段定义。任意原更强window／all-six-distances flag可保留，但没有证明该flag高概率。

四个物理labels distinct使实际第一流boundary精确为 \(\{a,b,x,y\}\)，所以a为真实源。其有限occupied component中boundary总数为偶数，故至少包含b,x,y之一。存在从a到该点的finite simple occupied path，路径边数至少其lattice distance，因而至少 \(\rho_{\rm sep}R\)，即使后者非整数也合法。原total-root K_a至少含该路径的顶点，故 \(|K_a|\ge\rho_{\rm sep}R+1\)，特别 \(U\ge\rho_{\rm sep}R\)。

结合D≤AR，准确得到 \(D\le(A/\rho_{\rm sep})U\)。这没有用nominal第一源ab，也没有猜测target typical geometry；正是proper Q的实际四源强制路径。若physical marks碰撞，该强制可能失效，所以distinct条件必不可少。用的component是原完整第一流，不是已经删去长路径的残余图。

在该原initial事件和U≤n上，
\[
\Phi(U,D)\le[2(1+A/\rho_{\rm sep})U+5]^3
\le\Psi_{A,\rho_{\rm sep}}(n).
\]
由于t<1，小s事件 \(s<t^{\Psi(n)}\) 只能在U>n出现；沿同一路径clock与CDT16得CDT21。常数2、5、三次方、6、60及c规范全部一致。无需先证明 \(\lambda_R\asymp R\)。

四marks落在半径KR的同一∞-norm盒给D≤2KR，因此A=2K正确；Euclidean separation换∞-norm可除以√3，方向也正确。likelihood/covariance/clock原flags可放d，最后允许退出按prequery计；这些flags未被用于虚构新的ζ下界或改Q。

固定所有A、ρ、SC M和mask后，任何实际 \(R_j\to\infty,\delta_{R_j}\to0\) 序列，对每固定L右端上极限至多常数L^{-1/4}，再L→∞趋零。阈值随原参数与λ_j变化是已显示事件的一部分，不是任意固定ε尾。没有断言collapse序列存在或与任意H自动相交；接same-H正义务仍用其原假设。

## 9. Actual critical passage、剩余量及审查边界

新几何在已构造的无限critical法则下逐实现证明：固定marks和finite prefix后，F有限、K在几乎每个完整current样本有限；在该实现中建盒和path即可。B／source／最短join选择定义在实际countable prefix上。不会将随机root-size、优化器或随机盒指示穿过一个未证weak-limit连续性，也不暴露隐藏K。

固定有限source的a.s. finite-component性来自既有KS任意even源有限路径tilt、rooted已采用的two-free vacuum输入及有限改边机制。CP restriction的附件及核心是实际图的edge-disjoint pieces；restriction不会增大component。若需要有限删除的construction，固定计数零条件与正normalizer及finite source feasibility都沿已审RSO／KS保留；不能改成parity-even的另一条件事件。

每条有限join的GKS／edge lower bound先在其真实B free exhaustion上通过，随后只作有限horizon和非负Tonelli。固定R恢复原countable四mark混合及原V,c，再引用CDT16变R。没有uniform growing-source outer-box速率、全current law TV、terminal reciprocal UI或有限无权lifetime假设。

全A₂的小源占用已付于三次对数门槛，不是一般实际b≤Cζ；低γ只在最优vacuum证书的极小threshold控制。把该尾界代入 \(s^{-\alpha}\) layer cake仍不足以付指数inverse factor，更不能由不足推出实际积分发散。原fixed-R deficit remainder仍在；Gaussian origin权、λ归一、auxiliary filter与HSA/BAC exterior feasibility未删。POS更大的polynomial远处权、完整unsigned \(O(\delta)\)、正频率／capture／Binder floor都未支付。

有限盒体积界是实际原model上一个非平凡中间接口，不是抽象finite graph反例，也不把一段罕见prefix当critical下界。纯幂归一化、全实唯一标度场／全部矩、非高斯性、OS／光滑核／完整Möbius仍OPEN。

## 10. 身份、执行与最终判定

只作解析数学重构；数学程序、枚举、数值／符号检验、仿真、旧checker和收到的helper执行均0。所有Python仅 uv run --no-project python 用于UTF-8／bytes／LF／CR／Git blob／SHA256、JSON、固定树和review元数据。没有新外部primary、远端HEAD或网络请求，没有repo／其他unit／冻结原件写入。

本轮各已声明完整正文显示均无截断；没有数学程序失败。RSO主审331 LF明确为紧邻B35读回的保留输入，不重复算CDT fresh。CP main271LF与review182LF分段完整读到结尾，包括其后到context边界，但不把其列出的祖先或未读peer证明迁入本次账。源账将完整保留每条作者原record，并另记我的独立actual_reading／use／role；作者pending字段不倒改。

**最终 verdict：PASS，必修修改0。** 通过的是冻结CDT1–21及精确域：实际无限临界立方格有限damage、真实CP单附件、全部第二源三次门槛、最短vacuum证书极小低尾、proper Q／原μ归一、同一原stop与flags，以及固定源／horizon／固定R／尺度的顺序。本票不审查或回写本人SC，也不为任何祖先增加审票。作者三件保持。
