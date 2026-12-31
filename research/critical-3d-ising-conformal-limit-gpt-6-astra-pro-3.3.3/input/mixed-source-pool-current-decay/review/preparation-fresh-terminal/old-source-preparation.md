# Fresh terminal scalar 与原方差损失：独立旧来源准备

准备者：/root/main_frontier_audit。任务开始于 QAC/ACM 两份完整非作者审查均已冻结之后。本包是候选前的旧来源理解、范围核对和去重记录，不是任何新候选的审稿。至本准备冻结，尚未收到后继候选正文、公式或证明。

## 1. 结论先行：广义 fresh-transfer 问题已有明确旧结论

**若问题只是“原方差损失小，能否在已有法则和选择条件下控制 fresh 终端标量的分布”，答案已经是肯定的。** QVL22–23 给 proper-Q 下有限查询视界的 fresh 标量/有限向量 Wasserstein 控制与有界历史测试去相关；CD16–18 把同一源适配耦合用于原 P 的真实完成密度，控制全普通终端图；NPF13 进一步已在任意有界完整记录投影密度下支付全池非线性预测和原 target terminal test。不能把这些现成结论重新写成未有的新发现。

这些结论同时有精确边界：它们比较的是**先选择当前记录，再采样真正 free spin 的 fresh 核**。它们没有把 CFK/NFK/SSG 中已经受原 sourced currents 和完整记录选择影响的物理自旋，识别为 fresh 终端样本。也没有把 GAS/CCL 尚未支付的原历史加权占用，变成 CD 所需的全记录密度上界或额外方差损失预算。

建议后继工作先指出一个旧 QVL/CD/NPF 未涵盖的准确接口；如果仅重述上述分布控制，则应引用或直接应用旧文，不另造主稿。任何具体新组合仍需收到完整冻结文本后单独审查。本准备不预记其结论。

## 2. 固定身份、实际读取与去重

本轮全部新远端读取固定于 TheorySwampland/ising-model 的提交：

- commit：b10f7eb58c63387bfd38798ed2ff0c23eda58f5f。
- 实际 commit.tree：0ffb45af9cd20895f26dff0f9ce89966596cdf64。
- 实际 parent：c569c9be9f3bc4d91d090e2330c051cc07d61faa。
- research tree：de1abebfee24fbdb977c71372f31ef5809eb3f25。
- own 3.3.3 tree：e077b2ddda255f3d44ed0729b75aa67a2764bb30，递归 10,517 条，未截断。
- peer 3.3.4 tree：8b8e7f74cb84faddbcd56d9e299a271382fc83df，递归 1,068 条，未截断。
- peer 3.3.6 tree：dc8d4b617f82f2d5eea9dd7c705aeaa4b5ba2d9e，递归 479 条，未截断。
- plain gpt-6-astra-pro tree：cbdecbfe2112e42e8240c3dcc93db390d21537d4，递归 1,455 条，未截断。

先实际重新读取根 AGENTS.md 全文，仍为 blob 0f0b092d419aeb62b1cccce22a8c66929b38e05a。没有读取 AGENTS2 或 Forum 正文。树中看到这些名称不等于读取正文。

### 本轮八篇指定正文与完整审稿

下表每一篇都完整逐段读完。正文中的全部编号式与未编号说明均已读；没有用 ENTRY 摘要或 PASS 标签代替正文。本准备核对其展示的推导及精确祖先合同，不制造新的祖先审稿票。

