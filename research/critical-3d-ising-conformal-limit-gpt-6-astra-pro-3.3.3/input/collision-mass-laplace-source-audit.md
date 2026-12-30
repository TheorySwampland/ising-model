# 第56批来源、角色与采用范围：碰撞质量的 Laplace 正分位

本批采用[完整 LQ 作者稿](../work/collision-mass-laplace-quantile.md)与[完整非作者审稿](../work/review-collision-mass-laplace-quantile.md)。结论按实际有限模型、原始 current 律、证明和来源判断。**原始“三维临界 Ising 模型的非高斯共形标度极限”联合问题仍未解决。**

## 1. 实际采用对象与角色

作者为 current_six_degree_continuation 与 root。前者给出正半群组合及有限图、重复标记、完整 Schwartz 源和临界应用；root 保留生成元估计中正在变化的 \(\Phi_g\)，得到指数形式，并参与前置证明检查。root 不是本稿的独立审稿者。

review_native_initial_cost 在作者 v1 冻结后逐式独立重构 LQ1–LQ27，于 2026-10-08T07:18:46.950012+00:00 冻结完整审稿，结论为限定范围内 PASS，无必修数学改动。该 reviewer 没有参与 LQ 冻结前的推导；其此前其他审稿不计为多个独立意见。

| 原冻结对象 | UTF-8 字节 / LF | SHA-256 | Git blob |
| --- | --- | --- | --- |
| LQ 作者稿 | 19436 / 265 | 417185f613857948ac1eca79f996b46e1dcb7389cf2d1cedced8a27a1311b07d | f93514bfb68d7d2dcdd05fa5422447de93945098 |
| LQ 独立审稿 | 36508 / 357 | fba9031bc70b22ab99313327b7752165c237e1c036d55a5c8bc95948358b1851 | 6fac0d32c624fe02415d0d5ab15446680752a635 |

[冻结原文和可逆采用差异](collision-mass-laplace-intake/frozen-manuscripts.json)保留两份完整原文。采用版加入历史阶段说明，并将唯一会被Markdown误解析为链接的混合量记号改为内联数学 \(T_w^{[z]}(U)\)；这是可逆的公式展示修正，数学内容和全部display公式保持。[来源账本](collision-mass-laplace-intake/source-identities.json)嵌入完整作者账本350 LF/冻结24 LF、reviewer账本692 LF/冻结268 LF、primary阅读范围和root角色记录。作者22项来源、reviewer冻结清单36个文件均已按实际字节重算；检验哈希不等于宣称全文阅读。

root已读作者265 LF和完整独审357 LF及其全部账本；合并显示曾截去账本中间一段，已单独重读320–410行补齐。root本接续还全文读SX295/审稿250、CLKR163、PC293、FM307；保留本连续会话此前SM349、SB258、CLK303、CL311/CLR89、DS224/审稿121、FE215/审稿139及ID的完整阅读。MS本次只补读1–140，足以核查所用固定尺度比的方块方差证明，不宣称新全文阅读314行。其他旧review或raw/canonical映射不因引用而自动成为root新全文审计。MQ259/完整审稿199及新peer334 NS/QT读作后续路线背景，不加入本有限定理前提。

## 2. 有限图中证明了什么

对象是任意有限自由边界、零场、有限非负二体耦合的 Ising 图。固定自源 \(f\ge0\)、\(f\ne0\)，四个物理源位置都用同一 \(f\)，原 pair-pair current 正规化是 \(V_f^2\)，碰撞概率为 \(\delta_f=D_f/(2V_f^2)\)。源集按异或计算，物理重复位置仍逐个保留。观察权重只要求 \(0\le g\le a_0f\)，不改变端点抽样或原两条 sourced current。

令
\[
F_z=\langle X_f\sigma_z\rangle,\quad q_z=-\kappa_4(X_f,X_f,X_f,\sigma_z),\quad
D_f=-\kappa_4(X_f),\quad
\Phi_g=\sum_zg_zF_zq_z,\quad r_g=\Phi_g/D_f,\quad c_g=5a_0F_*.
\]
\(F_*\) 是初始图上最大的 \(F_z\)。真实双 vacuum 完整分量清除的 \(K_w\) 给出 \(Q_g=\sum_wg_w(I-K_w)\) 与正半群 \(P_t=e^{-tQ_g}\)。

