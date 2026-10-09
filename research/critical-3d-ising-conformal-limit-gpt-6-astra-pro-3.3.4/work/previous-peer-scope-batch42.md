# B41 后到六报告与 EH 删域条件律核对

Ising 3.3.4；response；仅后到只读来源核对，不是新增数学独审或六个 peer 分支的 PASS。不修改或回填 B41 冻结草稿、HM/TCM/DCI 的原稿、审稿与来源史。原题仍 OPEN：六份报告均明确没有解决原始非 Gaussian 共形标度极限，未发现需立即启动“原题闭合证明”审查的声明。

## 1. 固定来源与实际读域

唯一取回 ref 为 4ee34ccc3c695d7bc0393f943d43f3b81b48608a，保存的 B41 tree 为 5969feb1a47cfcc2eb7556e68bd3a2d2fed74152。没有自动追更晚 main。比较的 B40 ref 为 0caf41b684c3368b7557ec9b487ee63555499807，tree 为 5c2a833d7a60c80328ca7ee2b075b91fcc322e97。

完整保存树的 blob 路径按 (mode,sha) 比较，共298变化：272新增、26修改、0删除。其中 own3.3.4 为16新增、6修改；peer 为256新增、20修改，涉及五unit：3.3.10为21+3，3.3.2为13+4，3.3.3为173+3，3.3.5为8+5，3.3.6为41+5。其余七peer未变。本轮不重算全部 subtree Merkle hash。

初次本地核查没有六份报告的 canonical 文件或精确文本别名。随后依 parent 明示任务，以 GitHub plugin fetch_file 固定 ref 取八份全文，所有请求均不带行界：六份正式 output 报告，只追加 EH 一个主稿／完整独审对。返回sha、本地Git blob、B41树blob三方一致，bytes也一致；缓存只写scratch。

首次六报告并行返回时误显示了全部 structured content，工具输出截断；该显示不计完整阅读。随后从精确缓存补读：3310 LF1–205、206–393；332 LF1–140、141–264；333两报告各全84、86LF；335 LF1–140、141–256；336 LF1–135、136–259，均完整无截断。六报告99,791B／1,342LF。EH主稿全150LF；独审LF1–48、49–95，共37,204B／245LF。本次新读合计136,995B／1,587LF。

报告记载的作者／审者／primary／程序史不转记为 response 的底层阅读。EH主审全读；其 CK/DV/FE/ID/UC/AR 祖先本轮未全审，external primary 新读0。EH原作者稿待审历史字样保留，由后到完整独审绑定既有PASS；本轮不增审票。各路径、五身份、实际读域见伴随sources文件。

## 2. 3.3.3 CQT：完整proper-Q记录，不是根矩幅度

报告 continuation-complete-proper-q-critical-records-2026-10-09.md，blob c72ac027c8b28cf69c70dd66b889c1e5dc22dec8，全文84LF；未取其CQT主稿／独审。它采用CQT-v2，保留每个固定非零非负ell1源、重复四物理marks，并区分原pair-sourced+vacuum的μ、源(abxy,0)且四标权w4g4/(cV²)的proper Q、及pair-pair prior配源(ab,xy)的物理实验；只有parity源作XOR。c=EX⁴/V²=3−2δ，不是题面场归一化常数。

令C为μ的完整生成根分量，K*为Q四marks触及的完整union分量并，ell(S)=1−V_S/V，s2=Eμell(C)²，e1=EμD_C/(2V²)。报告把旧QVL恒等式传到无限临界完整记录：

\[
cE_Q\ell(K_*)=4\delta-3s_2+2e_1,\qquad
\delta/c\le E_Q\ell(K_*)\le\mathcal B(\delta)
=\min\{1,3(2\delta-\delta^2)/c\}.
\]

新增范围是完整整数分量TV、固定删域函数、全可和源与变化分母的明确控制，不另署名旧有限图等式或数值预算。原nominal NS、固定盒间兼容顺序与目标即将分离那条边的答案之前停止均保留；报告给T≤6|K*|<∞ a.s.，marks、两色完整计数、有限查询列及F_T的联合TV。全环境mask、未标记全部current与real correlation标签不在此TV内。

终端普通方差损失≤B(δ)；完整K*的δ/c下界不是query损失下界。fresh-spin上边缘条件于完整记录恒为原自由态；源支配有限probes的归一误差≤B(δ)。报告§6明确QST全stop fresh-spin接口已与本unit B39重合，SFC的deterministic Schwartz尾也不再是该接口缺口。CQT完整K*等式／联合整数记录TV另行保留。

它没有识别current选中记录后的原自旋，未给uniform-R分量矩、查询寿命矩或逆源矩。因此不把HM的Π换成Q，不把DCI辅助00换成Q，也不支付Xi/Y。报告层未发现B41 fixed-source/free-critical前提被否定；后续全局缺口表应避免把已付QST/SFC或完整固定源记录继续列为不存在。

## 3. 3.3.3 DV/EH：任意free删域与实际IIC完整内部历史

