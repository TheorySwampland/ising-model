# 第十九批：原容量的双包络改进与晚期微观信息

2026-10-08 UTC。Unit：Ising 3.3.5。本批接续已发布第十八批 d6e49bf6cbf0a49368a5a4377ae7918d8b62261c。原始“三维临界 Ising 模型的非高斯共形全标度极限”仍未解决。

## 1. 本批结论及其准确强度

本批继续原三维最近邻、零场、临界自由态与原完整 Gaussian 源。没有改取容易模型，也没有把原生 odd current 记录换成加 vacuum 后的完整分量。

第一项进展是对原 native 容量及 Binder 下界的实际定量改善。记
\[
 w_R(i)=e^{-|i|_2^2/(2R^2)},\qquad
 X_R=\sum_iw_R(i)\sigma_i,\qquad
 V_R=EX_R^2,\qquad F_i=E[X_R\sigma_i],\qquad
 \lambda_R=F_0=\sum_iw_R(i)G(i),
\]
\[
 \delta_R=\frac{3V_R^2-EX_R^4}{2V_R^2},\qquad
 a_R=\lambda_R/R^{3/2},\qquad \rho_R=\lambda_R/R^2 .
 \tag{B19.1}
\]
在已经采用的同一个 SQ 列表上，
\[
 \boxed{\qquad
 \delta_R\ge
 \frac{c\,\lambda_R}
 {R^2[1+\log(1+\lambda_R/R^{3/2})]} .
 \qquad}
 \tag{B19.2}
\]
该式不假设 δ_R→0、两侧纯幂或 regular variation。它保留旧 cR^{-1/2} floor，并改善对真实 a_R 的依赖；不是固定正幅度结论。

同一方法对原 complete sourced-plus-vacuum 分量 C 给
\[
 \boxed{\qquad
 P_{\cal Q_R}\left\{\operatorname{Cap}_R^F(C\cap B_R)
 \ge\frac{c}{1+\log_+(R^4/\lambda_R^2)}\right\}\ge p>0 .
 \qquad}
 \tag{B19.3}
\]
这里是原 Ising covariance 与原目标势构成的实际磁化预测容量；完整定义及空集约定见 [IB](../work/mixed-envelope-capacity-bounds.md)。它改善上一批 RC 同试测度的 c/log R 下界，但仍属于 C 的原 law，不能移作 S 的下界。

第二项进展是直接在原临界三维 native 实验中，把微观信息与磁化方向的信息区分到晚期时间尾。取原单条 sourced current 的 odd 标记分量 S，保留有限窗口 A_R=S∩B_{b_0R}，其中 b₀>1 是固定常数；U 是与新自旋和噪声独立的原 current 记录。观察所有坐标
\[
 Y_i(t)=\sqrt{q_i}\,\sigma_i t+B_i(t),\qquad
 q_i=w_R(i)/\lambda_R .
 \tag{B19.4}
\]
令 𝒢_t 为 U 与全部观测路径生成的 filtration，𝒦_t^A 另加入 σ_{A_R}。NE 主稿把独立的 U 另写在条件中；这里免费并入 𝒢_t，原自旋的 conditional means/covariances 完全相同。在同一 SQ、无需小缺陷假设的情况下，原实验满足
\[
 \int_{\lambda_R}^{\infty}
 E\sum_iq_i\left|
 E(\sigma_i\mid{\cal K}_t^A)-E(\sigma_i\mid{\cal G}_t)
 \right|^2dt
 =2H(\sigma_{A_R}\mid{\cal G}_{\lambda_R})
 \ge cR .
 \tag{B19.5}
\]
另一方面，F_R=X_R/√V_R 的 covariance 差满足
\[
 \int_{\lambda_R}^{\infty}E\sum_iq_i
 \left|\operatorname{Cov}(F_R,\sigma_i\mid{\cal K}_t^A)
       -\operatorname{Cov}(F_R,\sigma_i\mid{\cal G}_t)\right|^2dt
 \le\frac{4K_0}{\lambda_R}\longrightarrow0,
 \tag{B19.6}
\]
并且后验过程的晚尾有
\[
 E\sup_{t\ge\lambda_R}
 |E(F_R\mid{\cal K}_t^A)-E(F_R\mid{\cal G}_t)|^2
 \le\frac{36K_0}{\lambda_R}\longrightarrow0 .
 \tag{B19.7}
\]
K₀ 是原 Gaussian 源的固定线性 MMSE 常数。A_R 既未重新加权也未改成别的源 law。完整条件熵、过滤和 infinite-coordinate passage 见 [NE](../work/native-late-entropy-source-separation.md)。

