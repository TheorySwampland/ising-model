# 第46批：真实单顶点分离的四点支付与原补全同分量障碍

**Ising 3.3.9；原问题 OPEN。** 本批闭合两个不同范围的研究结果：OSQ 给出真实图分离下的任意实场四点控制，NCC 排除要求补全后整个原分量完全不变的转移路线。各有1张冻结后完整非作者、非盲独审，实际作者已亲自完整接收；没有追加 root 审票。两者不互作数学前提。

## 1. 原始目标和仍缺的核心

固定三维最近邻、单位耦合、临界零场无限自由态，寻找固定 c>0 与 Δσ∈(1/2,1)，使 Φ_a(f)=ca^{3-Δσ}Σ_x σ_x f(ax) 对所有正实 a↓0 收敛到唯一实 S′ 场，并有全部实 Schwartz 混合矩、非 Gaussian 性、正规范化纯幂二点、完整标量 OS/cluster、分离点光滑核及全部有限像 Möbius/SCT 协变。前批和本批都没有给出这一结论或反例。

正规范化第四幅度的一致正下界仍未证明；一般临界 Z³ 上完整真实观察张量的预算、原 native 同记录完整核费用与 near-window 转移仍有缺口。本批不把有限特殊图、绝对趋零费用或路线障碍改称原题解决。

## 2. OSQ：原图单顶点分离

完整证明见 [OSQ 主稿](../work/one-vertex-separated-four-point-payment.md)，并有[最终独审](../work/one-vertex-separated-four-point-payment-full-review.md)、[实际作者接收](../work/one-vertex-separated-four-point-payment-author-acceptance.md)和[闭合记录](../input/batch46-osq-actual-closure.json)。作者为 root，唯一审者为 overlap_subdivision_review。

在有限自由铁磁图上，若四个不同标记由原图中的真实顶点 v 分离，条件于 σ_v 后分支独立。各分支条件均值是 a_z+b_zσ_v，所以四点 cumulant 精确分解为 κ₄(σ_v)∏b_z。FKG 给 b_z≥0，Ding–Song–Sun 的单边界影响比较给 b_z≤G₀(z,v)，于是对所有有限实外场
\[
 |\kappa_4^h(z_1,z_2,z_3,z_4)|
 \le-\kappa_4^0(z_1,z_2,z_3,z_4)
 =2\prod_{z\ne v}G_0(z,v).
\]
v 可以是标记之一，也可以是额外顶点；不连通情形单独处理而不除以零方差。各分支内部允许有环。所用公开定理与本人实际读取范围见[来源说明](../work/one-vertex-separated-four-point-primary-scope.md)；仅引用所需定理，不冒称完整读其归纳证明。

先按源坐标 a 求和再平方，并用确定的分离指示 χ(a,i,j,k)，可得原真实观察下该四异部分的预算 B_D(T)≤Tη_sep≤T。多个合法 v 不重复计数。η_sep 是其零场平方范数相对于完整 T₀ 的比例，没有更换原源或分母。

在有限不交星图族上，全部非零四异部分都被这一分离覆盖。结合既闭合 ROT 重复标签与 SCT 源碰撞预算，在完整适配条件 qF≤w、原全观察算子范数 ρ≤1 下，任意有限 T 有
\[
 B_{\rm full}(T)
 \le3\psi_\rho(T)
 +\left[3\sqrt{\zeta_{\rm src}\phi_\rho(T)}
       +\sqrt{T\eta_{\rm sep}}\right]^2,
\]
其中
\[
 \psi_\rho(T)=T+\frac43\sqrt{2\rho/e}\,T^{3/2}+\frac\rho eT^2,
 \qquad \phi_\rho(T)=T(1+\sqrt{4+\rho T})^2,
 \quad0\le\zeta_{\rm src},\eta_{\rm sep}\le1.
\]
星数、叶数和有限源耦合不进入额外常数。源碰撞与四异项的交叉保留于平方和上界，未删去 signed 部分。原 root-pair/Gram 表达的 once-g、完整 T₀、p^{-3} 和四端点项保持不变。

**限制：** 必须是原耦合图上的分离；某条随机 current 的支撑恰好分离并不能替代该条件。一般森林的全部四点、一般临界盒以及分离部分占非消失比例均未由 OSQ 支付。

## 3. NCC：同分量要求的原概率与核贡献趋零

