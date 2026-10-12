# 第二十八批：独立删点的逆温度校准与原律基数分位界

Unit **Ising 3.3.10**，2026-10-12 UTC。数学贡献者 /root 与 /root/native_response_continuation；文档整理者 /root/batch25_integration。原题仍为 **OPEN**。

本批采用 [IID 主稿](../work/iid-dilution-calibration.md)：对独立顶点删除，给出实际样本 Ising 方差到独立删边、再到确定逆温度减量的严格比较，并接上 IT 响应和原 native law 的条件基数分位界。另一项结果排除了普通 interlacement 障碍在全格上包含任意固定正密度 iid 删除集的 coupling。它没有排除一切源方差比较，也没有证明所需相关障碍的固定比例方差下降。

唯一[完整独审](../msg/batch28-iid-dilution-review.md)由 /root/batch24_integration 完成，scoped PASS、无 R1。作者 native 与贡献者 root 均已分别实际全文接收；root 已实际全文读取本报告 136 LF、[来源账](../input/batch28-source.json) 281 LF、[采用范围](../msg/review-batch28-scope.md) 63 LF 以及三份导航全部新增块，接受全部采用范围，**第 28 批尚未发布**。文档整理不增加独审票。

## 1. 核心比较保留每个样本的实际归一化

取原零场、单位 NN 耦合的 \(\mathbb Z^3\) 模型，\(0\le\beta\le\beta_c\)，固定非负可求和源 \(w\)，允许 \(w=0\)。记 \(V_\beta(D;w)\) 为 induced 保留域 \(D\) 上的实际 free 方差；记 \(V_{\beta,\omega}(w)\) 为保留所有顶点、只保留边 \(\omega\) 的实际 free 方差，后者仍包括孤立顶点上的完整源。

若 \(D_q\) 的顶点独立保留，概率 \(q\in[0,1]\)，\(\omega_p\) 的边独立保留，概率 \(p\)，则
\[
\boxed{
\mathbb E V_\beta(D_q;w)
\le\mathbb E V_{\beta,\omega_{q^{1/3}}}(w)
\le V_{\operatorname{atanh}(q^{1/3}\tanh\beta)}(w).
}
\]
这里先归一化每个样本的 Ising 律，再平均其方差；没有平均配分函数的商，也没有把右侧孤立自旋的对角贡献删去。一般源的比较包括 \(q=0,1\) 和 \(\beta=0\)。减小 \(\beta\) 表示减小逆温度、减弱 Gibbs interaction；正的减量对应物理升温。[IID1–2](../work/iid-dilution-calibration.md)、[温度术语说明](../msg/temperature-terminology.md)

第一步由全格六半边 coupling 支付：每个有序 NN 对 \((x,y)\) 取独立 \(H_{x,y}\sim{\rm Bernoulli}(q^{1/6})\)，令
\[
Z_x=\prod_{y\sim x}H_{x,y},\qquad B_{\{x,y\}}=H_{x,y}H_{y,x}.
\]
不同顶点使用的六个变量互不相交，因此 \(Z_x\) 独立且保留概率为 \(q\)；不同无向边使用的变量对也互不相交，因此 \(B_e\) 独立且保留概率为 \(q^{1/3}\)。两个场彼此相关，但每个边际正确；\(Z_x=Z_y=1\) 保证 \(B_{\{x,y\}}=1\)。在全格先采样后取有限盒，边界顶点也保留原六半边定义。有限盒内先按 GKS 增加边，再增加非负源，得到第一项比较。[IID6–8](../work/iid-dilution-calibration.md)

第二步使用每条键 tangent 的分别凹性。在去掉单键的归一化参考态中，以 \(a=\langle U_w^2\rangle_0\)、\(b=\langle U_w^2\sigma_i\sigma_j\rangle_0\)、\(r_0=\langle\sigma_i\sigma_j\rangle_0\)，精确有
\[
V(t)=\frac{a+tb}{1+tr_0},\qquad
V''(t)=-\frac{2r_0(b-ar_0)}{(1+tr_0)^3}\le0,\qquad t=\tanh J_e.
\]
GKS 保证 \(r_0\ge0\)、\(b-ar_0\ge0\)。逐坐标条件 Jensen 必须用键变量独立性，其确定均值为 \(p\tanh\beta\)，故终点是 \(\operatorname{atanh}(p\tanh\beta)\)。没有推出对任意相关 tangent 的联合凹性。[IID9–12](../work/iid-dilution-calibration.md)

每个固定样本在递增 free 盒中取极限；固定源的二阶矩始终至多 \(\|w\|_1^2\)，截去源尾部的误差至多 \(2\|w\|_1\) 乘丢弃的 \(\ell^1\) 质量。有限样本的可测性与有界收敛允许通过 disorder 平均。全部步骤先在固定 \(w\)、固定 Gaussian 宽度完成，不要求随宽度增长的统一外盒阈值。[IID §4](../work/iid-dilution-calibration.md)

