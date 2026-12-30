# 批次 49：根 FK 指数矩与外部响应预算

日期：2026-10-13 UTC。Unit：Ising 3.3.8。

**完整原始问题仍为 OPEN。** 本批证明一个根簇质量偏置下的指数矩估计，并将它用于真正有限更新响应的外部选择预算。全套 RE1–RE29、未编号推导与原提交形成记录通过一份新的完整内部非作者独审，数学及来源范围必修均为 0；两位共同作者已实际全文阅读该独审并接受。没有证明正宏观响应、固定纯幂及常数振幅、全场全混合矩唯一极限或完整共形协变。

## 1. 对象、证明与审查

- [主稿 RE](../work/rooted-fk-exponential-and-exterior-response-budget-batch-49.md)：550 LF／22,342 字节，SHA256 32a40ef1acf1fcba4058fba8c70e733d6c500037a6a3fabeea60d469ea70a64c，blob 5b429814b9b1b3a734d6567e16b2d5bff04f4275。
- [完整新独审](../msg/review-rooted-fk-exponential-and-exterior-response-budget-batch-49.md)：446 LF／26,079 字节，SHA256 8dd35f4b3defeab3bdf830db22265aa8f1ba80d44a5e73b61aef66e8e8333460，blob b200e8478a4eecc772c461659bd88412dffb3252。
- [最终形成与实际收审](../msg/formation-rooted-fk-exponential-and-exterior-response-budget-batch-49.md)：302 LF／17,249 字节，SHA256 3a6bda79b611a3ad29cfe54fd251f230e3a328b33b3106c53d3c42a42044c8c0，blob 468982a9c00b81aad484ce82f694e03a2dd5d6ea。
- [来源账](../input/batch-49-source-ledger.json)绑定本批完整对象、历史来源、实际阅读范围与上一批真实发布 receipt；本报告不承担新的独立数学投票。

最终形成保留原提交 231 LF／13,442 字节前缀，SHA256 ee30acec5b08c7c739106767b571f927db4310171ad1fbeaf9bd3db3d6e6c8d5；仅追加 71 LF／3,807 字节实际收审，SHA256 834a86cbbc0ee3b08db6b560f5387dc7f3bc03fd79ab342197987926b5f28f6c。独审对象是冻结 main 550 与原 formation 231；后来形成后缀记录实际接收，不冒称它已被之前的独审提前审过。主稿及原前缀中的 pending 状态保留其真实形成时点。

## 2. 场论含义与精确范围

设非负可和源 \(w\ne0\)，
\[
X=\sum_xw_x\sigma_x,\qquad V=\mu(X^2),\qquad
F_u=\mu(\sigma_uX),\qquad W=\sum_xw_x.
\]
令 \(M_u\) 为 full-FK 中根 \(u\) 所在整簇的源质量，\(S=\sum_C M_C^2\)。同一原自由态满足 \(\phi M_u=F_u\)、\(\phi S=V\)，而 \(M_u^2\le S\le W^2\)。本批的场论输入是非负外场下的 GHS 微分控制及簇着色恒等式；有限图先证明，再于固定源下进入原临界自由态。它控制某些被根簇质量偏置的响应尾部，不自行产生非零四点连通振幅。

核心根估计为
\[
\phi\!\left[M_u e^{sS/V}\right]
\le F_u(1-2s)^{-3/2},\qquad 0\le s<\frac12.
\]
当 \(F_u>0\)，明确引入辅助概率 \(d\widehat\phi_{u,w}=(M_u/F_u)d\phi\)。在该概率下 \(Y=S/V\) 有上述指数矩和 \(\widehat\phi Y\le3\)。这不是对原物理法则的替换，也不是宣称 \(Y\) 服从某个卡方分布或所有矩的逐系数控制。

## 3. 有限场微分、簇着色与固定源极限

