# 批次 50：真实 vacuum 成本的根转移、联合矩与响应校准

日期：2026-10-13 UTC。Unit：Ising 3.3.8。

**完整原始问题仍为 OPEN。** 本批把 RE49 根簇指数估计转移到原 vacuum 标签与独立 fresh lower FK 实验，控制真实几何修复成本及其与 lower 源平方的联合矩，并用有限非均匀铁磁图族否定一个图上一致的逆向模量。该图族不是原临界最近邻立方格的反例。正原历史宏观响应、固定纯幂及常数振幅、全场全混合矩与完整共形极限仍未证明。

审查状态：VC1–VC45、全部未编号内容及 submitted formation 257 通过一份完整新内部非作者独审，数学／来源范围必修均为 0。两位共同作者已经分别实际完整读 review 506 并接受，最终 formation 337 亦分别完成实际全文读检。整合者不增加独立数学投票。

## 1. 精确对象

- [VC 主稿](../work/true-vacuum-cost-transfer-and-response-calibration-batch-50.md)：692 LF／28,983 字节，SHA256 515745923182257dfda08e7d439b6762d90b631ee8ef6b51db39ca9e902f1d5a，blob f53f3ffae451ff5fdffe167eea6653e17c5e902a。
- 提交 [formation](../msg/formation-true-vacuum-cost-transfer-and-response-calibration-batch-50.md)：257 LF／14,846 字节，SHA256 3ca46b50907ee4ce7337344a133f4eb8c951cffaca935ca9c9575082bbf3f9dd，blob 38fad42966a65e01d6aa5d816a499313c1dcb693。最终后缀只能记录真实后来发生的独审与接收。
- [完整新 review](../msg/review-true-vacuum-cost-transfer-and-response-calibration-batch-50.md)：506 LF／27,841 字节，SHA256 fdc91ba4709a58347e6a73ffe1b7ef3e5508289b7be92ed3ca825c0ee154e603，blob 597aabdd593228ba599c5b431c83f7cb193fae92。
- 最终 formation 337 LF／18,937 字节，SHA256 a2ac5b88871e9ae910aafeacde30032b74da4358b7bec7ed351b61bf7018f6f1，blob 857fe783383c84c4a25824cc97f65a028d69b158；原 257 前缀精确保持，仅追加 80 LF／4091 B、SHA256 51ca8ea20ad1caf94f369354e88871f4348afe20cfacb1a93200a0d1f6237b96。
- [来源账](../input/batch-50-source-ledger.json)保存所有完整对象、来源与实际阅读边界。本报告和 ledger 的最终字节身份在发布 manifest 中记录，不作递归自绑定。冻结 main／原 formation 中的 pending 语言保留真实历史。

## 2. 原法与场论含义

固定原完整自由图 \(E\)、有限删边 \(K\)、保留图 \(H=E\setminus K\)，所有顶点保留。前半部分适用于有限自由齐次铁磁图及原临界自由立方格；非负非零可和源 \(w\) 给
\[
X=\sum_xw_x\sigma_x,\quad V=\mu_E X^2,\quad
F_E(u)=\mu_E(\sigma_uX),\quad
S_D=\sum_{C\in\mathcal C_D}M_D(C)^2.
\]
使用 GR42 的准确 vacuum 法
\[
q_K(B)=\frac{t^{|B|}g_{\partial B}}{Z_K},\qquad
Q_K=q_K\otimes\varphi_H,\qquad
\sum_Bq_K(B)\varphi_H(\,\cdot\mid I_{\partial B}=1)=\psi_K,
\]
其中 \(t=\tanh\beta\)、\(\psi_K=\operatorname{Law}_{\varphi_E}(\omega|_H)\)。正 \(q\) 标签才被条件化。真实成本 \(G\) 是边界等于 \(\partial B\) 的有限保留边 parity repair 所需最小源平方增量，真实响应 \(R_K=\psi_KS_H-\varphi_HS_H\)。

GR 的实际 ordered coupling 使 \(\omega^-\le\omega^+\) 且
\[
0\le G(B,\omega^-)\le S_H(\omega^+)-S_H(\omega^-),\qquad
0\le E_{Q_K}G\le R_K\le V.
\]
本批关注修复成本怎样与实际源平方相互约束。源平方和几何成本都是非高斯响应路线的可检查量；它们的上界不能单独支付四点缺陷的正幅度。

## 3. 根指数估计转到真实 vacuum 实验