| 来源 | 实际完整 LF | 固定 Git blob |
|---|---:|---|
| [QVL 主文](source-copies/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/proper-q-ordinary-variance-loss-and-fresh-spin-transfer.md) | 283 | 92af75752b294649c1f3054d5feccca2a93c0e18 |
| [QVL 完整 review](source-copies/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/review-proper-q-ordinary-variance-loss-and-fresh-spin-transfer.md) | 124 | c415b983e0ea8c2d0ed2e74e1c2ab47b619851ac |
| [CD-v2 主文](source-copies/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/capped-original-completion-and-terminal-variance.md) | 209 | 2571f1fd42ba0e35835edc1f96a17e1487b91c5d |
| [CD 完整 review](source-copies/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/review-capped-original-completion-and-terminal-variance.md) | 87 | cd85b100634c7d3da64d4bbf90bf03ea2cd4c2da |
| [GAS 主文](source-copies/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/physical-generator-anchored-split-budget.md) | 204 | c9d1c393da40b50911eb523850aae8618900f272 |
| [GAS 完整 review](source-copies/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/review-physical-generator-anchored-split-budget.md) | 79 | 6e0f42ffa920d4a10586856543b4a6a9496ca770 |
| [CCL 主文](source-copies/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/critical-cell-kernel-and-physical-capacity-load.md) | 205 | 8d5d90569fb2a0de22d7379205dd96e6af46a606 |
| [CCL 完整 review](source-copies/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/review-critical-cell-kernel-and-physical-capacity-load.md) | 120 | ac78ae5a2c87fcdc7081c2a8eb1dff63fde3f26d |

八篇共 1,311 LF。CD 两篇与本人先前固定 10ca 准备中完整读过的两篇逐字相同；本轮是新固定 GET 加完整重读，不能伪称第一次见到其证明。另本轮完整重读本人已读的 NPF 主文 136 LF，因此本轮完整数学正文/审稿阅读为九篇、1,447 LF；这不把下面保留复用的全部旧 LF 再计作新阅读。

Peer334 ENTRY 完整获取并保存，实际仅阅读 LF3、LF5 定位当前 GAS/CCL 与明确 unpaid 边界，其余 179 LF不宣称本轮完整阅读。它不是证明来源。新远端 GET 共 17 次：10 次固定正文获取（含 AGENTS 和 ENTRY）、1 次 commit 元数据、6 次 tree 元数据；0 失败、0 重试。19 件本人先前完整读过的源只是本地原字节复用与新树叶身份核对，不记作新远端 GET。

## 3. QVL：proper Q 的方差损失已经给出 fresh 分布控制

### 3.1 三种法则不能合并

原始正源为 \(w\)，\(X=\sum w_z\sigma_z\)，\(V=EX^2\)，\(\delta=(3V^2-EX^4)/(2V^2)\)，\(c=3-2\delta\in[1,3]\)。三个原始构造是：

| 法则 | 物理 marks 与 currents | 本稿用途 |
|---|---|---|
| \(\mu\) | 一对原 ordered pair prior，sources \((ab,\varnothing)\) | 单生成根及原普通完成 |
| \(P_{\rm phys}\) | 两个独立原 pair prior，sources \((ab,xy)\) | 有限图物理并根恒等式 |
| proper \(Q\) | 四 marks 权重 \(w_aw_bw_xw_y g(abxy)/(cV^2)\)，sources \((abxy,\varnothing)\) | 本稿实际 nominal 查询预算 |

\(cQ\) 是质量 \(c\) 的有限测度；它不是 \(\mu\)，也不是 \(P_{\rm phys}\)。四个物理出现始终保留，只有源边界取对称差。所有相同标签、singleton roots、零剩余源与不连通余图分支均按原稿处理。

### 3.2 精确有限图来源与可用的无限图上界

QVL7 的三 pairing allocation 恒等式在固定 total integer current、求和颜色分配后成立。每个可行边界的 affine fibre 数相同；同根时三 pairing 可行，分成两组时恰一 pairing 可行。它适用于完整 color-blind root union 的测试，不适用于在三个 pairing 间切换同一个 colored 查询历史。

以 \(K_*\) 表示完整四物理根并、\(\ell(S)=1-V_w(G\setminus S)/V\)、\(s_2=E_\mu\ell(C)^2\)、\(e_1=E_\mu D_{G\setminus C}(w)/(2V^2)\)，正的分量活动与 meeting subtraction 给出 QVL12：

