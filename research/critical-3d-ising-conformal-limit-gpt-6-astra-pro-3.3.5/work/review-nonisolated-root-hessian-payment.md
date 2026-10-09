# 开发48：非孤立根 Hessian 正时间费用的完整非作者审查

Ising **3.3.5**。审查人：/root/gram_pair_review40。结论：**PASS，适用于下面三件精确冻结稿的全部 NH1–NH32、未编号证明、来源、历史与范围说明。** 本人未参与 NH48 的作者推导；这是一张新的完整 NH48 非作者数学审查票。此前 MS46、RM47、RV45、GM/HM 等票不因此增加，自然36的报告采纳审查也不是 NH48 数学票。原始三维临界 Ising 非高斯共形标度极限问题仍为 **OPEN**。

来源 companion 为 plain scratch 文件名 batch48-independent-review-source.json。它绑定本文最终身份、完整冻结包、实际读取范围和逐项源身份核验；不预造未知自然批号的 Markdown 链接。root、complex_strip_author 和 complex_strip_author/same_component_moment_check41 都是 NH48 实质作者；作者对子式或完整稿的检查均为零张非作者票。

## 1. 精确对象、本人阅读与审查范围

|冻结对象|字节 / LF / CR|SHA256|Git blob|
|---|---:|---|---|
|batch48-nonisolated-root-hessian-payment.checkpoint.md|26359 / 470 / 0|a3feb2c19e9d5abd7adb387e50828af337846550196ef46a7850580898b5e61e|5a80f20f4e0acaf9ce9d592f4369fcf6e47c089f|
|batch48-nonisolated-root-hessian-payment.source.json|31225 / 443 / 0|e17b147668e2b64b7b7f6edfaeee9741c976d49522db3af86f57059ad6e7644c|27a2132a6ab73a828c84428b15235c45748f486e|
|batch48-nonisolated-root-hessian-payment.freeze.json|19536 / 358 / 0|13f920c5f5f1a23e8796311710f02bbfdeabf737985bd8e5284394bfe4e99079|28d01de4b61c42eba37fcaeaeeb9367019dcf30e|

本人本次完整读取 main 的 1–180 / 181–350 / 351–470、source 的 1–225 / 226–443、freeze 的 1–180 / 181–358，输出全部无截断。先亲读 AGENTS.md 全31 LF；未读 AGENTS2.md 内容。另新亲读 PM 的 1–85 和 275–425、GN 的 82–166、PF 的 138–224；这些是有界补读，不称新全文读取其857、449或251 LF。

本人此前已完整独审并最终全文读回 MS46 五件1288 LF、RM47五件2339 LF、RV45五件2682 LF；此处按同一精确身份复用。本人旧有 NL180、RP266、PM857、CV494 等完整读取，以及 NW、DE、FD 和官方 DSS/ADC/ADS 的各自有限读取范围，仍保持各自原始边界。RM47中本人读完并核定的 FE/ID 六原件及固定 R 传递可复用。没有把 root、作者或 child 的阅读借作本人行为，没有重新声称这些祖先全部在 NH48 中读了一遍。

以下给出足以复核常数、原模型、源与极限次序的手算审查。完整包的其他正文也已读；不是只从公式列表投票。

## 2. NH1–NH5：支撑、原源与有限实际实验

有限零场铁磁图、非负完整源、有限率及一个物理顶点一个观测坐标是适用范围。若 \(F_i=0\)，该顶点所在的正耦合连通分量没有源权重，与有源分量独立；输出可以保留，但所审源函数对其场导数为零。若 \(w_i=0<F_i\)，适配不等式强制 \(q_i=0\)。因此所有有效导数确实落在 \(I_*=\{q_i>0,F_i>0\}\)，不能把任意大的无源观测率放入 \(\rho\le\alpha\) 的估计。

