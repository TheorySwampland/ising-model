# CCS-author-v1：完整非作者、非盲审查

2026-10-12 UTC。Ising 3.3.9。指定审者：/root/overlap_subdivision_review；唯一数学作者：/root/repeated_sector_bounds；指定者：/root（Lacia）。

**最终判定：PASS，覆盖 CCS1–11、全部未编号推导、端点与极限措辞、整份 author-freeze、来源和角色范围。数学必改 0，阻断 0，候选修补 0。** 这是一张完整新票，不是按条拆分的多票。下面保留三个采用范围：CCS7/9 的 \(t\rho<1\) 域；条件算子界与完整矩阵方差费用的区别；原 signed 累计量和正时间质量仍未支付。它们均是冻结正文已有条件，不新增假设或修补。

## 1. 精确冻结对象、角色及实际阅读

在收到 parent 的冻结后正式指定之前，我没有打开 CCS 主稿、checkpoint 或形成中的审票，也没有给作者任何 CCS 公式、证明步骤或修补。指定后先逐字节核身份，再单次完整读取最终主稿全部 167 LF 和 freeze 全部 128 LF，两个返回均无截断。

| 对象 | B / LF / CR | SHA256 | Git blob |
|---|---:|---|---|
| conditional-component-score-covariance-checkpoint.md | 15804 / 167 / 0 | 953c8684bd39ff6920e70a949bdf672a2fa509a0859545fe51d5b270a84e354c | 0b1750136ea4bbabbe5b8f0e58846d481158d70e |
| conditional-component-score-covariance-author-freeze.json | 20155 / 128 / 0 | 92360542c1d2f81d044f821d37a1aa2b4b4c0c964c125deee6edaa1463aaf3bc | 4da195bd42fa0b6fb4d86fc57b61af692bb7f2d4 |

两件均 0 NUL、有终末 LF。我是旧 RSM、GCL 等的完整非作者审者，也是 NOM/native 分支作者；本票非盲，不声称与所有祖先和作者无交叉历史。收到本审查任务时，我已暂停独立 native 形成，保留自己的未冻结草稿，没有把其公式送给 CCS 作者或 parent，也不把它作为 CCS 前提。

作者如实记录 root 曾收到预冻结公式进度而没有读 forming 主稿、提供证明或修补。我不是那个进度的接收者。该历史不冒充 root 的完整审查，也不构成我参与 CCS 形成。作者的最终自读和旧 RSM 接收均不替代我的本次阅读。

## 2. 原实验与完整归一化：CCS1–3

PASS。固定有限 free zero-field pair-Ising 模型，有限 \(J_e\ge0\)，原非负源 \(w\)，\(F=Gw\)，原 rate 满足 \(q_iF_i\le w_i\)。谱条件是整个 \(I=\{q_i>0\}\) 上显式的 \(0<\rho=\|A\|_{\rm op}\le1\)。不相关无源 observed blocks 没有因空适配式被丢弃。所有归一化根须 \(f_k=\sqrt{q_k}F_k>0\)；不存在活跃根时只说 raw source tensor 为零，不造 \(Q_k,T_0^{-1}\) 或 \(\Pi_0\)。

CCS1 与直接回读 RNI2/RSM2 完全同法：两条完整 factorial currents、原 sourced-plus-vacuum 边界、完整 positive-support 根分量、正偶数 counts、重复根和 singleton 均保留。有限 normalized spin partition 的 \(2^{-|U|}\) 与 \(Z_\varnothing=1\) 没有改变。

CCS2 的 \(\pi_{k,z}=Q_kR_C^2/a_k\) 只归一化同一个有限和；\(\Sigma_k\) 是在固定输出 \(z\) 上对向量 \(d_C(z)\) 作条件协方差。它不同于 spin covariance，也不同于 \(\widehat d_k\widehat d_k^{\mathsf T}\)。后续没有把 \(\pi\) 作为新的 outer law。

从原实际密度 \(p_t=\varphi_t e^{-tq_\Sigma/2}\zeta_\Lambda\) 乘两个 \(R^2\)，严格得到
\[
p_tR_C^2R_D^2
=\varphi_t e^{-tq_\Sigma/2}
  \zeta_{C^c}^{\,2}\zeta_{D^c}^{\,2}\zeta_\Lambda^{-3}.
\]
所以 CCS3 的幂是 \(-3\)，原同一个 spin sample/Brownian observation 保留。\(t=0\) 使用真实点质量；不存在免费 \(\sum q_i\) 上界。

