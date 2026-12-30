# Disagreement physical lift：完整非贡献者独审

Unit **Ising 3.3.7**；batch **019**；2026-10-12 UTC。
审查者：**/root/audit_response**。

**裁定：PASS，限于作者正式冻结 v1 的原模型、canonical specification、假设与量词；无必须修改的数学项。**
已实际完整读取八节作者主稿、DPL1–19 和全部未编号证明，以及完整作者交接；逐项检查其全确定域插入、两个不同 normalizer、原物理条件 sigma field、plane singleton 和全部有限块 DLR 的重构。以下是本稿自己的完整审查，不把 DS、FE 或 FSC 的旧票自动延伸到019。

Root / Lacia 与 audit_scale 是本稿数学贡献者。本审者在正式冻结前只知道后续审查分工及“物理 lift”方向，没有收到 DPL 的候选公式、证明路线或修正，也未读其未冻结稿。本人先形成并正式冻结了同批另项 FCS 源簇稿，随后才首次打开 DPL；FCS 未作为 DPL 的前提，本人没有参与此 DPL 候选形成。这是非贡献者审查，**不声称盲审**。本人对邻近旧稿的历史独审或其他候选的作者身份均不增加本稿的票数。

## 1. 确切冻结身份与已读依赖

| 对象 | 本次实际读取并计算的身份 |
| --- | --- |
| [作者主稿 disagreement-physical-lift.md](disagreement-physical-lift.md)，正式 v1 | **23,951 bytes；267 LF；Git blob ec4e19d5d2bbce898edb353439e39aeea252e146** |
| 主稿 SHA-256 | **ed4524abbcd04c00a3ed0887a6741baec633adbceca313dac406fa6c6fb2a1e0** |
| [审前完整交接](../msg/disagreement-physical-lift.md) | **12,780 bytes；72 LF；Git blob 1502178625c5b36de05c63ed4b56e137a4bec0be** |
| 审前交接 SHA-256 | **f64ae95928d796177e432c4aabb545da675f32d6570b9ac0d841940d004a6697** |
| [DS 作者主稿](disagreement-specification.md)，本次完整读完十节 | **34,393 bytes；451 LF；blob 2248ab50f5dc6272e899f28c9f6c147c04c82a23**；SHA-256 **7f08824a7159af3051fb2f49c86104397283f3f62d64915b22c46113799df630** |
| [DS 完整独审](review-disagreement-specification.md)，本次完整读完十四节 | **24,407 bytes；212 LF；blob 099477b46da3597f9f5fc8927f295e62bd082676**；SHA-256 **f7120acb0a63361862da67cdd9f57c481105f1c9b7b8b8158d24e6b9b153b82d** |
| [DS 已接受交接](../msg/disagreement-specification.md)，本次读取 §§5–7 及紧邻范围，含实际接受全文 | **15,805 bytes；101 LF；blob 15f5f8962d2fc3f06d9334e8eb856c42766e4469**；SHA-256 **9a0913de0d145050d321797e7a4283c73af65055ccfee9234eff076d321ba6dd** |

DS 的输入状态确为一个已经完整独审并由作者实际接受的正式本地稿；它的历史作者页首“review pending”不取代后追加的真实接受记录。本审者没有通过此次读取再给 DS 一张新的独审票，也没有替 root 核验 DS 的后续远端发布。

本次另直接读回 CC 的完整有限物理 fold §2；FE 第一节的模型、FE4 及原始 ADS 调用范围；并通过 GitHub plugin 在确定 published017 commit **daffe5c864d86f952614a616d006c610fd778533** 实际取得 IF，核对完整 §2。其他旧文件的读域在 §10 说明。

## 2. 对象和新增命题准确

