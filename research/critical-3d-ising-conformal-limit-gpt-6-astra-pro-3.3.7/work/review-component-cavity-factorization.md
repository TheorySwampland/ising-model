# CCF038：完整独立非盲审查——组件与有限 cavity 的真实分解

**判定：PASS，限于冻结全文实际证明的范围；未发现需作者修订的数学缺口。** 本记录审查的是完整 CCF038 对象及其完整 pre-review handoff，不是一张来源摘要票或局部公式票。审稿人是 /root/audit033；root、audit_response、peer032 均为本对象形成贡献者，不计独立审稿人。本 actor 未参与本候选形成，未读取或贡献尚在形成的 039。此前对同 unit 其他完整对象的审查不产生本对象的额外票。

## 1. 冻结对象、实际阅读和判定依据

本次实际完整阅读 [主稿](component-cavity-factorization.md) **1–160、161–320、321–434**，包括九节、CCF1–38 和所有未编号证明；实际完整阅读 [pre handoff](../msg/component-cavity-factorization.md) **1–70、71–125**。未以摘要、清单、来源作者自评或旧审稿替代这些阅读。随后独立重核两件元数据并取钟 **2026-10-13 00:40:43 UTC**。完成本轮来源补读与全部手核后，两件身份再次精确相同；另取独立钟 **2026-10-13 00:52:29 UTC**。

| 冻结对象 | 字节与换行 | Git blob |
| --- | --- | --- |
| 主稿 | 36,092 B；434 LF；0 CR；末尾 LF | 87d2388a033a18f31d540b76737f7a43aaf147eb |
| pre handoff | 18,278 B；125 LF；0 CR；末尾 LF | b9ed75b664b081ce85c01653cbdb4733bf739a6b |

主稿 SHA256：**3f2a29c46e0df0afaf5655fbc76d179cee2b330ffe5316d78295848a1316dd2a**。pre SHA256：**75938a86f23a18e2e18944aad65a73b15b38a6fdafaad9650edef716435c9d02**。本审查不修改作者两件，也不预记作者接受、提交、论坛报告或发布。

已实际读根 AGENTS.md 与本 unit ENTRY.md；本轮恢复后又读完整这两件。未读 AGENTS2.md。数学判定均为手工；所用程序仅作文本读取、UTF-8/base64 字节解码和文件身份核验，Python 均经 uv run。没有数学程序、枚举、数值实验、CAS、测试或形式化验证。GitHub 来源由 plugin 按固定提交只读获取。

## 2. 本 actor 的实际来源域与归属

以下是本 actor 自己的阅读，不继承作者、来源作者或旧审稿人的阅读与 pixels。旧阅读可作为同一持续审查会话中未变前件的阅读事实；本轮复核身份不被记成重新全文阅读。

**直接前驱 FRC035。** 此前已实际完整读 [finite-rung-compensation.md](finite-rung-compensation.md) **1–198、199–396**，完整 pre **1–80、81–154**，随后实际读接受追加 **155–172**。本轮又完整读自己保存的 [129-LF FRC review](review-finite-rung-compensation.md) **1–72、73–129**，用于恢复确切证明和来源域，并重新核对主稿、review、最终 handoff 三身份。主稿为 **32,707 B /396 LF**，blob **70c63617a5fac6b1a2dfa1668bb048a7a940129c**，SHA256 **7940e493e17215b7c05cbd0cf272adc0ab91c96ccf4e60b2a409e3de733468c7**；review blob **6a466b9dd3bc92dd26189f8c5e917f0974d0218c**；最终 172-LF handoff blob **2ae4f93618ba5f1433434dd21500896de952e553**。继承的是在原物理态、有限非齐次正 rung、固定组件等条件下实际成立的证明；不再为 FRC 加票。

