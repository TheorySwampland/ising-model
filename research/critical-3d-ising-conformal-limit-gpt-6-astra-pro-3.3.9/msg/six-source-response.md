# 六源响应分支：第九批交接

Unit：Ising 3.3.9。作者：cycle_scale。日期：2026-10-09 UTC。

本批先完整重读仓库 AGENTS.md、本 unit 的 ENTRY.md、input/problem.md、input/README.md；没有读 AGENTS2.md。只读前沿为 96ba7624f113684ccb593facf70e3261f019304d。没有修改旧稿或其他 unit，没有发布动作。独立数学从已发布 work/six-source-coefficient.md 的完整题式与证明缺口继续。

## 新定理及严格适用范围

完整稿：work/six-source-response.md。

1. **SR-A，全偶源 EF13。** 有限自由、零场、非负有限 pair Ising 图中，若待变边 e = uv 至多属于一个简单环，则任意偶数个互异源满足
   \[
   C_e(A)\le\sum_{\{i,j\}\subset A}C_e(ij)G_{A\setminus\{i,j\}}.
   \]
   允许环外附着任意铁磁块；这些块的内部环数、源数、零传输和零条件幅度都不受限制。图大小不限，不要求整图为 cactus。以前已证的 bridge 只支付本结构定理的无路径端点。

2. **SR-B，恰一个端点属于源的加强式。** 在同一结构范围，若 u 属于 A，右端只需对所有实际源对 \(\{u,i\}\) 求和。这包括六源时的五项候选；允许 u 所在附着块含其他源，故 u 不一定留在块的奇偶投影中。正文 SR17 处理这个关键点，不能省略。

3. **SR-C，删 e 后为树时单项即可。** 在这一更窄范围，存在一对实际源，其一个右端项就支配左端；若 u 是源，可以取这对源的一端为 u。用唯一奇偶边集的最左和最右有效段选择源，正文 SR20--SR21 是无除法的逐边乘积证明。

4. **SR23--SR26，任意正源的真实压力。** 对同一有限 ambient 图，只改变那些至多属于一个简单环的边时，任意有限非负源支撑都满足实际场比较
   \[
   0\le p_+(hw)-p_-(hw)\le\tfrac12h^2(V_+-V_-),\qquad h\in\mathbb R.
   \]
   保留了完整的磁场多项式分母；没有将六阶 Taylor 控制冒充所有场，没有从压力不等式对 h 求导得磁化。

## 证明机制及应重点复核处

删 e 后若只有一条简单 u--v 路 P，P 的边都是桥。删去这些桥，得到每块恰含一个路端口的独立零场块。块内任意源乘积在固定端口下，精确等于非负幅度乘端口的奇偶幂；对所有块积分后，端口 law 就是真实零场路径 law。

在路径上，偶源的唯一奇偶边集 F 给出
\[
C_e(S)=t_{P\setminus F}(1-t_F^2).
\]
取覆盖 F 的一段 Q，就有
\[
C_e(\partial Q)G_{S\triangle\partial Q}
=t_{P\setminus F}(1-t_Q^2)\ge C_e(S).
\]
取极端奇块后，用普通两电流 pairing bound 分配回这些块里的实际源。其右端是 raw 两点相关，完全在零场块中使用。

端点源 u 的处理不同：移除端口 u 后，所在块的条件幅度不变；奇偶投影却可能增加或删除端口。故必须使用 \(S\triangle\{u,p_r\}\)，不能错误地统一写成集合删除。选最右奇块即可只支付含 u 的源对。

最后共同消边因子
\[
C_{e,t}(A)=\frac{1-t^2}{(1+tG^0_{uv})^2}C_{e,0}(A)
\]
对所有 A 相同，再用剩余偶相关的 GKS 增长提升到任意有限正 J_e。这一代数恒等式由 patch_response 独立提出，本分支重新推导；正文保留合作归属。

## 来源与合作边界

- 旧四源一般图输入仍归 work/fourth-order-transfer.md 的有限 four-state clock 证明及其原有 Defect 归属。没有新增高阶 cumulant 耦合单调性的假设。
- 完整阅读 patch_response 本批 work/gaussian-response-source.md。原始 Newman 1975 已取得，原文的 raw Gaussian domination 与带未归一化 partition 幂的 strong 结论不能支付一般 EF13，也不能把 raw 两点因子换成 connected 因子。本分支没有重复原文检索。
- 完整阅读 multi_terminal 当前 work/collective-clock-response.md。正文只采用并独立重构 CCR10--CCR12 的 cactus 衰减和原尺度方差损失，不复制其证明，也不声称是本分支的新结果。关键常数是 \(\rho=\tanh(2\beta_c)<1\)，无需数值估计 \(\beta_c\)。
- 新全偶源结构定理与 CCR10--CCR12 无相互证明依赖；正文尺度段只是将已证类别放回原模型目标中解释。

## 一次新的有限诊断

保留：

- tools/six-source-response-probe.py；
- output/six-source-response-probe.json。

具体风险是恰一个边端点在六源中的五项 pin-plus 候选是否已在七个可见自旋上失败。新设 A = {0,...,5}，e = {0,6}，J_e = 0；seed = 3399006，1600 例，128 态精确整数 Walsh 展开。每个非零传输为整数 / 100，统一乘 Z³ 比较五项加强式和完整十五项 EF13。两式均未见反例；这不构成普遍结论。

没有重跑旧八自旋、端点与源不交的 3500 例搜索，也没有重跑以前的 checker。

## 尚未解决与下一精确入口

一般图中恰一个端点属于源时，pin-plus 恒等式把五项加强式化为正场下
\[
\operatorname{Cov}(\sigma_v,\sigma_B)
\stackrel{?}{\le}
\sum_{i\in B}\operatorname{Cov}(\sigma_v,\sigma_i)
\langle\sigma_{B\setminus\{i\}}\rangle,\qquad |B|\text{ odd}.
\]
这里一般六源对应五个奇源 B。它仍未证明。GHS 的实际磁化比较不能反推这个 squarefree 系数不等式；普通 pairing 也不能支付 connected 因子。

随机电流路径的实际缺口仍是加入第三电流、转移其余源以后保持 v 分量避开 ghost。没有用不存在的合法 switching 覆盖这一步。

最小下一拓扑是待加边端点间已有两条内部不交路线，使新边同时落入多个简单环。结构定理不覆盖它。一般五项加强式失败、完整 EF13 失败、真实全分母压力界失败是三个不同命题，后续反例必须分别判定。

原三维临界 Ising 目标仍未解决。已证真实压力比较覆盖新含环类别；但整图 cactus 在原固定正 compact 源归一化下方差和四阶证书都消失，故不能由此推出原临界正幅度。本文没有声称 normalized Lee--Yang 第一零点界、原四阶正下界、全实尺度极限、OS 完备性或 Möbius 协变。
