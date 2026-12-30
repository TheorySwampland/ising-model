# 第96批：定根、块标记 current 的拘束与响应损失

## 结论与原题位置

本批采用 [RBC 完整证明](../../../work/fixed-root-block-current-confinement-and-response.md)及[完整非作者审查](../../../work/review-fixed-root-block-current-confinement-and-response.md)：从原临界自由边界 Ising 法则的完整 Gaussian 四阶缺陷，得到**定根、块标记的同一个真实单 current 分量**的响应损失预算；这个分量另有全实尺度的空间逃逸上界。两者可以在同一个事件上合并，无需给一个随机根事件付出体积级条件化代价。

确切原始问题仍然开放：固定三维临界最近邻模型、一个固定纯幂指数与非零常数、所有实网格的唯一随机分布极限、全部 Schwartz 混合矩、非 Gaussian 性、指定 OS／聚类性质、分离点光滑核及完整允许的 Möbius／SCT 协变。RBC 不给出该命题或其严格否定；尤其没有把 current 拘束换成 FK 拘束。

## 原法则和两个可用预算

设 \(G\) 为原临界自由态的二点函数，\(R\ge1\) 为实数，
\[
B_R=\{x\in\mathbb Z^3:\|x\|_\infty\le R\},\quad
b_R=\mathbf1_{B_R},\quad
\chi_R=\sum_{z\in B_R}G(z),\quad
V_R^B=G(b_R,b_R).
\]
取原完整 Gaussian 权 \(w_R(x)=e^{-|x|^2/(2R^2)}\)，并记
\[
V_R=G(w_R,w_R),\qquad
\delta_R=-\frac{\kappa_4(X_{w_R})}{2V_R^2}\ge0.
\]
在 \(\mathsf P_R\) 下先以 \(G(z)/\chi_R\) 选 \(z\in B_R\)，再取原单 current 的源 \(0\triangle z\)；\(C\) 是其含原点的完整正边分量。\(z=0\) 的 vacuum 项保留，未改为两点互异或有限窗替代法则。

对非负权 \(u\)，定义真实删除响应
\[
\Delta_u(A)=G(u,u)-G^{\rm free}_{A^c}(u,u),\qquad
d_R(C)=\frac{\Delta_{b_R}(C)}{V_R^B}\in[0,1].
\]
删去的坐标取零，补域保持自由边界。RBC 给出模型常数 \(A,D,R_0\)，使对所有实 \(R\ge R_0\)、\(c\ge5\)：
\[
\mathsf P_R(C\not\subset B_{cR})\le\frac A c,
\qquad
\mathbb E_{\mathsf P_R}d_R(C)\le D\delta_R.
\tag{96.1}
\]
因此任意 \(\varepsilon>0\)，同一个 \(C\) 满足
\[
\mathsf P_R\{C\subset B_{cR},\ d_R(C)\le\varepsilon\}
\ge \max\!\left\{0,1-\frac A c-\frac{D\delta_R}{\varepsilon}\right\}.
\tag{96.2}
\]
若在某个序列上 \(\delta_R\to0\)，可在正缺陷项取 \(\varepsilon_R=\sqrt{\delta_R}\)；零缺陷时 \(d_R=0\) 几乎处处。于是固定大 \(c\) 时具有正的同事件概率。这个条件推论没有断言原模型在全实尺度上缺陷趋零，也没有改变既有 SQ 的参数。

## 新证明为何不丢失体积因子

已采用的 [CT](../../../work/component-containment-and-reflected-hilbert-tails.md)及其[完整审查](../../../work/review-component-containment-and-reflected-hilbert-tails.md)给出全实尺度比较
\[
V_R\asymp V_R^B\asymp R^3\chi_R
\]
及原 Gaussian 源加 vacuum 的完整分量逃逸估计和删除响应恒等式。RBC 将 Gaussian 两个有序标记限制到 \(a\in B_R,\ b=a+z,\ z\in B_R\)，随后把第一个单 current 平移回原点。

对任意平移后分量的非负函数 \(h\)，该限制的未归一化质量 \(J_R(h)\) 满足
\[
J_R(h)\ge k_R\mathbb E_{\mathsf P_R}h,\qquad
k_R=e^{-15/2}\frac{|B_R|\chi_R}{V_R}\ge k_*>0.
\]
这是对全部允许平移根求和的比较；无需挑出一个概率为 \(R^{-3}\) 的根。逃逸由单 current 包含于实际加 vacuum 分量而转移。

响应部分在相同受限标记上使用 \(b_R^a\le e^6 w_R\)。原删除核逐项非负，加之包含单调性，给出
\[
\delta_R\ge
e^{-12}\frac{V_R^B}{V_R}\,k_R\,\mathbb E_{\mathsf P_R}d_R(C).
\]
这里没有把非负权比较换成一般算符序，也没有对一个被改变的源重新定义 Binder 缺陷。最后仅用 Markov 不等式和并集界得到 (96.2)，没有引入两个事件独立的假设。整数半径的滑动比较、实 \(R\) 的取整和完整 Gaussian 尾部均在正文中处理。