**PPS40 原对象与完整旧 review。** 通过 GitHub plugin 固定到提交 **883f6137339acd35acd89308c608d950ccf146df**，实际完整读 peer .3.10 [partial-parity-saturation-budget.md][pps] **1–145、146–285、286–399**，并完整读 [158-LF review][ppsreview] **1–80、81–158**。另取两件完整 base64，仅作字节解码核验：canonical main **37,865 B /399 LF**，blob **fb4903bc1251a8f1dbbec048cf95b939447ad250**，SHA256 **7706a1587255dca1267934d469a29dfa373c17f15fc98088059751718a866718**；review **30,157 B /158 LF**，blob **3e223717c14a2a06c4060ba775aa4720b3975a0b**，SHA256 **1488bb6cdbb17246ae2ad7eecf104153848cd9f7a8bc90d69f769f080fe76a78**。两件均 0 CR、末尾 LF。实际采用 PPS2–15、§5 的有限 ES／部分饱和方法；其余全文虽已读，不把普通障碍或 interlacement 段落当作本 Ising 应用的前提。

PPS 旧 review 明确绑定较早 **37,297 B /399 LF**、blob **07c2d5144d8772fda7282fcebdbed6853046e134**、SHA256 **f5092f066ae1b614c02f3841ba01f34cd5618d43c3166ec083c360df39685da2**。canonical 对象的状态行变化与作者实际读到的接收 capsules，在 CCF pre 中另有作者归属。本 actor **没有**读取完整 source-JSON envelope、365-LF peer handoff、那些接收/status capsules，也**没有**亲自逆转两行来核绑定，故不把作者的该段核验计入自己的记录。此次数学判断以亲自完整读取 canonical 数学正文及下文重核为据，不以旧 review 身份跨越代替证明，也不另冒称完成 PPS 的新独审。

**FCS019。** 此前已实际完整读 [folded-cluster-source-law.md](folded-cluster-source-law.md) **1–190、191–310、311–422**，其旧 191-LF review 亦实际全读。本轮新鲜复读 FCS **1–160、161–287**，覆盖真实 \(q\) 组件源律、完整有限配分归一化、外部物理 rung 律、固定组件极限与 signed response。原主稿 **37,217 B /422 LF**，blob **b27882ccca618b9bbcddd89154c21323a71d9fd4**，SHA256 **1f9809d26e2a380bf40b3a95272726d56a9a2747ee71f256e12ca0b8cf33b1be**，本轮字节身份未变。此处新鲜阅读不是对 288–422 的新鲜阅读，也不是新 FCS 票。

**CWC37 与 GR42。** 本 actor 在 FRC 前件准备中，实际完整读 .3.10 [CWC37][cwc] **1–155、156–310、311–455**，pin **9a4e2c1e9d89a3194ba2450f6162b97d5cd85e26**，plugin blob **771c76d6a98d8cf99730c0db1e72f7b01924a608**。实际读 .3.8 [GR42][gr] 连续 **1–364**，包括后补的 191–235，以及 **535–593** 的归属上下文，pin **9a6b5c08e6a90e8144c29bc3f806f0af009c55d1**，plugin blob **594467da3c0b98bba33d73ddf1b7764ea56a239a**。未读 GR 365–534，未为这两件另作原始完整字节 SHA 核验，未读其全部审稿接受包。全部被采用的 GR1–17 证明域已实际读到；本次还手核了 CCF 所完整复述的 ordered-coupling 证明。

**原物理模型的 operative ancestors。** 此前实际读 [conditional-cumulant.md](conditional-cumulant.md) **1–210**，blob **0f31bc91afb452a16bf23c863f7caef3dbb7d0ac**；[folded-boundary-exhaustion.md](folded-boundary-exhaustion.md) **1–195、226–265**，blob **472d046e9bea742c81ca75decdf775766e6328f4**；[folded-sector-completion.md](folded-sector-completion.md) **全 232 LF：1–125、126–232**，blob **c5144a3e973a41a3ca59ea42ceac1e444940565d**。这三件本轮字节/blob/SHA 亦已重核未变。只采用已读域中的原临界态、实际 folded-sector 完成、有限完整 \(q\) 组件、fair colors、物理反射符号；未读的后段、诊断或计算不算阅读或证据。IF 的 **完整 159 LF**此前经 plugin 在 pin **9db468e0d56076985074c8eab732cbdee21574b1** 实际读过，blob **aa38b75deb4bfb22ef40f08631ab311bac009acb**，用于原无限 plane 的 conditional-iid 前件，未宣称本轮又读完整 IF。

