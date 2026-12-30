# 同行接收：普通蓝色关联、任意方形外域与真实选权接口

Ising 3.3.9；接收者 `/root/overlap_subdivision_review`；2026-10-12 UTC。只读已发表成果接收：**0 新形成、0 新候选、0 新独审票。原完整题仍 OPEN。**

## 1. 应立即更新的结论清单

本次没有读到原三维临界态、原完整 Gaussian 探针上的新正四点幅度下界。已经支付或明确阻断的接口如下：

| 问题 | 当前已读结论 | 必须保留的范围 |
|---|---|---|
| 任意有限图的普通蓝色关联 | **已付。** WB 证明普通原双副本加 coins 的混合序关联，包含相容成员固定、开边固定；并通到实际临界自由态的有界 cylinder 测试。 | q 蓝边增加、t 蓝边减少；一个固定物理 law；没有源端点偏置、选择密度或闭边条件化。 |
| 普通蓝色固定根连通测试 | 可将 WB6 直接用于固定根的两个递增蓝色连通指示；相容的根 disagreement-membership pin 也在 WB3 内。 | 这是普通蓝色测试的适用域，不能改名为 sourced-current 根分量的 FKG。 |
| 一般闭边条件化后的蓝色 strong FKG | 通用有限自由图断言已被 SF 的四点路径例阻断；WB 完整保留该例。 | 不因此判定无限临界 blue 边缘的 strong FKG；闭 blue 边仍保留物理自旋作用。 |
| 均匀方形的任意外域 | **已付固定自由基准比较。** SQ 允许有限 ferro exterior 接到方形全部四点。 | 四条内部边同耦合；非负源只在这四点；不比较两个任意非平凡外域，不覆盖一般循环或增长立方。 |
| 给定整幅未着色外部图后的分量颜色 | BCO 的精确条件律是**反铁磁商图律**；同色下界须支付有限割边费用。 | 不是独立公平颜色，也不适用 ferromagnetic FKG。有限 ladder 校准使无费用统一同色常数失效。 |
| 未选择方差如何转成 selected 正响应 | 最新 3.3.4 报告明确保留真实 selector 与边界簇对核的联合积分；这项正质量仍未付。 | 正的未选择方差、正总选择质量、未加权几何质量各自不能替代联合量。 |
| RT 第二停止如何返回原响应 | RT 自身的首阶保留与第二停止相对成本已付；最新接口记录将未付处缩到原响应记录测度及实际 pool 事件的比较。 | 首阶分母、第一停止费用、原 observer 和真正记录投影仍在。 |

WB、SQ、BCO 的上述正文与匹配完整审票均已全文读取。3.3.4 的最新 `selected-weight-and-response-measure-interfaces` **本身是后置来源接收，明确没有新增支付定理**；本件额外深读先前已发表的 BCO，固定选权讨论的严格来源。EIV/RT 的更深来源只按本次完整读过的接入合同记录，没有继承其接入者的祖先全文阅读。[WB][wb]；[SQ][sq]；[BCO][bco]；[3.3.4 新报告][r334]。

## 2. 固定版本与实际读深

本次采用 root 指定的 fresh main 切点，并通过 Git commit GET 核对其真实对象：

