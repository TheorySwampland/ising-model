# 第99批：强弱观察桥与源敏感的完整 quotient 预算

## 当前结论

本批采用 [QNC 完整证明](../../../../work/strong-to-weak-source-coefficient-summation.md)及[完整非作者审查](../../../../work/review-strong-to-weak-source-coefficient-summation.md)。native_query_intake 已独立审完 QNC1–24 与全部未编号证明，PASS、零项必修；两审稿原件于2026-10-09 01:24:15 UTC实际全文读回一致。作者为 review_native_initial_cost 与 root，root 是实质共同作者，不能计独立审查票。

在同一原临界自由 Ising 态、完整 Gaussian 源、原自然平面率以及同一 SQ 上，对任意有限有序高度列表，包括重复和任意远的高度，令 \(S_{2,R}=\sum_j\alpha_j^2\)。若
\[
S_{2,R}^{\,2}=o(\log R),
\]
则原弱观察的完整物理 quotient 满足
\[
\boxed{\quad
\mathcal J_-(d)\le R^{-2+o(1)},\qquad
\mathcal J_-(m-1)\le R^{-5/2+o(1)},\qquad
E_{\mu^-}D_-^{-2}\le R^{o(1)}.
\quad}
\tag{99.1}
\]
这里是真实完整后验及其真实参考密度的负矩，保留全部输出幅值和符号乘积。无需原四阶缺陷趋零；也没有把同 SQ 推广为全部实尺度。

同期 [NCS](../../../../work/nonnegative-source-coefficient-summation.md)／[FQP](../../../../work/full-quotient-posterior-and-source-laws.md) 已先支付该增长预算中的完整后验，本批保留其归属。新进展是源系数对次数的显式控制、密度正项比较，以及与既有 [QNB](../../../near-complete-posterior-continuation/own109-intake/sources/own/work/physical-quotient-negative-moment-bridge.md) 的真实分母负矩桥结合后的更强速率。原始非 Gaussian 共形极限完整联合问题仍为 OPEN。

## 1. 同一个源与真实 quotient