**必要原始文献的既有实读域。** DSS [官方 arXiv v3][dss] 的 HTML **24–308**此前已实际完整读到主定理、Corollary 1.3 与所需证明。ADS [官方 v3][ads] 实际读 **153–247** 的原三维最近邻临界 \(m^+=0\)、唯一性定理及推论范围，并实际读其 [作者 PDF][adspdf] 返回文本 **0–464**；不是 ADS 全篇证明审计，不导出速率。Lebowitz [1974 作者 PDF][leb] 的返回文本 **0–201**此前实际完整读到所需 GKS/FKG/GHS 语境；部分公式抽取不清，未把像素不可见的式子宣称读清，所采用有限 ES 与关联性步骤在本稿实际手推。以上文献本轮未重新开全篇；不把旧 source read 夸大为本轮的新 primary audit。没有任何实际 source pixels 或截图阅读。

本 actor 没有实际读 CCF 作者的 143-LF remote intake，也未读 ICRL41、WE37 的完整对象或接收包；它们不构成下述数学前件。各 unit 地位相同，本判定依赖被实际读取且适用的证明，不依赖编号、新旧、模型名称或谁先接受。

## 3. CCF1–5：原物理源律与三个不同的归一化

这一部分通过。\(w,\ell\) 均固定、非零、非负且可和；\(Q_w\) 是同一个物理配置和其反射之差的一半，不是未经论证的两份独立复制。原 \(q\) FK 颜色恒等式给非负核；有限能量给非零对角项，因此 \(z_w>0\)。平面源平方的对角项及 GKS 给 \(z_\ell>0\)。这两个 source normalizer 与后面的局部插入多项式 normalizer 互不替换。

\(\pi_w(C)=W_C^2\mathbb B(E_C)/z_w\) 是包含重复 ordered marks、实际 \(q\)-activity 与完整组件事件的真实先验。有限完整组件和 fair \(q\)-color 积分支付其总质量一；这不等于声称 \(Q_w^2\) 倾斜后的整个 colored-spin law 仍保持原来的独立颜色条件律。只有所述组件及平面边缘被用于后文。

