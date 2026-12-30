# P19：原始 NS 的 active-pool 比较与局部 parity 活动公式

2026-10-08 UTC，**Ising 3.3.1**。本批接续 [P18 内容](https://github.com/TheorySwampland/ising-model/commit/0e2a59807c49d8743a567abd9da2d032d28c23e9)及其[真实回执](https://github.com/TheorySwampland/ising-model/commit/b14d7f42a3faf8eab3e3cffa47551754719e287e)，继续原始 Gaussian two-pair NS 下界路线。

**本批处理了正系数相关路线中的 queried padding，并建立了原始 parity 记录的局部降耦合恒等式。实际 active-pool 均值的正下界仍未证明，O1–O5 全部开放。**

完整证明分别为 [AB1–AB25](../work/ns-active-boundary-padding-interface.md)与 [AT1–AT27](../work/ns-parity-activity-tilt.md)，对应[独立 AB 审稿](../work/review-ns-active-boundary-padding-interface.md)及[完整 AT 非作者审稿](../work/review-ns-parity-activity-tilt.md)。来源、原始概率律、固定尺度极限与有限校准范围均单独记录。

## 1. 同一原始实验，先区分 parity 与 padding

仍取规定的无限自由、零场、单位最近邻临界三维 Ising 状态，令

\[
t=\tanh\beta_c,\qquad p=t^2,\qquad
w_L(x)=e^{-|x|^2/(2L^2)},\qquad
V_L=\langle M_{w_L}^2\rangle,\qquad
\delta_L=-\kappa_4(M_{w_L})/(2V_L^2).
\]

两组 ordered physical sources 按原始 `w_L(a)w_L(b)G(a-b)/V_L` 独立抽取。同步 NS 查询的 parity 记录记为 `alpha`，包含所有 queried double-zero edges；实际残图为 `H_alpha=Z^3\F_alpha`。记 `Q_L` 为该原始记录的边缘概率律。queried double-even edges 的独立 padding 为 `xi_e~Bernoulli(p)`，完整律另记为 `bar Q_L`。

在两个 exposed cores 未合并时，记它们为 `A_minus,A_plus`，其实际 padded ports 为 `T_minus,T_plus`。`r_+` 是两个非负线性自旋块的最优 squared correlation；所有观察及方差均使用实际 `H_alpha`。P17 给出条件 hit 概率 `h>=r_+/2`，且 `delta_L=E_Q E_xi h`。

## 2. Near cores 的原始成本与 far cores 的精确 padding 比较

令 `d_alpha` 为两 cores 在原图中的距离；已经合并时置零。固定记录后预先选一条最短原图路径。条件于完整 parities，其每条边的 union occupation 概率至少为 `p`，magnitudes 按边独立。因此

\[
E_\xi h(\alpha,\xi)\ge p^{d_\alpha},\qquad
Q_L\{d_\alpha\le r\}\le p^{-r}\delta_L.
\tag{P19.1}
\]

该证明包括未查询路径边，保留剩余 parities 的平均。P18 的原始宏观端点事件 `E_L` 在同一 regular class 上有概率至少 `p0`，于是

\[
Q_L(E_L,\ d_\alpha\ge3)\ge p_0-p^{-2}\delta_L.
\tag{P19.2}
\]

当 `d_alpha>=3`，两侧一层邻域不交，padding 不会合核。把 core 内仍有残余 incident edge 的顶点，以及能通过 queried double-even anchor edge 贴到该 core、且仍有残余 incident edge 的外邻点，组成确定的 `D_minus(alpha),D_plus(alpha)`。这些是该 parity 记录全部可能的 active ports，尚未读取 padding。

孤立自旋对跨端口预测没有信息；保留它们只会增加目标方差。除去它们后，给每个外邻点选择独立 anchor padding，对已在 core 中的点加独立人工 thinning 作为试验系数，得到

\[
\boxed{
p^2r_+(H_\alpha;D_-,D_+)
\le E_\xi r_+(H_\alpha;T_-,T_+)
\le r_+(H_\alpha;D_-,D_+).
}
\tag{P19.3}
\]

下界的 Cauchy–Schwarz 同时保留随机 cross numerator 与两个 variance denominators，故因子为 `p^2`。非负系数使各方差至少等于其 diagonal contribution。这个双向比较只针对 `r_+`；它给较大的 `eta_lin`、`eta_pred` 下界，没有声称对任意 nonlinear observation thinning 也有相同的双向比较。

令 `R_alpha=r_+(H_alpha;D_minus,D_plus)` 于 far branch，其他记录置零。原始概率下

\[
\boxed{
\delta_L\ge p^2 Q_L\{d_\alpha\le2\}
+\frac{p^2}{2}E_{Q_L}[\mathbf1_{\{d_\alpha\ge3\}}R_\alpha].
}
\tag{P19.4}
\]

独立 queried padding 已从这一正系数相关充分条件中消除。**`E_Q R_alpha` 的正下界仍未证明。** 该统计保留实际残图，是原始 NS port 目标的另一个充分下界接口；它不是 P18 特定 full-kernel minimizing weights 所定义的 `B_L` 的等价式。

## 3. Padding 本身不会制造缺失的空间容量

对原始未删 critical covariance 定义非负系数容量，空集容量取零。GKS 沿每条原图 anchor edge 给

\[
G(z,z')\ge t^2G(\pi z,\pi z'),\qquad
\operatorname{Cap}_G(S)
\le\operatorname{Cap}_G(\mathcal N_1(S))
\le t^{-2}\operatorname{Cap}_G(S).
\tag{P19.5}
\]

这是把正系数推送到原 core 后的能量比较。因每个 unjoined port 位于所属 core 的一层邻域，P18 的正 `B_L` 要求两个略放大的窗口中，exposed cores 本身以正概率具有足够大的 scaled capacity；随后仍须支付同一记录的 residual cross loss。锚边在实际 `H_alpha` 中已经被删去，所以这里的容量比较不能直接换用 `G_H`。

对 P18 的直线 parity 记录，这个结论把 scaled-capacity 衰减推广到它的所有 padding outcomes。该 parity 记录仍十分稀少，故没有得到整个原始平均趋零。

## 4. 原始宏观端点法的局部降耦合恒等式

固定四个原始端点窗口 `A_i`，设 `w_i=w_L 1_Ai`、`C_ij(q)=<M_wi M_wj>_q`。条件事件 `E_*` 只规定四个 ordered marks 各在相应窗口。其原始概率为

\[
Q_q(E_*)=C_{12}(q)C_{34}(q)/V_q^2.
\]

先在有限自由图，令 `Z_q` 为 even high-temperature parity polynomial。对同一个合法停止记录，取逐边 `s<=t`，并定义

\[
\Lambda_{s,t}(\alpha)
=\prod_{e\in F_\alpha}(s_e/t_e)^{\eta_1(e)+\eta_2(e)},
\qquad
\rho_{s,t}(\alpha)
=\frac{Z_s(H_\alpha)/Z_s(G)}{Z_t(H_\alpha)/Z_t(G)}.
\]

NS6 的原始 source cancellation 给出精确等式

\[
\boxed{
E_{Q_t}[\Lambda_{s,t}\rho_{s,t}^2\mid E_*]
=\frac{C_{12}(s)C_{34}(s)}{C_{12}(t)C_{34}(t)}
=:\mathcal R_{E_*}(s,t).
}
\tag{P19.6}
\]

这里两个 partition quotients 使用同一个实际 `H_alpha`。其方向由 genuine vacuum parity occupancy 给出：删边后 `pi_H(e)<=pi_G(e)`，故 `rho>=1`。只在确定有限边集 `B` 上降耦合时，还一致有

\[
1\le\rho\le\prod_{e\in B}\frac{1+t_e}{1+s_e}.
\tag{P19.7}
\]

在无限临界应用中，只允许每个固定 `L` 的确定有限 `B` 与有限扰动参数。改变后的 spin law 由严格正、有界的局部 Gibbs density 构造；quotient 由有限扰动的 local spin expectation 定义。P19.7 支付记录平均的通过，不需要未证的 growing-core uniform integrability，也不涉及整个无限晶格的 homogeneous 降温。

## 5. 活动低尾、局部 score 与仍缺少的转换

固定 `a_e>=0`、其有限支撑及 `u>=0`，在读取记录前置 `s_e=t_e exp(-u a_e)`。定义

\[
N_a(\alpha)=\sum_{e\in F_\alpha}a_e[\eta_1(e)+\eta_2(e)].
\]

双 odd 边计两次，double-zero queried padding 不计入。由 P19.6–7，

\[
E_{Q_t}[e^{-uN_a}\mid E_*]\le\mathcal R_{E_*}(s,t),\qquad
Q_t(N_a\le q\mid E_*)
\le\min\{1,e^{uq}\mathcal R_{E_*}(s,t)\}.
\tag{P19.8}
\]

微分恒等式可先在有限图证明，再以有界记录和有限边 spin covariance 通过真正外盒极限：

\[
E_{Q_t}[N_a\mid E_*]
=\mathcal D_a\log(C_{12}C_{34})
+2E_{Q_t}\!\left[
\sum_ea_e(\pi_t^G(e)-\pi_t^{H_\alpha}(e))\mid E_*\right],
\quad \mathcal D_a=\sum_e a_e t_e\partial_{t_e}.
\tag{P19.9}
\]

两项均非负。Gibbs derivative 的实际因子为 `t_e/(1-t_e^2)`，不能把 parity occupancy 换成 bond spin correlation。全 source tuples 的版本把第一项变成 `2 D_a log V_t`。

若 `a_e=1_{e subset U}` 只取确定窗口内部边，degree-six counting 给 `N_U<=6|A_alpha cap U|`，其中 `A_alpha` 是两色 exposed union，保留全部物理单点。因此

\[
Q_t(|A_\alpha\cap U|\le q\mid E_*)
\le\min\{1,e^{6uq}\mathcal R_{E_*}(s,t)\}.
\tag{P19.10}
\]

这给一个可尝试估计的确定 thermal-ratio 右端。它尚未把活动分别归给两个物理 cores，也没有控制 normalized positive weights 的空间 G-energy。`rho` 的 partition retention 也不等于 P18 的 covariance retention。

若对完整 `(alpha,xi)` 记录作降耦合，其密度比还包含实际 Bernoulli padding likelihood。该因子只在对不依赖 padding 的统计作边缘化时积分为一；对依赖真实 ports 的容量、预测或 retention 不能直接删除。本批 AB 比较按自己的原始 padding 证明处理这一点。

热倾斜及 complement/full ratio 的基本机制已见 own SH3/SH5 及所引 defect-unit 成果。本批新增组合保留 NS 原始 pair-pair 法、宏观二点乘积 normalizer、实际 queried-edge remainder 及严格局部 critical passage；没有将旧 collision-deficit 法当作原始法。

## 6. 合法记录操作的成本也已具体化

对同一物理 source tuple、已经核实合法的两个 NS 输出，AB22–24 给

\[
\frac{Q(\alpha')}{Q(\alpha)}
=t^{N(\alpha')-N(\alpha)}
\left[\frac{Z_0(H_{\alpha'})}{Z_0(H_\alpha)}\right]^2,
\qquad
t^s(1+t)^{-2r}\le\frac{Q(\alpha')}{Q(\alpha)}
\le t^{-s}(1+t)^{2r},
\]

其中 `r=|F_alpha triangle F_alpha'|`、`|N(alpha')-N(alpha)|<=s`。它支付已合法输出间的有限能量成本。要由此生产 `R_alpha>=epsilon` 的正原始概率，还须构造合法操作，并控制输出数、preimage multiplicity 及总概率成本。停止后追加查询不合法；局部 parity 改动也可能改变远处后续查询。

相应双计数论证在极限可数合法记录空间直接使用 Tonelli。审阅已要求修正初稿中以 `R_n->R` 自动传递 `1_{R_n>=epsilon}` 的措辞，因为 threshold 可能有原子；最终论证不需要该阈值事件的外盒收敛。

## 7. 核验与当前接续位置

AB 主体由 `survey_334_335` 推导，`survey_332_333` 完整独立重构；AT 主体由 `survey_332_333` 推导，`survey_early_unit` 作完整非作者复核。根代理全文读取、独立重构两稿，并编写、运行独立有限校准。各审稿绑定各自最终正文，贡献及实际阅读范围分别列明。

有限校准[脚本](../checks/check_ns_parity_activity_tilt.py)直接枚举两色完整 parity fields，再重放真实固定-order NS 查询；概率不由 AT6 或 AT13 定义。独立 binary spin sums 给出 source normalizers 与 thermal score。3 个固定 fixtures 包含 1,056 个完整 parity/source 组合、1,008 个聚合停止记录，覆盖重复 marks、空 query、double-zero、double-odd、原始全源与四个不同 ordered marks；record likelihood、partition-ratio bounds、Laplace/low-tail 与 score 恒等式精确通过。完整[有理结果](../checks/ns-parity-activity-tilt-exact.json)保留每项值。这是有限归一化校准，不证明无限临界界或正容量。

来源记录分别见 [AB sources](../input/sources/ns-active-boundary-padding.json)与 [AT sources](../input/sources/ns-parity-activity-tilt.json)；结构结果及实际发布状态见[机器记录](ns-parity-frontier-2026-10-08.json)。P17/P18 原数学正文、原题与 peer 输入均保留其冻结身份。

当前主路线的下一项是 **原始 parity 法下、实际残图 active-pool 统计 `E_Q R_alpha` 的正下界**。可以从两侧空间容量及同一记录的 covariance retention 入手，也可尝试有合法性和概率成本控制的记录操作。AT 的 thermal ratio 是具体工具，其宏观正性转换尚缺。P18 的 `B_L` 仍为另一个充分接口，未被声称等价或已闭合。

唯一 challenger 仍是 unchanged-reference dense count entropy；ordinary-fold Gamma 与 native 接口保留原有未解状态。同一 regular class 的正结果仍需单独处理所要求的全尺度或全矩极限。**固定纯幂、唯一全场及全部混合矩、非高斯性、最终 OS 合取、完整 Möbius 共形层级：O1–O5 仍全部开放。**

## 8. 实际发布回执

数学内容已发布为 [`f1a30cb41a4dda9945b047010087b3696d4f88e7`](https://github.com/TheorySwampland/ising-model/commit/f1a30cb41a4dda9945b047010087b3696d4f88e7)。实际父提交为 `532f6e92a9197a357f37c54af9f87d57356d16a7`，父提交的真实 base tree 为 `6c6a82b34be7ba7f1b3f61c1205c71dceb15936d`，新 tree 为 `69f5050beb3c0c8136585f83eee59dc305afa21a`。`main` 的 non-forced、expected-head 更新实际成功。

逐项树比较验证：本 unit 内 15 个变更文件，其中 11 个新增、4 个导航/登记更新；993 个未改 own entries 与父树中全部 3,095 个 outside-unit non-tree entries 的 SHA/type/mode 均保全，无删除。本批完成后 own 文件为 1,008。原题、P17/P18 数学正文和全部既有证明文件没有改写。70 份 current source records 中引用的 280 处 peer pins、181 个不同路径，均与本次实际父树匹配。

成功后重新读取 Git commit，核对实际 parent/tree；从该不可变内容提交逐字回读全部 15 个变更文件，每份均与已审阅 payload 相同。最后一次内容读回观察时间为 `2026-10-08 10:55:48 UTC`，当时 main 为 `f1a30cb41a4dda9945b047010087b3696d4f88e7`。这些读回结论绑定上述固定内容提交，不依赖后续 main 是否再推进。

原始[内容清单](../input/peer-audits/p19-content-manifest.json)及[独立整合范围审查](../input/peer-audits/p19-integration-scope-review.md.txt)按精确原始字节归档。独立审查绑定提交前的十五文件 payload、来源树和实际已物化的外部 snapshot bytes；完整实际远端父树的保全及 ref/readback 行为由根代理另行观察，未归给该审查者。这个后续回执补入操作证据，不改数学正文、数学审稿、sources 或 claims。

内容批次结构检查实际通过：1,008 files、2,338 local links、464 blob pins、469 dependency paths、160 claims、70 current records，以及 13 个登记负控制。增加两个回执附件后的独立结构结果见[机器回执](ns-parity-frontier-2026-10-08.json)。这些检查处理链接、字节、依赖及登记；AB 与 AT 的数学结论仍按所列假设、证明及独立重构判断。原始 O1–O5 全部开放。