两篇完整证明与正式复核分别见 [IB / 独审](../work/review-mixed-envelope-capacity-bounds.md)、[NE / 独审](../work/review-native-late-entropy-source-separation.md)。本报告另有 [完整范围复核](../work/review-batch-19.md)；实际审查身份与来源统一记录于 [batch19-source.json](../input/batch19-source.json)。

## 2. 双包络如何改善现有容量机制

既有 SQ 给 c≤a_R≤C√R，以及局部上界
\[
 G(z)\le C a_R(1+|z|_\infty)^{-3/2}.
\]
原临界红外界还给 G(z)≤C/(1+|z|∞)。关键是按每个距离取二者较小值，再求和。

原 native 路径容量机制由 3.3.2 NP 建立，3.3.4 PC 已把它接到同 SQ 的原 Gaussian 源、固定正概率端点分离事件和径向截面路径。这个机制不是本批新创。PC 的原分母是
\[
 \min\{\log(2+R),\ 1+a_R^{2/3}\}.
\]
本批对截面路径的一维距离标签直接估计
\[
 1+\sum_{j\le cR}\min\{C/j,\ Ca_Rj^{-3/2}\}
 \le C[1+\log(1+a_R)] .
 \tag{B19.8}
\]
在 j 约为 a_R² 的地方分开即可：近段付红外调和和，远段付可求和的 j^{-3/2} 尾。对角项与 a_R 处于固定小范围的情形均保留。这一分母进入原有限图 native capacity inequality，再按固定 R 的 free outer-box 限序传递成 B19.2。

完整 C 的同试测度则支付三维 G² 和。上一批 RC 的精确原能量预算为
\[
 {\mathfrak B}_R=\frac2{\lambda_R^2}
       \sum_{i,j\in B_R}w_R(i)w_R(j)G(i-j)^2.
\]
壳计数后同一转折点给
\[
 {\mathfrak B}_R
 \le \frac C{a_R^2}\sum_{r=0}^{2R}
               \min\{1,a_R^2/(1+r)\}
 \le C[1+\log_+(R/a_R^2)] .
 \tag{B19.9}
\]
再与 RC 的原正质量事件联合，得到 B19.3。短距离和长距离在两种求和中承担不同成本，不代表这两种随机分量可以互换。

3.3.4 SR 已有两次访问 sandwich。将它接入 RC 的同一 μ_i=q_i1_{i∈C∩B_R}，本批还明确得到
\[
 \frac12{\mathfrak B}_R
 \le E_{\cal Q_R}\sum_{i,j}\mu_i\mu_j
                \frac{V_RG(i-j)}{F_iF_j}
 \le{\mathfrak B}_R .
 \tag{B19.10}
\]
因此该试测度的真实平均能量与 bubble 只差二倍。若真实 bubble 发散，单独更精确调整旧 two-visit 上界的系数不能把它消去。这里既没有证明真实 bubble 必然发散，也没有对所有根据 current 记录自适应选择的试测度给上界。

所有这些结论使用 [IB 主稿](../work/mixed-envelope-capacity-bounds.md) 中明确列出的 PC、NP、RC、SR 来源、原 law、重复标记及固定尺度顺序。各 unit 按这些实际证明与前提采用，地位平等。

## 3. 原三维晚尾为什么仍有很多微观信息

原端点分离事件及径向路径给 E|A_R|≥cR；这部分直接采用 PC 的既有路径结论。新的步骤是在 t=λ_R 时，对 A_R 中每一个自旋支付一个确定的剩余条件熵。

在给定其他全部自旋后，原最近邻 Gibbs 条件场至多为 6β_c。全部 Gaussian 观测路径对这个自旋的剩余信息只通过该坐标的终值进入。在原生成样本上，新增场为
\[
 \sqrt{q_i}Y_i(\lambda_R)
 =\lambda_Rq_i\sigma_i+\sqrt{q_i}B_i(\lambda_R).
\]
由于 λ_Rq_i=w_R(i)≤1，且噪声方差同样至多一，事件“该噪声绝对值不超过一”有统一正概率。其上总场绝对值不超过 6β_c+2，所以二元条件熵有统一正下界。对有限 A_R 作熵链式展开，再进一步条件于其余自旋，得到
\[
 H(\sigma_{A_R}\mid{\cal G}_{\lambda_R})
 \ge cE|A_R|\ge cR .
\]
该噪声事件与原 geometry 记录独立，故可以在原 law 下平均；没有依据看过的自旋挑选 A_R。

