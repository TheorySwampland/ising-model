# 第七十二批：原三阶缺陷的悬叶消去与附着树闭包

日期：2026-10-13 UTC。Unit：**Ising 3.3.5**。原三维临界 Ising 非高斯共形全标度极限仍 **OPEN**。

## 1. 本批推进及精确前提

本批证明一个有限图的精确变换：对任意零场自由边界铁磁核心H，添一条严格正有限耦合的悬叶边，可把原三阶删除协方差矩阵的核心块写成“核心的有效率矩阵＋逐项非负且PSD的显式修正”。新增叶作为根的整行也有独立精确公式。因此，核心对**所有有限未适配率q≥0**都具有逐项非负性这一性质，在任意有限单点附着树下保持。

这里的核心符号性质是明确假设，不是本批对任意有环核心的结论。两个单叶恒等式及核心块比较本身不需要这条符号假设；只有全图符号闭包和最终根三阶界使用它。最终原完整源的qF≤w只在整个扩展图上使用，不要求辅助q′或q_eff构成适配实验。

数学共同作者为 **/root** 与 **/root/batch59_adoption_resume**，后者负责写作。新完整非作者非盲独审由 **/root/resume_cdf_reception** 完成，全部PL1–18及未编号有限论证PASS，数学/来源/范围必修均0，新增票1。本人作为实际共同作者已完成接收。审者RSC2作者关系及冻结后另线低度提案均已披露，该提案未参与PLC形成。 发表采用由共同作者整理，新增独立数学票0；CDF与RSC2的历史审票不转移到PLC。

## 2. 冻结包及真实接收

原七件共 **80534 B / 1628 LF**，已按原字节复制至work。 [本批来源](../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/input/batch72-source.json)绑定实际原件、外门和发布集合；[采用核对](../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/review-batch-72.md)新增0数学票。

| 文件 | Bytes | LF |
|---|---:|---:|
| [pendant-leaf-original-cubic-closure.md](../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/pendant-leaf-original-cubic-closure.md) | 14940 | 328 |
| [pendant-leaf-original-cubic-closure-source.json](../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/pendant-leaf-original-cubic-closure-source.json) | 22599 | 326 |
| [pendant-leaf-original-cubic-closure-author-freeze.json](../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/pendant-leaf-original-cubic-closure-author-freeze.json) | 4715 | 120 |
| [review-pendant-leaf-original-cubic-closure.md](../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/review-pendant-leaf-original-cubic-closure.md) | 12859 | 223 |
| [review-pendant-leaf-original-cubic-closure-evidence.json](../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/review-pendant-leaf-original-cubic-closure-evidence.json) | 11533 | 331 |
| [pendant-leaf-original-cubic-closure-author-acceptance.md](../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/pendant-leaf-original-cubic-closure-author-acceptance.md) | 5527 | 79 |
| [pendant-leaf-original-cubic-closure-author-acceptance-evidence.json](../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/pendant-leaf-original-cubic-closure-author-acceptance-evidence.json) | 8361 | 221 |

作者最终FULL主稿328、source326、freeze120，输出97b883、de1ac4、a44b4b，分别截至04:47:36、04:48:48、04:49:21 UTC；形成外门171保存后实际FULL864cc8至04:49:45。root实际完整读前版328及唯一最终状态词差，数学无改、0必修，仍为共同作者0票。新独审MD223/EV331最终FULL f23fab/0b3d83至05:04:20，审者门197实际FULL54584c至05:04:58。本人实际作者阅读review223/EV331/门197为b14995/724d43/251088至05:05:36；接受MD79及EV221最终FULL36667f至05:08:28，作者门141保存后FULL d237a9至05:09:00。原冻结五件保持不变。

## 3. 两个精确单叶公式

保留原完整整数current、源加真vacuum的组件律、正偶计数和重复物理标记。T^D为删图两点相关的零延拓，原有序三槽缺陷为

\[
\mathcal K_H(k,x;q)=\sum_{a,b,c:G_{ab}>0}q_aq_bq_cG_{ab}^2
\operatorname{Cov}_{Q^H_{ab}}(T^D_{kc},T^D_{xc}).
\]

G_ab=0的项按raw零测度处理。PSD由协方差矩阵给出，但不能单凭PSD推出逐项符号。已接受RSC2给重复源Q_vv下同一列的协方差逐项非负，并给E T_kc=G_kc−G_kvG_vc。

添新叶r，仅以J>0连接核心v。令t=tanh J、q′_u=q_u+t²q_r1_{u=v}。对于核心k,x，

