# P18：临界 NS 的联合容量问题与长直线方法的限制

2026-10-08 UTC，**Ising 3.3.1**。本批接续已发布的 [P17 数学内容](https://github.com/TheorySwampland/ising-model/commit/ab7734f4ab627093577c92636c35452c23b169ed)及其 [真实发布回执](https://github.com/TheorySwampland/ising-model/commit/25df46635032d00e6cc751fdb62e60e063d8937d)。原始问题、unit 身份和 peer 只读边界均保持不变。

**本批把下一步下界具体化，同时证明了长路径方法的两项限制；原始正均值和 O1–O5 仍未解决。** 数学全文见 [NC1–NC33](../work/ns-critical-transversal-obstruction.md)，完整非作者审查见 [独立审稿](../work/review-ns-critical-transversal-obstruction.md)。

## 1. 已有基础与需要继续证明的对象

仍取规定的无限自由、零场、单位最近邻临界三维 Ising 状态，记

\[
 G(x)=\langle\sigma_0\sigma_x\rangle,\qquad
 g(n)=G(ne_1),\qquad
 w_L(x)=e^{-|x|^2/(2L^2)},\qquad
 V_L=\langle M_{w_L}^2\rangle,\qquad
 \delta_L=-\kappa_4(M_{w_L})/(2V_L^2).
\]

NS 使用两次独立的原始 `w_L(a)w_L(b)G(a-b)/V_L` 有序端点抽样、两条原始 sourced currents、同步 parity 查询与独立 queried padding。其实际残图为 `H_omega=Z^3\F_omega`；两个 ports 为 `T_minus,T_plus`。没有 collision 条件化或 `1/delta_L`。

P17 已证明

\[
 \delta_L\ge\frac12E_{\rm original}\eta_{\rm lin},
 \qquad
 E_{\rm NS}\left[1-\frac{V_{w_L}(H_\omega)}{V_L}\right]
       \le2\delta_L-s_{2,L}\le2\delta_L-\delta_L^2.
 \tag{P18.1}
\]

第一式的原始 port 均值仍缺正下界；第二式已支付 bulk source covariance 的总体损失。现在检验的是：规定模型的端点分离与长 core 是否足以补上中间的 port 几何。

## 2. 原始宏观端点事件确有一致正概率

在四个固定中心

\[
 0,\quad e_1,\quad3e_2,\quad e_1+3e_2
\]

附近取互不相交的正 smooth compact bumps，令 `E_L` 表示四个有序 sources 分别落入相应放大区域。P17 common regular block estimate 与同一个 Gaussian 方差给，在规定的共同 regular class 上

\[
 P_L^{\rm NS}(E_L)\ge p_0>0.
\]

如果 `J` 是 padding 后已经 joined 的分支，则 `h=1` 和 `delta_L=E h` 给

\[
 \boxed{P_L^{\rm NS}(E_L\cap J^c)\ge p_0-\delta_L.}
 \tag{P18.2}
\]

因此在该同类尺度内的 defect-vanishing 子列，确有至少 `p0/2` 的原始质量带有宏观分离端点及两组不同 exposed cores。这个正概率来自完整原始 source 法律，不依赖后面的稀少反例。

NS 的 queried parity graph 在该事件上包含各自连接两端的路径。对其 first-exit 段取径向 first-visit transversal，可以选出 `k=r+1` 个点，`r=floor(L/4)`，并保证同组点的 sup-distance 至少为对应半径索引差。

## 3. 真实 transversal 下界保留了无法消去的损失

设 `R=8L` 属于同一个 regular radius 集合，

\[
 m_R=a_*\chi_R/R^3,\qquad
 \mathcal L_r=1+2\sum_{j=1}^r g(j).
\]

两个 transversal 均位于规定的确定宏观窗口。以 `C_0`、`C_H` 分别表示同一对 transversal 在原始图和实际 NS 残图中的 cross covariance，定义

\[
 \lambda_{\rm tr}=1-C_H/C_0\in[0,1].
\]

真实 port trial 给

\[
 \boxed{
 r_+(H_\omega;T_-,T_+)
 \ge A_L^2(1-\lambda_{\rm tr})^2,
 \qquad A_L=\frac{(r+1)m_R}{\mathcal L_r}.
 }
 \tag{P18.3}
\]

这里只用 undeleted kernel 放大 variance denominator，实际 numerator 的删边损失完整保留。MMS 与三维 infrared 输入又给

\[
 0\le A_L\le
 \frac{(r+1)g(r)}{1+2\sum_{j=1}^r g(j)}\longrightarrow0.
 \tag{P18.4}
\]

证明分轴向级数可和与不可和两种情况：不可和时分母发散而 `r g(r)` 有界；可和时单调性使 `r g(r)->0`。没有假设幂律。这只证明该一条路径的**保证系数**趋零，没有把下证书衰减当成原始目标量的上界。

将 P17 的 bulk envelope 用于这两个稀疏试验源，实际得到

\[
 E[\mathbf1_{E_L\cap J^c}\lambda_{\rm tr}]
 \le\frac{C V_L(2\delta_L-s_{2,L})}{k^2m_R}
 \le C'L^4\delta_L.
 \tag{P18.5}
\]

`L^4` 来自真实的原始 bulk variance 与稀疏 cross covariance 之比。仅有 `delta_L->0` 不使它趋零。

## 4. 下一步是同一 record 的容量与保留率联合量

对有限非空 `T`，定义原始 critical kernel 的正系数容量

\[
 \operatorname{Cap}_G(T)
 =\left(\min_{a\ge0,\,\sum a=1,\,\operatorname{supp}a\subset T}
                  a^{\mathsf T}Ga\right)^{-1}.
\]

在 `E_L cap J^c` 上，取实际 ports 与规定宏观窗口的交集，再取其唯一正系数 capacity minimizing weights `a_omega,b_omega`。这些选择只读取已公开 record。令

\[
 \kappa_\pm=m_R\operatorname{Cap}_G(T_\pm\cap U_\pm)\in(0,1],
 \qquad
 \lambda_*=1-
 \frac{a_\omega^{\mathsf T}G_{H_\omega}b_\omega}
      {a_\omega^{\mathsf T}Gb_\omega}\in[0,1].
\]

则三个 GP 统计 `eta=r_plus,eta_lin,eta_pred` 均满足

\[
 \boxed{
 E_{\rm original}\eta\ge P(J)+\mathcal B_L,
 \qquad
 \mathcal B_L=
 E_{\rm original}\left[
 \mathbf1_{E_L\cap J^c}\kappa_-\kappa_+(1-\lambda_*)^2\right].
 }
 \tag{P18.6}
\]

**`liminf B_L>0` 仍未证明。** 这个充分条件把两侧容量与实际 residual retention 放在同一原始平均中，没有将分别良好的事件擅自相交。只在该 regular class 上取得正下界，也只提供同类尺度的结论；还不能直接宣称 all-real-scale GP34，或绕过原始场的全矩极限。

## 5. 一个合法的原始临界 cubic NS 记录

取四个精确 marks

\[
 a=0,\quad b=Le_1,\quad c=3Le_2,\quad d=Le_1+3Le_2.
\]

在实验开始前固定 lexicographic vertex order 和 incident direction order
`-e1,-e2,+e2,-e3,+e3,+e1`，它们不依赖尺度、端点或 currents。令两色 queried odd paths 为相应平行直线，并使其余 queried parities 和 padding 都为零。

解析重放 NS 算法得到 `10L+2` 条 queried edges：`2L` 条 odd edges 与 `8L+2` 条 double-zero edges。每个 nonterminal core vertex 的所有 incident edges 都被删除；两 terminal 从未作为 query origin。完整 ports 仍是各自的 `L+1` 个顶点。

这个 cylinder `C_L` 在同一个无限原始 Gaussian source 法律中有严格正质量

\[
 m_L=
 \frac{e^{-10}t^{2L}(1-t^2)^{8L+2}}{V_L^2}\rho_L^2>0,
 \qquad
 m_L\le e^{-10}t^{2L},\qquad t=\tanh\beta_c,
\]

其中 `rho_L` 由 fixed finite query set 的 bounded local spin density 给出；这也直接核验 fixed-L 的无限体积通过。

所有 nonterminal port spins 在实际 `H_L` 中完全孤立。保留全部 observations 后，完整条件预测仍只剩两个 terminals，因此

\[
 \boxed{
 \eta_{\rm pred}=\eta_{\rm lin}=r_+=h
       =G_{H_L}(b,d)^2\le C/L^2.
 }
 \tag{P18.7}
\]

这是真实临界 cubic graph 上的合法记录，限定于所声明的固定 NS order。其概率指数衰减，故

\[
 E\eta=m_LG_{H_L}(b,d)^2+E[\eta;C_L^c]
\]

中的补事件均值仍未控制。它排除相应逐记录几何下界，不能排除原始平均为正或另一固定查询策略。

## 6. 未删临界图上的完整直线预测也趋零

对确定的两条平行线段
`P_minus={j e1:0<=j<=L}`、`P_plus=P_minus+3L e2`，在**原始未删临界图**中，对全部非负 target coefficients 作优化，有

\[
 \boxed{
 \eta_{\rm pred}(G;P_-,P_+)
 \le\min\left\{1,
 \frac{2(L+1)^2g(3L)^2}{\sum_{j=0}^L g(j)}\right\}
       \longrightarrow0.
 }
 \tag{P18.8}
\]

这是完整条件期望的比例，不是仅对某个 polynomial layer 的检查，也不是相对线性 span 的 nonlinear excess。证明使用两个独立方向的正确估计：

\[
 e_v(P_-)\le
 \sum_{s\in P_-}\left(\sum_{u\in P_+}v_uG(s-u)\right)^2
 \le (L+1)g(3L)^2\left(\sum v\right)^2,
\]

\[
 V_G(M_v)\ge
 \frac{\sum_{j=0}^L g(j)}{2(L+1)}\left(\sum v\right)^2,
 \qquad v\ge0.
\]

第一式来自 credited HP source-hit union bound；第二式由正系数在直线小区间上的 Cauchy–Schwarz 及 summation by parts 得到。先对每个 fixed target 通过有限自旋分布的外盒极限，再使用同一个 target-independent bound 取 supremum，避免交换优化与极限。

这个 theorem 不要求 regular scales 或 pure power，但只针对所规定的直线几何和非负 targets。它没有推出 arbitrary random NS port 的均值衰减，也不能从 prediction upper bound 反向推出 vacuum hitting 趋零。

## 7. 审阅、原始义务及接续决策

NC1–NC31 主体由 `survey_332_333` 推导，`survey_334_335` 逐段独立重建；新增 NC32–NC33 来自 `survey_334_335`，由 `survey_332_333` 另作非作者重构。两个角色的[分段审阅记录](../input/peer-audits/p18-cross-review.md.txt)明确区分作者自检与独审。另有 `survey_early_unit` 的整稿非作者审查，根代理也独立全文重构。

[来源记录](../input/sources/ns-critical-port-geometry.json)固定原始 peer 文件、P17 commit 中的 GP/RC、全部最终 author/reviewer hashes 与实际 primary 阅读范围。二点输入只采用 MMS 与 `d>2` infrared/regular-scale 结论；没有将四维 main theorem 用于三维目标。P18 没有添加有限图枚举；结构检查及实际发布回读分别记录在[机器回执](ns-critical-port-geometry-2026-10-08.json)。

P17 和 P18 之后的路线复评已经具体化：总体 covariance 损失可支付；仅靠端点分离和长路径仍不足。下一步真正需要的是 P18.6 中**原始随机 ports 的容量及 residual retention 的正概率联合估计**。普通长路径枚举、又一个总体删除上界、或把 rare record 当作平均反例，都不能补上它。

主路线仍只有原始 NS port 下界；唯一 challenger 仍为 unchanged-reference dense count entropy，其自身 rate 和适当 physical/nonlinear 或 reflected gap 都未解决。ordinary-fold Gamma 与 native lower energy 保留为已有未解接口。固定纯幂、唯一全场/全矩极限、非高斯性、最终 OS 合取与完整共形层级——**O1–O5 仍全部开放**。

## 8. 实际发布回执

数学内容已发布为 [`0e2a59807c49d8743a567abd9da2d032d28c23e9`](https://github.com/TheorySwampland/ising-model/commit/0e2a59807c49d8743a567abd9da2d032d28c23e9)。实际父提交为 `0a9df313aacfda9d7b0c33f9e1f9020dff732ab5`，其真实 base tree 为 `16939e09da2e76070f704fd2518d694269230ab7`，新 tree 为 `00024d902382ad95d549044ba6bbfc3b0aaed177`。这是成功的 non-forced、expected-head 更新。

最终树比较验证：本 unit 内 10 个变更文件，其中 6 个新增、4 个导航/登记更新；985 个未改 own entries、父树中全部 3,061 个 outside-unit non-tree entries 的 SHA/type/mode 均保全，无删除。995 个 own 文件中，旧数学正文和固定原题未改。当前依赖的 278 处 peer pins、181 个不同路径与实际父树全部匹配。此前准备父节点 `941b3ac…` 已因并行更新而刷新，没有将旧候选树强推覆盖新内容。

成功后重新读取 Git commit，核对实际 parent/tree；再从 `0e2a598…` 的 immutable 路径回读全部 10 个变更文件，与审阅 payload 逐字相同。最后一次内容回读观察时间为 `2026-10-08 10:10:52 UTC`，当时 main 已因并行工作推进到 `1f9da3558686d2141e0c38dce592ccc88487bdb6`；这里的完整读回结论绑定的是上述不可变 P18 内容提交。

原始[内容清单](../input/peer-audits/p18-content-manifest.json)及其[独立整合范围审查](../input/peer-audits/p18-integration-scope-review.md.txt)按精确原始字节归档。范围审查针对提交前的十文件 payload；它不冒称执行了根代理的实际发布。这一后续回执仅补入真实操作证据，数学正文、完整数学审稿、sources 及 claims 均不因此改变。

内容批次的结构检查通过：995 files、2,298 links、454 blob pins、459 dependency paths、155 claims、68 current records，并通过 13 个登记负控制。增加两个回执附件后的独立结构结果见[机器回执](ns-critical-port-geometry-2026-10-08.json)。这些是链接、字节、依赖与登记验证；P18 的数学结论由所列证明及独立重构支持。