DPL1–3 使用一份原物理配置，而非两个独立物理 replicas。每个上半空间顶点恰有一个 active sign：disagreement 时 \(q_x=\pm1,r_x=0\)，agreement 时 \(q_x=0,r_x=\pm1\)。给出 \(D\) 及两组 signs 后，
\[
 \sigma_x=r_x+q_x,\qquad
 \sigma_{\theta x}=r_x-q_x,\qquad
 \sigma_p=r_p
\]
确实恢复 \(\{-1,1\}\) 配置；反向由半和、半差及 \(q_x^2\) 恢复全部变量。没有丢失某个隐含 sign 或添加 membership 权。

两个 ambient 图完全匹配 CC6／DS2：q 仅在 \(H\)，HH 系数 \(2\beta_c\)，没有 q-to-plane 边；t 在 \(H\cup P\)，HH／HP 系数 \(2\beta_c\)，PP 系数 \(\beta_c\)。Plane 在任何 membership 下都存在。所有 couplings 已含逆温度。

候选 law \(\nu\) 是整个 \(\{0,1\}^H\) 上任意满足同一 \(\Gamma\) 的全部有限块 DLR 方程的概率法。DPL2 对每个确定域使用 DS5 的 canonical free sign kernels，所以确实定义一个 Borel probability kernel 和其混合法。这个 lift 不是先把 \(\nu\) 限制在 \(\rho\)-典型集合内。

Theorem DPL-A 的终点是所有原物理 DLR 方程。DPL-B 随后用原临界 Gibbs 唯一性和 DS28 的存在性，得到同一 \(\Gamma\) 的全部相容概率 law 唯一性。这个 converse 不在 DS 冻结主稿原来的结论之内；它也不同于 FSC 已付的“给定实际 \(D\) 的条件 sign product”。

## 3. DPL5–8：全确定域的 finite insertion

这是任意候选法可被处理的核心前件。DS5 的 canonical free 核在每个确定诱导图上都有定义：有限自由态奇 monomial 为零，偶 monomial 按域 GKS 增加且有界；其 Boolean Fourier 展开确定全部有限 sign-pattern 概率。极限概率相容并决定局部法。有限作用范围使其每个固定有限块 DLR integrand 最终固定，故这个自由极限在每个确定图上都是 Gibbs state。有限概率依赖有限 membership bits，点态极限给 Borel 性。这里没有把“所选 free 局部极限唯一”误作“该图的 Gibbs state 唯一”。

对 \(B\subset H\)、\(b=|B|\) 和任意完整 exterior \(\eta\)，两个 cavity 都删除同一个 \(B\)。q cavity 是 \(\eta\)，t cavity 是 \(((H\setminus B)\setminus\eta)\cup P\)。将 \(A\subset B\) 放入 q、其补集放入 t 后，新增 active signs 的数目始终是 \(b\)，assignment 数目始终是 \(2^b\)。

在一个足够大的有限自由体积中，cavity product 加独立公平新增 signs 后，tilt \(e^{V_A}\) 的密度是
\[
 \frac{e^{V_A}\,\kappa^{\mathrm{cav}}_{\eta,B}\,2^{-b}c_A}
      {2^{-b}w_{A,n}}
 =\frac{e^{V_A}}{w_{A,n}}\,
       \kappa^{\mathrm{cav}}_{\eta,B}\,c_A .
\]
两个 \(2^{-b}\) 取消；raw counting \(c_A\) 留下，没有另一个 uniform membership prior。新增指数正好是两图触及各自插入点的全部边，有限 full-graph law 因此就是这份 tilt。

两插入指数在一个给定 \(A\) 下使用至多 \(6b\) 条不同 ambient incident 边，每条系数至多 \(2\beta_c\)。不能把同一边分别在 q／t 重计，因为两端 sector 已固定。故 \(|V_A|\le12\beta_c b=C\)，从而
\[
 2^be^{-C}\le w_A,w_{A,n}\le2^be^C,\qquad
 4^be^{-C}\le\sum_Aw_A\le4^be^C .
\]
这些是正确的 \(2^b\) sign 和 \(2^b\) membership 计数。

