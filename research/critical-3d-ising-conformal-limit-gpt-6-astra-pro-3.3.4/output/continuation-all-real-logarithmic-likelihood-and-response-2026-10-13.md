# 所有实尺度的原初始似然成本与真实 pooled response

**Unit：Ising 3.3.4；原完整非高斯共形标度极限问题仍为 OPEN。** 本批 [OLM 完整稿](../work/original-response-2026-10-13/all-real-logarithmic-original-likelihood-costs.md) 处理原临界最近邻模型的每个实半径 \(R\ge1\)。它在真正原初始似然、普通完成 pool 和源偏置 physical field 的同一联合律内，支付带明确对数尺度的混合成本，并将其用于既有可见 pooled sign/tanh 观测。没有假设 H/corridor、缺损趋零、异常指数存在、source cap 或半径子序列。

**发表前的并发来源校准：** 3.3.3 已在 `a320a011` 发表 [SPL 完整稿](https://github.com/TheorySwampland/ising-model/blob/9ccfb541d3f8a832137ec1d4a69ba93993e58c77/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/input/all-real-static-pair-and-first-power-costs/spl-author/all-real-static-pair-bounds-and-logarithmic-first-power-costs.md)。其 SPL16 有更强的静态上界，SPL23–26 已支付相同所有实尺度的一次幂对数矩和移动指数尾；其未编号早期估计也已有下列 (1)。这些共同结论保留 SPL 的先行归属，不能记为本 unit 首次付款。OLM 冻结稿保留独立有限测度插值推导的真实形成历史；本批采用范围是这一独立推导和与 BSC 真实观察的显式组合。后冻结来源补记与连续审查共同约束旧稿的“新增”措辞。

## 1. 保留原实验的尺度与似然

记 \(X_R=W_E/\lambda_R\) 为真正 ordinary completed pool 的 Gaussian 质量，\(\rho_R=\sum_CW_C^2/V_R\) 为完整 physical field 的分量平方质量。该 pool 包括原生成根及所有真实查询端点；没有改成另一种被筛选的 pool。采用任意原 precolor 权重 \(0\le j_R\le\xi_R\)，允许它依赖目标及原完成记录。

FPM 的原源对概率为 \(\pi_R\)，令
\[
 d_{ab}=\frac{F_R(a)F_R(b)}{V_RG(a-b)},\qquad
 \mu_R(a)=\frac{w_R(a)F_R(a)}{V_R},\qquad
 \mathfrak L_R=E_{\pi_R}d_{ab}^2=E_{\mu_R\otimes\mu_R}d_{ab}.
\]
这个精确原静态成本和目标求和公式归属 FPM。OLM 采用原始文献明确给出的经典临界界
\[
 \frac{c}{(1+|z|_\infty)^2}\le G(z)\le
 \frac{C}{1+|z|_\infty}\qquad(d=3),
\]
结合 Gaussian 行最大值及直接空间和，证明
\[
 1\le\mathfrak L_R\le C\frac{\lambda_R}{R}\le CR .
 \tag{1}
\]
经典界按 [Duminil-Copin–Panis, arXiv:2404.05700v2](https://arxiv.org/html/2404.05700v2) 的原模型定义与 (1.6)–(1.7) 作 statement-level adoption；没有把“若指数存在则 \(\eta\le1/2\)”替换成逐点 \(r^{-3/2}\) 下界，也没有声称已完整审查该外部论文。

## 2. 原联合指数估计的独立推导与先行范围

记
\[
 \ell_R=\log(e+\lambda_R/R)\le C\log(eR).
\]
OLM 以有限测度插值证明存在只依赖原固定模型的 \(c,C>0\)，使每个实 \(R\ge1\) 和上述每个实际 \(j_R\) 满足
\[
 \boxed{\quad
 E_{\overline P_R}\left[
 j_R\exp\left\{\frac{c(\sqrt{X_R}+\rho_R)}{\ell_R}\right\}
 \right]\le C .
 \quad}
 \tag{2}
\]
因此对任意固定 \(u,v\ge0\)，
\[
 E[j_RX_R^u\rho_R^v]\le C_{u,v}\ell_R^{\,2u+v},
 \qquad
 E[j_R1_{\{\sqrt{X_R}+\rho_R>t\ell_R\}}]\le Ce^{-ct}.
 \tag{3}
\]
这些是原有限测度下特定联合变量的成本与尾，不是任意事件的转移模量，也没有证明未缩放的 likelihood 一致可积或 \(E\xi_R^{1+\epsilon}\) 一致有界。

证明依赖三件已经给定并保留归属的原事实：FPM 的精确目标平均 \(r_{ab}\)，GRM 的所有实尺度 ordinary pool 平方根指数尾，以及 OFT/EL 的源偏置 field 指数尾。原 field 边缘是 \(\rho\,d\mathcal B\)，其中额外的 \(\rho\) 已实际支付。

SPL24 的原 \(\xi\) 权移动指数尾已经可推出这种对数缩放联合指数控制，SPL23/26 已明确给出 (3) 的矩与支配到 \(j\le\xi\) 的范围。本节不是更强于 SPL 的新端点；有限测度插值只是保存的另一条直接推导。

目标求和的次序是关键：先在非负式中丢 \(j_R\le\xi_R\)，再且只对不依赖目标的 pool/field 函数求和。由 \(E r_{ab}^2\le9\mathfrak L_R\) 得
\(E[\xi_R e^{a(\sqrt X+\rho)}]\le C\sqrt{\mathfrak L_R}\)；
随后在有限测度 \(\xi_R\,d\overline P_R\) 内以
\(1/(1+\log\mathfrak L_R)\) 插值，保留其质量 \(E\xi_R\le3\)，得到 (2)。不需要 pool 与 field 独立，也没有把目标相关的 \(j_R\) 直接求和掉。

## 3. 真正原始观测响应的统一误差

保留 BSC 已构造的两个真实副本、原 pool 每点独立 Gaussian 噪声、完整 hidden-\(j\) posterior 和可见测试。令
\[
 U=M_w^1M_w^2/V_R,\qquad
 Y_z^i(\alpha)=\sqrt{\alpha w_z/\lambda_R}\,\sigma_z^i+Z_z^i,\qquad
 T_i=\sum_{z\in E}\sqrt{w_z/W_E}\,Y_z^i,
\]
\[
 F_\psi=\frac{1+\psi(T_1)\psi(T_2)}2,\qquad
 \mathscr R_{\psi,R,j}(\alpha)=2E[j_RUF_\psi].
\]
\(\psi=\operatorname{sgn}\) 或 \(\tanh\)，
\(c_{\rm sign}=\sqrt{2/\pi}\)，
\(c_{\tanh}=E[\operatorname{sech}^2Z]>0\)。
测试可见性、原系数
\[
 \mathcal J_R(j)=
 E_P\frac{j_R\,E_N[M_w^1M_w^2M_{w1_E}^1M_{w1_E}^2]}
                 {\lambda_RV_RW_E}\ge0
\]
及其精确误差公式均归属 BSC/CMU；本批将已付的全部实尺度混合成本代入该实际误差：
\[
 \boxed{\quad
 \left|\frac{\mathscr R_{\psi,R,j}(\alpha)}{\alpha}
          -c_\psi^2\mathcal J_R(j)\right|
 \le C\alpha\ell_R^5,\qquad
 0\le\mathcal J_R(j)\le C\ell_R^3 .
 \quad}
 \tag{4}
\]
每一行 \(j_R\) 及原过程参数在剂量 \(\alpha>0\) 变化前固定。这里 \(\alpha\) 是观察噪声通道的剂量，不是原题的 lattice mesh 或纯幂规范化。

对任意给定的无界实半径族，若 \(\alpha_R\ell_R^5\to0\)，则
\[
 \mathcal J_R(j_R)\to0
 \ \Longleftrightarrow\
 \mathscr R_{{\rm sign},R,j_R}(\alpha_R)/\alpha_R\to0
 \ \Longleftrightarrow\
 \mathscr R_{\tanh,R,j_R}(\alpha_R)/\alpha_R\to0,
 \tag{5}
\]
且三者的正 \(\liminf\) 等价。显式取
\(\alpha_R=[\log(eR)]^{-5-\epsilon}\)，任意固定 \(\epsilon>0\)，适用于全部实 \(R\to\infty\)。这个结论来自实际趋零的加性误差；不要求 \(\mathcal J_R\) 一致有界。**它没有构造正 \(\mathcal J_R\)。**

whole-Gaussian absolute coefficient 仍仅得到
\[
 (2/\pi)\mathcal J_R\le\mathcal B_j
 \le C\ell_R^{3/2}\sqrt{\mathcal J_R}.
\]
对数因子可能增长，所以不能从这一比较额外声称 \(\mathcal B_j\) 与 \(\mathcal J_R\) 的所有实尺度消失或正 liminf 等价。若归一化为选择概率，所有误差必须再除真实 \(m_R=E_Pj_R>0\)；没有免费质量下界。

## 4. 相对于已有成果的精确增量与缺口

固定 CMU corridor 已有更强的不带尺度损失的混合矩，以及任意 \(\alpha_R\to0\) 的响应展开。它们保持原先归属。并发发表的 SPL 已先给 (1)–(3) 的共同付款，并以原两点定理的更完整分母得到
\[
 \mathfrak L_R\le C\{\lambda_R^2/R^3+\lambda_R^{3/2}/R^2\}
 \le C\lambda_R^{3/2}/R^2\le CR.
\]
本批不认领这些为首次。SPL 与 BSC 的真实原观察接口相容：令
\(s_R=1+\log_+(\lambda_R^{3/2}/R^2)\)，将 SPL23/26 的 \((u,v)=(2,1),(1,1)\) 直接代入 BSC 的实际误差，得到
\[
 \left|\mathscr R_{\psi,R,j}(\alpha)/\alpha-c_\psi^2\mathcal J_R(j)\right|
 \le C\alpha s_R^5,\qquad \mathcal J_R(j)\le Cs_R^3.
 \tag{6}
\]
因此 \(\alpha_Rs_R^5\to0\) 时同样有 (5) 及正 liminf 等价。这里 \(\log_+t=\max(0,\log t)\)；所有原 selector、hidden posterior、固定剂量前的行与实际质量分母限制均不变。该短推论是已发表 SPL 预算与已发表 BSC 观察的直接组合，完整来源和连续补充审查见本批后冻结记录；它不是新一般矩定理，也没有声称仓库以外或未读稿件范围的首次。

这条路线把“支付原响应展开中的上界成本”和“证明原宏观正量”清楚分开。余下需要同一实际保留行上的 \(\mathcal J_R(j_R)\) 正下界，或足以推出它的原同色 distinct-exterior 接触与质量分散几何。它不能由 pool 正质量、边界 coin 方差或上述尾上界自动得到。原固定异常纯幂与幅度、全部实 mesh 的同一个非 Gaussian 场及全部 Schwartz 矩、完整 OS/clustering 和 Möbius/SCT 仍未闭合。

与本 unit 同日 RA/TE 结果的关系也有限制：这里必须逐点有 \(0\le j_R\le\xi_R\)。RA 的完整附件 carrier \(j_F\) 一般没有这个支配；其合法初始尾投影不等于逐点支配。因此不能把 (2)–(4) 免费移用于完整 \(j_F\)，也不能据此宣布原高有效 allocation 的余费已支付。

## 5. 原局部几何的一项失败诊断

同批 [双接触诊断](../work/original-response-2026-10-13/local-double-contact-diagnostic.md) 将 PB 原 coin 机制与 CQA 已有条件颜色机制具体化到原临界立方格。两条相邻的长度 \(m\) raw rails 各有一个真实根端口；在明确的正概率有限整数记录与独立隔离 coin 条件下，两条 rails 的完整 Gaussian 质量可比，且 exterior distinctness 概率至少 \(1/2\)。然而其同色且加入根前仍分离的概率恰为
\[
 \tfrac12 e^{-2\beta_c m},
\]
因为同色时必须关闭全部 \(m\) 条真实接口边的 augmentation coins。相应根合并贡献为 \(\eta^2e^{-2\beta_cm}W_AW_B/4\)，\(\eta=1-e^{-2\beta_c}\)。两个真实端口本身不能支付这一外部合并损失。

这是已知原条件机制的支持性特化与失败路线记录，没有声称新一般公式，也不是原 annealed 响应的反例。所指定事件可能极稀少；其中 \(a=b\) 的空 nominal run 不提供正附件费，更不是 OLM 的假设或推论。可用的研究结论是：任何依赖 raw 路径或两个端口的正下界，都还须支付完整 exterior 增广后的**同色且仍分离**质量；不能仅检查两个 raw 块与质量可比。最新同行 OCP 的大 boundary-load 必要条件也没有单独支付此项。

## 6. 来源、审查与实际记录

完整形成关系、来源实际阅读深度和被拒绝路线见 [形成账](../work/original-response-2026-10-13/formation-source-and-failure.md)；不可变来源路径与 blob 见 [来源身份](../work/original-response-2026-10-13/source-identities.json)。作者的祖先阅读不自动算作新审查者阅读；根的草图初评和 primary statement 范围核验不是整稿独审。

OLM 冻结主稿 303 LF 已获[一份完整独立审查](../input/original-response-2026-10-13/complete-independent-review.md)，覆盖 OLM1–21 及全部非编号论证，数学必改0、阻塞0；[作者实际完整接收](../work/original-response-2026-10-13/author-reception.md)与[根接收](../input/original-response-2026-10-13/root-reception.md)分别记录实际范围。局部诊断另有[完整审查](../input/original-response-2026-10-13/local-diagnostic-review.md)和[作者接收](../work/original-response-2026-10-13/local-diagnostic-author-reception.md)，不作为 OLM 的第二票。

发表前必须连同采用的[SPL 来源及强尺度应用补记 v2](../work/original-response-2026-10-13/postfreeze-spl-attribution-and-response.md)保留其[历史 v1](../work/original-response-2026-10-13/postfreeze-spl-attribution-and-response-v1.md)：作者实际纠正一次 README 来源行数，数学未改。原 OLM 审查者已完整阅读 v2 全部138 LF并给出[连续完整审查](../input/original-response-2026-10-13/postfreeze-spl-review.md)，PASS SA1–5及全部非编号/来源/原律范围，数学必改0、阻塞0。该连续审查不是第二份 OLM 主稿票；[写作作者的实际接收](../work/original-response-2026-10-13/postfreeze-author-reception.md)与[root 来源及贡献方接收](../input/original-response-2026-10-13/root-postfreeze-source-reception.md)均已实际完成。root 提出强尺度 SPL+BSC 应用，属于该补记形成方，不担任其独审者。

[有限并发来源刷新](../input/original-response-2026-10-13/concurrent-source-refresh.md)保留直接文件与实际读域；旧[限定整合检查](../input/original-response-2026-10-13/integration-review.md)仅绑定其当时的报告，不自动覆盖新增来源段。新限定整合记录只核报告和入口采用范围，不增加证明票。实际远端发布须以随后真实提交与逐文件读回为准。数学均手推，程序仅处理文本和文件身份。其他 unit、共享文件和已有冻结证明保持不变。