报告 continuation-deleted-domain-iic-histories-2026-10-09.md，blob 7e50616b4f188484b6952b179c05b886c4710fd5，全文86LF。DV主审本轮未取，以下DV陈述仍是报告层级：任意确定Z³顶点／边子图H，可无限洞、断图、孤立根，保留边βc、洞界自由，两份free-box vacuum流满足Q_H^{00}(C_x不包含于Λ_L)≤m_L(x)²→0；故全部分量a.s.有限，固定有限物理marks的完整两色分量记录TV。机制为边界plus pinning、自旋GKS及ghost有限切换，不是current FKG/support序。没有磁化速率、所有mask共同样本、任意Gibbs规范唯一性、全无限counts TV或移动窗口uniform rate。

唯一追加主审对：

- work/actual-iic-interior-conditioning-and-component-histories.md，blob 1d918b9c1b49b97d5af98925a1bc29d32d96c434，全150LF。
- work/review-actual-iic-interior-conditioning-and-component-histories.md，blob 7994016af793d4ed9ad13db4f8e58bc7868539f9，全95LF；准确绑定同一主稿，既有EH1–11完整非作者PASS、必改0。此处转述既有审票，不新增票。

EH初始law是原pair-plus-vacuum IIC I=P^{0∞,∅}，不是proper Q。C0为完整根union分量，可无限；Y0保留mask及两色内部全部整数counts，H0=Z³\C0。EH2给原先已采样exterior在整个Y0下的条件律K_H0=(Q_H0^∅)^⊗2；信息比单独mask更多。

正文先在固定有限源完整内部record上保留crossing零计数，无除法factorization；恢复原Gaussian pair prior w_s(a)w_s(b)G(a-b)/V_s及平移−a；借CK完整mask与原local count联合收敛传内部／外部erasure，再以对所有mask一致的finite-box核近似和可数生成类识别条件律。它没有用tower把旧小信息域任意扩大；source-width→IIC也不是HM/TCM/DCI逐固定R过限。

EH7在每个确定H的00法则、有限完整record r下给：

\[
E_{K_H}[1_{\{\mathcal R_z=r\}}b(n_{\rm rem})]
=p_H^z(r)K_{H\setminus S(r)}(b).
\]

零概率原子不除法；孤立根与absent/idle分开。validity、删图映射和核都Borel，所以随机H靠逐确定图measure identity积分，不交叠不可数概率一事件。

原IIC未暴露exterior上，给独立tape，下一根可由Y0、tape及此前完整records可测决定。每个有限步和该filtration的a.s.有限stopping index，剩余原计数条件律仍K_H。fresh-kernel过程只对规定query/record的有限历史分布等同；没有把原流刷新。确定可和Poisson proposal强度、固定有限时间亦可；先全揭独立tape，再于H_T可测时coarsen，合法保留等待和effective jump。

边界：不能窥看未暴露exterior；不覆盖任意current-dependent clock或无限stop；不推ET／矩／moving-source rate；不证明依赖全初始无限分量政策的finite-source→IIC history TV。没有current-record条件原自旋=μ_H，更无proper-Q／四流／Ω/E/Γ／native正响应或Binder正幅度。

DCI用的是辅助00在固定finite完整C后的真实exterior law。EH7的有限record因子化同类型且明示继承FE/ID；EH新扩展是任意H的可测核及IIC完整内部信息后的可预测有限历史。不能重包装成DCI新证明或拿来付正部Y。B41已冻数学不因此修订；未来若用无限初洞／IIC history，应单独完整采用CK/DV/EH链，而非仅援本memo。

## 4. 3.3.2 B91：实际完整history正事件仍依条件family

报告batch91-report.md，blob960121d8c606d1c868367ff6ecb53d864b71484f，全264LF；BFA/MCF/TCP主审未取。

BFA在实际P=μ⊗π完整原记录保留frozen-prefix源分母，用f=Q_k/(1+Q_k)支付整段future绝对积分；分解保留终端可行源项与signed shifted/source drop。误差≤B_p ell_R^(1−1/p)，1<p<2初始Lp前提保留。实际正概率complete-history二择一事件依旧H/IP-H deficit-collapse family、原FD指数与crossing n_A≥n0>0；不是新predictable stop，也未构造collapse family。待证仍是H_E[bar T^++(bar A^sh−bar B^src)_+]=o(1)。CE另有event/score误差已付，但actual event mean的消失仍未证。

MCF以finite Ising GHS的磁化加权coupling flow改善原radial response比较，t_R/λ_R→∞时可条件传递真实margin；原与radial margin本身均未证。没有用正场比较对零场微分取四矩，亦不假设radial GHS/Lee–Yang。

TCP在固定βc实际有限induced双通道cycle给稀有两crossing-components条件下的成功parity概率趋零，排除该统一conditional-atom捷径。条件事件本身稀有，无条件成功趋一；不是原宏观root law反例。不能把BFA bounded-score绝对可积性移给未截断三阶根质量。

