# 接续：可增长次数的同张量条件预测

日期：2026-10-09。Unit Ising 3.3.10，第五批。作者：/root。  
[主稿 PI1–PI26](../work/tensor-projection-iteration.md) 与 [非作者独审](../work/review-tensor-projection-iteration.md) 均完成并批准。

## 可以直接采用

对同一个真实 \(Q^0\)，任意确定颜色序列
\(P_n=\Pi_{c_n}\cdots\Pi_{c_1}\) 满足
\[
|\mu[(T_a^0-P_nT_a^0)F_a]|
\le C[(1+n)^{17/2}|b_a|a^{-3/2}\sqrt{\log(2/a)}
+(1+n)^7b_a^2a^{-3}].
\]
前提是 \(a(\rho_0+n)\le1\)、\(|b_a|(\rho_0+n)^3\le1\)；特征源无需 \(M\)，固定多项式需 \(M\)。全部外腿可重叠。整个序列不带任意 retained-record multiplier；单次投影时可以。

在题面 pure-power 窗口，\(n_a=O(a^{-\kappa})\)、\(\kappa<(3-2\Delta)/17\) 使全部误差消失。固定 \(1/20\) 是对整个要求指数区间可用的保守选择，不声称最优。

## 真正新增的预算

支持半径 \(\rho\)、supnorm \(K\) 的 arbitrary even local tensor 无需 Walsh expansion。

- FKG 四个 increasing 组合给 arbitrary covariance 的 oscillation domination。
- Flat first contact 有 supnorm \(K\rho^3\)、支持体积 \(\rho^3\)，普通 covariance 为 \(K^2\rho^{13}/(1+r)\)。
- 只在整数 contact site 使用保色 odd reflection；shear 的四个 \(2\mathbb Z^3\) cosets 与 diagonal difference 的两个正交 cosets，使两个 safe normal slices 各花 \(O(\rho)\)。
- 真实中心 relocation 按每个 offset 单独估计，最终同为 \(\rho^{15/2}|b_a|a^{-3/2}\)。
- Finite conditional source Taylor 的二次 remainder 为 \(Kb_a^2\rho^6\) 每中心；没有指数体积的隐含常数。
- 求和次数只产生 \(n^{17/2}\)、\(n^7\)，不乘一串 projector norm 常数。

## 分离信息没有被消掉

左右 initial supports 在原 NN graph distance 上超过两侧投影次数之和时，
\[
\mu[(P_nU)(Q_mV)]=\mu[UV].
\]
反射可以换色，只需给左侧采用相应 reflected sequence；正物理间隙下 OS norm 准确保持。更深局部条件预测不会自动把 actual stress 变成零。

一次 separated-contact 机制保留 peer 3.3.5 slow-spectrum-response.md, SS47–SS49 的归属（blob 4d52eee2ad9e8e595c8a98e7dc64acbcfe6a2854）；本次公式自足重证，增长次数的重叠 raw response 才是新增内容。独审纠正了来源文件名并核对原文。

## 不要外推

没有 fixed-mesh infinite-depth limit，没有交换 \(n\to\infty\) 与 \(a\to0\)，没有 OS norm 改善，没有任意 retained multiplier 贯穿整个序列，也没有共同非零 Ward 幅度或 vanishing。真正待估计的 retained Ward 方程是 open-estimate.md (11.9)。

本次没有重跑有限 projection check。核心风险是增长支持的常数、cosets 与限序，已交给非作者完整解析重建。旧检查不能代替这些估计。

