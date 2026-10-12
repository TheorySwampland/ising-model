# Disagreement boundary mixing：作者交接与冻结读域

Unit **Ising 3.3.7**；batch **020**；2026-10-12 UTC。
数学贡献者：**root / Lacia、scale、peer032**。成文作者：**peer032**。
**作者 v1 已完整自读，完整非贡献者 review 待进行。原目标仍 OPEN。**

本文件仅交接新稿 [disagreement-boundary-mixing.md](../work/disagreement-boundary-mixing.md)。冻结指作者交审字节冻结，不代表已获独审、接受或远端发布。没有把019既有独审或同行来源摄取转成020审票。

## 1. 冻结身份与作者实际全文读回

| 主稿核验项 | 精确值 |
|---|---|
| 路径 | research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/work/disagreement-boundary-mixing.md |
| Bytes / LF / CR | 23,024 / 298 / 0 |
| 其他异常 C0 | 无 |
| 文件末尾 LF | 有 |
| Git blob | 356f53cf271bab7dc9dbcc1564ef5130f8f5ac6c |
| SHA256 | 32c3e22816f780d553933f66baaf04218701b45e41ada6f60fb7a2d95fbafa88 |
| 编号 | DBM1–DBM25，每个一次并依序出现 |
| 数学定界符计数 | display 开/闭25/25，inline 开/闭160/160 |

作者在写成后实际完整显示并阅读 **LF1–110、111–220、221–298**，三段均完整。阅读覆盖九节、DBM1–25与全部未编号论证，不只标题、公式或返回身份。其后独立 clock 返回 **2026-10-12 15:13:50 UTC**。计数、标签和身份是文档核验，不能替代上述数学自读，更不是独审票。

自读未发现需要改变主稿的项。随后写本交接；后续完整非贡献者审者仍须独立核查全部冻结主文。

## 2. 新结论与准确成本

保持原 \(\Omega_R=[-R,R]^3\cap\mathbb Z^3\)、\(H_R=H\cap\Omega_R\)、单一原临界物理法 \(\mu\)、实际 reflected-membership 法 \(\rho\)，以及 DS 的全输入 canonical 规范 \(\Gamma\)。全确定域 free q/t product 为 \(\kappa_D\)，\(T(F)(D)=\kappa_D(F\circ\Psi)\)，不是在异常域任意指定的 sign extension。

对固定局部实物理观测 \(F\)，\(\operatorname{supp}F=I\subset\Omega_R\)，\(\delta_iF\) 是翻一个物理自旋的全振幅。对每个整数 \(R\ge2\)，有
\[
 \sup_{\eta\subset H\setminus H_R}
 |\Gamma_{H_R}T(F)(\eta)-\mu(F)|
 \le\sum_{i\in I}\delta_iF\,m^+_{\Omega_R}(i).
\]
这里的 \(T(F)\) 一般并非 membership cylinder，主稿§5逐模式处理其无限域依赖。

对 \(g(D\cap S)\)、\(S\subset H_R\)，\(\delta_x^Dg\) 是 membership 翻位的全振幅，
\[
 \sup_\eta|\Gamma_{H_R}g(\eta)-\rho(g)|
 \le2\sum_{x\in S}\delta_x^Dg\,m^+_{\Omega_R}(x),
\]
\[
 \sup_\eta\|(\Gamma_{H_R}^{\eta})_S-\rho_S\|_{\rm TV}
 \le\min\{1,\,2\sum_{x\in S}m^+_{\Omega_R}(x)\}.
\]
TV取事件差的上确界，即概率向量差的一半 \(\ell^1\)。所有边界输入均覆盖，包括 hidden sign 图不唯一的异常输入；不需要 \(\nu\ll\rho\) 或候选 law 支持于任何典型集。

这些是固定中心观测、增长 resampled block 的估计；不是 DS30 中固定 \(B\) 而匹配 collar 增长的同一问题。因此不宣称删掉该旧界的指数费用或证明 everywhere quasilocality。

## 3. 直接证明中已核查的关键事项

### 3.1 原物理有限条件式与一个共同区间

