# OC4-author-v1 完整非作者独立审阅

审阅日期：2026-10-12 UTC。审阅者：/root/review_current_occupation。
数学作者：/root/advance_current_occupation。工作单元：Ising 3.3.5。

## 1. 结论、对象与票的范围

**PASS；required 修正为零。** 本票覆盖冻结 OC4-author-v1 的 OF1–OF18、全部未编号证明、有限实验、边界、来源采用和结论范围。证明相对于明确列出的旧 current 接口和 Camia–Jiang–Newman（CJN）Theorem 1 的 k=2 耦合单调性成立；没有把该论文完整组合证明重新证明一遍的主张。

得到的有限结论确为
\[
 E_{Q_k}M_C^4\le
 188\,\frac{[(GD_q)^4F]_k}{F_k}\le188,
 \qquad F_k>0,\quad qF\le w.
\]
这里保留原完整非负线性 source、原 source-plus-vacuum 整数 current、原 union 根组件和未加权根；允许 \(q_k=0\)。这是本审阅者对 OC4 的 **一张新的完整非作者数学票**，不是采用核对，也不是把旧 OC3 票转移过来。

本审阅者没有参与 OC4 数学原稿形成，没有编辑其三件冻结对象。Root 的协调、原文接收、报告工作和未采用的裸三阶降常数猜想均不构成本票或数学前提。原 OC3 局部核算助手 /root/review_current_occupation/audit_oc3_coefficients 已结束，其任务只涉及旧 OC3 部分代数；它没有参与 OC4，不能计为本包局部票或完整票。本次没有 OC4 子审阅者，也没有数学程序。

审阅对象严格绑定如下。字节数是 UTF-8 文件实际字节，LF 是实际换行字节计数，git 是 Git blob 身份，不是提交号。

| 冻结对象 | bytes / LF | SHA-256 | Git blob |
|---|---:|---|---|
| original-current-occupation-fourth.md | 22041 / 498 | c284b01d21884a43b6a2935b1e57f5b5a6a76ac0634825639b7541c0c7e5b67d | f6dceea8925b61c2eddc155dbca7f2530fda40bf |
| original-current-occupation-fourth-source.json | 23421 / 598 | 7075318c3121db07f456319464ed95daecf7b3d8f43ced84f85cd8da9f081a01 | b7a9f92205bcc0811698726de97ade78ca50d665 |
| original-current-occupation-fourth-author-freeze.json | 3859 / 97 | 6173310821dad7afa32bdca9460f92ba75194932cb8c47ae1ca5cc0ee0aab104 | a9babab0bcf5a6017b4c8f48fef8cdf22c798a1c |

三者均无 CR 或 NUL。正文中“待冻结”“当前零票”等文字记录作者形成时的状态；实际作者冻结文件及本张新票单独给出后续状态。这些历史文字不是更改冻结正文的理由。

## 2. 实际阅读与来源边界

本次新读了 OC4 正文全部 498 LF（1–165、166–335、336–498），source 全部 598 LF，author-freeze 全部 97 LF，并核对三件之间的字节绑定。之后又以相同三个完整区间核读正文，核对本审稿的编号和原文措辞。

同一持续审阅会话中此前已经实际全文读过的旧输入，在当前开始时重新核对身份后准确复用。没有把“作者读过”“已有审票”“摘要里引用过”写成本人的新阅读全文。具体范围如下。

| 输入 | 本人的实际阅读及本次采用 |
|---|---|
| own AGENTS.md | 此持续会话开始时全文 31 LF；当前重新核身份并继续遵守。没有读取 AGENTS2。 |
| own input/problem.md | 此前全文 20 LF；当前重新核本地与 canonical+LF 身份，保留完整原题 OPEN。 |
| own work/root-pair-posterior-budget.md（RP） | 此前全文 267 LF，实际区间 1–140、141–267；当前复用已亲读的 RP8 全场恒等式及原 current 前提。 |
| own work/gram-component-second-moment.md（HM） | 此前全文 387 LF，实际区间 1–140、141–280、281–387；当前复用相关有限图、删除和 source 前提。 |
| own work/gram-deletion-covariance-fee.md（DC） | 此前全文 154 LF；当前复用明确的删除协方差及四阶接口。 |
| own input/batch38-source.json | 此前实际读 160–225 的 RP/HM/DC 来源定位；没有把该 275 LF 清单记为全文阅读。当前只核整个文件身份及所用绑定。 |
| OC3 main/source/author-freeze | 此前分别全文 460/307/62 LF，正文区间 1–165、166–330、331–460；当前复用本人已经独立重建的 OC7/RP8、OC9 固定匹配及原实验。 |
| 本人 OC3 review/evidence | 此前最终版本各全文 356/589 LF；当前核身份。此前的 OC3 PASS 是一张旧票，不是本包外加一张票。 |
| OC3 author-acceptance/evidence | 本次新读各全文 107/436 LF，并核对它们真实接收旧审稿和保护终验的范围。作者接收为零独审票。 |
| peer 3.3.9 WPT main/review/acceptance | 此前分别实际全文 440/132/78 LF，main 区间 1–160、161–320、321–440；当前逐件核身份并准确复用。没有新远端 peer 获取，也没有新 peer 独审票。 |
| own work/nonisolated-root-hessian-payment.md | 当前仅机械核其 26360 B / 471 LF 身份；未读其正文，不采用其数学。作者所述 170–188 优先级阅读不转记为本人阅读。 |