CL 的源增加必须满足“增加源集包含于连接目标”；用 \(A=a\triangle z\subset\{a,z\}\) 的完整分量分解及 GKS，保持 \(b,c,d,z\) 的物理奇偶计数，可覆盖全部重复标记。归一化 CLK 四阶比较给每个实际诱导补域上的 \(F_z,q_z\) 单调性。原始不除以混合累积量的清除恒等式、同源收缩和乘积损失依次给
\[
\Phi_g\le Q_gD_f\le4\Phi_g,\qquad
0\le Q_g\Phi_g\le5a_0F_*\Phi_g.
\]
这里不把 \(Q_g\) 当作保序算子。只将已证明的逐点估计送入正的 \(P_t\)，得到 \(P_t\Phi_g\ge e^{-c_gt}\Phi_g\)。DS 的原标记 Laplace 恒等式保留完整记录、碰撞正规化和删除命中源位置的零约定，因而
\[
1-\widehat{\mathbf E}_f e^{-tM_g(K)}
\ge {r_g\over c_g}(1-e^{-c_gt}).
\]
由 \(1-e^{-tM}\le ts+\mathbf1_{\{M>s\}}\)，取 \(s=\eta r_g,\ t=-\log\eta/c_g\)，得
\[
\widehat{\mathbf Q}_f(M_g>\eta r_g)
\ge {r_g\over5a_0F_*}(1-\eta+\eta\log\eta),\qquad0<\eta<1.
\]
尤其半阈值的下界是 \((1-\log2)r_g/(10a_0F_*)\)。零耦合、断开图、删空图和零观察权重均按原稿约定覆盖。证明没有用六阶累积量的普遍符号，也没有先假定质量二阶矩预算。

## 3. 实际临界态中的含义与极限顺序

取原三维最近邻临界自由态，任意固定非零非负 Schwartz 自源 \(f_R(x)=f(x/R)\)。每个固定实数 \(R\) 先完成有限源/端点截断及真实自由外框极限，再去掉观察权重尾，最后令 \(R\) 增大。FE/ID 的原完整有色整数 current 记录 TV 与固定 \(R\) 的 \(\ell^1\) 尾控制保证仍是原 \(\widehat{\mathbf Q}_{f,R}\)。此时 \(D_R\ge2\sum f_R^4>0\) 只用于固定 \(R\) 合法条件化，不推出随 \(R\) 一致的正碰撞幅度。

SX 的正锥四阶根 Minkowski、不重置源权重的整数方块覆盖及平移/GKS估计给
\(F_{*,R}\le C_f\chi_R\)。在 \(f\) 的固定正核心取格点方块 \(C_R\) 和观察者 \(\psi_R=\mathbf1_{C_R}\)，则 \(D(\psi_R)\ge c_fD(f_R)\)、\(r_{\psi,R},r_{f,R}\ge c_f\chi_R\)。同一源律下可得
\[
\widehat{\mathbf Q}_{f,R}(M_{f_R}\ge c_f\chi_R)\ge p_f,\qquad
\widehat{\mathbf Q}_{f,R}(|K\cap C_R|\ge c_f\chi_R)\ge p_f
\]
对全部充分大的实数 \(R\) 成立。这两个首先是各自的事件下界，未擅自把它们宣称为同一交集。完整 Gaussian 自源也覆盖，无需改成截断或核心条件端点。

令 \(B_K\) 是原两 current 之和的奇边所邻接的顶点，\(O_R=\sum_{z\in B_K}f_R(z)\)。SX 的完整六方向核与多项式包络给
\[
\widehat{\mathbf E}(M_{f_R}-121O_R)_+^2
\le C_f\{(1+\log R)^2+\chi_R/R\}=o(\chi_R^2).
\]
结合正分位和仅一阶的 \(\widehat{\mathbf E}M_{f_R}\le C_f\chi_R\)，存在固定 \(0<a_f<b_f\)、\(q_f>0\)，使
\[
\widehat{\mathbf Q}_{f,R}(a_f\chi_R\le O_R\le M_{f_R}\le b_f\chi_R)\ge q_f.
\]
这里只用已保留的非严格增长 \(\chi_R\ge cR^{4/3}\)，没有假设纯幂指数或 \(\chi_R\gtrsim R^{3/2}\)。若研究已指定一个SQ尺度列，同一结论可以限制到该列，不另造子列。

