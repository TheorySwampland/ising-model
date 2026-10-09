# 第三十七自然研究批次：实际删边图的全第二源尾控制与 QVL 接口

2026-10-09 UTC；Unit **Ising 3.3.4**。本批接续已完成原始正文核验的第36批，只修改本 unit。原始“三维临界 Ising 模型的非高斯共形标度极限”联合命题仍 **OPEN：未证明，也未反驳**。

本批采用两项范围明确的成果。第一，CDT 在实际三维查询图上，用原根簇的大小控制第二源证书和第一源相关函数的极小值占用；第一源结论覆盖任意第二色源集合，但门槛的指数目前是三次量级。第二，完整读取既有 QVL 主稿及其完整非作者审稿，将 proper Q 的普通自旋方差损失和有限截断 fresh-spin 接口接入本 unit。QVL 的小方差损失不替代源比、完成测度或奇响应估计。

[CDT 冻结主稿](../work/cubic-damage-source-tail-batch37.md)由 audit_native 独立形成，[完整非作者审稿](../work/review-cubic-damage-source-tail-batch37.md)由 audit_response 给出 PASS、零必修。Root 提出研究问题并选择作者提出的三次路由方向，没有提供该证明。QVL 原作者是 unit 3.3.3 的 native_query_intake，完整非作者审者为 review_native_initial_cost；[本批采用合同](../work/qvl-adoption-contract-batch37.md)由 audit_scale 整理。Root 与 scale 的读取都不增加 QVL 或祖先审稿票，MC 明标 SELF 的审查仍是自审。

## 1. 远端接续和原问题

本批只读基线是 **399c3ff0ed6749a2be6c0d6bb8cd93b88fb415fa**，tree **283ff39e8690c0d61ec0455054208c90baa3a49b**，观察于09:36:19 UTC：10997 个非目录叶，13 个平等 unit，本 unit 794 叶。788 个旧非导航文件中，785 个本地逐 blob 核同，3 个 remote-only 叶由完整树保护。详见[远端地图](../input/remote-main-intake-batch37.md)。较晚其他 unit 的改动不因出现在树中就成为本批证明前提。

第36研究提交 **c181202695ffedf02535c5b70d80a6816d5628f6** 的24份完整原始 UTF-8 正文，共1407235 B，全部逐字节和五身份核同；独立回执 **399c3ff0…** 的27229 B／594 LF也已全核。首次候选 b8155798… 的分支更新返回 UNKNOWN GraphQL 错误；随后只读看到另一 unit 的回执 f78c4535… 是原父 e986cfaa… 的直接后继，own775 不变。原24个冻结 blob 在新父上重新整合，CAS成功，保10972个未选旧叶；回执保10996个既有叶。底层接口错误原因未独立确定，不把第一次尝试时间误报为已发布时间。完整事件沿[第36回执](publication-batch36.json)保留。