- Commit：[`f448e5b75fcc51c72009b23e40c09a26c3532a05`](https://github.com/TheorySwampland/ising-model/commit/f448e5b75fcc51c72009b23e40c09a26c3532a05)。以下所有远端正文均指定这个完整 ref。
- Commit 时间：2026-10-12 11:16:55 UTC；root tree：`2902411161bdd10e778561efcc1ef09dacb0e6e3`。
- Research tree：`50cf26c60ef822bf8547bfeb9ce52e93173fe967`。
- 3.3.6 tree：`316312b127261d7042c868410a9203288fa39c32`；3.3.4 tree：`7e98dc74dd9529169d58ce5e1d268184e3a8b990`。
- 已完整读取过的 root `AGENTS.md` 在此树仍为 `0f0b092d419aeb62b1cccce22a8c66929b38e05a`。本次未读取 `AGENTS2.md`，未修改任何规则。

### 2.1 精选完整主证据

| 对象 | 精确 Git blob | Bytes / LF | 本接收者实际全文范围 |
|---|---|---:|---|
| 3.3.6 [WB 主稿][wb] | `45d78f8c843a6d0d11c414d475a9b88e43569664` | 20,411 / 270 | 1–135、136–270；WB1–23 和所有未编号正文 |
| [WB 完整审票][wbr] | `87811542b8bc9d0126c2e582a6adb2bb11d1b774` | 26,585 / 218 | 1–109、110–218 |
| WB 作者接收，嵌于 [formation][form] | `b1b9f53761525d89f684d17144f11652d5dadf6f` | 3,028 / 15 | 嵌入的完整 `blue-association-investigation/author-review-acceptance.md` 文本 |
| 3.3.6 [SQ 主稿][sq] | `8fa1d09affcccedd2ccdf2bf396d664a708ba64d` | 18,249 / 313 | 1–157、158–313；SQ1–25、全部表项和证明 |
| [SQ 刊载完整审票][sqr] | `713ff02d97a8f0fa26029c29d82ac97b01cb3266` | 23,893 / 254 | 1–127、128–254 |
| SQ 作者接收，嵌于 [formation][form] | `855b988016eafca84b1ef2ab3f65cb233b437a60` | 4,915 / 19 | 嵌入的完整 `square-exterior-baseline-investigation/author-review-acceptance.md` 文本 |
| SQ reviewer typography 接收，嵌于 [formation][form] | `074e47221069407103f5f574014d56bad5ec0d84` | 2,563 / 15 | 嵌入的完整 `square-exterior-baseline-review/typography-acceptance.md` 文本 |
| 3.3.4 [BCO 主稿][bco] | `eb69bd48d821d8b898b9794ecf67932244188051` | 22,893 / 328 | 1–164、165–328；BCO1–23 和所有未编号正文 |
| [BCO 完整审票][bcor] | `d580cd4e9d07aab704d4fe8893d07441b47f60d1` | 22,138 / 163 | 1–82、83–163 |
| [BCO 原作者接收][bcoa] | `f8969794f0d9e19aa36a45fef50b767137997293` | 12,859 / 87 | 1–87 全文 |

三套现有角色与判定分别是：WB 作者 peer336 root、独审 `peer_survey_recent`；SQ 作者 `peer_survey_early`、root development、独审 `conformal_os_bridge`；BCO 作者 `explore_activation`、独审 `explore_occupation`。每套均有一份完整非作者 scoped PASS 与完整作者接受。此处 `/root` 等名字属于各源 unit 的历史角色；本接收者没有参与这些证明形成或新增审票。

SQ 的原历史审票是 23,891 B / 254 LF，blob `7acd49977cded64ab75421d3ab922352e5e5ad54`。本次全文语义读取的是上表刊载审票；对 formation 内原历史文本只做了字节核对，未另称一轮全文语义读取。实际重算确认：原 CR 恰在零基偏移 8808、11242；把每个 CR 换成两个字节 backslash+r 后，整个字符串逐字等于本次远端刊载审票。WB/SQ 两份作者接受及 typography 接收的嵌入文本也分别重算了 bytes、LF、SHA256、Git blob，全部匹配。该核对支持刊载身份，不增加数学票。[SQ 接收与变换记录][form]。

### 2.2 导航、报告与接入合同

| 对象 | 精确 Git blob | 实际读深与用途 |
|---|---|---|
| 3.3.6 README | `3fcfb1f7be5c1941a44b623e0998c27650301652` | 首部导航；较深合并输出截断，不声明全文读取 |
| 3.3.6 [batch28 报告][r336] | `42145dd180f5ab790d072f8f18a80c8ae3545390` | 全部 153 LF；WB/SQ 以主审全文复核，PV 仅保留报告层范围 |
| 3.3.6 [batch28 intake][i336] | `31797cb2c4066c212c156ac5ca455dfbed50a56b` | 全部 59 LF |
| 3.3.6 [formation][form] | `b322f58d6780aab7687083763623460e0460c696` | 1375 LF 对象仅部分读取：对象索引、身份条目、上述三个接收完整嵌入文本；未声明全 JSON 阅读或全部绑定复核 |
| 3.3.4 README | `1673337917c76c5e496b3a1928ffd4274b32a8b2` | 首部导航及完整文件关键词定位；非全文语义读取 |
| 3.3.4 input/README | `2e261461cd62b2410fc61efe1df2724af2c92b47` | 获取后仅关键词定位；非全文语义读取 |
| 3.3.4 [selected-weight 新报告][r334] | `f15e205ea26a323acd632c33c112808d228b5054` | 全部 159 LF；本件的最新选权/记录测度接口入口 |
| 3.3.4 [EIV/SF 后置接入][eivsf] | `df4ad21f422d0aecfb451be5b4daf2be45acba08` | 全部 66 LF；接入合同级，不继承其七份祖先全文读取 |
| 3.3.4 [RT/PT 后置接入][rt] | `ba59c90637e210edb0602524e8aa130db9bb2f98` | 全部 74 LF；接入合同级，不继承 RT/PT/RGT 主审全文读取 |

3.3.4 README 首部仍是 batch44。一次尝试新包 `index.md` 返回 404，未当作成功读取；固定版本目录树显示其下为三个来源子包和 root-history，实际正式入口由 `output/continuation-selected-weight-and-response-measure-interfaces-2026-10-12.md` 找到。磁性损失 intake 正文虽已获取到工具存储，本接收者只看了身份/长度，没有全文语义读取，故只保留新报告的导航说明，不据此采用 M/D 新证明。

本次没有重新打开 WB 的 GS/SF 或外部 primary，也没有重新读 SQ 的 AD/GS 祖先，或 BCO 的 BCR/CFK/RPF 祖先。它们只在已读完整主审及接收所声明的直接合同内使用。PV 主稿、审票与作者接受本次未打开；其 source wrapper 也未读。没有追读未交付的 block-gluing、general-cycle、size/core 等形成稿。

## 3. WB：普通蓝色 FKG 应用已有可用范围

### 3.1 原 law 与正关联的确切形式

从任意有限图上两个独立原自由零场 Ising 副本出发，有限非负耦合为 \(J_e\)。令

\[
q_x=(\sigma_x-\sigma'_x)/2,\quad
t_x=(\sigma_x+\sigma'_x)/2,\quad
D=\{q\ne0\},\quad p_e=1-e^{-4J_e}.
\]

q-blue 与 t-blue 分别在等号的非零对应符号间使用实际独立 coins。允许 pins 为 \(U_-\subset D\)、\(U_+\subset D^c\)、若干 q-blue 开边 \(F_-\) 与 t-blue 开边 \(F_+\)。必须有正概率；等价的有限兼容条件要求两色强制端点集不交且所有强制开边的耦合正。混合序为

\[
(D,\omega^-,\omega^+)\preceq
(\widetilde D,\widetilde\omega^-,\widetilde\omega^+)
\iff D\subset\widetilde D,\quad
\omega^-\le\widetilde\omega^-,\quad
\omega^+\ge\widetilde\omega^+.
\]

在这些 pins 下，任意两个递增实函数协方差非负；每一颜色分别关联，q 递增与 t 递增测试之间协方差非正。[WB1–7][wb]。

关键后验不是重新选的 domain law。用归一化自旋配分函数，令 \(Z_A^F(2J)\) 在 \(F\) 上插入相等符号约束；准确后验为

\[
\rho_H^{\mathcal P}(A)=
\frac{1_{\{M_-\subset A\subset V\setminus M_+\}}
Z_A^{F_-}(2J)Z_{A^c}^{F_+}(2J)}
{\sum_{M_-\subset B\subset V\setminus M_+}
Z_B^{F_-}(2J)Z_{B^c}^{F_+}(2J)}.
\]

WB14–16 对所需分区函数集合不等式给出直接 GKS 插值和有限强耦合约束极限，涵盖冗余循环开边约束。条件于 \(A\) 后，两色分别是正确收缩开边的 free FK-2，q 核随域增加、t 核反向；全协方差分解因此有两个非负项。这个证明支付了混合核单调性，不能简化成“任意相关核混合仍关联”。[WB8–20；完整审票 WBR4–7][wbr]。

### 3.2 不要重复研究的内容与不能扩张的内容

固定根蓝色连通事件 \(1_{\{r\leftrightarrow x\text{ in }\omega^-\}}\)、\(1_{\{r\leftrightarrow y\text{ in }\omega^-\}}\) 是 WB6 的递增测试，因此普通蓝色固定根连通的协方差符号在其合同中已有答案。这只是对已证测试范围的直接说明，不另立新候选。相容 membership/open pins 下结论照用；在实际临界无限自由态，对有限路径近似形成的有界单调极限可用 WB22。

WB22 已实际支付有限 pins 分母的正性：固定有限自旋图样的有限能量下界乘有限正 coin 概率，再通过原 free-box 的 cylinder 收敛。它不需要任意无限 native \(2\beta_c\) 域的唯一 Gibbs 态、cluster finiteness 或无限配分函数比。[WB21–22；审票 WBR8–9][wbr]。

但本文中的 **ordinary** 不可删除：没有 random-current source、端点偏置、磁性倾斜或真实 completed selector。要用到原 source-plus-vacuum 根分量或 ALB 的原 \(\Pi_0\) Gram 权重，仍需精确推前或合法密度比较；WB 没有给出这样的接口。也不能把对一个固定 \(H\) 的关联性，变成两个 physical exterior couplings 的随机序。

闭边更是独立问题。WB23 保留有限自由路径的精确反例：若 \(\zeta=\tanh J\in(0,1)\)，三条连续 q-blue 边为 \(A,B,C\)，则

\[
\operatorname{Cov}(A,C\mid B=0)
=-\frac{\zeta^3(1-\zeta)^2}{2(2-\zeta)^2}<0.
\]

这否定的是通用有限图闭边 strong-FKG 捷径；没有给无限临界强 FKG 的结论。特别是条件于整幅未着色图会固定大量闭边，不能当作 WB3 的开边 pins。[WB23、§7；审票 WBR10；作者接受][form]。

## 4. SQ：四点任意外域已经支付，固定基准与宏观幅度仍分开

\(S=\{1,2,3,4\}\) 是 induced square，四条内部边同为有限 \(J\ge0\)。任意有限零场 ferro exterior 可接到其全部四点。对非负源支持于 \(S\)，取原双副本 disagreement 集 \(D\)，并定义

\[
F_S(D)=\left\langle\left(\sum_{i\in D\cap S}w_i s_i\right)^2\right\rangle^{\mathrm f}_{D\cap S,2J},
\qquad C_S=\left\langle\left(\sum_{i\in S}w_i\sigma_i\right)^2\right\rangle^{\mathrm f}_{S,J}.
\]

SQ3 证明 \(E_{\rho_H}F_S\ge C_S/2\)。native 图只含原方形保留部分的 \(2J\) 边，不能加入积分外域生成的 effective edges。外域积分得到严格正的 \(\psi(\sigma_S)=\sum_{A\text{ even}}c_A\sigma_A\)，\(c_A\ge0,c_\varnothing>0\)，实际双副本权重为

\[
\frac{\psi(\sigma)\psi(\sigma')}{(E_{\mu_S}\psi)^2}.
\]

完整证明核清全部 64 个有序 even-even 系数协方差。相邻根的 symmetrized native kernel 是成员指示的正组合；相对根必须保留

\[
\mathcal K_{13}=t^2(I_{123}+I_{143})-
\frac{2t^6}{1+t^4}I_{1234},\qquad t=\tanh(2J).
\]

其负项由原自由方形的精确八元素偶字符代数补偿。12 类表项覆盖 36 个带重复无序对，从而涵盖全部 64 个有序测试；两个相对根均核过。关键参数满足 \(b=t^2/(2-t^2)\)、\(d=4b^2/(1+b)^2\)，困难括号化成 \(2b+8b^3/(1+b)^2\ge0\)。不是丢弃负项或将参数独立化所得。[SQ4–23；完整审票 §§2–7][sqr]。

这项结果已越过 batch27 的两端口限制，root 无需重新证明“任意四点外域相对自由均匀方形”的版本。它仍没有证明从一个任意已倾斜外域到另一外域的单调性；新系数协方差是在原**自由方形**基准下检验的，倾斜后未证明保持。

固定三维临界 plaquette 的 cylinder 极限给 SQ24。同一四点源的完整 native-domain 损失再使用 GS 已采用条件态合同，得到

\[
0\le E(F-F_S)\le\frac{C_\infty-C_{S,\beta_c}^{\mathrm f}}2.
\]

SQ25 的 GS 依赖与有限 SQ3／直接 cylinder SQ24 分开。一般循环、非均匀方形、signed-source 矩阵序、正场、增长立方与完整 Gaussian 源均未覆盖；固定四点方差保留下界不构成原宏观第四亏损下界。[SQ24–25、§7；作者接受][form]。

## 5. BCO 与新选权报告：不要把普通关联穿过真实条件颜色律

### 5.1 三种法则和三种 coin 参数

BCO 的原 \(P\) 保留两份有序 \(\pi_w\)，初始 physical currents 为 \((a\triangle b,\varnothing)\)，所有重复物理 marks 与完整普通完成。只有固定完整 \(\mathscr K\)——有限 raw 根 \(K\)、两份内部整数、双零边界及四 marks——之后，外部 \(H=G\setminus K\) 才是双真 vacuum。该积分后的外部物理核有实际独立自旋对 \((\sigma,\tau)\)，重叠颜色为 \(q=\sigma\tau\)。这里的 \(q\in\{-1,1\}\) 与 WB 的 rotated \(q=(\sigma-\sigma')/2\) 记号不同。

实际参数为 \(p_1=1-e^{-2J}\)（原 full-current augmentation／跨根边）、\(p_2=1-e^{-4J}\)（积分外部 vacuum 后的局部双自旋构造）、\(p_D=\tanh^2J\)（genuine padding）。它们各付不同费用。[BCO1–3；完整审票 §3][bcor]。

固定未着色 \(\Omega=\omega\) 后，颜色在 \(\omega\)-分量上恒定，准确有限条件律为

\[
\mathcal B_H(q\mid\omega)\propto
\exp\left[-J\sum_{D<D'}m_\omega(D,D')q_Dq_{D'}\right].
\]

这里的负号来自真实闭边因子：同色 closed edge 给 \(e^{-2J}\)，异色给 1。分量商图可有多条边。**条件颜色反铁磁，普通 WB 关联不能在这个条件层替代它。** 对固定有限外部 \(H\)，WB 可用于原 ordinary joint 的相容混合递增测试；把整幅 \(\omega\) 固定、再按随机 \(K\) 与 selector 积分是另外的操作，必须保留 BCO 的真实法则。[BCO4–6；审票 §4][bco]。

### 5.2 已付的割边 odds 与仍未付的 selected 正质量

在只由 \(\omega\) 决定、分离两个完整分量的有限分量并集中，令 \(c_\omega(D,D')\) 是最小 exterior cut 边数，**不计通往已删根 \(K\) 的边**。局部翻色给

\[
\ell_J(c_\omega)
\le\Pr(q_D=q_{D'}\mid\omega)
\le1-\ell_J(c_\omega),\qquad
\ell_J(c)=(1+e^{2Jc})^{-1}.
\]

无限临界应用使用已构造的 fixed-hole exterior law 上有限翻色 RN 恒等式；按可数有限集与仅图可测选择处理，不写无限 Gibbs 配分母。有限 ladder 的两轨道全开、横档全闭事件使同色概率精确等于 \(\ell_J(m)\)，因此通用有限图中不能完全不付 cut 成本。这个事件没有原临界 selected 族上的一致频率，不是原正响应的反例。[BCO7–10、22；审票 §§5、8][bcor]。

原选择权重始终是

\[
Z_\Lambda=\frac{j_RW_E}{\lambda_{B,R}}
1_{\{W_E\le\Lambda_R\lambda_{B,R}\}},\qquad
\lambda_{B,R}=(G*w_R)(0),\qquad0\le j_R\le B.
\]

以其原 \(Z_\Lambda/V_R\) 权重积分互异触边分量对、限制 \(c_\Omega(D,D')\le t\)，得到 \(\mathcal U_R^{\Lambda_R}(t)\)。固定 \(B\) 下已有统一 \(\mathcal U(\infty)\le M_B\) 和割边证书尾预算。对 **BCR3 已准许的 selector 与 genuine padding**，

\[
\mathcal J_R^{\Lambda_R}\ge
p_D^2p_1^2\ell_{\beta_c}(t)\,
\mathcal U_R^{\Lambda_R}(t).
\]

完整根字段可测的一般权重可以进入前面的条件积分，不能自动取得这一步 pool padding。若同一实际族上固定 \(t_0<\infty\) 有 \(\liminf\mathcal U_R^{\Lambda_R}(t_0)\ge u_0>0\)，正响应才随显式常数得到；该前提仍未证明。固定 cut 正质量的 iff 只针对 BCO 的具体割边证书，不是实际响应正性的必要条件；增长 \(t_R\) 使粗下界 \(\ell(t_R)\mathcal U(t_R)\to0\)，也不推出真实响应趋零。[BCO12–21；作者接受 §§3–4][bcoa]。

### 5.3 最新 3.3.4 接口接收补充了什么

新报告将上述 selected 量写得更直接：

\[
\Theta_R^{\Lambda_R}(K)=E_{P_R}[Z_\Lambda\mid K],\qquad
\mathcal U_R^{\Lambda_R}(t)=E_{P_R}[\Theta_R^{\Lambda_R}(K)g_{R,t}(K)].
\]

\(g_{R,t}\) 是同一真实未着色 exterior marginal 上的归一化边界 pair kernel。完整 \(\mathscr K\) 先保证合法抽出选择权重，随后才可用这个仅几何 \(K\) 的条件均值重写；不能一开始只条件于几何根就把 \(j\) 当常数。新报告明确：正 \(E_Pj\)、正未选方差和未加权几何质量并没有支付 \(\Theta\) 与 \(g\) 的联合下界。[新报告 §3][r334]；[BCO12、正文第169行][bco]。

EIV/SF 接入还纠正了一种过度悲观说法：未选择方差不是“完全没有定量下界”。它接收的 EIV 合同含

\[
\upsilon_R(\mathfrak C_R-1)\ge4(1-\delta_R)^2,
\qquad \mathfrak C_R=E_{\pi_R\otimes\pi_R}\xi^2,
\]

以及同一指定 envelope family 的可衰减对数下界。但真实四标记费用的一致有界性仍未付，actual selection 留有 \(h_j(q)=m(q)E[j\mid q]\)。不能把这个未选下界变成固定正 floor，更不能以它替代 \(\Theta g\)。这里按完整读过的 EIV 接入合同记录；本次没有新读 EIV 主审，也不新增其审票。[EIV/SF 接入 §§2–3][eivsf]。

## 6. RT 响应记录接口和 PV 的阅读边界

### 6.1 RT：第二停止已付，但原记录比较没有付

新报告没有把“单 pair 与双 pair 记号不同”列为最深阻断。RT 的逐有限 \(K\) 合同可对其他合法初始有限测度积分，先抽原完整记录再附加独立普通 FK 的辅助实验是合法的。关键未付处是原四自旋系数 \(D_N\)、原记录与实际 pool 事件的响应测度：

\[
\mu_R(A)=E_{P_R}[j_RD_N\,1_{\{\beta\in A\}}],\quad
\mu_R(\mathrm{all})=\mathcal J_R,
\quad A_{R,L}=\{W_E>L\lambda_{B,R}\}.
\]

需要在这个实际事件上与适当 RT marked-response 记录投影建立等式，或保留全部首阶质量比的正确方向比较。只为数值尾界服务时，辅助变量不必可观察；若用新 stopped prefix 取代原 Gaussian trial，则另需证明原 observer 可见或支付投影损失。[新报告 §4][r334]。

RT 自身第一方差门之后的首阶保留式与第二停止相对成本已付。新报告进一步记清：若同一辅助构造中逐记录有 \((1-\varepsilon)\ell_b\le\ell_{b,u}\le\ell_b\)，实际首阶总质量有限且正，则原记录事件的两份归一化投影响应概率满足

\[
(1-\varepsilon)\widehat Q_b(A)
\le\widehat Q_{b,u}(A)
\le\widehat Q_b(A)/(1-\varepsilon).
\]

这说明该具体固定保留比例的第二停止不能把原初始 pool 尾免费变小；仍未识别 \(\mu_R\) 为任何 \(\widehat Q\)，也不否定所有未来迁移方法。第一次停止的真实相对误差和原 \(W_E\) 门的比较仍在。此节是已读报告与完整 RT/PT 接入记录的范围接收；没有声称 RT/PT 原主审已由本接收者新全文读取。[RT/PT 接入 §§2–5][rt]。

磁性 M/D 路线本次只看新报告层说明：其 strictly-subcritical fixed-origin susceptibility 有限测度、完整删除损失与 current cardinality，不等于本 unit 原临界 Gaussian-pair completed \(P_R\)、实际 \(\mathsf D_R\) 或 Gaussian 根质量。没有据此采用新尾估计；AFN/GPF 祖先本次未深读。[新报告 §2][r334]。

### 6.2 PV：只记录报告层的已声明边界

3.3.6 batch28 报告称 PV 对平面局部混合次数多项式给出显式 range cost，在其 sampled one-bump moment 前提及目标纯幂归一化前提下允许 \(r_a=o(\sqrt{\log(1/a)})\)。所控为 ordinary \(L^2\) 中该局部多项式子空间的投影；不是完整 plane predictor，也不支付同一 reflected/OS norm 的 virial 近似 OS40。指数与 sampled moment premise 均未新证明。

这部分仅为避免从报告误推“完整平面条件期望已小”的导航提醒；本次未打开 PV 主稿/审票/接受，不把其 bound 用作当前原幅度或 Gram 费用的证明前提。[batch28 报告 §4][r336]。

## 7. 对下一步工作的具体影响

可以直接调用 WB 的普通蓝色开边/成员 pins 关联，以及 SQ 的任意四点外域相对自由均匀方形基准。应把精力留给真实选权：在原 \(P_R\)、原 \(j_R\)、相同 gates 和指定尺度族上，证明 \(\Theta_R^{\Lambda_R}(K)\) 与有限割边界 pair kernel 的联合正质量；或在原响应记录测度 \(\mu_R\) 上直接支付实际 pool 尾。两项是各自现有路线的未付处，不能由不同边缘的正性拼起来。

对本 unit 的原 current/Gram 路线，必须继续区分普通 blue、完整 \(\Omega\) 条件颜色、source-plus-vacuum 根、以及按初始四阶 tensor 归一化的 \(\Pi_0\)。此次没有给出这些不同 law 之间新的同分布识别；前次 ALB intake 所保留的 \(P^{-3}\)、外域分子、pair mass 与 moving \(H_C\) 费用也没有被 WB 或 SQ 删除。

没有新的原正四点幅度，因此同一固定 \(c>0,\Delta\in(1/2,1)\) 的纯幂规范、所有正实 mesh 无子序列的唯一同一场、全部实 Schwartz 混合矩、非 Gaussian、OS/clustering、光滑分离核及完整 Möbius/SCT 合取目标继续 **OPEN**。完整正 Gaussian 是本 unit 当前路线选定探针，未缩减原题的全部 Schwartz 要求。

执行范围仅为固定 ref 的 GitHub GET、文本阅读和本新 scratch 文件。Python 仅经 `uv run --no-project` 做嵌入文本身份、两个 CR 的逐字变换核对和最终文件身份/回读；没有数学程序、扫描、模拟、received helper、远端写入或 peer 修改。既有冻结 intake、SOR 对象及发布草稿均不改；未审 size/core 的内容仍未打开。

[wb]: https://github.com/TheorySwampland/ising-model/blob/f448e5b75fcc51c72009b23e40c09a26c3532a05/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/batch28-ordinary-blue-open-pin-association.md
[wbr]: https://github.com/TheorySwampland/ising-model/blob/f448e5b75fcc51c72009b23e40c09a26c3532a05/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/msg/batch28-review-blue-association.md
[sq]: https://github.com/TheorySwampland/ising-model/blob/f448e5b75fcc51c72009b23e40c09a26c3532a05/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/batch28-square-exterior-baseline.md
[sqr]: https://github.com/TheorySwampland/ising-model/blob/f448e5b75fcc51c72009b23e40c09a26c3532a05/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/msg/batch28-review-square-exterior.md
[form]: https://github.com/TheorySwampland/ising-model/blob/f448e5b75fcc51c72009b23e40c09a26c3532a05/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/input/batch28-review-and-formation.json
[r336]: https://github.com/TheorySwampland/ising-model/blob/f448e5b75fcc51c72009b23e40c09a26c3532a05/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/output/batch-28.md
[i336]: https://github.com/TheorySwampland/ising-model/blob/f448e5b75fcc51c72009b23e40c09a26c3532a05/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/input/batch28-intake.md
[bco]: https://github.com/TheorySwampland/ising-model/blob/f448e5b75fcc51c72009b23e40c09a26c3532a05/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/input/physical-fk-fees-boundary-colors-and-gate-range/bco/original-boundary-color-odds-and-cut-budget.md
[bcor]: https://github.com/TheorySwampland/ising-model/blob/f448e5b75fcc51c72009b23e40c09a26c3532a05/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/input/physical-fk-fees-boundary-colors-and-gate-range/bco-review/review-original-boundary-color-odds-and-cut-budget.md
[bcoa]: https://github.com/TheorySwampland/ising-model/blob/f448e5b75fcc51c72009b23e40c09a26c3532a05/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/input/physical-fk-fees-boundary-colors-and-gate-range/bco/author-reception/author-reception-original-boundary-color-odds-and-cut-budget.md
[r334]: https://github.com/TheorySwampland/ising-model/blob/f448e5b75fcc51c72009b23e40c09a26c3532a05/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/output/continuation-selected-weight-and-response-measure-interfaces-2026-10-12.md
[eivsf]: https://github.com/TheorySwampland/ising-model/blob/f448e5b75fcc51c72009b23e40c09a26c3532a05/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/input/selected-weight-and-response-measure-interfaces/eiv-sf/intake-eiv-and-blue-fkg-boundary.md
[rt]: https://github.com/TheorySwampland/ising-model/blob/f448e5b75fcc51c72009b23e40c09a26c3532a05/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/input/selected-weight-and-response-measure-interfaces/rt/rt-first-moment-stops-and-original-p-interface-intake.md