上述 own 指 /workspace/scratch/d781838df207/ising-model/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5。OC3、OC4 和 peer 缓存位于同工作区 occupation_research。所有完整路径、bytes/LF/SHA/git 及本次开始和终验身份逐件写入配套 review-original-current-occupation-fourth-evidence.json。

RP/HM/DC 的本地副本各比 source 指定 canonical 文件多一个结尾 LF，而不是修改数学内容。本人重新按删除恰好一个末尾 LF 核对：

| 对象 | local bytes / LF | canonical bytes / LF | canonical SHA-256 | canonical Git blob |
|---|---:|---:|---|---|
| RP | 15924 / 267 | 15923 / 266 | 58a07c1d99e17b5ab0afa396c79b827fa08987cefa3ac94c9b82f77ca62c5bcf | 016dbf0d0bddadbda6910aa0f24852657732f497 |
| HM | 22821 / 387 | 22820 / 386 | 235f38c338d7d2c5541ec207c3c319a1dca5421d1fc7835a31ff3f3a9e5db5fa | e49e6d0194262ef4b723a353cd68af2b90aeeeb9 |
| DC | 9802 / 154 | 9801 / 153 | e11771d63b5d502a4e991028a33268e1ad06250091d52770a6f098c48e4891fb | bc23af8ab7624d2dcd305065830ca404554a6f73 |
| problem.md | 2305 / 20 | 2304 / 19 | 31ea07693014d989d8c1ad32ee69fce36a0a9407e9978ec1e393ff2d59848a4b | a7f72f81c2525372171d0ae3b6470d77a32bf8c6 |

RP/HM/DC 的 canonical 提交为 66db65ab170ca7b90a0975f4200100c215edb10d，路径由所读 batch38-source 定位。本票核读所用接口的完整载体并重新核数学适用条件；它没有重新审阅其所有更早 NW/NL/GM 祖先，也不重新签发那些祖先的票。

WPT 三件的固定来源是 TheorySwampland/ising-model，pin 4df1a13a71a6d8f7d496d51d2186f4be167560b3，单元 3.3.9 的 work/weighted-current-path-threshold 及其 review、acceptance；三个 blob 分别为 7a86ec21b99b3ad9908685f18a752106fcceb916、97467949f68098a05b26b06f9c111551e3747f9a、0459279a3f6d0b7cbe42a0325540608ba86d5f3e。当前采用是既有全文阅读的同身份复用，只用于第四矩下界 24 与范围；没有将其 ALB/DG/CR/current-overlap/ADC 祖先或程序一并宣布核毕。

