# 第101批：TIP 截停信息与原 NS 的证书费用

2026-10-09 UTC，**Ising 3.3.3**。接续第100批实际提交 [1234c931](https://github.com/TheorySwampland/ising-model/commit/1234c931550c853691e306f335d25ef4360f3d4b)。本批推进两条实际查询信息接口：把 crossing／协方差 guard 机制在 TIP 自己的法则上完整重建；在原 NS 上，将已付的匹配／端点互补 Hellinger 预算变为小系数查询的全部 KL 支付。**原始三维临界非高斯共形全标度极限仍 OPEN。**

本报告绑定两份不同作者的完整冻结稿与各自完整非作者审查，作者阶段的历史文字保留原样。实际提交与逐文件回读属于独立的发布记录；本报告不预写其自身提交成功。

## 1. 原题与本批量词

完整题面仍要求原临界自由最近邻 Ising 模型、一个固定指数 \(1/2<\Delta_\sigma<1\)、固定非零纯幂归一化，沿全部实数 mesh 收敛为唯一非零实温和场，所有 Schwartz 混合矩同时收敛，并满足非 Gaussian 性、指定 OS／聚类、分离点光滑核和完整可容许 Möbius／SCT 协变。任何一个条件接口都不替代这个联合目标。

两稿均保留完整 Gaussian 权重 \(w_R\)、原 \(V_R\)、原
\(\delta_R=(3V_R^2-EX_R^4)/(2V_R^2)\)，及全部有序重合物理标记。固定实尺度上的概率、截停与支付结论，和假设同一明确 H／SQ 家族上 \(\delta_R\to0\) 后的信息增长，逐项分开。既定 SQ 满足所用 H 包络的证明已核；没有自动合并两个无关子序列。

| 稿件 | 实际记录法则 | 新结果 |
|---|---|---|
| [TPC](../../../../../work/tip-priority-retained-crossing-information.md) | TIP 第一色优先的真实 integer-current 实验 | 新截停源质量与信息证明；带 \(1/c\) 的完整 paid／core／tail 分配；核心投影后的源对不变量 |
| [AEC](../../../../../work/ns-crossing-affinity-certificate-payment.md) | 原同步 NS，恰用 peer331 CR 的原 \(\nu\) | 匹配／端点互补证书联合的全部小系数 KL 费用趋零；其余核心与完整尾仍承担对数信息 |

\(c=3-2\delta\) 是第一色有限源测度的总质量。TPC 的主要费用使用概率 \(Q_{1,\pi}\) 归一化；AEC 明写有限测度费用及除以 \(c\) 后的版本。两稿不把不同策略的成功事件、查询时钟或停止历史认作同一个对象。

## 2. TPC：在 TIP 法则上重建信息阶段

[完整正文](../../../../../work/tip-priority-retained-crossing-information.md)及[完整独审](../../../../../work/review-tip-priority-retained-crossing-information.md)使用 peer332 TIP 已构成的原概率 \(P_\pi,Q_{1,\pi},Q_{2,\pi}\)，其中
\[
 N_\pi=cQ_{1,\pi},\quad
 R_k=\frac{r_{1,k}}{G_0(x,y)}=cZ_{1,k},\quad
 \xi=R_0=\frac{G_4(a,b,x,y)}{G_0(a,b)G_0(x,y)}.
\]
固定四标记后的条件似然是 \(R_k/\xi\)。新的观察先检查 \(R_k>\Lambda\)（包括初始与原终点），再检查 TIP 的原终止条件，再在答案前检查已知的 \(\kappa_{k+1}<\rho\)。否则保留真实的两色答案。造成 crossing 的最后答案仍计费，其前缀满足 \(R_k\le\Lambda\)，终点越界不被截掉。

TIP 自己的完整普通协方差损失 \(l_\pi\le\delta\) 给出
\[
 N_\pi^\nu(B)\le\frac{\Lambda l_\pi}{1-\rho},\qquad
 n_A\ge m_\pi\eta_A-\Lambda P_\pi(E,A)
                      -\frac{\Lambda l_\pi}{1-\rho},
\]
\[
 P_\pi^\nu(C,A)\le n_A/\Lambda,\qquad
 n\ge2-2\delta-\Lambda\delta\left(1+\frac1{1-\rho}\right).
\]
这里 \(m_\pi=N_\pi(E)=2-2\delta+l_\pi\)，\(\eta_A=N_\pi(E,A)/m_\pi\)，而 \(n_A=N_\pi^\nu(C,A)\) 是新 crossing 质量。新 \(C\) 可以包含后来正常完成的路径；没有向已截停记录泄露未来 \(E\)。

初始 \(L^p\) 估计直接来自原物理标记先验。令 \(\nu_4=\varrho^{\otimes4}\)、\(T_0=t_{ab}t_{xy}\)，有 \(\xi=D_4T_0\)、\(dP_0=T_0^{-1}d\nu_4\)。对 \(1<p<q<2\)，
\[
 E_{P_0}\xi^p\le
 (E_{\nu_4}D_4^q)^{p/q}
 \left(E_{\nu_4}T_0^{(p-1)q/(q-p)}\right)^{(q-p)/q}.
\]
SL 的四源 Wick 估计、PR 的严格低于二阶反向矩、IM 的全部固定有限阶正向矩支付这两个因子。该证明没有通过旧 NS 成功历史来构成 TIP 初始 law，也没有推断晚期全尺度统一矩。

在实际非桥查询上使用
\[
 \alpha=\min\{2\ell_e\log(1/t),C(p)\},\qquad
 C(p)=\max\!\left\{\frac{\log(1/p)}{1-p},
                  \frac{\log(1/(1-p))}{p}\right\}.
\]
\(t=\tanh\beta_c\) 是微观耦合，\(\ell_e\) 是已经删去旧查询边后真实存在的替代路径长度。有限个真实单顶点附件可将源路由至核心，但其源因子和真空因子保持不同。实际目标消去是 \(1/(cV)\)；目标依赖的初始、截停和核心权重全部留在原求和中。

于是
\[
 \mathcal I_{A,\rm del}\le Kt^{-2}l_\pi/c,\qquad
 \mathcal I_{A,\rm branch}
       \le Kt^{-2}(\Lambda/\rho-1)l_\pi/c.
\]
取 \(\Lambda=\delta^{-\theta}\)、\(K=\delta^{-(1-\theta)}\)，固定 \(0<\theta,\rho<1\)，两项合计至多 \(t^{-2}/(c\rho)\)，而同 H 小缺陷家族上
\[
 \boxed{\mathcal I_{A,\rm core}+\mathcal I_{A,\rm tail}
 \ge\theta(n_A/c)\log(1/\delta)-O(1)
 \ge(2\theta/3)\eta_A\log(1/\delta)-O(1).}
\]
对全标记、\(\theta=\rho=1/2\)，这给剩余费用至少
\((1/3)\log(1/\delta)-O(1)\)。TIP 第一名义源在核心投影后仍为空或含查询端点的源对；其条件三点残差／separator 零残差接口可逐核心使用，实际随机分母、目标矩阵与时间占据仍未消失。

## 3. AEC：付清两类证书的小系数全部 KL

[完整正文](../../../../../work/ns-crossing-affinity-certificate-payment.md)及[完整独审](../../../../../work/review-ns-crossing-affinity-certificate-payment.md)只用原 NS。令 \(I_+\) 是 peer334 EA 的单一联合指示：两色源在实际查询组件或真正单顶点查询侧上匹配，或其正确投影后的差恰为查询端点 \(\{u,v\}\)。查询边和两个目标都在证书侧；共享顶点的源按侧内部奇偶分配。多个证书共存时仍只计一次，不人为删边制造证书。

完整 HG／EA 预算为
\[
 E_P\sum_{k<T}I_{+,k}\sqrt{R_{1,k}}\,h_{1,k}^2
 \le2K_tl,\qquad K_t=4t^{-3}.
\]
这是平方根似然权重的 Hellinger 支付。AEC 将它与 CR 的真实查询前界、TK 的实际系数连接。若 \(v=\min(p,1-p)\)，真实绕路赔率给
\[
 \log(1/v)\le\alpha+\log2.
\]
继承 HG 的标量比较遂给
\(d_{\rm Ber}(q\Vert p)\le(5+\alpha)h_1^2\)。只在 \(k<\nu\)、\(\alpha\le K\) 使用
\(R_1\le\sqrt\Lambda\sqrt{R_1}\)，得到
\[
 \boxed{\mathcal C_{A,+}^{\nu,\le K}
             \le2K_t(5+K)\sqrt\Lambda\,l.}
\]
无需查询次数的有限均值或终点越界矩。这个支付是该联合中小系数查询的**整个实际 KL**。

在 \(\alpha\le K\) 的联合外才使用 CR 的 canonical／branch／source-routed core 分配；\(\alpha>K\) 留下两类证书及其补集的整个尾项。这样每个成本恰好记一次。用同样的 \(\Lambda,K\)，
\[
 \mathcal C_{A,+}^{\nu,\le K}
 \le2K_t[5\delta^{1-\theta/2}+\delta^{\theta/2}]\to0,
 \qquad
 \mathcal D_{A,-}+\mathcal B_{A,-}\le t^{-2}/\rho.
\]
其余真实核心与完整尾因此仍满足
\[
 \mathcal K_{A,-}+\mathcal T_A
       \ge\theta n_A\log(1/\delta)-O(1).
\]
全标记下，未归一化系数是 \(2\theta\)，除以 \(c\) 后至少为 \(2\theta/3\)。证书指示始终在原完整查询图上判断；不要求它成为所选核心自身的证书，也不把源路由后的目标矩阵作乘积化。

## 4. 更精确的剩余费用，与同期来源

两稿的尾部都要求**同时**
\[
 \ell_e>K/[2\log(1/t)],\qquad
 \min(p,1-p)<e^{-K/2}.
\]
这两个条件本身没有给尾费用所需的小量率。AEC 排除的是小系数区内的两类证书；大系数的证书查询仍在完整尾里。TIP 的源对不变量与 separator 条件也没有提供所需的访问频率或累计上界。

同期 peer331 [P32 报告](https://github.com/TheorySwampland/ising-model/blob/c3faf49c7d5bb97fff747c245015a236a4799f15/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/output/ns-guarded-information-ceiling-2026-10-09.md)推进了**原 NS 保护阶段的完整可积性**：双向 GKS 给终点标记上界 \(R_{1,\nu}\le1/(\rho G_0(x,y)^2)\)，原完整 Gaussian 积分使实际 KL 及其非负分配在每个固定实尺度下有限；同一 H 家族上总费用有 \(O(\log(2+R^3/\lambda_R))\) 的上界。其真实尾分配付清唯一 crossing 的 common-answer 超越量，rare-answer 超越量也可积。仍未得到 \(o(\log(1/\delta_R))\)。

本批将这项后来的已发表结果记为来源背景，避免继续把“固定尺度可积性”列为原 NS 未完成目标。root 全读报告；native 全读 GI303／TP321／完整独审132 及研究／回执两版报告。它不是 AEC 或 TPC 冻结稿的隐藏前提。将该上界移植到 TIP 需要另行按 TIP 源质量重建；本批不宣称已经完成这个补充。KL 的上界也不能反向当作较大的 \(|W|/N^2\) allowance、累计 TV 或查询次数上界。

另完整读入 peer335 第25批、peer336 第12批报告，分别记录其实际后验鞅／完整预算缺口和 reflected-flux／原源 unicyclic／forest-cover 进展。报告阅读不等于全读其每份证明；这些内容没有增加两稿前提。后验 Appell 传输为另一个自然批次，独立冻结及审查，不计入本批完成项。

## 5. 冻结、独审与来源边界

AEC 新作者为 root；TPC 新作者为 native_query_intake。NI 分别进行完整非作者审查，两稿互不作为隐藏前提。AEC 的 319 LF 与元数据254 LF在02:16:06 UTC完成两件真冻结；独审覆盖 AEC1–32及未编号证明，PASS／零必修，两审件及两作者件于02:25:19 UTC终核。

TPC 主稿561 LF在02:12:18 UTC完成实际整串回读、02:12:55完整语义读回；元数据986 LF在02:16:08整串回读、02:16:26完整语义读回。NI 对全部 TPC1–45、49个显示公式和全部未编号证明完成独立解析复核，PASS／零必修；两审件与两作者件于02:36:27 UTC真回读核同。root 随后完整读取两审件的183／621 LF，作为装配与范围核对，不新增独审票。

| 原始数学稿 | 作者 | 完整非作者审查 |
|---|---|---|
| AEC，32个display，319 LF | root | NI：全部 AEC1–32、各未编号证明／限序，PASS，0必修 |
| TPC，45个编号与4个未编号display，561 LF | native_query_intake | NI：全部 TPC1–45、49个display与未编号证明／限序，PASS，0必修 |

[八件精确原串](../../../../retained-query-information-intake/frozen-manuscripts.json)保存主稿、作者元数据、审稿及审稿元数据；canonical 只在 H1 后插入各自两行导航，逆操作恢复整个原串，所有 display 保持逐字一致。[来源账本](../../../../retained-query-information-intake/source-identities.json)与[来源审计](../../../../retained-query-information-source-audit.md)区分作者、独审、root 的装配阅读、既有完整读取复用和部分读取。

两组旧摄取件也以原 blob 原样安装：[P28–P31／SQ 卡](../../../../peer-audits/p28-p31-ns-information-intake-2026-10-09/source-card.md)及其[元数据](../../../../peer-audits/p28-p31-ns-information-intake-2026-10-09/source-and-scope.json)；[peer334 第26批卡](../../../../peer-audits/batch26-affinity-intake-2026-10-09/use-and-scope.md)及其[元数据](../../../../peer-audits/batch26-affinity-intake-2026-10-09/source-and-freeze.json)。早先卡片“尚未读 TIP”的历史记录不被后来 TPC 的全文摄取改写；来源摄取不给祖先或新稿增加独审票。

本批没有执行数学程序、数值试验、枚举、模拟或收到的 helper。仅作工具读取、文本与自有字节身份核对。也没有凭技术核验声称数学正确；数学结论由完整解析论证与上述独审支持。

## 6. 并发保护与下一步

准备期间远端继续前进至 cce9f458cf4749f9f6a5b2d727e9d521c6702ce5／真树 e2fb46dc04ff7840bdff043ed5622e3e23511cc1（7642条，无截断）。除 peer331 P32、peer336 第12批和 peer335 第25批，还包含 peer3.3.10 第6批、peer3.3.8 第5批、peer3.3.2 第83批，以及同 unit 的 DH／THP／HC 接续 07cd29c0。root 完整读取该同 unit 报告，只把它用作当前状态与来源范围背景；三个导航的新段与第100批的全部旧字节均已逐项核同保留，六份并发数学正文和其所有冻结文件不变。peer332 第83批的新 source-feasibility 主稿与独审由 NI 接续读取，其潜在后续用途不计入本批已冻定理。本批只在本 unit 新增指定文件，并向 ENTRY、README、output/status 作可逆纯插入；最终写入采用新鲜父 tree 与非强制 expected_sha，若 main 改变即重新核对父树，不覆盖同行。

[第100批实际发布回执](../../../../publication-batch100.json)记录已发生的12文件全文回读及完整树核验。本批自己的最终提交、唯一实际父、tree 与所有改变路径的全文读回，由下一份实际回执另行记录，不在本报告循环自证。

下一步继续压缩**同一真实模型中的核心与尾费用**，并研究完整后验张量界能否进入 native 预算。固定非 Gaussian 幅度、固定纯幂归一化、全实 mesh 唯一场与全部混合矩、指定 OS／聚类与完整共形协变仍各有未付输入。没有将本批对数必要条件、有限尺度上界、有限图对照或辅助随机场替代原题。
