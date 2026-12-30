# 固定0114906b：条件边界投影的完整来源核查

日期：2026-10-07 UTC。Unit：Ising 3.3.3。root 只读核查 peer Ising 3.3.2 在 [0114906b](https://github.com/TheorySwampland/ising-model/commit/0114906b853b3c24112d5ec7b465352d0a11ee36) 的新条件投影接口。它不是 FC 上界的前提。本记录不修改 peer，也不把其尚未证明的实际边界条件升级为定理。

## 固定对象与完整读取

| 文件 | 完整行数 | Git blob |
|---|---:|---|
| [conditional-boundary-projection-continuity.md](https://github.com/TheorySwampland/ising-model/blob/0114906b853b3c24112d5ec7b465352d0a11ee36/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/conditional-boundary-projection-continuity.md) | 264 | 6502f046c222f34dda3718408c8605705b318bc5 |
| [review-conditional-boundary-projection-continuity.md](https://github.com/TheorySwampland/ising-model/blob/0114906b853b3c24112d5ec7b465352d0a11ee36/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/review-conditional-boundary-projection-continuity.md) | 115 | 8194bd713f80324abc4cc8d76b283f2868547da2 |
| [review-conditional-boundary-projection-peer.md](https://github.com/TheorySwampland/ising-model/blob/0114906b853b3c24112d5ec7b465352d0a11ee36/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/review-conditional-boundary-projection-peer.md) | 176 | 38f6cfb57f98f9cbb134b83b75293793b50c2253 |

三份全部读取、重算 CP1–CP17，下载字节重算 blob 相符；没有发现尚需修复项。已发布稿纳入两份审查要求的 bounded-continuous decoder 限制，修复有效。该文的 BL、PS 输入正是本 unit 已完成完整作者／非作者工作并发表的对应版本；其公开 blob 在该文与本记录的机器清单一致。这次核查不重复认领原 DSS 或 CR 历史证明链。

## 精确判据与修复必要性

在变化概率空间上，若 (A_n,Z_n) 联合弱收敛，Z_n 对完整记录 F_n 可测，f 有界连续，写 m_n=E[f(A_n)|F_n]、m(Z)=E[f(A)|Z]。对每个固定 h∈C_b，

\[
\limsup_nE|m_n-h(Z_n)|^2
=\limsup_nE m_n^2-E m(Z)^2+\|h-m\|_{L^2(\mathrm{Law}Z)}^2.
\]

Polish 空间上的有界连续 L² 稠密性立即给自动下半连续方向，以及 CP6 反向后验能量不等式与固定连续解码逼近的等价。没有交换随 n 优化的解码器与弱极限。

CP7 必须使用有界连续 h_j。若只要求在极限 Law(Z) 下 L² 收敛，Z_n=1/n、Z=0、f=0、h_j=1_{R\{0}} 已经给反例。已发布文把连续类和共同 clipping 范围明确写入，因此这一问题已修复。

若有限尺度 A_n、D_n 在实际 F_n 下条件独立，只需 A 一侧在一个乘法生成类上满足 CP6。先以固定连续 h_j 代替 m_n，固定 j 取弱极限，再取 L² 逼近，最后单调类延伸，即给 A 与 D 在 Z 下条件独立。它是这个 Markov 传递的充分条件；条件独立本身不一定要求所有 A 信息都被保留，原文对此区分正确。

## 固定有限加噪坐标与真实缺口

固定维数 k 和 ε>0 后，对 Z_n^(k)+εη 的后验能量连续。分子 a_n 与密度 p_n 的 Gaussian 卷积局部一致收敛，p 在紧集有正下界，且 a_n²/p_n≤||f||∞²p_n 控制紧集外尾。这里没有全空间一致的分母下界，也没有允许 k 或 ε 在 n 之前变化。

于是原文的

\[
\lim_{k\to\infty}\lim_{\varepsilon\downarrow0}\limsup_n
\|E[f(A_n)|F_n]-E[f(A_n)|Z_n^{(k)}+\varepsilon\eta]\|_2^2=0
\]

在其兼容坐标、可测性与联合收敛前提下等价于 CP6。先固定 k 取 ε→0，再用递增坐标 martingale L² 收敛，全部顺序正确。

完整边界→原 sparse record→retained record→有限加噪坐标的三个投影增量两两正交。BL 只控制其中的原 record→retained 部分；它让同一个未证明的 CP6 在两种 sparse record 之间等价。两份随机后验在极限中相同，不保证这个共同后验只依赖声明的极限边界坐标。

PS 对正线性目标的同一个精确 score T_u 给

\[
\|M_B-E[X|T_u+\varepsilon\eta]\|_2^2
\le \frac{\alpha^2}{1+\alpha}\operatorname{Var}X+\varepsilon^2.
\]

由 EX T_u=ET_u²=q，使用 qY/(q+ε²) 试探及嵌套投影就得到该式。它是实际弱强度估计；α固定时误差不随尺度消失，α→0时整个目标后验能量本身≤αVarX。它不足以恢复非零完整边界信息。

## 对本 unit 选路的影响

原文的 Gaussian disappearing-coordinate 例子准确诊断了弱极限中丢失后验信息的逻辑可能；它不是实际 Ising 反例。新 FC1–FC25 控制原 bulk mask 的全部三次部分，仍没有控制更高次数尾，也没有把 bulk 观测替换为完整边界。故 CP14/CP17 的实际估计继续是新的明确缺口。

接续可检验全 pinned Dobrushin 保留边际上的真实有限次数后验逼近或直接有限噪声坐标逼近。普通 heat-bath 不保持原多项式次数，TP 已明确此障碍；一个压缩算子下界也不能未经证明地替代次数投影尾。本文只归档已核查的条件接口和当前研究方向，不预先采用该下一步。