本次另外实际打开了 [CJN 官方 arXiv v2 原文](https://arxiv.org/html/2207.12247v2)：核读模型、Theorem 1 和重复参数范围（渲染行 41–70），以及第四节的重复自旋讨论、Lemma 8/9 和 reduction（629–714）。两个实际工具输出分别覆盖 0–189 与 575–768。本人不声称完整重核其第二、三节组合证明、原 Sylvester 文献、一般自旋扩展或 k≥3 耦合结论。作为外部定理，仅采用同一有限零场 pair ferro 模型的 k=2；下文把所需重复自旋恒等式重新从平方恒等式手工推出。

## 3. OF1–OF7：实验不变、旧接口适用、链支付闭合

有限图、自由边界、零场、有限非负 pair couplings 符合所有采用接口。\(X=\sum_xw_x\sigma_x\) 中每个 \(w_x\ge0\)，\(F=Gw\) 是完整原 source 的响应，不作 source 标准化或删权。观测率条件是逐坐标 \(q_iF_i\le w_i\)；对有正 source 的 coupling 连通块，\(F_i>0\)。该条件与后面保留的 \(Q_k\) 同时使用，没有换实验。

OF4 的 \(Z_U=2^{-|U|}\sum_{\sigma_U}\exp(\cdots)\) 与 \(Z_\varnothing=1\) 保持 current 归一化。\(W_{xk}(C)\) 累加的是 source 集 \(\{x\}\triangle\{k\}\) 与真空 current 的全部非负整数 multiplicities，union 由所有正 multiplicities 决定，正偶数边也存在。\(x=k\) 仅使奇偶 source 集为空，并不取消标记根；特别是 \(W_{kk}(\{k\})=1\)。因此
\[
 Q_k(C)=\frac{a_C^2}{F_k}\sum_xw_xW_{xk}(C)
\]
确为原 source 通道混合。与本次证明有关的重复根、源与导数参数，不得解释为换成 vacvac、FK、Bernoulli 或奇支持簇。

正权组件 \(C\) 留在根的正 coupling 块中。其外若某整块 source 权全为零，则那一块 \(F=0\)；Hamiltonian 的块分解使删 \(C\) 前后该块的响应、均值和 connected cumulants 相同，跨独立块的 connected cumulant 为零。它不会向 \(B,d,M\) 或根—源收缩引入额外贡献，其任意非负率无需强行限制。\(F_k=0\) 时不形成归一化通道；\(F_k>0,q_k=0\) 则保留合法的未加权 \(\sigma_k\)，后续没有除以 \(\sqrt{q_k}\)。

令 \(h_i=\sqrt{q_i}z_i\)。零延拓删除的 \(T\) 与原 \(A\) 满足 \(B=A-T\) 对称且逐项非负，并有 \(B_{ii}=q_i1_{\{i\in C\}}\)，故 \(\operatorname{tr}B=M_C\)。这些是逐项和对角事实，不是 \(B\succeq0\)。

本人在旧 OC3 独审中已对完整 RP8 从其原 current/covariance 前提逐步重建。当前使用的正是该全实场恒等式
\[
 F_kE_{Q_k}\{R_C(h)^2[M_C-\|d_C(h)\|^2]\}
 =\sum_i\operatorname{Cov}_h(\sigma_k,s_i)
        \operatorname{Cov}_h(X,s_i)=S_k(h).
\]
其中左边 \(F_k,Q_k,q\) 均保持零场原数据，只让 \(R_C,d_C\) 随场变化。有限个 \(C\) 允许任意本次有限阶导数穿过期望。不存在观测时间展开、posterior 替换或以高阶费为已付的循环。\(L_C(h)\) 无须对所有非零场逐点非负；OF12 只需要其零场 jet 的逐项符号。

OF6 的已付四场 current 恒等式对每一种指定匹配给出
\[
 {\cal U}_4(a,b,c,d)
 =2G_{ab}E_{Q_{ab}}[G_{cd}-\widetilde G^{\Lambda\setminus C}_{cd}]
 \le2G_{ab}G_{cd}.
\]
所有重复物理参数仍是独立的 argument occurrences，\(G_{ab}=0\) 的情形按未归一化恒等式处理，不能先除零再声明成立。一个参数为 \(X\) 时按 \(w_x\ge0\) 的线性展开保留不等式方向。这是后面每个四点 factor 的唯一匹配支付，没有任意六点版。

最后 \(D_qF\le w\) 和 \(G\ge0\) 直接给出
\[
 (GD_q)F\le F,\qquad (GD_q)^nF\le F.
\]
迭代用同一个非负算子，任意源外零块不影响逐坐标比较。\(H_{n,k}\le F_k\) 不依赖全矩阵谱范数、观测个数或根 rate 的正性。OF1–OF7 及相关未编号支持论证通过。

## 4. OF8–OF10：恰好需要的删除比较与重复 reduction

### 4.1 CJN 的符号与删除动作

CJN Theorem 1 在本模型给出 k=2 的 \(-\kappa_4\) 随每个非负 pair coupling 单调不减。若所有参数都在 \(\Lambda\setminus C\)，逐条把接触 \(C\) 的 coupling 降到零；剩余参数的边缘分布恰为诱导补图模型，所以
\[
 D_C^{(4)}={\cal U}_4^\Lambda-
 \widetilde{\cal U}_4^{\Lambda\setminus C}\ge0.
\]
若有参数位于 \(C\)，补图采用零延拓，带该零 observable 的 cumulant 为零，直接用全图 \({\cal U}_4\ge0\)。权重 \(\sqrt q\) 都非负，不改变符号。

不应借用“所有重复参数的 Ursell 在全零 coupling 时为零”这一断言：一个独立自旋的四阶 cumulant 已是 \(-2\)。正文没有使用该断言。对重复参数还可直接用下一节 r=2 的恒等式和协方差删除比较重证 OF8，因此新增 CJN 输入实际只在四个不同自旋的情形必要。该采用不增加图、\(w,q\) 或 current 的限制，也不是首次在本单元采用 k=2 的优先级主张。

### 4.2 OF9 的带标签推导

为每个 argument occurrence 引入独立形式场，哪怕最终对应同一物理自旋。若 \(s_t=\sqrt{q_t}\sigma_t\)，令 \(K\) 为相应 log partition function，则
\[
 K_{tt}=q_t-K_t^2.
\]
施加其余 \(2r-2\) 个带标签导数，\(r\ge2\) 使常数导数消失；零场 spin flip 使 \(K_{t,I}(0)\) 仅在 \(|I|\) 为奇数时可能非零。因此
\[
 \kappa_{2r}(Y_1,\ldots,Y_{2r-2},s_t,s_t)
 =-\sum_{|I|\text{ odd}}
 \kappa_{|I|+1}(Y_I,s_t)
 \kappa_{2r-1-|I|}(Y_{I^c},s_t).
\]
置 \({\cal U}_{2a}=(-1)^{a-1}\kappa_{2a}\)，右边两因子的符号乘积是 \((-1)^{r-2}\)，连同前导负号恰抵消左边的 \((-1)^{r-1}\)，得到 OF9 的全正代数系数。这是恒等式，尚未宣称所有出现的高阶 \({\cal U}\) 非负。

\(q_t=0\) 时每个含 \(s_t\) 的项都为零，不需要除以 rate。在补图若 \(t\) 被删，observable 为零，平方常数也为零；同样的高阶导数恒等式仍为零等式。其他重复物理参数、未加权根、非负线性 source 都可通过独立形式场再按原线性 observable 取值处理。

r=2 的奇子集只有两个，故
\[
 {\cal U}_4(Y_1,Y_2,s_t,s_t)
 =2\,\operatorname{Cov}(Y_1,s_t)\operatorname{Cov}(Y_2,s_t).
\]
r=3 的奇子集大小是 1 或 3，各四个，总计八个 \({\cal U}_2{\cal U}_4\) 产品。协方差和 \({\cal U}_4\) 均非负，且从补图到全图逐项增加，所以任意带重复自旋的六阶 cumulant 都满足
\[
 D_C^{(6)}=\kappa_6^\Lambda-
 \widetilde\kappa_6^{\Lambda\setminus C}\ge0.
\]
若任一 pin 删除，补图项为零，全图正性仍由八项恒等式给出。OF10 的范围严格是“包含重复自旋”；没有借用 CJN k=3、一般六阶删除比较或 all-order cumulant sign。

## 5. OF11–OF12：完整六标签下界核算

由 \(\phi=\log Z_{\Lambda\setminus C}-\log Z_\Lambda-\log a_C\) 与 \(d=-\nabla\phi\)，直接得到
\[
 \phi^{(2)}=-B,\quad\phi^{(4)}=D^{(4)},\quad
 \phi^{(6)}=-D^{(6)},\qquad
 d^{(1)}=B,\quad d^{(3)}=-D^{(4)},\quad d^{(5)}=D^{(6)}.
\]
奇阶 \(\phi\) 与偶阶 \(d\) 在零场为零。这里六阶 tensor 的符号只会在下文保证重复的 slots 上使用。

固定六个不同的形式发生位置
\[
 \mathcal I=(i_1,i_2,j_1,j_2,\ell_1,\ell_2),
\]
其物理赋值为 \(i,i,j,j,\ell,\ell\)。所有 Leibniz 和集合分拆均先在这六个位置上数；即使 \(i=j=\ell\)，也保留六个位置。

对 \(H=e^{2\phi}\)，零场指数导数是所有集合分拆的 \(\prod_{\beta}(2\phi_\beta)\)。需要的分拆全部如下。

| 导数阶 | 偶块型 | 带标签分拆数 | 每项符号 |
|---:|---|---:|---|
| 2 | 2 | 1 | 负 |
| 4 | 4；2+2 | 1；3 | 正；正 |
| 6 | 6；4+2；2+2+2 | 1；15；15 | 负；负；负 |

六块项用全部 \(\mathcal I\)，一定带有重复，故其 \(D^{(6)}\ge0\) 合法；四块项由 OF8 覆盖。具体乘子为六块的 \(2\phi^{(6)}\)、4+2 的 \(4\phi^{(4)}\phi^{(2)}\)、三个二块的 \(8\prod\phi^{(2)}\)。没有把分拆系数省略成无权的泛称。

对 \(L=M-\sum_ud_u^2\)，非零项将导数分给两个有序 \(d_u\) 因子，全部情况为：

| 导数阶 | 两个 \(d\) 的阶数 | 带标签分配数 | 含 \(L\) 前导负号后的每项符号 |
|---:|---|---:|---|
| 2 | 1+1 | 2 | 负 |
| 4 | 1+3；3+1 | 4；4 | 正；正 |
| 6 | 1+5；5+1；3+3 | 6；6；20 | 负；负；负 |

任意五阶 \(d_u\) 接受 \(\mathcal I\) 中五个位置，再带 observable \(s_u\)。五个位置只有 \(i,j,\ell\) 三种形式导数标签，必有一对重复；因此 OF10 的六点删除符号适用，无需 \(u\) 与其他 pin 相同。两个三阶 \(d_u\) 均由 OF8 覆盖。\(u\) 的求和只加非负项。

在六阶 \(HL\) Leibniz 展开中，非零阶数配对仅为
\[
 (H^{(6)},L^{(0)}),\quad(H^{(4)},L^{(2)}),\quad
 (H^{(2)},L^{(4)}),\quad(H^{(0)},L^{(6)}),
\]
各有 \(1,15,15,1\) 种选位。\(L^{(0)}=M\ge0\)；上述表格证明每一个总乘积均非正，故前导负号后的每一个带标签项非负。

现在只留 \(L^{(0)}\) 与指数展开中的一个指定分拆
\[
 \{i_1,i_2\},\quad\{j_1,j_2\},\quad\{\ell_1,\ell_2\}.
\]
它给出 \(8M B_{ii}B_{jj}B_{\ell\ell}\)。指定分拆在所有物理参数相同的情况下仍仅选一次；其余十四个三对分拆和其他型均是可以舍去的非负项。对有序 \(i,j,\ell\) 求和直接得
\[
 -\Delta^3(H_CL_C)(0)\ge
 8M_C\Big(\sum_iB_{ii}\Big)^3=8M_C^4.
\]
无额外 \(3!\) 或 \(1/6\)，没有把不同物理取值计数当作形式发生位置计数。OF11–OF12 的每一种非零分拆已被覆盖；证明没有 current FKG/BK、PSD 删除序、坐标高阶凹性或 all-mark curvature 前提。

## 6. OF13：Euler trail 如何给出一条已付根—源链

形式 incidence multigraph 的 root 和 source 各 degree one；每个内部求和变量 degree two，并只携带自己的一份 \(q_v\)；factor 的度为 2 或 4。平行 incidence 边允许存在，同一个变量的两个发生位置也可接在同一个 factor 上。

有限连通图恰有 root 和 source 两个奇度顶点，故存在从 root 到 source 的 Euler trail。沿这条 trail，在每个 factor 的每次访问中把进入与离开半边配成一对。二度 factor 的配对唯一；四度 factor 被访问两次，恰产生一个合法的 perfect matching。OF6 对这一个 matching 成立，每个四度 factor 支付因子 2。

该配对不是逐 factor 随意选的。代换后从根跟随配对恰好沿同一 Euler trail 消耗所有原 incidence 边；因此没有尚未经过的游离环。每个内部 variable 度为 2，恰在该链出现一次。缩去 factor 后得到含所有 \(n\) 个内部形式变量的一条根—源链，其完全收缩为
\[
 \sum_{v_1,\ldots,v_n}q_{v_1}\cdots q_{v_n}
 G_{kv_1}G_{v_1v_2}\cdots G_{v_{n-1}v_n}F_{v_n}
 =H_{n,k}.
\]
形式变量的不同顺序只是这些完整求和 dummy labels 的置换。\(n=0\) 时就是根与完整 source 的 covariance \(F_k\)。

Euler trail 和四阶 matching 在任何物理赋值之前固定。因此 \(v_a=v_b\)、根与某内部点物理重合、source 恰在根或某内部点有权，都不会合并形式顶点、丢失一份 \(q\) 或改变边的发生次数。源 \(X\) 始终是唯一的外部线性 observable，不能转成额外内部和。各物理赋值按原集合完整求和，含 \(G=0\) 与 \(q=0\) 的零项。

由此逐项得到 \({\cal N}_k\le2^rH_{n,k}\)。多重 incidence、重复物理参数、source 线性均不破坏论证。若随意独立地挑局部 matching，的确可能生出游离 trace；正文选择的全图 Euler construction 正是排除此缺口的有效理由。OF13 通过，且仅对二阶与四阶 factor 陈述。

## 7. OF14：32 项如何准确变为 192+280 项

现在用物理场，
\[
 S_k(h)=\sum_mq_m\,\operatorname{Cov}_h(\sigma_k,\sigma_m)
                       \operatorname{Cov}_h(X,\sigma_m),\qquad
 \Delta=\sum_iq_i\partial_{h_i}^2.
\]
三个 Laplacian 后有 \(m,i,j,\ell\) 四个不同的形式内部变量，各带一份原 \(q\)，每个都有两次 argument occurrence；root 和完整 source 各只出现一次。

分六个带标签导数位置给原来的两个 covariance。零场只有每边偶数次导数存活，两个 cumulant 的 size 和 multiplicity 为：

| size | 导数位置选择数 |
|---|---:|
| 2+8 | 1 |
| 4+6 | \(\binom62=15\) |
| 6+4 | \(\binom64=15\) |
| 8+2 | 1 |

共 \(1+15+15+1=32\) 个原带标签项。两个偶阶 cumulant 转为 \({\cal U}\) 时总符号是负，因为总共增加的半阶数为 3；正好由 \(-\Delta^3S_k\) 的前导负号消掉。原 incidence 图的两个 factor 通过 \(m\) 相连。

**混合项。** 六点 factor 拿到四个导数发生位置，而导数形式标签只有 \(i,j,\ell\)，必有一对完整的形式重复。用 OF9 的 r=3 将它精确拆成八个 \({\cal U}_2{\cal U}_4\) 产品；原来另一边 \({\cal U}_4\) 保留。因此每个混合项给八个含两个四点 factor 的网络，共 \(30\cdot8=240\) 个。

**纯项。** 八点 factor 含三个完整的指定导数对。先固定其中一个对作 r=4 reduction；余下六个发生位置是两个原端点和另外两个完整导数对。奇子集大小 1、3、5 的数目分别是 6、20、6。因此有 12 个 \(2+6\) 或 \(6+2\) 拆法，和 20 个 \(4+4\) 拆法。前者的六点子块由余下六个位置中的五个加分裂标签组成：删去一个位置不可能同时破坏那两个完整导数对，故该子块仍有形式重复，可再拆成八个 \({\cal U}_2{\cal U}_4\)。

一个纯项因此精确给出 \(12\cdot8=96\) 个含一个四点 factor 的网络和 20 个含两个四点 factor 的网络。两个纯项合计 192 个含一个，40 个含两个。加混合项后：
\[
 \#(r=1)=192,\qquad \#(r=2)=40+240=280,\qquad
 192+280=472.
\]

每一次 reduction 都在原 factor 的两个重复半边上操作：以同一个内部 variable 将两个子 factor 相连，一个重复发生位置交给每个子 factor，其余发生位置按子集分配。原来的一份 \(q_t\) 保持一份，内部 degree 仍为 2。把一个 factor 换成由该 variable 连通的两个 factor 保留全图连通；没有复制或新增求和变量。选择重复对仅依据形式标签，而非依赖后来的物理碰撞。root 和 source 仍各 degree one。

所以 472 个网络都满足 OF13，且每个 \(n=4\)。含一个四点 factor 的网络另外有三个 covariance，含两个的另外有一个 covariance；两类都共有十个半边，与两个外部 degree one 和四个内部 degree two 一致。最后逐项支付：
\[
 0\le-\Delta^3S_k(0)
 \le(192\cdot2+280\cdot4)H_{4,k}
 =1504H_{4,k}.
\]
没有需要随后另付的 \(\operatorname{tr}(A^r)\)、source norm、体积或 observation count。这里确立各最终项非负来自它们被精确化为 \({\cal U}_2,{\cal U}_4\) 产品，并未提前假设一般 \({\cal U}_6,{\cal U}_8\) 的符号。

### 单自旋系数检查

本人另行手工核算了正文的标量检查。令 \(u(h)=\operatorname{sech}^2h\)，由 \(u''=4u-6u^2\) 及偶性可得
\[
 u(0)=1,\quad u''(0)=-2,\quad u^{(4)}(0)=16,\quad
 u^{(6)}(0)=-272.
\]
Leibniz 系数给出
\[
 (u^2)^{(6)}(0)=2(-272)+
 \bigl[\tbinom62+\tbinom64\bigr](-2)(16)=-1504.
\]
当所有参数赋给同一个无偏自旋时 \({\cal U}_2=1,{\cal U}_4=2\)，上述整数与 472 项的权重完全一致。这只是精确恒等式的系数交叉检查，不承担对其他模型的随机比较，也不证明 \(188\) 最优。没有执行符号程序、枚举或模拟。

## 8. OF2、OF3、OF15–OF16：组合、尾部和下常数

OF5 的三次负 Laplacian 与上述两个方向结合为
\[
 8F_kE_{Q_k}M_C^4
 \le F_kE_{Q_k}[-\Delta^3(H_CL_C)(0)]
 =-\Delta^3S_k(0)
 \le1504H_{4,k}\le1504F_k.
\]
所有被舍去的 component 项已在第 5 节逐项证明非负；上界的 chain 已由原适应条件支付。只除 \(8F_k>0\)，得到 \(1504/8=188\)，含 \(q_k=0\) 的根直接有效。因此 OF2、OF3、OF15 同时成立，不需要已付 Hamiltonian 高阶 chain、OC3 的常数 10 或 root 的三阶降 6 猜想。

Markov 与逐点 \(M^p1_{\{M>L\}}\le L^{p-4}M^4\) 给出 OF16：
\[
 Q_k(M_C\ge L)\le188L^{-4},\qquad
 E_{Q_k}[M_C^p1_{\{M_C>L\}}]\le188L^{p-4}
 \quad(L>0,\ 0<p<4).
\]
因此新增 cubic mass 的一致可积性，尾界为 \(188/L\)。该结论不含第四次方本身的一致可积性；\(p=4\) 时右边不趋零。也不能仅凭这个固定四阶矩界推得正参数指数矩。

同身份 WPT 的原完整 source 有限 path 家族属于当前模型类并取原适应率；其被完整核读的一般固定 \(p\) 矩极限及对应一致可积性在 \(p=4\) 给出 \(E M_C^4\to\Gamma(5)=24\)。本次不以三阶极限硬推四阶收敛，也不只从弱收敛跳到矩收敛。因而若 \(C_4^*\) 表示整个当前有限类的最优裸四阶常数，则
\[
 24\le C_4^*\le188.
\]
下界只用 WPT 的特定家族；上界从 OF5、CJN k=2、重复 reduction 与固定四点匹配独立推出。正文不宣称常数最优，单自旋也没有给出裸四阶 \(188\) 的 sharpness。WPT 原先的作者、审阅、接受及优先级范围保持原样，本票不是新 peer 票。

## 9. OF17–OF18：下一阶缺口确实被保留

下一次 Laplacian 在 source 侧出现 6+6 split 时，可以将四个导数形式标签各一个发生位置放入每个 factor，得到
\[
 {\cal U}_6(\sigma_k,\sigma_m,\sigma_i,\sigma_j,\sigma_\ell,\sigma_t)
 {\cal U}_6(X,\sigma_m,\sigma_i,\sigma_j,\sigma_\ell,\sigma_t),
\]
其权为 \(q_mq_iq_jq_\ell q_t\)。每个六点块都可以具有六个不同的形式参数；OF9 没有可保证的重复自旋对。OF13 只允许度 2、4 的 factor，不能直接用于此度 6 网络。OF17 是实际留下的进一步收缩，不是第五阶矩已闭合或所有更高阶都可同法处理的暗示。

本人直接复算 OF18。两自旋相关 \(G_{ab}=u\in(0,1)\) 的归一化 log mgf 是
\[
 \log\cosh h_a+\log\cosh h_b+
 \log(1+u\tanh h_a\tanh h_b).
\]
前两项无 \(h_a^3h_b^3\) 混合系数；最后一项一次幂给 \(u/9\)，三次幂给 \(u^3/3\)，二次幂因奇偶性不贡献，四次及以上次数过高。乘 \((3!)^2=36\) 得
\[
 \kappa_6(a,a,a,b,b,b)=4u+12u^3.
\]
把每个 a occurrence 都与一个 b occurrence 匹配时 covariance 产品为 \(u^3\)，比值为 \(4/u^2+12\to\infty\)。故“任意指定六阶 matching 都能用一个普适倍数支付”确为假命题。这个例子不否定某种不同的联合六点网络估计，也不否定小正指数预算目标；正文准确保留这一区分。

原 Gram 后验的 inverse Gram 因子、共享输出密度分母、移动 Hessian/score、正时间预算和相应更高阶费用均未被裸 \(Q_k\) 四阶矩自动支付。没有 factorial 全矩递归。WPT 在 \(\lambda\ge1\) 的阻碍范围保留，一般 \(0<\lambda<1\) 指数上预算仍 OPEN。

完整原题不仅是一个有限矩估计：三维临界最近邻自由零场模型需要同一个 \(\Delta\in(1/2,1)\) 和 \(c>0\)、所有实 \(a\downarrow0\) 的完整 \(\mathcal S'\) 律与 mixed Schwartz 矩、OS/欧氏/反射正性/聚类、非高斯性、分离点光滑 n 点函数、归一化二点函数以及包含特殊共形变换的全部适用 Möbius 协变。本包没有关闭这些条件，原完整目标维持 **OPEN**。

## 10. 覆盖核对、优先级与最终交接纪律

| 原文范围 | 本次独立核对内容 | 结论 |
|---|---|---|
| OF1、OF4 及全部实验段落 | 完整 source、原整数 current、正偶数 union、重复根、coupling 块、零 rate 和 \(F_k>0\) | 通过 |
| OF5–OF7 及全场/源线性说明 | 旧 RP8 条件、固定四阶匹配、零相关未归一化、\(GD_qF\le F\) 迭代 | 通过 |
| OF8–OF10 及外部输入段落 | CJN k=2 删除符号、零延拓、重复 spin-square reduction、只对重复六点用删除正性 | 通过 |
| OF11–OF12 及无编号下界 | 每种 H/L 分拆、六标签位置、第五阶 \(d\) 的重复保证、恰留 \(8M^4\) | 通过 |
| OF13 及 Euler 证明 | incidence 多重边、全图选择 matching、无游离环、每个内部 label 恰一份 \(q\)、完整根—源链 | 通过 |
| OF14、32/472 表及单自旋检查 | 1/15/15/1、12/20/8、192/280、每次 reduction 保连通、1504 | 通过 |
| OF2、OF3、OF15–OF16 及 WPT 段落 | \(188\) 的除法、\(p<4\) UI、第四 UI 未获、下常数 24 与非最优性 | 通过 |
| OF17–OF18 及 OPEN 段落 | 双六阶尚未付、两自旋反例、不扩张到一般 matching 或指数闭合 | 通过 |
| 形成、来源与验证段落 | 作者/审者分工、旧票不转记、有限本地优先级措辞、手算与程序边界 | 通过 |

本票没有重新执行作者的本地优先级搜索，亦未独立全文读 nonisolated-root-hessian-payment；因此只接受正文把该叙述限制为作者实际检索范围的记录，不将其升级为本人的穷尽检索或文献首创证明。经典重复自旋恒等式、旧 current 接口、HM/DC 删除比较和 WPT 家族各保留原贡献范围。OC4 当前被核准的是本文给出的连通网络支付和由此得到的裸四阶预算。

本审阅只新增本文件和配套证据。全部旧对象、三件 OC4 作者冻结件、peer 缓存、其他 unit、导航及远端保持只读。行政核查使用 uv run Python，仅处理读取、SHA-256、Git blob、bytes/LF、JSON 和 canonical+LF；没有数学代码、扫描、模拟、图枚举或旧测试复跑。

交接证据记录本审稿最终版本的本人完整无截断读回、证据全文读回，以及全部 20 个被保护本地输入与初验逐字身份一致的最终机械核验。审稿本身的最终 bytes/LF/SHA/git 由配套证据绑定，证据自身身份由最终交接消息给出，避免文件自含摘要的循环。

**最终判定：PASS；一张新 OC4 完整非作者票；required 修正无；原完整问题和明列未付项保持 OPEN。** 后续作者真实全文接收及报告采用是另行记录的零票流程，不改变本票已经完成的范围。