## 3. 方向指数界：完整重建 CCS4

直接回读 RNI1–13 和 RSM1–10 后，采用其中已闭合的任意有限实场 covariance cap。删除图在 zero field 的相关矩阵通过 GKS entrywise 不超过原图；DSS 的任意实场界再给
\[
0\preceq\mathsf C(z),\mathsf C_C(z)\preceq\rho I.
\]
此论证只推出共同的标量谱帽，没有使用错误的 \(\mathsf C(z)\preceq A\) 或逐分量 PSD deletion order。

于是 \(\Delta_C=\mathsf C-\mathsf C_C\preceq\rho I\)，而
\[
\nabla\log R_C^2=-2d_C,\qquad
\nabla^2\log R_C^2=-2\Delta_C\succeq-2\rho I .
\]
沿整个实线段积分 Hessian 得
\[
R_C(z+u)^2\ge
R_C(z)^2e^{-2u\cdot d_C(z)-\rho\|u\|^2}.
\]
对原 \(Q_k\) 求和，使用已经成立于所有有限实场的 \(a_k(z+u)\le1\)，再除正 \(a_k(z)\)：
\[
E_{\pi_{k,z}}e^{-2u\cdot d_C(z)}
\le a_k(z)^{-1}e^{\rho\|u\|^2}.
\]
置 \(u=-v/2\) 正好是 CCS4；符号、二倍因子及 \(\rho/4\) 均正确。有限组件和不存在交换极限问题。没有对单个 \(R_C\) 假设上界一，没有 component FKG 或 signed-field 单调性。

## 4. 算子界和实际矩：CCS5–6

对每个固定输出及单位向量 \(e\)，用独立的一维证明 Gaussian \(Z\) 完成平方：
\[
E_\pi e^{\eta(e\cdot d_C)^2}
=E_ZE_\pi e^{\sqrt{2\eta}Z(e\cdot d_C)}
\le e^{Y_k}E_Ze^{\rho\eta Z^2/2}
=e^{Y_k}(1-\rho\eta)^{-1/2}.
\]
被积函数非负，Tonelli 合法；严格参数域是 \(0\le\eta<1/\rho\)。取 \(\eta=1/(2\rho)\)，Jensen 给
\[
E_\pi(e\cdot d_C)^2\le2\rho Y_k+\rho\log2.
\]
再用 covariance 不超过未中心化二阶矩，对所有方向同时得 CCS5。无需 net 或迹估计，因此没有隐藏维数倍数。输出依赖的方向也可逐点代入；不需要给该方向求导。

CCS6 的第一矩由旧 \(E_{P_t}Y_k\le\delta_\rho(t)/(2\rho)\) 得到。指数矩严格计算为
\[
E e^{\theta\|\Sigma_k\|_{\rm op}}
\le2^{\theta\rho}E a_k^{-2\theta\rho}
\le2^{\theta\rho}
 [1-2\theta\rho\delta_\rho(t)]^{-1/(2\rho)}.
\]
RNI11 的参数就是 \(p=2\theta\rho\)，所以分母严格为正的条件完整。第一矩适用于所有有限 \(t\ge0\)；指数矩只在显示的严格区间内断言有限统一上界。不能在端点给出同一个有限数。

在 \(z=0\) 时所有完整图与删除图均零场，\(d_C(0)=0\)，故真实 \(\Sigma_k(0)=0\)。显示的 \(\rho\log2\) 上界不锐，不影响有效性。正文分别处理 \(t=0\)、\(\theta=0\)。固定有限 \(t,\theta\) 时 \(\delta_\rho(t)=2\rho t+O(\rho^2)\)，两个数值上界在 \(\rho\downarrow0\) 时分别趋零、一；这不制造活跃的 \(\rho=0\) 模型。PASS。

## 5. 实际可变测试乘子：CCS7

本次直接全文回读 RSM 主稿 311 LF 和实际作者接收 101 LF，采用其已明确的 finite-energy 域：
\(E_{P_t}\|\mathsf F\|^2<\infty\) 且 \(E_{P_t}\|\nabla\mathsf F\|^2<\infty\)。
所用 LSI 常数来自原实际 \(p_t\) 的曲率 \(t^{-1}-\rho\)，不是另一输出密度。