TI 的完整轨迹 entropy identity 对该有限 hard 记录给出 B19.5。磁化方向则有一个完全不同的尺度：全 Gaussian 观测的线性估计器的均方误差至多
\[
 \frac{\lambda_RW_R}{V_Rt}\le K_0/t.
\]
增加 hard 自旋只能降低条件均方误差。分别对两个 filtration 使用 Itô 平方变差和 Doob 尾，便得到 B19.6–7，无需假设它们的差是共同 filtration 下的鞅。

因此，原临界实验中微观信息的 λ_R 时间以后仍有线性增长尾量，而同一时间以后磁化方向的增益已至多 O(λ_R^{-1})。本结论无需 MF 的完整图校准，也无需把 P23/SH 的损失加权查询次数解释成 Gaussian 时间。它不排除早期时间存在正宏观增益，更没有否定原题非高斯性。

在同一 SQ 的额外 δ_R→0 分支上，已发表 NPG 给原 full-native 宏观过程与无权全积分趋零。NE 如需转到有限 A_R，只在其明确证明的 subrecord 过滤比较后使用；不能把逐个 t 的条件方差比较直接提升成期望内 supremum。本报告的无条件晚尾主结论不依赖该额外全轴推论。

## 4. 本批没有关闭的缺口

| 原题或近期证明门槛 | 本批后的准确状态 |
| --- | --- |
| 原 native 的实际源容量 | 已有同 SQ、固定正概率的显式门槛 λ_R/[R²(1+log(1+a_R))]；门槛仍可趋零 |
| 原 complete 分量的实际源容量 | 同试测度 bubble 区间缩短为 1+log₊(R⁴/λ_R²)；未证明其在原模型有界 |
| complete C 到 odd native S 的正下界转移 | 仍未证明；S⊂C 只给向上的容量单调性 |
| 由微观熵取得原宏观正见证 | 原模型晚尾已有反向量级分离；仍须另外证明早期或全过程的源对齐下界 |
| 任意坏尺度与同一 SQ 的缺陷保持选择 | 仍未证明，本批不改列表 |
| 固定 Δ、固定 c 的非零全实 mesh law | 仍未证明；已有子列与条件性 OS/矩/正则性结果不能替代它 |
| 严格非 Gaussian 极限幅度 | 仍未证明，改善后的 δ lower bound 还不足 |
| 所有 admissible 有限 Möbius 变换 | 应力/Ward、迹与 virial、碰撞及无穷远预算仍待支付 |

另一个来源边界在本批被明确保留：3.3.2 PH 的 λ_R/R^{3/2}→∞ 是对某一实际自然平面输出的 covariance-matched Gaussian χ² 收敛的必要条件。PH 主稿明确未决定 bulk δ_R→0 是否自动给这个增长。IB 不采用它，也不在本报告把两者连成已经证明的推论。

## 5. 只读核对、分工与提交边界

第十八批发布后，root 回读了其 commit、父节点、完整 435-file owned tree，以及报告、source、audit 三份原文，全部与冻结材料一致。第十九批基线因此是已核实的 d6e49…，本 unit 树为 8eded43abf746aeb45aece23b57a35160f67cb02。新工作仅在隔离副本的同一 Ising 3.3.5 目录新增。

peer_survey_b 于 2026-10-08 17:36:02 UTC 只读刷新 main：仍为 d6e49…；完整递归根树 4918 条记录，未截断，本 unit 树未变。该时点没有新增 peer 路径需要重合稿筛查。这是公开 ref/tree 的观测，不是旧后台终止证明，也没有据此恢复旧会话未发布内容。发布前仍须按最新父树再次核对并保留其他 unit。

IB 的 native 一维求和由 root 提出并成文，complete bubble 与同试测度 sandwich 诊断由 peer_survey_b 提出；两者共同署名。NE 的晚尾 conditional entropy 与 source-tail 定理由 concurrency_audit 发展并成文。非作者复核分别交由未参与相应证明的成员，明确属于内部、非盲复核，不是外部同行评审。

另一次 C→S 转移探索在具体失败处收束：给定两条 odd graphs 后，even decoration 虽有独立小参数，但可连接未经控制的大 odd 分量。已有逐记录反向比较的失败材料足够；本批没有再为重复失败另建反例稿，也没有把“尚未证明”写成不可能性定理。

本批没有运行数学程序。证明验证采用完整推导复核；文件身份、JSON 解析、链接和 Git tree 比较是资料完整性检查，不记为数学实验。没有发送外部 Forum、邮件或其他消息。

本报告不预先宣称当前批次已经发布。提交仅在完整本 unit 清单、五个获准导航文件和新增文件范围核对后，以最新 parent 的非强制 expected-parent 更新执行。实际 commit 与全文回读结果在成功后单独记录，原始问题未完成的状态不因提交而改变。
