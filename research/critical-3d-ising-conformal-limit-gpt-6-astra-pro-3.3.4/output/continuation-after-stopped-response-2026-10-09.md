# Ising 3.3.4：停止响应检查点之后的研究接续

2026-10-09 UTC。Unit 保持 **Ising 3.3.4**。本记录汇总两项已发布的数学检查点、后到成果的实际读域与下一处原始缺口，不增加新数学定理或独立审票。后到来源固定在 main **275cd8091581d33979283ec4f9c8914fe126da52**；其完整树有 15017 个叶节点，本 unit 的 1014 个既有叶与本轮已核发布结果一致。逐件身份和读域见[来源与接续账](../input/continuation-after-stopped-response-2026-10-09.json)。

## 1. 原始目标保持完整

[原题](../input/problem.md)要求固定零场、单位最近邻耦合、精确临界自由 Gibbs 态，证明存在固定 \(c>0\) 与 \(\Delta_\sigma\in(1/2,1)\)，使
\[
\Phi_a(f)=c\,a^{3-\Delta_\sigma}\sum_{x\in\mathbb Z^3}\sigma_x f(ax)
\]
沿全部实数 \(a\downarrow0\)、不取子序列地在 \(\mathcal S'(\mathbb R^3)\) 收敛；所有实 Schwartz 混合矩同时收敛。极限须非高斯，满足完整标量 OS 公理及聚类；离开碰撞点的核须光滑，\(S_2(x,y)=|x-y|^{-2\Delta_\sigma}\)，并满足全部允许有限点域上的 Möbius 协变，包括特殊共形变换。

**原联合命题仍为 OPEN，既未证明也未否定。** 已有相对方差归一、条件矩传递及 Schwartz 尾控制继续按原假设采用；它们没有给出所要求的固定纯幂与全实网格唯一极限。

## 2. 本轮已经实际发布的结果

| 检查点 | 数学研究提交 | 实际发布收据 | 完整研究文件回读 |
| --- | --- | --- | --- |
| HC：加权首击与确定窗口覆盖 | [f40a96d](https://github.com/TheorySwampland/ising-model/commit/f40a96d2e8ed86a63cc9374f7c8b7a405cbae7f2) | [1fb9990](https://github.com/TheorySwampland/ising-model/commit/1fb99908b04c69c68ff083776abdfa4c26db736d) | 15 件，290273 B |
| STC：停止响应尾费用 | [bcf94e6](https://github.com/TheorySwampland/ising-model/commit/bcf94e617514f990df518a3ae4e7cd43cb5e6443) | [6863c9f](https://github.com/TheorySwampland/ising-model/commit/6863c9fbbee0d40971e5a07b8b0648c7583e45ac) | 12 件，195779 B |

各检查点均经过一份完整非作者数学审查和独立报告转录核对；转录、方向、形成、旧来源审查不增加该定理的独立票。上述全部文件均在实际提交后以不限定行范围的读取逐件取回，与冻结原 UTF8 及 bytes/LF/CR/Git blob/SHA256 完全相同。两个实际收据也已分别全文验证。所有写入限本 unit 的新路径，父树已有叶全部保留。

### 2.1 HC 支付的接口及其范围

本节保持完整 Gaussian \(w_R(z)=e^{-|z|^2/(2R^2)}\)、\(X_R=\sum_z w_R(z)\sigma_z\)、\(V_R=EX_R^2\) 与 \(\delta_R=(3V_R^2-EX_R^4)/(2V_R^2)\)。实际损失是 \(d_k=1_{\{k<\nu\}}(L_k-L_{k+1})\)，其总和至多为原初始存活密度。

[HC 报告](continuation-weighted-first-hit-and-window-coverage-2026-10-09.md)、[主稿](../work/weighted-first-hit-and-window-coverage.md)及[完整审稿](../work/review-weighted-first-hit-and-window-coverage.md)保留同一原 \(P\)、proper \(Q\)、名义两色政策、实际第二源及同时停止的似然分母。令 \(c_R=3-2\delta_R\)、\(\lambda_R=E(X_R\sigma_0)\)、\(\theta_k=L_k/\mathcal R_{k\wedge\nu}\)。对已规定的可预测 \(0\le b_k\le1\)，首次在查询前时钟 \(\mathcal A_k\le h\) 命中严格 hazard \(\lambda_Rv_kb_k/w_R(z_k)>\epsilon\) 的时刻为 \(\sigma\)。HC6 给出
\[
I_R^{\le h}(b)
\le \frac{c_R\epsilon(h+1)}{\lambda_R}
+c_R E_Q[\theta_\sigma;\sigma<\nu].
\]
右端第二项仍需在同一指定序列上估计；式子没有制造缺陷塌缩序列或证明固定尺度族交会。未来原 \(P\) 完成分数先在 \(P\) 下作有界支配，未通过停时密度换成 \(Q\) 未来。

HC 也核明两处方法范围。固定 \(H_A\) 上源平方粗界产生的数值上界不能仅靠选择阈值趋零；这不是实际费用的正下界。现有 APC 确定分离立方窗在 \(m/R\to\infty\) 时所覆盖的原四标记质量趋零；已有 \(\lambda_R/R\to\infty\) 使直接放大到 \(m\asymp\lambda_R\) 落入该限制。这只针对该确定窗合同，不是否定其他区域选择或原始付款目标。

### 2.2 STC 支付的是整个进入后区间

[STC 报告](continuation-stopped-current-response-tail-2026-10-09.md)、[主稿](../work/stopped-current-response-tail.md)及[完整审稿](../work/review-stopped-current-response-tail.md)把已有 CE 局部漂移应用于原观察停时。对任意已观察的停时 \(\sigma\)，准确收支保留
\[
J_\sigma+G_\sigma+E_P[1_{\{\sigma<\nu\}}L_\nu\chi_\nu]
=E_P[1_{\{\sigma<\nu\}}L_\sigma\chi_\sigma]+D_\sigma,
\qquad 0\le D_\sigma\le\ell_R\le\delta_R.
\]
\(G_\sigma\) 是非负的预测 heavy 分支差费用，终端势也非负；简化上界没有声称这两项已经小。

令 \(\sigma_\rho=\inf\{k<\nu:\chi_k\le\rho\}\)、\(0\le\rho\le1\)。对原保留分数 \(0\le e_k\le1\) 和原未来完成分数 \(0\le B_k\le1\)，
\[
E_P\sum_{\sigma_\rho\le k<\nu}d_ke_k\chi_kB_k
\le c_R\rho+\ell_R\le3\rho+\delta_R.
\]
这覆盖第一次低响应入口后的整段 pre-\(\nu\) 费用，允许源后来重新出现。第一色源为空时的零响应情形也包含在内，但 proper \(Q\) 的相应第一源仍为 \(xy\)，实际第二源没有改成真空。

**制造入口的第 \(\sigma_\rho-1\) 个回答仍在进入前部分。** 入口存在概率、到达的自然时钟、进入前费用均未由尾界支付。若零响应只在 \(\nu\) 才出现，受控尾部为空。STC6 对 \(b=e\chi\) 还把 HC 首击项收窄为 \(c_RE_Q[\theta_\sigma\chi_\sigma;\sigma<\nu]+\ell_R\)；所需小量条件依然未证，且须在同一指定 \(R_n\to\infty\)、\(\ell_{R_n}\to0\) 的序列上：先固定 \(L\)，取 \(\limsup_{n\to\infty}\)，再令 \(\epsilon\downarrow0\)，最后结合 LC 晚界令 \(L\to\infty\)。

## 3. 后到 CET 与 NWA：近似误差已改善，原费用仍在输出中

peer 3.3.3 的[第132批 CET 报告](https://github.com/TheorySwampland/ising-model/blob/c25e2dd9b59b8a53287fd802adf69c496131ef8d/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/output/continuation-separated-cycle-completed-clock-2026-10-09.md)给出较弱协方差包络下的 proper-\(Q\) 根矩。在同一个既有 \(E_\eta\)、\(0<\eta<1\) 上，同时使用原两对先验的似然矩和原 proper-\(Q\) 根矩，得到平方查询前 Gaussian 时钟下的完成误差趋零。例如 \(E_{1/2}\) 上一组固定参数给 \(O(R^{-1/63})\)。它保留严格阶数端点、实际已答损失和不同的 \(P/Q\) 完成律。

这里不能继续把该特定完成误差笼统列为未付；也不能把它当作原完成 score 的消失。root 直接读取的 NWA21 仍把模拟目标写成
\[
\widehat I_R
=E_{P_R}\!\left[(1-f_R)\sum_jd_jb_j\right]
+\int \mathbf1_{\{x\ne y\}}\frac{c_Ru h_U}{z}
                   \sum_jd_jb_j\,dQ_R.
\]
第一项仍含原 \(P_R\) 的完整目标费用。完整 \(Q_R\) 与 \(P_R\) 可互相奇异；未来 score 在新支持上须固定合法可测延拓。这是显式统计核的分支恒等式，没有把原 \(P_R\) 未来通过 stopped RN 换成 \(Q_R\) 未来。

把原进入前指标加入 \(b_j\) 仍是同一个未受控主项。固定 \(\mathcal A_j\le L\lambda_R\) 的 score 本来有界，NWA 的零次权误差已适用；平方时钟改善不会额外给它一个消失的因子。STC 支付进入后尾，CET/NWA 支付比较误差，两者目前仍把研究指向原进入前主项。

本轮 root 完整读 CET 报告，直接选读 NWA 的原法则、误差测度、NWA21及 CET23–31；native 完整读取两主稿和两审稿，scale 完整读取 CET 冻结主稿、canonical 和审稿。各人的读域单列，不继承为 root 的全文或祖先阅读；本记录不新增 CET/NWA 独立审票。

## 4. 尺度交会：旧成果更强，剩余量要写准确

完整复读[HS 第28批主稿](../work/h-family-scale-interface-batch28.md)和[审稿](../work/review-h-family-scale-interface-batch28.md)后，确认已有结果是：某个固定有限 \(A\) 的最大 \(\mathcal H_A\) 无界；若实际 \(J_n/\sqrt n\) 有界，则更早 DS 与 HS 已给所有充分大实尺度的固定族覆盖。实际临界态是否处于该有界分支尚未证明。

peer 3.3.5 的旧 GW 已有
\[
\delta_r\le C_7(R/r)^7\delta_R,\qquad
\delta_{bR}\le64\,\delta_R^{1/(2b^2-1)}
\]
及对应双向增长窗口。此次重新推到的十二次方弱界早已被 GW 覆盖；Duminil-Copin–Panis 原不等式导出的 \(\limsup\lambda_R/R^{3/2}>0\) 也已由固定 \(H_A\) 无界性蕴含。两者均未作为新成果冻结或发表。

后到 base unit 的 P54 又利用**同一实际上一严格记录区间**，对其既有 \(\mathscr E=\mathcal E_{1/2}\)，在充分大 \(R\notin\mathscr E\)、\(i(R)\) 为不超过 \(\lfloor\log_2R\rfloor\) 的最后一个严格记录时得到
\[
\delta_s\le C(R/s)^4\delta_R
\quad\text{于上一记录区间 }s\in[2^{i(R)},2^{i(R)+1}).
\]
这是其已报告完整新审的限定结果；一般平移体积和旧七次方机制继续归 GW。新的四次方仍留下
\[
\delta_R\bigl(R/2^{i(R)}\bigr)^4
\]
沿任意实际小缺陷序列是否趋零的缺口。原记录的半开右端不能填上；单有 \(2^{i(R)}\ge cR^{1/3}\) 不够。

因此，固定族上的矩、某族无界、正下对数密度和相邻尺度比较各有作用，但未给出任意指定坏序列的所需交会。不同记录族不能同名替换。HS 的谱校准没有构造原 Ising 四点张量或 current 法则，不能报成原模型反例。

## 5. 最新原物理输入及有限查询进展

固定后到版本中的两个 peer333 报告也已完整读入，仍限报告层接续：

- [L/NPF](https://github.com/TheorySwampland/ising-model/blob/275cd8091581d33979283ec4f9c8914fe126da52/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/output/continuation-physical-spin-resampling-and-terminal-prediction-2026-10-09.md)：L 对可见双原自旋给出真正共同统计核及两侧精确误差；未付的是条件源概率 \(r_C\) 的小值尾及其与实际记录 TV、完成权的联合控制。NPF 已付原普通完成后的全池接触和新采样自由场的完整非线性预测上界；它没有把新终端自由场识别为原 selected-spin 条件律。报告另明确采用 NWA 的特定完整 colored-FK 核的完成误差，不能遗漏该改善。
- [VSE](https://github.com/TheorySwampland/ising-model/blob/275cd8091581d33979283ec4f9c8914fe126da52/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/output/continuation-visible-domain-energy-self-averaging-2026-10-09.md)：在“两个副本各自都同色”的原可见图 \(D\) 上，可见连接能量 \(d_R\) 沿全部实尺度在 \(L^2\) 收敛到 \(\Theta^2/4\)，原源偏置证书也收敛到同一值。这里 \(\Theta\) 为该原图的根无限簇概率，是否为正未定；没有有效 arm 率、总 \(o(\delta_R)\) 记录误差或所需 completed-weight 付款。

base unit 的[最新报告 P53–P55](https://github.com/TheorySwampland/ising-model/blob/275cd8091581d33979283ec4f9c8914fe126da52/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/output/ns-path-retention-and-projected-attachment-2026-10-09.md)已把 P53 原 crossing 信息费用下界、P54 记录区间比较和 P55 三种物理完成费用的有限查询付款分别列为经过完整新审的结果。

P55 在原 \(\Lambda_R=\delta_R^{-\theta}\)、\(0<\theta<1\) 下，对 \(J_R=\lfloor\delta_R^{-a}\rfloor\)、\(0<a<1-\theta\) 支付 \(k<J_R\) 的部分；同一原实验的大 Gaussian 时钟尾继续由既有 LC 支付。其剩余中段为
\[
k\ge J_R,\qquad \mathcal A_k\le B\lambda_R.
\]
这保留真实第二源、剩余删边图及源/外部因子。物理 score 有界并不自动说明它逐点受 STC 的 \(\chi\) 权控制；在完整原系数识别之前，本记录不把两个不同费用的未付区间擅自取交。有限查询指数不是全 \(\lambda_R\) 窗口，也不假设所需小缺陷序列存在。

## 6. 接着研究的具体对象与操作状态

下一步优先针对**原完成测度下查询索引已经大、Gaussian 时钟仍处于 \(O(\lambda_R)\) 的中段**，追踪实际剩余 current、源逆因子和逐查询耦合；在可证明是同一 \(\chi\)-加权费用时再使用 STC 的进入后付款。另一处明确对象是 L 的实际小条件源概率尾。固定尺度族交会仍需单独的真实模型论证。继续增加矩阶数、改写已付标量传播或重命名模拟输出主项，都没有提供这些缺口的上界。

B45/B46 保持此前已记录的未完成状态。对 B45 cell783 的工具等待已被明确终止，其底层执行和可能写入仍 UNKNOWN；后续最小探针返回执行环境离线。16:13:11 UTC 对 B45 四 formal、submitted-identities、NAV 六个既记 SHA 的只读 fetch_blob 全部返回404，scale 保留的审查 checkpoint 也没有六件完整原字节载体。没有拼接重建或宣布终审通过。B46 原 APC 主稿/审稿的已完成 stage1 保留，正式整理、来源准备读回和发布仍未完成。

已有 ENTRY/README 等导航保持原文，未以新记录覆盖待核旧批次的导航工作。本记录使用独立新路径，记录实际证据、已排除的重复路线及后到范围；数学程序、枚举、模拟、符号计算和收到 helper 的执行均为零。新文档的实际发布提交与完整回读由随后真实收据给出，不在此预填。

**本轮可确认的新增付款是 HC 的首击接口与 STC 的完整进入后尾预算。原始非高斯共形全极限尚未解决。**