为独立核定系数，在 \(0<t\rho<1\) 取
\[
p=[2\delta_\rho(t)]^{-1},\quad
\log E e^{pY_k}\le\frac{\log2}{2\rho},\quad
\operatorname{Ent}_{P_t}(\|\mathsf F\|^2)
\le\frac{2t}{1-\rho t}E\|\nabla\mathsf F\|^2 .
\]
熵变分式乘 \(2\rho/p\) 后，逐项为
\[
2\rho E[Y_k\|\mathsf F\|^2]
\le\frac{8\rho t\delta_\rho(t)}{1-\rho t}
            E\|\nabla\mathsf F\|^2
   +2\delta_\rho(t)\log2\,E\|\mathsf F\|^2 .
\]
恰是 \(2\mathfrak a_\rho\)、\(2\mathfrak b_\rho\)。与 CCS5 的常数部分相加，得到 CCS7 全部系数。使用的是 \(Y_k\) 的真实指数矩，并未反用 \(\|\widehat d_k\|^2\le\rho Y_k\)。

截断、下半连续和零测试由 RSM 已接受的域解释覆盖；对一般有限能量测试，右侧有限也支付左侧可积性。该结论不需要测试场本身有统一指数包络。\(t=0\) 单独成立，真实左侧为零；\(t\rho=1\) 不在 LSI 适用域。

直接展开 \(2\mathfrak a_\rho\) 给 \(16\rho^2t^2+O_\rho(t^3)\)，符合正文。非梯度系数 \(\rho\log2+2\mathfrak b_\rho\) 不必在零时刻消失；不能因此把整个乘子称为 \(O(t^2)\)。正文只对梯度系数作此陈述。PASS。

## 6. 完整 covariance block 与 ordered curl：CCS8–9

令 \(X_C=\operatorname{vec}(B_C-b_k)\)，保留全部 ordered entries，并令 \(\mathsf K=E_\pi[X_C(d_C-\widehat d_k)^{\mathsf T}]\)。对任意向量 \(u,v\)，标量 covariance Cauchy–Schwarz 给
\[
|u^{\mathsf T}\mathsf K v|^2
\le[u^{\mathsf T}\operatorname{Cov}_\pi(\operatorname{vec}B_C)u]\,
    [v^{\mathsf T}\Sigma_kv].
\]
对单位 \(v\) 取 supremum：
\[
\mathsf K\mathsf K^{\mathsf T}
\preceq\|\Sigma_k\|_{\rm op}
       \operatorname{Cov}_\pi(\operatorname{vec}B_C).
\]
再取完整 trace，得到 \(\sum_\ell\|K_{k,\ell}\|_{\rm HS}^2\le\|\Sigma_k\|_{\rm op}V_k\)。这一 covariance block 的 PSD 来自 covariance 定义，与 \(B_C\) 自身是否 PSD 无关。

交换 ordered labels \(j,\ell\) 是 tensor 范数等距，故
\(\|\mathcal J_k\|^2=\|\mathsf K-\mathsf K^{\rm swap}\|^2\le4\|\mathsf K\|^2\)，完整证明 CCS8。没有删去 coincident labels，也没有把 \(\|\Sigma_k\|_{\rm op}\) 当作 \(\operatorname{tr}\Sigma_k\)。

本审票将正文 §4 的标量测试 \(a_k\sqrt{V_k}\) 记作 \(\mathsf F_k\)，避免与开头固定 source potential \(F=Gw\) 混淆；正文是局部 bookkeeping 定义，不重新定义适配中的 \(F\)。这里的条件方差 \(V_k\) 也不同于旧 RSM 的矩阵记号 \(V_k=a_k\bar B_k^0\)。数学对象从上下文明确，不需修改冻结稿。

若所有原支持组件矩阵相同，则 \(V_k\) 和 \(K_{k,\ell}\) 恒零。否则有限 \(z\) 时每个支持组件的 \(\pi\) 权严格正，恒有 \(V_k>0\)，故平方根平滑。由
\[
V_k=\tfrac12\sum_{C,D}\pi_C\pi_D\|B_C-B_D\|_{\rm HS}^2
\]
及固定有限模型中有界的 component scores，可直接确认 \(\mathsf F_k\) 和一阶导数具有足够的有限模型包络；实际 Gaussian-mixture 积分有限。没有把该包络常数冒称跨体积一致。