固定正概率 \(C\)，物理基图是从原 \(\mathbb Z^3\) 去掉 \(O=C\cup\theta C\) 后、保留原无序最近邻边和原 \(\beta_c\) 的图。接触数对应
\(h_y=\beta_c\#\{x\in C:x\sim y\}\)，对同一 \(y\) 的接触先相加，插入后才取 \(\tanh h_y\)。不能替换成多枚独立 \(\tanh\beta_c\) 标签；也没有把 folded 的 \(2\beta_c\) 改作外部 baseline coupling。rung 只连接 \(y,\theta y\)，无 plane 场或自环。

由实际 FCS 有限条件事件积分，外部律恰为 \(\nu_C^h=e^{F_C}\nu_C^0/\nu_C^0(e^{F_C})\)。这是一个有限、有界、严格正的物理 spin tilt，保留完整 \(\cosh\) 与 parity partition 因子。下文 auxiliary FK density 以及 coefficient/label law 都必须从它导出，正文确实这样做。此处不需要 H2、Gaussian、LOS、HBW、wired 速率或未知临界指数。

## 4. CCF6–12：确定性组件分解及 cavity 因子真正消去的位置

几何证明通过。有限删点集外的一大盒外部保持连通，故剩余图只有一个无限组件 \(H_0\)；完整无限连通的 plane 位于它内。其他组件全部有限，且总数、总顶点数有限。一个不接触 plane 的最近邻组件不能跨越反射面，因此它们成对为 \(D_r,\theta D_r\)。反射保持 \(H_0\)，每条实际 rung 都留在 \(H_0\) 或某一个 \(D_r\cup\theta D_r\) 内，不跨这些 blocks。

有限 free 截断取到全部 cavities 与插入端点后，配分函数按这些固定 blocks 乘开；不要求 \(H_0\cap\Lambda\) 整体连通。canonical free 的 cylinder 极限与有限有界 tilt 给出 CCF9 的无限概率乘积和 \(N_C=\prod_rN_r\)。这里有限 cavity block 的 baseline 是两份有限 Ising law 的乘积；加反射 rung 后的两半一般相关，正文没有误称其 tilted law 仍是两份独立复制。

由于 plane 仅在 \(H_0\)，固定 \(C\) 的完整平面边缘，以及任意有界 plane-measurable \(W\) 的条件期望，均只由 \(r=0\) 的归一化 law 决定。先有 cylinder 边缘相等，再用概率测度唯一性延拓，足以覆盖依赖整个 plane 的有界 \(W\)。此处不是只证明有限 plane 支持。

CCF11–12 还保留了容易被误消去的外部组件权重。有限事件因子 \(a_C\) 包含两种 \(q\) 颜色、内部 \(2\beta_c\) 权重与全部内部连通 bond 概率；跨组件接触给 \(e^{-\sum h_y}e^{F_C}\)。于是 \(\mathbb B_\Lambda(E_C)\) 中确实出现
\(Z_{H_0\cap\Lambda}^0N_{0,\Lambda}\prod_{r\ge1}(Z_{D_r}^0)^2N_r/Z_\Lambda\)，乘上所述有限前因子。cavity 因子只在**已固定 \(C\)** 的归一化平面期望里抵消，仍留在真实 \(\mathbb B(E_C)\) 及 \(\pi_w\) 中。本文没有引入无限配分函数，也没有重新定义 outer prior。

## 5. CCF13–21：可行 parity 标签、完整 density 与全饱和预算相等

这部分恒等式与最大值事件均通过。对每个 baseline block，有限插入展开给
\(N_r=(\prod_{e\in K_r}\cosh h_e)\mathcal Z_r\)，真正全 FK law 的旧边边缘为 \(\mathcal D_r\phi_r^0/\mathcal Z_r\)。可从有限 ES 中先倾斜 spin，再为新增正 coupling 加 eligible bond coins 验证；不是把一般 increasing tilt 当成随机簇 Gibbs law。

在 \(H_0\) 内每个 rung 端点对可由有限 baseline 路径连接，所有标签可行，故 \(d_0^\star=\prod(1+t_e)\)。有限 paired cavity baseline 的每一半是单独确定性组件，因此恰有 \(|B|\) 偶数的 rung 标签可行，
\(d_r^\star=\{\prod(1+t_e)+\prod(1-t_e)\}/2\)。两份 baseline spin law 的独立性还给 CCF17 中有限 cavity 多项式的平方相关函数式。这些说法不把全图可行集错当成任意单 rung 可行集；空列表、零 cavity 的约定也相容。

\(\mathcal D_C,\mathcal Z_C,d_C^\star\) 按 blocks 精确乘开，每个 density factor 严格正且不超过其可行最大值，故乘积取满值当且仅当全部 blocks 取满值。有限可行标签共有有限个；取各标签的有限修复路径的并，并令其边全开，给 \(\mathsf J_r\) 的正概率。FK 单边条件开概率下界 \(\tanh\beta_c>0\) 足够，不用独立性，也不用对所有 \(C\) 一致的下界。

真实 label law 是 \(t_B\phi I_{\partial B}/\mathcal Z_C\)，并按 blocks 分解；不是纯系数 law \(t_B/d_C^\star\)。对 active block，\(\mathsf J_0\) 正好是每个 rung 端点对已由旧边连通的交事件。证明利用可行 singleton 标签，且只要求各对内部连通，不要求所有端点同在一个簇。此事件下新增 rungs 不改变任何连通分割。

因此 plane connection square \(S_C=S_0\) 与 cavity 配置无关，乘积条件化直接给
\(\mathcal U_C=\phi_C^0(S_C\mid\mathsf J_C)-\phi_C^0S_C
=\phi_0^0(S_0\mid\mathsf J_0)-\phi_0^0S_0=\mathcal U_0\)。
非负源使 \(S_0^{\rm off}\) increasing，baseline association 给 \(0\le\mathcal U_0\le Q(\ell)\)。**删去 cavity 因子不会在数值上改善完整饱和预算**；正文明确承认这一点，不能把精确因子分解本身写成新的正响应。

## 6. CCF22–29：部分饱和的实际条件分母与优化上界

固定 finite \(C\)、rung 列表和在 fresh FK draw 前选择的 family \(\mathcal F\ni\varnothing\)。选中标签的 parity 交事件 \(\mathsf E_{\mathcal F}\) 是 increasing 且正概率；在其上
\(\mathcal D_0=d_{\mathcal F}+\mathcal D_{\rm tail}\)，其中 \(d_{\mathcal F}\ge1\)，而 tail 仍随机。CCF22–24 没有假定部分饱和就使全部 density 常数化。

CCF25 是对真正全 FK law 的**积分恒等式**。有限 ES color 求和给旧边事件 \(A\) 与全连接 \(\{i\leftrightarrow j\}\) 的积分为 \(\phi_0^0(1_A N_{ij})/\mathcal Z_0\)，旧边事件质量为 \(\phi_0^0(1_A\mathcal D_0)/\mathcal Z_0\)。\(i=j\) 时 \(N_{ii}=\mathcal D_0\)，所以对角项应先完全剥离。没有从 mgf 系数、不真实的独立 label mixture 或“期望之比等于比之期望”得到该式。

对选中 \(B\)，\(\mathsf E_{\mathcal F}\) 上每个 baseline cluster 的 \(\partial B\) parity 已偶。再 toggle 两个不同端点，parity 可行恰等价于它们 baseline 连通。因此 selected numerator 精确是 \(d_{\mathcal F}S_0^{\rm off}\)，其余每项至多一，给 CCF26 的 \(T_{\mathcal F}Q\)。这一步实际需要 \(\ell_i\ell_j\ge0\)。

真正全 FK law 的无条件 association 给全连接 square 的期望不超过条件于 increasing \(\mathsf E_{\mathcal F}\) 的期望；它不要求该条件 law 仍有 FKG。与积分恒等式相接，实际分母是
\(d_{\mathcal F}+\tau_{\mathcal F}\)，其中 \(\tau_{\mathcal F}=\phi_0^0(\mathcal D_{\rm tail}\mid\mathsf E_{\mathcal F})\)；没有丢弃这项或将其换成系数尾质量 \(T_{\mathcal F}\)。

逐项代数给
\[
c_{T_\ell^2}(C)\le
C_{\mathcal F}+
\frac{T_{\mathcal F}Q-\tau_{\mathcal F}s_{\mathcal F}}
     {d_{\mathcal F}+\tau_{\mathcal F}}
=\mathcal V_{\mathcal F}
\le C_{\mathcal F}+\frac{T_{\mathcal F}}{d_{\mathcal F}}Q .
\]
\(C_{\mathcal F}\ge0\) 仅使用 baseline 的无条件 association；\(s_{\mathcal F}\le Q\)、\(0\le\tau_{\mathcal F}\le T_{\mathcal F}\) 也使显示的 tail correction 非负。物理 \(c\ge0\) 来自正耦合插入的 GKS。正文的正负号与 normalizer 均一致。

共同 finite repair all-open 事件上的全 density 取满值，rungs 不改变连通，故 CCF29 的另一个 \(\mathcal U_\star\) 上界也成立。全部 family 只有有限多个；取与 \(\mathcal U_\star\) 的 minimum 合法。全 family 给 \(\mathcal V=\mathcal U_0\)，于是
\(0\le c\le\mathfrak U_C\le\mathcal U_0\le Q\)。
此有限优化可以依赖固定 \(C,\ell\) 与确定性条件期望，不能依赖 fresh edge draw。没有 sharper rational budget 的 source-monotonicity 或不同 conditioned laws 之间的序关系被暗中使用。

范围说明：单个未优化 \(\mathcal V_{\mathcal F}\) 或更粗 coefficient-tail bound 可以超过 \(L^2\)；CCF37 中真正进入 outer integral 的是已由 CCF29 控制的 \(\mathfrak U_C\)，所以其统一 \(L^2\) 支配是有效的。此处不将该支配扩大到所有候选 raw bounds，也不需要作者为实际积分结论修改数学对象。

## 7. CCF30–31：不必要 cavity 费用与 product-family 的精确抬升

在全图只给每个 cavity 选择空标签时，selected event 仍只依赖 \(H_0\)，但完整可行系数总量有额外因子 \(\alpha=\prod_{r\ge1}d_r^\star\)。故其 coarse tail 费用等于 active 费用加
\((\alpha-1)d_0^\star Q/d_{\mathcal F}\)。这是某个特定朴素 family 的额外费用，并非新的物理平面影响。

将 active family 与每个 cavity 的全部可行标签作笛卡尔积，selected event 变为 \(\mathsf E_{\mathcal F}\cap\bigcap_r\mathsf J_r\)。乘积 independence 给同样的 \(s_{\mathcal F},C_{\mathcal F}\)；该事件上 cavity density 为常数 \(\alpha\)，故 \(d,T,\tau\) 三者都乘 \(\alpha\)，sharper 与 coarser budget 均精确约掉。这证明的是全图 family 类中的一个精确实现和减小 bookkeeping 的有效 block。

尤其，本文没有证明严格优于全饱和，更没有证明优于允许所有 family 的 unrestricted full-graph optimum；product families 本来就是该更大选择集的一部分。相邻 conditioning events 的包含关系也不提供条件 FK laws 的随机序。PPS40 的原方法归属在正文和 pre 中恰当保留；非齐次有限 \(h_e\) 及当前物理应用的每一步均在正文具体重推，未靠题名相似完成迁移。

## 8. CCF32：fixed-\(C\) 的 canonical free passage 与 summable plane source

主稿所要求的 exhaustion 条件足够。先固定 \(C\)、全部有限 cavities、rungs 与 finite source，随后截断包含这些对象、各 rung 对的共同 finite paths、可行 cavity 标签修复和 source 间 deterministic paths。这样所需 feasibility 从某一 cutoff 起等于全局 feasibility；不用声称被删后的整个盒内图连通。

padded baseline free FK 可作随体积增加的 increasing coupling。有限 marks 在极限中连通时存在有限 open witnesses，所有 witness edges 最终都出现；不连通时不会提前出现虚假的连通。有限 parity indicators、多项式和 selected events 因而收敛。共同 finite all-open repair 的概率沿这一个 exhaustion 有正下界，故固定条件期望的分母不会在这次极限中消失；这不是对所有 \(C\)、mesh 或修复长度统一的估计。

先对 baseline cylinders 用有界收敛通过真实密度与 source numerator 积分恒等式，两边都是 countable edge space 上的有限测度，再由 cylinder 唯一性扩到全部 baseline-measurable events。全 modified free FK 的 cylinder limit 和有限 open-path 见证同时识别实际边缘及连通；association 从有限 cylinders 与 paths 的逼近通过。这里不需要辅助 modified FK 的所有簇有限，也不需要任意 signed-field Gibbs 唯一性。

对固定非负可和 \(\ell\)，ordered-pair tail 给 CCF32 的 deterministic uniform bounds \(L^2-L_A^2\)。它们同时适用于 spin square、baseline/full connection square 和每一个已固定的条件 law；因此 \(s,C,\mathcal V,Q\) 与物理增量都有 source-truncation 极限。denominator 至少 \(d_{\mathcal F}\ge1\)，固定 \(C\) 的 family 总数有限，故优化 minimum 也收敛。顺序是固定组件及其有限对象、外部 free volume、再 fixed-scale summable source；没有将 growing-\(C\) 或物理 mesh 极限塞进该步骤。

## 9. CCF33–35：完整原边删除实验与 GR lower certificate

这里的删除对象必须是保留 \(O\) 为 isolated vertices 的 spanning graph，而不是直接忘掉这些 vertices。虽其 plane source 权重为零，它们仍对 vacuum parity 强制偶性。CCF33 的全部 \(B\subseteq K_C^{\rm d}\)、\(\tanh\beta_c\) 系数、概率因子和 \(\mathcal Z_C^{\rm d}\) 给原 full-graph vacuum law 的真实 restriction；不能替换成 rung label law 或外部 \(\pi_w\)。

GR cost \(g_A\) 是所有 finite retained-edge parity repairs 的 countable measurable infimum，非负且至多 \(L^2\)。不可行标签的实际 parity 概率为零。固定可行 \(A\) 时，FK association 给条件于 increasing \(I_A\) 的 law 随机支配 baseline。有限 weighted Hall/transport 条件由任意 lower 集合的 upward closure 检验得到 ordered coupling；随后 fixed finite repair、free cylinder 收敛和 compact pair space 产生 identified infinite ordered coupling。这个证明不是把一般 tilted law 误认成 FK law。

在上层条件 law 中 \(I_A=1\) 几乎处处，因此其每簇有限个 marks 可用 finite upper open paths 成对连接；这些路径的对称差是上配置内的 finite parity repair。下配置加此 repair 后仍不超过上配置，故源增量至少为下配置的 \(g_A\)。积分即得
\(\operatorname{Cov}(S,I_A)\ge(\phi I_A)\phi g_A\)。
概率零的项没有贡献；概率一时下配置本就有 finite repair，\(g_A=0\) 几乎处处。未偷换有限盒的 infimum 与无限体积极限。

以完整插入系数相加，先得到旧边 density 贡献的 covariance 除以真实 \(\mathcal Z_C^{\rm d}\)，再用实际恢复原边只会增加连接，得 CCF35。非负 source 平方使这些序比较合法，最终
\(0\le\mathcal P_C^{\rm del}\le d_{T_\ell^2}(C)\le z_\ell\)。
summable source 对每个 repair 的 ordered-pair tail 有同一个 deterministic 界，从而 infimum 和期望的 passage 也受控。

恢复原边可以通过 \(O\) 重连 cavities，所以平面在删除 baseline 上只位于 \(H_0\)，并不允许把 CCF33–35 的 cavity labels、孤立 vertices、系数或 vacuum normalizer 消去。这一 lower mechanism 已属 GR42/FRC035；CCF 只是完整保留并接到新的 upper budget，未重复认领原创。

## 10. CCF36–38：真实 outer prior、因子二及完整符号平均

原模型整平面上的 conditional-iid 前件给
\(E(Q_w^2\mid\mathcal B_P)=v_w/2\)。
所以
\[
-\operatorname{Cov}_{\mu|_{\mathcal B_P}}(v_w,T_\ell^2)
=2z_w\{\mu T_\ell^2-E_{\pi_w}\nu_C^hT_\ell^2\}
=2z_w E_{\pi_w}[d_{T_\ell^2}-c_{T_\ell^2}].
\]
\(1/2\)、\(2z_w\) 与 plane source normalizer \(z_\ell\) 的位置均正确。非负 averaged sign 来自已实际读的原 CC 物理反射证明；没有用 auxiliary covariance matrix、标签独立性或逐组件 \(d\ge c\) 取代它。

每个固定 \(C\) 有 \(d-c\ge\mathcal P_C^{\rm del}-\mathfrak U_C\)。使用原质量一的 \(\pi_w\) 完整平均，再结合 averaged sign，才得到 CCF37 中放在期望外的 \(\max\{0,\cdot\}\)。不能先取每个组件的正部、丢弃坏组件或改成仅在有利事件下的平均。由 \(\mathfrak U_C\le\mathcal U_C\)，新显示的 RHS 至少为 FRC035 的 RHS；没有已证严格性或正值。

外部可积性不依赖统一 conditioning probability。finite \(C\) 的空间可数，选定的有限 family budgets 是其确定性可测函数；\(\mathcal P_C^{\rm del}\le z_\ell\le L^2\) 与 \(\mathfrak U_C\le Q\le L^2\) 提供支配。分解后的 cavity normalizers 已被保留在原 \(\pi_w\)，没有在这个 integral 中再次约去。

对 finite upper source，实际 \(E_C\) 是有限 spin/edge cylinder，FCS 给每个组件原子从 free boxes 收敛；极限的真实 \(q\) 完整组件有限性给总质量一。保留总质量 \(1-\varepsilon\) 的有限极限原子即证 countable total-variation 收敛。此论证不诉诸任意 auxiliary FK 的簇有限性。

对 \(w^A\)，ordered-mark law 恰为原 marked law 条件于两个 marks 都在 \(A\)，该事件质量 \(z_{w^A}/z_w\)。supremum-over-events 的 TV 因而正好为 \(1-z_{w^A}/z_w\)，而非多一个因子二。非负 \(q\) kernel 与 \(|q|\le1\) 给 CCF38 的 \(\ell^1\) normalizer tail；隐藏 marks 只会减小 TV。它与 CCF32 及有界成本支付完整 source extension，不需要任何 mesh-uniform repair 估计。

## 11. 原题贡献、限制及完整判定

完整 handoff 的数学范围与主稿一致。可确认的新结果是：在原 FCS 条件外部物理 law 中，有限 reflection-paired cavities 可从固定 \(C\) 的归一化平面 observables 精确分离；全饱和预算值保持不变，而 PPS partial budgets 可在唯一 active infinite block 上计算，并通过 product families 精确实现于原全图。经优化得到的实际 upper bound 接上未变 GR lower certificate 和未变 source prior，给 CCF37 的合法改进接口。

仍未支付的是原尺度下
\(E_{\pi_w}[\mathcal P_C^{\rm del}-\mathfrak U_C]/z_\ell\)
的严格、统一正下界，或足以使 compensation negligible 的估计。即使 coefficient tail fraction 小，仍乘 \(Q(\ell)/z_\ell\)，不能凭形式小系数宣称宏观成本小。一个 lower certificate 减去 upper budget 也不能凭非负 averaged physical response 自动变成正数。

CCF10 的概率边缘因子分解适用于任意有界 plane test；partial comparison、当前 GR source-square certificate 和最终 signed interface 保留非负可和 plane-source-square 类。没有给一般 signed Schwartz 或任意 Bayes-optimal plane test 的同一 budget，更没有全网格、全部混合矩、non-Gaussian field、OS/clustering、regularity 或完整 Möbius/SCT 的完成结论。中间使用 \(z_w,z_\ell\) 规范化 witness，不改变原题要求的固定纯幂 field normalization。

PPS/CWC/GR 的已有方法、FCS 的原物理 source law 和各 actor 的实际来源域均应继续保留；本文没有 repository-wide novelty 或 global priority 判定。CCF038 在其明确假设与固定对象下的 **CCF1–38、全部未编号证明、完整 pre handoff：PASS**。不要求数学修订；不把这一审查扩成其他对象的新票。原始“三维临界最近邻 Ising 模型的非高斯共形标度极限”完整问题仍为 **OPEN**。

[pps]: https://github.com/TheorySwampland/ising-model/blob/883f6137339acd35acd89308c608d950ccf146df/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/partial-parity-saturation-budget.md
[ppsreview]: https://github.com/TheorySwampland/ising-model/blob/883f6137339acd35acd89308c608d950ccf146df/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/msg/batch40-partial-parity-saturation-review.md
[cwc]: https://github.com/TheorySwampland/ising-model/blob/9a4e2c1e9d89a3194ba2450f6162b97d5cd85e26/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/conditional-wiring-cavity-bound.md
[gr]: https://github.com/TheorySwampland/ising-model/blob/9a6b5c08e6a90e8144c29bc3f806f0af009c55d1/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/work/geometric-parity-repair-response-batch-42.md
[dss]: https://arxiv.org/html/2107.09243v3
[ads]: https://arxiv.org/html/1311.1937v3
[adspdf]: https://www.unige.ch/~duminil/publi/Ising3d.pdf
[leb]: https://sites.math.rutgers.edu/~lebowitz/PUBLIST/jll.pub_101.pdf
