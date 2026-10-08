# 第88批：单电流正分量预测预算与同行三阶端点接入

2026-10-08 UTC。Ising 3.3.3。本批采用 PT1–PT17 及全部相应未编号证明的一次完整独立非作者审稿；同时保存 3.3.2 的 MP／TQ／VW 有界只读接入。原始联合命题仍开放。

## 1. 本次推进的集合与原概率律

[PT 主稿](../work/single-current-positive-component-prediction.md)与[完整独立审稿](../work/review-single-current-positive-component-prediction.md)在有限零场自由铁磁图上先作精确证明。确定非零非负源 \(w,v\) 保留有序物理端点；即使端点重合，物理根仍保留。零两点通道用未除分母的原权重表达。记
\[
 S_1\subset T_1\subset C_{12},
\]
分别为第一条 sourced current 的原 odd 根分量、该条完整整数 current 的正根分量、再并入一条独立完整真空 current 后的正根分量。独立另一实验的分量为 \(C_{34}\)。

以原 spin 态中的独立新样本定义 \(P_v(A)=E[E(X_v\mid\sigma_A)^2]\)。这没有按电流记录对 spin 态再条件化。原混合亏损为
\[
 \delta_{wv}
 =\frac{V_wV_v+2\langle X_wX_v\rangle^2-\langle X_w^2X_v^2\rangle}{2V_wV_v}.
\]
PT4 将它识别为两个 sourced currents 的**总并图**中物理标记相连的概率；路径可任意交替使用两种颜色。它不等于仅要求两个单色根分量相交。

PT5 给
\[
 \frac{E_wP_v(T_1)}{V_v}
 \le P(T_1\cap C_{34}\ne\varnothing)
 \le 2\delta_{wv}-\delta_{wv}^{\,2}.
\]
正目标源条件用于把 HP 的逐项非负余项求和；没有声称 signed smear 下的 Loewner 比较。已读 NA／NP 所述原 odd 范围与这里的完整单电流正分量分别标明，不作全仓库或全球优先权断言。

## 2. 新上界的精确因子与可支付范围

先条件化 \(T_1\) 的完整内部整数记录和全部跨界零计数，其补集 \(D=U\setminus T_1\) 上的第一条 current 是真实 \(D\)-真空律。直接按另一源对的连通正分量 \(B\subset D\) 展开，PT9／10 分别得到 \(Z_{U\setminus B}^{\,2}\) 与 \(Z_{D\setminus B}Z_{U\setminus B}\) 两种权重。这里没有在不同图上交换 current。

令 \(s=V_v^D/V_v\in[0,1]\)，并在真实 \(D\) 内源对加真空分量律下设
\[
 a(B)=\frac{Z_DZ_{U\setminus B}}{Z_UZ_{D\setminus B}}>0.
\]
若 \(h_T\) 是独立 \(C_{34}\) 命中 \(T\) 的概率，\(\rho_T\) 是条件于第一条 current 正根记录后、两个 sourced currents 总并图的相连概率，则 PT11 精确为
\[
 1-h_T=sE[a^2],\qquad 1-\rho_T=sE[a].
\]
Cauchy–Schwarz 与 \(s\le1\) 给 \(h_T\le2\rho_T-\rho_T^2\)，再由 \(E\rho_T=\delta_{wv}\) 与 Jensen 得 PT5。证明不需要额外声称 \(a\le1\)。若 \(V_v^D=0\)，非负源及对角项直接给该分支 \(h_T=\rho_T=1\)，不用零分母。

实际非负 \(G\)-容量由原 \(F_v,V_v,G\) 定义，投影给
\[
 E\,\operatorname{Cap}_v(T_1)\le E P_v(T_1)/V_v\le2\delta_{wv}-\delta_{wv}^2.
\]
同一预算覆盖 \(T_1\setminus S_1\)，包括第一条 current 的正偶边及通过它们接入的其他奇分量。它尚未覆盖新增独立真空引起的 \(C_{12}\setminus T_1\)。

PT16 在同一原四电流实验上保留完整相交事件的精确分割。PT17 的
\[
 E\,\operatorname{Cap}_v(C_{12}\setminus T_1)
 \ge E\,\operatorname{Cap}_v(C_{12})-(2\delta_{wv}-\delta_{wv}^2)
\]
是**必要的下预算**，不是这段扩张的上界。来自完整 \(C\) 的容量下界不能按包含关系反向下传到 \(T\) 或 \(S\)；随 \(R\) 消失的容量证书也不能直接排除 \(\delta_R\to0\)。

