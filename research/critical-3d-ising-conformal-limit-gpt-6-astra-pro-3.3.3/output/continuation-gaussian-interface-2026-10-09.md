# RG/BS/RH 接续：完整 quotient、固定 profile 与真实偶源 Hessian

2026-10-09 UTC。Unit：**Ising 3.3.3**。本批采用 [RG](../work/raw-gaussian-to-allocation-interface.md)、[BS](../work/bulk-small-dose-and-source-adapted-bsc.md)、[RH](../work/raw-even-posterior-and-source-hessian.md) 及三份完整非作者审稿，均 **PASS、0 必改**。原始非高斯共形标度极限问题仍 **OPEN**。

本批完成两类此前分开的支付：对完整物理 quotient，原 QAB 定理给出更强的 bulk 后验界，并支付一个固定 Gaussian profile 的精确窗口偶源预算；对原始单自旋 Gaussian 记录，新的方差损失论证支付 raw 偶源和源倾斜 Hessian 的绝对二阶矩，新 PFT 输入进一步支付中心化 Hessian 的小强度缺陷模量。两类观察法则、两种时间参数和各自尺度量词保持分开。

## 1. 主要结果与量词

| 已审结果 | 实际量词 | 仍未得到 |
|---|---|---|
| RG7–9 的奇源乘积近似 | 原 UC 假设、两独立原始记录及其合法 allocation quotient；\(0<t\le1\) | 隐藏共同符号的独立化、偶源 Hessian 的消去 |
| BS11–12 的完整 bulk quotient 后验 | 原完整 Gaussian 源；同一 SQ 的尾部；每个固定有限 L、所有 \(0\le t\le L\) 与所有确定性有限/可数窗口 | 由 quotient 上界反推 raw 上界 |
| BS19 的固定 profile 偶源预算 | \(u=\nu=w/\lambda\) 固定，原 SQ 尾部，所有 \(0\le\tau\le1\)、每个窗口自己的 \(\mathcal A_{\nu,I}\) | 一般 WA0、宏观大小的 source witness |
| RH5/14 的 raw 绝对预算 | 非负源与有界自旋协方差观察算子；原完整 bulk 在每个实 \(R\ge1\)、所有 \(t\ge0\) | 随 R 衰减的空间因子 |
| RH19 的完整四阶张量接口 | 每个固定实 R、完整原记录、\(0<t<1\) | 未给上界的四阶张量自动消失 |
| RH20–21 的中心化 Hessian 近似 | PFT 原 SQ、其原小强度区间和原 \(e_R\) | 绝对 Hessian 随缺陷消失、线性 PF18 或一般 WA0 |

RG 的完整分子/FQP 推论仍有效，BS 在同一 bulk 几何里给出更强后验界。RG/BS 冻结时对 PF17 或 raw Hessian 的历史待办，由本批 RH 的明确后继结论更新；原冻结正文不改写。

## 2. 保持同一个源和正确的观察法则