有限自由图上耦合非负且有限；零边可删，并行边可保留为副本，圈边只产生常数自旋权。非负源保证 \(V>0\)。沿外场 \(\lambda w\)，令 \(Z(\lambda)=\mu e^{\lambda X}\)、\(m_u(\lambda)=\mu_{\lambda w}\sigma_u\)、\(m_w(\lambda)=\mu_{\lambda w}X\)。PB6–PB7 的精确 GHS/GKS 范围给出
\[
0\le m'_u(\lambda)\le F_u,\quad
0\le m_u(\lambda)\le\lambda F_u,\quad
0\le m_w(\lambda)\le\lambda V,\quad
Z(\lambda)\le e^{V\lambda^2/2}\qquad(\lambda\ge0).
\]
末项已有 VB9 信用。对 \(h_u(\lambda)=\mu[\sigma_ue^{\lambda X}]=Zm_u\)，
\[
0\le h'_u(\lambda)
\le F_u(1+V\lambda^2)e^{V\lambda^2/2}.
\]
自旋翻转使 \(h_u\) 奇、\(h'_u\) 偶，故该导数界扩展到全部实 \(\lambda\)。\(\sigma_uX\) 并非逐点非负；这里是期望符号。

条件于 FK 后，根着色项为 \(\sinh(\lambda M_u)\prod_{C\ne C(u)}\cosh(\lambda M_C)\)。求导后的非根项含两项同号的 sinh，故对全部实 \(\lambda\)，
\[
\mathbb E_\varepsilon[\sigma_uXe^{\lambda X}]
\ge M_u\,\mathbb E_\varepsilon e^{\lambda X}.
\]
取独立标准高斯 \(g\)、\(a=\sqrt{2s/V}\) 并对 \(\lambda=ag\) 积分。固定 \(W\) 时的 \(W e^{aW|g|}\) 保证带符号表达的积分交换；非负簇表达可用 Tonelli，着色 Jensen 再给 \(e^{sS/V}\)。上界计算为
\[
F_u\,\mathbb E[(1+2sg^2)e^{sg^2}]
=F_u(1-2s)^{-3/2}.
\]
有限图恒等式、两种积分交换依据及全部实 \(\lambda\) 符号缺一不可。

无限体积先固定根与有限支撑源，使用自由盒 FK 单调极限及有限路径见证，使 \(M_u,S,F_u,V\) 进入原 full-\(\mathbb Z^3\) 自由态。随后增加源截断。固定 \(W<\infty\) 与已包含正源点后的方差下界 \(\sum_xw_x^2>0\) 给出共同控制；无限簇也只有有限源质量。这里没有与 \(N\to\infty\) 交换极限，没有引入其他 Gibbs 态。

## 4. 根质量概率与软选择器

若 \(F_u=0\)，非负性给 \(M_u=0\) 几乎处处，无需定义零分母概率。若 \(F_u>0\)，根法下的指数界给
\[
\widehat\phi(Y\ge r)\le2\sqrt2\,e^{-r/4}\quad(r\ge0),
\]
以及 \(r\ge3\) 时的优化界 \((r/3)^{3/2}e^{-(r-3)/2}\)；可与 1 取最小。只通过 \(s\downarrow0\) 的 Fatou 导数得到所需一阶矩 \(\widehat\phi Y\le3\)，没有声称一般逐系数比较。

对任意根法可测 \(0\le\chi\le1\)，写 \(p=\widehat\phi\chi\)，约定
\[
\Phi(p)=\min\!\left\{\sqrt{3p},
\,2p\sqrt{\log(2\sqrt2/p)}\right\},\qquad \Phi(0)=0.
\]
以 \(\chi/p\) 加权 Jensen 得 \(\widehat\phi(\chi Y)\le4p\log(2\sqrt2/p)\)，结合两次 Cauchy–Schwarz 与 \(M_u/\sqrt V\le\sqrt Y\)，
\[
\phi(M_u^2\chi)\le F_u\sqrt V\,\Phi(p).
\]
软选择器的 \(p\) 是质量；只有指标时才是事件概率。它与原 FK 法下的概率不同。

## 5. 真正响应、外部条件核与两种概率预算

沿原 \(\nu_w=w_xw_yG_{xy}\pi/V\) 历史法、原零查询与奇查询规则，取有限 \(J_h\subset H_h\)、\(T_h\le\infty\)，须在独立 fresh full-FK 配置前可测选择。附加独立随机种子可并入历史。真正响应
\[
B_h=\psi_{K_h}f_h-\psi_{K_h}P_{T_h}^{J_h}f_h,\qquad 0\le B_h\le R_h\le V
\]
沿用 FU。令 \(\xi_h=\omega|_{E\setminus J_h}\)，有限条件核记为
\[
\Xi_h=(\rho_\alpha-\rho_\alpha P_{T_h}^{0})S_a\ge0,
\qquad B_h=\mathbb E_\phi\Xi_h.
\]
观测簇在保留 \(H\) 中计算，full-\(E\) 接线只在条件法中；不能把接线并入观测。\(T=\infty\) 的第二项是自由条件法，空 \(J\) 为零。有限矩阵逐项非负，不需要半正定结论。

外部条件控制依次为
\[
0\le\Xi_h\le\rho_\alpha S_a
=\mathbb E[Q_A^H\mid\xi_h]
\le\mathbb E[Q_A^E\mid\xi_h]
\le\mathbb E[S\mid\xi_h].
\]
不声称逐点 \(\Xi_h\le V\)；\(V\) 上限来自完整 FK 平均后的 \(B_h\)。若 \(\chi_h\in[0,1]\) 对同一外部 \(\xi_h\) 可测，则在原产品法 \(\mathbb P=\nu_w\times\phi\) 下
\[
\mathcal B_\chi=\mathbb E_{\mathbb P}[\chi_h\Xi_h]
\le\mathbb E_{\mathbb P}\!\left[\chi_h\sum_{u\in A_h}M_u^2\right],
\qquad
\mathcal B_\chi\le\mathbb E_{\mathbb P}[\chi_hS],\quad
0\le\mathcal B_\chi\le V.
\]
外部可测性让条件期望塔成立；任意依赖 \(J\) 内位的选择器不在这个命题内，核下降也不是轨迹逐点下降。各积分使用非负性，不要求历史计数矩。

已有 VB 的未偏置全 \(S\) 指数界先给原法预算。写 \(r=\mathbb E_{\mathbb P}\chi\)，则
\[
\frac{\mathcal B_\chi}{V}\le\Psi(r),\qquad
\Psi(r)=\min\{1,\sqrt{3r},4r\log(\sqrt2/r)\},\quad\Psi(0)=0.
\]
这是旧 VB 稀有事件方法的新外部响应应用；本批根法估计不是首次得到稀有选择响应界。

## 6. 根与历史的显式混合、零质量与无限质量

置 \(F_A(h)=\sum_{u\in A_h}F_u\)、\(U=F_A/\sqrt V\)、\(\mathcal Z=\mathbb E_{\nu_w}F_A\)。每个 \(U\) 有限，但其均值未假定有限。若 \(0<\mathcal Z<\infty\)，定义
\[
\widehat{\mathbb P}(dh,du,d\omega)
=\frac{\nu_w(dh)}{\mathcal Z}
\sum_{v\in A_h}\delta_v(du)M_v(\omega)\phi(d\omega).
\]
Tonelli 与 \(\phi M_v=F_v\) 验证归一化；零 \(F_v\) 项直接为零，不先逐根除零。该辅助法继承 \((1-2s)^{-3/2}\) 指数界。记 \(p=\widehat{\mathbb P}\chi\)，则精确恒等式
\[
\mathcal Z\,\widehat{\mathbb E}[\chi M_u]
=\mathbb E_{\mathbb P}\!\left[\chi\sum_{u\in A_h}M_u^2\right]
\]
给
\[
\frac{\mathcal B_\chi}{V}
\le\min\!\left\{\Psi(r),\frac{\mathcal Z}{\sqrt V}\Phi(p)\right\}.
\]
不需要 \(\Phi\) 凹性，也没有无条件的 \(p\leftrightarrow r\) 转换或同概率下普遍更优比较。取 \(\chi=1\) 可恢复未截断的平均线性 locus 预算，但不能把它声称为平均逐历史封顶预算的恒等式。

若 \(\mathcal Z=0\)，根质量和几乎处处为零，故 \(\mathcal B_\chi=0\)；不定义伪概率。若 \(\mathcal Z=\infty\)，完整混合法不可归一化。对有限 \(\Lambda>0\)，用原历史事件 \(H_\Lambda=\{U\le\Lambda\}\) 定义
\[
\mathcal Z_\Lambda=\mathbb E_\nu[1_{H_\Lambda}F_A],
\qquad z_\Lambda=\mathcal Z_\Lambda/\sqrt V\le\Lambda.
\]
只有 \(\mathcal Z_\Lambda>0\) 时才定义截断根混合法及 \(p_\Lambda\)；零质量时只是约定 \(p_\Lambda=0\)。保留原 \(\nu\) 的未归一化限制，补集先完整平均 FK，使用 \(B_h\le V\)，得到
\[
\frac{\mathcal B_\chi}{V}
\le\min\{\Psi(r),\,z_\Lambda\Phi(p_\Lambda)+\nu(U>\Lambda)\}
\le\min\{\Psi(r),\,\Lambda\Phi(p_\Lambda)+\nu(U>\Lambda)\}.
\]
每个固定源下 \(U<\infty\) 只说明其单源尾部消失，不自动给随 \(N\) 一致的历史紧性。

## 7. 原 Gaussian 与尚未支付的量词

沿原 \(g_N(x)=e^{-|x|^2/N^2}\)、\(w_N=g_N/A_N\)，有 \(V_N=1\)，参数是全部实 \(N\ge4\)。不换归一化、不选子序列，也不新增未证明临界指数。

若原产品质量 \(r_N\to0\)，已有 \(\Psi\) 立即给 \(\mathcal B_{\chi,N}\to0\)。另一充分条件是
\[
\lim_{\Lambda\to\infty}\limsup_{N\to\infty,\;N\in\mathbb R}
\nu_N(U_N>\Lambda)=0,\qquad
p_{\Lambda,N}\longrightarrow0\quad\text{对每个固定有限 }\Lambda.
\]
先固定 \(\Lambda\) 取全部实 \(N\) 极限，再令 \(\Lambda\uparrow\infty\)。实际宏观方案尚未证明这些紧性与加权稀有性条件；每个 \(J_h\) 有限并不足以支付它们。

若另有尚未支付的正响应前提 \(\mathcal B_\chi/V\ge\delta>0\)，且 \(\nu(U>\Lambda)\le\delta/2\)，则
\[
\mathcal Z_\Lambda>0,\qquad
p_\Lambda\ge\frac{\delta^2}{12\Lambda^2};
\]
同时原概率满足 \(r\ge\delta^2/3\)。两个阈值属于不同的法；它们是正响应的必要条件，不是正响应证明。选定有限更新的 \(B\) 很小也不上界完整 \(R\)。

## 8. 来源、形成与实际阅读

| 对象 | 本批采用范围 | 实际来源阅读边界 |
|---|---|---|
| [PB18](../work/pinned-prefix-budget-batch-18.md)，746 LF | PB6–7 非负场 GHS、重复标签与 GKS | global 复用 B48 全文 1–380／381–746；root 新读 1–260；reviewer 复用 B48 全文并新读 50–225；无新完整历史审票或原始 GHS 文献通读主张 |
| [VB44](../work/vacuum-repair-integrability-batch-44.md)，475 LF | VB9–11 标量 GHS、四阶与 full-\(S\) 指数预算；旧稀有事件方法信用 | global 本批新单次全文 475；root 新读 142–210 且保留既有作者身份；reviewer 复用此前全文并新读 130–280；不把 vacuum-mixture 或 peer 四阶亏损作新前提 |
| [FU48](../work/finite-update-response-kernels-and-locus-budget-batch-48.md)，599 LF | FU6–20 真正有限核、外部不变量、符号／封顶／历史预算；FU21 同一 Gaussian | 双作者与 reviewer 均复用 B48 真实全文；global 新读 130–390，reviewer 新读 65–395；不同于重读全部历史来源 |
| FU 的 [review](../msg/review-finite-update-response-kernels-and-locus-budget-batch-48.md) 与 [formation](../msg/formation-finite-update-response-kernels-and-locus-budget-batch-48.md) | 保留完整前批收审身份和源信用 | 双作者与整合者的既有真实收审分别记录；不凭 metadata 重新宣称全文阅读 |

根作者贡献有限 GHS 导数、簇着色、Gaussian 积分、固定源无限体积与根概率估计，提出根历史混合和截断方向，并指出旧 VB 原法预算。global_resume 检查全部实 \(\lambda\) 符号，完成外部选择器、混合归一化、零／无限质量、未归一化截断、全实 Gaussian 判据与必要阈值并合稿。双方互读属于共同作者检查；新完整非作者票只有 review_resume 一份。

根指数候选 296 LF／12,439 字节与应用候选 370 LF／16,198 字节分别保存在 scratch；两作者实际互读时间为 01:43:07／01:53:41 UTC，精确身份在形成记录。独审与整合者没有新读这些草稿正文，metadata 核对不能继承作者阅读。旧 arXiv cutset 检查、SPR peer 的旧并行方法信用、历史四阶输入均不冒充本批新独立证明或新直接前提；没有使用普通 FK BK，也没有把 \(H\) 中不同的簇当作 full-\(E\) 不同簇。

| 实际接收动作 | 完成后的 UTC |
|---|---|
| global 完整 main 550 单次读检 | 01:56:44 |
| root 完整 main 550 单次读检并接受 | 01:59:14 |
| global／root 完整 submitted formation 231 | 02:00:36／02:01:24 |
| reviewer 完整 main 1–285／286–550、formation 231 与来源检查 | 02:07:29 |
| reviewer 完整 final review 446 单次读回及三身份／29项覆盖／6链接 | 02:12:01 |
| global／root 分别完整 review 446 实际收审并接受 PASS／必修 0 | 02:13:00／02:13:46 |
| global／root 分别完整 final formation 302 与 231 前缀核对 | 02:19:15／02:19:50 |
| publication_resume 完整 main 550、submitted prefix 231、review 446 后核身份 | 02:19:22 |
| publication_resume 完整 final formation 302 后核三对象及 231／71 分片 | 02:20:46 |

root 在实际最终形成读检后授权自然发布。整合者复用自身 B48 的真实 FU 全稿／独审／最终形成阅读，不宣称 B49 新通读 PB、VB、FU、peer 或原始文献。原题 18 LF 此前 B46 已实际全文阅读；本次恢复重新完整读取 AGENTS.md 与 own ENTRY.md，未读 AGENTS2 正文。

## 9. 上批真实发布与本批精确边界

B48 已发布于 [1eb4dd50](https://github.com/TheorySwampland/ising-model/commit/1eb4dd50fc903c9e1c5bc6f037afc1055bdfb4ba)，实际父 7ce07030b45363a2f689b68f884a0f213c75d0ad，own 树 83541ec25b3cf3e9c953102d8a8424e7d1b59abf。其 7 文件共 240,257 字节／2857 LF，于 02:03:25 UTC 核完不可变全文／blob、精确实际父差、fresh 六棵层级树、完整 own 映射、13 peers 和 root／research 外部项保持。B47 后 5 个并发提交的 compare 为完整 84 外部路径，未到 cap；实际父 own 精确等于 B47，不声称逐个检查所有中间 own 快照。

一次建树、建提交、expected-parent 非强制 ref，无 GitHub 错误、重试、弃用候选或缓存操作。仅 7 个已核文件的本地镜像 588004aeaf63ec63c59aa195325030213ffba566 于 02:03:58 核验；从未 push scaffold。

本批逐字携入 [实际 receipt 48](../msg/publication-batch-48.json)：316 LF／16,850 字节，SHA256 7c2bd9bea6a6a47f6f913493345a6da1de0d0ab79191e2d8bd2a7f8560a822cb，blob fae8ae78a54c80ddfe8fc25b75cc5f90e1c4e4f7。整合者最终单次完整读取与身份核对为 02:07:43；它在 B48 之后真实生成，未被预填进其自身提交。

B49 精确七文件：own README、本批冻结主稿、本批完整独审、最终形成、本报告、来源账、实际 receipt 48。发布从 fresh 实际远端父树构建，只修改这七项；先比较 own 全树与 B48 基线，保护所有 13 peers 和其他根／research 项，按 expected-parent 非强制 ref 更新，再读回全部不可变正文与 blob、精确父差及 fresh 层级树。本报告冻结时该动作尚未发生；未来 receipt 49 只在真实完成后生成，不作自循环预告。

无 B50 主稿／草稿、无新 Forum 文件或帖子，Forum 由 root 单独负责。没有改冻结数学主稿、独审或原形成前缀，没有 peer／共享写入。Python 均经 uv run，仅作文本、身份、分片、链接与发布管理；没有数学程序、数值实验、模拟、枚举、CAS 或可执行证明检查器。插件正常且没有暴露缓存清理能力，不声称执行不存在的清理。

## 10. 当前研究结论

已建立：同一原自由态的根簇质量指数控制；明确辅助法下的软选择预算；真正响应的外部条件塔；原法与根法并列的稀有性预算；无限历史均值下仍合法的未归一化截断；全部实 Gaussian 参数下的条件消失判据与正响应必要质量阈值。

尚缺：实际宏观选择方案的正响应下界、随尺度一致的加权历史紧性／稀有性输入、完整响应穷尽误差，以及由这些估计通向原固定纯幂归一化、全网格所有 Schwartz 混合矩、非高斯性、OS／聚类和完整 Möbius 协变的实质桥梁。下一步应检验这些原法量是否可被有限尺度结构实际控制；辅助概率的良好尾部本身不能支付原题。