\[
 cE_Q\ell(K_*)=4\delta-3s_2+2e_1,\qquad
 \frac{\delta}{c}\le E_Q\ell(K_*)\le
 \mathcal B(\delta):=\min\!\left\{1,\frac{3(2\delta-\delta^2)}c\right\}.
\]

上界用保留的非负 meeting loss 及 \(s_2\ge\delta^2\)；下界只属于有限完整并根，不是查询损失下界，更不是 \(\delta\) 的正下限。不得把负的第四 cumulant 当成对删图单调的对象来替代此正活动证明。

Nominal NS 的初始源仍是 \((ab,\varnothing)\)，实际 proper-Q currents 则为四源加空源。每个查询原点沿已询 odd support 归属于生成根；double-zero 不创造游离查询原点。因此每条查询边触及 \(K_*\)，外部边保留，GKS 给 \(V_w(G\setminus K_*)\le V_w(H_T)\)。原普通方差的非负增量才可 telescope，得到 QVL5/19：

\[
 E_{Q_w}\mathscr L_T
 =E_{Q_w}\sum_{k<T}\frac{V_w(H_k)-V_w(H_{k+1})}{V_w}
 \le\mathcal B(\delta_w)\le\frac{6\delta_w}{c_w}.
\]

无限临界结论是这个非负级数上界，不是无限体积完整并根恒等式。原 target-separation 事件非局部；稿件用忽略 separation 的有限视界 local majorant 做上界，再以包含关系返回原 \(T\)，没有直接把该事件当 cylinder。全正 \(\ell^1\) 源先固定尺度还原，\(Q_v=Q_w\) 条件于四 marks 在 cutoff，TV overlap 为 \(EX_v^4/EX_w^4\)，而不是 pair product 的 overlap。统一的方差功能误差与此概率误差都保留，最后才增加视界。

### 3.3 fresh 核、同一个耦合与真正的分布结论

QVL20–23 明确复用 MC 的 source-adapted FK color inheritance，并证明 edge deletion 特例。单调 FK upper cluster 的 lower children 独立着色，upper 按 child 的 \(w\)-质量比例继承颜色；vertex deletion 的 missing mass 选择 fresh color。两边完整 spin marginals 正确。条件误差协方差逐点非负，其 \(w\)-收缩恰等于 \(V-V_H(w)\)。

一个耦合同时服务每个确定性 \(|f_j|\le A_jw\)。这不是所有自旋坐标同时的 martingale，不是 covariance matrices 的 Loewner 次序，也不是期望内部对所有 probes 取 supremum。所有随机图的归一化始终是原 \(V\)。

先给定整个原 Q record，再对其有限删边图采样此耦合。Upper spin 的条件边缘对每个 record 都是同一个原 free law，所以 upper spin 独立于整个 record；lower spin 是该图的 fresh free sample。因此 QVL22 已给出：

\[
 W_2^2\!\left(\operatorname{Law}(Y^{\rm fresh}_{H_{T\wedge n}}),
                    \operatorname{Law}(Y_G)\right)
 \le \left(\sum_jA_j^2\right)\mathcal B(\delta),
 \qquad Y_j=M_{f_j}/\sqrt V.
\]

QVL23 对任意有界 actual-record \(Z\) 与 Lipschitz \(\Phi\) 给出误差至多
\(\|Z\|_\infty\operatorname{Lip}(\Phi)(\sum_jA_j^2)^{1/2}\mathcal B(\delta)^{1/2}\)。
这是直接的分布控制与历史去相关；它不是每个条件记录都有 \(\mathcal B(\delta)\) 的损失上界。

在临界无限模型，固定有限删边集的耦合由紧性和有限局部 tilt 的边缘收敛取得，\(\ell^1\) 尾控制 quadratic probes；可能的有限删边集可数，所以可以为每个集选择同一个共同 probe 耦合。QVL 不因此构造任意无限终端删图的 free state。

## 4. CD：原完成密度已经支付全普通终端 fresh scalar/vector

### 4.1 实际完成密度，不是 compensator