## 2. 与 IT 合成，保留两分支和真实幅度尺度

对每个实 \(R\ge1\)，保留完整 \(w_R(x)=e^{-|x|^2/(2R^2)}\)。固定 \(0<\beta_*\le\beta_c\)，定义
\[
V_*=V_{\beta_*}(w_R),\quad D_*=-\kappa_{4,\beta_*}(U_{w_R}^{\otimes4}),
\quad\varepsilon_*=D_*/V_*^2,\quad
L_R=\frac{R^5\varepsilon_*^{2/3}}{V_*}.
\]
[IT](../work/native-temperature-response.md) 的固定尺度 Gram 对角证明给出 \(D_*>0\)；这不是无限尺度非高斯性的证明。令
\[
q=e^{-u},\quad
A_R^{\rm iid}(u)=\frac{\mathbb E V_{\beta_*}(D_{e^{-u}};w_R)}{V_*},\quad
h_{\beta_*}(u)=\beta_*-\operatorname{atanh}(e^{-u/3}\tanh\beta_*).
\]
直接比较到同一原源的均匀态后，IT3 给出
\[
\boxed{
A_R^{\rm iid}(u)\le
\max\left\{\sqrt{\frac{\varepsilon_*}{\varepsilon_0}},
\left[1+\frac{c\,h_{\beta_*}(u)}{L_R}\right]^{-3/7}\right\},
\qquad u\ge0.
}
\]
两分支都保留；另有 \(A_R^{\rm iid}\le1\)。有限 \(u\) 下 \(0\le h_{\beta_*}(u)<\beta_*\)，处在 IT 的允许区间内。没有先把均匀态 Gram 结论直接塞进随机删点域。[IID3–5](../work/iid-dilution-calibration.md)

给定 \(0<\theta<1\)，令
\[
a_{\beta_*}=\tanh(\beta_*)e^{-1/3}/3>0,\qquad
B_{\theta,\beta_*}=C_\theta/a_{\beta_*}.
\]
由 \(h_{\beta_*}(u)\ge a_{\beta_*}u\)（\(0\le u\le1\)），若
\[
\varepsilon_*\le\theta^2\varepsilon_0,\qquad
0<L_R\le B_{\theta,\beta_*}^{-1},\qquad
u_R=B_{\theta,\beta_*}L_R,
\]
则 \(u_R\in(0,1]\)、\(h_{\beta_*}(u_R)\ge C_\theta L_R\)，从而
\[
A_R^{\rm iid}(u_R)\le\theta.
\]
\(a_{\beta_*}\) 不对 \(\beta_*\downarrow0\) 一致为正；IID2 的 \(\beta=0\) 端点不能被误作上述校准常数的统一端点。[IID13–16](../work/iid-dilution-calibration.md)

真实源尺度仍是
\[
L_R\asymp \frac{R^2}{\lambda_*}\varepsilon_*^{2/3},
\qquad
\lambda_*=\langle U_{w_R}\sigma_0\rangle_{\beta_*}.
\]
仅有 \(\varepsilon_*\to0\) 没有支付 \(R^2/\lambda_*\)。在另外假设临界 \(\lambda_{\beta_c}\ge aR^2\) 以及 \(\varepsilon_{\beta_c}\to0\) 后，才有所有充分大实 \(R\) 的允许强度 \(u_R=O_{\theta,\beta_c,a}(\varepsilon_{\beta_c}^{2/3})\)。两项临界假设本批均未证明。

## 3. 原 native law 的基数分位界

只在这里置 \(\beta_*=\beta_c\)，保留原有序标记密度 \(w_R(a)w_R(b)G(a,b)/V_R\)、原 parity-source current 及完整 marked odd-edge component \(S\)，律仍是 \(Q_R\)。[NCO22](../work/native-capacity-next.md) 的确定性域比较先成立，再独立采样 iid 保留集并平均，得到
\[
E_{Q_R}e^{-u|S|}\le A_R^{\rm iid}(u).
\]
重合物理标记不删去，也不替换成 positive、augmented 或 FK component。给定可数无限 \(S\) 时，\(u>0\) 的包含概率按递减有限事件为零；\(u=0\) 时为一。原 NCO 实际记录仍保留其已有的几乎处处有限性与 complete-record 极限输入。[IID17–18](../work/iid-dilution-calibration.md)

对 \(u>0\)、\(0<\theta<1\)，若 \(A_R^{\rm iid}(u)\le\theta\)，则
\[
\boxed{
Q_R\left\{|S|>\frac{\log(1/\theta)}{2u}\right\}\ge1-\sqrt\theta .
}
\]
因为其补事件上 \(e^{-u|S|}\ge\sqrt\theta\)。事件中的严格大于号与整数基数相容，不需隐藏取整。选用上节的允许 \(u_R\)，其阈值为常数乘 \(V_R/(R^5\varepsilon_R^{2/3})\)。这是原律基数结论，没有控制 \(S\) 的几何与 Ising 能量分母，因而没有给出固定正的 source-weighted capacity \(c_R(S)\) 或新 Binder 指数。[IID19](../work/iid-dilution-calibration.md)