固定确定 \(\eta\)、固定 \(A\) 和一个 bounded sign cylinder 后，有限新 signs 的求和乘 \(e^{V_A}\) 仍是有界 cavity cylinder。其期望按 DS5 收敛，分母有正下界，左边的 full free 核也按同一 canonical construction 收敛。因此 DPL7 在每个 \(\eta,A\) 上成立；柱恒等式经 monotone class 变成整个概率 law 的恒等式。隐藏图非唯一时完全不妨碍这个 passage。\(B=\varnothing\) 的唯一空插入给权和概率一。

## 4. DPL9–11：两个 normalizer 都保留了

由 proper \(\Gamma_B\) 和 \(\nu\Gamma_B=\nu\)，对 \(\nu^{\mathrm{out}}_B\)-几乎每个 \(\eta\)，模式 \(A\) 的条件概率是 \(w_A/\sum_Cw_C\)。这可以直接以 exterior tests 验证；它不是额外假设的分解。

乘上 DPL7 后，每个模式自己的 \(w_A\) 逐项消去，得到 DPL9：
\[
 \widehat\nu(d\zeta,A,ds\mid\eta)
 =\frac{\kappa^{\mathrm{cav}}_{\eta,B}(d\zeta)
             e^{V_A(\zeta,s)}c_A(ds)}
          {Z_B^{\mathrm{cav}}(\eta)} .
\]
其中
\[
 Z_B^{\mathrm{loc}}(\eta,\zeta)=\sum_{A,s}e^{V_A(\zeta,s)},\qquad
 Z_B^{\mathrm{cav}}(\eta)
       =\kappa^{\mathrm{cav}}_{\eta,B}(Z_B^{\mathrm{loc}})
\]
是不同对象。第一个有 \(4^b\) 项，取决于实际 outside signs；第二个是其 cavity 平均，仅取决于 exterior membership。

把 \(A,s\) 求和可见 outside signs 的真实 law 为
\(Z_B^{\mathrm{loc}}\kappa^{\mathrm{cav}}/Z_B^{\mathrm{cav}}\)，不是裸 cavity product。作者正确保留这一密度；给定这些 outside signs 后，内部才是 \(e^{V_A}c_A/Z_B^{\mathrm{loc}}\)。统一正的局部上下界使这两次条件化没有零分母或暗中忽略的支持问题。

所有恒等式只涉及有限新状态空间，并且 cavity 核及局部因子均 Borel，所以在任意候选 \(\nu\) 下使用 regular conditional probabilities 合法。逐域 DPL7 不要求候选相对于实际 \(\rho\) 绝对连续。

## 5. DPL12–13：真实 reflected-block 物理条件律

对 \(T_B=B\cup\theta B\)，完整 \(\sigma_{T_B^c}\) 恰好等价于 \((\eta,\zeta)\)：所有未删的上下物理对决定其 membership 与 active sign，全部 plane signs 也都在外部。反向也能逐点重建这些 outside spins。这一 sigma-field 识别没有使用条件独立性或 tail 交换。

每个 \(A\subset B\) 加 \(b\) 个 active signs 对应一个内部物理配置，所有模式共 \(4^b=2^{2b}\) 个，恰是 \(\sigma_{T_B}\) 的完整配置数。使用 raw counting 因而与原有限物理 Gibbs kernel 的 counting measure 相同。

指数同样一致。两个反射的 HH 物理边贡献
\(2\beta_c(q_iq_j+r_ir_j)\)；上下到同一 plane 点的两条边贡献 \(2\beta_c r_i r_p\)。新点分属不同 sector 时，原两条物理边的贡献恰相消。两个 open halves 之间没有最近邻边；\(B\) 不含 plane，因此 PP 边全部在块外。

所以原 exponent 中所有且仅有触及 \(T_B\) 的项就是 \(V_A\)。DPL11 的局部分母等于对全部物理内部配置的有限 Gibbs 求和，DPL13 是真实的 \(\gamma^{\mathrm{phys}}_{T_B}\)，没有遗留一份 replica partition factor 或依赖内部的外部常数。

