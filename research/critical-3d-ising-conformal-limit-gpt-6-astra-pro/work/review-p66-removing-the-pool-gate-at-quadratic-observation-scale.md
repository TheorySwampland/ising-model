# UQE-v1 完整独立非作者审查

Unit Ising 3.3.1；审者 /root/peer_audit_b；唯一新论证作者 /root；2026-10-12 UTC。

**PASS，严格限于冻结 UQE-v1 的完整陈述、原实验和尺度族范围。Mandatory 0；optional 0；blocking objections 0；unresolved objections 0；reviewer proof repairs 0。** 本审覆盖全部 UQE1–UQE21、252 LF 正文中的每项未编号论证、202 LF 作者来源账及38 LF 作者 freeze，不是只审 UQE7 或门尾的局部票。

新结果是：对原 pre-color 有界密度，实际六阶池矩支付整个无池质量门的最优非线性预测上界，以及除以 α² 后仍统一的门尾；原临界应用的统一矩只在指定 \(E_{5/4}\) 上。它没有证明原正响应、无界 actual attachment-density 的对应扩展、P60.28 费用或原 O1–O5。旧来源的 PASS 均未被当成本稿票。

## 1. 冻结主体、实际时钟和阶段独立性

作者 freeze 时间为 2026-10-12T12:00:24.800610Z。本人的独立阶段在正式 handoff 后开启，首次访问前实际时钟为 **2026-10-12 12:01:04 UTC**；新目录 peer_b_uqe_review 当时确认不存在。先对三原件作身份核对并精确复制到 received-candidate，随后才读取其数学正文。三件原件未修改。

| 冻结对象 | Bytes / LF / CR | SHA256 | Git blob |
|---|---:|---|---|
| removing-the-pool-gate-at-quadratic-observation-scale.md | 15365 / 252 / 0 | f2f7047705ccb1247d24cd8c6883f5c9f8feaec752624c75252c8f26d3217a34 | 16b9c91fad9521a9a378d37721440bfd81392067 |
| author-source-ledger.json | 14861 / 202 / 0 | 22a1736e13beae94e77c90aca20dca90bbb156e1e1ca4590f1fe3df79cec6f27 | 0456462a5f83856ec0d01e57af73add63c6b2c08 |
| author-freeze.json | 1531 / 38 / 0 | c3b315e1a2748f013f8e14970ccaa86376414ba9974bc47bdc78ff22853c63ea | 9054cd31038ee570e2ac8da1a254e2abba3ef1e6 |

此前本人只按指定范围完成八件已发表来源的准备及重叠比较，冻结于11:50:33 UTC；没有读取 UQE 未冻结目录、接收其草稿，或向作者提供 UQE 新公式、证明、参数组合、修补。广义研究题目已知，因此不称作 topic-blind review。本人此前在 P62/P63 及另冻失败记录中的作者活动、DC 作者接收都是独立旧对象；既不构成本稿形成，也不增加独审票。P64 新论证形成期间本人未参与。

三件候选完整语义读取合计492 LF，显示无裁切；本轮针对源复读后及身份核查后，实际分析时钟为12:04:58 UTC。最后报告/账的全文自读及 freeze 另记实际事件，不预填作者未来接收或发布。

## 2. 直接来源的实际阅读与字节绑定

本人此前准备中亲自全文读完下列八件，共1858 LF/177501 bytes，并用只读 GitHub plugin 按不可变提交取得完整内容、独立匹配远端叶子。此独立阶段重新核各件 bytes/LF/CR/final LF/SHA256/blob、提交和路径，同时匹配作者账与本人原准备账；八件全部零差。已另作精确 sources 副本。

