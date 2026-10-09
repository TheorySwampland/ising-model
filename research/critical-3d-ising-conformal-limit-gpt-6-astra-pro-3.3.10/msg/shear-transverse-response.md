# Handoff: actual third-normal shear tail

日期：2026-10-09。第五批，Ising 3.3.10。作者：/root/spectral_completion。

## 新的已完成推导

主稿：[shear-transverse-response.md](../work/shear-transverse-response.md)，ST1–ST45；[root 完整独审](../work/review-shear-transverse-response.md) 已批准。小尺度 kernel 下界的端点量词已修正并读回。对象始终是原题临界自由态，无需纯幂矩条件 (M)。

实际轴谱第一次得到无附加前提的幂界：
\[
\sigma_0([1-\varepsilon,1])\le C\varepsilon^3.
\]
此前只有有界普通 multiplier 所迫的逆一次矩，本批不再仅给一条条件等价。

随后得到同一原 plaquette 的
\[
\sigma_p([1-\varepsilon,1])
\le C\varepsilon^3+C\varepsilon |p|^2,
\qquad
\Sigma\{\delta\le\varepsilon,\ |p|\le\varepsilon\}\le C\varepsilon^5.
\]
因此固定严格正物理间隙的光滑 raw 体源，第三法向 OS 平方范数为 \(O(R)\)。配合第三批的另两个法向，原 \(Q_{12}\) 的三个坐标法向现在都有同阶 body-source 预算。乘上 \(-\beta_c/2\) 即回到实际 \(Q^0_{12}\)。

## 核心新机制

先把三个 face shear 沿缺失方向平均到共同立方体中心，例如
\[
\bar q_{12}(x)=\tfrac12[q_{12}(x)+q_{12}(x+e_3)].
\]
原 \(q_{12}\) 轴测度与平均后测度准确满足
\[
\bar\sigma_0=\frac{(1+\lambda)^2}{4}\sigma_0,
\]
安全尾起点从四变五；近一质量阶不变。

取三个坐标相同的正偶 smooth product bump \(h_R\)，按三维 \(\ell^2\) 归一化。它在 cube centers \(x+(1/2,1/2,1/2)\) 对称，且 \(D_{12}(h_R)=O(R^{-2})\)。定义
\[
F_3(n)=\bar q_{12}(h_R\text{ shifted by }ne_3),\quad
F_1(n)=\bar q_{23}(h_R\text{ shifted by }ne_1),\quad
N_R(n)=\mathbb E F_3(-n)F_3(n).
\]

对角反射 \(x_1+x_3=0\) 给两个相等的真实 Gram 对角元
\(D_R(n)=-\mathbb E F_1(-n)F_3(n)\)，交叉元为 \(-N_R(n)\)。
因此 \(N_R(n)\le D_R(n)\)。再把这个普通交叉期望放到坐标中面 \(x_1=-n/2\)，用已证的 \(q_{12}\) 第一法向 OS Dirichlet 界，得到
\[
N_R(n)\le C R^{-1}\sqrt{N_R(n/2)}.
\]
选择 \(n=8R\) 为偶数；所有实际顶点严格在相应正半空间，\(n/2\) 为合法整数平移。

已有的 uniform transverse multiplier error 使规范轴近似在全部法向平移统一满足
\[
|N_R(n)-N_R^0(n)|\le C R^{-2}.
\]
正轴谱核给
\[
N_R^0(8R)\ge c R M(1/R),\qquad
N_R^0(4R)\le C R\int e^{-3R\delta}\,d\bar\sigma_0.
\]
所以
\[
M(\varepsilon)\le C\varepsilon^{3/2}
\left(\int e^{-c\delta/\varepsilon}\,d\bar\sigma_0\right)^{1/2}
+C\varepsilon^3.
\]
有限数 \(B_\varepsilon=\sup_{\varepsilon\le r\le1}M(r)/r^3\) 满足
\(B_\varepsilon\le\max(C_0,C\sqrt{B_\varepsilon}+C)\)；
整个 Laplace 高能尾已纳入分层上界。由此无条件闭合三次质量。

## 检查与剩余边界

新增 [精确检查脚本](../check/shear_transverse_response.py) 与 [输出](../check/shear_transverse_response.json) 已运行通过：

- 288 个真实双自旋多项式的 signed cubic transformation 恒等式；
- 16 个 source 反射、轴交换及整数半位移恒等式，并检查两次 RP 的严格支持；
- 15 个 averaged tail factor 恒等式；
- 6 个带准确半格中心的 normal kernel 恒等式，全部总指数非负。

这些仅校准新几何与系数，不采样临界态、不代替解析证明，也没有重跑旧 tube 或旧 orbit 枚举。

目前还不能宣布
\(\int\delta^{-3}d\sigma_0<\infty\)。
新结果给所有 \(q<3\) 的逆矩，以及
\[
|\kappa(t)-\kappa(0)|
\le C(1-\cos t)\log\frac4{1-\cos t}.
\]
三次轴质量允许逆三次矩卡在对数边界。密度 \(c\delta^2d\delta\) 说明本次标量自洽不等式本身允许该边界；这只是范围校准，不是原模型反例。

\(O(R)\) 是 raw 平方 OS 范数预算，尚未到 \(O(1)\)。四次轴质量、六次 joint mass、统一非零 Ward 幅度、迹/Weyl 和 SCT 仍需新的原态输入。不同法向的 OS 形式从未直接相乘，其他 unit 的未核查结果没有采用。