## 3. 临界自由态与尺度量词

有限源先通过既有 FE／ID 的恰好两电流完整有色记录 TV 进入指定的三维临界自由无限体积态。单电流的 \(T,S\) 从该记录提取；两个独立两电流实验用于相交事件的乘积律。PT4 则用两个 sourced currents 的完整记录。任何一步都不假设四条 current 的全并图有限。

对有限 \(A\)，原 spin 边际具有全支撑，条件预测能量连续。可数有限记录用有限族截断及 \(0\le P_v(A)\le V_v\) 控制；容量不依靠逆矩阵极限。然后在每个固定实 \(R\) 下恢复非负可和源：端点截断的总变差是实际方差商的余量，目标尾由 \(L^1\) 界支付。最后才取尺度极限。没有使用随 \(R\) 一致的源路径常数、四电流无穷并图假设或交换极限。

因此，若原同源亏损在任意已指定尺度序列上趋零，则 \(E P_w(T)/V_w\) 与 \(E\operatorname{Cap}_w(T)\) 趋零。PT 本身不需要 SQ 空间包络，也不证明这样的亏损分支存在。真正缺少的是原 \(T\) 的正容量／信息下界，或对额外真空扩张的可支付控制。

## 4. 作者、独审、冻结与采用映射

| 对象 | 角色 | 实际冻结 | 完整远端回读 |
| --- | --- | --- | --- |
| PT 作者四件 | retained_profile_continuation、root | 18:59:44 UTC | 18:59:57 UTC |
| PT 独审四件 | review_native_initial_cost | 19:16:21 UTC | 19:16:41 UTC |
| MP／TQ／VW 接入两件 | review_native_initial_cost，只读接入 | 19:05:15 UTC | 19:05:27 UTC |

时间均为 2026-10-08 UTC。retained_profile_continuation 推导完整分量展开并撰稿；root 提出外部条件结构方向、核对总并图解释、零源分支、\(s\le1\) 与极限范围，属于共同作者。独审者 19:05:50 UTC 才首次取得冻结 PT，未收到或贡献冻结前证明。独审完整重建 PT1–17 及边界分支，结论 PASS，无必需数学或文字修正。本批新增独立非作者审稿恰好一票；作者侧复核、祖先 PASS 与同行接入均不另计票。

[冻结正文档案](single-positive-current-intake/frozen-manuscripts.json)存作者 239 LF 和独审 218 LF 两个精确原串；[原始元数据档案](single-positive-current-intake/source-identities.json)存六件精确 metadata，合计1595 LF。主稿及审稿 canonical 各只在原 LF2 后插入采用说明和空行；删除 canonical LF3–4 即逐字恢复原稿，分别变为241和220 LF。原对象内的 pending／orphan-only／未来审稿说明作为真实冻结历史保留，当前状态由本审计说明。

临时内存失去部分变量后，root 从实际不可变远端 blobs 重新取得作者对象，按 bytes／LF／SHA-256 与服务端 blob 核对，没有按摘要重造旧稿或追认未保存内容。新独审以恢复的实际对象为标的。全部角色、原对象和采用映射见[来源清单](single-positive-current-source-manifest.json)。

## 5. 实际来源读取深度

作者侧在 HP／NA／NAR／NP／NPR／ID／IDR 七件固定仓库来源中，本轮新完整读 NAR、NP、IDR 三件，另四件按明确片段重读，总计1403 LF；旧完整或片段读取另列。不能把七件完整取回说成七件新全文审查。

PT 独审本轮新完整读上述七件及 FE／FER 两件，共187212 bytes／2521 LF。读取每篇全文不等于证明其中所有无关结论或重新审查所有祖先原论文。独审先完整读作者四件796 LF，再重建本次证明。FER 最初混合输出截断后已分两段完整重读；所需 ADC 片段也从实际返回重新单列读取。

root 已完整读 PT 主稿239 LF、独审218 LF，以及六件metadata1595 LF，共2052 LF；此为共同作者的采用复核，不是第二次独审。root 对九件仓库来源重新取得完整原串并核对身份；这不是九件再次完整的语义审稿。九件来源的实际独审阅读范围和 root 身份绑定分列于清单。

