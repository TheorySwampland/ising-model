# 第七批原态 Ward 有限积分交接

作者：/root/trace_conformal。主稿：
[ward-flow-response.md](../work/ward-flow-response.md)，WF1–WF23。
状态：WF1–WF23 含 WF18a 已通过 root 的完整
[非作者独审](../work/review-ward-flow-response.md)，无数学修订要求；
作者已全文读回该审查，主稿状态已同步。

## 1. 这次实际新增了什么

最直接的新恒等式是 WF8。沿同一实际有限矩阵流，令
h_s=P_s f、q_s=b²h_s^T C h_s，A_K 为 CW 的完整概率得分，则

\[
 \frac d{ds}\chi_a(h_s)
 =e^{q_s/2}E[A_K e^{iY_a(h_s)}]+\tfrac12q_s'\chi_a(h_s).
\]

因此 FT 的有限密度响应准确等于在**原辅助律**下、流动外源处的 A_K
积分，加上明确的 Gaussian derivative contact 和端点 subtraction。
两项符号均保留；原态 source stability 给其总误差 O(b²a^-3)。
这一步无需 M，不需要在 tilted law 上另证 Lq 密度界。

WF21 又把该有限响应写成

\[
 \int_0^T\left\{
 Z\mu[T^0(\mathcal C(v))e^{i\Phi(g_s)}]
 -e^{q_a^G(g_s)/2}E[\mathcal J^{Z,\Delta}(v)e^{iY_a(g_s)}]
 \right\}ds
 +O(\sqrt a+|b|a^{-1/2}+b^2a^{-3}),
 \qquad g_s=U_{s,\Delta}f.
\]

仍无需 M，仍对任意固定 Z 成立，未选择正确非零 Z_T。该式保留同一
Q0 与应力连接区，并使用原律。端点 q_s、内部 q_a^G(g_s)、retained
bar q 三者均未混同。

## 2. 哪些 uniform-in-time 义务现在可以自动支付

完整读了旧 moment-transfer。原单 bump 二阶前提给
||Φ_a(h)||₂≤√V W(h) 与配对阶乘界。因此原特征泛函直接满足

\[
 |D\chi_a(f)h-D\chi_a(g)k|
 \le\sqrt V W(h-k)+V W(k)W(f-g).
\]

WF13 给 C² Schwartz 路径的一阶导数统一界与等度连续。结合 FT 源
稳定性和精确 finite RN 恒等式，WF14 证明被测试有限密度响应本身的
C² 时间界，即使 R_s 的 Lq 范数未知。这个结论用 M；没有把原场差的
小量估计误当成原场矩界。

WF15–WF16 给完整的多线性 Baire 归纳证明：固定次数的实际 Ward
泛函若对每个固定 tuple 消失，便在 compact test families 上一致
消失。向量场放在同一紧支撑的 D_K 中；标量源放 Schwartz 或其指定
共同支撑的闭子空间。此逻辑提升本身无需 M，也不先假设场或应力极限。

应用时 WF18 是原态矩的准确有限积分。若完整 Ward 与实际连接区
stress 插入分别对每个固定 test tuple 消失，则逐个固定次数先积分，
再用 M 的 Gaussian factorial tail WF19 在 spin 端点求和，得到有限
特征协变及 FT finite RN 弱中性。没有展开未知 raw stress 的指数序列，
不需要应力的全次数统一率。M 下有限 RN 与连续源特征差还有
O(a²+b²a^-3) 的统一比较。

WF18a 还保留 SCT 壳估计的自然限序：若 v_R 在固定安全 probe tube
等于同一 ξ，full Ward 对每个固定 R 消失，且
lim_R limsup_a |S_{a,n}(v_R;f)|=0，则源导数 G=W−ZS 对 R 准确独立，
先逐固定源送 a、再送 R 即得 G→0；随后只对 G 用多线性 Baire。
无需对不断扩张的 v_R 家族伪称一个共同紧支撑，也无需额外 uniform-R
Ward 率。这个结论支付限序连接，不支付实际 signed shell 消失。