在这个块上，原 RM Schur 论证给 \(\rho\le\alpha\)。DSS 的逐项协方差上界与 FKG 的非负性允许先取测试向量的绝对值，再使用零场块的算子范数；没有推出 \(\operatorname{Cov}_h(s)\preceq G_s\) 的 Loewner 比较。有限全向量的源外独立块虽可有更大算子范数，NH 中的梯度、Hessian、交叉项在那里都为零。被观测的有源根满足 \(q_k\le\rho\)，且由 \(F_k\ge w_k\) 有 \(q_k\le\alpha\)；未观测根的该方向为零。

NH3 保留原 \(Q_{X,k}\)、两端点、归一化有限域及 singleton 系数。特别是
\[
a_k=F_k-w_kr(0)^2=F_kp_k,\qquad
A_k=\operatorname{Cov}_h(X,\sigma_k)-w_kr(h)^2
\]
使用完整 \(X\)，并没有先把源限于观测窗。原 MS/RV cap 为 \(0\le A_k\le a_kv_k\le a_k\)。\(F_k=0\) 时不定义除以 \(F_k\) 的通道法则。

NH4 的一个原自旋配置和共同 Brownian record 给真正的后验，因 \(\sum_iq_i\sigma_i^2\) 为常数，似然中的二次项不改变场 Ising 权重。实际生成元是 \(\mathcal L=\Delta_z/2+m_s\cdot\nabla_z\)，没有另换独立 Gaussian 外场或副本实验。NH5 的根漂移与 singleton 漂移按同一实际创新相抵消，是旧 MS/RM 等式的正确复用。

## 3. NH9–NH13：同一个缺口支付两行

用规范化域求和，删根插入给
\[
r=(\nu\cosh H_k)^{-1},\qquad d\pi=r\cosh H_k\,d\nu .
\]
因此 \(\pi\tanh H_k=m\)、\(\pi\operatorname{sech}H_k=r\)，且两坐标平方和逐配置等于1。于是
\[
\operatorname{Var}_\pi Z_1+\operatorname{Var}_\pi Z_2
=1-m^2-r^2=d,\qquad A=w_kd+E=D+E.
\]
NH10特意把 \(d_0=D(0)\) 与未乘 \(w_k\) 的 \(d\) 分开，后面的常数均依此使用。\(e_0=F_k-w_k\ge0\)，\(a=d_0+e_0\)，无源根不需要除以 \(w_k\)。

对任意 out 自旋观测，条件根期望给第一行 \(u=\operatorname{Cov}_h(\sigma_k,s_{\rm out})\)；而 \(\pi(Z_2s_{\rm out})=r\nu(s_{\rm out})\) 给第二行 \(v_*=r\delta_{\rm out}\)。分别用协方差 Cauchy–Schwarz 和同一 posterior marginal 的算子界，再将两个方差相加，得到
\[
W_*=\|u\|^2+\|v_*\|^2\le\rho d.
\]
该求和没有独立性假设。两方差也正好是根全方差减条件方差、条件方差减 \(r^2\)；中间条件方差消去后才做上界。

直接由有限 filtering，
\(\mathcal Lv=-q_kv^2-\|u\|^2\) 和
\(\mathcal Lr^2=-q_kr^2v+\|v_*\|^2\)。
相减即 NH13 的 \(K_D=q_kvD+w_kW_*\)；对完整余源 \(Y=X-w_k\sigma_k\) 的协方差使用旧生成元则得 \(K_E=\sum_iq_i\operatorname{Cov}_h(Y,\sigma_i)C_{ki}\)。加回后与 NH5完全一致。没有对不等式求导。

## 4. NH14–NH19：第四矩、out Jacobian 与根方向

out 测试变量 \(Y=\ell\cdot(s_{\rm out}-\pi s_{\rm out})\) 的对数矩母函数在任意正负 \(t\) 上，其二阶导数都是原完整 Ising 图增加实场后的协方差。DSS/operator cap 因而沿整条直线路径成立；积分两次给 \(\log\pi e^{tY}\le\rho t^2/2\)。这一步不要求把 rest marginal 当作新的 pair-Ising 模型。