原 \(P=\mu\times\pi_{\rm target}\)，生成记录运行至普通完成 \(\tau\)；proper common stop \(T\) 在分离 target 的答案之前。CR 的停止顺序是 pre-query \(R_k>\Lambda\) crossing、common termination、guard、最后才读答案。产生 overshoot 的答案保留；只有 live pre-query likelihood 被 cap。

FD 的 \(L_k\) 是从 \(\mathbf1_A\xi\) 开始的非增 minimum product。OC 的原 heavy-answer、随后原 P ordinary continuation 对应：

\[
 J_g=\sum_{k<\nu}g_k(L_k-L_{k+1}),\qquad
 \mathfrak F_g(F)=E_P[J_gF],\qquad m_g=E_PJ_g.
\]

\(g_k\) 原本 predictable。第一个实际被选择的正 decrement 之后的总下降不超过当时 \(L_k\)，而它不超过 \(\Lambda\)；同时全下降不超过 \(\mathbf1_A\xi\)。因此 CD9 是路径级
\(J_g\le\mathbf1_A\min\{\xi,\Lambda\}\le\Lambda\)，包含最后答案 overshoot，也不需平均 lifetime。

\(\sum g_kL_kv_k\) 只有相应 predictable 测试下的均值身份；它不是相同 full-record density。终端函数必须留在实际 decrement 积分内。

### 4.2 全普通终端的预算与 measurability 修复

SP 的原 \(\mu\) 预算是 \(E_\mu(\ell_\tau+t^2q_\tau)\le\delta\)，其中 CD 的 \(q_\tau\) 是实际 \(H_\tau\) 上 active pool 正锥预测；\(0\le\ell_\tau+t^2q_\tau\le1\)。独立原 target prior 积分后，用 \(J_g\le\Lambda\) 得 CD12：

\[
 \int(\ell_\tau+t^2q_\tau)\,d\mathfrak F_g
 \le\min\{m_g,\Lambda\delta\}.
\]

这个 P-based 上界对任何额外 full-record \([0,1]\) restriction 仍成立，用该 restriction 的实际质量。它没有替该新限制建立 predictable compensator，也没有替它支付正质量。

CD14 则另有严格可测性边界：
\[
 cE_Q[(J_g/R_T)\ell_T]=E_P[J_g\ell_T]\le\min\{m_g,\Lambda\delta\}.
\]
该等式仅对 \(T\)-可测的 completed density 和 score，使用 supported common record 上 \(R_T>0\)。不需要 \(1/R_T\) 的逆矩，却不能把任意未来限制直接塞进该 Q 表达式。CD-v1 的必要修补正是把“所有后续上界”缩为 P-based 上界及 fresh 后果，并单独保留 CD14 的 \(T\)-可测条件。v1 历史不改写成 PASS0；本文读的是已修正 v2。

### 4.3 全普通终端的现成分布控制

对于 \(m_g>0\)，先在 \(\mathfrak F_g/m_g\) 下采样整个完成记录与 mismatch index，再按真正 \(H_\tau\) 采样同一类 fresh coupling。CD17–18 已经给出：

\[
 W_2^2\!\left(\mathcal L_{\mathfrak F_g/m_g}(Y^{\rm fresh}_{H_\tau}),
                    \mathcal L_G(Y)\right)
 \le A_*^2\min\{1,\Lambda\delta/m_g\},\qquad A_*^2=\sum_jA_j^2,
\]
以及对任意有界完整记录、marks、mismatch-index 测试 \(Z\) 的 Lipschitz 去相关误差
\(\|Z\|_\infty\operatorname{Lip}(\Phi)A_*\sqrt{\min\{1,\Lambda\delta/m_g\}}\)。

这已经包括 scalar case、全普通终端而非首次 mismatch 图、未来记录限制和显式 normalization。Fixed \(\Lambda\)、另有 \(m_g\ge m_0>0\)、\(\delta_R\to0\) 时 squared transport 是 \(O(\delta_R)\)。若 \(\Lambda_R=\delta_R^{-\theta}\)，则保留 \(\delta_R^{1-\theta}/m_g\)，不能只说 \(\delta_R\to0\) 就得到质量归一化后的误差消失。零质量只保留未归一化有限测度陈述。

