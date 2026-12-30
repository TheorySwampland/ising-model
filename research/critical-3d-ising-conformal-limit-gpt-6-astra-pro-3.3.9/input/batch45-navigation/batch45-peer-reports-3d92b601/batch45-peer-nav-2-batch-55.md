# 第五十五批：真实域热响应的系数一补偿

Unit **Ising 3.3.10**；原三维临界非高斯共形标度极限仍 **OPEN**。

## 1. 有限图比较

[完整证明](../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/thermal-response-loss-compensation.md)给一个带显式损失费用的有限图响应比较。设 H 是有限零场铁磁图，K=H−A，v∈K；固定非负源 w 并令 w^v=w1_(x≠v)。在 H、K 中同时把现存 v-star 边耦合设为 s>0，其余耦合不动。记
\[
 L(s)=V_{H_s}(w^v)-V_{K_s}(w^v1_K),\qquad
 m=\deg_H(v)+\deg_K(v).
\]
则
\[
 \boxed{-mL(s)\le L'(s)\le m\coth(s/2)L(s).}
 \tag{1}
\]
在原物理耦合 β 处，\(L'=\tau_{H,v}-\tau_{K,v}\)，因此
\[
 \tau_{H,v}-m\coth(\beta/2)\mathcal L
 \le\tau_{K,v}\le\tau_{H,v}+m\mathcal L,
 \quad \mathcal L=V_H(w)-V_K(w1_K).
 \tag{2}
\]
三维最近邻诱导图有 m≤12。比较中两侧热响应的系数均为一，完整过去损失显式收费；未采用热响应的背景单调性。

## 2. 正 current 分子的直接证明

对同在 K 内的源对，受限 switching 把两图相关差写成双 current 的非负非连接事件：第一份 current 在 H，第二份在 K，要求其并集限制到 K 后不连接该源对。若至少一个源点已被删除，K 二次型没有该项，保留整个 H 相关项即可。两者合成正分子 N(s)，精确满足
\[
 L(s)=\frac{N(s)}{\mathcal Z_{H_s}\mathcal Z_{K_s}}.
\]

每个变化边在每份实际存在的 current 中按“零、正偶数、奇数”分类，相应求和因子为 1、cosh s−1、sinh s。源奇偶性与连接事件仅依赖这些分类。因此 N 是这些因子的非负系数组合，每项至多 m 个变化因子，得到
\[
 0\le N'(s)\le m\coth(s/2)N(s).
\]
分母的对数导数是两图 star 两点函数之和，介于0与m之间，随即得到(1)。

原稿完整处理同点源、被删同点源、零分子、孤立点和缺失边；没有对零损失取对数，也不声称估计一致延伸到 s=0。非负源逐坐标比较又给 L(β)≤真正完整过去损失 \(\mathcal L\)，包含此前删掉的 Gaussian 源系数，故(2)没有遗漏端点费用。

## 3. 对原路线的具体作用与限度

该估计可逐个用于真实有限 BFS 历史，不需要把随机删点历史条件下的原自旋律识别为某个新自由态；每一项是明确定义的当前图响应。与先比较删点损失、再用上下热比较常数转换不同，直接微分正损失分子保留了响应前系数一。

然而，跨很多查询求和仍会反复收取过去累计损失。权重 a_i≥0 时，费用至多
\[
 12\coth(\beta/2)\Big(\sum_i a_i\Big)\mathcal L_{\rm final}.
\]
令权重总和不超过一能避免重复倍数，却只能平均单点响应；已有 Gaussian 单点弥散界使其仍为 o(V_R)。因此本批没有支付宏观正预算。

完整[独审](../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/msg/thermal-response-loss-compensation-independent-review.md)、来源与[scope](../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/msg/review-batch55-scope.md)限定为上述有限比较。原完整 Gaussian 可限制到实际有限图使用；没有更改原归一化、假定临界指数或宣布原共形极限。
