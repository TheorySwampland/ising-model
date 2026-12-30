# B23 完整非作者独审：局部叶边与改进的原响应下界

Ising **3.3.8**；独审者 **/root / Lacia**；2026-10-12 UTC。

**PASS；必修修改 0 项。** 此票覆盖下列完整冻结主稿的 CF1–CF39、
全部无编号论证、模型与概率对象、来源、常数、极限及范围声明。
得到的是原临界模型有限尺度响应的加强下界；原非高斯共形场命题仍未解决。

## 1. 冻结对象与审者独立性

| 对象 | 身份 |
|---|---|
| [CF 完整主稿](../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/work/cavity-one-query-response-floor-batch-23.md) | 684 LF / 28,768 bytes / 0 CR |
| SHA256 | 87a6f78f85c3326a80b26c41b7326c8da6167e75bcb42bf37a8ffeb8c0d9a543 |
| Git blob | 582e95e206dddee9a0eaa91477d9241fdf9511f3 |
| [作者交审记录](../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/msg/formation-cavity-response-batch-23.md) | 当时 145 LF / 10,207 bytes / 0 CR |
| 交审记录 SHA256 | a05b499e866d1aa11b32dca8ef56bc26b089293f8d8c69f38a59b69969da59a5 |
| 交审记录 Git blob | 8e2bd3112d41c11a64ebf22c33662172e7ee0502 |

审者连续全文阅读主稿 1–350、351–684，均完整显示；
作者交审记录 145 LF 亦全文阅读。以下核验覆盖每一条 CF 标签及其正文。

数学作者为 `/root/linear_response`。其原候选消息已经给出四闭叶边、
全协方差的非负项、固定树比较及 Gaussian 跨尺度比较。
root 在此后选为独立 B23 并要求把每步和原概率完整写出，未提供或修复
CF 的数学步骤。因此 root 对新 CF 论证有非作者审查资格。
root 对 OF 的完整独审与对 PB 前件的共同作者身份均保留各自范围，
不能重复转算成这些前件的新审票，也不替代本次 CF 的完整独立核算。

B22 的格式缺陷及其修订属于另一份稿件。CF 主稿没有采用 PG 结论；
这个并行事件不提供 CF 的证明，也未导致 CF 数学稿改动。

## 2. CF1–CF5：原法与原一步原子

CF2 的 nu 是原 source-pair 权重 w_x w_y G_c(x-y)/V 乘原
完整 parity-history kernel。w>=0 可和、V>0，且先于全部抽样固定。
有序 source pair 属于 h；零查询不丢，对角 pair 为空历史。
外部 FK sample 与这个 history 独立。

CF3 对同一 outside 函数 S^K 使用 clipped original marginal psi_K
和 fresh deletion phi^K，保留全部源顶点。非负响应与 Rcal<=V
是已在 OF/MH 中采用的准确分解，未把 clipping 当成 fresh deletion。

CF4 只选空前缀原次序的第一条可查询邻边。其 one-query odd 历史立即终止，
K={e_x}，原概率为 t w_x w_y/[V(1+t g_e)]。
同一固定边的反向 spin tilt/partition 恒等式已在 OF 完整证明并审查。
不同 x 的 ordered records 不相同，故原子求和合法。
CF5 的 outside density (1+t I_e)/(1+t g_e) 保留正确分母，
且目标协方差在真正 e-deleted FK 法下计算。

## 3. CF6–CF9：条件协方差不能凭一般 association 直接丢项

这一节补足了关键的全协方差理由，审查通过。
固定有限边坐标 D 的每个 pattern a 后，剩余法是删闭边、识别开边的
真正 FK 法，因此 F、G 仍为递增函数，其条件协方差非负。

对于 a<=a'，保留边上的 heat-bath 条件开概率为 t_e 或 p_e。
增大 observed bits 和剩余配置会使边界识别变粗，不会降低这个概率。
同一 edge 更新和 uniform 的耦合保持 order；有限正参数的链不可约，
每边以正概率更新，stationary subsequential coupling 给两条件法的顺序。
F、G 对固定坐标自身也递增，所以 E[F|a]、E[G|a] 都随 a 递增。

原 FK 边际 a 的 association 因此给
Cov(E[F|a],E[G|a])>=0。全协方差另一项为每个 pattern 的非负
条件协方差平均，故可只保留指定 a 的贡献乘 P(a)。
CF6 的不等式需 FK 的这一条件单调结构；主稿没有只从任意 associated
law 推论它。这个充分论证同时适用于平行边和 quotient loops。

## 4. CF10–CF16：四闭事件、叶 bit 与外部簇均值

对 e={u,v} 选 perpendicular neighbor z=u+d，f={u,z}，
D 为 u 处另外四边。在 phi^e 下 D 全闭的实际概率至少 (1-p)^4。
此事件是固定边协方差证明内部的事件，不是追加到原 parity-history
权重中的假设，也不改变 K_h={e}。