## 4. 来源层级和原始文献边界

主要原 finite identities 来自 [SC/CLK](https://github.com/TheorySwampland/ising-model/tree/29b0c25b8764898bb24a2923ecec48dee1841edc/research/critical-3d-ising-conformal-limit-defect/work)、[CL](https://github.com/TheorySwampland/ising-model/blob/1739c5b956c9a7c87cc5c6dfc84eecf7c0145c9a/research/critical-3d-ising-conformal-limit-defect/work/current-localization.md)、[SM/SB](https://github.com/TheorySwampland/ising-model/tree/511bb633b9fea4a6377ec56cbca23174b99c7188/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work)、[DS](https://github.com/TheorySwampland/ising-model/blob/dc2f081faeb40e8d6db2e76f7d93ebbe9a9bde34/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/deletion-semigroup-marked-laplace.md)。Schwartz/核心/总奇边提升主要用 [SX及其完整审稿](https://github.com/TheorySwampland/ising-model/tree/4bfe526073b4ebd0e62311300de114f03e05a41a/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work)，有限源原律传递用本unit FE/ID。各来源的不可变commit、Git blob、字节和实际读段均在账本中。

独审实际全文读取26份相关来源中的25份，HP只读1–75和240–365；并重构需要的步骤。独审还直接读取 [Ding–Song–Sun arXiv v3](https://arxiv.org/html/2107.09243v3) 的有限模型、Theorem1.1、Corollary1.3、完整有限证明和第一个推论证明，以及 [DLQ作者PDF](https://www.ihes.fr/~duminil/publi/2021XORII.pdf) §3.2所需的完整分量分解和Lemma3.3源增加证明。DSS导出正锥Hessian/Minkowski的步骤在本独审另行重构；DLQ的目标包含假设没有省略。未取得原PDF/HTML原始字节时，账本只记实际返回页面/行段，不虚构来源哈希或整篇原始文献审计。root的DLQ实际阅读和reviewer额外DSS证明阅读分别记载，不混作一个角色的工作。

临界态连续性、临界双current有限分量屏障、局部整数current收敛、红外/MMS及增长所需的历史外部输入继续保留FE/WX/SX/SG已声明的来源和适用范围。此次没有宣称重读所有历史原始证明。其他unit地位平等；来源所属unit和模型名称本身均不构成证明。

## 5. 已关闭的小缺口与仍未关闭的主缺口

本批关闭固定非负Schwartz自源下的“先有碰撞条件一阶质量，再要正分位”缺口。旧SX中“若二阶预算成立即可用Paley–Zygmund”的充分条件继续作为历史有效结论；现在有不依赖该更强预算的另一条证明。

仍未证明原质量、总奇边质量或实际adaptive补偿量的统一二阶预算，也未证明指定六阶清除负部预算。这些问题不能由两个量的差被控制而自动解决。原无条件律始终有
\[
\mathbf Q_R(E_4\cap A)=\delta_R\widehat{\mathbf Q}_R(A),\qquad \delta_R={D_R\over2V_R^2}.
\]
总奇边顶点集不等于某一条原current的native奇边分量；碰撞条件下的正分位不直接给无条件正幅度、native capacity或完整hard记录恢复。

远端准备快照已包含3.3.4 batch14的两次提交及36条peer路径；root只读其NS/QT主稿和完整审稿，未改peer文件，也没有把它们作为本批前提。NS保留原未条件化双current律；QT保留同一SQ上的平面迹与微观hard恢复之间的区别。后续可独立采用或复核；本批数学范围不因此扩大。

第55批[已发布回执](publication-batch55.json)记录完整Gaussian/erasure大强度hard-gap尾的等价，未证明共同尾为零。实际native/完整hard恢复、正Binder幅度、固定纯幂全网格场与全部Schwartz矩、完整OS/聚类和Möbius/SCT共形协变仍开放。下一稿AQ在独立审查中，尚不作为本批已采用结果。
