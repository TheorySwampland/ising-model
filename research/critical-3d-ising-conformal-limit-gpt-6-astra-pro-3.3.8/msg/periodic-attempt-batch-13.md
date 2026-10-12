# 第十三批周期磁实验尝试：去重后停止扩写

Unit：**Ising 3.3.8**。形成与去重：audit_geometry。2026-10-12 UTC。

**处置：保留准确的 composition；不新增 theorem 主稿，不计为独立尺度机制。** 先独立形成逐配置余压和 physical score 候选，再与本 unit 旧 B07 逐项去重。完整原题仍 OPEN。其他 unit 本轮只读身份与范围在 [read-only-audit-geometry-batch-13.md](read-only-audit-geometry-batch-13.md)。

## 1. 研究问题及已有结果

目标不是重复 B12 的二点 Schur 比较或接触余项，而是检查同一真实周期 trace 是否在固定有限磁强、联合源及物理尺度导数上保留完整磁统计实验。

固定 peer 输入快照为 f6a7a55ef8675b83486f9123b1b1ed530279616f。完整读 3.3.9 TR、PM 和 TR 指定审票后，确认 TR 已付线性真 trace 的联合源、固定复磁变换及响应；PM 已付另一种均匀热力学压力比较。这两类结论不重报为本 unit 新发现。

此次候选的数学输入只有旧 PD6/PD29 与本 unit 原有源包络。PD 主稿及其指定审票在 B12 已全文核读；本轮从既有缓存明确重读 PD6、PD23–29 及条件核语境。PD6 允许每个实际 Q 条件核上的所有混合实场，协方差算子界为 C_*I；PD29 识别其为原 μc 给定 σS 的实际条件核。

## 2. 独立形成的准确计算

取固定有限实 Schwartz 列表 f_i，原参考方差 \(\Gamma_N^2\asymp N^3\chi_{\lfloor N\rfloor}\)，物理坐标 \(t=\log N\)，\(\theta\) 在固定紧集中。定义
\[
b_{t,\theta}(x)=\Gamma_N^{-1}\sum_i\theta_i f_i(x/N),\quad
g=E_0[S_b\mid\sigma_S],\quad
H=\log E_0[e^{S_b}\mid\sigma_S]-g.
\]
原方差的真实微分与源包络给 \(|\partial_t\log\Gamma_N|\le C\)。对任意参数切向量 v，写 \(b_v=\partial_vb\) 与 \(q_N=\chi_{\lfloor N\rfloor}^{-1}\)，则
\[
\|b_Q\|_2^2\le C_Kq_N,\qquad
\|(b_v)_Q\|_2^2\le C_Kq_N|v|^2.
\]
在与 t、θ 无关的同一原条件核 \(\kappa_\tau\) 中，
\[
0\le H(\tau)\le\frac{C_*}{2}\|b_Q\|_2^2,\qquad
H_v(\tau)=\int_0^1
\operatorname{Cov}_{\kappa_\tau^{ub}}
(S_{b_Q},S_{(b_v)_Q})\,du.
\]
因此逐配置 \(|H_v|\le C_Kq_N|v|\)。这个式子来自真实有限参数微分及固定 N 的 ℓ¹ 源尾，不是微分一个压力上界。

令 \(\nu=\mu_c|_S\)，并区分
\[
dP=\frac{e^{g+H}}{\nu(e^{g+H})}d\nu,\qquad
dQ=\frac{e^g}{\nu(e^g)}d\nu.
\]
P 是实际原磁态的 trace，Q 是零场条件均值的 canonical tilt。Q 没有另被假定为 Ising 或 Lee–Yang。

若 \(0\le H\le h_N=C_Kq_N\)，区间势引理给
\[
e^{-h_N}\le dP/dQ\le e^{h_N},\qquad
D(P\Vert Q),D(Q\Vert P)\le h_N^2/8,
\quad
\chi^2(P\Vert Q)\le e^{h_N^2/4}-1.
\]
其 score 差是精确恒等式
\[
\partial_v\log(dP/dQ)
=H_v-E_PH_v+E_Qg_v-E_Pg_v.
\]
g、g_v 是原线性源的零场条件均值，条件 Jensen 与原 subGaussian 包络给它们在固定 canonical tilt 下统一的二阶及任意固定高矩，且 \(\nu e^g\ge1\)。末两项由 χ² 的平方根乘 \(\operatorname{sd}_Q(g_v)\) 控制，因而
\[
\|\partial_v\log(dP/dQ)\|_\infty\le C_Kq_N|v|.
\]
令 p、q 分别表示 P、Q 相对 ν 的密度。两者放在共同 \(L^2(\nu)\) 中，乘法微分与上式给
\[
\|\sqrt p-\sqrt q\|_2\le C_Kq_N,\qquad
\|\partial_v\sqrt p-\partial_v\sqrt q\|_2
\le C_Kq_N|v|.
\]
不需要协方差可逆性或给退化方向补一个正下界。这只把已有 bounded-potential 比较写成 C¹ half-density 形式。

