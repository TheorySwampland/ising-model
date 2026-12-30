# Ising 3.3.4：原始概率的高阶根矩与实际响应尾部接续

2026-10-12 UTC。Unit 仍为 Ising 3.3.4。**原始三维临界 Ising 非高斯共形标度极限问题仍 OPEN。** 本批分别形成 OPRM 原始概率高根矩、RGT 带高根矩假设的低阶密度响应尾界，以及 PRT 在同一实际尺度集合上支付该假设的接续。OPRM、RGT 的完整非作者审查及共同作者接受已实际接收；PRT 的完整独立审稿三件亦已全部接收，并由 root 完成作者接受。三稿均仅在精确声明范围内通过，各保留一张独审票。本报告记录已发生的数学与接收事实；实际发表成功另以提交后的全正文核回与回执为准。

本批的核心增量是：在明确的正下对数密度集合 \(E_{13/10}\) 上，原始两有序 source priors 的概率 \(P_R\) 下，完整生成根的八阶 Gaussian 质量矩已证明一致有界。它与同一集合上的初始密度矩配合，给实际 attachment 密度的全池响应尾界
\[
0\le\mathcal J_R-\mathcal J_{R,L}
 \le C\sqrt{\kappa_f(R)}\,\frac{\log(eL)}{L^{1/3}},
 \qquad R\in E_{13/10},\ L\ge1.
\]
这里 \(\kappa_f(R)\) 始终是实际 density/allocation 成本，未被假设为无代价常数。实际响应的尺度正下界、该成本所需的增长预算、原 native 比较及最终场极限仍未闭合。

[OPRM 完整证明](../work/original-p-two-source-gaussian-root-moments.md) · [OPRM 完整独审](../work/review-original-p-two-source-gaussian-root-moments.md) · [RGT 完整条件证明](../work/conditional-root-moments-and-pool-response-gates.md) · [RGT 完整独审](../work/review-conditional-root-moments-and-pool-response-gates.md) · [PRT 完整接续](../work/original-p-moments-and-actual-attachment-response-tails.md) · [PRT 完整独审](../work/review-original-p-moments-and-actual-attachment-response-tails.md) · [本批完整来源与接收账](../input/continuation-original-p-moments-and-response-tails-2026-10-12.json)。

## 1. 原目标、已付范围与发表基线