| 来源 | 提交 | 完整 LF | 本轮针对复读 |
|---|---|---:|---|
| [OPRM] 与 [OPRM review] | a76c365c7d09a7741ee649b47d452f832ab7057f | 372 + 211 | main LF305–358；原 P 六阶、同一严格记录族、非结论 |
| [PRT] 与 [PRT review] | 同上 | 182 + 146 | main LF86–96；原 parity 字段、未选择池矩转移 |
| [P64] 与 [P64 review] | b3549e13a19c56a3318d9d6ac78fcb5955aa8545 | 274 + 223 | main LF85–179、209–235、261–274；两项 pre-gate projection、可测限制、完整临界 passage |
| [ACW] 与 [ACW review] | d394b468641caeaa31a61717b5d155dcf876d1f5 | 310 + 140 | main LF43–135、150–172；原 source bias、p=3 的因子矩、全 \(r\ge1\) padding |

本次新针对复读为317 LF；八份来源的完整阅读仍是本人的精确旧读域，未改称八次新全文读取。之前 P64-review 合并显示的一处中段裁切早已用 LF91–120 完整恢复，并在旧准备 freeze 之前闭合；本次候选及针对复读均无裁切。本轮没有又作八次远端 GET；继承的是本人相同精确 ref 的完整独立远端读取证据，不是作者声称的远端检查。

旧准备报告、个人账、freeze 三件也匹配作者列明的全部身份，并精确复制到 old-preparation。作者账中的其本人阅读、P65 出版及其他接触史保持“作者披露”的地位，不冒成本人的全树/出版审计。更深 CFK/SSG/WPV、GM/CET/GRC/PPD 等通过本轮完整直接来源的明确合同采用；没有新打开或声称完整重审那些祖先。P63/Lee–Yang、PRT 的响应下界及 ACW 的 actual-cost 版本不作为本稿的数学前提。

## 3. UQE1–UQE5：同一原实验、输出边缘和可积性

主稿保留有限连通无自环、自由边界、零外场、齐次有限正耦合和非零非负源，故 W 有限、V正。比较单位 λ 保持为任意给定正数，未把齐次无限 Gaussian 卷积界强加给任意有限图。两个有序 pair 使用原 \(\pi(a,b)\pi(x,y)\)，给定生成 pair 后 currents 始终为 \((a\triangle b,\varnothing)\)。物理重合只影响 XOR 边界，marks、本来的正偶重数与 queried-zero endpoints 不删除。[P64 §1；ACW §1]

D 包括所有四 marks、两流和实际 ordinary completed β。j 可以依赖完整未观测整数信息，但必须在随后颜色、physical signs、Gaussian noises之前确定。这个要求恰是源中两种 projection enlargement 保存其 fair signs 的条件。E 是原 β 的函数；没有重启 stopping/completion、更换原未来、只保留第一流或移到删边后的 fresh physical kernel。

加上物理及 Gaussian **概率**核仍使 F 总质量为 \(m=E_Pj\le B\)。m正时所有条件预测使用 F/m，平方范数在未归一 F 下积分。固定 summable source 时 \(|U|\le W^2/V\)，保证这些 L² 对象，且 \(X\le W/\lambda\) 给实际 K6 有限。m零直接定义零，不产生除零。gate/tail 各自零质量亦同。

\(r_C,d,\rho,T_4,r_*\) 是完整 augmented 物理组件上的量，而 K_a 的后续根矩是原完整 raw-current 根；主文没有把二者混同。UQE5 的 \(\overline P_{q,\Omega}=\rho\mathcal B_{q,\Omega}\) 只在隐藏 marks/counts 后的输出边缘使用。没有把它写作完整整数空间的密度、或在 jX 内把目标 pair 积掉。

采用的 full-field factorial ceiling 和 \(s,t\) 恒等式在P64/ACW的完整正文与审查中均有相同定义：
\[
 |d|\le\rho,\quad r_*^2\le T_4\le\rho^2,\quad
 E_{\mathcal B}d^2=s,\quad E_{\mathcal B}T_4=t,\quad
 0\le s\le1,\ s\le t\le3s/2.
\]
这里的 factorial ceiling来自 full-field conditional Jensen及普通非负源 Wick ceiling；不使用被拒绝的 higher-cumulant/重复标签 ADC 层级，也不从较小条件场反向扩大矩界。[P64 QPE5–6、18；ACW4–5；两份 review 的 full-field 检查]