两侧 Chernoff 界和尾积分给
\[
\pi Y^4\le8\int_0^\infty x^3e^{-x^2/(2\rho)}\,dx=16\rho^2.
\]
这是手算积分。两个有符号单位方向的中心化乘积，其 \(L^2\) 范数至多 \(4\rho\)，不涉及逐坐标第四矩求和。out 场不显式进入 \(Z_a(\sigma_{\ne k})\)，所以其协方差行的 Jacobian 恰为第三中心矩。由此
\[
\|J_a\|_{\rm op}\le4\rho\sqrt{\operatorname{Var}_\pi Z_a},\qquad
\|\nabla_{\rm out}W_*\|
\le8\rho\sqrt d\sqrt{W_*}\le8\rho^{3/2}d .
\]
这里允许任意有符号测试向量；没有采用第三 cumulant 的符号或 \(Z_2\) 的单调性。

根方向确有显式导数，不能套用 out 公式。重复自旋恒等式和删根量对根场不变，分别给
\[
\partial_{z_k}u=-2\sqrt{q_k}m u,\qquad
\partial_{z_k}v_*=-\sqrt{q_k}(r u+m v_*).
\]
利用 \(r\le1\)、\(|m|\le1\) 以及 \(2|\langle u,v_*\rangle|\le\|u\|^2+\|v_*\|^2\)，得到
\[
|\partial_{z_k}W_*|
\le\sqrt{q_k}(5\|u\|^2+3\|v_*\|^2)\le5\rho^{3/2}d.
\]
out 与根方向正交拼接后的系数是 \(\sqrt{64+25}=\sqrt{89}\le10\)。根行没有被重复放回 out 矩阵；\(q_k=0\) 时没有这项。所有重复指标均原样保留。

## 5. NH20–NH23及NH6：完整漂移梯度常数13

对于全场正函数 \(f\le f_0\) 且 \(\nabla^2\log f\succeq-LI\)，沿 \(\nabla\log f/L\) 位移给
\[
\|\nabla f\|^2\le2L f^2\log(f_0/f)\le(L/e)f_0^2.
\]
最后一步的最大值为 \(\max_{0<x\le1}x^2\log(1/x)=1/(2e)\)。零 cap 的函数恒零；\(L=0\) 的全空间凸且有上界的对数函数只能常数。故没有零分母或对零函数取对数的问题。

每个有限正 current summand 的对数 Hessian 是两倍“删除后协方差减完整协方差”，下界为 \(-2\rho I\)。正和的对数 Hessian 额外产生梯度的 PSD 协方差。因此 source-spin covariance 和被标记的非孤立正和都可使用该下界；这里仅用两个协方差分别 PSD，从未假设其差 PSD。对 \(D\) 使用根单源的原非孤立表示和 RV cap \(D\le d_0v\le d_0\)，无需假设这个辅助单源本身满足 NH1。

于是
\[
\|\nabla D\|\le\sqrt{2\rho/e}\,d_0,\quad
\|\nabla v\|\le2\sqrt\rho,\quad
\|\nabla K_D\|
\le(\sqrt{2/e}+12)\rho^{3/2}d_0
\le13\rho^{3/2}d_0.
\]
最后一个数值不等式只用 \(e>2\)。这也解释了为何不能遗留 \(\sqrt{w_ka}\) 型项。

