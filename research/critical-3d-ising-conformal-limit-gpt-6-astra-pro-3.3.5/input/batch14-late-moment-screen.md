# 晚到 matched-reference moment 路线的限定重建

2026-10-08 UTC。独立读取者：accepted_geometry。本文与已冻结的四组主稿、作者来源、独审及独审来源分开；
不改变第十四批既有证明前提，也不是对整个新 peer 链的一次完整重新认证。
完整原题仍是三维临界 Ising 非 Gaussian 共形全标度极限。

本次限域判断：**MG1–MG26 的有限 Fisher、Hessian、likelihood tilt 及同 SQ 三角预算重建通过，
未发现需要修订的新缺口。它确实消除了该 matched-reference likelihood 矩预算中的 log 尺度损失。**
MG 本身仍不证明目标完整后验的 Hermite 尾闭合；后者属于 root 另读的 MP。
PT 的显式有限误差界则仍有独立价值，不能把新参考的改进写成旧平方预算已经无 log。

## 1. 固定对象和实际读取

固定 ref 为 26ebc3e8e93ce3faa28c11520a2e28e4aba868c7；
父协调者给定 tree 为 6ec83cf6e6d01aa934d2c44a650fbce18c035067。
以下两个文件由 GitHub plugin 按该 ref 抓取，原始 UTF-8 缓存重新计算的 Git blob 与返回值一致：