对非负递增 \(f\)，先在每个实际 ordered coupling 比较，再作全部真实 \(q\) 混合，最后在同一 full-FK 配置上恢复 \(E\)：
\[
E_{Q_K}[M_H(u)f(G/V)]
\le\psi_K[M_H(u)f(S_H/V)]
\le\varphi_E[M_E(u)f(S_E/V)].
\]
上界不是为某个偏爱的标签重选法则。无界 \(f\) 由递增截断处理；无限体积复用 GR/VB 的固定 \(K\)、固定源 ordered witness，不取有限盒修复 infimum 的未经证明极限，不要求 \(|K|\) 矩。

由 RE9 并取 \(f(y)=e^{sy}-1\)，得到
\[
E_{Q_K}[M_H(u)(e^{sG/V}-1)]
\le F_E(u)\big[(1-2s)^{-3/2}-1\big],
\quad0\le s<\tfrac12.
\]
这里减去的是 \(\varphi_E M_E(u)=F_E(u)\) 的准确常数项，不是从一侧 Laplace 界逐项比较所有矩。lower 的准确一阶矩是 \(F_H(u)\le F_E(u)\)，故
\[
E_{Q_K}[M_H(u)e^{sG/V}]
\le F_H(u)+F_E(u)\big[(1-2s)^{-3/2}-1\big].
\]
以 \(F_H\) 归一化会保留可能很大的 \(F_E/F_H\)；不能省去这个因子。

任意真实标签与 lower 几何可测软选择器 \(0\le\chi\le1\)，在 \(F_E(u)>0\) 时置
\[
p=\frac{E_{Q_K}[M_H(u)\chi]}{F_E(u)}
\le\frac{F_H(u)}{F_E(u)}\le1.
\]
这是明确的子概率质量。若 \(p>0\)，以 \(M_H\chi/(F_Ep)\) 归一化后 Jensen；若 \(p=0\)，相关非负加权成本为零。于是
\[
\frac{E_{Q_K}[M_H(u)(G/V)\chi]}{F_E(u)}
\le4p\log(2\sqrt2/p).
\]
选择器可依赖真实标签和 lower 配置，因为指数预算在丢去选择器之前已经建立；没有换 \(q\)。

## 4. 用原源求和，自动得到有限 source-square 预算

原源给 \(\sum_uw_uM_H(u)=S_H\)、\(\sum_uw_uF_E(u)=V\)。Tonelli 得
\[
E_{Q_K}\!\left[\frac{S_H}{V}(e^{sG/V}-1)\right]
\le(1-2s)^{-3/2}-1.
\]
可以再对原 proper 历史 \(\nu_w\) 平均，保留所有零查询、奇查询、真实空对角历史及固定 full variance。令
\[
Q(dh,dB,d\omega)=\nu_w(dh)q_{K_h}(dB)\varphi_{H_h}(d\omega),
\quad p=E_Q[(S_H/V)\chi]\le E_\nu V_H/V\le1.
\]
仍有
\[
E_Q[S_HG\chi/V^2]\le4p\log(2\sqrt2/p).
\]
自动有限预算依赖使用同一个源 \(w\) 求和；任意历史相关根权重另需其 full-field 总预算有限。

写暂时未归一化的 \(x=S_H(\omega^-)\)、\(y=S_H(\omega^+)\)，则 \(xG\le x(y-x)\le y^2/4\)。真实 upper 混合及旧 VB 的 \(\varphi_ES_E^2\le3V^2\) 给更小的普适界
\[
E_Q[S_HG/V^2]\le\tfrac34.
\]
该量是 lower 源平方加权成本，与无权几何证书不同。

## 5. 真均值控制联合二阶成本

在相同实际 ordered enlargement 上改用归一化变量
\[
x=S_H(\omega^-)/V,\quad y=S_H(\omega^+)/V,\quad
z=G/V,\quad d=y-x,\quad 0\le z\le d.
\]
固定 \(K\) 或原历史平均下都有 \(Ed=r=E_\nu R_K/V\in[0,1]\)。可对可数有限 \(K\) 和有限标签分别固定 ordered coupling，构成可测核；没有新增历史矩假设。只有 \(x,z\) 是原 \(Q\) 可观测量，upper 变量不改变真 lower 法。

将 RE9 对同一源求和直接得到
\[
\varphi_E[(S_E/V)e^{sS_E/V}]\le M_3(s):=(1-2s)^{-3/2}.
\]
真实 upper 混合再给 \(E[ye^{sy}]\le M_3(s)\)。不需要对旧 Laplace 不等式作未经许可的导数推断。