CR cap 是 \(\Lambda\)，原 Gaussian source scalar 是 \(\lambda_R\)；二者不是同一参数。也不能把原 \(V_R\) 换成随机 \(V_{H_\tau}(w_R)\)。严格 threshold 直接定义在已构造的临界法则上，不经未证明的 indicator 连续性 passage。CD 的全终端耦合依赖已存在的原 ordinary completion 几乎处处有限；它不是 arbitrary infinite deletion theorem。

## 5. NPF：一般有界投影密度、fresh full pool 与字面替换障碍均已写出

本轮完整重读 [NPF main](retained-own-sources/NPF-main.md) 的 NPF1–14 及全部限序。它显式保留包括孤立点的 full pool \(E_\beta=A_\beta\cup V(F_\beta)\)，所有顶点及原 \(w,V\)。真实 double-even union padding 给 \(p=t^2\)；通过 test-component hitting form 的覆盖不等式支付整个 pool，而不是擅自对 nonlinear prediction 做 Bernoulli thinning。

NPF8 为 fresh free spin 在实际 \(H_\beta\) 上定义的
\[
 q_\beta^{\rm full}
 =V^{-1}E_{H_\beta}[E_{H_\beta}(M_w\mid\sigma_{E_\beta})^2],
 \qquad E_\mu\ell_\beta+pE_\mu q_\beta^{\rm full}\le\delta.
\]
它还控制满足指定 coordinatewise envelope 的 centered conditional-mean variance，包括确定的 1-Lipschitz scalar 函数；没有无限 observable supremum 或 total information 陈述。

NPF13 早已允许任意 actual completed positive measure，附带 auxiliary mismatch index 和其他数据，只要其在完整原 \((\beta,x,y)\) 记录上的投影密度满足 \(0\le j\le B\)。选完记录后才采样 terminal test/fresh spin，则
\[
 \int u_\beta\,d\mathfrak F\le\int z_\beta\,d\mathfrak F
 \le\min\{m,B\delta/p\},\qquad
 \int(\ell_\beta+q_\beta^{\rm full})\,d\mathfrak F
 \le\min\{m,B\delta/p\}.
\]
原 target prior 用 initial \(G_G\)，不是 remainder pair prior。Ratio \(r=G_H/G_G\)、kill score \(z=1-r+ru\)、不可行时 cemetery flag 都明确保留；\(E_\pi z=\ell+h\) 的原 target correlation cancellation 是关键。

正文已明确写出 CD 可取 \(B=\Lambda\)，bounded initial \(\xi\le K\) 可取 \(B=K\)，LH minimum lift 的真实完成后 hit restriction 也满足该投影合同。把它泛化成“任意有界完成记录密度”并非尚未有的定理。若 restriction 再使用刚生成的 fresh spin 或 terminal test，则旧 free kernel 不能继续不变；NPF明确要求另付 enlarged-space density。

NPF14 同时证明：在 LH auxiliary hit 恒为一的归一化选择下，字面丢弃该 auxiliary current、重采原 target terminal pair current，terminal contact/infeasibility 至多 \(K\delta/(pm)\)。两种 binary flags 的 TV 距离至少 \((1-K\delta/(pm))_+\)。它仅阻止这个字面保 hit 替换，不是两个原始物理实验之间已有的强分布比较，更不是原临界场反例。

## 6. CFK/NFK/SSG/QAC/ACM 的本人已读合同如何与上述结果区分

这些 source 的真实读取、具体 leaf 和作者/审者角色保存在 [复用身份表](reused-source-byte-and-scope.json)。本轮没有再给它们新增审稿票。