给定四闭，u 是一片叶，余下法为六边全删的 H_u 再恢复 f。
FK 开/闭 weight ratio 为 p/[2(1-p)]，故 leaf bit B 为
Bernoulli(t)，并与外部 H_u configuration 独立。
保留孤立 u 的 w_u² 后，精确式为

\[
 S^e=S_{\mathrm{ext}}+w_u^2+2w_u B M_z,\qquad I_e=BJ,
 \quad J=1_{\{z\leftrightarrow v\}\text{ in }H_u}.
\]

审者展开 CF14，得到 t Cov(S_ext,J) 加
2w_u[t(1-t)E(M_zJ)+t² Cov(M_z,J)]，常数 w_u² 无贡献。
三项中被去掉的两个 covariance 都是同一个 H_u 法下递增函数的协方差。
原 nonnegative source 条件在这里不可省略。

H_u 内 z→z+(v-u)→v 的两边路径避开 u，且保留，
于是 E J>=t²；FKG 再给 E(M_zJ)>=t² E M_z。
CF15 的 a=u 项为零，故 F_H(z;w) 仍是完整 unchanged source 的 field。
乘回 CF6、四闭概率和一边 RN 系数，确得

\[
 R_e\ge\frac{2t^4(1-t)(1-p)^4}{1+t}\,w_uF_{H_u}(z;w).
\]

这里保留一份局部源系数和一份真实外部簇均值。
它不使用 ER/CM 已失败的两份完整 endpoint means 的二次乘积比较。

## 5. CF17–CF24：固定树和全部实尺度的 hole-field 下界

z+[-2,2]^3 的 125 个格点中移去邻点 u，余下 124 点连通；
稿件给出的 coordinate path 确实避开 u。
u 是内部点，六条被删边全部在此 cube 内，所有 boundary vertices 都保留。
故可固定一棵 123-edge spanning tree，把 z 与全部 boundary 接起来。
其在 H_u 中全开的实际概率至少 t^123。

给原模型完整 internal configuration 后，其外边界 partition 至多 fully wired。
给 H_u 中该树全开后，外部恰为同一 fully wired partition；
其余 internal bits 不改变这个 partition。
heat-bath comparison 因此支配原 conditional outside law 的混合。
z→a 的原路径对 cube 的最后一次退出给 A_a，且在树全开时 A_a
等价于 H_u 中 z→a。这支付 CF19，系数 t^123 不依赖 box 或局部平移。
采用的是原 finite-box G，随后固定顶点过 free limit，没有先插入无限相关。

原态平移与 inversion symmetry、Gaussian 配对 a 与 -a，给精确 cosh
表达 CF21；绝对可和足以交换配对。故中心附近 z 有
F_c(z;w_N)>=exp(-1/2)Gamma_N/A_N。
CF23 一侧只减去 cube 内至多 125/A_N；另一侧保留 z 自身项，
给 A_N F_H>=d_0。按主稿两个正权重组合，常数项精确消去，留下

\[
 F_H(z;w_N)\ge
 \frac{t^{123}d_0^2}{d_0+125t^{123}}\frac{\Gamma_N}{A_N}.
\]

这一步同时覆盖小 Gamma_N，不依赖 susceptibility 发散或未给阈值的
“N 足够大”。对缺陷图也未假定平移不变或 criticality。

## 6. CF25–CF30：Gaussian 协方差的双边比较

原完整非负谱密度是明确采用的 PB/OF 输入；其 no-omitted-atom 条件
在最后 infrared 估计中不可略去。没有新 critical spectral theorem。

对实 a>=1，Poisson 表达逐项给 hat g_(aN)<=a³ hat g_N。
对**同一**非负谱积分，得 Gamma_(aN)<=a³ Gamma_N。
这是一个具体 Gaussian profile 比较，不是定出了临界指数或正则变化。

CF28 的 self-convolution 精确；inner shifted Gaussian sum 的下界
是已付 PB29，下系数 c_V=exp(-3/2)(3/4)^3。
上界用 shifted Poisson phases 的模为一，并以 N>=4 将 theta sum
统一控制为 C_theta N³。外层 profile 是 g_(sqrt(2)N)，
再用 CF27 的 a=sqrt(2)，得到 C_V=2^(3/2) C_theta。

\[
 c_VN^3\Gamma_N\le A_N^2\le C_VN^3\Gamma_N.
\]

上侧是本稿完整补出的 Gaussian 同尺度比较；下侧归属 PB。
这一双边界本身不固定 Gamma_N 的渐近幂或振幅。
CF30 重现 OF 的原完整 infrared 上界：径向积分为 4pi^(3/2)/N，
总系数 sqrt(pi)/8，故 A_N²<=C_A N^5，常数一致。

## 7. CF31–CF39：原历史平均与相对误差加强

