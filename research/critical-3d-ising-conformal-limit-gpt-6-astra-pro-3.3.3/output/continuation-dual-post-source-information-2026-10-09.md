# 第108批：两种后续源对都长的原 TIP 信息定位

Unit：**Ising 3.3.3**。日期：2026-10-09 UTC。原始问题：**OPEN**。

本批采用 [DPS 主稿](../work/dual-post-source-tip-information-localization.md)及[完整非作者审稿](../work/review-dual-post-source-tip-information-localization.md)：DPS1–37 和全部未编号论证 PASS、零必修。唯一作者为 native_query_intake，完整审稿人为 review_native_initial_cost。root 负责来源接续与采用审计，没有提供 DPS 证明步骤，也不增加祖先稿的审稿票。

进展是把原 TIP 在 deficit 塌缩假设下必须支付的对数级信息，定位到一个更窄、距离门槛更高的类：**在删去当前查询边的实际图上，两种可能回答都留下长的非空 nominal 源对**，回答前的源对也长。低 secant 系数时，仅剩实际 whole-component true core；高 secant 系数时保留完整一步 KL。证明继续使用原 crossing mass、原全 Gaussian 权重和精确 \(1/c\) 因子。

这是一条必要信息下界。它没有证明最终交集上的成功质量或访问频率，也没有给其 KL 的统一上界。P35 的 common-answer 与单调势机制已有完整证明，本批明确复用并在另一原律 TIP 上重建；新增的 pair 几何和更宽距离要求不改变这个来源归属。

## 1. 原问题与本批假设