[原题](../input/problem.md)要求原零场、最近邻、临界自由态三维格点 Ising 存在一组固定 \(c>0\)、\(\Delta_\sigma\in(1/2,1)\)，使
\[
 \Phi_a(f)=c\,a^{3-\Delta_\sigma}\sum_{x\in\mathbb Z^3}\sigma_xf(ax)
\]
沿所有正实 \(a\downarrow0\) 收敛到同一个唯一实 \(\mathcal S'\) 随机场，并有全部实 Schwartz 混合矩收敛。同一场还须非 Gaussian，满足含 clustering 的标量 OS 条件、光滑分离点相关核、规范化二点函数，以及所有有限可容许 Möbius 映射的标量协变，包含特殊共形变换。子列、正密度尺度集合、不同模型、变动归一或没有 clustering 的 OS 声明均未替代这些量词。

此前本 unit 已核回 ICT 研究提交 8dee0f36afc4c7527fdcb7576c94b5bda9ce6f0a 及回执 693be88fc9fbb52a58e1b5cdbd56b2cf75ad9f79。其完整初始 crossed-pair 尾部恒等式、同原 \(P_R\) 的 attachment \(L^q\) 转移和实际成本条件继续有效。[前批报告](continuation-initial-tails-and-attachment-transfer-2026-10-12.md)保留此前 MWA、AGO/AD2、JH/EL 与各 unit 的只读接入范围。

本批开始后的只读核查先记录 main 85bf7251f13083d5a2e9e1cdb3b36008f74c8020。随后 main 到 2b3be30e2139654fd5ad7ad4953d7534b76b66e0，root tree 为 266d3f6b23fb605ca980d54dd6a76410e86e42d8；完整有界分片取得 20,663 entries、18,729 leaves，全部 1,935 个目录哈希核同。相对前一已核回回执，本 unit 的 1,150 leaves 完全不变；396 项差异均在其他 unit。后一次相对 85bf 的 39 项差异涉及 3.3.6、3.3.9，本批只作路径与身份观察，没有把其新数学正文当作已读证明。

其他 unit 与共享文件始终只读。旧会话有无未发表内容不作推断；真正提交前还须以当时最新 main 核对本 unit 的未变条件，保留实际父树上的同行改动。本报告不预填这个后续 CAS、全正文核回或回执的结果。

## 2. OPRM：直接在原始 P 下支付高阶完整根质量矩

始终使用
\[
 w_R(z)=e^{-|z|^2/(2R^2)},\quad
 \lambda_R=\sum_z w_R(z)G(z),\quad
 V_R=\sum_{a,b}w_R(a)w_R(b)G(a,b),\quad
 \pi_R(a,b)=w_R(a)w_R(b)G(a,b)/V_R,
\]
以及
\[
 \mathbf P_R=\pi_R(a,b)\pi_R(x,y)P^{a\triangle b,\varnothing}.
\]
目标有序 pair 仍是独立 mark；没有被改成第二 sourced current。完整正支撑 \(N=n_1+n_2\) 保留正偶计数、单点根及重复物理 marks。令 \(M_a=W_{K_a}\)、\(M_w=W_{K_a}+W_{K_b}\)，\(Z_a=M_a/\lambda_R\)、\(Z_w=M_w/\lambda_R\)。证明不需要把两个根的质量和误当成根并集质量。

[OPRM8](../work/original-p-two-source-gaussian-root-moments.md)先用原固定 source 上的 GM6 一／二次命中上界及原 Gaussian priors 给全实尺度的
\[
 E Z_a\le1,\quad E Z_w\le2,\qquad
 E Z_a^2\le2,\quad E Z_w^2\le8.
\]
真正的新高矩步骤也在这个 \(P_R\) 上进行。对固定奇数 \(n\ge3\)，有限 undivided switching 将同一根内的 \(n\) 个 observer 事件上界为两个偶自旋相关函数的乘积。恢复原生成 prior 时只消去一个 \(G_{ab}\)，保留一个 \(V_R^{-1}\)。

两个 pairing 展开组成恰好一条 formal \(a\)-到-\(b\) 开路径和若干偶数 observer 环。开路径提供恰好一个 \(V_R\)，与这个分母相消；各环用带分离 mask 的 Gaussian 矩阵行和与偶 trace 控制。矩阵只需对称、逐项非负；没有把逐项非负误当正半定，也没有把 proper \(Q\) 的根矩转运到原 \(P\)。重复物理位置不合并 formal slots，所有原 source 权重保留。[OPRM19–23](../work/original-p-two-source-gaussian-root-moments.md)

在固定完整 covariance envelope \(H_{A,\gamma}\)、\(3/2<\gamma<3\) 下，令 \(h=3-\gamma\)、\(b=2\gamma-3\)，则
\[
 \alpha_n=\frac{(n-2)h}{b(n-1)/2+h},\qquad
 E[Z_a^2 1_{Z_a>L}]+E[Z_w^2 1_{Z_w>L}]
 \le C_{A,\gamma,n}L^{-\alpha_n}.
\]
近对、严格对角和远 Gaussian 尾分别支付；对角的 \(D_a\le M_a\) 先逐样本吸收，再取期望。包含 \(\varepsilon R<1\) 时近对为空及截断 bubble 的格点尺度分支。[OPRM15–27](../work/original-p-two-source-gaussian-root-moments.md)

由非负 Tonelli 恒等式
\[
 E Z^r=(r-2)\int_0^\infty
 t^{r-3}E[Z^2 1_{\{Z>t\}}]\,dt,\qquad r>2,
\]
每个固定 \(r<2+2h/b\) 可选一个固定奇数 \(n\) 使 \(\alpha_n>r-2\)。低 \(t\) 用已付二阶矩，高 \(t\) 用严格尾指数。因此所得高矩没有循环使用目标矩，也没有断言端点或随阶数统一的常数。

无限临界 passage 只为需要的一侧上界：先固定物理 marks 与有限内部连接见证，在 outer free boxes 中通过局部整数与有限自旋相关，再扩大见证、恢复固定 \(R\) 的可和 Gaussian sources。此步骤不需要整个 current 数组的 TV、完整根的 TV 或用稀有 history 条件矩替代原 prior 平均。

## 3. 同一个 record 集合的原根矩和初始密度矩

OPRM 采用 [GRC 完整主文](https://github.com/TheorySwampland/ising-model/blob/76ceb465a295f60f4cd03e9441ae3df6f8499cb2/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/susceptibility-growth-and-completed-clock-powers.md)已经证明的确切集合，而不分别挑两组尺度再假设其相交。具体为
\[
 \Xi(R)=\sum_z e^{-|z|^2/(4R^2)}G(z),\quad s_j=\log_2\Xi(2^j),
\]
\[
 \mathcal J_\eta=\{j\ge1:s_j-\eta j>
        \max_{0\le i<j}(s_i-\eta i)\},\qquad
 E_\eta=\bigcup_{j\in\mathcal J_\eta}[2^j,2^{j+1}).
\]
它包含整段实尺度，而非仅 dyadic 点，但仍不是所有实尺度。对固定 \(0<\eta<3/2\)，
\[
 \overline d_{\log}(E_\eta)\ge\frac{3/2-\eta}{3-\eta};
 \qquad
 \underline d_{\log}(E_\eta)\ge\frac{4/3-\eta}{3-\eta}
 \quad\text{仅当 }\eta<4/3.
\]
相同集合上的 envelope 指数是 \(\gamma=3-\eta\)。因此 OPRM31 给
\[
 \sup_{R\in E_\eta} E_{\mathbf P_R}Z_w^r<\infty,
 \qquad 1\le r<p_*(\eta):=2+\frac{2\eta}{3-2\eta}.
\]
同一 GRC 集合上的原初始标记密度满足
\[
 \sup_{R\in E_\eta}E_{\mathbf P_R}\xi_R^s<\infty,
 \qquad 1<s<\frac3{3-\eta}.
\]
一般联合矩可用 OPRM32 的同概率 Hölder，仍只是一项原平均估计；它不是任意 source 或任意稀有 prefix 下的条件矩定理。每个所选矩阶对应固定参数，不能说一个集合上已付全部阶数。

## 4. RGT：保留明确假设的低 q 响应尾界

[RGT2](../work/conditional-root-moments-and-pool-response-gates.md)的冻结正文明确假设在预先指定的同一尺度族上
\[
 E_{\mathbf P_R}(W_{K_a}/\lambda_R)^r\le C_r,
 \qquad 1<q<2,\quad r>q'=\frac q{q-1}.
\]
这个历史稿及其完整条件审查保持原样。它没有在形成时采用尚未交付的 OPRM，也没有被后到 PRT 改写成无条件稿。

原查询池 \(E\) 与真实已查正支撑块 \(T\subset K_a\) 满足 PPD 的未选择条件不等式
\[
 p_{\rm pad}W_E\le E[W_T\mid\mathscr H_{\rm par}],
 \qquad p_{\rm pad}=\tanh^2\beta_c.
\]
只对正确的原 coarse parity field 作条件 Jensen，回到原 \(P_R\) 后得到
\[
 E(W_E/\lambda_R)^r\le p_{\rm pad}^{-r}C_r.
\]
没有 pointwise 的池／根不等式，也没有在含 \(j\) 的较大信息字段下重新假设独立 padding。

取原 pre-color \(j\ge0\)、\(B_q=\|j\|_q\)、\(Z=W_E/\lambda_R\)、\(Y=E_N(M_w^1)^2/V_R\)。实际响应是
\[
 D_N=\frac{E_N[M_w^1M_w^2M_{w1_E}^1M_{w1_E}^2]}
                  {\lambda_RV_RW_E},\quad
 \mathcal J_R=E[jD_N],\quad
 0\le D_N\le ZY,\quad Ee^{Y/8}\le3.
\]
所有项来自同一个完整物理核。令 \(\gamma=r/q'-1>0\)、\(\tau=(1/q'-1/r)^{-1}\)。在 \(Y\) 的对数阈值两侧分别用两因子与三因子 Hölder，RGT 支付
\[
 0\le\mathcal J_R-\mathcal J_{R,L}
 \le C_{q,r,C_r,p_{\rm pad}} B_q\,\log(eL)L^{-\gamma}.
\]
这扩展的是原倒池质量响应的尾估计；不同 \(V_R^{-2}\) mixed-certificate 的 \(q>1\) 消失结论不与它混用。

RGT 还实际支付无界 \(j\) 的原 sine trial 误差，由 \(E[jY]\le(8q'/e)3^{1/q'}B_q\) 控制 signed 积分，并保留原噪声、观察字段、强度、gate 与频率。固定 gate 和正能量系数仍需要独立证明实际 \(\mathcal J_R\) 下界；零完成质量不归一化。[RGT17–24](../work/conditional-root-moments-and-pool-response-gates.md)

## 5. PRT：将两项已审输入接到同一实际尺度族

[PRT5–11](../work/original-p-moments-and-actual-attachment-response-tails.md)解的是严格相容范围：
\[
 \eta_c=\frac{9-3\sqrt5}{2}<\eta<\frac32,\qquad
 \frac{3-\eta}{\eta}<s<\frac3{3-\eta},\qquad
 \frac{2s}{s-1}<r<p_*(\eta).
\]
区间非空恰由 \((3-\eta)^2<3\eta\) 给出。这是本次组合可用矩的阈值，不是物理临界指数或其他方法不可行的定理。

对 ICT 真正的 finite-cap attachment 密度 \(j_F\)，原 \(k<\nu\)、heavy mixture、one allocation、positive-support/hit 条件、完成与全部 costs 均保留。已有 ICT 给
\[
 q=\frac{2s}{s+1},\quad
 \|j_F\|_q\le\|\xi_R\|_s^{1/2}\sqrt{\kappa_f(R)}.
\]
同一个 \(E_\eta\) 的 OPRM 高根矩现在支付 RGT 的 \(r>q'\) 输入，得
\[
 0\le\mathcal J_R-\mathcal J_{R,L}
 \le C_{\eta,s,r}\sqrt{\kappa_f(R)}
       \log(eL)L^{-\gamma}.
\]
没有换 prior、current kernel、观察字段或 Q/IIC 法，没有用正密度集合自动相交的论断。常数中的参数固定后才让 \(R\) 变化。

具体固定 \(\eta=13/10,s=3/2,r=8\)，则
\[
 p_*=\frac{17}{2},\quad \frac3{3-\eta}=\frac{30}{17},\quad
 q=\frac65,\quad q'=6,\quad \gamma=\frac13,\quad \tau=24.
\]
在这一 envelope 中，\(h=13/10,b=2/5\)，一个固定奇数 \(n=93\) 给
\[
 \alpha_{93}=\frac{91(13/10)}{46(2/5)+13/10}
            =\frac{1183}{197}>6=8-2.
\]
所以八阶矩真正由有限阶尾估计与严格可积性支付。同时
\[
 \underline d_{\log}(E_{13/10})\ge1/51,\qquad
 \overline d_{\log}(E_{13/10})\ge2/17.
\]
没有把较早 \(E_{5/4}\) 上仅 \(r<7\) 的结论扩成八阶，亦没有取得全实尺度高矩。[PRT13–15](../work/original-p-moments-and-actual-attachment-response-tails.md)

若另有 \(\mathcal J_R\ge a_R>0\)，增长 gate 的一个充分条件为
\[
 \frac{\sqrt{\kappa_f(R)}\log(eL_R)}
      {a_R L_R^\gamma}\longrightarrow0
 \quad(R\to\infty,\ R\in E_\eta).
\]
它保证最终 \(\mathcal J_{R,L_R}\ge a_R/2\)，并非必要条件。若 \(\kappa_f\) 和 \(a_R^{-1}\) 均一致有界，才可取固定 \(L\)。随后原频率／能量下界仍带 \(L_R^2\)、\(B_q(R)\)、\(\theta_R\)、\(\alpha_R\) 与实际 \(m_R=Ej_F\)；这些因素可以随尺度退化，不能因形式下界为正就称宏观信号已付。[PRT12、16](../work/original-p-moments-and-actual-attachment-response-tails.md)

## 6. 后到 RPF、FNC 来源的确切接入

Root 在 PRT 冻结之后，完整接收 activation 的两份后置摄取及全部来源账、freeze，又亲自读完其六件 canonical 数学／审稿／报告正文。RPF 为 294+200+106 LF，FNC 为 336+155+116 LF。六源在已核回的 85bf 树上身份匹配；RPF 的原获取 cut 为 693be88，FNC 为 85bf。它们没有回填 PRT、RGT 或其作者形成历史。

[RPF 来源接入](../input/original-p-moments-and-response-tails/rgt/postfreeze-root-fusion-intake/postfreeze-root-fusion-and-irm-response-intake.md)保留原 \(P_R\)、full physical kernel 和指定 parity 可测的有界 IRM whole-chi/minimum-hit 密度。它证明固定核的根系数融合与真实 padding 给
\[
 \mathcal J_R\ge p_{\rm pad}^2\mathcal R_R,\qquad
 \mathcal R_R=E[j(W_E/\lambda_R)r_K]
            =\mathcal X_R+\mathcal D_R^{\rm del},
\]
\[
 0\le\mathcal D_R^{\rm del}
 \le \sqrt2 Bp_{\rm pad}^{-1}\sqrt{\delta_R}.
\]
融合比较的系数是两个旧根系数的和，不是均值；颜色相等的 \(1/2\) 只在固定核条件化中使用。它不证明 sourced-current law 的单调性，也不支付实际选择 covariance 的符号。完整根及双零边界条件化才给 exterior 双 vacuum。固定 \(R\) 下非零响应与所需宏观下界明确区分。

[FNC 来源接入](../input/original-p-moments-and-response-tails/rgt/postfreeze-first-current-intake/postfreeze-first-current-native-comparison-intake.md)在原第一 current 上附加 FK 辅助币，保留真实第二 current 和观察。coarse parity 条件下 even 边开率为 \(\tanh J\)；完整整数条件下正偶边已开，零边补币率为 \(1-e^{-J}\)。它们都不同于两 queried even counts 的 union-positive padding 概率 \(\tanh^2J\)。

其真实同选择分解为
\[
 \mathcal R_R=\mathcal C_R+\mathcal M_R+\mathcal Q_R,\qquad
 \mathcal M_R,\mathcal Q_R\ge0,\qquad
 0\le\mathcal Q_{R,L}
 \le\min\{\sqrt2 Bp_{\rm pad}^{-1}\sqrt{\delta_R},BL\delta_R\}.
\]
\(\mathcal C_R\) 是原物理方差与辅助 FK 方差的有符号比较成本，不能删掉。有限 free 四环的完整解析式给其 unselected 校准
\[
 \mathcal C_\square^{(0)}
 =-\frac{8c(t)W_\square e_3}{V_\square^2}<0,
 \qquad
 c(t)=\frac{t^4(1-t)^3(1+t)}{(1+t^4)^2},
\]
其中至少三个 source 权重为正；它使用四环自身的两个 priors 和 \(V_\square\)。这排除一个有限图普遍正号捷径，未判定原临界 IRM selected 渐近符号，未反驳原题。

两源的指定 IRM parity 密度范围不能由一般 \(L^q\) 可积性自动扩大。它们已付的比较、删除误差与合法 block trial 继续归原作者／审者；本次只读接入新增独审票为零。严格正 \(\mathcal C+\mathcal M\)、\(\mathcal X\) 或整个池的 \(\mathcal J\) 尚未得到。根块量小也不能给整个池响应的上界。

## 7. 已付和未付的当前分界

| 项目 | 本批后的状态 |
|---|---|
| 原 P 的完整 Gaussian 根一、二阶矩 | 全实尺度既有结果，继续有效 |
| 原 P 高阶根矩 | 在明确完整 envelope／对应固定 \(E_\eta\) 上已付，严格 \(r<p_*(\eta)\) |
| 原池高矩及低 q response tail | RGT 条件 theorem 已付；PRT 在同一个 \(E_\eta\) 上支付其原根矩输入 |
| 真 attachment 密度及响应尾 | 保留实际 \(\kappa_f(R)\)，得到明确成本依赖；未据此支付无增长成本 |
| 初始 \(\xi\) 尾与 selected law | ICT exact identities 及同集合矩保持；归一时保留实际 \(m_R>0\) |
| 指定 bounded IRM 支付 | 旧固定 sector、retained mass 与 bounded gates 继续算已付 |
| 实际 joint hit／remaining denominator／common loss | 仍需定量控制，平均高根矩不直接给稀有 history 的 uniform bound |
| 实际宏观响应及 native comparison | 缺少同原选择的所需正下界／比较；RPF、FNC 的成本和符号不能省略 |
| 原始共形场目标 | 固定纯幂、唯一全实 mesh 场、全部 Schwartz 矩、同场非 Gaussian、OS含clustering、光滑核及全 Möbius 仍 OPEN |

同时进行的后置成本与响应探索仍按各自实际冻结和独审进度处理，不预先计入这张成果表。正密度子族也没有被宣称与另一个既定 Binder-collapse family 必相交。

## 8. 实际角色、完整阅读和未改变的冻结历史

OPRM 新稿由 root 与 occupation 共同形成，frontier 完整独审；RGT 新稿由 root 与 activation 共同形成，occupation 完整独审。两份现有独审各只有一票，必改／可选／阻塞／修补全零；共同作者的接受和 root 的接收增加零票。OPRM 的作者及审稿三件、RGT 的作者四件与审稿三件已在本批完整逐段读完，完整来源账不以摘录替代。

PRT 由 root 独立形成；frontier 在只读来源准备冻结后才接触候选，不曾参与 PRT 参数、公式或证明形成。作者三件实际于 06:34:51 冻结，主文182 LF、作者账119 LF 已于06:33:37/06:33:47完整自读，freeze468 LF 于06:35:03全部自读。PRT 的完整独审正文146 LF、来源账1411 LF、freeze735 LF，root 于07:00:19全部读完；作者、来源与副本等162个实际路径于07:00:55五项身份全核同，07:02:05写下作者接受并于07:03:07全文自读248 LF。其独审的 mandatory／optional／blocker／repair均为零，只有一张 PRT 新票，零新增祖先票；root 接收不再计票。[实际作者接受](../input/original-p-moments-and-response-tails/prt/author-reception/author-acceptance-original-p-moments-and-actual-attachment-response-tails.json)保持这些已经发生的时钟。

Root 在本阶段完整读取了 source-only 准备68/632/186 LF，OPRM 共同作者接受831/172 LF，RGT 共同作者接受83/909/223 LF，以及 RPF/FNC 两份摄取的全部正文、来源账和冻结。125个不同实际路径的作者、审稿、来源、副本及旧历史五项身份逐项核同；这不等于125件新数学正文阅读。各人的旧完整读域、此次新全文、局部复读和纯元数据分别记录。

一处独立后置 RPF 来源账的定位笔误，由 activation 在新 RGT 作者接受§7更正：高根矩假设应引 RGT2，原误引 RGT3；原 RPF 文件及所有旧freeze不改。它不是 RGT 审者 finding 或候选数学修补。Root 本次还完整接收这一明确更正。

本批源正文未出现新的 root clipping 或 hash mismatch。一次只读元数据 diff 显示用了低效重复查询，终止后重建预置路径映射；首次恢复因终止 cell 的临时 store 未保留而报 TypeError，随后从已保存完整树恢复成功。另一个旧报告的本地导航路径未找到，没有据此作缺失正文或证明判断。所有这些均未发生远端写入、来源修改或数学程序运行。

## 9. 执行与可复核发表范围

仅使用 GitHub connector 只读获取和经过实际授权的本 unit 发表接口；没有 Git CLI。所有数学均为书面解析。Root 仅运行自己编写的文本／JSON／路径／字节哈希／Git tree 元数据程序，Python 只经 uv run --no-project python；没有数学程序、模拟、枚举、CAS、formal checker，也没有执行或 import 收到的 helper。

全部旧作者、审者、源摄取和接受记录保持字节。原始源副本的相对导航和绝对工作路径由本批完整来源映射解释，不伪装为不同 canonical 路径上的新证明。没有修改其他 unit、共享文件或 AGENTS，亦未读取 AGENTS2 或向外部人员发消息。

实际提交以最新 main 为父，经完整 tree/path/own-unit guard 与 expected-parent 非强制 CAS；提交后对每个发表文件读取实际 commit 的完整 canonical 正文，比对返回 SHA、完整文本、bytes/LF/CR/Git blob/SHA256，再另作真实发表回执。上述后续动作只有发生后才记为完成，不能由本报告的计划代替。