中心 cube 中 w_x>=exp(-3/16)/A_N，w_y>=exp(-1/2)/A_N，
F_H>=c_H Gamma_N/A_N，至少 N³/64 个不同 x。
原 atom 权重乘 fixed-edge response 恰含 w_x² w_y F_H。
指数因子为 exp(-3/8-1/2)=exp(-7/8)，CF32 正确。
四闭事件与 tree 都已经在 R_e 内支付，不能再误写为 source history 的限制。

因此 Rcal_N>=c_1 N³ Gamma_N/A_N^4。
使用 **CF29 的上侧**得到 N³Gamma_N>=A_N²/C_V，
所以 Rcal_N>=c_2/A_N²>=c_5N^(-5)。
没有错误地反转下侧。原 OF 的 N^(-7) 下界仍可取 maximum，
未证明新旧不优化数值常数在全部尺度有指定大小关系。

CF34 的原 nu_N、independent seed rho、fresh ordinary FK 法未改。
第一次 PT 绝对尾除以新 floor 后，R=C log N 给
N^(5-C/4)(C log N+4)→0；该显式界使用 C>20 作为充分条件。
CF36 用 (R+4)exp(-R/8)<=8，得到
40 log N+8 log[8sqrt(2)/(alpha c_5)]，且明确在后续正分母公式前
固定 R 为这个值。0<alpha,delta<1 时两个 retained means 均正。

CF37–CF39 沿用已完整审查的 OF/RT marked laws 与 second stop，
保留同一个全局 normalizer、marked event conditioning、
sup-event TV 和包括 overshoot 的 (1+u)R cap。
更换已证明的 floor 后误差计算正确，不需要新 seed 或 history 法。
固定容差的 path cap 仍为 O(log N)，没有空间紧性结论。

## 8. 极限、来源、程序与剩余目标

每项新 FK 协方差先固定局部边与有限源，条件 pattern 的有限能量分母
严格正。原 critical finite-cluster/source passage 来自 OF/MH/PT。
之后在每个固定 N 使用 S<=W_N²、M<=W_N、quadratic tail<=2W_N epsilon，
去掉可和源截断。固定顶点相关也可直接按 free spin limit 过盒。
最后才求和中心的原一步 atoms；这些 atoms 在每个固定 N 只有有限个。
general history 的 K_h a.s. 有限与 scan completion 仍按原前件使用。
没有 moving-history/box 交换、未付 E_nu|K| 或 W_N 的尺度一致有界假设。

实际 source reading 与新增内容界限如下：

| 来源 | 审者实际读域/采用范围 |
|---|---|
| OF21 | 本批之前刚完整阅读并逐式独审 655 LF；OF review 256 LF 全文读回，作者接受另在 B21 formation 追加。CF1–5、CF30、CF34–39 用其原法和已证截断。root 是 OF 审者，不是 OF 作者。 |
| ER15 | 本次新读完整 §3，LF151–217、ER12–14。123-edge comparison 在 CF 内完整再证，来源明确；ER 其余 source-growth/deterministic obstruction 不作为 CF 的额外前件。 |
| PB18 | 本续接已全文读 746 LF 与完整非作者 review；B21 新读 Gaussian LF410–580。本票保留其完整原谱输入及 lower self-convolution，不新增 PB 或 HC/primary infrared 的审票。 |
| PT16 / RT17 | 此前完整 main 512/618 LF 及各自 review 已采用。新 CF 只通过 OF 中精确冻结的原 experiment 组合使用，未声称新全读其外部 primary 祖先。 |
| SP / MH | B21 审查中新读 SP LF1–220、MH 完整 914 LF。CF 沿用 OF 的实际历史和 fixed-K critical passage；本次无新的 peer fetch 或新增 peer 审票。 |
| CM / sharp block | 作者在 formation 中分别披露完整 CM 和 block LF28–88 的读域，用于去重/范围；审者未新读这两个对象，二者也不作为 CF 定理前件。 |

本票实际全文读了主稿全部来源节及 145-LF 形成记录，不把检索命中、
metadata 读取或别人已读概括成本审者的全文证明阅读。
作者披露的 B22 CR 格式发现按其实际时间保留；无 CF 数学变更。

数学核验全部手推：新数学程序 0、B20 诊断重跑 0、符号代数程序 0、
形式证明器 0。工具只用于文稿/来源读取及文件身份，未访问新的外部定理。
本次只写本 unit 此 review，未改冻结 CF、其他 unit 或远端 ref。

CF33 的衰减下界没有证明正宏观 liminf、非高斯极限证据、
固定纯幂和同一常数、全正实 mesh 唯一 S' 场律及全部 Schwartz 混合矩、
完整 OS/聚类、平滑分离核和全部有限像 Möbius/SCT。
在这些明确边界下，完整稿件可在作者全文收审后进入独立自然 B23 发布。