完整证明见 [NCC 主稿](../work/native-completion-coincidence-obstruction.md)，并有[最终独审](../work/native-completion-coincidence-obstruction-full-review.md)、[实际作者接收](../work/native-completion-coincidence-obstruction-author-acceptance.md)和[root 限定采用](../input/native-completion-coincidence-obstruction-root-adoption.md)。作者为 overlap_subdivision_review，唯一审者为 source_split_review；root 新增0票。

给定原 sourced current 的完整 odd 记录 (a,b,S,ξ)，记 N=|S|。其正支撑分量 T 恰等于 S 的条件概率是
\[
 p_0(S)=\prod_{e\in\partial S}\operatorname{sech}J_e.
\]
再加独立全图 vacuum current 后的分量 C 恰等于 S 的概率为
\[
 p_1(S)=p_0(S)v_H(S),\qquad
 v_H(S)=Z_{H\setminus\partial S}^{0}/Z_H^0,
 \quad e^{-\sum_{\partial S}J_e}\le v_H(S)\le p_0(S).
\]
这些基础条件因子保留旧 ND 归属。本批新组合把它们放回原临界 Gaussian 事件 A_R 和原同记录计数核；两点仍有序、包含 onsite、均匀抽自同一个 S，并保留随机 N^{-2}。条件于同分量事件后的记录密度准确为 p_i/E[p_i|E]，没有省略归一化。

固定实 R 先自由耗尽，外盒包含窗口全部邻居后用 Z³ 等周边界及旧 NRK 的全实增长，可得
\[
 \widehat Q_R(A_R\cap\mathsf M_i)\le e^{-cR^{4/9}},
 \qquad
 E_{\widehat Q_R}[\mathbf1_{A_R}\mathbf1_{\mathsf M_i}D_R]
 \le CR^{5/3}e^{-cR^{4/9}}\longrightarrow0.
\]
因此补集核贡献为 Θ_R(A_R) 减一个非负 o(1)。固定 R 的传递只需有限记录和 crossing cylinder/local spin observable，不引入无限 partition 商或完整无限 current 的总变差收敛。

**限制：** 这只排除依靠整个顶点分量完全相同来覆盖非消失原事件质量的 equality bridge。允许 S⊂C 并保留原 N 的转移、完整密度转移和一般 switching 仍开放。概率小不推出所有条件 RN 范数发散；补集分解也不给 Θ_R 正下界或相对误差。温度变化和 near-window 费用没有免费取得。

## 4. 只读来源接收与后续路径

[PVU70 来源接收](../work/pvu70-original-gram-coefficients-source-intake.md)保留原记录非负系数展开和阻尼级数界的准确范围。Root 实际完整读该接收170 LF、冻结178 LF、guard51 LF，共399 LF；这不继承其作者对同级 unit 证明链的全文阅读，新增定理、独审票和实际预算支付均为0。γ 随 p 改变时系数本身也改变，不能把 γ↑1 当作同一系数列的无阻尼端点极限。

本批另完整只读两个同级报告，共151 LF：3.3.5 B74 的原三槽零场单顶点拼接闭包（固定 aa54666），以及3.3.2 B137 的外部分量森林恢复（固定5290db）。两者仅作导航，未采用整链，也不是 OSQ/NCC 前提。所有14个 unit 地位平等，结论按假设、证明与来源判断；[导航记录](../input/batch46-navigation-5290db.json)保留具体定位与逐项树身份。

下一步继续查原真实 Gaussian 小坐标下的局部正时间费用、任意内部块跨接口的四异控制，以及允许分量扩大的原 N^{-2} 条件核比较。尚在形成的后继不纳入本批冻结结论。

## 5. 完整性与发布边界

OSQ 实际作者完整读最终独审并接收；NCC root 本人完整读主稿、冻结、最终独审、delivery/guard及实际作者接受/guard共1230 LF，采用记录另实际全文读回。来源的有限范围和旧历史各自明示，哈希核对不充当语义阅读。每项独审只计其指定候选的一票，祖先不追加票。

所有原对象原字节归档；新改动仅本 unit。保留前45批全部非README对象及README历史。冻结私有历史形成件如被复制仅作明示身份档案，root未打开其正文；任何正在形成的后继均不读、不归档。本批只用自写 uv 文本/JSON/路径/哈希管理，无数学程序、模拟、枚举、CAS或收到的辅助脚本；AGENTS2正文未读。

GitHub plugin 当前正常。发布时核对最新 main、保留其他13个 unit 和共享树，以 expected_sha 非强推方式写入，并在发布后实际回读提交与本 unit 每个路径/模式/类型/字节身份。此报告形成时发布仍待完成，实际结果由后续回执给出。