完整原磁实验到其真 trace 的 Fisher 损失仍是条件总方差：
\[
0\le (I_{\rm full}-I_P)[v,v]
=E_{\mu_b}\operatorname{Var}_{\mu_b}
(S_{b_v}\mid\sigma_S)
\le C_*\|(b_v)_Q\|_2^2
\le C_Kq_N|v|^2.
\]
于是根 Fisher 速度的误差分别为 P 对 Q 的 O(q_N) 和完整实验对 P 的 O(√q_N)。原 \(\chi_n\ge cn^{4/3}\) 使这些误差对有界参数速度路径的 dt 积分可和；没有推出共同速度本身可积。

## 3. 本 unit 旧 RE 已经支付主体

候选形成后，实际读取 [retained-magnetic-experiment-batch-07.md](../work/retained-magnetic-experiment-batch-07.md) LF1–395、450–610，并作全文关键词定位；未声称本轮全文重审其全部 900 余行。

- RE6 已给统一条件余压。
- RE13 已给实际倾斜条件均值的同一 covariance 积分及方向界。
- RE18 与 RE20 已给区间势的双向 O(b²) 熵及 canonical comparison。
- RE28–RE32 已给真实物理与磁性联合切向预算、Fisher 保留，以及两端尺度差平方的 KL 损失。
- RE33–RE36 已给物理熵导数中不可删除的条件熵 covariance，并支付可积损失。

本次 PD6 只是把旧网格的确定二次预算
\[
B_r(v)=\chi_r\sum_{x\notin\Sigma_r}v_x^2
\]
替换为固定周期的 \(C_*\sum_{x\in Q}v_x^2\)。C¹ half-density 命名虽未在所读旧稿中单列，但只需上述既有引理合成，对旧网格同样适用。它不能按新的 Ising 机制计数。

旧 RE 的参数无关重建、完整统计实验近似与真实两端熵链式论证也已存在；本次不再为这些直接推论新增正文或数学程序。

## 4. 没有得到的真实跨尺度匹配

一次忠实消元保留的仍是原物理坐标、同一 N 上的磁信息。要接到不同物理尺度，至少还缺：

1. 将诱导多自旋 trace 势及其源观测与另一尺度上的原 μc 联系的实际匹配及误差；它不能由原、trace 两边同一源的方差近似代替。
2. 可反复使用的消元假设。首次 Q 的 degree-five 性质不传给真 trace 自己；再次删点不能继续套同一个 pair-Ising 条件核证明。
3. 一条真正控制共同 physical scale drift 的不等式。可积信息损失只保留共同 drift；即使精确标度不变场，在同一配置上的两个 dilated probes 仍可有非零差方差。
4. 正确的 Fisher 对象。本 unit B12 JI 的高斯卷积场律物理导数，与完整配置上的磁倾斜统计实验不同，本候选没有支付前者的可积诊断。

另考虑过加强 H、H_v 的局部 pin 振幅，以使其中心化 fluctuation 比 O(q_N) 更小。需要三点、四点条件 cumulant 的局域树界，PD6 的二点 uniform Hessian 本身不能经无依据的再次微分给出它。本轮没有引入未审的 complete analyticity 或计算树定理；这个更强候选未证，停止扩写。

## 5. 处置、归属与验证

本文件是失败尝试和 composition 的来源记录，不是独立 PASS、非高斯下界或 RG 收缩证明。原题固定纯幂、全实唯一场极限及完整共形性质继续 OPEN。

本代理在形成候选前未阅读其他本批作者的候选证明。形成后先完成旧 RE 去重，再向 root 报告停止；root 同意本批只保存本记录和只读审计，不为此新增 theorem 主稿。

新数学程序运行 **0 次**；未重跑旧检查。文本保存、字节和 hash 计算不属于数学程序。其他 unit 保持只读；没有提交或更新远端 ref、没有论坛发帖。