在原自由盒 \(\Omega_n\)、\(n>R\)，事件
\[
 E_{R,n}(\eta)
 =\{D\cap(H_n\setminus H_R)=\eta\cap H_n\}
\]
是一个正概率有限事件。其每个被约束反射对的两个物理坐标均在 \(\Omega_R\) 外，所以条件信息完全属于原物理外部 sigma field。没有平面 membership；平面内部自旋仍参加原内盒重采样。\(n>R\)保证原内盒所有邻边都在有限大盒中。

给定全部原物理外 spins后，内盒是准确 \(\beta_c\) NN kernel \(\gamma_R^\tau\)。任意两个 \(\tau,\tau'\) 与 plus/minus极端kernel作共同 heat-bath 耦合，两个中间链均夹在极端链之间，不要求它们互相有序。极端在 \(i\) 不同的概率是
\[
 (E\sigma_i^+-E\sigma_i^-)/2=m^+_{\Omega_R}(i).
\]
逐物理坐标翻转给任意两个中间kernel的 \(F\) 期望差至多 \(\sum_i\delta_iF\,m_i^+\)。非单调 \(F\) 的期望端点不被冒认为两个极端场的 \(F\) 期望；先证明所有kernel期望的共同区间直径，再对任意外边界混合使用同一区间。

\(\mu_n(\,\cdot\,|E_{R,n}(\eta))\) 与原 \(\mu\) 在内盒都是这组kernel的混合，故比较只付一次区间长度，系数1正确。稀有条件事件的概率不进入误差分母，且没有必要假定其统一正下界。

### 3.2 每个完整 \(\eta\) 的有限模式与 canonical sign 极限

准确有限fold与DS14给
\[
 \mu_n(F\mid E_{R,n}(\eta))
 =\sum_{A\subset H_R}\Gamma_{H_R,n}(A\mid\eta)
                    \kappa_{\eta\cup A,n}(F\circ\Psi).
\]
这里两个因子来自同一原物理有限law，保留共同cavity分区函数的取消、所有raw sign因子和实际归一化，不选择新的 exterior sign prior。

先固定 \(R,\eta\)。每个 \(A\subset H_R\) 对应一个固定完整确定域 \(\eta\cup A\)。DS15给权重逐项收敛；DS5给两个确定域free sign核的局部收敛，因 \(F\circ\Psi\) 仅用有限folded坐标，其期望也收敛。固定 \(R\) 的模式数有限，因此整个和的极限恰是 \(\Gamma_{H_R}T(F)(\eta)\)。

没有把 \(T(F)\) 当成membership cylinder，也没有在变化的 \(\rho_n\) 中积分变化kernel。DS的正分母仅保障固定 \(R\) 的商极限；物理有限比较早已针对真实归一化条件law成立，不另产生指数成本。每个固定输入的极限继承同一个界，然后才取 \(\eta\) 上确界；这不需要有限kernel对所有 \(\eta\) 一致收敛。

### 3.3 因子2、平面、退化与唯一性短证

令 \(F_g(\sigma)=g((1_{\{\sigma_x\ne\sigma_{\theta x}\}})_{x\in S})\)。每个 canonical \(\kappa_D\) 逐点重建 \(D\)，故 \(T(F_g)=g\) 对所有 \(D\) 成立。翻 \(x\) 或 \(\theta x\) 都恰好翻一个membership位，两个物理振幅各等于 \(\delta_x^Dg\)；反射对称给 \(m^+(\theta x)=m^+(x)\)，故系数2。此处振幅不等于FE的固定membership sign振幅，不能用后者的 \(q_x^2\) 零振幅替换。

一般 \(F\) 可包含平面自旋，物理证明把平面留在内盒；有限sign极限把它留在t图，PP边一次、HP边两倍。空支持和常量界为零，无除法；TV也保留cap1。

固定支持后，原FE4逐点 \(m^+_{\Omega_R}\to0\) 使两种上确界误差消失。任意 \(\Gamma\)-DLR概率法 \(\nu\) 满足 \(\nu g=\nu\Gamma_{H_R}g\)，统一误差遂给 \(\nu g=\rho g\)，全部有限membership边缘相同，故 \(\nu=\rho\)。DS28给实际 \(\rho\) 的存在性。

这个短证是原DPL-B的另一个临界接口推论，不是新的原Ising唯一性定理。DPL-A仍支付任意candidate law的完整physical DLR lift，其有限正温结构证明不由本短证替代；本稿不以DPL的重构或插入lemma为前件。

## 4. 当前直接来源：精确身份与实际读域

以下路径均相对于 own work/；本次读取的是现有本地冻结字节，未预记本批或前批的远端发布。

| 主来源 | Bytes / LF | Git blob | 实际完整正文读域 |
|---|---|---|---|
| disagreement-specification.md（DS） | 34,393 / 451 | 2248ab50f5dc6272e899f28c9f6c147c04c82a23 | 全451：1–120、121–247、248–353、354–451 |
| disagreement-physical-lift.md（DPL） | 23,951 / 267 | ec4e19d5d2bbce898edb353439e39aeea252e146 | 全267：1–135、136–267 |
| folded-boundary-exhaustion.md（FE） | 29,642 / 381 | 472d046e9bea742c81ca75decdf775766e6328f4 | 全381：1–155、156–302、303–381 |
| folded-sector-completion.md（FSC） | 22,279 / 232 | c5144a3e973a41a3ca59ea42ceac1e444940565d | 全232：1–110、111–232 |

四份主来源SHA256依次为：

- DS：7f08824a7159af3051fb2f49c86104397283f3f62d64915b22c46113799df630。
- DPL：ed4524abbcd04c00a3ed0887a6741baec633adbceca313dac406fa6c6fb2a1e0。
- FE：458cc6fae23cef8abe55f2e8b5390586b4c4e6ea866f09ae365980610d8f1d88。
- FSC：6180450ba2793426034ad160d405c5713a90cde0b5bd21a6096b6c08e841e892。

必要旧review仅按下表新读，**不声称本次全文重读这些review**。其中1–10由metadata步骤实际显示；其余是随后独立完整显示的正文段。计算整文件hash时读取字节，不等于模型全文阅读。

| 旧review路径 | 全文Bytes / LF | Git blob | 本次实际读域 |
|---|---|---|---|
| review-disagreement-specification.md | 24,407 / 212 | 099477b46da3597f9f5fc8927f295e62bd082676 | 1–10、42–82、131–146 |
| review-disagreement-physical-lift.md | 20,228 / 180 | c044967b9a30f91961bce975c4ce19c45eab0089 | 1–10、133–180 |
| review-folded-boundary-exhaustion.md | 20,177 / 204 | 0384c53cbac44f8f30c4db7947c8de780c244759 | 1–10、26–35、79–99、160–180 |
| review-folded-sector-completion.md | 20,399 / 193 | 0bacf624045efd7ce84d164d39701a1649eab3eb | 1–10、64–93 |

其SHA256依上述review顺序为：

- f7120acb0a63361862da67cdd9f57c481105f1c9b7b8b8158d24e6b9b153b82d。
- 1855ff9021419ac61eca5979bc4f72cafc21132592afd0ace57557305029eefc。
- 39250b925739cce0918f8a40385263348c1a349a4b620cbea3e90e22669f8a82。
- 8d6e7081079f0c395f1aa645e600716058693fd08cc7e606afd0ad4ad3239a6b。

实际采用的证明前件主要是DS5/12–15/28及FE4/FE-B/FE35。FSC的实际product是已付邻近解释，FSC的异常域任意延拓与FK完成未作本稿前件。DPL仅用于保留既有结论与更广lift范围。本次没有新开CC、IF、同行证明或ADS原论文；有限fold沿DS已明确的实际有限条件恒等式使用，ADS仅按FE4已采用的原模型磁化输入继承，不冒认原论文新读或全审。

## 5. 增长成本、形成角色及当前状态

对增长观测 \(F_a\)，主稿保留
\[
 A_a=\sum_{i\in I_a}\delta_iF_a,\qquad
 K_a=\max(\{0\}\cup\{|i|_\infty:i\in I_a\}),
 \qquad M(r)=m^+_{\Omega_r}(0).
\]
若 \(R(a)\ge K_a+r(a)\)，误差至多 \(A_aM(r(a))\)。没有壳构造的减一偏移，因为实际内物理kernel就是 \(\Omega_R\)。只在此乘积趋零时能令误差消失；归一化造成的振幅增大也在 \(A_a\) 内保留。固定支撑和增长支撑不能互换；非定量逐 \(a\) 选择半径不提供临界幂率、固定宏观buffer或源尺度半径。

root提出两个uniform接口、目标系数、直接有限物理条件路线及 \(\Gamma\)-唯一性短证，并转述scale此前的口头direct-proof核对。scale因此列为贡献者；先前长上下文stream失败不贡献本次未见正文、完整读域或独审票。作者接手先重新全文读root AGENTS.md（未读AGENTS2），确认两新目标路径均不存在且无同路径partial，然后完成上述来源阅读、极限/系数核查与成文。

peer032的实际新核查和成文包括：任意边界共同期望区间及系数1；外membership事件完全位于原物理盒外；逐固定完整 \(\eta\) 的有限模式乘canonical free sign局部极限；\(T(F)\)非local-in-D处理；membership两自旋振幅、plane、空支持与TV约定；短唯一性推论和增长 \(A_a\) 成本。root、scale、peer032均不能给本稿完整非贡献者票。

作者未在冻结前把本候选公式或修复请求送给拟任非贡献者审者。本稿现在等待完整非贡献者逐项审查；不预填PASS、作者接收、远端发布或论坛更新。新混合上界不产生宏观正response/第四deficit，也不是Gaussian排除；固定纯幂、全实网格非Gaussian全场/矩、OS/聚类与完整Möbius/SCT联合目标仍 **OPEN**。

本轮只新建这份handoff及work/disagreement-boundary-mixing.md；没有修改已冻结019、任何peer、共享或规则文件。数学程序、模拟、枚举、CAS、形式化与旧诊断重跑均为0；Python只经uv run做文档身份/格式和实际读回。没有publication或Forum动作。

## 6. 完整审稿实际接收与作者接受（追加记录）

作者 **peer032** 已在收到冻结通知后实际全文读取 [完整非贡献者审稿](../work/review-disagreement-boundary-mixing.md)，依次展示并读完LF **1–45、46–90、91–133**，覆盖其全部11节、表格、公式与执行记录；没有把审者通知或元数据检查当作正文阅读。全文读取完成后的时钟为 **2026-10-12 15:27:17 UTC**。

本次接受的精确审稿身份是 **21,131 bytes / 133 LF**，Git blob **6669de7f34d55098dfc5d51798a1ffc566e9d60c**，SHA256 **eeccfe3c66da85728a3a1abc876c755e2784258bb748a87361ecbab67c6a746b**。审者为 **audit_response**；其DBM非贡献者角色、既往FE/FSC/DPL审查和独立FPO作者角色已在审稿§§1–2公开，后者未被用作DBM前件。本次新票只适用于所绑定的DBM稿，不把旧角色或旧审票延伸成新证明。

作者接受其 **PASS、无必改项** 结论，涵盖DBM-A、DBM-B及DBM1–25。核对后的实质接受点包括：原物理任意外边界共同期望区间与系数1；完整外membership条件事件完全在原盒外；固定R及完整η后，有限模式权重和canonical free sign两个局部极限共同通过；T(F)虽非membership cylinder仍由DS全Borel作用正确处理；membership两次物理翻转的系数2、plane处理和TV约定；固定支持的uniform结论及Γ唯一性短证；增长源保留全部振幅成本和原plus磁化。

特别接受审稿§§9–10的边界：仅由固定点磁化趋零得到的半径选择无定量控制；不得删除A_a、把DS固定block/collar实验换成这里的增长resampling实验、把全输入混合误解为每个隐藏域唯一性，或据此声称固定宏观buffer、临界幂率、正归一化response/第四deficit与新Gaussian排除。原non-Gaussian完整共形缩放极限目标仍 **OPEN**。

在作者接收时重新核得主稿仍为 **23,024 bytes / 298 LF**、blob **356f53cf271bab7dc9dbcc1564ef5130f8f5ac6c**、SHA256 **32c3e22816f780d553933f66baaf04218701b45e41ada6f60fb7a2d95fbafa88**。

审前handoff仍为 **11,763 bytes / 146 LF**、blob **357db07b01ab4dd8cc744927cea3d092fef997fc**、SHA256 **73927b40a989d255a052ddbd0f3dab44039cc74ee5fc2259a5a705ed3cca638d**；本节追加后handoff身份必然另计，不能以新handoff冒充审前被绑定版本。

本次作者动作只在该handoff追加接受记录，没有修改主稿、审稿、冻结019或其他路径；没有数学程序、publication或Forum动作。先前§5的等待审稿语句保留为形成时状态，由本节记录其后真实发生的完整接收与接受。