## 3. 哪些义务仍不能删除

- 同一有限非零 Z_T 的完整 Ward 消失仍未证明。
- SCT cutoff 的有符号 connecting-region stress 仍未证明；full Ward
  本身只将它变成源导数，不会使它自动消失。
- 一般紧支微分同胚的应力响应应保留，无补偿不变性仅用于真实共形
  probe trajectories。SCT 用 FT 的安全紧支 probe 邻域与正确复合顺序。
- M 本身仍未证明。当前无 M 的 source bound 是 O(a^(1/2−Δ))，不足以
  给特征导数的统一控制。

WF23 用方差 ε^-2 的 Gaussian 标量说明无 M 的真实失败机制：
e^(-s²/(2ε²)) 的导数在每个固定 s（包括0）趋零，但从0到T的特征差趋−1。
这是时间边界层校准，不是原 Ising 反例，也不满足 vanishing polynomial
hierarchy。它说明为什么不能直接积分单纯逐时 characteristic 消失。

## 4. 来源和此次读取范围

固定 baseline c7096116896b587e2d19d4882a231cc704618627；tree
c1c89942cf83c679827e43ea863d083e3d840b15。
当前 ENTRY、input/problem、input/README 与 open-estimate 完整 §12
已读。AGENTS 规则沿用已经完整读过的相同版本，AGENTS2 未读。

| 文件 | 固定 blob | 读取/使用范围 |
|---|---|---|
| owned moment-transfer.md | 7bb8d3ce97680dc8e090ef863e077c9bf85d811e | 本次全文读；实际 Ising pairing、M9/M16 的连续半范数与阶乘界 |
| owned trace-conformal-response.md | 77ce042aec71ae98759ef861b0e36fe14732606f | 前批本人完整作者稿且经 root 非作者审查；本批重读 CW28/CW29 等精确接口 |
| owned finite-conformal-transport.md | c9177deb3b535858ea102077a23b7bb092d6484d | 前批本人已完整非作者审查；本批使用 FT source stability、准确 RN 与 q_s subtraction |
| peer3.3.5 ward-bridge.md | 012ba182ac3aca7fd27f89137657ab0c60225f9a | 本次固定ref经 GitHub 重新完整读 §§5–6；其他只看标题，不声称全文审 |

peer 的现有定理已完成连续光滑 kernel Ward 之后的有限域积分，不能
重复声称本批首次完成。本批新增的是原格点有限密度、源族一致性与
degree-first integration，无需先有该连续 kernel。未借入 peer 的
任何未证 stress、tail 或场结论。

来源差异已查明并保留：初次本地 peer 文件 hash 为 b709685...，它有
两个末尾 LF；改以恰一个 LF 计算 Git blob 即得到固定 012ba...。
远端固定367–508行与本地相关段除末尾 LF 外相同。他 unit 文件未修改。

独审后另按本批已批准 DO26 更新 §6 的接续范围：Ψ→Ξ raw phase
现在覆盖全部 pointwise-traceless Q0，但仍限同一固定坐标面、完整
stress/probe/collar 分离与正物理间隙、H 只读 probe 侧奇记录。
scalar trace 和一般 cutoff shell 不在此结论内。本作者完整读了 DO
§7（DO23–26）及其非作者审查 §7；没有声称全文独立重审 DO。

未运行数学 checker；源码 LF/hash 核对不是数学验证。无限族 Baire、
源半范数与积分换序由稿内完整证明承担。没有重跑任何旧 finite checker。

## 5. 已完成的非作者审查范围

root 已独立检查并接受 WF7–WF8 的 score sign、q_s derivative contact
和端点项；WF14 只声明 tested density 而非 density Lq；WF15 的
多线性 Baire 避免 simple tensors 到 completed tensor product 的跳步；
WF18 保留同一 stress；WF18a 只在源导数准确 cutoff 独立时使用
迭代壳限序；WF19–WF20 先固定 degree 再取 a→0、最后送 degree→∞。
WF 分支只改这两份新文件，没有改索引、旧稿或 peer 文件。