\(K_E\) 是非负 covariance-product 正和，其对数 Hessian 下界 \(-4\rho I\)。DSS逐项上界给 \(K_E(h)\le K_E(0)\)，而完整源适配逐项给
\[
K_E(0)=q_ke_0+\sum_{i\ne k}q_i(E_0Y\sigma_i)G_{ik}
\le(\alpha+q_k)e_0\le2\alpha e_0 .
\]
未观测源顶点仍在最后的非负源和中。故 \(\|\nabla K_E\|\le4\alpha\sqrt{\rho/e}\,e_0\)。结合 \(\rho\le\alpha\)、\(d_0+e_0=a\) 即
\(\|\nabla K_k\|\le13\alpha\sqrt\rho\,a_k\)。
\(w_k,d_0,e_0,K_E(0)\) 的全部零情形均可先删去恒零函数；无需延拓未经证明的对数公式。

## 6. NH7–NH8及NH24：Bochner符号与真正时间积分

设 \(g=\nabla A\)、\(H=\nabla^2A\)。生成元漂移的 Jacobian 是 posterior covariance，所以对精确等式 \(\mathcal LA=-K\) 求导给
\[
\mathcal Lg=-\nabla K-C_hg,\qquad
\mathcal L\|g\|^2=\|H\|_{\rm HS}^2-2g\cdot\nabla K-2g^{\mathsf T}C_hg .
\]
协方差项的负号正确；积分后把它移到 Hessian 积分右端时为正号。零场全局 spin flip 给 \(g(0)=0\)。有限图上的有界自旋、有限率及有限时间保证所用 Itô 期望真实成立。

旧 RM 的同一 \(b_k=\alpha+q_k\) 给终端梯度平方上界 \(4\rho a_k^2(1-e^{-b_kT})\)，及积分界 \(a_k^2m_k(T)\)。交叉项用 NH6 和对时间及实际输出的一次 Cauchy–Schwarz：
\[
2E\int_0^T g\cdot\nabla K
\le26\alpha\sqrt\rho\,a_k^2\sqrt{T m_k(T)}.
\]
剩余协方差项至多 \(2\rho a_k^2m_k(T)\)，正好得到 NH8。\(m_k\) 是两条已经成立的积分界的最小值；没有从漂移上界直接微分出梯度界。\(b=0\) 的 \(\psi_b=0\)、\(T=0\) 和 \(\rho=0\) 都有正文所给的正确零解释。

## 7. NH25–NH26：原均值的位置与概率平方

直接对同一 \(R_C^2\) 两次求导：
\[
\nabla^2 R_C^2=R_C^2(-2\mathsf B_C+4d_Cd_C^{\mathsf T}).
\]
乘 \(F_k\phi_k\) 并取原 \(Q_k\) 均值即 NH25。于是 Hessian 平方除以 \(4F_k^2\) 后，正好支付
\[
E\int_0^T\left\|
E_{Q_k}\!\left[R_C(h)^2\phi_k(C)
(\mathsf B_C(h)-2d_C(h)d_C(h)^{\mathsf T})\right]\right\|_{\rm HS}^2du .
\]
右端为 NH8方括号乘 \(p_k^2/4\)。均值始终在平方内；没有改成 \(E_Q\|\cdot\|^2\)、独立观测副本或新的固定-component上界。移动协方差差和 score 外积都保留，亦没有给 mixed-field \(\mathsf B_C\) 加 PSD 或逐项符号。

原校准下 \(b_k\le2\)、\(m_k(T)\le4T^2\) 使 NH8三项依次不超过 \(8T\)、\(52T^{3/2}\)、\(8T^2\)，所以 NH26正确。它是正时间积分，且保留一般可能非零的初始 Hessian 所需的线性小时间项；没有声称普遍的 \(O(T^2)\) Hessian 积分。

## 8. NH27–NH30：完整四阶张量的独立伴随上界

对未删 singleton 的完整 \(c_k\)，旧 filtering 仍给 \(\mathcal Lc_k=-J_k\)。FKG/DSS及同一完整源适配给
\[
0\le J_k=\sum_iq_ic_iC_{ki}\le\alpha c_k\le\alpha F_k.
\]
\(J_k\) 的正 covariance-product 表示有 \(-4\rho I\) 的对数 Hessian下界，故梯度平方常数 \(4/e<2\)，从而正文的
\(\|\nabla J_k\|\le\sqrt2\,\alpha\sqrt\rho\,F_k\) 成立。