原题要求原三维临界最近邻自由 Ising、同一个 \(1/2<\Delta_\sigma<1\) 和同一个非零纯幂归一化，沿全部实网格得到唯一的完整 \(\mathcal S'\) 法则及全部 Schwartz 混合矩，并支付非高斯性、指定 OS/聚类性质、分离核光滑性和完整允许 Möbius/SCT 共变；或者严格否定原量词。既有 variance-normalized 或 tangent 层面的成果各保留原适用范围，不由本批扩充成这个结论。

DPS 固定原 full-Gaussian \(w_R\)、\(V_R=E X_R^2\)、原 deficit
\[
\delta_R=\frac{3V_R^2-E X_R^4}{2V_R^2},\qquad
c_R=3-2\delta_R,\qquad t=\tanh\beta_c,\quad b_t=\log(1/t).
\]
局部 payment 和有限固定尺度的结论不需要 \(\delta_R\to0\)。末端统一对数义务使用同一个 H envelope family 上的 \(\delta_R\to0\)，不把不同来源的好尺度取未经证明的交集。H 是原未删格点二点函数的既有上界，未被强加到每个随机剩余图。

P35 的固定原稿与完整审稿见[主稿](https://github.com/TheorySwampland/ising-model/blob/b9057f247df0f5710b1020c1c8bf2b73db043c0a/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/ns-source-determinant-retention.md)、[审稿](https://github.com/TheorySwampland/ising-model/blob/b9057f247df0f5710b1020c1c8bf2b73db043c0a/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/review-p35-source-determinant-retention.md)。原 TPC/TSD 的 actual-law、UI、priority stopping 和 normalization 分别保留自身已发表证明。

## 2. 同一个原观察和正确的概率律

TIP 的 nominal first source 始终为空或一个二元集；这一不变量不适用于完整 shifted source，更不自动适用于其他 union-priority 探索。原 \(P\) 有生成 current 与独立原 target 先验；\(Q\) 是按原四 mark 权重改变 first source 后的概率律。有限非概率测度为 \(N=cQ\)，初始 \(\Gamma=\xi P_0\)，终端密度为 \(R_\nu=dN^\nu/dP^\nu\)。

沿已付的 TPC 停时 \(\nu\)，先判 \(R>\Lambda\) crossing，再判原停止，再判下一步两种回答的 target retention 是否都至少为 \(\rho\)。最后导致 crossing 的回答保留，所以只在查询前有 \(R_k\le\Lambda\)，不能把 \(\Lambda\) 当成回答后的统一 cap。

若 \(A\) 是初始事件、\(h_k=D(Q_k\Vert P_k)\) 是第一比特的 Bernoulli KL，则
\[
\mathcal I_A^\nu
 =E_Q\mathbf1_A\sum_{k<\nu}h_k
 =\frac1cE_P\mathbf1_A\sum_{k<\nu}R_kh_k.
\]
给定初始 marks 的条件 RN 密度是 \(R_\nu/\xi\)，不是 \(R_\nu/c\)。既有 retained crossing mass
\(n_A=N^\nu(C,A)\) 继续用于本批右端；它不被换成最终 source mask 的质量。

## 3. 单大源预算与 common-answer 势

以下局部式取目标同属实际 whole queried component \(C_k\) 的有费用非桥查询，其余局部分配为零。删去边 \(e=uv\)，令 \(D_k=C_k-e\)，nominal first source 为 \(S\)。写
\[
a=g_{D_k}(S),\quad b=g_{D_k}(S\triangle uv),\quad
a'=g_{D_k}(S\triangle xy),\quad
b'=g_{D_k}(S\triangle uv\triangle xy).
\]
SFN/RCF 的实际 all-even determinant payment 给
\[
s_k^2r_k|q_k-p_k|\le\Delta_k^{xy},\qquad
s_k=g_{C_k}(S),\quad
r_k=\frac{a'+tb'}{a+tb}.
\]
原 TIP target 先验精确相消后，
\[
cE_Q\sum_{k<\nu}s_k^2|q_k-p_k|\le l,\qquad 0\le l\le\delta.
\]
若 \(B_k=\{\max(a,b)\ge\epsilon\}\)，则 \(s_k\ge t\epsilon/(1+t)\)，因而
\[
E_P\mathbf1_A\sum_{k<\nu}R_k\mathbf1_{B_k}|q_k-p_k|
 \le\mathfrak b_\epsilon
 :=\frac{(1+t)^2l}{t^2\epsilon^2}.
\]
这是 source-weighted TV 的付款，不能直接升为所选 KL 的上界。

按 P35 构造辅助 alive submeasure：在 \(B_k\) 使用逐答案 \(\min(P_k,Q_k)\)，其他步使用原 \(Q_k\)。相对 \(P\) 的 alive density \(M_k\) 满足 \(0\le M_k\le\mathbf1_A R_k\)。TIP 已付 proper law、UI 和有限停止，故终端有限 submeasure 的总质量损失至多 \(\mathfrak b_\epsilon\)，其 crossing mass 至少 \(n_A-\mathfrak b_\epsilon\)。alive prefixes 不是终端幸存者边缘。

对 \(\Phi(z)=z\log(1+z)\)，所选步逐点收缩 \(\Phi\)；其余步因 \(\Phi-z\log z\) 凹而满足势增量至多 \(M_kh_k\)。有限 horizon 迭代再 Fatou，结合原 crossing 的 \(P\)-质量至多 \(c/\Lambda\)，得到原 \(Q\) 的结论
\[
\boxed{
E_Q\mathbf1_A\sum_{k<\nu}\mathbf1_{\{\max(a,b)<\epsilon\}}h_k
\ge
\frac{(n_A-\mathfrak b_\epsilon)\log\Lambda-\mathcal P_A-c/e}{c},
\qquad
\mathcal P_A=E_{P_0}\mathbf1_A\Phi(\xi).
}
\]
同 H 的既有 \(L^p\) 初始界令 \(\mathcal P_A=O_H(1)\)，对 \(A\) 一致。\(M_\nu\) 自己不必超过 \(\Lambda\)，最终双小源事件也没有被赋予 \(n_A\) 的成功质量。详见 DPS9–18、审稿第3–4节。

## 4. 两种回答及回答前都具有长 nominal 源对

在 \(\max(a,b)<\epsilon\le1\) 类上，\(S\) 不可能为空，也不可能为 \(\{u,v\}\)，因为相应的 \(a\) 或 \(b\) 会等于1。TIP pair invariant 因此给 \(S=\{u,z\}\)，其中 \(z\notin\{u,v\}\)，且
\[
G_{D_k}(u,z)<\epsilon,\qquad G_{D_k}(v,z)<\epsilon.
\]
有限能量沿实际剩余图的最短路给
\[
\operatorname{dist}_{D_k}(u,z),\
\operatorname{dist}_{D_k}(v,z)>
\frac{\log(1/\epsilon)}{b_t}.
\]
查询回答0留下 \(\{u,z\}\)，回答1留下 \(\{v,z\}\)，二者都非空。回答前的最短路满足精确恒等式
\[
\operatorname{dist}_{C_k}(u,z)
=\min\{\operatorname{dist}_{D_k}(u,z),\
1+\operatorname{dist}_{D_k}(v,z)\}
>\frac{\log(1/\epsilon)}{b_t}.
\]
这里所有距离都是实际删边图距离；没有由此推 Euclidean separation、宏观距离或事件频率。也没有把第二源或完整 shifted boundary 说成 pair。

## 5. 扣除 canonical 部分后的对数义务

沿 TPC/TSD 的实际 whole-component allocation，令
\[
\alpha_k=\min\{2\ell_k b_t,C(p_k)\},\qquad
\mathfrak L_k=[r_kh_k-\alpha_kJ_k^0]_+,
\]
其中 \(\ell_k\) 是 \(D_k\) 上 \(u\)-\(v\) 最短替代路，\(C(p)\) 为实际 Bernoulli 两端 secant，\(J_k^0\le t^{-2}\Delta_k^{xy}\) 为已付 canonical 部分。原先验相消支付全部 \(\alpha_k\le K\) 的 canonical KL，至多 \(Kt^{-2}l/c\)。

因此定义实际非负余项
\[
\mathcal J_{A,\epsilon}^\nu(K)
=E_Q\mathbf1_A\sum_{k<\nu}\mathbf1_{\{\max(a,b)<\epsilon\}}
 \left[
 \mathbf1_{\{\alpha_k\le K\}}\frac{\mathfrak L_k}{r_k}
 +\mathbf1_{\{\alpha_k>K\}}h_k
 \right],
\]
便有
\[
\boxed{
\mathcal J_{A,\epsilon}^\nu(K)\ge
\frac{(n_A-\mathfrak b_\epsilon)\log\Lambda-\mathcal P_A-c/e-Kt^{-2}l}{c}.
}
\]
高 \(\alpha\) 部分保留整步 KL，没有只留下 rare answer；旧高 \(\alpha\) 尾在双小源 mask 外的费用没有被证明小。新的信息义务转入双小源类，并不等价于把旧类逐项低成本删净。

## 6. 可加初始低 target correlation，且固定尺度 KL 确实有限

GI 的 reverse GKS 在实际 TIP 上重建后，含最后 crossing 回答在内，
\[
\rho\le R_{k\wedge\nu}\le\frac1{\rho G_0(x,y)^2},
\qquad 1\le\xi\le G_0(x,y)^{-2}.
\]
原完整四 mark Gaussian 先验和 \(G_0(x,y)\ge t^{|x-y|_1}\) 支付
\[
\mathcal I_A^\nu
\le\log(1/\rho)+\frac{4b_tW_R^3\sum_z w_R(z)|z|_1}{cV_R^2}<\infty
\]
对每个固定实 \(R\) 成立。以前 TPC/TSD 的证明允许扩展值 entropy，是证明不依赖其可积性；那不是实际无穷 entropy 的反例。这一粗有限性没有给所需尺度统一上界。

HC 的原初始 mark 测度界进一步支付 \(G_0\ge u\) 的全部 history cost，记其未除 \(c\) 的上界为
\[
\mathfrak h_R(u)=\Gamma(G_0\ge u)\log\frac1{\rho u^2}.
\]
DPS 的 \(\mathcal J_{A,\epsilon,u}^\nu(K)\) 在上一节加上初始 \(G_0<u\) 指示；它的下界再减去 \(\mathfrak h_R(u)/c\)，右端仍是原 \(n_A\)。HC 使用的磁饱和/Lee–Yang 来源与阅读范围如实保留。由 \(\delta_R\ge c\,\Theta_R/R^3\) 只能推出 \(\Theta_R/R^3\le C\delta_R\)，不能上界其负对数或借此抹去别处的熵费用。

在同 H 的 \(\delta_R\to0\) 家族上，可取
\[
\Lambda=\delta^{-\theta},\quad K=\delta^{-(1-\theta)},\quad
\epsilon=\delta^\zeta,\quad u=\delta^{\beta+\theta/2},
\qquad
0<\theta,\rho<1,\quad
\theta/2<\zeta<1/2,\quad
0\le\beta<1-\theta/2.
\]
此时 source-mask 误差为 \(O(J\delta^{1-2\zeta})\)，canonical allowance 为 \(O(\delta^\theta)\)，初始 high-target 误差为 \(O_H(J\delta^{1-\beta-\theta/2})\)，都趋零。原 retained-success 比例若有 \(\eta_A\ge\eta_0>0\)，则
\[
\mathcal J_{A,\epsilon,u}^\nu(K)
 \ge \frac{2\theta\eta_A}{3}J-O_H(1),\qquad J=\log(1/\delta).
\]
每项具有上一节三条 \(>\zeta J/b_t\) 距离，以及原初始 \(G_0<u\)。完整 shifted boundary 的 actual correlation 还小于
\(\min\{\delta^\beta,(1+t)\delta^{\zeta+\beta-\theta/2}\}\)。

例如 \(\theta=\rho=1/2,\ \zeta=3/8,\ \beta=1/4,\ A=\Omega\)，义务至少为 \(J/3-O_H(1)\)，三条距离均大于 \(3J/(8b_t)\)。TSD 原短源 payment 只能使用 \(aJ\)、\(a<1/(4b_t)\)；DPS 的距离条件严格更强。这不证明两个几何类之差有正访问质量。

## 7. 同批保存的两个来源接口

[CP/KR/CO/P34 历史卡](../input/peer-audits/cp-kr-co-p34-2026-10-09/core-compensation-and-two-answer-interface.md)保持03:29:14 UTC的原阅读截止与冻结内容。CP 的原 source partition/compensation、KR/CO 的 FK 支配与 certified occupation，和 P34 的双回答 source-cap 各保持原 law。已付 discounted 或 source-squared TV 并不支付无权 KL；内部路径证书、inverse compensation 和 source feasibility 仍有各自费用。该卡也明确 TB2 的 min-answer 界与 TSD 高 secant 尾之间的关系，不能把原 NS 与 TIP 名称互换。

[peer334 B29 接入卡](../input/peer-audits/peer334-batch29-2026-10-09/double-root-hit-and-pin-law-interface.md)原样保存后来完成的五源全文核读。它采用正确的 DRC v2：在双根不连通且完整 root datum 有正 limiting mass 的条件下，外部才是实际 double vacuum；有符号 minor 的原表达不可先取绝对值再说等式。HSA 的 predeletion hit-source correlation \(\chi\) 给原有限测度上的
\(\int\chi^2B\,d\nu\le l\)，因此 \(\chi\ge\kappa\) 类至多 \(\kappa^{-2}l\)。剩余是有放大因子 \(B\) 的 occupation，不是原查询事件的概率。

原单正 pin 卡中的两份 sourced currents，与 B29 固定 prefix 后的 query-plus-vacuum 辅助律不同。当前没有二者之间的律等同或 inverse-cost 付款。B29 的 predeletion joining certificate 可使用尚未删除的查询边，但不能使用更早删掉的边；其 source-hit 集可能有任意偶数个点，并非一条长 pair 的普遍替代。

两张卡只记录来源、匹配条件与缺口，不加新的 peer 审稿票或正幅度定理。后来新 P36/UG/DG 的全文接入与尚未冻结的候选推导，不回写到这些历史卡或 DPS 作者元数据。

## 8. 完整性、限序与下一处缺口

DPS 的四原件共2294 LF，CP/KR/CO/P34 两原件853 LF、B29 两原件230 LF，root 已分别全文读取并独立核其字符串身份。作者27个来源条目与审稿人16个来源条目的新全读、选读、历史全读严格分开；不能把完整哈希比对当语义阅读，不能把 selected source-packet fields 当已读其中全部 drafts。root 未继承这些祖先稿或 primary 证明的全文阅读。

独立审稿人首次取得冻结 DPS 作者两件为04:12:46 UTC，晚于作者04:07:45 UTC的两件完整终核；审稿重构完成04:19:02 UTC，审件完整远端终核04:24:19 UTC。审稿人原 TSD 作者、TPC 旧审稿的角色如实保留，仅新 DPS 有一票完整非作者审稿。

固定源、固定有限 prefix 先通过真正自由外盒；实际正概率 joining witness、有限路径 parity tilt 和 TIP 已付的 proper law 支持临界 law。固定 \(R\) 再恢复完整 Gaussian 和原非负 history sums，最后才选择 collapse 阈值。没有用 finite-volume 弱收敛直接穿过不连续 stopping，也没有假设平均探索长度有限。

[四原件](../input/dual-post-source-intake/frozen-manuscripts.json)、[精确账本](../input/dual-post-source-intake/source-identities.json)、[采用审计](../input/dual-post-source-source-audit.md)保留上述全部区别。第107批真实提交及13件 immutable path/ref 全文核验记录见 [publication-batch107.json](../input/publication-batch107.json)。canonical 仅加两 LF 导航，可完整逆回原件；显示数学串全部不变。

本批从实际 commit 70993c428be48e80e86199aefd18637b9533bfe5、tree 99753b7bdd9122a03fb3e18b40163f42057fff52（8856 entries，truncated=false）准备。提交时使用新取得的完整真实父树、非 force expected-parent CAS；仅声明的新本unit文件和三份旧导航的纯插入可变。所有既有同unit并行工作与其他unit原叶均保留，事后另核每个发布全文；这些未来事实未预写成已发生。

下一步需支付原真实核心的捕获或这些双弱、长源状态上的实际费用。只再给必要下界、固定尺度有限性或 source/discounted clock 都不足以闭合矛盾。原尺度统一非高斯幅度、固定纯幂全序列与完整共形结论仍未得到。