原题仍要求固定零场、最近邻、单位耦合三维临界自由 Ising：存在固定正数 \(c_{\rm norm}\) 与 \(\Delta_\sigma\in(1/2,1)\)，纯幂归一化后得到全实 mesh、无需抽子列的同一 \(\mathcal S'\) 场，全部固定实 Schwartz 混合矩收敛；同场非高斯、完整 scalar OS 条件及聚类、分离点光滑核和归一化二点函数，以及包括 SCT 的全部有限有效 Möbius 协变。这里的 \(c_{\rm norm}\) 不等于下文四阶矩比 \(c_R\)。本批不把这些要求弱化为相对归一化、子序列或 fresh-spin 近似。

## 2. 原法则、原核心和所控制的量

固定一个实尺度 \(R>0\)，令
\[
 w_R(z)=e^{-|z|_2^2/(2R^2)},\quad X_R=\sum_z w_R(z)\sigma_z,
 \quad V_R=E X_R^2,\quad c_R=E X_R^4/V_R^2=3-2\delta_R,
 \quad\lambda_R=\sup_z\sum_y w_R(y)G(z,y).
 \tag{37.1}
\]
保留所有有序物理标记及其重复；仅源集合按模二消去重复。以下表中原先验和实际两流来源均不得互换。

| 法则 | 物理标记先验 | 实际两流源 |
|---|---|---|
| \(\mu\) | \(w_aw_bG(a,b)/V\) | \((ab,\varnothing)\) |
| 本 unit 原 \(P\) | 两个独立的原 pair 先验 | \((ab,\varnothing)\)，目标 pair 不给第二流换源 |
| QVL 的 \(P_{\rm phys}\) | 相同的两 pair 先验 | \((ab,xy)\) |
| 原 proper \(Q\) | \(w_aw_bw_xw_y g(abxy)/(cV^2)\) | \((abxy,\varnothing)\) |

原 nominal NS 仍从 \((ab,\varnothing)\) 开始，保留两色回答和原更新顺序。共同停时在下一条边会分离目标 \(x,y\) 的答案揭示前停止；那条边不计入已答查询或实际删边。其他原允许退出答案按既有规则保留。CP 只用真实单顶点附件分解，同时保留两个目标。

在实际 prequery 核心 \(B\) 中，\(A_1,A_2\) 是两投影名义源，未读实际源为 \((L,A_2)\)，其中 \(L=A_1\triangle\{x,y\}\)。记
\[
 s=g_B(A_1),\qquad r=g_B(L)/s,\qquad b_0=G(x,y),
 \qquad Z=r/(cb_0),\qquad b_F=A_F/r.
 \tag{37.2}
\]
\(A_F\) 是原已积分的辅助分离量；\(b_F\in[0,1]\) 不等于实际第二流连接事件。所有 core、目标、source、stop 和 filter 都留在其自己的真实前缀上。

设 \(K=K_a\cup K_b\) 为实际原两整数流并支撑中的两个生成根组件，保留单点和重叠，令
\[
 U=|K_a|+|K_b|,\quad M_w=w(K_a)+w(K_b),\quad D=\|a-b\|_\infty.
\]
固定源临界有限性使这些根组件几乎处处有限。原 rooted-query 归纳给出每条真实删边的起点在 \(K\)，故删边端点在 \(N_1K\)，且原 clock 满足 \(\sum_{k<T}w(z_k)\le6M_w\)。该归纳和 clock 归于既有 OQ／RSO，CDT 不将其重署名为新定理。

## 3. 第二源的可用短证书

CDT 首先证明实际投影第二源 \(A_2\subset K\)，并可在实际未读第二流各有限分量中选一组 T-join，其总边数 \(\ell_2\le U\)。最小有限 join 可按固定可数顺序在 prequery 图上选取；证明中的未来流仅证其存在，不把未来路径作为已知输入。

设 \(t=\tanh\beta_c\in(0,1)\)。SC 的真空锚点证书满足
\[
 \kappa_0=\frac{t^{\ell_2}}{g_B(A_2)}\ge t^U.
 \tag{37.3}
\]
这里采用最短／至少同样好的可预测证书；不能任意挑一条更长 join 后继续声称同一界。源分母不可删除，\(\kappa_0\le1\) 来自原 GKS 比较。

保留原旗标 \(Z\le M\)、\(G_H(x,y)\ge\rho_{\rm cov}b_0\)，其中 \(M>0\)、\(0<\rho_{\rm cov}\le1\)，令 \(\eta=\min\{1,\rho_{\rm cov}/(cM)\}\)。在这两个旗标上，原 SC 证书 \(\gamma\ge\eta\kappa_0\)。因此，对原可预测 \(d_k=m_k b_{F,k}\in[0,1]\)，旗标纳入 \(m_k\)，且任意实数 \(n\ge0\)，
\[
 E_Q\sum_{k<T}w(z_k)d_k\mathbf1_{\{\gamma_k<\eta t^n\}}
 \le 6E_Q[M_w\mathbf1_{\{U>n\}}].
 \tag{37.4}
\]
这控制的是随 \(n\) 下降的极小证书门槛。它没有控制一个固定 \(\varepsilon>0\) 下全部 \(\gamma<\varepsilon\) 的原占用量。

## 4. 三维有限删边路由和全第二源的小源尾

CDT 的第二步是实际三维几何。两个原连通根集合分别含 \(a,b\)，总大小为 \(u\)，距离为 \(d\)。取 \(q=u+d+2\)。全部删边端点位于以 \(a\) 为中心的立方体内部；其外表面 \(\partial Q_q\) 的最近邻图连通，表面边没有被删。任何已有连接路径在盒外的游走段都可以沿该未损坏表面替换，再去掉环。

真实 CP 附件只通过单顶点接入。两端在 \(B\) 的简单 \(H\)-路径不会穿入一个附件再由另一点离开；因此替换后所需的路径仍能保留在实际 \(B\) 中。对全部偶源选一个连通子图的 spanning-tree T-join，而非为每对源重复支付整个盒体积，得到
\[
 s=g_B(A_1)\ge t^{\Phi(U,D)},\qquad
 \Phi(u,d)=(2u+2d+5)^3.
 \tag{37.5}
\]
有限盒版本只在该路由盒包含于外部环境时使用；真正无限临界图上的结论由其自身几何证明。这里没有任意图定理，也没有依赖 \(A_2=\varnothing\)、正连接概率或正 \(\gamma\) 的假设。

于是所有第二源扇区都满足
\[
 E_Q\sum_{k<T}w(z_k)d_k
       \mathbf1_{\{s_k<t^{\Phi(n,D)}\}}
 \le6E_Q[M_w\mathbf1_{\{U>n\}}],\qquad n\ge0.
 \tag{37.6}
\]
门槛中的 \(D\) 是原物理标记的可预测量。若加 \(D\le AR\)，可以用 \(\Phi(n,AR)\)；去掉这个旗标另付 \(6(E_QM_w^2)^{1/2}Q(D>AR)^{1/2}\)。固定 \(R\) 下标记紧性只给 \(A\to\infty\) 的消失，不给 \(R\)-统一速率。

## 5. 原标记、精确账目和尺度门槛

每个允许的原目标和 mask 都保持原先验。对上述任意可预测指标 \(I_k\)，既有源消去给出
\[
 cE_Q\sum_{k<T}w(z_k)m_k b_{F,k}I_k
 =\frac1V E_\mu\sum_{x,y,k<T_{x,y}}
   w_xw_yw(z_k)m_k A_{F,k}I_k.
 \tag{37.7}
\]
左边的 \(c\)、右边的 \(1/V\)、每个目标自己的 \(T_{x,y},B,A_1,A_2\) 都不可省略。重复目标／零分离量分支按原零费用规则处理，不另行再归一化。

沿已审 RM 接口，对 \(R\ge R_0,L\ge16\)，
\[
 E_QM_w^2\le60\lambda_R^2/c_R,\qquad
 Q(U\ge L\lambda_R)\le p_R(L)
 :=\min\{1,(2\delta_R+C L^{-1/2})/c_R\}.
 \tag{37.8}
\]
原缺陷转换的系数 **2** 保留。代入(37.4)或(37.6)，左边除以 \(\lambda_R\) 后，上界为 \(6\sqrt{60/c_R}\sqrt{p_R(L)}\)。第二证书门槛是 \(\eta e^{-\log(1/t)L\lambda_R}\)，第一源门槛是 \(e^{-\log(1/t)\Phi(L\lambda_R,D)}\)。

还有一个不换先验的宏观标记版本。固定 \(A,\rho_{\rm sep}>0\)，在原事件
\[
 I_{A,\rho_{\rm sep},R}=\{a,b,x,y\text{ 四点互异},\ D\le AR,
   \min_{v\in\{b,x,y\}}\|a-v\|_\infty\ge\rho_{\rm sep}R\}
\]
上，实际第一流的源是四点。含 \(a\) 的有限源分量必须连接另一源，故 \(U\ge\rho_{\rm sep}R\)，从而 \(D\le(A/\rho_{\rm sep})U\)。令
\[
 \Psi_{A,\rho_{\rm sep}}(n)=\bigl[2(1+A/\rho_{\rm sep})n+5\bigr]^3.
\]
在(37.6)中保留该原指标，可把第一源门槛换成 \(e^{-\log(1/t)\Psi_{A,\rho_{\rm sep}}(L\lambda_R)}\)，仍得相同归一上界。这不假设 \(\lambda_R/R\) 的增长，也不提供该标记事件的正频率。

在一条**实际给定**的 \(\delta_{R_j}\to0\) 分支上，固定所有原旗标和参数，先 \(\limsup_{j\to\infty}\)，再 \(L\to\infty\)，这些归一极小源占用界消失。固定源／有限 join 与实际图几何在前，有限 horizon、Tonelli、固定 \(R\) 的完整 Gaussian 在后，尺度极限最后。CDT 不制造该分支，也不证明它与所需 \(H\) 族相交。

## 6. QVL：普通方差损失的已证接口

QVL 在有限图上令 \(K_*\) 为原 proper Q 四个物理根的完整并组件，\(\ell(S)=1-V_w(G\setminus S)/V\)。另在 \(\mu\) 下令 \(C\) 为完整生成组件，\(s_2=E_\mu\ell(C)^2\)，\(e_1=E_\mu D_{G\setminus C}(w)/(2V^2)\)。其确切恒等式为
\[
 cE_Q\ell(K_*)=4\delta-3s_2+2e_1,\qquad
 \delta/c\le E_Q\ell(K_*)\le\mathcal B(\delta)
 :=\min\{1,3(2\delta-\delta^2)/c\}.
 \tag{37.9}
\]
它通过既有 RC 的正活动／meeting 交换和 XC 的三配对分配恒等式得到。配对恒等式只作用于标记和总流的 color-blind 测试；不能把它移到分色查询历史上。下界仅关于有限完整根并，不是查询损失下界或 \(\delta\) 的正下界。

原实际查询删边都接触 \(K_a\cup K_b\subset K_*\)。保非负系数后用 GKS 得 \(V_w(G\setminus K_*)\le V_w(H)\le V\)，从而真实查询损失满足
\[
 E_{Q_R}\sum_{k<T}\frac{V_R(H_k)-V_R(H_{k+1})}{V_R}
 \le\mathcal B(\delta_R)\le6\delta_R/c_R.
 \tag{37.10}
\]
实际无限临界模型上该式按非负级数解释，对每个固定非零非负 summable 源成立，特别对每个实 \(R>0\) 的完整 Gaussian 成立。它本身不需要 \(H\)、SQ、初始 \(L^p\) 或缺陷塌缩假设；给定塌缩分支才可推出损失趋零。它不把有限完整根并恒等式直接升级为无限体积恒等式。

QVL 的临界证明先固定有限源和查询 horizon，以忽略目标分离的局部 emergency-stop 轨迹作上界，原共同停时不变；再用 KS 的固定源和有限删边 tilt 过外部自由盒。固定 \(R\) 下，截断源律是完整 Q 条件于四标记都在截断内，损失泛函误差不超过 \(4\|w\|_1\|w-v\|_1/V_w\)。最后以非负性移去 horizon。没有无权平均寿命或无限删边 Gibbs 唯一性输入。

对有限个确定性 probes \(\lvert f_j\rvert\le A_jw_R\)，QVL 沿既有 MC 的源适配 FK 子簇颜色继承，给出同一个 fresh-spin 耦合：上侧每个记录条件下都是原自由场，因此独立于整个实际记录；下侧是实际 \(H_{T\wedge n}\) 上新抽的自由自旋。令 \(Y_j=M_{f_j}/\sqrt V\)，则
\[
 W_2^2\bigl(\mathcal L(Y^{\rm fresh}_{H_{T\wedge n}}),\mathcal L(Y_G)\bigr)
 \le\Bigl(\sum_j A_j^2\Bigr)\mathcal B(\delta),
\]
\[
 |E[Z\Phi(Y^{\rm fresh}_{H_{T\wedge n}})]-E_QZ\,E_G\Phi(Y)|
 \le\|Z\|_\infty\operatorname{Lip}(\Phi)
       \sqrt{\Bigl(\sum_j A_j^2\Bigr)\mathcal B(\delta)}.
 \tag{37.11}
\]
这里 \(Z\) 是任意有界实际 Q 记录测试。每个有限删边图的耦合可由外盒紧性得到，再在可数图族中选核；signed probes 用误差协方差的逐项非负性，不用 Loewner 序。该接口的本批采用范围仍是冻结合同的有限 horizon；实际完整停时的适用域组合另行处理，原合同不回写。

## 7. 已付与仍缺的界面

| 已有或本批已付 | 仍不能由它推出 |
|---|---|
| SC 指定正证书扇区的线性极小源门槛 | 固定 \(\varepsilon\) 下全部低证书占用量 |
| CDT 全第二源扇区的三次指数极小第一源占用 | 正幂逆源积分、带空间／target／core 权重的完整费用 |
| 实际 Q 普通物理删边损失 \(O(\delta)\) | unsigned parity-response、KL 或源比损失的同阶估计 |
| 有限截断 fresh-free-spin 的同耦合和记录因子化 | 生成该流的条件自旋、原 P 完成图或额外 CP 核删除 |
| 宏观原标记旗标下 \(D\lesssim U\) | 该旗标／合法 odd trial 的正概率、正响应或同 \(H\) 族捕获 |

CDT 三次门槛弱于 RSO／SC 已付扇区的线性门槛，贡献在于覆盖所有 \(A_2\)。后继 LR 已另行完成线性路由的候选与审稿，FMV、实际完整停时 QST 也分别接续；本批不将这些后继结果倒填到冻结 CDT 或 QVL 合同中。原非高斯幅度、固定纯幂归一化、唯一全 mesh 同场、完整光滑 OS／Möbius 构造仍未完成。

## 8. 来源、读取和可复核材料

[来源主索引](../input/batch37-source.json)、[采用范围](../input/adoption-scope-batch37.md)、[来源核算备忘](../work/source-accounting-batch37.md)和[可逆结构](../input/source-accounting-batch37.json)保持三本原账及其全部角色。9份原件共210339 B／3775 LF；另3份来源准备312445 B；合12份逐字副本522784 B／10123 LF，0 CR。28个顶层来源 occurrence／16个唯一 blob，CDT作者8、审者8、QVL reader12。126条递归完整身份声明对应35个本地路径／blob。

三个原历史树内有17个绑定 occurrence、11个未绑定 occurrence；含镜像的旁表共38个不同 ref/path/blob，不能称为38个 canonical 证明。显式 canonical／历史行22条。当前399c旁表另记16 blobs／45 paths，28 occurrences都有匹配，不回写原 null。QVL 外置容器保四份原始正文，其中两份 peer 账本共32个外置来源条目仅作元数据，不成为新顶层来源；六条 inherited chain、八份 SC／RSO 支持元数据各保原范围。

Root 完整读 CDT236LF、审稿146LF、QVL合同116LF，另完整读 QVL canonical 主稿283LF和审稿124LF；三原 freeze 共312LF，来源 memo74LF／freeze229LF和全部28条 reading／role／use 投影也已读。三本原账、审稿内嵌作者账及四个外置 QVL 原件均逐字核验；canonical 主审仅两行导航可逆移除。未声称本批新全文审查 RC／XC／OQ 整条祖先链、FT 更强拓扑或 ADS／Edwards–Sokal primary，也不继承其他 actor 的全文读取量。

新 Python 全经 `uv run --no-project python`，仅身份、树、JSON与文本元数据；数学程序、枚举、模拟、旧 checker、收到的 helper 执行均0。来源准备原有 TypeError 和显示补读保持原记录；root 两次过大 schema 显示及一次只读 list/dict 误判的 AttributeError 已用有界、类型明确的读取补核，无原件写入或数学失败。Root正式副本核验脚本首次运行通过。各冻结作者 pending/null 与后到审稿分别保存。

六导航采用可逆操作；整组交[最终转录核对](../work/check-batch37-report-transcription.md)后，再按 fresh-parent／所有未选 mode-type-blob 保护／CAS／全部原始正文读回／独立回执发表。[发布 manifest](../check/batch37-manifest.json)绑定冻结材料；实际发表与原始正文读回另由独立回执记录，不预填将来的成功。