在原临界零场自由三维最近邻态上固定
\[
w_x=e^{-|x|^2/(2R^2)},\quad X=\sum_xw_x\sigma_x,\quad
V=EX^2,\quad F_x=EX\sigma_x,\quad
\lambda=F_0,\quad \nu_x=w_x/\lambda,\quad W_j=\sum_xw_x^j.
\]
源始终遍及全格点，观察窗口不截断或重新归一化 X。对第二个独立原自旋场及其源 \(X'\)，令 \(q_x=\sigma_x\sigma'_x\)，保留原 allocation 源
\[
d(q)=E(XX'/V\mid q),\qquad m(q)=E(X^2/V\mid q),\qquad Ed=0,\quad Em=1.
\]
原 raw 观察为两个独立 Gaussian 记录 \(Y_x=\sqrt{t\nu_x}\sigma_x+Z_x\) 与 \(Y'_x\)。完整物理 quotient 保留 \((|Y_x|,|Y'_x|,\operatorname{sgn}Y_x\operatorname{sgn}Y'_x)\)。PAI 已证明它在给定完整 q 后是逐坐标的 allocation-only 核，且源插入保持同一 Markov 性。q 本身的格点坐标不独立；所有大小信息也没有被删去。

仅保留符号乘积时，其 reliability 是
\[
\eta(\rho)=[2\Phi(\sqrt\rho)-1]^2.
\]
它与 full-magnitude 正分子中 \(e=b(\rho)^2\) 的大小平均不同。更不能将较少信息的 quotient 当成 raw 双记录。

## 3. RG：合法奇源近似和偶源的精确曲率项

令 \(\mu_t(Y)=E[X\mid Y]\)，\(P_t=E\mu_t^2\)。UC 的已证真实 \(L^2\) 估计满足 \(\|\mu_t-\widehat\mu_t\|_2\le\sqrt{13}\,t^2\sqrt V\)，FD 的实际 sourced-current 恒等式给 \(P_t/V\le t\)。对任意 PAI 合法 quotient 或其 garbling \(\mathcal O\)，
\[
E[d\mid\mathcal O]
=E[\mu_t(Y)\mu_t(Y')/V\mid\mathcal O].
\]
在两个独立副本之间分解乘积误差，再用真实条件期望收缩，RG 证明
\[
\left\|E[d\mid\mathcal O]
-E[\widehat\mu_t(Y)\widehat\mu_t(Y')/V\mid\mathcal O]\right\|_2
\le2\sqrt{13}\,t^{5/2}+13t^4.
\]
线性投影版本另有 \(2t^2\sqrt{J_3+2t}\) 的误差。投影本身保留在真 quotient 法则中；跨坐标的共同方向信息不能任意删掉。

偶源则是
\[
E[m-1\mid\mathcal O]
=E[(E[X^2\mid Y]-V)/V\mid\mathcal O].
\]
用原源倾斜 \(dP_h/dP=e^{hX}/Ee^{hX}\) 的真实输出似然，RG11 精确识别
\[
H_t=\left.\partial_h^2\log
\frac{E[e^{hX}\mid Y]}{Ee^{hX}}\right|_{h=0}
=\operatorname{Var}(X\mid Y)-V,
\quad E[X^2\mid Y]-V=\mu_t^2+H_t,\quad EH_t=-P_t.
\]
所以只用 \(\mu_t^2\) 会连均值都不正确。新 RH 在下文支付的是这个确切 H，而非另一个四阶符号假设。[完整 RG 审稿](../work/review-raw-gaussian-to-allocation-interface.md)核实两副本乘积、源倾斜、时间/profile 映射和完整分子/分母接口。

## 4. BS：完整 quotient 与每个窗口自己的偶源系数

BS 使用已完整审阅的 QNB/QAB 强弱精度桥。弱物理精度为 \(t\nu_x\)，强端必须是 \(36t\nu_x\)。令 \(k=36^2=1296\)，强端大小平均的可靠性平方为 \(e_x\le kt^2\nu_x^2\)，并保持
\[
s_x=F_x^2/V,\quad A_I^+=\sum_Ie_xs_x^2,\quad
T_I^+=\sum_Ie_xs_x,\quad J_I^+=\sum_{x,y\in I}e_xe_yG(x-y)^2.
\]
当强端逐点精度不超过 \(1/2\) 且 \(J_I^+\le1/2\)，QAB 的实际完整后验定理给 \(J_o\le112A_I^+\)、\(J_e\le20(T_I^+)^2\)。它已支付全部 source-coefficient 次数与真实分母，不能用弱端分子代替。

旧 WS 在每个实 R 给
\[
w_x\lambda\le F_x\le\lambda,\qquad \lambda W_2\le V\le\lambda W_1.
\]
其下界是原无限态全 Gaussian 卷积的 cosh 配对，不能提前套到任意有限自由盒。对实际自旋协方差 \(C_\nu=D_{\sqrt\nu}GD_{\sqrt\nu}\)，加权 Schur 与原 source-covariance block 给
\[
0\preceq C_\nu\preceq I,\qquad \sum_x\nu_xF_x^2/V\le1.
\]
因此
\[
J_I^+\le k^2t^4W_2/\lambda^3,\quad
T_I^+\le kt^2/\lambda,\quad A_I^+\le kt^2\lambda/V.
\]
固定有限 L，只要 \(\lambda\ge72L\) 及 \(k^2L^4W_2/\lambda^3\le1/2\)，这些就是每个实 R 的明确有限条件。原 SQ 上 \(\lambda\ge cR^{3/2}\)，故条件最终对所有 \(t\in[0,L]\) 和所有 I 同时满足：
\[
\boxed{J_o(Z_I(t))\le C_Lt^2R^{-3},\qquad
J_e(Z_I(t))\le C_Lt^4\lambda^{-2}.}
\]
这是 quotient 后验的上界，不要求缺陷趋零。

为支付精确窗口，保留
\[
\mathcal A_{\nu,I}=\sum_{x\in I}\nu_x^2F_x^4/V^2.
\]
先对同一窗口用 Cauchy，而非先放大所有 source 项，得到
\[
(T_I^+)^2\le(\sum_Ie_x)A_I^+
\le k^2t^4(W_2/\lambda^2)\mathcal A_{\nu,I}.
\]
原 SQ 上 \(W_2/\lambda^2\) 有一致上界。另取 \(\kappa=\pi e/2\)，物理强度 \(t=\kappa\sqrt\tau\)。\(\eta(\rho)\ge2\rho/(\pi e)\) 对 \(0\le\rho\le1\) 成立，故符号乘积可再经独立翻转，精确退化到固定 profile 的 BSC：
\[
P(\xi_x=y\mid q)=\tfrac12(1+\sqrt\tau\,\nu_xyq_x).
\]
这一步避免沿随 t 改变的 profile 使用固定-profile 公式，并保留全部原源。于是
\[
\boxed{E|E[m-1\mid\xi_I]|^2\le K\tau^2\mathcal A_{\nu,I},
\quad0\le\tau\le1,\quad R\text{ 在原 SQ 的同一尾部}.}
\]
每个确定性有限/可数 I 用自己的系数，零窗口和零强度自然给零。BS19a 还给 \(\sum_i u_i^2\le K_0\) 的 copied profiles 推论，但常数和强度范围依赖 \(K_0\)，不能把这个条件从一般 WA0 中省略。

完整窗口的系数满足
\[
W_6/W_1^2\le\mathcal A_{\nu,\mathbb Z^3}\le1/W_2,
\qquad \mathcal A_{\nu,\mathbb Z^3}\asymp R^{-3}.
\]
因此其附带 Binder 下界只有 \(cR^{-3}\)。既有 SMC 的同源同 SQ 下界 \(cR^{-2/5}[\log(2+R)]^{-7/5}\) 更强，仍是原前沿；本批没有改善它，也未得到固定正幅度。[完整 BS 审稿](../work/review-bulk-small-dose-and-source-adapted-bsc.md)检查强端36、窗口 Cauchy、额外翻转和全部限序。

## 5. RH 第一层：真正支付 raw 偶源与 Hessian 的增长项

在真实有限零场 pair-Ising 模型上，允许有限个重复物理标签的独立 Brownian 观察 \(S_i=\sqrt{\nu_i}\sigma_{x_i}\)。记
\[
\rho=\|E_0SS^T\|,\qquad B=\sum_i\nu_iF_{x_i}^2,\qquad b=B/V\le\rho.
\]
外部非平凡比较输入是 [Ding–Song–Sun v3，Corollary 1.3](https://arxiv.org/html/2107.09243v3)：在任意实外场下，逐点自旋协方差不超过原零场相关；FKG 给非负性。Root 另核对了有限设置、该陈述及两个短导出，不声称完整审阅论文归纳证明。

RH 对 signed 观察方向用绝对系数二次型，而不把逐项界错写成两个协方差矩阵的 Loewner 比较。沿任意实外场方向积分 log-mgf 的二阶导数，得到一致 subGaussian 代理；第四矩尾积分的常数16进而给
\[
|\kappa_h(X,X,S_v,S_v)|\le19V\rho\|v\|^2.
\]
令 \(D(z)=V-\operatorname{Var}_{z\cdot S}X\)。它全局非负，且 Hessian 算子范数不超过 \(19V\rho\)。在下降方向用二阶 Taylor 上界，便支付整组梯度：
\[
\boxed{\sum_i\nu_i\kappa_h(X,X,\sigma_{x_i})^2
\le38V\rho\,[V-\operatorname{Var}_hX].}
\]
这不是对一个协方差不等式求导来猜测高阶符号。

真实记录满足 \(dY_i=S_i\,dt+dW_i\)。其 posterior 保留原耦合，只加真实输出产生的外场；固定时刻的端点就是原 Gaussian 观察。定义
\[
D_t=V-\operatorname{Var}_tX,\quad H_t=-D_t,\quad Q_t=E_tX^2-V,
\quad c_i=\operatorname{Cov}_t(X,S_i),\quad a_i=\kappa_t(X,X,S_i).
\]
创新 Brownian 下的精确式为
\[
dD_t=\|c_t\|^2dt-a_t\cdot d\widehat W_t,\qquad
dQ_t=(a_t+2\mu_tc_t)\cdot d\widehat W_t.
\]
原 \(P_t=E\mu_t^2=ED_t\le tB\)，且 \(\|c_t\|^2\le B\)。上面的梯度支付给 \(E\|a_t\|^2\le38V\rho P_t\)，于是完整平方增长可以积分，而非留下一个未付生产项：
\[
\boxed{
E(H_t/V)^2\le(19\rho b+b^2)t^2\le20\rho b\,t^2,\qquad
E(Q_t/V)^2\le(38\rho b+4b^2)t^2\le42\rho b\,t^2.
}
\]
所有 \(t\ge0\) 成立；还可分别与1和原 \(X^2\) 方差界取小。通过固定源/观察优先的真实自由盒与完整记录限序，原 \(\nu=w/\lambda\) 在每个实 R 有 \(\rho,b\le1\)，故得到全实尺度的 \(20t^2,42t^2\) 绝对上界，没有空间衰减因子。

## 6. RH 第二层：采用 PFT 后支付中心化 Hessian

并发 [PFT](../work/complete-posterior-fourth-tensor-and-small-strength-budget.md)及其[完整审稿](../work/review-complete-posterior-fourth-tensor-and-small-strength-budget.md)已经证明原完整四阶张量的强收敛，补齐 PF17 的下极限边界。它的实际预算为
\[
\mathcal Q_4(t;I)=\frac1{6V}E\sum_{i,j,k\in I}
|\kappa_4(X,\sqrt{\nu_i}\sigma_i,\sqrt{\nu_j}\sigma_j,
\sqrt{\nu_k}\sigma_k\mid Y_I)|^2.
\]
原 source 和所有重复有序指标保持。PFT 给完整记录及有限窗口上确界 \(\le C_\beta e_R\)，但只在其原 SQ 和 \(0<t\le t_0=\beta/[60(1+\beta)]\)，其中 \(0<\beta\le\alpha_0\le1/64\)，
\[
e_R=\inf_{m\ge2}\{C_m\alpha_0\delta_R^{1/(m+1)}
+C3^{-(2m+1)}\}.
\]
沿明确的同 SQ 缺陷趋零分支才有 \(e_R\to0\)，本批不构造该分支，不假定次数常数有统一增长率。

RH 对偶函数 \(H_I(y)\) 用两次已证的真实输出 Poincaré，保留两个 X 槽。第二个源槽作 Cauchy 时必须补上未观察源尾；其显式误差是 \(26WW_{\rm tail}Q_I\)，在每个固定 R 先穷尽观察才消失。采用 PFT 的真正强张量极限，得到
\[
\boxed{\frac{\operatorname{Var}H_{\rm all}(t)}{V^2}
\le\frac{6t^2}{(1-t)^2}\frac{\lambda W_1}{V}
\mathcal Q_4(t;{\rm all}),\qquad0<t<1.}
\]
这是全实固定半径的完整接口；代入 PFT 小强度预算时保持 PFT 原尺度族。于是
\[
\boxed{E|(H_t+P_t)/V|^2\le C_\beta t^2e_R,}
\qquad
\boxed{E|[E_tX^2-V-(\mu_t^2-P_t)]/V|^2\le C_\beta t^2e_R.}
\]
中心化至关重要：\(EH_t^2=\operatorname{Var}H_t+P_t^2\)，不能宣称绝对 H 随缺陷消失。合法 quotient 推论仍保留真实投影 \(E[(\mu_t^2-P_t)/V\mid\mathcal O]\)。它没有证明 hidden orientations 独立，也没有给一般 WA0 所需的 \(\tau^2\mathcal A\) 空间/时间率。[完整 RH 审稿](../work/review-raw-even-posterior-and-source-hessian.md)核查了两个证明层次及不同限序。

## 7. 采用、原件、并发和下一步

RG 与 BS 的实际作者是 root 和 transport_review；RH 的作者是 transport_review。三份完整非作者审稿均由未参与相应新推导的 foundation_audit 完成。Root 对本批三份主稿与三份完整审稿共1193 LF实际全文阅读，RG/BS 的自检不另算独审；own99 intake134 LF完整阅读不转记为四篇 QNC 原件全读。Root 另读 DSS 上述指定范围。详细作者/审稿来源范围见[采用审计](../input/gaussian-interface-source-audit.md)及[精确清单](../input/gaussian-interface-source-manifest.json)。

本批保存八个冻结包共209件，包括 RG 原24件 v1、其27件 v2、三份完整审稿包和 own99 有界接入。RG v1 的两处原 CR 错字节完整保留；v2 只将两个指定 token 恢复为正确 LaTeX，整篇逆映射已核验，不是数学修订。六份规范主稿/审稿逐字采用，不重写冻结时“待审”或旧待办句。

QNC 已有的 degree-sensitive source cap、强弱分母及 plane 后验改善保持原归属。BS 保留 QAB 的精确窗口 A，而不以 QNC 不同的 \(s_*a\) 代替。PFT 的两层真输入已由 RH 作者和审稿者各自全文核对；Root 的本批采用不冒称更深 DO/SHF/PF 祖先重新全审。另有 PB/QNC 更宽组合的候选正在研究，不预填入本批。

装配初始只读 main 是 cce9f458cf4749f9f6a5b2d727e9d521c6702ce5、真树 e2fb46dc04ff7840bdff043ed5622e3e23511cc1。已发布的 [历史费用批](continuation-history-clock-2026-10-09.md)、PFT、QNC 及所有 peer 叶完整保留；三导航只作可精确逆删的插入。最终依实际父树、非强制 expected-parent CAS、完整真树和逐个完整正文回读核验。[历史批实际回执](../input/gaussian-interface/history-clock-publication-receipt.json)记录已经发生的 07cd29c04594a4b63f3e491799124256b4510a5c 与136件完整回读，本批成功将在真实发生后另行记录。

原[完整题面](../input/problem.md)要求的固定正非高斯振幅、全实网格的唯一纯幂随机分布极限、全部 Schwartz 混合矩、指定 OS/聚类以及完整 Möbius/SCT 协变均未由本批解决。CP 和 KR 的后续实际核心/占据结果已分别完成独审，正在另成自然批；继续支付原模型上的确切余项，不以辅助 Gaussian 或 quotient 的上界替代原联合目标。
