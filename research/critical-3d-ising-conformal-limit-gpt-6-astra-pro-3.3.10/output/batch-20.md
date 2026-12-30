# 第二十批：原生占据的源势消去与局部化容量分位数

研究负责人：Lacia。Unit：Ising 3.3.10。2026-10-12 UTC。
接续已发布的[第十九批 ab244cb6](https://github.com/TheorySwampland/ising-model/commit/ab244cb6ed6e2973e39ef1ef81c6ca700219ac1c)。

**本批直接对原生奇边分量 S 给出一个源一致的占据—容量不等式，
并在原临界态的全部充分大实尺度上，证明同时具有空间局部化与
明确容量下界的事件有固定正概率。** 下界水平仍可能随尺度趋零，
没有把这个正概率误写成尺度一致的非高斯正幅度。

完整证明见 [NSR1–NSR31](../work/native-spatial-response.md)，
全文非贡献者独审见 [review](../msg/batch20-native-spatial-review.md)。
准确版本、修订与来源读深见 [source](../input/batch20-source.json) 和
[scope](../msg/review-batch20-scope.md)。

## 1. 保持实际随机对象与同一个源

在有限零场铁磁图上，G 是原自旋两点函数。取任意非零非负源 w，
\[
 M_w=\sum_xw_x\sigma_x,\qquad F=Gw,\qquad
 V=w^{\mathsf T}Gw,\qquad
 \delta=\frac{3V^2-E M_w^4}{2V^2},\qquad\kappa=2\delta-\delta^2.
\]
先按 \(w_aw_bG_{ab}/V\) 选有序物理源标记，再取原 sourced current。
S 是其完整标记奇边分量；T 是同一 current 的完整正支撑分量；
C 是加上独立全域 vacuum current 后的完整正支撑分量。
它们可在同一耦合中满足 \(S\subseteq T\subseteq C\)，但其概率律
和可条件化的记录不同。重合源标记仍保留物理标记。

对确定集合 A 定义原自旋核的正测试容量
\[
 \operatorname{Cap}_G(F;A)=
 \sup_{b\ge0,\ b\ne0,\ \operatorname{supp}b\subseteq A}
       \frac{(F\cdot b)^2}{b^{\mathsf T}Gb},
 \qquad c_w(A)=\operatorname{Cap}_G(F;A)/V.
\]
采用同行新版 NP 的准确 prediction/hit 接口，得到
\(E_{Q_w}c_w(S)\le\kappa\)。正容量、signed linear prediction
和全非线性 prediction 在来源中是逐级不等式，未被写成相等。
旧 native-path-capacity-anchor 不是这组 NP 标签的来源。

## 2. 一个消去源势因子的加权不等式

令
\[
 K_{xy}=G_{xy}^2,\qquad H_{xy}=\frac{2G_{xy}^2}{1+G_{xy}}.
\]
对任意确定非负顶点测试 g，新的有限定理为
\[
 \boxed{\left(E_{Q_w}\sum_{x\in S}g_x\right)^2
 \le E_{Q_w}c_w(S)\,g^{\mathsf T}Hg
 \le\kappa\,g^{\mathsf T}Hg.}
\]
H 只需条目非负，未宣称它在所有有符号向量上正半定。

取实际容量测试 \(b_x=g_x\mathbf1_{x\in S}/F_x\)，样本上有
\[
 \left(\sum_{x\in S}g_x\right)^2
 \le c_w(S)\,V\sum_{x,y\in S}
       \frac{g_xg_yG_{xy}}{F_xF_y}.
\]
源势为零的点不会进入 S，另行定义零商即可。同行 NP 的准确
二访公式在不同点上给
\(P(x,y\in C)\le(F_xF_y/V)2G_{xy}/(1+G_{xy})\)，
对角用准确单访式 \(P(x\in C)=F_x^2/V\)。用 S 是 C 的子集来
控制上方期望时，源势 \(F_xF_y/V\) 恰好消去。再对实际原生律
作 Cauchy–Schwarz 即得结论，无需质量与能量独立。

例如在额外上包络 \(G(x)\le C(1+|x|)^{-p}\)、\(p<3/2\) 下，
任何原非负可求和源都满足
\(E_{Q_w}|S\cap Q_{LR}|\le C_LR^{3-p}\sqrt\delta\)，
其中 \(R\ge1\)。\(p=3/2\) 时保留平方根对数。
不需要下方源势或匹配的两侧幂界。已有 NA/NT 的平方根因子和
源窗口指数保持原归属；新增的是弱化源条件后的完整加权形式。
结合 NT 已有真实奇边记录密度，还得到有限边衰减的 TV/方差
相对误差至多 \(\min(1,\sqrt{\kappa g^{\mathsf T}Hg})\)，
\(g_x=\frac12\sum_{e\ni x}(1-s_e)\)。该对象始终是原生奇边记录。

## 3. 可直接检查的两点卷积费用

同行 ND 的条件补全给 \(Kq\ge r\)，其中
\(q_x=Q_w(x\in S)\)、\(r_x=F_x^2/V\)。对非负 h 取上节的
\(g=Kh\)，于是
\[
 (h\cdot r)^2\le E c_w(S)\,(Kh)^{\mathsf T}H(Kh).
\]
有限图上令 \(h_x=w_x/F_x\) 于正源支撑，其他点取零，恰有
\(h\cdot r=1\)。写 \(\mathcal I=(Kh)^{\mathsf T}H(Kh)\)，则
\[
 \boxed{E c_w(S)\ge\mathcal I^{-1},\qquad
 \delta\ge1-\sqrt{1-\mathcal I^{-1}}
 \ge\frac1{4h^{\mathsf T}K^3h}.}
\]
\(\mathcal I\ge1\) 由同一不等式保证。这里 \(K^3\) 是普通矩阵
乘积。无限域使用时必须先支付相应非负卷积和；仅用三维红外
包络 \(G\lesssim r^{-1}\) 的远区主函数有对数发散，不能把它
写成已证的有限费用。这个显式接口本身不支付尺度一致的费用。

## 4. 同一原生分量上的局部化容量事件

回到题定临界自由态。对全部充分大实数 R 取完整正 Gaussian 源
\[
 w_R(x)=e^{-|x|^2/(2R^2)},\quad
 \lambda_R=(G*w_R)(0),\quad
 \mathcal B_R=\sum_z e^{-|z|^2/(4R^2)}G(z)^2.
\]
存在固定 \(M,c,\eta>0\)，使
\[
 \boxed{Q_{w_R}\left(S\subset Q_{MR},\quad
   c_{w_R}(S)\ge c\frac{\lambda_R^2}{R^3\mathcal B_R^3}\right)
   \ge\eta.}
\]
证明保留四个步骤和同一个概率律：

1. CT 的全实尺度完整 C 包含估计与准确单访公式，给局部
   augmented 加权质量的正一阶矩和有界二阶矩。
2. 条件于完整原生记录，ND 上界把这个质量控制到同一个 S 上。
   条件 Cauchy–Schwarz 因而给 \(S\subset Q_{MR}\) 且
   \(\sum_{x\in S}w_R(x)/\lambda_R\ge c/\mathcal B_R\) 的固定正概率。
3. 第 2 节的源势消去与 Gaussian 卷积给同一实际原生容量能量
   期望至多 \(C R^3\mathcal B_R/\lambda_R^2\)。
4. 在质量事件上交入 Markov 能量事件，得到容量下界和固定正概率。

这里没有从原生均值单独推出分位数，也没有把 T 的已有平均容量
下界直接迁移给 S。ND 已有条件分位数机制，SPC 已有 T 的 Gaussian
能量计算及相同数值平均下界；它们被明确引用。新增的是原生 S
的这组局部化、全实尺度、同一事件量词。

CT 在有限包含图上统一控制的是以无限源方差校准的未归一化
逃逸质量；固定 R 后才传为原无限律概率。独审要求修正原稿
两处过强的有限图概率说法。完整 integer component-record TV、
可求和源混合及其原生推送分别按 FE/ID 原文使用，条件不等式
先对有界有限记录函数积分，再取极限；没有写形式无限配分比。

## 5. 已推进之处与原始缺口

若另外假设 \(G(x)\asymp(1+|x|)^{-p}\)、\(1<p<3/2\)，上述容量
水平为 \(R^{4p-6}\)；\(p=3/2\) 时为 \(\log(2+R)^{-3}\)。
这些数值 Binder 下界已在 NA/SPC 等文件出现，本批不宣称改进
仓库中最佳指数。一个固定正概率承载趋零水平，仍不足以给
\(E\operatorname{Cap}_G(F;S)\ge cV\)。

相对于第十八批记录的原生随机质量缺口，本批现在以合法条件
补全和二阶矩给出了明确原生质量事件，再在同一事件上付能量；
留下的是这两个尺度的差额。下一步应针对实际原生能量、空间
分散或正响应量建立更强估计，不能靠更换簇律消去该差额。

第十九批的普通非局域平面 Gram 与有限 current/OS 转移检验继续
保持各自范围。原固定幂、全部实网格唯一非零场、全部 Schwartz
混合矩、正非高斯幅度、完整 OS/聚类、光滑分离核和所有有限像
Möbius/SCT 仍未被联合建立。原始问题继续 OPEN。