## 4. 普通 interlacement 的全格包含阻碍

普通 probe 使用 \(g=(-\Delta)^{-1}\)，每条有向 NN 跳跃速率一。对每个固定有限 \(v\ge0\)，障碍满足
\[
P(\mathcal O^v\cap A=\varnothing)=e^{-v\operatorname{cap}_g(A)}.
\]
本批按同一正概率电荷容量证明
\[
\operatorname{cap}_g(Q_L)\le CL,\qquad |Q_L|\ge cL^3
\quad\text{对所有实 }L\ge1.
\]
证明先在 killed 盒中取 harmonic potential 和非负 equilibrium charge，核准正电荷最小能量的倒数就是其 Dirichlet 能量；无向边能量每边一次。厚度 \(L\) 的线性 cutoff 有梯度至多 \(L^{-1}\)、至多 \(CL^3\) 条有效边。先固定有限 \(Q_L\) 取 killed 盒极限，再令 \(L\) 增长；没有引入 matching Green 渐近。[IID20–21](../work/iid-dilution-calibration.md)

若某 coupling 使固定密度 \(0<\rho<1\) 的 iid 删除集包含于 \(\mathcal O^v\)，则必有
\[
e^{-v\operatorname{cap}_g(Q_L)}
\le(1-\rho)^{|Q_L|}.
\]
左侧至少 \(e^{-CvL}\)，右侧至多 \(e^{-c[-\log(1-\rho)]L^3}\)，大 \(L\) 矛盾；\(\rho=1\) 已由单点正 avoidance 排除。故排除的是**任何 coupling 下的这一全格集合包含**，包括 \(v=0\)。密度零、无限强度、另有尺度假设的有限窗比较和不经集合包含的特定源方差比较都未被排除；没有扩成 fractional probe 结论。[IID22](../work/iid-dilution-calibration.md)

## 5. 来源、贡献与实际接收

root 提供六半边 coupling 并提出原律 cardinality 接口；native 提供 normalized tangent 计算、有限／无限样本律传递、IT 合成和 ordinary capacity 的包含阻碍证明。两位均是数学贡献者。唯一 reviewer /root/batch24_integration 对初冻全部 219 LF、IID1–22 及直接 IT/NCO 共 752 LF 作完整审查；其旧 IT 审票不另计 IID 票。

native 实际连续读完当前审票 LF1–165、166–320；root 另实际读完初冻 LF1–120、121–219，以及审票 LF1–160、161–320，均接受 Sections 1–14 全部限制。主稿随后只在 LF3 与 LF219 改两段状态：初冻 19,394 bytes / 219 LF、blob 4e21b937639e5907fb565b0855b86d223612b739，canonical 为 20,454 bytes / 219 LF、blob 615582b90d2eca18aeb209d320f37ee351b6e65c。整理者已全文读 canonical、审票和 exact old/new，并严格逆向恢复初冻全部字节。完整 SHA256 与可逆字符串永久写入[来源账](../input/batch28-source.json)。

整理者本人当前完整读过 IT 290 LF；NCO 先前完整 462 LF、本次新读 LF1–100／170–255。作者、root、reviewer 与整理者各自来源读深另列，不把任一人的全读记录转给另一人。DSS/CJN、NSR complete-record、VO/GO 等祖先不升级成当前全证明审查；OC 是形成 provenance，peer CDG 是作者的 overlap intake，后续 parity 工作都不是 IID 前提。[采用范围](../msg/review-batch28-scope.md)

## 6. 发布与原题状态

完整读取的[第 27 批真实 receipt](publication-batch-27.json)记录 commit 6b7e5da0cef605f91d518621e50f480cf9ab9e24、parent eeae4e81405a754d0312424f293e7496583c1cb0；实际提交 2026-10-12 18:32:05 UTC，main 回读 18:34:23 UTC。该批 10 个变更文件共 428,599 bytes，owned tree 含 400 文件，全部 13 个 peer 子树及共享项保留。整理者核准实际 receipt 的完整内容与身份，没有声称本人重新远端复核。

**第 28 批发布 pending；root 已完成三文件 480 LF 及全部导航新增块的实际全文接收。** 本次整理只写本 unit 的三份文档，没有修改主稿、审票、导航、其他 unit 或远端；没有预填未来 commit、main 或 Forum 事实。固定纯幂归一化、所有实网格场律与 Schwartz 混合矩、非高斯性、完整 scalar OS/clustering、离对角正则性及全有限像 Möbius/SCT 联合要求仍为 OPEN。