令 \(\sigma,\tau\) 为独立原副本，非负源 \(w\ne0\)，
\[
X=\sum_xw_x\sigma_x,\quad X'=\sum_xw_x\tau_x,\quad
V=EX^2,\quad q_x=\sigma_x\tau_x,\quad
d=E[XX'/V\mid q],\quad m=E[X^2/V\mid q].
\]
在复制坐标 \(i\) 的物理位置 \(x_i\)，使用原噪声
\[
Y_i=\sqrt{\rho_i}\sigma_{x_i}+N_i,\qquad
Y_i'=\sqrt{\rho_i}\tau_{x_i}+N_i'.
\]
商记录为 \((|Y_i|,|Y_i'|,\operatorname{sgn}Y_i\operatorname{sgn}Y_i')\)。每个复制噪声独立；相同物理位置不被删去。给定实际 \(q\)，此商核是条件乘积核。

用两份独立平衡 Gaussian mixture 的产品参考 \(\mu_\rho\)，写
\[
T_i^\rho=\tanh(\sqrt{\rho_i}Y_i)\tanh(\sqrt{\rho_i}Y_i'),\quad
D_\rho=E_q\prod_i(1+q_{x_i}T_i^\rho),\quad
N_{\rho,h}=E_q\!\left[h\prod_i(1+q_{x_i}T_i^\rho)\right].
\]
于是完整有限后验能量为
\[
\mathcal J_\rho(h)=\int \frac{N_{\rho,h}^2}{D_\rho}\,d\mu_\rho.
\]
实际输出法则是 \(D_\rho\mu_\rho\)；没有把这个分母删除或改成标准 Gaussian 参考。

## 2. 新源系数界保留了 \(s_*\)

令 \(F_i=E[X\sigma_{x_i}]\)、\(s_*=\sup_iF_i^2/V\)。对于含 \(n\) 个正式复制标签的子集 \(S\)，原双副本恒等式给
\[
b_o(S)=E[dq_S]=\frac{(EX\sigma_S)^2}{V},\qquad
b_e(S)=E[(m-1)q_S]
=\frac{G_S\,\operatorname{Cov}(X^2,\sigma_S)}V.
\]
[DL](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/allocation-directional-laplace.md) 的 first-root 与 connected two-source 界，包括重复物理标签，给
\[
0\le b_o(S)\le n^2s_*,\qquad
0\le b_e(S)\le n(n-1)s_*\le n^2s_*.
\]
因为系数非负，且 \(n^2\le2^{n+1}\)，
\[
b_h(S)^2\le2s_*\,2^{|S|}b_h(S).
\tag{99.2}
\]
因此平方源系数和可以付给逐坐标权重加倍。没有遗留失控的次数阶乘；空项、错误奇偶项及重复点都被覆盖。这里保留的是 \(s_*a\)，不是 QAB 的更细 \(A=\sum_i e_i(F_i^2/V)^2\)。

令强端可靠度 \(e_i=b(\rho_i^+)^2\)，并取
\[
\theta_i=\operatorname{arctanh}(2e_i),\qquad
\mathsf T=D_{\sqrt\theta}G_ID_{\sqrt\theta},\quad
r=\|\mathsf T\|,\quad H=\operatorname{Tr}\mathsf T^2,\quad
a=\sum_i\theta_iF_i^2/V.
\tag{99.3}
\]
这里的矩阵核是原 spin covariance \(G\)，故 \(H=\sum_{ij}\theta_i\theta_jG_{ij}^2\)；不是 overlap covariance \(G^2\) 的四次核费用。

精确恒等式
\[
\prod_i(1+2e_iq_i)
=\prod_i\sqrt{1-4e_i^2}\,
 e^{\sum_i\theta_iq_i}
\]
与原源系数的非负性给
\[
\mathcal S_h^+:=E_{\mu^+}N_{+,h}^2
\le2s_*E[h e^{\sum_i\theta_iq_i}].
\]
去掉前面不超过一的因子，是因为相应期望非负；不要求有符号的 \(d\) 或 \(m-1\) 逐点非负。

## 3. 正密度和与分母负矩同时被支付

精确强参考密度和为
\[
\mathcal B^+:=E_{\mu^+}D_+^2
=\sum_S e_SG_S^4
\le\sum_S(2e)_SG_S^2
\le E e^{\sum_i\theta_iq_i}.
\tag{99.4}
\]
这一步用 \(0\le G_S\le1\)；不使用四副本乘积场的 Wick 不等式。

DL／NCS 的原 spin Gaussian 比较和带源 resolvent，在 \(r<1\) 时给
\[
\mathcal B^+\le e^{H/[2(1-r^2)]},\quad
\mathcal S_o^+\le\frac{2s_*a}{1-r^2}e^{H/[2(1-r^2)]},\quad
\mathcal S_e^+\le\frac{2s_*ar}{1-r^2}e^{H/[2(1-r^2)]}.
\]
偶源使用连通两源比较，不是两个无关上界相减。重复坐标可用奇异正半定协方差实现。条件为 \(r<1\)，不要求 \(H<1\)。

QNB 在共同退化原输出、带符号源测度和参考测度时，已证明
\[
E_{\mu^-}D_-^{-2}\le(\mathcal B^+)^2,\qquad
\mathcal J_-(h)\le\mathcal S_h^+\mathcal B^+ .
\]
其有限条件是 \(\rho_i^+\le\rho_0<1\)，且
\(\rho_i^-\le6^{-1/(1-\rho_0)}\rho_i^+\)；另取 \(e_i\le1/4\) 以合法定义(99.3)。结合后得到
\[
\boxed{\quad
E_{\mu^-}D_-^{-2}\le e^{H/(1-r^2)},\quad
\mathcal J_-(d)\le\frac{2s_*a}{1-r^2}e^{H/(1-r^2)},\quad
\mathcal J_-(m-1)\le\frac{2s_*ar}{1-r^2}e^{H/(1-r^2)}.
\quad}
\tag{99.5}
\]
负矩是在弱产品 mixture 参考下。取 \(\rho_0=1/2\) 时，精确物理精度比为 \(\rho^+=36\rho^-\)。权重中的额外2仅用于系数估计，不再改变物理信道。

## 4. 原 Gaussian 平面与完整观察

保留原
\[
w_R(x)=e^{-|x|^2/(2R^2)},\quad
\lambda_R=\sum_xw_R(x)G(x),\quad
V_R\asymp R^3\lambda_R,\quad
\lambda_R\ge cR^{3/2},\quad
\Lambda_R\asymp\lambda_R/R
\]
沿同一 SQ 的已证校准。原弱率是
\[
\rho_{j,u}^-=\alpha_j\zeta_R(u)/\Lambda_R,\qquad
\zeta_R(u)=e^{-|u|^2/(2R^2)}.
\]
辅助强率乘36，故 \(S_2^+=36^2S_2\)，平方 Hilbert–Schmidt 费用带固定 \(36^4\)。所有正常数最终吸收这些固定倍数，不把它们误记为1。

原完整空间包络、全平面 Gaussian 求和和 Schur 给
\[
s_*\le C\lambda_R/R^3,\qquad
a,r\le CS_2R/\lambda_R,\qquad
H\le CS_2^2R^3/\lambda_R^2 .
\]
因此更精确的全后验界是
\[
\boxed{\quad
\mathcal J_-(d)\le C\frac{S_2}{R^2}
 e^{CS_2^2R^3/\lambda_R^2},\qquad
\mathcal J_-(m-1)\le C\frac{S_2^2}{R\lambda_R}
 e^{CS_2^2R^3/\lambda_R^2}.
\quad}
\tag{99.6}
\]
逆负矩由相同指数上界控制。这给出(99.1)。

先固定原 \(R\)、原源及观察率，完成自由外盒和可和源恢复。所有有限观察窗的正系数和被上述界统一控制，强端密度／带符号密度形成 \(L^2\) 有界鞅；弱端密度也一致可积、质量为1。负矩的 Fatou 同时证明完整弱密度在其参考下几乎处处正。实际条件投影的 \(L^2\) 收敛支付完整后验。最后才沿 SQ 改变 \(R\)；没有预设无限行列式或把完整 Gaussian 噪声视作 \(\ell^2\) 向量。

任意独立的原高度 metadata 可先条件化再平均；自适应读取自旋或噪声后选高度不在本定理范围。

## 5. 与已有成果的分工

| 已有或本批结果 | 平方预算 | 完整奇源 / 偶源空间上界 | 保留的机制 |
|---|---|---|---|
| 同期 QP／FQP | \(S_2^2=o(\log R)\) | \(R^{-1/4+o(1)}\) / \(R^{-1/2+o(1)}\) | 先有 NCS 正系数和与真实后验完整支付 |
| 第97批 QAB | 小固定强端 \(S_2^+\) | \(O(R^{-2})\) / \(O(R^{-1})\) | 更细的原 \(A\)、小 \(J<1\) 全次数生成函数 |
| 本批 QNC | \(S_2^2=o(\log R)\) | \(R^{-2+o(1)}\) / \(R^{-5/2+o(1)}\) | 次数加权源界、强端密度比较和 QNB 负矩 |

原 QP 提交为0448e0c6327f240855879ed7fb41f534425bc933；三者的原证明与角色分别保留。QNC没有证明一般 \(A e^{C\operatorname{Tr}K^2}\) 定理，不能把这里的空间乘积 \(s_*a\) 当成任意有限图恒等式。

第98批 [RQS](../../../../output/continuation-raw-quotient-separation-2026-10-09.md)已经证明 raw 与完整 quotient 对同一源标签的定量信息分离。本批只采用 QNC 精确冻结稿的结论，不把后续更宽剂量的 raw 分离推论提前计入其独审。真实 FK 附着、原 native 正信息、正非 Gaussian 幅度及原题全实 mesh／固定纯幂／唯一场和全部矩／OS及完整共形要求仍待证明。

## 6. 来源与持续性

[四原串](../../../strong-weak-quotient-intake/frozen-manuscripts.json)、[逐件来源和阅读范围](../../../strong-weak-quotient-intake/source-identities.json)、[审计](../../../strong-weak-quotient-source-audit.md)及[清单](../../../strong-weak-quotient-manifest.json)保留完整来源与实际角色。新独审来自未参与该推导的 native_query_intake；作者此前的 QNB／QAB 审查不为本稿增票。

[第98批实际回执](../../../publication-batch98.json)只记录已经成功的提交及11件全文核验。本批在最新实际 main 和完整真实树上接续，只新增本 unit 文件及三处纯索引插入，保留全部同期作者和其他 unit 内容；本批成功后的实际回执另行生成。