乘 CCS8 by \(2\beta_ka_k^2\) 后，
\(\mathcal J\le8\sum_k\beta_kE[\|\Sigma_k\|_{\rm op}\mathsf F_k^2]\)。
再代 CCS7，准确得到 CCS9 的 \(16\mathfrak a_\rho\) 和 \(8[\rho\log2+2\mathfrak b_\rho]\)。只用固定非负 \(\beta_k\)，不需其和为一。**CCS9 继承 CCS7 的 \(0<t\rho<1\) 域**；零时刻可单独延拓。PASS。

## 7. 原 \(\Pi_0\)、逆 Gram 和初始方差：CCS10

有限 variance 恒等式给
\[
a_k^2V_k
=\tfrac12\sum_{C,D}Q_k(C)Q_k(D)R_C^2R_D^2
                  \|B_C-B_D\|_{\rm HS}^2 .
\]
乘 \(\beta_k\) 并使用原 \(d\Pi_0=\beta_kg\,dQ_kdQ_k\)，严格得到 CCS10。每对完整分量都含活跃根，\(B_C(k,k)=B_D(k,k)=q_k\)，其他 entrywise products 非负，因此 \(g\ge q_k^2>0\)。这里的 \(g^{-1}\) 只在原有限和内与一次 \(g\) 取消；没有孤立上界或换成独立组件对。

零时刻 \(a_k=1,\pi=Q_k\)，并且原全 normalizer 使
\(\sum_k\beta_k\|\bar B_k^0\|_{\rm HS}^2=1\)。
所以
\[
\mathcal V(0)=\sum_k\beta_kE_{Q_k}\|B_C\|_{\rm HS}^2-1.
\]
此 quantity 非负，因为它是 variance 和；本稿没有证明其统一有界或发散。它与 PT 的 \(E_{\Pi_0}\tau_C\) 不同：后者仍带原 Gram pair 权，不能仅凭初始 trace theorem 删除该权并界定前者。CCS10 的所有正时间积分保持 CCS3 的原共同密度。PASS。

## 8. 完整 signed placement：CCS11

直接回读 RSM19–20 与 GCL15–25。RSM 的完整表达式为
\[
\widehat{\mathcal R}_{\rm cov}
=2\sum_k\beta_kEa_k^2
 [4\|\mathcal J_k-\Xi_kz\|^2
  -\gamma_k\|\widetilde B_k\|^2
  -\langle\widetilde B_k,K_k-K_k^0\rangle].
\]
完整平方上界
\(\|\mathcal J_k-\Xi_kz\|^2\le2\|\mathcal J_k\|^2+2\|\Xi_kz\|^2\)
保留交叉项费用。根据正文的 \(\mathcal J=2\sum\beta Ea^2\|\mathcal J_k\|^2\) 与原 \(\mathcal B_\Xi=2\sum\beta Ea^2\|\Xi_kO_t\|^2\)，正项系数恰为 \(8\mathcal J+8\mathcal B_\Xi\)。两项原 signed contraction 均以 \(-2\sum\beta Ea^2[\cdots]\) 留下，正是 CCS11。

\(\gamma_k\ge0\) 是旧事实；对 \(K_k-K_k^0\) 没有新符号假设。GCL17 的原 actual linear-\(\Xi\) 费用是旧支付。CCS9 可放入该式，但其 \(\mathcal V,\mathcal D_V\) 没有被原 \(\mathcal L\) 或原质量一致控制，两个 signed 累计项也未闭合。此票不从 CCS11 推出 MC9、一般 \(\mathcal L(t)\) 或 moving tensor 上界。PASS。

## 9. 实际来源读深、查重和身份

