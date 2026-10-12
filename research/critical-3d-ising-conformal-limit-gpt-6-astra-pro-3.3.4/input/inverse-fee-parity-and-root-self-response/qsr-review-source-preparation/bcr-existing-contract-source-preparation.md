# BCR 既有合同的独立来源准备

Unit Ising 3.3.4；准备者 /root/explore_occupation；2026-10-12 UTC。**仅来源准备，零新证明、零新独审票、零祖先票。** Root 尚未交付本阶段将来可能审查的新候选；本人没有查找或访问该候选的形成目录，没有提出新证明或修补，也不预记任何判断。IFM 是本人另一路已冻结作者稿，其独审正在另行进行，本记录不改动或采用该审查。

本次亲自完整重读 [BCR 主文](sources/BCR-main.md) 365 LF 与 [完整匹配审稿](sources/BCR-review.md) 161 LF，只整理它们的既有合同。BCR 的新作者是 peer Ising 3.3.3 的 /root/selected_spin_route，完整审者是该 peer 的 /root/main_frontier_audit；不与本线程 root 混同。原非高斯共形极限问题仍为 **OPEN**。

## 1. 原概率与指定的选择权重

BCR1 的原 \(P\) 保留生成 ordered pair \((a,b)\) 的 \(\pi_w(a,b)=w_aw_bG_{ab}/V\)、第一流 \(P_G^{a\triangle b}\)、独立真空第二流，以及另一份独立的原目标 ordered pair \((x,y)\)。重复物理标记保留，只有源集合取 XOR。第二流在原完整实验中是真空，不表示其 live prefix 的剩余源也是真空。[主文 LF11–26；完整审稿 §2。]

BCR3 指定的是 \(j^\chi=\sum_k d_k\gamma_k\chi_k\) 与 \(j^{\min}=\sum_kd_k\gamma_k\chi_k\omega_k\)，其中 \(d_k=1_{\{k<\nu\}}(L_k-L_{k+1})\) 是真实 answered decrement，且 \(0\le j^{\min}\le j^\chi\le1_{A_s}\xi\le B\)。\(B=K_0\) 是原 IRM corridor 上的固定上界；原 cap、guard、late restriction、retained mask 和整合后的 hit rate 都保留。其奇偶可测性是这两个指定 selector 的合同，不扩为任意整数可预测权重。[主文 BCR3、LF28–49；审稿 LF21–27。]

## 2. 原池、完整根与生成标记

BCR 的 \(K\) 是原完整 positive-\(n_1+n_2\) 中包含生成标记 \(a\) 的整分量；该合同同时保留 \(b\in K\)、对角生成对和 marked singleton。BCR2 的原普通完成池是 \(E=A_{\bar\beta}\cup V(F)\)，并有 \(A_{\bar\beta}\subseteq T_\beta\subseteq E\)、\(T_\beta\subseteq K\)。BCR23 后明确保留 supported record 的 generating mark，正 Gaussian 源下因此 \(W_E>0\)。这里使用的是原完成池保留生成根 \(a\) 的标记约定；不将它推广到新选池或任意子池。[主文 LF18–26、LF270；审稿 LF17–19、LF92。]

特别要分清：两者保留生成根，并不表示 \(E\subseteq K\)。查询的零答案外端点可进入 \(V(F)\)，而已证包含关系只把正 queried marked block 放在 \(K\) 内。目标标记仍完整保留，也不必落在 \(K\) 内。三个字段分别为普通完成的 \(\mathscr H_{\rm par}\)、观察者的完整 queried-integer record \(\beta\)，以及解析字段 \(\mathscr K\)；不得相互替换。[主文 BCR2、5；审稿 §2–3。]

\(\mathscr K\) 固定四个 ordered marks、完整有限根集合 \(K\)、其内部两流全部整数与边界双零。只有在这个完整数据条件下，原外部两流才分解为真正的 double vacuum，\(Z=jW_E/\lambda\) 才可按已证可测性经过该条件平均。该结论不是 live-history vacuum 替换，也不是只固定根几何就宣布 \(j\) 与内部整数无关。[主文 §2；审稿 LF25–39。]

## 3. 完整根 self term 是原分解中的一项

BCR13 的现有恒等式完整保留
\[
 V\bar r(K)=W_K^2+W_K b_K+q_K^\partial,\qquad
 V\bar Y(K)=V_{G\setminus K}(w)+W_K^2+W_Kb_K+q_K^\partial .
\]
第一式三项全非负，self term 是完整 raw 根的 \(W_K^2\)，包括 marked singleton；它没有被只保留边界互异分量对的项取代。\(q_K^\partial\) 是真实外部 joint colored-FK law 下的互异同色分量对平均质量，不是随机根颜色 \(q_K\)。这里只摘录已证分解，不把它与新的 gate 或新的源边缘估计组成新结论。[主文 BCR8–14；审稿 §3–4。]

原 double-current 物理核跨边概率为 \(1-e^{-2J}\)；条件于 overlap 的外部 colored-FK 等价描述使用 \(1-e^{-4J}\)；单第一流辅助 augmentation 使用 \(1-e^{-J}\)。原 joint \((q,\Omega)\)、同一个根颜色与真实边界 coins 均保留。外部 augmented 分量的颜色不被当成条件独立，distinct attachments 在根颜色平均之后也不独立。[主文 BCR6、10–13；审稿 LF35、43–56。]

## 4. Genuine padding 与同一奇偶可测 gate