## 4. UQE9–UQE11：pre-gate 估计确实适用于整个原池

由实际第一副本 signs 展开 \(M_1M_2/V\)，同组件对贡献 d；异组件的系数为 \((q_C+q_D)\sqrt{r_Cr_D}\)，只有同色时等于主稿中的 \(2q_C\sqrt{r_Cr_D}\)。因此 UQE9 的 d+Z 及其系数正确。[P64 QPE9]

每个固定 source 的 \(W/\lambda\) 是有限确定数。取已发表P64的门参数 \(L_0\ge W/\lambda\)，则 **逐样本** \(jG_{L_0}=j\)。这既不是让 L0趋无穷，也不要求 L0在R上一致。直接用 P64 QPE15、QPE17在使用 \(X\le L_0\) **之前**的两式，即给 UQE10，且 L0不在该显示中。

核对旧两项的含义：diagonal enlargement仅给relative q及relative first signs，留下两个独立fair全局physical phases，各经原精度 \(\alpha X\) 的一个channel；因此平方范数支付 \(Q(\alpha X)^2\le\alpha^2X^2\)。off-diagonal使用另一合法字段，单组件精度为 \(2\alpha b_C/\lambda\)，pair posterior平方给原系数8。pre-color j不改变这些条件phase概率。两个辅助字段只分别上界两个target summands，不把其并字段冒充同一合法diagonal支付。[P64 QPE11–17；P64 review §§5–6]

在同一L²(F)中先对两个真实投影作triangle inequality，正好得到
\[
 \mathcal E_j^{1/2}\le\alpha\{\sqrt{E[jX^2d^2]}
                   +2\sqrt2\,\sqrt{E[jX^2r_*^2]}\}.
\]
这验证UQE11中的系数和一次density。它控制整个conditional projection，不是仅控制某个二次/sine test后反转Rayleigh。原observer始终只有 β与实际pool Gaussian。更小pre-color density \(j1_{\{X>L\}}\le B\)仍满足同一合同，后续应用合法。

## 5. UQE6–UQE7、UQE12–UQE14：六阶与 source-biased L³ 的精确组合

这里采用ACW10–11的因子矩计算，**没有套用或倒置ACW9的coefficient结论**。因子矩计算对p=3本身合法：在低ρ部分需要的 \(p-2\) 非负，而它不需要另外为ACW的三因素q,r选参数。

逐项非负展开给
\[
 E_{\mathcal B}[\rho^4e^{\rho/2}]
 \le\sum_{k\ge0}\frac{(k+4)!}{k!\,2^k}
 =4!(1-\tfrac12)^{-5}=768.
\]
因而保留ACW的 \(A_3=2+2^5 4!=770\) 是正确的宽松上界。没有计算程序用于这项等式。

对H≥1且ρ≤H，
\(\rho|d|^3\le\rho^2d^2\le H^2d^2\)；
\(\rho r_*^3\le\rho^2r_*^2\le H^2T_4\)。
在ρ>H上，两者≤ρ⁴，以实际额外source biasρ积分后正好给UQE12的 \(sH^2+770e^{-H/2}\) 与 \(tH^2+770e^{-H/2}\)。不是漏一个ρ的未加权矩。

对0<s≤1，H=2log(770/s)>1且指数尾恰为s。第一三阶矩≤\(s(H^2+1)\)；第二≤\(1.5sH^2+s\le1.5s(H^2+1)\)。取三次根得到UQE13，含精确因子 \((3/2)^{1/3}\)。s=0时t=0，非负的d²,T4在base上为零，经实际边缘绝对连续性后d,r*在Pbar上为零，故不需log0。