| 载体 | 本票新发生的实际阅读 | 采用范围 |
|---|---|---|
| CCS main / freeze | 全部 167 / 128 LF，分别单次完整返回 | 新候选全部数学、形成与来源记录 |
| RNI main，Git f7bd97afd6de89691fccdbd9423349349b25c9e7 | 1–205、206–222；实际覆盖 1–222/401 LF | 原 law、root ceiling、cap、inverse-\(a\)、RNI13；未称本次新全文 |
| RSM main，Git 1a0b41d865925f753af3441fa7a9a51eb1f84cb4 | 1–160、165–282，随后补 161–164、283–311；全文 311 LF | 原 full normalization、完整专门熵证明及 retained curl |
| RSM actual acceptance，Git da7d5439f8b7b8e5c935fafac8df6eb2f2badac8 | 单次全文 101 LF | 既有 finite-energy 与终端可积性解释，旧一票闭环 |
| GCL main，Git 172f11e05bc5c3ea687713560377c86e0fd31956 | 140–270/285 LF | 已付 \(\Xi\) block、完整 cross term 和未付范围 |
| BGL main，Git 9e89dd7c81c5cdc5384a6658eaf08d8d86b242f5 | 仅关键词返回的离散原文窗口，含 BGL12/17 与 §7 cost 限界 | 核对正文 finite-block-cost 的有限查重描述，非新全文或 theorem 采用 |
| PT main，Git 6b9f4486d0e2a17ffb6bf0d67561368698dff9c0 | 仅关键词返回的开头至原文约 127 行的离散窗口，含 PT1–8 | 核对 initial-\(\Pi_0\) 域与 trace normalization，非全稿或新审查 |
| 其余 author-freeze 所列载体 | 元数据与身份核验；不冒称本票新阅读全文 | 确认冻结来源绑定，不能自动继承作者源读深 |

正文和 freeze 的作者实际自读、PT/BGL/GDB/GMR 阅读叙述是其自身来源账。我核对其内在一致性，并对上表真正使用的数学直接读源重建；没有把作者的 587/484/135 LF 等转记成我的阅读全文。BGL actual acceptance 本票也未另定位或读取，不能称完整新采用。公开 compare 的 300 paths 截断及 README 片段范围明确保留。

DSS 的有限任意实场 Corollary 1.3 和 classical LSI/entropy 在旧 RNI/RSM 中有已接受的范围；本票没有重新打开外部论文，也没有宣称整篇 primary 复核。RSM 的专门 LSI 常数与证明本次实际全文重读，足够核定 CCS7 的系数。Gaussian completion、Jensen/Tonelli、covariance Cauchy–Schwarz 均保留经典归属。

CCS 的新增组合是逐 component 半凸性加原 root 全实场 ceiling 得方向指数界，进而给条件 score covariance 及其 actual varying-test multiplier。没有全库或全球首创判定。PT/BGL 只作有限查重，不是 CCS4–11 的证明前提。未打开作者其他 forming 稿或本线程其他未交付审票。

## 10. 终局边界与冻结程序

逐项 PASS CCS1、2、3、4、5、6、7、8、9、10、11 及其间全部未编号说明。特别保留算子范数与 HS trace、零时刻真实值与不锐上界、严格时间/矩参数域、固定有限模型包络与公共常数的区别。没有用 uniform finite-energy 结论替代未付的 \(\mathcal V/\mathcal D_V\) contraction。

原 \(\mathcal M_1(t)\)、CCS10 的 variance/energy 及 RSM22 的完整 signed 累计输入仍 OPEN。无新的无限 current/Gram law，通过、all-real scaling、moving tensor 或正 normalized 第四振幅结论。原题的固定纯幂、全实网格、全部实 Schwartz 混合矩、非 Gaussian、OS/cluster 和完整有限像 Möbius/SCT 不缩减。

本票写作前已核 author-freeze 的 main 加 29 input_objects，共 30 个不同绑定旧路径，所有七项身份匹配；2026-10-12T22:19:10.041998+00:00 记录为 0 mismatch。freeze 自身另与正式指定身份匹配。最终全文 self-read、再次全对象守卫和两件新审查对象身份将在真实完成后通过 delivery/正式消息交付，不在此预签未来动作。

仅新写此完整票及其 review-delivery JSON；未修改候选、author-freeze、任何旧链、repo/stage/remote/peer/shared 或 AGENTS2。没有数学程序、CAS、模拟或数值/符号 checker；uv Python 只处理文本、JSON、路径、字节、时间和 hash。实际作者接受及 root 采用须由各自亲自完成，本票不代签。