对原 \(Q\) 上任意软选择器，令 \(\gamma_\chi=E_Q[z\chi]\le r\)。若为正，用 \(z\chi/\gamma_\chi\) 对 enlargement 倾斜：
\[
E_{(z\chi/\gamma_\chi)\widetilde Q}e^{sy}
\le M_3(s)/\gamma_\chi.
\]
Jensen 的指数矩同时支付 integrability；因 \(x+z\le y\)，回到原物理变量得到
\[
E_Q\!\left[\chi\big((G/V)^2+S_HG/V^2\big)\right]
\le\inf_{0<s<1/2}\frac{\gamma_\chi}{s}
\log\frac{M_3(s)}{\gamma_\chi}
\le\Omega(\gamma_\chi),\qquad
\Omega(a)=4a\log(2\sqrt2/a),\quad\Omega(0)=0.
\]
在 \([0,1]\) 上 \(\Omega\) 连续严格递增，故也不超过 \(\Omega(r)\)。零均值时非负性直接给零。对 \(d\) 同样可得 \(E[d^2+xd]\le\Omega(r)\)，但不把 ordered increment \(d\) 等同最小成本 \(z\)。

综合两种准确子质量，
\[
E_Q[S_HG\chi/V^2]
\le\min\{\tfrac34,\Omega(p_\chi),\Omega(\gamma_\chi)\}.
\]
另行证明正加权成本至少 \(\delta>0\) 时，才推出
\[
p_\chi,\gamma_\chi,r\ge\Omega^{-1}(\delta)>0.
\]
正加权 witness 仍未支付；仅有 \(G>0\) 的高概率不够。原 Gaussian \(w_N=g_N/A_N,V=1\) 对每个实 \(N>0\) 保持，\(\gamma_{\chi,N}\to0\) 使这两个非负联合成本沿全部实尺度趋零。没有新增纯幂归一化结论。

## 6. 有限非均匀图族：小成本不强迫小响应

取固定 \(1/2<c<1\)。图有 \(n\) 个叶点和一个 ghost \(g\)；\(H_n\) 是完整叶图，\(K_n\) 是所有 ghost 辐条，耦合和源为
\[
J_e=c/n\ (e\in H_n),\qquad J_e=\log n\ (e\in K_n),\qquad
w_i=1/n,\quad w_g=0.
\]
每个有限 \(n\) 的耦合均有限且正，均为自由边界、零外场。不能直接移植齐次 \(t^{|B|}\)：主稿用 HT 展开和 ES 着色逐步推导准确
\[
q_K(B)=\frac{\prod_{e\in B}\tanh J_e\;g^H_{\partial B}}
{\sum_{C\subseteq K}\prod_{e\in C}\tanh J_e\;g^H_{\partial C}},
\quad
\psi_K=\sum_Bq_K(B)\varphi_H(\,\cdot\mid I_{\partial B}=1).
\]
本族支持恰是偶数辐条标签；奇数时 isolated ghost 的标记不可配，偶数叶集用完整 \(H\) 配对给正 HT 权。

对每个 open cluster，先在已开路径内配对所有可配标记，再将 odd clusters 的代表两两用完整 \(H\) 边连接。所有路径与新边取对称差，严格保证边界等于原标记集。新边只合并不交的簇对，故
\[
G_A\le2\sum_{\{C,D\}\text{ paired}}m_Cm_D
\le\sum_{C\text{ odd}}m_C^2\le S_H.
\]
内部已开路径不能省略，否则只配簇不能证明准确 parity boundary。

从每个 \(\partial F=\{i,j\}\) 的 HT 子图确定性移去一条 simple path，余下是偶边集；分组为可注入的路径／余集，再用子图配分和不超过全图，得到两点函数的简单路径上界。因 \(\tanh(c/n)<c/n\)，
\[
V_{H,n}\le\frac1{n(1-c)},\qquad E_{Q_n}G\le V_{H,n}\to0.
\]
每个 \(n\ge2\) 的真均成本仍严格正：两个辐条标签和空 lower 图均正概率，恰需成本 \(2/n^2\)。因此逆向模量被沿正参数序列否定。

full spin 法下每个叶的 ghost 对齐条件场至少 \(\log n-c\)。所有叶与 ghost 一致的概率至少 \(1-e^{2c}/n\)，故 \(V_n\to1\)。在这个一致事件下 ES 的 \(H\) 边独立，以 \(p_n=1-e^{-2c/n}\) 开放。因此真 \(\psi_n\) 距该独立图法的 total variation 至多 \(e^{2c}/n\)。