| 已读来源 | 可以复用的合同 | 不能跨过去的边界 |
|---|---|---|
| CFK/NFK | 固定实际整数 currents，包括已查询的正 even counts；条件 coloring/补边给实际物理 spin 核和 natural density | 不能把 sourced-current 条件核换成 fresh \(H_\tau\) free 核；奇偶 record 之外整数信息不能删掉 |
| SSG | 原固定 \(w_R,V_R,\lambda_R\) 下，两物理自旋的 actual selected measure；先 current-only selection 后原 Gaussian observations | 原 Gaussian 全观察 \(\sigma(Y)\) 不等于终端 pool \(\sigma(\sigma_E)\)；source-selected spin 不等于 fresh spin |
| QAC | 同原 scalar 的有限尺度 Lee–Yang small-ball 界；\(h\) 的 \(L^2\) natural density 与 \(j\le B\) 使 selected second moment 下界成立，保留 \(\delta(B/m)^8\) 条件和 \(B^{-8}\) 代价 | 不是用定性 CLT 代替增长 \(B\) 的有限尺度估计；不是 fresh/current-conditioned kernel 的等同性 |
| ACM | fixed \(\xi\)-sector corridor，真实 \(j\le K\)，同限制的质量下界，原 \(\lambda_R\) 和 \(R\ge1\) 下 source-only Gaussian response；\(\alpha_R\to0\) 时保留 response 的 \(\alpha_R\) 与 normalized prediction 的 \(1/m\) | 正 full-Gaussian response 可以在独立 Gaussian 校准中存在，不能直接视为超过 fresh terminal pool 的 native surplus |
| MSB/IRM | original completion、minimum lift、固定 corridor 与指定 mass/loss/auxiliary-hit 限制 | 不生成 collapse family、其与固定 corridor 的交集，或未付的 source/graph/observer 转移 |

本准备复用的完整源有 19 件、4,510 LF，其中 NPF 主文 136 LF 又在本轮完整重读。它们的所有原字节逐一核对。NPF/NFK/CFK、SP/OC/KS、IRM 的先前本人 GET 仍固定 10ca；当前 b10 的相应叶 SHA 逐项相同。MSB/SSG main+review 的当前 b10 own work 叶与本人原字节相同。QAC/ACM main+review 以已经由本人完整审过的不可变对象复用；固定 b10 own tree 没有这些 exact blobs，因此不伪造其 b10 发布路径或 GET。

本人与这些当前文稿的关系：MSB、QAC、ACM 为本人已完成的完整非作者审查；SSG 由本人完整读取主文及另一位独立 reviewer 的全部 261 LF review，但本人不是 SSG reviewer。其他历史 review 的署名归其原作者，不把文件中的同名 root/NI 或 peer333/334 的同名角色合并成当前团队的个人阅读身份。

## 7. peer334 GAS/CCL 的实际新增与残余

### 7.1 GAS 支付固定生成点 sector，不支付所有 source attachment