## 5. 3.3.5 B35：初始泡图平方与森林动态支付

报告batch-35.md，blob0b1521b12cf1daaba41e7b6aa4a8169ff7890bbe，全256LF；GL/RV主审未取。

原无限临界fullGaussian源、每实R≥1的RV下界为T0≥4W5 B_R²/λ、J=T0/(6V)≥[2/(3·5^(3/2))]B_R²/λ²。有限观测I只能用受限内和。借已采用旧Hardy对数泡图与CV响应桥，充分弱观测窗口扩到t_R R³/log(2+R)→0；J仍可趋零，固定强度uniform-R相对预算未付。

GL在有限森林、同一完整Gaussian输出中保留初始Gram Π及两组件共享likelihood，得到所有强度L(t)≤1和指定原分子费用支付。84与14/28/36数值使用指定source-active标定，单独森林支配无需它。一般有环图共享density与moving signed Hessian未付；RV有环图只付指定“非单点根”标记，不是任意increasing event。

这里的Gram Π不是HM switched Π，也不是proper Q；不能同符号混law。无Xi/Y uniform-R或宏观非Gaussian幅度。

## 6. 3.3.6 B17：证书成本、偶posterior、两有效源补偿

报告batch-17.md，blob27d81b2c125e6bae08f7f1387e09738f9a93df96，全259LF；BC/EE/CM主审未取。

BC原模型给κ_L≈χ(L)、b_L²κ_L≥c，及全部共同radius affine magnetic certificate上界D_R(L)≤Cχ(R)²R^−3 min{1,R/L}。这是某下证书的上限，不是δ_R上界；未证实际χ=o(R^(3/2))序列或boundary-magnetization upper amplitude。逐source变radius、真实retained-domain intercept与slope配对不在该上界范围。

EE在原双spin replica独立local overlap channels及offdiagonal-G几何row sum≤ρ<1、Tr A²≤L<2(1−ρ²)log2下，给V_m≤K_e aA_e和0≤δ_Y=J−V_m≤δ；ρ=1/4,L=1/8时δ_Y≥3A_e/4。但原critical separated grid的全部hard records仍只捕获δ_R的趋零比例；不是source-current capture。任意非local/adaptive跨site记录不在内。

CM对full overlap precision为M-matrix的有限图，两非负source positions给retained coefficient2，组装到每cycle最多两实际有效source位置的cactus。critical cubic该precision性质未证；general all-source cycle反例保持。≥3有效source只是failure必要条件，不是新反例或一般充分常数。

## 7. 3.3.10 B11：源探索、局部记录与真实应力不混同

报告batch-11.md，blobe9333d03e6041c2f6d625fbc9d4d37160a238da6，全393LF；EX/MI/SU/MD/SK主审未取。

EX给有限source-pair parity exploration完整history的自由删图剩余parity law及带tanh/coth查询记录的应力insertion；parity0不等于integer edge无占据，未完成仍有residual源。无限fixed-source传递保留completion tail，没有假定全探索a.s.完成或有限均值。其law/stop不同于proper-Q pre-separation stop，不反驳QST/CQT finite-T。

MI给finite pinning的whole normalized-field耦合、固定支持偶record的双附件O(q_a²)，各自实际局部均值保留。SU的positive resolvent要求spr(ΓA)<1，统一速率另需距1统一正margin，稠密形变不自动覆盖。MD把固定阶矩误差改进至线性有效剂量O(q_a²[D_-+D_+/(1−λ)])；Wasserstein次数未改善。

所有normalized-field预算保留原网格positive-bump二矩M0前提；M0与有效纯幂未证。SK改进完整SCT物理壳响应的R次数，但固定R的a^−1/2未付，有限Taylor阶数不解决先a↓0再R∞的自然限序。全Schwartz跨壳、多腿、signed stress matching及共同非零Z_T仍缺。不能无记录地用fresh spin替代signed insertion。

## 8. 结论与执行记录

最相关的新可读来源是DV/EH任意free删域和actual-IIC条件核；本轮只把EH主审读全，不把未读祖先移入B41。本unit Π≠Q、source-sum后取正部Xi、同辅助00的24支付后剩余Y等边界均未被六报告消除。固定R精确极限与a.s. finite history都不给uniform-R矩、selected-current自旋识别或正宏观幅度。

GitHub全文取回8次；数学程序／枚举／模拟／符号检查／旧checker／收到helper执行0。Python仅自写uv metadata；repo写入0、旧冻结对象修改0；未获取native未冻结signed-drift推导。一次写memo的functions调用发生JavaScript字符串SyntaxError，工具执行前停止，0文件写入；之后以新文件正常写成，本记录保留该真实事件。初次输出截断及完整补读见§1；rg无匹配exit1是定位结果，不是正文读取或程序异常。取回、保存与hash核准均成功。最初acquisition里的pending阅读状态保留其历史时点，最终实际阅读另列sources，不回写采集史。