对 \(c_k\) 复用 capped-energy 与条件指数持留，得 NH28所用两条梯度界；再应用同一 Bochner 等式，交叉项系数为 \(2\sqrt2\)。\(\partial_{z_i z_j}c_k=\sqrt{q_iq_j}\kappa_4(X,\sigma_k,\sigma_i,\sigma_j)\) 包括所有重复物理标签。这个伴随上界没有 \(p_k^2\)；其源归一化为 \(F_k^2\)。

原校准有
\(\sum_kq_ka_k^2\le\sum_kq_kF_k^2\le\sum_kw_kF_k=V\)。
取 \(\alpha=1\)、\(m_\alpha(T)\le2T^2\) 后，NH28三项依次为至多 \(4T\)、\(4T^{3/2}\)、\(4T^2\)，得到 NH30；对非孤立式求根和给 NH29。率、\(\lambda_R\)、完整 \(X_R\) 和 \(V_R\) 没有换成窗口或删域版本。

## 9. 第7节：固定 R、真正输出密度与 Fatou 的方向

本人按已完整审过的 RM47 固定 R 接口检查这个二阶传递。对于固定有限导数指标，完整 covariance 的二阶导数是有界固定源的有限次 conditional moments；singleton 的导数也是删除根的归一化 tilted moments。源和场的 \(\ell^1\) 尾、正分母及 RM 的整条路径指数包络，足以使这些有限指标量在 genuine free boxes 与有限观测窗中收敛。

同样，在有限正 current 表示中，\(R_C\) 与每个固定坐标的前两阶导数有仅依赖固定 R 场范数的共同界；原 complete component 法则及有限孔洞 tilted expectations 先识别均值，再取平方，与直接 spin-moment 识别相符。没有对无限 partition function 作商或先定义未知的 countable SDE。

具体上界在共同 Wiener 参考空间把终端实际密度乘到整个非负时间积分上。先固定有限导数对集合、观测窗和 T，穷尽自旋盒；再穷尽观测窗；每步 Fatou 都给“极限积分不超过有限近似积分的下极限”。随后增加非负坐标和与根和。密度正是 \(e^{-T\sum q/2}\mu^f(e^{h(T)\sigma})\)，不由独立 Gaussian 外场代替。得到的是每个固定实数 \(R\ge1\) 的实际 complete-record 上界，既不声称统一 R 的收敛速度，也没有把 Fatou 反向使用。

## 10. NH31–NH32：PM原移动源、原V及有限窗下极限

本人补读 PM1–4的实际 Brownian桥充分统计量论证，以及 PM17–24的全部窗口接口。NH的 \(O_u/\sqrt u\) 与PM的固定时间 Gaussian record具有同一后验；整段路径不额外提供自旋信息。因此 NH在实际时间积分中的 cumulant 是 PM19要求的对象。

在 \(I_*\) 上，适配给 \(\mathsf Af\le f\)。分组 Neumann级数
\[
b_T=\sum_{n\ge0}T^{2n}\mathsf A^{2n}(f-T\mathsf Af)\ge0,\qquad
f-b_T=T\mathsf A b_T\ge0
\]
在 \(0<T<1\) 收敛，所以 \(0\le b_T\le f\)。源外独立块的 \(f=0\)，原完整 resolvent在那里严格给 \(b_T=0\)；无需把那些块的算子范数也压至1。NH31的zero extension确为原 resolvent。

由 \(\sqrt{q_i}(b_T)_i\le q_iF_i\le w_i\)，两固定端点满足
\((1-T)w\le w_{Y_0}\le w\)，且
\(Y_u=(1-u/T)Y_0+(u/T)X\) 就是 PM的原终端/窗口依赖源族。\(Y_0\) 的适配常数可取 \(\gamma=(1-T)^{-1}\)，source-active块不变；为固定新 observable应用NH28不会改变自旋法则、实际输出、率或原 \(V\)。