在完整同一个Pbar上先用j≤B，再以指数3和3/2作Hölder：
\[
 E[jX^2d^2]\le B(E X^6)^{1/3}(E|d|^3)^{2/3}.
\]
取平方根就是 \(\sqrt B K_6\|d\|_3\)；r*同样。pre-color的X追加概率kernel不改其六阶矩。这一步没有要求X与d或j独立，也没有混合不同source/history概率。与UQE11合并得到
\[
 C_{\rm energy}=[1+2\sqrt2(3/2)^{1/3}]^2
\]
以及UQE7；B为一次幂，K6为二次幂，Ψ3为二次幂，全正确。

主文所说的正s rate为该明确Ψ函数的统一阶界：log(770/s)>1，\(1+4\log^2(770/s)\le5\log^2(770/s)\)，故其平方确有常数乘 \(s^{2/3}\log(770/s)^{4/3}\) 的上界并趋零。不是另一个逐点精确等式。α=0由同一pre-gate projection式为零，不须除以α；B=0或m=0亦已独立处理。

## 6. UQE8、UQE15–UQE17：可测限制与 α² 尾成本

\(G_L=1_{\{X\le L\}}\)是O可测的，因为原E由β确定，而w、λ、L固定。j自身未必O可测不构成障碍：在正分母集，选后conditional mean为
\[
 f(O)=E_{\overline P}[jU\mid O]/E_{\overline P}[j\mid O].
\]
把j乘G或1−G，条件分子、分母同乘该O可测指标。因此在相应选后非零集上得到同一个f。积分域分成两部分，严格给
\[
 \mathcal E_j-\mathcal E_{jG_L}
 =\int j(1-G_L)f(O)^2\,d\overline P
 =\mathcal E_{j(1-G_L)}\ge0.
\]
这只分解同一原实验，不重采Y、不改pool或kernel。各restricted measure质量为零时贡献为零。主文准确没有把此身份用于各自除以不同m后的差。[P64 QPE21的可测ratio论证]

由 \(|d|,r_*\le\rho\) 及真实source bias，
\(E_{\overline P}d^4,E_{\overline P}r_*^4\le E_{\mathcal B}\rho^5\le120\)，所以UQE16没有漏掉一次ρ。对H=d或r*，Cauchy给
\[
 E[j1_{\{X>L\}}X^2H^2]
 \le B\{E[X^4 1_{\{X>L\}}]\}^{1/2}\{EH^4\}^{1/2}.
\]
这可通过对 \(X^2 1_{\{X>L\}}\) 与H²应用Cauchy直接得到，指标平方仍为同一指标。L>0时
\(X^4 1_{\{X>L\}}\le L^{-2}X^6\)，从而上界恰为
\(B K_6^3\sqrt{120}/L\)。未将尾事件或H从其真实联合分布中因子化。

把这一共同上界用于tail-density版本UQE11，再平方，常数为
\[
 C_{\rm tail}=(1+2\sqrt2)^2\sqrt{120}.
\]
由UQE15得到UQE8，含一次B、K6³/L及原α²。这个支付没有用P64的未缩放exponential U-tail，因此其除以α²后不留下该旧尾除α²的损失。所有L>0成立；L小只使界变粗。无需预先取得正selected mass或positive pool response。

## 7. UQE18–UQE21：同一原 \(E_{5/4}\)、padding及统一量词

Xi中的Gaussian宽度4R²、j≥1的严格record、比较i=0,…,j−1和半开实区间全部与OPRM28、PRT2、ACW14相同。没有换成另一个good-scale族。两种s记号也区分：record的 \(s_j^{rec}\) 与physical \(s_R=\delta_R+\upsilon_R\) 不同。

η=5/4给h=5/4、bubble exponent1/2，moment ceiling7。原OPRM例子的固定n=27给
\[
 \alpha_{27}=\frac{25(5/4)}{13/2+5/4}
            =125/31>4=6-2.
\]
因此原生成raw-root的六阶矩确已支付，不是OPRM的proper-Q祖先或IIC结果。下/上log-density分别是
\((4/3-5/4)/(3-5/4)=1/21\) 和
\((3/2-5/4)/(3-5/4)=1/7\)；
均是明确的liminf/limsup下界，不推出bounded gaps或collapse族交集。[OPRM31及§9；完整review §9]