| 对象 | 实际当前身份 | 本次直接读取 |
|---|---|---|
| [matched-reference-moment-budget.md](https://github.com/TheorySwampland/ising-model/blob/26ebc3e8e93ce3faa28c11520a2e28e4aba868c7/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/matched-reference-moment-budget.md) | 18016 bytes，358 行，blob 669969ee848daa645285c6cedcfd8b4a15bc8824 | 1–210、211–480，合起来全文 |
| [review-matched-reference-moment-budget.md](https://github.com/TheorySwampland/ising-model/blob/26ebc3e8e93ce3faa28c11520a2e28e4aba868c7/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/review-matched-reference-moment-budget.md) | 18632 bytes，246 行，blob 998f2904d20fb1b23116507e0bdf6587854d4fda | 1–190、191–360，合起来全文 |

当前 MG 有后加采用导航，原独审批注绑定 356 行旧正文。
独立在内存删除当前 MG 第 3–4 行的采用段及其空行，恰好重现
17495 bytes、356 行、blob 07c3e6f2085bc0dad4bbc566dd7fe5249176dff4，
SHA256 9edc27196bb871537425f35247475dd4f8b08f702ee7e7295fb85b9806b67dde。
这正是独审声明的原作者对象。因此目前看到的是相同数学正文加导航，不是由新采用标签替代复核。
没有读取导航指向的 MP 或整个旧 SQ/EG/GLM 源链。

为比较 PT，只直接读本 unit PT 的 1–70、307–465 行，以及公式/限界定位搜索；
没有把这次比较称为 PT 全文新独审。PT 已有另一位非作者的完整审计。
另直接打开原 [Ding–Song–Sun v3](https://arxiv.org/html/2107.09243v3)，
读取 §1 的模型、Theorem 1.1、Corollary 1.3，及 §3 的导数和半跳证明。
此处只核对任意实背景场的原定理适用范围，不声称重新审计 §2 全部归纳证明。
更深的空间来源保持已有采用范围。

## 2. 原实验没有变，变的是比较参考

有限零场铁磁 pair Ising 图全部保留，I 只是被观测的顶点集；I 外自旋及相互作用仍在 prior 内。
记原完整自旋协方差限制为 G，原独立 Gaussian 观测为
\[
 Y=\sqrt S\,\sigma_I+Z,\qquad
 A=\sqrt S\,G_I\sqrt S,\quad C=I+A,\quad \kappa=\|A\|<1.
 \tag{LM1}
\]
原 output law 是 p。新 Q=N(0,C) 与 p 匹配均值和协方差。
这只改变分析参考，既不把原 Ising prior Gaussian 化，也不改变观测精度。
有限 whitenings 是可逆记录变换，完整信息不损失。

Gaussian 后验是原全图模型在实场 \(H_i=\sqrt{s_i}Y_i\) 下的 Gibbs law。
DSS 和 FKG 给逐项界 \(0\le\operatorname{Cov}_H(\sigma_i,\sigma_j)\le G_{ij}\)；
它包括观测集外隐藏点，不需要假设观测自旋的边缘还是 pair 模型。
这个逐项界不能升级为 \(\operatorname{Cov}_H\preceq G\)；下文没有使用该更强命题。

## 3. 实际 Fisher 先精确减去完整线性预测

连续揭示 \(dY_j(t)=\sqrt{s_j}\sigma_jdt+dB_j(t)\) 到 t=1。
似然中的 \(-t\sum_js_j\sigma_j^2/2\) 是自旋无关常数，所以当前 Y(t) 是充分统计量，
后验仍是原图任意实场模型。
有限后验比值的 Itô 计算与创新 Brownian 运动给
\[
 E\,m_i(Y)^2
 =\int_0^1\sum_js_jE[\operatorname{Cov}_{Y(t)}(\sigma_i,\sigma_j)^2]dt
 \le\sum_js_jG_{ij}^2.
 \tag{LM2}
\]
所有积分在有限图有界，时间一与原精度恰好一致。

令 \(v_i=\sqrt S\,G_{I,i}\)，完整线性预测为 \(v_i^TC^{-1}Y\)，能量 \(q_i=v_i^TC^{-1}v_i\)。
实际 p 的 score 减去 Q 的 score 后，第 i 坐标恰为
\(\sqrt{s_i}[m_i(Y)-v_i^TC^{-1}Y]\)。
正交投影因此给准确等式
\[
 \mathcal J(p\Vert Q)=\sum_i s_i(P_i-q_i).
 \tag{LM3}
\]
这里必须先作线性减法再估计，否则会留下平方 trace。
确切地，\(\sum_i s_iv_iv_i^T=A^2\)，故
\[
 0\le\mathcal J(p\Vert Q)
 \le\operatorname{Tr}A^2-\operatorname{Tr}[A^2(I+A)^{-1}]
 =\operatorname{Tr}[A^3(I+A)^{-1}]
 \le T_3:=\operatorname{Tr}A^3.
 \tag{LM4}
\]
这一步只用各单自旋预测能量之和，没有假设其残余协方差有 Loewner 上界。
whitening 将 Fisher 预算至多乘 \(1+\kappa\)。

## 4. 双侧 Hessian、倾斜传播和矩

设 \(h=\log(dp/dQ)\) 的 whitened 表达，且
\(B=\sqrt S\,\operatorname{Cov}_H(\sigma_I)\sqrt S\)。
B 为半正定且逐项 \(0\le B_{ij}\le A_{ij}\)。
对任意有符号 z，\(z^TBz\le |z|^TA|z|\le\kappa|z|^2\)，所以只需
\(0\preceq B\preceq\kappa I\)。
准确的 relative Hessian 是
\[
 \nabla^2h=C^{1/2}BC^{1/2}-A,\qquad
 -\kappa I\preceq\nabla^2h\preceq
 \kappa C-A=\kappa I-(1-\kappa)A\preceq\kappa I.
 \tag{LM5}
\]
没有假设 A 与 B 对易。这里使用 κ<1。

固定 r≥0、q≥1，取 \(b=\max(r,q)\)、\(b\kappa<1\)、
\(c_*=1-b\kappa\)、\(d_*=\max(r+1,q-1)\)。
对 \(t\in[-r,q]\)，\(\gamma_t\propto e^{th}\gamma\) 的负对数密度 Hessian 至少 c*I。
Poincaré 常数为 \(c_*^{-1}\)。有限维高斯尾与 h 的至多二次增长使平滑截断和微分合法。
令 \(M(t)=E_{\gamma_t}|\nabla h|^2\)，则
\[
 |M'(t)|\le c_*^{-1}
   (E|\nabla|\nabla h|^2|^2)^{1/2}(E|\nabla h|^2)^{1/2}
 \le2\kappa c_*^{-1}M(t).
 \tag{LM6}
\]
从 actual-output tilt t=1 向两侧作 Gronwall，不除以 M，零 Fisher 情形也被覆盖。
再用一次 Poincaré 得
\[
 0\le\phi''(t)\le K T_3,\quad
 K=\frac{1+\kappa}{c_*}\exp(2\kappa d_*/c_*),\quad
 \phi(t)=\log E_\gamma e^{th}.
 \tag{LM7}
\]
两个准确规范化 \(\phi(0)=\phi(1)=0\) 分别控制左右端斜率，
所以
\[
 E_Q\nu^{-r}\le e^{r(r+1)KT_3/2},\qquad
 E_Q\nu^q\le e^{q(q-1)KT_3/2}.
 \tag{LM8}
\]
熵的两方向上界也各为 \(K_{0,1,\kappa}T_3/2\)。
正负指数范围有限；固定 κ>0 时不能凭此宣称任意阶统一矩。
这与纯噪声参考下允许任意逆幂的旧 GLM 结论有所不同。

## 5. 无限记录与同一 SQ 三角和

先固定有限观测窗口和精度，取原自由外盒极限。
有限维 Gaussian 混合密度和匹配的 C 都收敛，矩界由 Fatou 传递；
密度规范化由准确混合 law 识别，不是猜测极限积分为一。
随后在同一无限自旋态增加观测窗口。
匹配 Gaussian 协方差是相容的主子矩阵，给同一个可数坐标 Q；
有限似然比在原 y 坐标下构成均值一 Q-鞅。
一个允许的 q>1 提供 UI，允许的 r>0 排除零密度，故原完整记录 p 与 Q 互相绝对连续。
finite whitenings 无须彼此相容，也不要求 Gaussian 样本属于 \(\ell^2\)。

空间应用保留原 \(w_i=e^{-|i|^2/(2R^2)}\)、\(s_i=\alpha w_i/\lambda\)。
接受 MG23 已有同 SQ 全站点 envelope 为输入；本次独立重建其后的三角积分，
不重新证明该 envelope 的 Hardy/MMS/热力学链。
取三点最短和最长增广距离 r≤D。
最近对标签固定后，另两条边长与 D 可比。
在二进尺度 r≈2^j、D≈2^l、j≤l≤L≈log₂R 上，
两次 ball 质量为 \(C(2^j/R)^3(2^l/R)^3\)，核乘积至多
\(C(R/2^j)^{3/2}(R/2^l)^3\)，合为 \(C(2^j/R)^{3/2}\)。
求和给
\[
 \sum_{j=0}^L(L-j+1)2^{-3(L-j)/2}\le C.
 \tag{LM9}
\]
最内层包括重复点，使用单点质量 O(R⁻³)；
D 超过 CR 时两条长边因子有界，剩下一条核的积分也一致有限。
没有截掉无限 Gaussian 源尾。
因此
\[
 \operatorname{Tr}A^3
 =(\alpha/\lambda)^3
   \sum_{i,j,k}w_iw_jw_kG_{ij}G_{jk}G_{ki}
 \le C\alpha^3,\qquad \|A\|\le\alpha.
 \tag{LM10}
\]
三角和不含 log；这不证明旧 \(\operatorname{Tr}A^2\) 的 endpoint 上界无 log。

## 6. 对 PT 和后续方向的准确影响

固定 r、q，并先固定具有余量的 \(\max(r,q)\alpha<1\)。
在同一个 SQ 序列上，LM8–10 给完整原 Gaussian output 的
\[
 E_Q\nu^{-r},\ E_Q\nu^q\le e^{C_{r,q,\alpha}\alpha^3}.
 \tag{LM11}
\]
因此这一步不再要求 α 随 logR 缩小，也不要求 Binder 已经趋零。
例如 r=q=3 可取任意固定 α<1/3 并留固定余量。
Q_R 随 R 的原协方差变化，这不是相对于同一个纯噪声参考的结论。

PT 的 cubic/完整后验结果则直接给
\[
 \frac{P_G-q_{1,G}}{\alpha^3}
 \le C[\delta_R^{2/3}+\alpha^2(1+\log R)^2],
 \tag{LM12}
\]
并对完整 rational erasure 多一个
\(\sqrt{1+\log R}/(\alpha R)\)。
PT 有明确的有限误差和强度区间；其 δ 的 2/3 次方来自原四源平方预算。
MG 没有另证这些 target 误差项，也没有单凭 likelihood 矩完成 \(L^2(Q)\to L^2(p)\) 的 Hermite 尾传递。
因此不能把 LM11 直接代进 PT 的 cubic 余项并宣称其消失。
完整 tail 的固定 α 结论要由另一个真实平滑/加强 channel 定理完成；本次不读、不预先采用 MP。

原 complete erasure 概率仍为 \(s_i/(1+s_i)\)，mask 包含所有缺席标记；
既有 Gaussian/erasure 能量差在固定 α 时除以 \(\alpha^3 V\) 趋零。
这没有把独立 erasure 或 Gaussian 记录识别成 hard native current 几何。
原 current 源、partner、接受测度和 native witness 的缺口依然存在。

后续应优先检验 root 正在独立审的 matched 完整尾路线能否在“先固定 α，后令截断阶数增长”的
正确量词下与同 SQ Binder 条件相接。
保留 PT 的显式弱强度估计，避免用定性固定强度结论抹去有限尺度信息。
既没有得到 SQ 与任意另选小缺陷序列的交集，也没有得到原正 Binder 下界、全实格距场 law 或共形协变。

## 7. 处置

此次只新增本 screen 和其 JSON 来源，另保留 scratch 原字节缓存；
没有修改冻结的 NR/RR/OP/PT 四组 16 对象，没有改其 8 source，没有运行新的数值模拟。
来源身份审计的 PASS 仍只针对原固定 3e02 批次。
late 26eb 的 MG 阅读及重建是单列的方向调整证据，不倒写为本批既有证明前提。
