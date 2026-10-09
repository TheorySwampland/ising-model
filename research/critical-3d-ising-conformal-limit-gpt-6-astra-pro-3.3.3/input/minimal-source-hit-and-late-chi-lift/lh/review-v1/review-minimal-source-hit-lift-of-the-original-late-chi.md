# LH-v1 完整非作者审查：同一晚期 chi 的有限最小辅助命中提升

2026-10-09 UTC，Ising 3.3.3，transport_review。结论 **PASS；必须修订 0**。完整读取并独立重建主稿全部209 LF、LH1–20、未编号论证与全部十项审查请求。通过的范围是指定 bounded-thinning 类的前缀最优分配、原 completed-record 的有限辅助提升，以及同一 chi 的原 Gaussian 正表示；这不是晚期费用趋零定理，也不支付 native 正幅度或原共形标度目标。

作者主稿 `minimal-source-hit-lift-of-the-original-late-chi.md`，19570 B/209 LF/0 CR，SHA256 `7f5aa4cad7514247a639e9a115b52d815f6116ecf4bdfe5e6b74196db0f8e0b2`，Git blob `a82ad117c5d20a3dd7e4aaff9365257bf3a0803e`。作者21件/20 bound，freeze SHA256 `54a900af7d0f94b591aa8e6b11b217ec579d5b8718ade8923652ca58f6f19a23`，blob `0b939735b515b55de2c960f800025814f93fa7e5`。本人先行独立旧prep22件/21 bound，freeze `c8a71f25585a7aab6133c73b796741392d6b41d8698ec5dbd8d85ce5fa3b9e9f`，保持原串。两完整包逐字节验证并复制，未执行任何收到的 helper。

本稿 sole new author 为 /root/new_unit_intake；root 仅问题及协调，没有新步骤。我的旧prep在候选、公式、request、贡献账接收前已冻结，未给作者证明或修补；PSE 审查先完成后才读 LH，两个新审稿包分开。本人 AR/GM/BI/MI/LM/HR 等作者与 CO/GN/PSK/PSE 等审者身份保留，NI 的 CP/HC/RM 作者等旧角色也保留，不把来源线程中同名标签当作当前代理。此票只属 LH；祖先新增票为零。

## 1. 原法则与 completed 权重没有换掉

LH1 保持原 full Gaussian w、V=E M_w²、delta=(3-E M_w⁴/V²)/2、生成pair pi 与独立target pi。第一 current 为 a triangle b，第二为 vacuum；名义 NS 规则仍依实际已答前缀更新两源并继续至原 tau。proper nu<=T 和 CR/retained family 的旧定义没有被重置，初值 L0=1_A xi，并未改为归一化 proper Q 初始概率。

在 supported k<nu，第一实际残余源为 S、proper-shifted第一源为 S triangle X，两者第二源同为 S2。LH3 的 chi 是另附的 P_H^(S triangle X,empty) 测试不连接概率。这个测试中 vacuum 的存在不许可把实际第二源 S2 改为空；后面 LH16/18 的 s2 因子仍在。固定 chi 原样，既未改用 P47 更小的 no-through r0，也未改成另一测试图上的随机事件。

由实际回答的非负损失 bar-h=1_(k<nu)(L-Lnext) 定义 I，路径求和 <=1_A xi，所以 I<=E1_A xi<=c<=3。对任意 predictable 0<=gamma<=1，gamma chi 可放入 OC11；但实际 completed measure 的密度仍是已答损失，不是 L TV。其 mismatch answer 的条件律为原重回答 (p-q)_+/TV，随后继续原 P 至 tau。新核只附加到这个已存在的、额外带 predictable gamma chi 的有限测度，因而不会声称保留一个未加 chi 权重的不同测度。原 CE 的辅助测试 currents 本身也未被声称与新 SG 辅助 currents 相同。

原 ordinary completion 的最后答案仍保留；目标分离的下一删除不答；原 cap/likelihood crossing 若按旧规则读取则仍读取。不能因另一种目标记录的停止习惯改变本稿 nu 或实际未来。LH 全程未将该 completed submeasure 称作 proper Q 概率。

## 2. signed root identity 与指定最小化类

非桥 e 的删除不改变确定图分量，E={u,v}可行；proper T 前 x,y 在同一分量，所以 X 可行。因此 B=E triangle X 可行且 Haux=g_D(B)>0，实际原和shifted源相关同样正。若图有别的分量，其相关因子不能省掉，LH4–6均保留全 D 的源相关。重复物理槽只在 source boundary 中抵消，u,v仍为两个不同查询端点。

我对照 SG9–11 的固定总整数流 allocation 重建：共同总边界 B 下第一色边界 S 与 S triangle E 的可行数相等，除其分量奇偶指示。两指示差在 u,v 连通时为零；不连通时由两root分量内 S 奇偶给正/负号。暴露完整 U=K_u union K_v 与所有 incident counts，边界counts为零，且 B 的所有物理源occurrences都在 U 中；外部是两个vacuum，从而外部可行概率是 g_(D\U)(S\U)²。这给 signed minor=Haux E(epsilon F)，不是电流关联不等式。