实际padding字段按直接来源是
\(\mathscr H_{\rm par}=\sigma(\bar\beta,x,y)\)、
\(\bar\beta=(a,b,F,\eta_1,\eta_2)\)，没有加入完整整数amplitudes、j、physical colors或outputs。PPD来源给原positive queried T⊂K_a及
\(p_DW_E\le E[W_T\mid\mathscr H_{\rm par}]\)。
对该**未选择**字段用六次条件Jensen，再积分、除确定λ_R⁶，恰给UQE19的 \(p_D^{-6}\)。所有固定R质量都≤W_R，故没有待证六阶可积性的循环。[ACW16的每个r≥1形式；PRT9及两份review的padding检查]

这里采用六阶transfer不需要PRT的actual coefficient尾之额外ℓ、q'窗口或其八阶例子。ACW16已经独立明确其每个r≥1形式。主文保留真实p_D，不声称pointwise pool/root支配或选后padding。

因此 \(\mathcal K_6<\infty\)在**同一**E_(5/4)上成立，与j、α无关。UQE8先在每个固定原实验成立，再以B固定和该统一矩取sup，得到UQE20全部三个sup及L→∞。可随R、确定α变化的pre-color密度仍须同一B；没有预选一密度后偷换另一选后法。α>0可任意小或大，因先有精确α²因子；α=0单独为零。

UQE21另假设一个指定无界子族 \(\mathscr R\subset E_{5/4}\) 上s_R→0；插入UQE7及Ψ3→0即可。它没有构造该子族或从任意collapse序列移入E_(5/4)。对每个全池energy单独归一时除以其m_R，共同正mass下界足以保留趋零；没有该下界就保留除数。UQE20继续是未归一差。B_R、K_(6,R)若变化，有限尺度式显示的原成本必须保留。

## 8. 临界 passage、来源边界与未付目标

所有新不等式都可先在有限原图证明，且对每个固定summable source应用。临界版依P64 §6的既有构造：固定物理marks和有限source、outer free boxes、完整原current及physical kernel的已付passage，然后在固定真实R恢复完整Gaussian prior及summable source，最后在该原完成法上定义selector/gate。原稿不把非局部组件的收敛仅归于cylinder TV，也不假设gate threshold在finite-volume中连续。

在已构造的countable kernel上，P64的root-relative两phase证明与绝对收敛组件和仍可用；固定R有W_R有限、V_R正、actual pool有限a.s.和L²控制。L0=W_R/λ_R这一确定选择在固定R已经完成，不发生uniform外箱极限、移动source或L0→∞交换。后面的R、L极限只使用已经成立的明确不等式及同族矩。没有新infinite-cap构造、任意deleted graph的齐次界、rare-history条件矩或source-law替换。

P64保留其完整projection和phase证明归属；ACW保留source-biased因子矩及cutoff，OPRM保留原P六阶与GRC记录族，PRT/PPD/ACW保留genuine-padding转移。UQE的新增范围就是其声明的组合上界和scaled exact gate-tail支付。generic Hölder、Cauchy、conditional ratio和triangle方法是标准方法；本审不提供全仓或文献优先权证明。

特别地，UQE始终假设j≤B。它没有由ICT/ACW真实finite-\(L^q\)范数自动获得这种点态界，也未支付那些actual allocation平方、hit或剩余分母费用。没有正pool统计量、whole-plane KL、P60 weighted light-first/large-connector余项、自然/新鲜信息比较或从Y_all产生的矛盾。O1–O5仍OPEN，不能把这张PASS称作原题解决。

## 9. 全部编号式处置与冻结顺序

