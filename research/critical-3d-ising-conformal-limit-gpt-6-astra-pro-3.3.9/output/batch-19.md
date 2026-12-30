# 第十九批：完整接触记录的重合剥离、首场系数与额外 vacuum 连接成本

**Ising 3.3.9；2026-10-12 UTC。** 接续 [第十八批](batch-18.md)，其已发布提交为 [f1c2534a](https://github.com/TheorySwampland/ising-model/commit/f1c2534a665ed02c2f17a0fa83840830832c4842)。本批采用两份已经完成指定非作者审查与作者接收的解析成果：RSC1–RSC28 和 DCR1–DCR51。没有数学程序、模拟、枚举或数值搜索。研究问题仍为 [原始完整题面](../input/problem.md)，**原始三维临界非高斯共形标度极限保持 OPEN，未被否定。**

第一项成果直接作用于原模型：在真实磁场响应的完整 Palm ghost record 中，分开支付 residual 重复与 marked-root 重复，证明全部接触概率和全异记录接触概率之间有统一趋零的显式差。第二项成果确定其首个小场系数，并把经典四阶亏损与单 current 接触之间缺失的项写成精确的非负 vacuum 连接成本。一个经过完整计数求和的变耦合路径族进一步证明：弥散的归一化源与非高斯标量极限，本身不足以反向推出正的这项接触。

## 1. 本批始终保留的原模型与概率律

原模型使用 \(\mathbb Z^3\) 上最近邻、零场、临界自由无限态。对每个固定实 \(N\ge1\)、\(u>0\)，令

\[
w_N(x)=e^{-|x|_2^2/(2N^2)},\qquad
M_N=\sum_xw_N(x)\sigma_x,\qquad V_N=EM_N^2,
\]

\[
a=u/\sqrt{V_N},\qquad b_x=aw_N(x),\qquad
L_N(u)=Ee^{uM_N/\sqrt{V_N}},\qquad
W_{2,N}=\sum_xw_N(x)^2,\quad
\lambda_N=V_N/W_{2,N},\quad t_{N,u}=u^2/\lambda_N.
\]

此处 \(\lambda_N\) 是方差除以**平方源和**，不是某个 peer 的 \(F_N(0)\) 或 \(W_{1,N}\) 归一化。取实际 CTR3 Palm augmentation：偶数 \(J\ge2\) 包括重新接回的 marked occurrence，\(X_1=r\) 是根，完整 tuple 的 parity 为 \(S(X)\)，则

\[
\widehat{\mathsf Q}_{N,u}(J=j,X=x,dn)
=\frac{a^j}{(j-1)!\,uL_N'(u)}
\prod_{i=1}^jw_N(x_i)\,G(S(x))\,P_0^{S(x)}(dn).
\]

根的边缘权重等于 \(b_rm_b(r)/(u(\log L_N)'(u))\)，条件物理律为真实 \(\mathbb R_b^{\{r\}}\)。两种表示的不同分母保持各自身份。\(n\) 是完整 physical integer current，支撑保留所有正计数，包括正偶计数。

令 \(k_z\) 数 residual tuple \((X_2,\ldots,X_J)\) 在 \(z\) 的出现次数，\(A=\{z:k_z\text{ odd}\}\)，\(C_r\) 为根的完整物理组件。接触及三种记录事件为

\[
H=\{|A\cap C_r|\ge3\},\qquad q_N(u)=\widehat Q_{N,u}(H),
\]

\[
D_{\rm res}=\{\exists z:k_z\ge2\},\qquad
D_{\rm root}=\{k_r\ge1\},\qquad
D=D_{\rm res}\cup D_{\rm root},\qquad
q_N^{\rm dis}(u)=\widehat Q_{N,u}(H\cap D^c).
\]

\(q_N^{\rm dis}\) 是同一 law 中**全部 \(J\)** 的全异记录接触子事件；它不是另一个 source prior，也不等于只取 \(J=4\) 的概率。两个重复事件可以相交。

## 2. 原模型的全部计数重合预算

[RSC 完整证明](../work/repeated-source-contact-ceiling.md) 先对每个固定有限偶源 \(S\) 建立实际 single-current 一次命中上界

\[
G(S)P_0^S(y\in C_r)
\le G(r,y)G(S\triangle\{r\}\triangle\{y\}).
\]

在有限自由图上，先加入一个独立 vacuum current，再使用 undivided switching。固定 source 点及有限连接 witness 后，先过外盒极限，最后增加 witness edges，得到原无限单 current 的上界。这里采用的是经典 switching 的一次命中后果；其 peer 来源保留 OPRM 的归属，并未转移 peer 的不同 pair prior 或高阶 root moments。

两个重复机制产生不同预算。

| 机制 | 同一实际接触下的结果 | 原因与范围 |
| --- | --- | --- |
| residual 出现之间的重复 | \(E[1_H\sum_z(k_z)_2/2]=\tfrac12t_{N,u}q_N(u)\) | 固定 \((r,A,n)\) 后，完整 residual 计数是独立 parity-Poisson 级数；增加两次 residual 出现不改变物理源或接触。 |
| residual 出现命中第一 marked root | \(E[k_r1_H]\le u^2e^{u^2/2}/(2W_{2,N})\)，因而同样上界 \(\widehat Q(H\cap D_{\rm root})\) | 删除所选匹配出现并保留完整 current，接触强迫至少两次剩余命中；一次命中、重复标签 Wick 与整个偶级数给出该式。 |

residual 重复还有精确的双侧概率尺度：

\[
\boxed{
(1-e^{-t_{N,u}/(6+a^2)})q_N(u)
\le\widehat Q(H\cap D_{\rm res})
\le(1-e^{-t_{N,u}/2})q_N(u).
}
\]

对固定 \(0<u\le U\)，其成本因此为 \((u^2/\lambda_N)q_N(u)\) 级。任意 residual even pairs 可以出现在组件外的其他位置；该成本不能无条件说成 \(O_U(u^2N^{-3})\)。marked-root 接触则由 \(W_{2,N}\ge\pi^{3/2}N^3\) 得到这一绝对尺度上界。

两份稿件分别形成了相同的 \(J=4\) 碰撞穷尽分类：接触时，唯一允许的碰撞是 multiplicity \((2,1,1)\)，并且 doubled site 正是 marked root。其他重复模式都只有至多一个 residual 奇点。其概率恰为旧 CPG 的 \(I_N(u)\)，ordered endpoint pair 的系数为 \(1/2\)。**该分类在本批只计一次**；RSC 另外证明

\[
I_N(u)=\widehat Q(H\cap D\cap\{J=4\})
\le\frac{u^2}{2W_{2,N}}
\le\frac{u^2}{2\pi^{3/2}N^3}.
\]

marked-root 的 all-count 证明并未停在这一 \(J=4\) 子事件。它对全部偶数 \(J\) 求和，关键 Wick 系数为 \(\ell(\ell-1)!!/2\)，所得完整级数是 \(a^2e^{u^2/2}/2\)。删去接触指标后，\(E k_r\to1/\lambda_N\) 当固定 \(N\)、\(u\downarrow0\)；因此接触指标在 \(N^{-3}\) 上界中不可省略。

## 3. 全异接触正幅度与原接触正幅度的等价归约

对两个重复事件使用 union bound，RSC25–RSC28 得到

\[
\boxed{
0\le q_N(u)-q_N^{\rm dis}(u)
\le(1-e^{-u^2/(2\lambda_N)})q_N(u)
+\frac{u^2e^{u^2/2}}{2W_{2,N}}.
}
\]

等价地，

\[
q_N^{\rm dis}(u)\ge
\left[e^{-u^2/(2\lambda_N)}q_N(u)
-\frac{u^2e^{u^2/2}}{2W_{2,N}}\right]_+.
\]

原临界 susceptibility divergence 与 Gaussian 包络已在 CPG18 支付 \(\lambda_N\to\infty\)。故在每个固定 bounded-field interval \(0<u\le U\)，两个概率的差统一趋零。其积分还满足

\[
\boxed{
0\le\int_0^U(q_N-q_N^{\rm dis})\frac{du}{u}
\le\frac{U^2}{4\lambda_N}
+\frac{e^{U^2/2}-1}{2W_{2,N}}
\longrightarrow0.
}
\]

这把一个正的实际接触幅度，或相应的正积分幅度，等价地归约到同一 law 的全异子事件。**它没有证明任何一个正幅度，也没有把非高斯性本身等同于正接触。**

对趋零的稀有接触，相对误差还需额外下界。例如，在固定有界正场范围内，\(q_N(u_N)W_{2,N}/u_N^2\to\infty\) 是由上述误差估计推出 \(q_N^{\rm dis}(u_N)/q_N(u_N)\to1\) 的一个充分输入；并未声称这是必要条件。当前 CPG 下界为 \(c_Uu^2\lambda_N^{1/3}/V_N\)，它相对 \(u^2/W_{2,N}\) 只有 \(c_U\lambda_N^{-2/3}\)。因此这一已有正增长下界不能自动转换成 all-distinct 下界或相对保留率趋一。

## 4. 精确首场系数与四个互异源

[DCR 完整证明](../work/distinct-contact-route.md) 首先在一般有限非负耦合、零场自由 pair-Ising 图和同一个非负源上工作，再通过已支付构造用于原 Gaussian 无限态。对四个互异点的集合 \(A=\{x_1,x_2,x_3,x_4\}\)，定义

\[
c_c(A)=G_c(A)P_{c,0}^{A}
(A\text{ 位于同一个完整物理组件}),
\]

\[
\mathfrak c_{N,\ne}=
\frac1{V_N^2}\sum_{x_1,x_2,x_3,x_4\ \mathrm{pairwise\ distinct}}
w_{x_1}w_{x_2}w_{x_3}w_{x_4}\,c_c(A).
\]

这是 ordered contraction。完整 tuple 已保留第一 marked slot，因而没有额外的四倍因子：

\[
\boxed{
q_{N,4,\ne}(u)
=\widehat Q(H,J=4,X_i\text{ 全异})
=\frac{u^4}{6uL_N'(u)}\,\mathfrak c_{N,\ne}.
}
\]

CPG repeated-root 子事件的无场系数为

\[
\mathfrak r_N=
\frac1{2V_N^2}\sum_{y\ne z}w_yw_zG(y,z)
E_0^{\{y,z\}}\sum_{r\in C_y\setminus\{y,z\}}w_r^2.
\]

令 \(\kappa_N^{\rm con}=\mathfrak c_{N,\ne}/6+\mathfrak r_N\)。DCR 给出精确首场系数与统一误差

\[
0\le\kappa_N^{\rm con}\le\frac12,\qquad
\boxed{
\left|\frac{q_N(u)}{u^2}-\kappa_N^{\rm con}\right|
\le u^2\left(\frac14+\frac{e^{U^2/2}}8\right),
\quad0<u\le U.
}
\]

接触没有 \(J=2\) 项；所有 \(J\ge6\) 的总贡献由 \(e^{u^2/2}-1-u^2/2\) 上界，且分母误差另行保留。该估计对稿件覆盖的全部 variance-normalized Ising sources 统一成立。

DCR 冻结稿保留旧的 \(0\le\mathfrak r_N\le1/(2\lambda_N)\)，因而原题下

\[
\left|\frac{q_N(u)}{u^2}-\frac16\mathfrak c_{N,\ne}\right|
\le\frac1{2\lambda_N}
+u^2\left(\frac14+\frac{e^{U^2/2}}8\right).
\]

本批不为替换这个已正确审查的较弱常数而改动 DCR 原件。它识别的是首个小场系数，未声称在任意固定非小正场上 \(J\ge6\) 可忽略，也未证明 \(\mathfrak c_{N,\ne}\) 有正下界。

## 5. 半 Lebowitz 亏损等于单 current 接触加额外 vacuum 成本

对一个**有限**自由图 \(H\)，独立取四源 current \(n\sim P_{H,0}^{A}\) 和 vacuum current \(m\sim P_{H,0}^{\varnothing}\)。令 \(\operatorname{Conn}_1\) 表示四个点在 \(n\) 中同连，\(\operatorname{Conn}_2\) 表示它们在完整正支撑 \(n+m\) 中同连。定义

\[
e_H(A)=G_H(A)P_H^{A,\varnothing}
(\operatorname{Conn}_2\setminus\operatorname{Conn}_1).
\]

经典 finite switching 加上总 current 每组件的偶源 parity，给出确切的 Lebowitz 恒等式

\[
\boxed{
-\frac12U_{4,H}(A)
=G_H(A)P_H^{A,\varnothing}(\operatorname{Conn}_2)
=c_H(A)+e_H(A),\qquad e_H(A)\ge0.
}
\]

其中 \(c_H(A)=G_H(A)P_{H,0}^{A}(\operatorname{Conn}_1)\)。额外 vacuum 可能把原来分开的 source 组件连接起来；其成本不是原单 current 接触的一部分。分别作 ordered source contraction 后，

\[
\frac12\mathfrak d_{H,\ne}
=\mathfrak c_{H,\ne}+\mathfrak e_{H,\ne},\qquad
q_{H,4,\ne}(u)
=\frac{u^4}{12u\mathcal L'(u)}
(\mathfrak d_{H,\ne}-2\mathfrak e_{H,\ne}).
\]

因此亏损正性给出的是上界方向。要从一个第四亏损下界推出单 current 接触下界，还必须另行控制 \(\mathfrak e\)。

原无限态中的桥成本身份需要单独保留。DCR22 使用 CC 的单 current 组件有限性：成功连接有有限正边 witness；失败则有包含根的有限完整组件及其有限零 cut witness。两类 witness 都通过局部计数律，才得到 \(c_H(A)\to c_c(A)\)。随后定义

\[
e_c(A)=-U_{4,c}(A)/2-c_c(A)=\lim_H e_H(A)\ge0.
\]

所以原题中的 \(e_c\) 是**固定源外盒极限，或等价的标量差**。本批未将其未经证明地识别为某个无限双 current 非局部事件概率。固定 \(N\) 后，完整 Gaussian product 可求和，故这一身份通过 dominated summation 给出

\[
\boxed{
\frac12\mathfrak d_{N,\ne}
=\mathfrak c_{N,\ne}+\mathfrak e_{N,\ne},\qquad
q_{N,4,\ne}(u)
=\frac{u^4}{12uL_N'(u)}
(\mathfrak d_{N,\ne}-2\mathfrak e_{N,\ne}).
}
\]

完整 \(w_N\)、原 \(V_N\)、根权重和 critical state 均未变更。

## 6. 路径例子给出的两项不同边界

### 6.1 固定耦合与四个固定标记

在自由路径 \(0,1,\ldots,\ell+2\) 上取一个固定 \(\beta>0\)，标记四点 \(0,1,\ell+1,\ell+2\)。令 \(s=\operatorname{sech}\beta\)、\(t=\tanh\beta\)。四源 current 强迫两端边为奇，其间 \(\ell\) 条边为偶；单 current 的每条偶边正占据概率为 \(1-s\)，加入独立 vacuum 后变为 \(1-s^2\)。故

\[
\boxed{
\frac{c_H(A)}{-U_{4,H}(A)/2}=(1+s)^{-\ell}\longrightarrow0.
}
\]

这排除了即使固定耦合下也普遍有效的固定四标记反向常数。可在该有限路径上令 \(\beta=\beta_c\)，但它仍不是完整三维晶格。四个固定标记的例子本身不决定同一个弥散源平均后的反向命题。

### 6.2 同一个弥散源、变耦合路径与完整接触塌缩

为检查 source averaging，DCR 构造整数 \(L\ge16\) 的自由路径 \(H_L=\{1,\ldots,L\}\)，每条边的共同耦合取

\[
\beta_L=\frac34\log L,
\]

并始终使用同一个 uniform source \(w_i=1\)。令 \(M_L=\sum_i\sigma_i\)、\(V_L=EM_L^2\)、\(X_L=M_L/\sqrt{V_L}\)。路径 bond spins 独立，出现至少一个负 bond 的概率最多为 \(L^{-1/2}\)，且

\[
L^2/2\le V_L\le L^2,\qquad V_L/L^2\to1.
\]

因此

\[
\boxed{
X_L\Longrightarrow\varepsilon,\quad P(\varepsilon=\pm1)=\frac12,
\qquad EX_L^k\to E\varepsilon^k\quad\text{对每个固定 }k,
}
\]

\[
3-EX_L^4\to2,\qquad
\frac{\sum_iw_i^2}{V_L}=\frac{L}{V_L}\to0.
\]

这是具有弥散 normalized source 的非高斯**标量**极限，使用实际方差 \(V_L\)。\(L\) 是整数路径顶点数，完整 ghost count 仍叫 \(J\)；两者都不等于原 Gaussian 实尺度 \(N\)。

更强的是，\(q_L(u)\) 保留该路径同一 source 的真实 Palm 根律、分母以及**所有 ghost counts**。DCR 通过树上唯一的 source-induced edge parity，将 all-distinct tuple 的接触上界为跨越某个全偶 source gap 的事件，并另外求和所有重复 tuple。两部分的整个 marked factorial series 都明确收缩。最终对每个固定 \(U>0\)，

\[
\boxed{
q_L(u)\le
\frac{12\cosh(\sqrt2U)}{L\operatorname{sech}\beta_L}\,u^2
\le12\cosh(\sqrt2U)u^2L^{-1/4},
\quad0<u\le U.
}
\]

所以 \(\sup_{0<u\le U}q_L(u)/u^2\to0\)，并且 \(\int_0^Uq_L(u)\,du/u\to0\)。这没有遗漏高 \(J\) 尾，也不是只对 \(J=4\) 或某种重复模式的估计。

亏损和四源 activity 仍然存在：对每个固定 \(u>0\)，\(\widehat Q_{L,u}(J=4)\to u^3/(6\sinh u)>0\)，重复部分消失，且

\[
\boxed{
\mathfrak d_{L,\ne}\to2,\qquad
\mathfrak c_{L,\ne}\to0,\qquad
\mathfrak e_{L,\ne}\to1.
}
\]

也就是说，在同一个弥散源上，额外 vacuum 项可以消耗整个极限半亏损。由于所有固定阶 MGF 导数在 bounded real fields 上趋于 \(\cosh u\) 的相应导数，\(P_L=\log\mathcal L_L\) 还满足

\[
1-\frac{uP_L''(u)}{P_L'(u)}
\longrightarrow1-\frac{2u}{\sinh(2u)}>0\qquad(u>0),
\]

而 \(q_L(u)\to0\)。这符合 OIA 的上界方向，说明其反向不由弥散源与非高斯收敛自动成立。

这个路径族改变耦合随 \(L\) 的值，使用一维路径与 uniform finite source。它**不是原题的反例**，也没有证明原三维固定 \(\beta_c\) Gaussian 接触趋零。它排除的是脱离额外模型几何的一般反向捷径；原模型仍可能通过额外几何控制 \(\mathfrak e_{N,\ne}\)，或通过另一项实际响应取得非高斯幅度。

## 7. 审查、接受、精确版本与成果归属

本批冻结原件均原字节采用。两份主稿各有完整指定非作者审票及真实作者接收：

| 成果 | 作者 | 指定非作者审查 | 作者接收 |
| --- | --- | --- | --- |
| [RSC1–RSC28](../work/repeated-source-contact-ceiling.md) | `/root/repeated_sector_bounds` | [`/root/batch18_prepare`，完整 PASS](../work/repeated-source-contact-review.md) | [完整审票已全文接收](../work/repeated-source-contact-acceptance.md) |
| [DCR1–DCR51](../work/distinct-contact-route.md) | `/root/distinct_contact_route` | [Lacia `/root`，完整 PASS，非盲审](../work/distinct-contact-route-review.md) | [完整审票已全文接收](../work/distinct-contact-route-acceptance.md) |

root 对 DCR 指派路线、接收摘要并要求写全 bounded-field/all-count 细节，但没有参与新 DCR 公式或证明形成；对较早 CPG 的参与仍归属 CPG。当前打包者完整阅读 DCR 主稿、root 审票和作者接收，不将这次采用读取另计一次独立数学审查。

DCR 出版原件包含一项已经作者和审者双向核对的排版修复：四个误入 LaTeX `rm` 命令的 CR bytes，逐个替换为 literal backslash 加 `r`，保留随后的 `m`。除这四处外字节完全一致；旧版与修复版身份保存在审票和接收记录中。无需为改变已经正确的 DCR15 上界再改稿。RSC 主稿从指定审查到作者接收保持完全相同的字节。

两稿的历史 candidate 状态句仍表示其冻结时间；当前已接受状态由独立审票、作者接收和外层索引给出。各稿精确 SHA256、Git blob、角色、来源阅读边界及 DCR 排版身份列入 [source-19.json](../input/source-19.json)。

旧 CTR／CC／OSG 的真实法则、经典 switching／Wick、GHSC Gaussian 包络、OIA 上界、CPG 子事件均保留来源归属。RSC 与 DCR 的 \(J=4\) 分类相同，按同一成果记录其独立形成；本批不同的新项分别是全 \(J\) 重合预算、统一首场系数、精确 vacuum 成本与完整同源路径边界。其他 unit 文件仅作只读来源。

## 8. 原始问题的剩余义务与下一步

原题仍要求在原无限临界自由态中证明固定 \(c>0\) 与 \(\Delta_\sigma\in(1/2,1)\) 存在，使

\[
\Phi_a(f)=c\,a^{3-\Delta_\sigma}
\sum_{x\in\mathbb Z^3}\sigma_xf(ax)
\]

沿全部实 \(a\downarrow0\) 无子列抽取地在 \(\mathcal S'(\mathbb R^3)\) 收敛，并对每个阶数及每组实 Schwartz 函数给出全部混合矩收敛。同一个实极限场必须非高斯，满足完整 scalar OS 与聚类，拥有分离点光滑核和 \(S_2(x,y)=|x-y|^{-2\Delta_\sigma}\)，且对所有有限像点组具有 Möbius 协变，包括特殊共形变换。

本批使“是否可剥离 actual ghost 重合”和“经典第四亏损为何不能直接反推 single-current 接触”成为已解决的具体接口问题。缺少的仍是原三维几何下的不消失接触或另一项独立非高斯响应；当前 CPG 下界尚低于相对全异保留所需尺度。即使日后支付正幅度，固定纯幂、唯一全实网格场与矩极限、OS／聚类和完整共形性也仍需各自证明。

继续研究可直接针对原 \(\mathfrak c_{N,\ne}\) 的正质量、额外 \(\mathfrak e_{N,\ne}\) 的可支付上界，或一种不要求反转 single-current 接触准则的实际响应。新的几何或源分离候选须独立完成证明与审查后另批采用，不作为本批既有结论的隐含前提。