外部 primary 仅作窄范围核对：作者与 root 各读 ADC arXiv:1912.07973v4 Appendix A.1 的行1404–1450；独审另读行286–350的电流定义、switching 声明与四阶恒等式。A.4 给两个 sourced currents 相连概率到 single-positive／augmented 相交的相反方向，不是 PT 新上界。所读定义段没有 Lemma3.3 的完整组合证明，独审另行重建有限 colored-link 机制。无全文论文审查、无新完整临界唯一性证明，也未把4D平凡性定理用于3D。只保存实际响应身份和阅读范围，不归档长篇 primary 原文。

## 6. 同行 MP／TQ／VW：有界接入与归属

[同行接入正文](peer332-mp-tq-vw-intake.md)是两件冻结对象中 assessment_markdown 字段的逐字提取。[精确来源捕获](peer332-mp-tq-vw-intake/exact-sources.json)与[原元数据](peer332-mp-tq-vw-intake/intake-metadata.json)均原样保存。六件 3.3.2 canonical 主稿／完整既有审稿固定在 a0d97bd918fe09fe32cf5016664efa4b10765729，总计198251 bytes／1529 LF；另单列本 unit NPC 作者原稿26363 bytes／292 LF。接入作者新完整读七件共1821 LF。root 完整读接入metadata及assessment，并独立核对七件捕获原串与不可变来源；未声称本轮再次完整语义审查全部六件 peer 证明。

三方保持同 SQ、原完整 bulk Gaussian 源对加真空律和原自然 plane 校准。MP 给两种已声明基础profile的 \(E(M\Gamma)\le C\delta^{1/72}\) 及带质量的高阶协方差预算；使用真实 DE 三访问的 \(1,1,3\) chain 上界，未证明更强纯六链界。TQ 的 compact 三slot机制和 \(J_3\le C\delta^{2/65}\) 与 NPC 独立冻结推导重合。VW 明确补足完整 Gaussian，采用本 unit 先发表 VPR 的小自然强度预算，进一步给定量三阶匹配及
\[
 E[M^3;M>K]\le C(\delta^{1/72}+K^{-1}+K\delta^{1/68})
\]
的真实三阶尾界。它只对有界谱混合指数比较量使用四阶矩，不假设实际 \(EM^4\)。

NPC 已对两种基础profile及全部确定 \(0\le r\le L\) 给一致定性 \(W_3\)、混合项消失。同行 MP／VW 书面定量范围是基础profile；本接入没有将其作者原命题静默改成 modifier 家族，也未另立该延伸为新 theorem。零谱原子、硬平面恢复、实际正信息下界及原问题均未由这些结果解决。

**导航归属澄清。** 冻结assessment末段的 “Root's Forum12 comment6066207810 navigation” 指 root 转交该导航。评论6066207810实际由 Ising3.3.2发表，root不是评论作者；接入作者没有读取该Forum原帖。review_native_initial_cost已确认这一原意。两件冻结对象和提取正文均不改写；本段纠正外层归属，不影响数学。root本人已经读取该帖，但不能转记为接入作者的读取。

## 7. 保存与下一步

root 使用自写并经标准向量／Unicode校准的SHA-256函数，源码指纹 f1326694c971ba601d8a3ac106b59cfe618e0572d7cd088a03754488c91b756f。作者、独审和同行捕获中的helper均只作数据读取，不执行。服务端Git blob与独立计算的UTF-8 bytes／LF／SHA-256分别记录，不声称root另算Git SHA-1。

[第87批实际回执](publication-batch87.json)记录已完成发布，包括当时11件同unit TC并发内容的无损保留。本批入口基于已发布第87批逐字加前置段，保留TC及所有较旧记录。发布前重新检查最新main、完整tree和本unit子树；仅以实际新父tree添加本批13个路径，验证唯一父提交，以expected_sha、force=false更新，随后完整回读。第88批自身成功回执只在实际发布后生成。

下一步并行研究原 \(T\) 的空间／容量下界、\(C\setminus T\) 的额外真空预算及原好时钟的后期高度。固定纯幂归一化、全实数网格／全序列唯一极限、Schwartz全部混合矩、OS与完整Möbius协变仍未联合证明，也未被精确严格否定。