| 编号 | 判断与核查 |
|---|---|
| UQE1–UQE3 | PASS：原law/target/密度/observer与未归一energy，零质量分支。 |
| UQE4–UQE5 | PASS：augmented组件量、原Binder定义、full-field矩及正确source-biased边缘。 |
| UQE6 | PASS：实际K6、A3=770、两常数、Ψ3及零分支。 |
| UQE7 | PASS：整个无门最优energy，B一次、K6²、Ψ3²与α²。 |
| UQE8 | PASS：同原实验未归一gate差，C_tail、K6³/L及所有L>0。 |
| UQE9 | PASS：真实两副本sign展开，diagonal及same-color异组件系数。 |
| UQE10 | PASS：固定source的有限确定L0使P64 gate恒一，不需极限。 |
| UQE11 | PASS：同一L²(F)的triangle及两不同合法upper enlargements。 |
| UQE12–UQE13 | PASS：原额外ρ、p=3 cutoff、770、t≤1.5s和s=0。 |
| UQE14 | PASS：\(1/2=1/6+1/3\)，同完整law而无独立性假设。 |
| UQE15 | PASS：O-measurable gate/tail ratio取消和exact finite-measure splitting。 |
| UQE16 | PASS：四阶source moment实际付五阶base factorial，120。 |
| UQE17 | PASS：尾指标Cauchy、L⁻²与六阶、K6³/L。 |
| UQE18 | PASS：精确strict-record实尺度族。 |
| UQE19 | PASS：原P根六阶、未选择parity Jensen及p_D⁻⁶。 |
| UQE20 | PASS：同族、所有确定正α和同B pre-color密度的scaled tail统一性。 |
| UQE21 | PASS：指定同族joint-collapse条件、Ψ→0及真实归一化mass。 |

本报告还逐行覆盖序言、全部未编号解释、rate、零量、limiting及nonconclusion段落；索引不替代前面分析。作者source账和freeze的形成、阅读、身份、未交付历史与全部scope声明均完整读过。没有必须或可选修改，没有向作者提供冻前或审中repair后继续冒充无贡献审者。

完整报告、个人来源账将实际全文自读、再守卫主体与旧源身份、另立review-freeze后才反馈判决。全部数学为书面核查；工具仅作只读source retrieval证据复用、文本显示、复制、UTF-8/JSON/hash管理，Python仅通过uv。未运行数学程序、模拟、枚举、CAS、formal checker、收到的helper或Git CLI；未读AGENTS2；未修改任何canonical、peer、作者或旧冻结对象；无Forum/remote写入。

**最终处置：完整UQE-v1 stated-scope PASS，一张新的完整非作者UQE票；零新增祖先票，零proof repair。原题仍OPEN，作者/root接收与出版须另按实际事件记录。**

[OPRM]: https://github.com/TheorySwampland/ising-model/blob/a76c365c7d09a7741ee649b47d452f832ab7057f/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/original-p-two-source-gaussian-root-moments.md
[OPRM review]: https://github.com/TheorySwampland/ising-model/blob/a76c365c7d09a7741ee649b47d452f832ab7057f/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/review-original-p-two-source-gaussian-root-moments.md
[PRT]: https://github.com/TheorySwampland/ising-model/blob/a76c365c7d09a7741ee649b47d452f832ab7057f/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/original-p-moments-and-actual-attachment-response-tails.md
[PRT review]: https://github.com/TheorySwampland/ising-model/blob/a76c365c7d09a7741ee649b47d452f832ab7057f/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/review-original-p-moments-and-actual-attachment-response-tails.md
[P64]: https://github.com/TheorySwampland/ising-model/blob/b3549e13a19c56a3318d9d6ac78fcb5955aa8545/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/prediction-at-weak-observation-strength.md
[P64 review]: https://github.com/TheorySwampland/ising-model/blob/b3549e13a19c56a3318d9d6ac78fcb5955aa8545/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/review-p64-prediction-at-weak-observation-strength.md
[ACW]: https://github.com/TheorySwampland/ising-model/blob/d394b468641caeaa31a61717b5d155dcf876d1f5/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/actual-attachment-cost-and-whole-pool-variance.md
[ACW review]: https://github.com/TheorySwampland/ising-model/blob/d394b468641caeaa31a61717b5d155dcf876d1f5/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/review-actual-attachment-cost-and-whole-pool-variance.md