\[
\mathcal K_{H^+}(k,x;q)=\mathcal K_H(k,x;q')+
q_r^2t^2(1-t^2)\sum_{c\in H}q_c
\left[\operatorname{Cov}_{Q^H_{vv}}(T^D_{kc},T^D_{xc})+G_{kv}G_{xv}G_{vc}^2\right].
\]

边电流的三种原分布给出公式：两个源在核心时，边两电流均偶，正边并集概率t²；只有一个源为r时，odd/even使源转移至v；两个源均r时，核心删除矩阵以1−t²取G、以t²取Q_vv删图矩阵。最后一个真实混合的协方差产生显式修正，不能只保留奇偶而丢弃正偶流。

修正和中的权必须是**原q_c**。c=v虽使协方差为0，但rank-one项为G_kvG_xv，通常非零。核心只有v时，精确K_{vv}=q_r²q_vt²(1−t²)；错换q_v′会虚增q_r³t⁴(1−t²)。此手例同时核验重复源与物理根保留。

对新增根r和核心x，定义原raw期望hatE_ab=G_ab E_Qab（零通道为0），有

\[
\mathcal K_{H^+}(r,x;q)=t\mathcal K_H(v,x;q|_H)
+q_rt^3\sum_{a,b\in H}q_aq_b
(\widehat E^H_{ab}\mathbf1_{v\in D})(\widehat E^H_{ab}T^D_{xv}).
\]

若任一源为r，该行因删除r而为0。旧源的核心列给t倍旧行；剩余列r满足Cov(T_rr,T_xr)=P(r∈D)E T_xr≥0，精确得到t³项。对角是方差、其余由对称性给出，因此闭包覆盖所有旧根和新根。

## 4. 任意单点附着树及最终原根界

设有限树各自只在一个顶点接入H，新增边均严格正且有限。逐个去掉末端叶，每次把叶率乘边tanh²后加到父顶点，得到与消去次序无关的

\[
q_v^{\mathrm{eff}}=q_v+
\sum_{u\text{ 属于附着在 }v\text{ 的树}}q_u
\prod_{e\in\operatorname{path}(v,u)}\tanh^2J_e.
\]

对任意核心H，扩展图核心块K_{H*}(q)−K_H(q_eff)逐项非负且PSD；这是各次精确修正在核心上的主子矩阵之和。若H对所有有限未适配率有逐项符号性质，则从核心向外逐叶添加，使整个H*对所有率、所有根也保持该性质。

最后才在H*保留完整w≥0、F=Gw和原qF≤w，使用CDF精确保留恒等式。每个F_k>0，包括q_k=0的未观测根，满足

\[
F_kE_{Q_k}[M_C^3+3M_C\tau_C+2\operatorname{tr}(AB_C^2)]
=6[(GD_q)^3F]_k-4[\mathcal K_{H^*}(q)w]_k
\le6[(GD_q)^3F]_k\le6F_k.
\]

A=√D_q G√D_q、B_C=√D_q(G−T^C)√D_q、M_C=trB_C、τ_C=trB_C²。保留费用由逐项非负性可删，裸三阶也≤6；F_k=0时只断言raw恒等式。全部原源、源自由观测块和未观测潜变量均保留，不把删图或核心辅助率重新适配。

## 5. 来源、归属与未付边界

仅使用已接受的[CDF](../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/original-current-cubic-deletion-and-forest.md)与[RSC2](../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/repeated-slot-deletion-covariance-cubic-six.md)：CDF提供原law、三槽协方差缺陷及CF19–21，RSC2提供重复源同列均值与非负协方差。本批新贡献是精确悬叶变换、新根raw行、有效率及一般单点附着树闭包；旧森林结论与旧审查归属不改变。

CDF与RSC2各七件映射至work同名原字节。其既有batch62-source.external_gates只嵌selected_record，本批source的dependency_actual_gates补足每份原门的七个精确descriptor节点及所需接受字段，保留原门身份并明确仍是所选原字段。PLC三真实外门及root读取记录完整原JSON嵌入external_gates。AGENTS及problem形成缓存比实际canonical各多一个末尾LF，来源分别绑定，均未改动。 原source按真实RSC2旧字段git_blob/ends_lf显式映射，而不混同为新字段。19个直接对象、15个必要原节点足够，未递归祖先，也未运行数学程序。形成scratch路径仅标识原件，不自动成为发表链接。

本批没有证明任意有环核心的总符号，没有证明多点接合的一般图拼接，没有新增裸界尖锐性结论，也没有估计正时间后验协方差次序、原Gram加权退出或非线性预算。有限图变换不替代三维立方晶格的原实验，完整3D问题继续 **OPEN**。

## 6. 自然发表状态

直接前批71已实际提交 **866db00b45b4904d97168b694ae9ba94aa6586a1**；[实际回执](../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/input/batch71-publication-receipt.json)记录14件 **434433 B** 至 **2026-10-13 05:02:36 UTC** 固定commit raw全等。本批仅采用此实际未截断基线。

本批严格 **14路径=原七件+71回执+报告/source/采用核对+三导航**，即11新文件、3既有导航修改。own树 **1137 blobs/19目录/1156项 → 1148 blobs/19目录/1167项**，1134旧非导航内容继承。其他unit和根共享项由root在最新main上保留并核验。

正式报告与来源只采用实际完成的完整审查和作者接收，保持数学冻结原字节。远端实际提交、最新main保留与固定commit raw核验由随后真实回执记录，不预签。
