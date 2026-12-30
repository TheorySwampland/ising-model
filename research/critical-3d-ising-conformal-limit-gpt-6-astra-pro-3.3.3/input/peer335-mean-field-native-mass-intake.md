# 同行平均场 native 质量与信息缺口：后冻结只读接入

2026-10-08 UTC。Unit Ising 3.3.3。记录者 root。来源为 Ising 3.3.5 第18批 [MF 主稿][MF]与[完整非作者审稿][MFR]，按实际假设和证明接入；这不是本 unit 的新定理或新增独立审稿票。

本次读取在 NPC 作者冻结之后完成。MF 的正三阶恒等式加矩夹逼与 NPC 端点论证有实质重合，现明确归属；这项后冻结接入不改写 NPC 原稿、源账本或审稿历史，也不声称仓库或文献优先权。MF 自身已在开头归属 Ising 3.3.4 的 SR27–SR31 固定耦合路径障碍；这里没有重新读取该完整来源。

## 1. 真实读取与身份边界

root 完整读取 MF 的 305 LF 和 MFR 的 176 LF，重构有限模型解析证明。主稿 SHA256 为 040679c3fbb5cd93313e2ab46d016a845315ffe6cadcbe0b517fe854f07fb88a，Git blob 为 256e5d1b548e9b562d443330f314ee0646072369。审稿 SHA256 为 9b3c08b9a60d9e9963d95bfb0725b6b17202fad572a55bfcadab56b669ade70b，Git blob 为 cf8f9d415fbb8b21393008803672a7a035b5310f。

两份实际不可变路径全文与返回 blob 均已核对；本批来源归档给出字节数、完整 LF 与阅读时点。没有读取或运行 MF checker、保存输出或其全部祖先材料。MFR 对程序的静态检查与作者执行仅作为来源报告，不能转成 root 的执行或独审。

MFR 明示审稿者 concurrency_audit 没有参与主稿推导，但预先收到机制描述，因此是完整非作者审稿、不是盲审。该角色陈述完整保留。

## 2. 模型、源、质量与量词

取有限完整图，所有边耦合为
\[
 t_n=(1-\varepsilon_n)/n,\qquad
 K_n=\operatorname{arctanh}t_n>0,\qquad
 w_i=1,\qquad V_n=n\chi_n,\qquad q_i=1/\chi_n .
\]
每个 \(n\) 先定义其真实自由、零场 Ising 律。均匀源的归一化协方差矩阵有常数特征向量、特征值恰为 1，故其源谱参考恰为 \(\mathrm{Exp}(1)\)，并非极限猜测。

原 native 律保留有序端点，包括同点通道，使用一条源 current 的完整 marked odd 分量 \(S\)。同一第一条 current 再独立加入真空 current 得 \(C\supset S\)。这个耦合只用于质量支配；它不是把原 native 集合与独立 augmented 集合的命中公式混用。

在 \(\varepsilon_n\to0,\ n\varepsilon_n^2\to\infty\) 下，MF4、MF11–MF17 给出
\[
 \varepsilon_n\chi_n\to1,\qquad
 X_n/\sqrt{V_n}\Longrightarrow N(0,1)
 \quad\hbox{且所有标量矩收敛},\qquad \delta_n\to0,
\]
\[
 |S|/\chi_n\longrightarrow\mathrm{Exp}(1)\text{ in }W_3,\qquad
 |C|/\chi_n\longrightarrow\mathrm{Exp}(1)\text{ in }W_3,\qquad
 P(C=S)\to1 .
\]
路径子律保留 \(k=0\) 的重合端点；偶图避集概率与路径不自交因子给离散几何分布的 TV 界。它没有声称离散质量与连续指数律之间的 TV 收敛。加入真空奇环和 even decoration 的错误概率分别支付，不以空间独立渗流替换。

三阶一致有界只先支付二阶尾部。MF16 单独控制三点重合、两点重合和三点不同的 \(U_3^2\)，MF17 使用真实正恒等式
\[
 E(M_C^3+3M_C\Gamma_C+6T_C)=6+6J_3,\qquad T_C\ge0,\quad J_3\to0 .
\]
弱极限提供三阶矩的 liminf，正项给反向 limsup，才得到矩收敛、三阶一致可积与 \(W_3\)。NPC 的自然平面证明同样利用这个精确恒等式的正性，但必须另付原 SQ 三平面槽与任意有界确定 plane 速率的预算；不能由完整图对称性代付。

## 3. 非退化质量与整条宏观后验仍可分离

保持所有 Gaussian 坐标，包括 \(S\) 内坐标。令 \(\mathcal G_t\) 为完整 Gaussian 观测，\(\mathcal K_t\) 再包含原 native 记录和一份新原自旋的 \(\sigma_S\)。MF5、MF21 对每个有限 \(n\) 证明
\[
 E\sup_{t\ge0}
 W_1\!\left(\mathcal L(X_n/\sqrt{V_n}\mid\mathcal K_t),
            \mathcal L(X_n/\sqrt{V_n}\mid\mathcal G_t)\right)^2
 \le \kappa_n:=\frac8{n\varepsilon_n^3}.
\]
证明在每个实际后验外场下使用单调热浴耦合，行和严格小于 1。边界差异的传播和为至多 \(|S|/\varepsilon_n\)；该逐场界支付整个时间上确界。它不把小过滤后验当作大过滤下的鞅。

MF7 还给出源方向协方差差的无权全时轴积分界 \(\kappa_n+6\sqrt{\kappa_n}\)：有限区间用两过滤能量恒等式，尾部用原全观测的线性估计误差 \(1/T\)，再优化 \(T\)。因此增加 \(n\varepsilon_n^3\to\infty\)，例如 \(\varepsilon_n=n^{-1/4}\)，上述整条宏观后验与积分均趋零。

与此同时 MF24 给 \(H(\sigma_S\mid U)\asymp E|S|\asymp\chi_n\to\infty\)。大量最终可恢复的 microscopic bits，与归一化源方向的信息增益，不能仅凭总量相互替换。

## 4. 对本 unit 原问题的作用

该模型同时具有真实原 native 律、原源方差归一化、正且非退化的 native 质量、正确的 \(W_3\) 指数参考及发散的硬记录熵，而宏观条件信息仍消失。因此这些性质本身不推出普适的正 native 预测下界；强化质量矩而不引入原始三维几何，不能补上这个接口。

完整图的度数、耦合、均匀源和极限参数均不同于固定三维临界最近邻模型、原 Gaussian 源与自然 plane 校准。它没有证明该原始模型的负结论，也没有否定附加真实空间条件的正下界。继续研究需要支付原模型的多点附着、源插入响应或实际 late-clock 幅度，而不只追加质量矩。

[原题](problem.md)中的固定纯幂、全实网格、非高斯 Schwartz 混合矩、OS 与完整 Möbius 联合要求仍然开放。[NPC 主稿](../work/natural-plane-cubic-response-and-w3.md)及其独审只采用各自明确的条件结论。

[MF]: https://github.com/TheorySwampland/ising-model/blob/2f7d2bc576685074d4002ebfeace05434dacd59c/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/mean-field-native-mass-gap.md
[MFR]: https://github.com/TheorySwampland/ising-model/blob/2f7d2bc576685074d4002ebfeace05434dacd59c/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/review-mean-field-native-mass-gap.md