GAS 完整保持原 ordered generating/target priors、actual two-color NS、所有 integer counts、\(\mathcal W_i\) 的四 Gaussian weights、\(G(x,y)\)、\(s_2/s'\)、\(L_i m_i\)。Test complementary source 从来不是实际第二源。

它把 P56 既有有限集合 partition identity 用于完成样本上固定的
\(W=Z\cup\{a,b\}\)。\(\mathsf T_2\) 是两侧都触及 target-ball union；新 \(\mathsf T_{\rm gen}\) 是恰一侧触及该 union，另一侧包含一个固定物理生成点。Moving nominal source 不算固定点。

Magnitude averaging 必须先进行：新事件只依赖 remaining first current，不依赖刚查询边的 integer magnitude，所以 odd-positive 概率一、even-positive 概率 \(a_\beta=1-\operatorname{sech}\beta_c\) 可精确积分。随后才恢复整个样本并固定可能依赖 magnitudes 的 \(K,Z,W\)。两阶段不可颠倒。

每个 counted positive bridge 使 \(W\) 的 connectivity class 数增一；\(Z=\varnothing\) 时没有 counted event，非空时总数至多 \(|Z|+1\le2|Z|\)。由原 one-visit identity 和整个 target pair 与生成样本的独立性，\(E|Z|\le h_Lq_*\)，其中 \(h_L=48L^2+4\)（\(L\ge1\)）、\(h_0=2\)。并未把 target 两坐标彼此独立。

因此 GAS12 支付
\[
 \mathcal C(b\mathsf F),\mathcal E(b\mathsf F)\le2\epsilon_{\rm split},
 \qquad
 \mathcal K(b\mathsf F)\le2\epsilon_{\rm split}+t^{-2}\ell_R,
 \quad \epsilon_{\rm split}=a_\beta^{-1}\Lambda h_Lq_*.
\]
普通 correction 在整个 union 上只用一次，不乘 \(a_\beta^{-1}\)，也不是三费总和同常数。\(q_*\le8\delta_R\) 是 actual critical full Gaussian 校准，不是 arbitrary finite graph 定理。

GAS14 的新 residual 仍在原 first low-response 入口前、原自然 clock 与 index window 内，并排除上述两个 sectors。Detached targetless side 不含固定 \(a,b\)、moving source 继续存在、source-hit witness 落在第三个 first-current component 等仍未支付。有限六环只证明局部代数非空，不证明原 cubic policy、Far/retained/cap 或 macroscopic frequency。

### 7.2 CCL 有条件核与 capacity-load，不是已付 occupation

CCL1–3 从 CK4–9 的固定 feasible even-source local count TV 出发，在有限个 vertex-disjoint unread four-cycles 上识别真正的 full-exterior regular conditional heat bath。Finite cylinder 经 block heat bath 仍是 finite-star cylinder；先用 finite-box factorial factorization，再 local TV，最后两个 monotone classes。它不在无限 exterior atom 上条件化，也不需要 complete-exterior TV 或 source denominator uniformity。

Cell 选择发生在 actual heavy first answer 与真实第二答案之后，不能包含当前或此前已查询边，不依赖 unread cell filling，达到原 stop 也不允许 restart。原 P 与 proper Q 可分别使用此 conditional kernel，但其 exterior distributions 不同。所有 queried counts 与 full two-current root 都保留。

DPL strong guard 的 protected core 对每种 filling 均保留。固定有限 observation \(U\) 下，
\(K_0\subset K_a\subset B\)，
\(p_\dagger=1-\operatorname{sech}\beta_c/(1+t^2)\)，
\(E[\operatorname{cap}(K_a\cap U)\mid\mathscr R]\ge p_\dagger\operatorname{cap}(B\cap U)\)。
Equilibrium charge 在有限 simplex 上选择；不需 inverse covariance 或无限 equilibrium measure。Threshold probability 为 \(p_\dagger/(2-p_\dagger)\)，不声称 eligible exterior 本身有 macro probability。

CCL10–12 精确恢复 NPR attachment 到原 P：保留 \(s_2/s'\)、四物理 weights、实际第二源 mixture、所有 integer completion 和 future restriction。删去 \(\mathfrak t\) 后 conditional mean 恰重新出现旧的 inverse-hit carrier \(\omega/\varpi\)。每个 summand 至多 \(\Lambda\) 不推出其跨 index 总和至多 \(\Lambda\)，更不能把它当 CD 的 loss telescope \(J_g\)。

CCL15–17 实际得到
\[
 \mathcal C_{\rm eligible}
 \le\frac{E_P[\operatorname{cap}(K_a\cap U_R)\Omega_R]}
              {p_\dagger\kappa_R},
\]
以及相应 weighted threshold alternative。仍需 eligible coverage 和右边 occupation/capacity product 的实际小量。右边可为无穷。先丢掉 nonnegative future score，再应用 conditional capacity 下界，正是引入 \(\Omega_R\) 的代价。

在 fee-biased fibre 下 toggle 概率会按两种 filling 的 conditional score means 重新加权；旧 \(p_\dagger\) 不能自动保留。Source-hit 带 disconnection，nonsplit complement 也非合适的单调 score。CCL没有用 FKG 省掉这个比值。它提供精确未付接口，没有证明它不可支付，也没有给 variance-loss contradiction。

## 8. 限序、未读边界与后继判别标准

本轮没有新外部 primary 阅读。QVL/CD 的 finite-graph coupling 机制在本文展示部分已经逐步核对；SP/OC/KS 本人旧完整阅读可复用。MC/FT、RC/XC/OQ 等更深祖先没有在本轮重新整篇读取，故不额外声称一套新 primary audit。GAS 的 P56/NPR/PLR、CCL 的 CK/DPL/JPA/NPR 以完整目标正文及完整 review 中明确列出的合同理解；本轮没有假借其 reviewer 的祖先阅读身份。Peer frontiers 不是本轮 fresh-transfer 比较所需的新 premise。

合法顺序保持为固定有限 source/marks、真正 free outer boxes、固定尺度的 full summable Gaussian source、实际 countable record 上停止与完成，再作 \(R\) 或指定 collapse family 的极限。CD/NPF 的 terminal free sample 与 QVL 的有限 horizon 核分别按其现有合同采用，不能以一个 generic infinite-deletion state 抹平差异。Source-tail 条件、固定 probe envelope、正质量、固定 \(B\) 或明确增长率、原 stop/ordinary completion 全部保留。

若以后交来新稿，首先检查它是否仅改写旧 CD/NPF；若确有新增，则应逐项说明：

1. 是 proper Q、原 P、actual completed finite measure，还是 physical-spin-biased measure；其真正 density 在哪个完整空间上有界。
2. Source/graph/observer 是否仍为同一个；fresh sampling 与后选择的次序是否改变条件核。
3. 使用 ordinary \(\tau\) 还是 common \(T\)，以及 future score 是否被错误塞入 compensator 或 Q 的 \(T\)-密度等式。
4. Normalized 结论是否保留实际 \(m\)、原 \(V\)、\(\Lambda\delta/m\) 或 \(B\delta/(pm)\)；上界不能替代正质量或 family intersection。
5. 所需 physical-to-fresh comparison、capacity-to-loss 或 fee-biased conditional score 比值是否真正新付。

这里只列审查对象，不提供或预设一个新候选证明。当前来源没有闭合实际 \(\mathbb Z^3\) 最近邻临界 free state 的固定纯幂、全部实 mesh 唯一 \(S'\) 极限、全部 Schwartz 混合矩、OS/clustering、非 Gaussian 和完整 Möbius/SCT 原题。

## 9. 执行与冻结边界

新目录在首次写入前实际检查不存在；全部写入限于 fresh-terminal-preparation。QAC/ACM、两个旧 preparation、MSB review 及所有收到的冻结对象均保持原字节。实际检查和排除范围由 final-integrity.json 给出，不能把 metadata 哈希验证当作新增数学阅读。

本轮没有运行数学程序、收到的 helper、模拟、枚举或符号 checker。Python 均为本人临时撰写的 uv run --no-project python 元数据/字节复制/UTF-8/JSON/SHA 工作。未打开 root 未交付的新稿目录；未读取 FFB 或任何后继候选正文。以前只收到 FFB 存在和另有人审查的背景，不产生阅读或票。此前 CMS 233 LF context-only 阅读不被拿来作本准备的新 premise 或 CMS 票。

四个团队槽均在用，故未开新子 agent；八篇目标由本人完整读取。两次过宽的树/旧 manifest 元数据展示被截断后均缩小到实际所需字段，不宣称这些展示构成 metadata 全文阅读；所有目标正文所列区间均完整出现，没有遗失的数学正文范围。新 GET、字节检查、复制均无失败。只与 parent 作内部协作沟通，没有外部消息、仓库写入、commit/ref 变更或发布。

本包冻结时不含任何后继候选。若之后需要审新稿，必须单独正式接收，并把新接触史记录在新目录，不回写本准备。