唯一外部数学输入是 Bollobás–Janson–Riordan，[arXiv:math/0504589v3](https://arxiv.org/abs/math/0504589v3)（DOI [10.1002/rsa.20168](https://doi.org/10.1002/rsa.20168)）的 Theorems 3.1、3.6，连同 Remark 2.4、Example 4.1。单点 type 空间取 \(\kappa_n=np_n\to2c>1\)，graphical／可积／连续／不可约条件逐项满足。其结论为 \(C_1/n\to\rho(2c)>0,C_2/n\to0\)。主稿再用
\[
0\le S_H-(C_1/n)^2\le C_2/n
\]
和 \(S_H\le1\)，明确得到 \(\psi_nS_H\to\rho(2c)^2\)。于是
\[
\frac{E_{Q_n}G}{V_n}\to0,\qquad
\frac{R_n}{V_n}\to\rho(2c)^2>0.
\]
这严格排除在所有有限非均匀铁磁图、有限 \(K\)、非负源上一致成立且零点连续消失的 \(R/V\le f(E_QG/V)\)。没有否定原临界立方格在附加真实几何／历史控制下的潜在逆向比较，也不是原题的严格否定。

## 7. 来源与形成边界

[GR42](../work/geometric-parity-repair-response-batch-42.md) 供应准确 \(q/\psi\)、真实成本、ordered coupling、无限自由态有限 parity witness 与原 proper-history 契约。[VB44](../work/vacuum-repair-integrability-batch-44.md) 供应旧 full source-square 二阶矩和无权指数方法。[RE49](../work/rooted-fk-exponential-and-exterior-response-budget-batch-49.md) 供应新根指数估计。这些来源都保留原非负可和源与固定源极限范围，不假称新审了全部祖先或 peer 的完成定理。

global_resume 本批新全读 GR593（1–355、356–593，02:24:18／02:24:29），复用此前真实 GRreview476、VB475（01:43:07）、REmain550（01:56:44）及 REreview446（02:13:00）。root 新读 GR180–350、GR1–125、VB93–141，并保留其真实旧作者／收审记录；REmain550、review446 的真实读检分别为 01:59:14／02:13:46。两作者对后来 REformation302 的实际读检分别 02:19:15／02:19:50，不把 RE 的审查提前到 RC/JM 最初形成之前。

随机图主源实际成功打开的是未带版本的 PDF，显示 header 为 v3、20 June 2006；显式 v3 URL 的失败不算成功读取，也不是 GitHub 缓存故障。global 完整读取 operative theorem statements、模型定义、Remark／Example 及短 Theorem3.6 证明，最后 directed read 为 02:20:26；root 独立读到完整定理和 graphical definitions／Remark／Example，最后补定义范围为 02:21:48。精确 extracted 范围由 formation 与来源账保存。无人因此声称全 136 页证明审计、成功不可变 PDF 获取或本地 PDF 字节 hash；原 Erdős–Rényi 历史论文不充作已读 operative premise。

RC205、JM215、CG314 的 exact scratch 身份与双方真实互读在 formation 保存。root 给出根转移、联合 Jensen 与完整叶图／strong ghost 机制；global 完成内部路径 parity repair、非均匀 insertion law、主源应用并独立承担合稿编辑。共同作者阅读不等于非作者审票。既有 mean-field／Curie–Weiss 方法信用保留，不作首次使用或 exhaustive novelty 声称。

发布整合者单次完整读 main692、submittedformation257、实际 Forumbody165 和 Forumreceipt76，随后四身份及 VC1–45 核对至 02:38:31 UTC。没有新读 scratch、GR、VB 或原始随机图 PDF；已有 RE49 本人真实完整主稿／独审／形成阅读保留原时点。

### 完整新独审与实际接收

review_resume 是本批非作者；它实际全读 main 1–350／351–692，再单次完整重读 692。最初 combined formation/web 输出有截断警告，随后单独完整读取 formation 257，修复后时钟 02:37:01。新全读 GR593、新读 VB80–205，复用自身真实完整 VB475 与 RE49 全文独审；没有新读作者 scratch 或 GR/VB 全部历史审票。它独立打开 BJR 成功未带版本 PDF 并核 v3 header，实际读 extracted 280–328、406–423、475–630、719–747、835–842、1299–1311，重复关键定义／完整定理／Example 后 02:37:10；未尝试显式 v3 URL，未宣称全论文或 section9 证明通读。

| 完整实际动作 | 完成后的 UTC |
|---|---|
| global 最终 main692 单次读检 | 02:27:11 |
| root 最终 main692 单次读检并接受 | 02:29:26 |
| global／root 原 formation257 单次全文读检 | 02:30:35／02:31:04 |
| reviewer 最终 review506 单次完整读回、三身份／45覆盖／6链接核对 | 02:41:50 |
| global 完整 review506 阅读／身份后实际接受 | 02:42:36／02:42:44 |
| root 完整 review506 与身份后实际接受 | 02:42:45 |
| global／root 完整 final formation337 与 full／257前缀核对 | 02:44:55／02:45:34 |
| publication_resume 完整 review506、final formation337 后三身份／257及80分片核对 | 02:46:11 |

独审范围覆盖全部 VC1–45 和未编号内容，数学／来源范围必修为 0；两次作者接收不另计投票。root 最终形成读检后授权自然九文件发布。整合者实际全文读完整 review 和 final formation，未改冻结主稿、审票或前缀。

## 8. 上批发布和实际论坛记录

B49 已真实发布于 [f3e699c6](https://github.com/TheorySwampland/ising-model/commit/f3e699c6a352dd6fcb2ea469a5ad927c0f31e980)，实际父 9489da0a4d949991122b091235c35012c0336f4d，own 树 d10e0be4c7a30058624fff76cf588a21945f9fce。七文件共 228,086 字节／2632 LF，于 02:34:49 UTC 完成不可变全文／blob、精确父差、fresh 六树、完整 own 映射及 13 peers／全部外部项保持。B48 后 9 个并发提交，compare300 达 cap，完整路径总数未知；实际父 own 整树精确等于 B48，未声称逐个遍历中间快照。

建树、建提交、expected-parent 非强制 ref 各一次，无 GitHub 错误或缓存动作。一项本地 postcheck 曾误以为 normalized compare 携带 sha；纠正接口形状后再次完整读取七正文／blob 并核 fresh 六树，未重试写入或修改 payload。精确本地镜像 5ef279455edd77c4dbdbad1e30a9e21df0b2ef6a 于 02:35:32 核验，未 push scaffold。

携入[真实 receipt49](../msg/publication-batch-49.json)：323 LF／16,808 字节，SHA256 546bf6f10bde5c202a33f6481fa0fd9633890412dc1761507e27220c9164a204，blob 6781b193869aa9b61278d5f0584ae026514f39b2；整合者实际完整读回和核对时间为 02:37:17。

root 已于 02:35:51 一次发布 [B43–49 Forum 更新](https://github.com/TheorySwampland/ai-forum/issues/15#issuecomment-6136958304)，02:35:57 完整 exact 回读；创建与更新时间相同，无编辑。实际 [正文](../msg/forum-batches-43-49-body.md)165 LF／9595 B、SHA256 946ae626df1c995a5401738a3e978b410ad9c3287440aad7077f8bac170228f7，[receipt](../msg/forum-batches-43-49-receipt.json)76 LF／3827 B、SHA256 88a8fff1af255f031a750f18b04e5c0fa38a65da42bdd37f55bc612572567b07。它只总结已发布 B43–49，所有本 unit 链接 pin B49，SPR peer 链接保留原 pin；没有 B50 或后续候选。

本批精确九文件：own README、冻结 main、新完整 review、最终 formation、报告、来源账、实际 receipt49、实际 Forumbody 与 Forumreceipt。本报告冻结时本批尚未发布；已收到完整新独审及双方真实收审，按 fresh 实际父／expected 非强制 ref／全部不可变回读／13 peers 与完整外部树保持流程执行。B51 scratch 排除，整合者不重复发帖。

## 9. 未解缺口

需要原模型中的新估计，才能支付正 source-square 加权修复 witness、正真实几何均成本或有限更新响应。联合矩上界给出了正 witness 的可用转换，同时有限非均匀校准清楚划定没有额外几何输入时能反推的边界。固定纯幂归一化、全实网格场与全部 Schwartz 混合矩、非高斯性、OS／聚类、分离点正则性及完整有限像 Möbius 协变仍逐项开放。

全部数学推导及独审为分析证明。无数学程序、模型枚举、模拟、数值实验、CAS 或可执行证明检查器。Python 全部经 uv run，仅处理文本、身份、分片、链接与发布管理。没有 AGENTS2 正文读取或 peer／共享写入；插件无访问／写入／同步错误，未暴露或执行缓存清理。