当 root两块中的 S 奇偶不同，|S\U|为奇而外部相关为零，故定义 epsilon=(-1)^|S intersect K_u| 可覆盖全部情况。S自身为偶集；F非零时 |S intersect U|为偶，所以 F1等于F乘“至少两个S命中”指标，不把恰一个命中计入正费用。这里 SG 外部vacuum平方与 CE 自己另一测试曝光后的sourceful exterior不同，未互相替换。

设 M0=E F0、M1=E F1、m=|E epsilon F|。显然0<=m<=M0+M1。任何0<=psi<=1且E psi F=m的可行thinning，no-hit部分<=M0，hit部分非负，因此hit>=max(m-M0,0)。LH7在两个互斥sector取常数tau0、tau1，给总质量min(m,M0)+(m-M0)+=m，达到此下界；两常数均在[0,1]。这是精确的受 F dA 支配类最优值，不是任意lift/coupling最优值。

零例全部成立：M0=0时tau0=0；M1=0时m<=M0且余量零；两者零强制m=0；m=0时两常数全零，不形成0/0。正m时psiF/m是归一化概率，允许其相对A密度大于一；thinning约束是归一化前的psi<=1，而非错误地要求整个概率核被A支配。去掉该约束后的更大优化类不在定理内。

## 3. 真正完成提升、no-hit 支付与全局有限性

在每个原 completed mismatch record 上附加 LH10 的归一化kernel，完整原record的边缘恰保留为bar-h gamma chi dP。系数仅依marked prefix及其准确辅助法则，不依新抽样的未来。前缀与物理标记可数，在完整current空间上逐项定义可测kernel即可；无跨k共同辅助current实现要求。m=0使minor及第一色TV为零，第二色kernel又共同，故原supported答案的L-Lnext为零；任意零成本kernel约定均无影响。

no-hit与hit是新附加变量上的互斥事件，因此I=N+Xmin是实际有限测度分解，不是假定旧正majorant有限后的减法。仅为求两个总质量，它们的条件概率是prefix可预测函数，才可与gamma chi一同用OC11。若再插入终末future score，必须在原lift中保留原重回答及原条件continuation；不能通过L TV或伙伴current重新生成未来。