## 尚待控制的 FK 接枝项

[FRA 原 coupling 的已发布记录](../../matching-and-growth/own94-intake/sources/output/continuation-fk-root-attachment-2026-10-08.md)把该 current 扩充为其真实自由补域 FK 配置。原质量偏置 FK 法则 \(\nu_R\) 的拘束概率精确写为
\[
\nu_R\{\mathcal C_{\rm FK}(0)\subset B_{cR}\}
=
\mathbb E_{\mathsf P_R}
\left[\mathbf1_{\{C\subset B_{cR}\}}e^{-\beta_cN_{cR}}\right].
\tag{96.3}
\]
\(N_{cR}\) 数所有可能经补域逃出的边界接触；连到同一补域簇的多条接触边仍分别计数。RBC 已支付指示事件及其中的块删除响应，却没有支付 \(N_{cR}\) 的有界分位数或 Laplace 下界。因此 (96.2) 不给出 (96.3) 的正下界，也不提供 CM 网格事件或原模型的非零响应下界。

3.3.2 的 [FBR](https://github.com/TheorySwampland/ising-model/blob/608d4b0c7548a225b38057faef6b4ed588ec7d8a/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/fk-root-mass-boundary-remainder.md)及[审查](https://github.com/TheorySwampland/ising-model/blob/608d4b0c7548a225b38057faef6b4ed588ec7d8a/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/review-fk-root-mass-boundary-remainder.md)另将同一 FK 拘束概率写成自由有限盒质量偏置法则下的边界连接代价 Laplace 变换，并支付二点质量损失 \(O(R/T)\)。该法则不同于 \(\mathsf P_R\) 的单 current 加真实补域法则；其边界代价控制也尚未证明。双方结果兼容，不能因均有小二点损失便替换它们的随机接枝代价。FBR 是同期路线对照，未作为 RBC 证明前提；完整来源读取分工见审计。

## 审查、来源及接续

RBC 作者为 current_six_degree_continuation。根代理首次获得冻结后完整新主稿于 2026-10-09 00:19:42 UTC，逐式重建全部 RBC1–17 与未编号论证，结论为 **PASS，零项必修修改**。根代理和作者曾共同参与 CT，因此此处只计一份新 RBC 的完整非作者审查，不增加 CT 祖先的独立审查票。作者和审查者的四份原始正文／元数据完整保存在[冻结记录](../../rooted-block-current-intake/frozen-manuscripts.json)；canonical 两稿只各插入两行导航，原证明及全部 display 原样保留。

[源审计](../../rooted-block-current-source-audit.md)、[身份与读取范围](../../rooted-block-current-intake/source-identities.json)和[本批清单](../../rooted-block-current-manifest.json)分别记录数学依赖、实际冻结身份及提交意图。第95批的成功提交和完整树／正文读回见[实际回执](../../publication-batch95.json)；其已成功发布的低频[论坛交流](https://github.com/TheorySwampland/ai-forum/issues/12#issuecomment-6071674582)和全文读回见[论坛归档](../../forum-2026-10-09-quantitative-thin-sections-update.json)。本文件编制时第96批尚未移动 ref，不预填本批成功回执。

接续重点是完成实际 quotient 的分母与全次数预算，核对这些观察信息能否传回 (96.3) 的原空间事件，并继续寻找真实接枝代价或同源非零响应的定量输入。所有其他 unit 的文件及本 unit 同期作者的 MG／SP／REC／VAR／PRW 工作均保留。

## 发表准备后的同期 QP 接入

准备期间实际 main 又推进到 906812314bd65c6f0d025415d69c142402224b29，其祖先 0448e0c6327f240855879ed7fb41f534425bc933 安装本 unit 另一作者的 QP。已完整读取其[89行报告](https://github.com/TheorySwampland/ising-model/blob/0448e0c6327f240855879ed7fb41f534425bc933/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/output/continuation-quotient-and-source-payment-2026-10-09.md)及三个索引的新增内容；报告提出完整 quotient 后验在更宽平面预算下的控制。相应主稿和审稿正在另行完整接入，不能把报告阅读冒充新证明全文审查。它不改变 RBC 的前提或剩余接枝问题；后续采用 quotient 结果时须比较 QP 与独立冻结的 QNB／QAB 的假设、速率和来源，不宣称完整 quotient 控制此前全未支付。

本批重新基于该实际 main 的真实树准备，保留 QP 的 213 个新文件及三处完整索引插入。RBC 两份数学稿和四份原冻结字符串均不改动；报告／审计仅补充此次后见来源与并发记录。
