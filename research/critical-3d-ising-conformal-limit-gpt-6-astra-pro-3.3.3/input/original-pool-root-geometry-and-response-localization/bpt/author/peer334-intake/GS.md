# 原 raw 几何门：真实充分条件与未付费用

本轮 sole exploration author：/root/explore_activation。承接 ER1–3、TR1–7；未独审、0 新票。以下明确把可证明的条件接口和原模型尚未支付的输入分开，原题 OPEN。

## 一个完全 raw 可测的充分条件

在原 critical Gaussian 实验逐个实 R≥1 上，保持
\[
 w_R(z)=e^{-|z|^2/(2R^2)},\quad W_R=\sum_z w_R(z),\quad
 V_R=\sum_{u,v}w_R(u)w_R(v)G(u,v),\quad
 \lambda_{B,R}=\sum_z w_R(z)G(0,z).
 \tag{GS1}
\]
WPV24–25（原有限源 GM6 经真实原 prior 的合同）已经给 E_P W_K²≤2λ_B²。它不能在没有新条件时上界完整增强根质量。

令 Γ_R≥1 是确定有限数，并令 G_R 为原 pre-color 数据可测事件，且在 G_R 上实际满足 T0,R≤Γ_R W_K²。这里 T0,R 是 TR2 的纯 raw 路径级数，不是 Ω 质量、δ 或 υ 的别名。TR6 分别用于门内和门外，给
\[
 A_{{\rm gap},R}
 \le \frac{E_P[1_{G_R}(\Gamma_R-1)W_K^2]}{V_R}
      +\frac{E_P[1_{G_R^c}(W_R^2-W_K^2)]}{V_R}
 \le 2(\Gamma_R-1)\frac{\lambda_{B,R}^2}{V_R}
      +\frac{W_R^2}{V_R}P_R(G_R^c).
 \tag{GS2}
\]
全部仍是原双 prior P_R；未条件化成 P_R(·|G_R)，未改 source、target 或 Gaussian 宽度。

同时，先不减 raw 质量得到
\[
 t_R:=\frac{E_{\overline P_R}A_{\Omega,R}^2}{V_R}
 \le2\Gamma_R\frac{\lambda_{B,R}^2}{V_R}
      +\frac{W_R^2}{V_R}P_R(G_R^c).
 \tag{GS3}
\]
WPV12、15 在原未选输出 law 下精确给 t_R=δ_R+3υ_R/2；δ_R,υ_R 均非负。因此只要 GS3 右边在某个明确同一 family 上趋零，二者均趋零。这是纯 raw 几何与其原概率尾费用的充分条件，没有先假设方差或 δ 消失，也没有推定它与任何 H family 相交。若只满足 GS2 的较弱费用趋零，则只得 A_gap→0，仍须单独保留 raw 二阶归一质量项。

## 目前没有支付的量

本轮已读 WPV/GM 二阶合同没有控制 T0,R 的原 P 期望、它的门概率或 Γ_R。T0,R 的路径项用到其他 raw components 的 Gaussian 质量、不同 components 之间的原边界数，以及跨多层 components 的路线；这些不是 generating root 的 W_K² 一个矩能够直接覆盖的变量。

TR2 可在可数图取 +∞。我没有证明它在原 critical P 下有限，更没有证明存在满足 GS3 的 Γ_R、G_R。因此 GS2–3 不能作为原方差塌缩的证明，不能把所需门质量删掉；简单树覆盖也可能太松。若用所有 walks 替代简单路径，会进一步增大级数，且需要另外支付相应收敛；本轮没有使用该替代。

另一条被排除的错误捷径是把 raw-component 边连接直接当作独立 Bernoulli(rij)。TR3 的半颜色因子只在树上精确；有环边集的颜色代价按顶点数计算。此处通过树 union bound 避开错误独立性，而非为整张 quotient 图证明了新的独立边法。

EIV 的原 log^-2 下界、全双 prior ξ² 费用及固定 H 上的适用范围全部保留旧信用。本轮没有重新包装该下界；也不以“在这些来源未见到”为由断言全库或数学上不存在支付 raw 几何费用的方法。

若插入原实际 pre-color 密度 j，条件 TR6 可以逐样本乘 j，但 GS2–3 中必须保留 E_P[jW_K²] 和 E_P[j1_{G_R^c}] 的真实费用。没有已付有界 j 时，不能用未选 E_PW_K² 自动替换前者；带 j 的增强矩也不是 WPV 未选 base 方差的 t_R。这里没有证明 selected 正质量、联合非回避、κ、正响应或 native prediction。

## 当前交付定位

三段给出：原补边逐步融合费用的精确表达；一个不含 Ω/δ/υ 的 raw 简单三端树上界；以及原 P 下明确保留门外概率费用的充分条件。经典树覆盖方法不声称新颖。本阶段尚未取得实际 critical 原 P 对该新增 raw 几何输入的尺度支付，原始非高斯共形极限问题仍 OPEN。候选/探索包如何采用须在三段自读、精确冻结并由另一非形成者审查之后判断，本作者不为自己的推导增加审票。