前缀比例逐项核算如下。令r=s'/s，R=r/G0，z=(L/R)gamma chi。L<=R保证z<=1。原target pi乘L gamma chi等于 (w_xw_y/V) z(s'/s)；TV=t Haux m/(N N')、N=ds、N'=ds'给

\[
\pi(x,y)L\gamma\chi\,\mathrm{TV}
=\frac{w_xw_y}{V}\,z\frac{tH_{aux}m}{N^2}.
\]

分出的两项只把m换成min(m,M0)与(m-M0)+。在no-hit上S不在U中，删除边/顶点的GKS单调性给g_out<=a0，所以M0<=a0² A(Duv)。又a1>=a0 g_D(E)，N>=d a0。因此t Haux min(m,M0)/N²<=t Haux A(Duv)/d²=Delta/d。若a0=0，M0=0直接给零，不必除a0；实际当前nonbridge支持通常已给可行正a0。

对原 ordinary-loss 非负测度积分，保留z<=1、d>=1及所选prefix是原ordinary run的子集，便得N<=ell_R<=delta_R。不能把只适用于此nonbridge的restoration公式强加给wholeordinarymeasure其他项；LH12已作此区分。于是 (I-delta)+<=Xmin<=I<=3。正majorant中M1被替成(m-M0)+，因而全局有限性由实际lift/路径失质量证明，而非由旧P47正和的界证明。旧正和允许无穷与这里有限没有矛盾。

非目标分离桥上原/shifted强制parity相同，条件整数magnitudes也由共同parity-kernel生成，故整个回答TV零。目标分离查询不读取。桥不套非桥minor，且无漏掉需要支付的bridge disagreement。

## 4. 完整 Gaussian 的两个有序伙伴和

SG3 的真实parity-prefix质量含 (w_aw_b/V)t^n zeta_F² s s2，且zeta_F=d zeta_(F+e)。结合上一式或直接从pi L TV算，hit term恰成为

\[
\frac{W_4}{V^2}t^{n+1}\zeta_{F+e}^{,2}s_2
\frac{G_0 L\gamma\chi}{s'}\tau_1 H_{aux}E F_1.
\]

这与LH15–16逐因子一致；s2与shifted分母s'并未被源平均取消，G0也未遗漏。zeta只是实际vacuum有限parity-cylinder概率，不是无限partition比值。若记录保留整数magnitudes，源无关的条件count kernel可先积分，policy及相关系数是原parity-prefix的确定函数；没有额外query选择似然。

F1仅依total integer support和固定D、S，故QP14可用。固定total边界B且u,v不连接时，两个cross pairings恰一项可行，系数一而非二。x=y时源E强迫u-v连接，左项和两右项的受限事件均零；x等于u等碰撞时允许空边界pair，恰另一受限pair无质量；x=u,y=v的双抵消也成立。没有借P47原Far mask才能应用collision extension。

将每一项按w_xw_y求和，G_D(u,x)、G_D(v,y)正好形成两个Q_(D,u)^w、Q_(D,v)^w的独立单current伙伴概率及两个F_(D,w)因子。它们没有附加独立vacuum，也不是CE chi测试、原剩余两色或IIC。第二pairing交换target求和标签后，系数必须是hat-c(X2,X1)，而不是另一个相同项或把query端点交换。即使chi/tau1本身由无序X决定，A、nu、gamma、L仍可依有序targets，所以保留两项是必要的。

tau1是每个displayed ordered target对应的原prefix辅助期望所决定，不能由新伙伴current的实测hit估计它。G0L/s'<=1/s，chi、gamma、tau1<=1，所以每个固定prefix的双target和被summable Gaussian及固定正s控制。外层是非负sum，Tonelli成立；其最终有限性来自LH11–13，不是声称sup_prefix1/s有限。旁的未来score若要保留，应回到原completed lift或另附真实原heavy/continuation，LH18仅给总质量。

## 5. critical passage、同一晚期量与未付结论

SG第3节/QP第4节的既有critical合同针对每个固定finite-deletion图和固定偶源：doublevacuum在有限零count条件下定义，有源parity由有限surviving T-join tilt得到，支持只经有限边修改；root分量有限a.s.。完整root数据包含内部/incident两色整数counts和零boundary，属于可数空间。逐datum是cylinder，free-box收敛且极限总质量一，从而root-data TV收敛。该机制不提供uniform源常数，也不提供全无限current配置TV。

在任一固定datum，D\U的外部相关趋于原fixeddeletion相关且<=1；先截可数datum集，再过极限，后去截，M0、M1及signed期望均收敛。m的绝对值、min(m,M0)和正部连续，零例无需控制tau_i本身的虚假连续性。正m时归一化finite-root kernel可过极限；m=0的完整criticalkernel直接定义在零费用上，无需主张其归一化有限体积极限。没有把完整非local事件仅凭局部收敛传过去。

先固定marks/prefix取得实际criticalkernel，固定real R恢复原fullGaussian和、原V/delta/thresholds，随后增加原时间sum。完整record测度由bar-h总和<=1_Axi控制；没有用未证的uniform lifetime moment或交换finite-volume无限horizon成本。原SSW m_R已先给定，仅使用gamma=1_E1_(k>=m_R)。LH19沿同一已经指定的delta_R→0家族，是I−Xmin<=delta的直接双向推论；不选择新bad subsequence，也不声称任意更快horizon。

若u属于第一源S，则U一定含u，no-hit sector空；F非零又要求偶数命中，所以N=0而Xmin=I在该query class上精确相等。这是旧SG15 parity在新lift上的后果，不能解释为命中稀有。SSW已付early项，加本稿至多delta的no-hit项，仍留下exact LH18带tau1与全部source factors的晚期强度；本稿没有使它变小。现有正response定理的IP-H等假设完全保留，small ordinaryloss、finite source-hit measure或conditional mixing均不足推出native capture。

## 7. 来源/执行/归属结论

本人独立旧prep先冻，8旧文本共2218 LF：当时fresh1968、disjoint retained250。SG/CE/OC各自旧完整审稿未新取得/读取；本稿和本审都明确仅利用已全文读的主稿直接接口及P47完整审稿的相应重建，不虚造递归祖先PASS。本次正式审查又完整读主209 LF、request16 LF、作者history15 LF、sourceledger20 LF；旧源重新实际显示SG1–175、QP175–270、OC65–160，共367 LF，均与先行旧读重叠，不作新distinct源票。其余旧范围按prep保留。

本人没有重新跑任何收到的metadata脚本，没有数学/枚举/symbolic程序、primary或GET，也没有读Forum/AGENTS2。正式审稿0 failed read、0 displayed truncation；只运行1次自写uv身份/复制/冻结metadata成功，不能计数学测试。作者旧prep3个fixedGET成功与合计3次自写metadata属于作者历史，非本审执行；本包复制既有回执而不重新获取。作者和本人旧包全部重新核身份且原样保留。

GN式自然kernel、PSE以及别的后继公式均不是LH证明输入。SG本来允许generic predictable mask；signed allocation、ordinary-loss、two cross-pair Gaussian、原completed law与SSW分割均原样归属。这里的新内容确为有界辅助支配类的代数最优细化及有限exact completed lift，而不是把旧r0换成chi就申报新付款。全部请求通过，原晚期小量、native正幅度与原非高斯共形问题继续 OPEN。