对任一端点的根和，仍用 \(\sum q_kF_{Y,k}^2\le V\)，得到正文 \(\Phi_\eta(T)\)。逐实际输出只用源线性和张量范数平方的凸性，随后用 \(u^2\le T^2\)：
\[
\frac1{2VT^3}\int_0^T u^2 E\|\kappa_4(Y_u,s,s,s)\|_{\rm HS}^2du
\le\frac{\Phi_\gamma(T)+\Phi_1(T)}{2T}.
\]
展开即 NH32的 \(2\{(\gamma+1)(1+T)+(\gamma^{3/2}+1)\sqrt T\}\)。因子 \(1/(2VT^3)\) 确为 PM19的 \(3/(6VT^3)\)，不是被换成端点源方差。全程没有要求两端点的 mixed-field cumulant有序。

原无限自旋态先固定 \(R,T,I\)，按PM已经展示的有限信号混合支配收敛传递；\(\lambda_R\) 不变。之后对任意窗口穷尽，只对每个原窗口预算及其下极限作绝对上界。没有证明预算收敛，也不把窗口-dependent source拿出极限或换成 complete-record tensor。\(0<T\le\tau<1\) 时常数与尺度无关，但 \(T\downarrow0\) 的上界趋于4；它没有变成 \(C_\tau J_3(R)\)。

## 11. 开放边界、来源历史与最终票

全部零源、零率、零 \(a_k\)、零 \(d_0/e_0\)、零 \(K_E(0)\)、零有效算子和重复标签情况都已按正文审查。有限图无需森林条件；原根标记始终只取非孤立事件，不推广为任意 current mark。GN补读显示旧 hard-record标量费用不同；PF补读确认点时初始 \(J\)-相对预算及 lower-limit警告未被新绝对积分取代。NH的 Bochner、current正和、capped-score和固定R机制分别归属原祖先；新步骤与其实际付掉的漂移梯度相匹配，不作全仓库或外部优先权断言。

NH29–NH32未证明 \(\sum q_ka_k^2\) 或 \(\sum q_kF_k^2\) 由 \(T_0=6VJ_3(R)\) 支付；所以 RP5、PF18、PM22、CV28仍 OPEN，也不能仅代入这些积分便降低旧 FD/CV 的 \(2t\) 加性余项。HM41/CJN初始斜率、paper-only triangle、后续49实际源Gram与更远路线均排除。正临界幅度、固定纯幂归一化和完整非高斯共形极限尚未解决。

source的26个现行 path/hash记录对25目标、freeze的30个现行记录对27目标均独立核验匹配；freeze列出的26源记录与source精确指针对应。另核定本人复用的RV完整审稿/source和原题，连同本包共31个预存目标。旧420/469/470-before-status版本的无路径身份是明确历史，不冒称恢复；当前主稿两次出现均指同一最终470 LF。

冻结于12:02:38.853635 UTC。main/source保留的“unfrozen/pending”是作者交接前状态，后来的freeze已明确；无需改历史正文。本人的 NH48 阅读发生在三件冻结后。root早期未锁定469版的读、根行探索错误与纠正、冻结构造时Python解析错误及诊断截断，以及作者的CV路由截断与后续补读，都保留在原source/freeze；它们不被抹去，也不改称本人的失败或独立审查。本人本次没有失败调用、数学程序或截断读取。

本次只新增本审稿及其companion；不改任一冻结稿、旧审稿、canonical、指南、其他unit或远端。本稿与companion均须在最后写入后由本人完整读回，正式身份在交接时外部给出。完成此全文审查后的结论为 **一张 NH48 完整非作者 PASS；所有祖先新增票为0，原问题 OPEN。**