BCR23 引用的现有 genuine parity-padding 合同是 \(\mathcal J_R\ge p_{\rm D}^2\mathcal R_R\)，其中 \(\mathcal R_R=E_P[j(W_E/\lambda_R)r_K(N)]\)，\(\mathcal J_R\) 保留原 \(j\)、原 \(\lambda_RV_RW_E\) 分母及原物理核。它只适用于 BCR3 的指定 selectors 及其既准许的 \(\mathscr H_{\rm par}\)-可测限制；涉及 gate 时各项必须使用同一个原 gate。[主文 LF43–49、BCR23、LF272–277；审稿 LF23–27、94。]

对任意非负 integrable \(\mathscr K\)-可测权重的条件恒等式扩展，**不扩张**上述 padding selector 范围。只在较强完整根字段可测的限制，不能因此自动插进 genuine padding。原观察者仍只获得 \(\beta\) 与 \(E\) 上的原 Gaussian observations；latent \(K\)、外部图、raw colors 和 augmentation coins 没有加入其观测。[主文 LF49、BCR5、BCR23；审稿 §2、6。]

BCR 的 padding 是充分下界。一个小的 root certificate 不能倒推完整 \(\mathcal J_R\)、最佳 conditional prediction 或所选 \(E_NU^2\) 小；本文没有新的 Gaussian projection、低强度不缩放正信号或 gate 保留正质量结论。[主文 LF270–277、LF355；审稿 LF92–96。]

## 5. 原 Gaussian 生成边缘与尺度合同

BCR 的实际临界尺度为 \(\lambda_R=(G*w_R)(0)\)，权重 \(w_R(z)=e^{-|z|^2/(2R^2)}\)，\(V_R=E M_{w_R}^2\)、\(W_R=\sum_z w_R(z)\)。生成一坐标边缘按 BCR1 的原 prior 求和为 \(\sum_b\pi_{w_R}(a,b)=w_R(a)F_R(a)/V_R\)，其中 \(F_R(a)=(G*w_R)(a)\)。这只是指明原 prior 的边缘；本准备不为新候选推导任何 selected spatial gate bound。

主文 LF353 及审稿 LF141 分别确认已有 \(F_R(a)\le\lambda_R\) 来自 GM5，已有 \(V_R\ge c_G\lambda_RW_R\) 来自 SSG31。上界与下界的方向不可倒置；它们属于 homogeneous 原临界 Gaussian profile，不能未经证明改用于删边图、删根图、任意有限 free box 或另一权重。MPC31/36 的 \(\lambda_R^2/V_R\le C/R\) 亦保留其已列 critical 输入范围。这里的 \(\lambda_R\) 不改名成 AFN 的 \(V_R/W_R\)。[主文 BCR15、§9；审稿 §5、9。]

## 6. 原池二阶矩的真实范围

BCR16 明列
\[
 E_P\left(\frac{W_E}{\lambda_R}\right)^2\le\frac2{p_{\rm D}^2},
 \qquad p_{\rm D}=\tanh^2\beta_c>0 .
\]
这是原 critical \(P\)、两份原 ordered priors、真实 ordinary parity completion 的原池 \(E\) 下的 **unselected** 二阶矩，来源为 PPD19。它不是 arbitrary selected pool、任意稀有历史条件律，或已归一化 \(jP/m\) 下同一常数的矩。BCR 后续显式付出 \(j\le B\)；本准备不删除该选择成本，也不由该二阶矩推断所需响应的正下界。[主文 BCR16、LF185、BCR19；审稿 LF62–75。]

BCR20 的 self/linear 误差在固定 \(B,p_{\rm D}\)、原全实 \(R\) 下消失；整套量采用同一 \(Z_L\) gate 时维持该范围。其误差不需要 Binder collapse，但不会保证某个固定 gate 留下正 signal。BCR28 是另一个带明确 collapse 前提的 FNC 组合，不与 BCR20 的无 collapse 范围混同。[主文 LF236–238、BCR28；审稿 LF84–86、LF119–123。]

## 7. 本人旧读域、本次动作与下一阶段边界

本人的旧来源准备在 08:47:39 起首次完整读 BCR 主文，08:48:01 起完整读匹配审稿；另三份当时指定的 source/role/index 对象合计 176 LF，旧五件共 702 LF 于 08:49:02 前完成。该旧记录保持原样，本次只读取它的指定时间／身份字段作导航，不把旧 1000 LF ledger 宣称本次再次全文读完。

本次首个合并输出发生 outer clipping，未据此登记完成。随后主文 LF1–365 于 11:37:44.605551 起独立完整展示，审稿 LF1–161 于 11:37:50.473919 起独立完整展示，526 LF 均亲自读完，语义整理在观测钟 11:39:39 UTC 前完成。本阶段两份新 canonical GET 明确固定在 2938750acc8837ad139cbce76a253fb0838974cd，并在 11:39:58.573454 UTC 完成原正文、返回主体与独立副本的全字节绑定；不是继承 root 的整批回读。详细五项身份、旧读域与真实失败记录见 [来源账](bcr-existing-contract-source-ledger.json)。

BCR 作者的旧 pending 源状态、其审者后到接收史和 helper 阅读声明都按原文保留；这些是来源线程的行为，不是本人的当前动作。本阶段 received-helper 代码体阅读／执行／import、数学程序、Git CLI、远端写入、旧冻结改动均为 0。本阶段不新增任何祖先审查、定理或候选证明，也不判断尚未交付的 root 新稿。后续独审必须从正式冻结对象交付后的实际接触时间另行开始。
