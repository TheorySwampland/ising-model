# 第98批：原始记录与完整 quotient 的定量源信息分离

## 结论及审查状态

本批采用 [RQS 完整证明](../work/raw-quotient-source-information-separation.md)及其[完整非作者审查](../work/review-raw-quotient-source-information-separation.md)。retained_profile_continuation 已完成全部 RQS1–24 与未编号论证的非作者审查，PASS、零项必修修改；两份审稿及两份作者原件于 2026-10-09 01:08:36 UTC 实际全量读回一致。作者为 current_six_degree_continuation 与 root；root 是实质共同作者，不计独立审查票。

在同一个原临界 Ising 双副本、同一完整 Gaussian 源、共同随机平面高度和原 Gaussian 噪声下，RQS 给出一个定量区别：原始记录渐近保留两源输入的全部总变差；完整幅值／乘积符号 quotient 对同一源标签的总变差趋零。原始记录的总变差下极限至少为 \(1/3\)，因此一个共用的、源标签无关的 quotient-to-raw 重建核不能同时逼近两源实验，其最大总变差误差下极限至少为 \(1/6\)。

这些结论沿原 SQ，使用下述小固定平方剂量条件；没有另加原四阶缺陷趋零假设。它们明确了一个观察变换的信息损失，未解决[原始联合问题](../input/problem.md)：原模型的非 Gaussian 共形极限及其全实 mesh、固定纯幂、唯一 \(\mathcal S'\) 法则和全部 Schwartz 混合矩、OS／聚类及完整 Möbius／SCT 要求仍为 OPEN。

## 1. 两源与观察保持在同一个空间

令
\[
X=\sum_z e^{-|z|^2/(2R^2)}\sigma_z,\quad
X'=\sum_z e^{-|z|^2/(2R^2)}\tau_z,\quad
V=EX^2,\quad x=X/\sqrt V,\quad x'=X'/\sqrt V,
\]
其中 \(\sigma,\tau\) 是两份独立原临界自由态。两份源先验相对原双副本的密度为
\[
h_\pm=\frac{(x\pm x')^2}{2}.
\tag{98.1}
\]
原零场对称性和独立性给 \(E h_\pm=1\)。两种假设使用完全相同的观察核与位置核。

写 \(z=(s,u)\)、\(g_s=e^{-s^2/(2R^2)}\)、\(\zeta_u=e^{-|u|^2/(2R^2)}\)。共同有序高度列表 \(S_1,\ldots,S_M\) 独立取自 \(p_s=g_s/\sum_tg_t\)，并保留为观测 metadata。重复高度在一个副本内观察同一组物理自旋，但各复制噪声独立。自然平面率为 \(q_u=\zeta_u/\Lambda_R\)，不多乘一个高度因子 \(g_s\)。

每个复制点记录
\[
Y_{j,u}=\sqrt{\alpha q_u}\sigma_{(S_j,u)}+N_{j,u},\qquad
Y'_{j,u}=\sqrt{\alpha q_u}\tau_{(S_j,u)}+N'_{j,u}.
\]
\(\mathcal Y\) 为两份完整 raw 记录及全部高度；\(\mathcal Z\) 为同一记录的所有绝对值、符号乘积和高度。它们包括整个无界切向平面和全部复制点。

对任意记录 \(\mathcal O\)，定义
\[
m_{\mathcal O}=E[(x^2+x'^2)/2\mid\mathcal O],\qquad
d_{\mathcal O}=E[xx'\mid\mathcal O].
\]
两源输出密度恰为 \(m_{\mathcal O}\pm d_{\mathcal O}\)，故
\[
{\rm TV}(P_+^{\mathcal O},P_-^{\mathcal O})=E|d_{\mathcal O}|.
\tag{98.2}
\]
等概率源标签的共同输出密度为 \(m_{\mathcal O}\)，其平方后验信息是
\[
\Theta_{\mathcal O}=E[d_{\mathcal O}^2/m_{\mathcal O}],
\]
在零密度处记零。这里的期望写在原输出参考下，但表达的正是源偏置混合实验的信息。

## 2. 从原均方恢复到两源总变差

[RLS](../work/random-natural-plane-recovery-and-section-mass.md)的既有完整 Gaussian 估计器给所有固定实 \(R\)、有限 \(M\)、正 \(\alpha\) 的精确风险
\[
\eta_R(M,\alpha)
=\frac{W_1^2K_0-V}{MV}
+\frac{W_1^2\Lambda_R W_2}{M\alpha V}
\le \frac{D_R(1+\alpha^{-1})}{M}.
\tag{98.3}
\]
\(D_R\le D_*\) 沿同一 SQ；正文重建抽取高度的方差与原通道噪声方差，未假设不同物理层的自旋独立。

固定足够小的 \(\gamma>0\)，对任意确定的有限整数 \(M_R\to\infty\)，取
\[
\alpha_R=\gamma/\sqrt{M_R},\qquad
\eta_R\le D_*(M_R^{-1}+\gamma^{-1}M_R^{-1/2})\to0.
\tag{98.4}
\]
总自然剂量 \(M_R\alpha_R=\gamma\sqrt{M_R}\) 发散，平方剂量和保持为 \(\gamma^2\)。这直接代入有限尺度恒等式，不是从固定 \(M\) 的极限抽取未支付的对角线。

设 \(\ell_R=E|x|\)。原非负源的四标签 first-root 界给 \(Ex^4\le3\)，由 Hölder，
\[
1=Ex^2\le(E|x|)^{2/3}(Ex^4)^{1/3},\qquad
\ell_R^2\ge1/3.
\]
完整输入两源的总变差正好是
\[
{\rm TV}_{\rm input}=\tfrac12E|h_+-h_-|=E|xx'|=\ell_R^2.
\tag{98.5}
\]

令 \(\widehat x,\widehat x'\) 为两份 RLS 估计器，并规定 \({\rm sgn}(0)=0\)。取 raw 测试
\(T={\rm sgn}(\widehat x){\rm sgn}(\widehat x')\)。
**先在原未倾斜法则下对共同高度列表条件化**，两份自旋／噪声实验才给
\[
E_+T-E_-T=2E_{\mathbf S}c_R(\mathbf S)^2,\qquad
c_R(\mathbf S)=E[x\,{\rm sgn}(\widehat x)\mid\mathbf S].
\]
不用源倾斜之后的均方恢复界。逐点有
\[
0\le |x|-x\,{\rm sgn}(\widehat x)\le2|x-\widehat x|,
\]
同时 \(|c_R|\le\ell_R\)。总变差的有界测试表述与数据处理于是给
\[
\boxed{\;
0\le\ell_R^2-{\rm TV}(P_+^{\mathcal Y},P_-^{\mathcal Y})
\le4\ell_R\sqrt{\eta_R}\le4\sqrt{\eta_R}.
\;}
\tag{98.6}
\]
即使 \(\ell_R\) 本身没有极限，raw 信息与输入信息的差仍趋零；特别地 raw 总变差下极限至少为 \(1/3\)。

## 3. 同一 quotient 的真实后验确实趋零

局部共同反转两输入自旋不会改变两个输出的绝对值与符号乘积之条件法则。因此 \(\mathcal Z\) 的核只依赖实际 overlap \(\omega=\sigma\tau\) 及高度列表；复制噪声独立，重复位置仍合法。于是
\[
m_{\mathcal Z}=E[m(\omega)\mid\mathcal Z],\qquad
d_{\mathcal Z}=E[d(\omega)\mid\mathcal Z],
\]
恰为第97批 [QAB](../work/complete-physical-quotient-small-squared-dose.md)及[完整独审](../work/review-complete-physical-quotient-small-squared-dose.md)控制的原实验，原源和原 \(V\) 一致。

取 QAB 强端剂量 \(\beta_j=36\gamma/\sqrt{M_R}\)。小固定 \(\gamma\) 保证
\(S_2^+=36^2\gamma^2\le b_*\)；同 SQ 的 \(\Lambda_R\ge c\sqrt R\) 保证单坐标强端条件最终成立，且对 \(M_R\) 和所有高度一致。QAB 的完整记录估计给
\[
E d_{\mathcal Z}^2\le C\gamma^2/R^2,\qquad
E(m_{\mathcal Z}-1)^2\le C\gamma^4/R .
\]
因此
\[
\boxed{\;
{\rm TV}(P_+^{\mathcal Z},P_-^{\mathcal Z})
\le C\gamma/R\to0,\qquad
\Theta_{\mathcal Z}\le C(\gamma^2/R^2+\gamma^4/R)\to0 .
\;}
\tag{98.7}
\]
这是已支付真实分母和全部次数后的完整 quotient 结论。原 raw 记录的方向信息没有被假定可从 quotient 恢复。

相反，\(Em_{\mathcal Y}=1\) 与 Cauchy–Schwarz 给
\[
\Theta_{\mathcal Y}\ge(E|d_{\mathcal Y}|)^2,\qquad
\liminf\Theta_{\mathcal Y}\ge1/9.
\tag{98.8}
\]
两边均采用同一等概率两源标签及其各自正确的共同输出法则。

## 4. 共同重建核的误差下界

若 \(K_R\) 是从完整 quotient（含高度）生成 proposed raw 记录的单个 Markov 核，并对两种源标签共用，令
\[
e_R=\max_{\pm}{\rm TV}(K_RP_\pm^{\mathcal Z},P_\pm^{\mathcal Y}).
\]
三角不等式与数据处理给
\[
e_R\ge\tfrac12\bigl\{
{\rm TV}(P_+^{\mathcal Y},P_-^{\mathcal Y})
-{\rm TV}(P_+^{\mathcal Z},P_-^{\mathcal Z})\bigr\},
\qquad \liminf e_R\ge1/6.
\tag{98.9}
\]
这个量词要求同一个核同时适用于两源实验；不涉及只模拟未偏置原 raw 边际的任务。

## 5. 对继续研究的意义与来源边界

RQS 把此前必须核对的 raw／quotient 区别落实为同一个原 Ising 实验的定量信息差。在使用不同观察方式连接 current、反射、停止协议或平面重建时，所需的是同一法则下有证明的信息传递；单独的 quotient 上界与 raw 下界不能自行形成原模型的矛盾。

本批完整尾部与过限顺序是固定 \(R\) 的真实自由态和可和源、完整 Gaussian 噪声级数、完整 quotient 条件投影，再变化同一 SQ 上的 \(R\)。共同高度可取任意整数、可重复；不把带源法则下的层条件独立作为前提。局部源矩及 RLS 风险保持其原来源，新的贡献是两源的共同 metadata 有界测试、加权符号稳定性、输入总变差趋近及相应重建误差。

同期另一作者 QP／FQP 已给更宽平方预算下的完整 quotient 控制，本批保留其归属；RQS 当前使用的是第97批 QAB 的明确小剂量估计，不把后见来源写进原冻结稿。将更宽预算接入固定单层强度的 raw／quotient 分离，是后续可检验的接口，未在本批提前作为新受审结论。

[原串](../input/raw-quotient-intake/frozen-manuscripts.json)、[来源与角色](../input/raw-quotient-intake/source-identities.json)、[源审计](../input/raw-quotient-source-audit.md)和[本批清单](../input/raw-quotient-manifest.json)记录作者、实际审查及采用状态。[第97批成功回执](../input/publication-batch97.json)只记录已经发生的提交与全量读回；本批发表成功后另出实际回执。所有其他 unit 和本 unit 同期作者内容原样保留。