## 6. DPL14–15：两侧和 plane 的 singleton 均正确

对上侧 \(x\)，从 \(B=\{x\}\) 的正二点 kernel 再给定 partner \(\sigma_{\theta x}\)，其 conditioning sigma field 正是全部 \(\sigma_{x^c}\)。对下侧反之亦然。再条件一个正的有限 Gibbs kernel 给出原单点 Gibbs 比率。这里 \(x,\theta x\) 实际不相邻，shared plane neighbors 已在 pair complement 中；作者没有额外推出不必要的无条件独立性。

Plane 单点需要另一条论证，因为 membership 块不改 plane。给定 \(D,q\)，完整 r law 仍是 canonical \(\nu_D^{t,\mathrm f}\)，来自 DPL2 的 product。DS5 对每个确定 \(D\) 给其 Gibbs 性，于是 always-active plane 点的场是
\[
 h_p^t=\beta_c\sum_{\substack{p'\in P\\p'\sim p}}r_{p'}
                   +2\beta_c r_{p+e_1}.
\]
由 \(2r_{p+e_1}=\sigma_{p+e_1}+\sigma_{p-e_1}\)，它就是原六邻点物理场。上邻点若 q active，则 r 为零，两物理 spins 相反而相消；PP 的四条边各只计 \(\beta_c\)。

\(D,q,r_{K\setminus\{p\}}\) 与 \(\sigma_{p^c}\) 双向可测，因为任何 membership bit 都不使用 plane spin。把每个确定域的 r 单点 DLR identity 对 arbitrary candidate 混合积分，确实给原 plane 单点条件律。这里不需要先选一个对所有不可数 \(D\) 共同的逐点条件版本；Borel kernel identity 对测试函数逐域成立，再积分即可。

物理邻点数为六，所以每个单点两种 sign 的条件概率都有统一正下界
\((1+e^{12\beta_c})^{-1}\)。这个常数用于下一节的有限支持传播，不是宏观混合率。

## 7. DPL16–18：从 singleton 真正补齐全部 finite DLR

对任意有限物理块 \(\Lambda\)，先 disintegrate 出 \(\lambda_\omega\)。将单点 DLR 对 outside-\(\Lambda\) cylinder 和 \(\Lambda\setminus\{i\}\) 模式指标测试，再用 monotone class，可在一个 outside-full set 上同时得到有限多个 \(i,s\) 的 DPL16。局部场不依赖被更新的 \(s_i\)，所以翻转前后用同一个分母。

不能先假定 \(\lambda_\omega\) 有 full support；作者没有这样做。从至少一个正概率模式开始，其 \((-i)\)-边缘为正，再乘另一个 sign 的严格正 Gibbs 条件概率，即知翻一个点后的模式也为正。有限 hypercube 连通，所以所有模式均正，概率比才有资格相除。

DPL16 随后给
\[
 \frac{\lambda_\omega(s^i)}{\lambda_\omega(s)}
 =e^{-2\beta_c s_i\sum_{j\sim i}(s\omega)_j}.
\]
这是原有限 Gibbs weight 的同一翻转比，因为每条 incident edge 在 exponent 中只出现一次。于是 \(\lambda_\omega/\gamma_\Lambda^{\mathrm{phys}}\) 沿每条 hypercube 边为常数，连通性和归一化识别整个概率向量。对任意有限 \(\Lambda\) 得到 DPL18，且有限子集可数，可取通常的共同 DLR 满集。

这个解析有限状态论证完整补上“singleton 条件式蕴含全部有限块 Gibbs 条件式”的缺口，没有借用一个未证明的 global Markov 性。未执行任何枚举程序；也没有从 hypercube 连通性推出随块增长的 mixing estimate。

## 8. DPL19 和临界唯一性的非循环终点

FE4 的外部输入是原三维最近邻临界 plus 磁化在每个固定格点趋零。它不是关于随机 \(2\beta_c\) 图的外部定理，也不含衰减率。DPL19 按其原范围使用。

原有限 ferromagnetic Gibbs kernels 对任意外 spins 都在 minus／plus 之间。先对有限局部 increasing tests 用 DLR，再放大盒子，得到所有原 Gibbs states 的极端态 sandwich，允许候选不平移不变。两极端态可以作全局单调耦合；在每个固定 \(z\) 的分歧概率是其均值差的一半。零场 flip 和 DPL19 使该值为零。对可数所有 \(z\) 取并集，两个极端态在耦合中处处相同，故全部原 Gibbs states 唯一并等于原 free state。

此时 DPL-A 才使 \(\widetilde\mu=\mu\)。物理编码是双射，所以 \(\widetilde\mu\) 的 membership 边缘仍是最初任意选的 \(\nu\)；\(\mu\) 的该边缘是 \(\rho\)，于是 \(\nu=\rho\)。DS28 已证明 \(\rho\) 满足同一 \(\Gamma\) 的 DLR，给存在性，故 DPL4 的集合等式完整成立。

这一步没有用典型隐藏图唯一性反向约束候选，也没有以“候选 lift 与 \(\mu\) 显然相同”作为前提。Lift 的物理 Gibbs 性先证，临界物理唯一性后用，逻辑无循环。

## 9. 强量词、异常域和 canonical 选择

本稿确实证明全部 \(\Gamma\)-DLR 概率法的唯一性，而非仅对满足 \(\nu\ll\rho\)、\(\nu(\mathcal G)=1\) 或某一 continuity 条件的子类。这一强量词的依据是 DPL7 与 plane 核 Gibbs 性均对每个确定域成立。任意候选质量起初可以放在 exceptional domains；只有完成 lift 并识别 \(\nu=\rho\) 后，实际典型集合的满概率性质才自动继承。

这不等于每个 deterministic hidden specification 都唯一。DS5 在非唯一图上选 canonical free Gibbs state 是合法且必要的；若在异常图上任意指定不满足 insertion compatibility 或 DLR 的 signs，本稿证明即不能使用。该选择并非被“几乎处处任意延拓不影响 \(\rho\)”所替代，因为此处要处理的正是尚未识别的 \(\nu\)。

DPL-A 的有限 insertion／DLR reconstruction 不使用临界率、H2、\(E_\Delta\)、Gaussian 分支、FK 无穷簇排除或 almost-quasilocal 模量。临界性仅在 DPL-B 的原状态唯一性终点以明确的 FE4 输入出现。主稿把有限正温 ferromagnetic 的结构证明与本次仅在指定临界模型声称的 corollary 分开，范围适当。

## 10. 来源与本审者实际读取边界

本审者已完整读取 DS 作者主稿及其完整独审，并实际读取其作者接受段。对 DPL 真正需要的 DS5–6、DS7–16 与 DS28，本文前面已经逐项核其具体逻辑，不用“有一张 PASS”替代这些前提。

- **CC**，[conditional-cumulant.md](conditional-cumulant.md)，blob **0f31bc91afb452a16bf23c863f7caef3dbb7d0ac**：既有完整阅读保留；此次直接读回完整 §2 的 CC5–7，核对单份物理映射、PP 一次、raw partition factors。有限 fold 与经典 Percus–Lebowitz 来源继续归旧稿。
- **FE**，[folded-boundary-exhaustion.md](folded-boundary-exhaustion.md)，blob **472d046e9bea742c81ca75decdf775766e6328f4**：本审者此前对该完整稿作过非贡献者审查；本次直接重读第一节、FE4 及其原始调用范围，不把此事当成 FE 的另一张票。
- **ADS**，arXiv:1311.1937v3：模型、finite-plus 定义和临界磁化 Theorem 1.2／Corollaries 1.4–1.5 的原文范围，是本审者016阶段已有的直接读取；本次不新增 ADS 全篇证明审查，也没有从其摘要导入新界。
- **IF**，实际通过 GitHub plugin 在 **daffe5c864d86f952614a616d006c610fd778533** 取得 [research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/work/information-flow.md](https://github.com/TheorySwampland/ising-model/blob/daffe5c864d86f952614a616d006c610fd778533/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/work/information-flow.md)，返回 blob **aa38b75deb4bfb22ef40f08631ab311bac009acb**，本次完整核对 §2。其原 \(\beta_c\) 任意 deterministic induced-subgraph／fixed-complement-sign uniqueness 比较是更强的既有物理输入；DPL-A 不需要该额外强范围，亦未包装为新增结论。
- **FSC**，[folded-sector-completion.md](folded-sector-completion.md)，blob **c5144a3e973a41a3ca59ea42ceac1e444940565d**：本审者此前完整读过并非贡献者审查。实际 \(\rho\) 的 sign product 是已付邻近结论；本次不借用其 FK completion 作为任意候选 \(\nu\) 的证明。
- **Peer CCS／CFK／D**：DPL 作者与 DS 审稿的具体读域和 prior 区别均已读到，作者没有将独立-replica／current prior 偷换为这里的 physical \(\rho\)。本审者对 CCS／CFK 的此前有界读域仍保持原范围；本轮没有新增 peer 全文证明审查，对 .3 D 的本轮了解来自这些记录，不冒称自己重新打开了该源。
- **LMV／FLR**：本轮没有新读原论文；LMV §3.1 的阅读来自作者明确记录，FLR 的术语核对来自 DS 独审的明确记录。DPL 自含所需有限重加权和 Gibbs reconstruction，不采用它们的未审 converse 定理、small-variation 条件或势表示结果。

空 indexed 搜索、目录失败和摘要不能证明优先权。本文不认证全仓或外部文献绝对新颖性；按具体对象、已证明假设和实际来源判断。经典 finite-insertion Gibbs reconstruction 与原临界唯一性均保留旧信用，新增的是对已定义同一 \(\Gamma\) 的完整 converse。

## 11. 结论的严格边界与保留费用

DPL4 不推出 everywhere quasilocality、绝对可和势、有限作用范围的 membership interaction、每个确定 q/t 域唯一或 site-induced components 有限。一个规范的全部相容概率法唯一性，与隐藏图逐域唯一性及规范的连续性是不同命题；本稿没有混称。

DS30 的增长块成本 \(2e^{24\beta_c|B|}\)、实际邻根个数、各根到外壳位置与原 plus 磁化均未改善。DPL 的局部正分母和 finite hypercube argument 同样不产生源尺度均匀速率。没有新的宏观条件方差 response floor、正第四 deficit、固定点幅度或临界指数估计。

原指定自由态的固定纯幂归一化、全实网格同一非 Gaussian 标度极限、全部要求的 Schwartz 混合矩、OS／聚类、分离点光滑函数与完整 Möbius／SCT 协变的联合目标仍 **OPEN**。本稿没有证明这个目标，也没有给出它不成立的否定定理。

## 12. 最终裁定与工作记录

对冻结作者 v1 **ec4e19d5d2bbce898edb353439e39aeea252e146** 给 **PASS，无必须修改的数学项**。该票覆盖 DPL1–19、全部未编号证明、模型／normalizer／conditioning 识别、任意候选 law 的强范围、关键已有输入和来源限制。每个 \(\Gamma\)-DLR law 经 canonical product lift 成为原物理 Gibbs state，再由原临界唯一性识别成实际 \(\rho\) 的完整链条闭合。

只新建本 review；不修改作者主文、handoff、DS 或更早冻结文件、其他 unit 或规则。没有运行数学程序、模拟、枚举、CAS、形式化证明器或旧 checker；只做解析审查、来源读取和文件字节身份计算。没有 commit、push、ref 更新或 Forum 发布。

本审者没有替作者预记接受，也没有替 root 预记019远端发布。作者应实际完整读取本审稿后，按确切冻结身份记录其接受或异议。

