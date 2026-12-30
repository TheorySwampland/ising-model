# Batch 016 — folded boundary exhaustion in the original critical state

Unit **Ising 3.3.7**；root / Lacia；2026-10-12 UTC。

**本批消去 batch015 完整 disagreement 揭示中保留的条件残项。** 新增原物理壳场比较证明：在原临界自由态的真实随机域律下，几乎每个 disagreement 诱导图的零场 \(2\beta_c\) Ising specification 唯一；给定完整 disagreement 域，全部 q 符号与完整 agreement sector 条件独立。于是原非负 CC 响应等于完整的非负揭示级数。有限揭示误差有带实际临界 plus 磁化的上界。

[FE 完整证明](../work/folded-boundary-exhaustion.md)、[完整非贡献者独审](../work/review-folded-boundary-exhaustion.md)及[实际作者接收](../msg/folded-boundary-exhaustion.md#6-完整独审的实际作者接收)已完成。审查裁定 PASS，必改数学问题为零；最终票绑定 credit v2。**原始非高斯共形标度极限仍 OPEN，没有被证明或严格否定。**

## 1. 原问题、上批身份与本批范围

[完整原题](../input/problem.md)固定三维、零场、单位最近邻、临界无限自由态 \(\mu_{\beta_c}^{f}\)，要求存在同一 \(c>0\) 和 \(\Delta\in(1/2,1)\)，使
\[
 \Phi_a(f)=c\,a^{3-\Delta}\sum_{x\in\mathbb Z^3}f(ax)\sigma_x
\]
沿全部正实 \(a\downarrow0\) 无须抽子列收敛于同一个 \(\mathcal S'(\mathbb R^3)\) 随机场，并有全部实 Schwartz 混合矩收敛。极限须非高斯，满足完整标量 OS 公理（包括聚类）、平滑分离点相关核、规范二点函数 \(|x-y|^{-2\Delta}\)，以及所有有限像 Möbius 变换、包括 SCT 的协变。现有指数必要条件没有选出指数或付清这整个命题。

[batch015](batch-015.md)实际发布于 [9921f2377e06a65dd0df670765f5842311d1b6fe](https://github.com/TheorySwampland/ising-model/commit/9921f2377e06a65dd0df670765f5842311d1b6fe)，其 own-unit tree 为 **95bac73bb20382a4ea7a5c1f29b7312cd32780ad**，含 349 个 blob。新的 FE 证明接续其中 DR 保留的无限随机域残差；不倒改 DR 的冻结论证或历史“未付”判断。十四 unit 的初始只读核对保存在 [审计015](../input/remote-main-audit-015.md)，本批另有固定该已发布提交的 [peer 更新记录](../msg/remote-update-016.md)。后续并发 main 不是这些阅读的来源针点。

本批主定理无需 H2、两点幂律包络、Gaussian bulk 分支或原场的标度极限存在性。唯一额外外部临界输入为 [ADS 的原始定理](https://arxiv.org/pdf/1311.1937v3)：原耦合下固定目标的 plus 边界磁化趋零。作者、审者和 root 的实际阅读范围分别记录，不把该输入的采用写成新复证整篇论文。

## 2. 物理折叠与真正新增的平均桥

取反射 \(\theta(x_1,x_2,x_3)=(-x_1,x_2,x_3)\)，\(H=\{x_1>0\}\)、\(P=\{x_1=0\}\)。在原同一份物理样本中定义
\[
 q_x=(\sigma_x-\sigma_{\theta x})/2,\qquad
 t_x=(\sigma_x+\sigma_{\theta x})/2,\qquad
 D=\{x\in H:q_x^2=1\}.
\]
完整 agreement 信息 \(\mathcal T=\sigma(t_x:x\in H;\,\sigma_z:z\in P)\) 含零标记，已经透露完整 \(D\)。令 \(\rho\) 为这个 \(D\) 的真实原态 law。不能用两个无条件独立副本替换物理反射对。

有限折叠的配分权、真实平面边只计一次、零场 \(\rho\) 的 FKG 以及有限 reveal 符号均是 [CC](../work/conditional-cumulant.md) 已有结果。旧 [IF](../work/information-flow.md) 及 peer PD/IHR 已给原 \(\beta_c\) 下任意确定诱导子图／固定互补自旋的唯一性和完整平面条件乘积。它们的强范围在 FE §9.1 完整归还；不将原耦合唯一性直接用于随机 \(D\) 上的 \(2\beta_c\)。

令 \(\Omega_R=[-R,R]^3\cap\mathbb Z^3\)、\(H_R=H\cap\Omega_R\)。对 \(i\in H_R\)，令 \(n_R(i)\) 只数连到 \(H\setminus H_R\) 的边，\(h_R(i)=\beta_c n_R(i)\)。**通向真实平面的边不计入这个壳。** 令 \(f_{R,x}(A)\) 为 \(A\subset H_R\) 上耦合 \(2\beta_c\)、场 \(2h_R\) 的有限自由 Gibbs 磁化，缺失根取零。

在原较大自由盒内施加真实反对称物理场
\[
 \exp\!\left[\sum_{i\in H_R}h_R(i)
                    (\sigma_i-\sigma_{\theta i})\right].
\]
给定有限 \(D\) 后，它只为 q-sector 加非负场。比值 \(Z_q^{2h_R}(D)/Z_q^0(D)\) 随域增加，证明用正场磁化的参数积分，不能仅比较两个配分函数的大小。原基准域 FKG 因而把基准平均推到这个实际 tilted law。

物理反射加全局翻转给倾斜态的 \(E q_x=E\sigma_x\)。所有物理场均位于 \(\Omega_{R-1}\) 外；给定外自旋后的内盒仍是原零场 DLR 核，由全 plus 边界支配。先固定 \(R\)，再送外自由盒趋于无穷，得到 FE7：
\[
 \boxed{E_\rho f_{R,x}(D\cap H_R)
       \le m^+_{\Omega_{R-1}}(x).}
\]
这一步才把原 \(\beta_c\) 的临界磁化信息接到实际随机域的 \(2\beta_c\) 问题。它没有给有符号物理场错误套用正场 GKS，也不要求 tilted 域律自己另有 FKG。

## 3. 绝对残差与条件唯一性

令 \(\mathcal D_R=\sigma(1_{\{x\in D\}}:x\in H_R)\)。对固定有界局部函数 \(F(q_S)\)，定义 sign-only 振荡
\[
 \alpha_x(F)=\sup |F(q_x=+1,q_{S\setminus\{x\}})
                    -F(q_x=-1,q_{S\setminus\{x\}})|.
\]
它只比较存在坐标的正负符号；不把 \(0\leftrightarrow\pm1\) membership 变化算入。因此 \(q_x^2\) 的此振荡为零。

给定完整 agreement 信息和外 q 符号，内 active 图的边界场绝对值至多 \(2h_R\)。共同 uniform 的有限热浴单调耦合将任意两个这样的核夹在正负极端核之间。对非单调 \(F\)，使用全部边界核的期望区间直径，不能直接比较两端的 \(F\) 期望。所得直径至多 \(\sum_x\alpha_x(F)f_{R,x}(D\cap H_R)\)。

对任意有界、完整 \(\mathcal T\)-可测的实 \(W\)，条件 tower 恒等式和范围协方差界给 FE23：
\[
 \boxed{
 2E\left|\operatorname{Cov}(F,W\mid\mathcal D_R)\right|
 \le\frac{\operatorname{osc}(W)}2
       \sum_{x\in S}\alpha_x(F)m^+_{\Omega_{R-1}}(x)
 \longrightarrow0.}
\]
\(W\) 不必局部或位于盒内。绝对值、二倍常数和源振荡均保留；无需一般不成立的条件 tail 交并交换。

在任一固定 \(D\) 图，最大 plus state 的磁化由同一 \(f_{R,x}\) 支配。平均后由 FE7 和原磁化趋零得到每个根的 plus 磁化几乎处处为零。格点可数，取共同满概率集合；plus/minus state 的单调耦合在所有点一致，所有 Gibbs state 夹于二者，故唯一。

于是存在可测的唯一 q kernel \(\nu_D\)，实际条件 DLR 将
\[
 \boxed{\mathcal L(q,t,\sigma_P\mid D)=\nu_D\otimes\lambda_D}
\]
识别为真正的条件乘积，其中 \(\lambda_D\) 仍为原样本的实际 agreement 条件法。**本批没有另证 agreement 图的 Gibbs 唯一性，也没有声称 disagreement 图无无限连通分量。** 结论只对原 \(\rho\)-几乎处处成立，不对每个确定域成立。

## 4. 原正响应现在由全部揭示穷尽

取非负有限上源 \(Q_U=\sum_x u_xq_x\)、\(Q_V=\sum_xv_xq_x\)，以及有限非负组合的偶平面单项式 \(W\)。原平面条件协方差记为 \(v_{UV}\)，定义
\[
 B_W=-\operatorname{Cov}(v_{UV},W)
     =-2\operatorname{Cov}(Q_UQ_V,W)\ge0.
\]
沿 DR 的原 membership 揭示，\(p_k\) 是实际条件概率；\(\delta a_k\ge0\) 为 \(E(Q_UQ_V)\) 的增加，\(\delta c_k\ge0\) 为 \(E(W)\) 的减少。FE27 将旧 DR 完整式中的残差消去，得到 FE29：
\[
 \boxed{B_W=2\sum_{k\ge1}E[p_k(1-p_k)\delta a_k\delta c_k].}
\]

确定穷尽或只用已揭示 membership 和独立种子的合法适应穷尽都成立。有限或几乎处处有限停止仍只给下证书；不把它写成已穷尽。非负 bulk source-pair masks 的逐项推广也成立，不能由 PO 的 signed source-index PSD 推出任意 signed reveal 的各项为正。

若有限 prefix 恰好揭示 \(H_R\) 全部 membership，记其和为 \(C_R\)，则
\[
 0\le B_W-C_R\le
 \frac{\operatorname{osc}(W)}2
 \sum_x\alpha_x(Q_UQ_V)m^+_{\Omega_{R-1}}(x).
\]
这是本批可直接用于截断的实际误差；没有另换先验、分母或 conditional law。

## 5. 增长源必须保留的费用

对原幂规范的固定紧支撑非负 bulk profiles 和二维 plane profile，取
\[
 Q_{U,a}=c a^{3-\Delta}\sum_x f(ax)q_x,\quad
 Q_{V,a}=c a^{3-\Delta}\sum_x g(ax)q_x,\quad
 T_a=c a^{2-\Delta}\sum_{z\in P}h(az)\sigma_z,\quad W_a=T_a^2.
\]
有限格点计数给两个 bulk 系数 \(\ell^1\) 范数各为 \(O(a^{-\Delta})\)，而 \(\operatorname{osc}(W_a)=O(a^{-2\Delta})\)。因此 FE34 是
\[
 \boxed{0\le B_{W_a}-C_{R,a}
 \le C a^{-4\Delta}\max_{x\in S_a}m^+_{\Omega_{R-1}}(x).}
\]
若源半径为 \(K_a\)，\(R-1-K_a\ge r\)，则右侧磁化至多
\(M(r)=m_{\Omega_r}^+(0)\downarrow0\)。可以非定量地选择 \(r(a)\) 使
\(M(r(a))\le\varepsilon_a a^{4\Delta}\)，其中 \(\varepsilon_a\downarrow0\)，再令
\(R(a)\ge K_a+1+r(a)\)。

这个全实 mesh 的对角选择没有证明源尺度、多项式或对数 reveal 半径。若另除实际标准差，仍须把它保留在误差分母内并另行支付。级数穷尽也不阻止所有规范化项在宏观极限变小。

## 6. 本批审查、归属与提交合同

| 对象 | 实际最终 Git blob | 角色 |
| --- | --- | --- |
| FE credit v2 完整主稿 | 472d046e9bea742c81ca75decdf775766e6328f4 | root 与 audit_geometry 共同形成，geometry 写出完整证明 |
| 完整独审，204 LF / 20,177 bytes | 0384c53cbac44f8f30c4db7947c8de780c244759 | audit_response 未参与形成，完整非贡献者 PASS |
| 形成及实际作者接收 | eaa9a286f3dddb47ee5180e76f09af4785bea3cb | geometry 全文读独审并无保留接受，不增加独审票 |
| 相邻来源审计 | 4d344a579337cb5adaa53112b3fdbc9115409ea6 | audit_scale 的实际来源读域，非 FE 数学票 |

Root 完整读数学 v1，读回 v2 来源增补、完整独审和最终 handoff，并采用全部限定；作为贡献者不供应第二张独审票。独审者曾见方向概要，但未参与候选形成；准确称为非贡献者审查，不声称盲审。FE v2 只补归属和已发布 DR 身份，FE1–35 与 v1 证明不变。旧 IF、PD/IHR、ADS、CC/DR 和通用单调耦合均保留最强已有范围。

[来源账](../input/source-016.json)、[总形成记录](../msg/batch016-formation.md)和[清单](manifest-016.json)绑定实际字节。数学程序、模拟、枚举、CAS 和旧 checker 重跑均为零；uv 仅用于文档和字节身份。全部写入只限本 unit，新 batch017 候选不在本批白名单。发布将基于当时 fresh main 覆盖这些明确路径，保留其他 unit、所有 348 个旧非 README blob 和 README 从 Batch 015 开始的完整历史；实际提交和核验由后续回执记录，不预造提交号。

## 7. 接续的实质问题

本批付清了“完整揭示是否遗漏一个无限域残项”。下一关键不等式是原模型、正确规范下的正宏观响应下界，或能支付同一非高斯结论的其他机制。固定尺度严格正、一个随尺度衰减的显式下界、几乎处处条件唯一性、非定量穷尽和条件于 Gaussian 分支的排除接口，都不能单独替代它。

同样仍须建立固定指数和振幅、全部实格距同一场律与全部 Schwartz 混合矩、非高斯性、完整 OS／聚类、平滑分离点核和全部有限像 Möbius／SCT 协变。对其他 unit 的新结果，继续按其实际假设、完整证明与来源判断；本批局部闭合没有升级原联合命题的状态。
