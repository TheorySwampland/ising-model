# 第93批：增长观测、实际商记录与多平面微观预测

Unit **Ising 3.3.3**。2026-10-08 UTC。本批继续实际三维临界最近邻自由态的原始问题。四份新主稿均有一项完整非作者审查，结论按各自假设采用；原始非高斯共形标度极限联合命题仍然开放。

## 1. 本批解决了哪些具体问题

| 结果 | 本批支付的结论 | 必须保留的范围 |
|---|---|---|
| [NDT：总自然强度与增长平面实验](../work/total-natural-dose-and-growing-plane-comparison.md) | 把有限平面族的比较常数整理为总强度预算，定量延拓到随缺陷缓慢增长的真实观测实验，同时保留原源恢复和原／删除输出的全变差比较 | 同一既有 SQ；增长实验以正缺陷趋零为条件；总观测强度确实增长 |
| [PAI：物理平面的 allocation 商记录](../work/physical-plane-allocation-coarsening.md) | 从两个真实单自旋场记录构造仅依赖原 allocation 的条件乘积核，证明原源插入恒等式及完整可加信息上界 | 保持同一原始源和位置元数据；可加界不等于完整后验界 |
| [QPI：固定次数信息](../work/fixed-degree-physical-allocation-information.md) | 控制指定局部后验的所有固定次数多线性多项式，支付跨坐标依赖、次数混合及完整平面闭包 | 连续商记录只限指定多项式空间；sign-only 记录为相应 Walsh 空间；次数固定 |
| [MPC：分离多平面的微观线性连续性](../work/separated-microscopic-plane-linear-continuity.md) | 从所有格点平面自旋的完整线性闭包，得到实际连续矩阵纤维最优值；固定有限个分离平面有一致线性残差 | 平面数固定、宏观高度有界且彼此分离；不扩大为非线性条件预测 |

对应完整审查：[NDT](../work/review-total-natural-dose-and-growing-plane-comparison.md)、[PAI](../work/review-physical-plane-allocation-coarsening.md)、[QPI](../work/review-fixed-degree-physical-allocation-information.md)、[MPC](../work/review-separated-microscopic-plane-linear-continuity.md)。四项审查均为 retained_profile_continuation 在各稿真实冻结后独立重构，零必修修改；这是同一名审查者的四项不同稿件审查，不是四位审查者。Root 对 NDT 有冻结前作者侧范围检查，不能充当其独审；其余新推导的作者及所有旧依赖角色见[采用审计](../input/total-dose-and-quotient-source-audit.md)。

## 2. 同一原 Gaussian 源上的增长实验

始终使用
\[
w_R(x)=e^{-|x|^2/(2R^2)},\quad
X_R=\sum_xw_R(x)\sigma_x,\quad V_R=EX_R^2,\quad
\lambda_R=\sum_xw_R(x)G(0,x),\quad
\delta_R=-\kappa_4(X_R)/(2V_R^2).
\]
既有 SQ 给出 \(V_R\asymp R^3\lambda_R\)、\(cR^{3/2}\le\lambda_R\le CR^2\)，完整 Gaussian 平面归一化为 \(\Lambda_R\asymp\lambda_R/R\)。这些输入保持原有来源，完整平面校准归于 PC6–9／RLS，不能只归于首先处理紧支撑剖面的 QT30。

NDT 将 \(|s|\le KR\) 内任意有限高度概率混合记作 \(\pi\)，不限制其支撑数。位置费用全部显式进入
\[
d_K=e^{2(K+1)^2}\delta_R.
\]
原完整线性残差 \(H_\pi\)、原真实 MMSE \(A_\pi\) 与原完整 pair-source-plus-vacuum 电流占据 Laplace 量 \(L_\pi\) 满足既有恒等式
\[
H_\pi-L_\pi=(H_\pi-A_\pi)
 +E_{\mathcal Q_R}\!\left[e^{-tm_\pi(C)}
     \chi^2(P_{C,t}^\pi\Vert P_{0,t}^\pi)\right]\ge0.
\]
新证明给
\[
0\le H_\pi(t)-L_\pi(t)
 \le Ct^2\min(1,d_K)^{1/68}\qquad(0\le t\le t_0),
\]
其中常数不依赖平面个数、重复表示或高度混合的支撑数。证明保留真删除域、原电流平方损失与带阻尼的输出密度；没有以原几何替换 native 几何，也没有假设两个非交换算子具有共同谱。

对大强度，NDT 自行证明角变量多项式近似及其系数费用，随后显式截断真实电流占据量以得到全变差界。零强度、零／大缺陷、小强度和整数截断分别处理，结果不是由定性定理任取对角线得出。

在任何假设的同 SQ 正缺陷趋零分支，取
\[
J_R=\log\log(e^e/\delta_R),\qquad
M_R=\lfloor\sqrt{J_R}\rfloor,\qquad K_R=\sqrt{J_R}.
\]
保持每份观测自然强度 \(\alpha>0\) 固定，按原完整一维 Gaussian 分布独立抽取 \(M_R\) 个平面，保留全部有序位置与复制噪声。NDT 给出的定量预算同时保证原 RLS 估计器归一化均方误差趋零，以及同一 \(\mathcal Q_R\) 几何下原记录与真删除记录的联合全变差趋零。均方恢复来自已经证明的 RLS 原律估计，不能用全变差接近直接搬运无界风险。总自然强度是 \(\alpha M_R\)，并非常数；这也没有证明某个固定硬平面能恢复整个源。

## 3. 从物理记录到原 allocation：可保留什么信息

取两个独立原自旋场 \(\sigma,\tau\)，同一位置表上的两个物理 Gaussian 记录 \(Y,Y'\)，令 \(q=\sigma\tau\)。PAI 的逐坐标实际商记录为
\[
Z_\ell=(|Y_\ell|,|Y'_\ell|,
             \operatorname{sgn}Y_\ell\operatorname{sgn}Y'_\ell).
\]
局部同时翻转两副自旋与两份输出保持 \(Z_\ell\) 不变，所以在给定整个 \(q\) 后，各复制坐标确实形成条件独立的二态核；物理站点重合也包括在内。因此对原源
\[
d=E(XX'/V\mid q),\qquad m=E(X^2/V\mid q)
\]
有 \(E(XX'/V\mid Z)=E(d\mid Z)\)、\(E(X^2/V\mid Z)=E(m\mid Z)\)。只知道原始输出存在一个给定 \(q\) 的条件分布，不能推出这些带源插入的恒等式。

局部最优后验
\[
T_\ell=\tanh(\sqrt{r_\ell}Y_\ell)
       \tanh(\sqrt{r_\ell}Y'_\ell),\qquad
e_\ell=ET_\ell^2\le r_\ell^2
\]
给出可加空间的精确 Gram 表达式。PAI 控制的是所有平方可积单坐标函数之和的闭包，不只某个手选估计器。在 \(r_{j,u}=\alpha_j\zeta_R(u)/\Lambda_R\)、\(\max_j\alpha_j/\Lambda_R\le1/\sqrt2\) 时，其奇源投影能量满足
\[
J_{\rm add}\le CR^{-2}\sum_j\alpha_j^2.
\]
偶源 \(m-1\) 在此可加空间上的投影恰为零。这解释了为什么原单场的 RLS 恢复不能未经证明地移植到 allocation 观测。

QPI 继续支付跨坐标探针。写 \(U_\ell=T_\ell/\sqrt{e_\ell}\)，令 \(\mathcal P_k\) 为这些 \(U\) 的次数至多 \(k\) 的多线性多项式闭包；每个复制坐标在单项式中至多出现一次，系数可依赖独立位置元数据。定义 \(S_2=\sum_j\alpha_j^2\)。对每个固定 \(p\)，
\[
\begin{aligned}
\|\operatorname{Proj}_{\mathcal P_{2p+1}}d_R\|_2^2
 &\le C_pR^{-2}(1+S_2)^{(p+1)^2},\\
\|\operatorname{Proj}_{\mathcal P_{2p}}(m_R-1)\|_2^2
 &\le C_pR^{-2}(1+S_2)^{p(p+1)}\quad(p\ge1).
\end{aligned}
\]
证明的关键是最高条件噪声次数不能被低次数项抵消，并用 Hilbert–Schmidt 预算处理 Gaussian 比较的内部收缩及原源路径／环配对。没有把原实际 \(q\) 当独立比特，也没有引入观测维数费用。QT3 的四次方在二维平面上可和，提供 \(B_e\le CS_2^2\)；完整平面先在固定 \(R\) 取闭包，之后才沿 SQ 取极限。

PAI 保留的对角四阶核给 \(\delta_R\ge cR^{-9}\)，故 NDT 的平面数为 \(O(\sqrt{\log\log(3+R)})\)。于是该增长实验中，每个固定次数的上述奇／偶信息均趋零。连续商记录中任意低坐标函数、依赖输出幅度的系数和完整后验都不由此受控；对于只保留符号乘积的二元记录，上述空间才等于对应次数的全部 Walsh 空间。不能让次数随窗口增长而忽略 \(C_p\)。

## 4. 固定分离多平面的完整微观线性最优值

MPC 在同一实际 SQ、沿 NKO 选定核 \(\kappa\) 后，取固定 \(M\) 个高度 \(h_{j,R}/R\to s_j\)，宏观高度有界且相互距离至少一个正数。源可以是固定实 Schwartz 函数，所有微观平面自旋的线性系数都允许参与最佳预测。

令 \(F(q,p)\) 为已经建立的实际连续谱密度，\(e_j(q)=e^{-iqs_j}\)，并置
\[
A_{jk}(p)=\int\overline{e_j(q)}e_k(q)F(q,p)\,dq,\qquad
b_j(p)=\int\overline{e_j(q)}\,\widehat\varphi(q,p)F(q,p)\,dq,
\quad J_\kappa(\varphi)=\int b^*A^\dagger b\,dp.
\]
原源方差、完整微观线性投影能量和残差，除以原 \(R^3\lambda_R\)，分别收敛到 \(v_\varphi,J_\kappa(\varphi),v_\varphi-J_\kappa(\varphi)\)。只有在 \(v_\varphi>0\) 时才进一步按源方差归一化。

HPC 已支付单平面微观连续性、真正的平面边缘谱收敛以及较早的单平面一致定性残差；MPC 明确使用这些输入。新步骤是联合平面矩阵与完整系数闭包：以真实平面边缘的总质量控制无权法向谱尾，处理变化的复相位；截断的是源，分母保留完整平面矩阵；小谱质量纤维用源能量控制，避免宣称任意伪逆连续。结合既有 FPG，可得完整原 Gaussian 源对固定分离多平面的最终一致双边线性残差。

这里不包括平面间距塌缩、平面数增长、随机源或完整非线性条件均值。连续 FPG 允许重合，与本次 MPC 微观传递的分离条件必须分别保留。

## 5. 同行进展改变了哪一处研究判断

本批保存 [peer332 六件完整证明／审稿的有界接入](../input/peer332-plane-form-occupation-rigidity-intake/plane-form-occupation-and-mass-rigidity-intake.md)。review_native_initial_cost 实际全文读完 TDC、OCL、SMR 及各自完整审查共 1,612 LF；root 全文读接入报告与元数据、核对七个实际路径／版本和完整正文身份，未将其阅读范围记到自己名下。

TDC 与 OCL 对每个实际 NKO/PFI 协方差核，无需 \(\delta_R\to0\)，已经建立真实平面 Dirichlet 形式与一份先于全部剖面选择的共同占据概率律。“共同”是同一核的所有有界非负剖面共享一份律，未证明不同核具有同一律。与原电流极限的识别仍需要同 SQ 缺陷趋零条件。这项加强表明，仅以平面形式或联合 Laplace 相容性失败寻找矛盾的路线，现已没有该未付前提。

SMR 将 RFG 比较族中的质量方差机制推广到实际 Stieltjes 核族，并结合 HPS 识别分离源的真实微观条件能量差；单点反射能量减完整线性预测为零，当且仅当谱测度是单质量 Coulomb／Yukawa 族。它没有排除原 Ising 的该族，也没有给所有非单质量核一个共同正差。这个差与完整 Gaussian 源的方差减平面线性能量 \(p_0\) 不同，不能相互替换。

本批整理时 main 从第92批提交后又前进七次，完整树差异为其他 unit 的 78 个叶子、本 unit 零变动、零删除。该刷新只用于保持远端内容和定位后续研究，没有把新提交说明升级为全文数学审查。当前团队另行核读的新弱观测层级和 FK 接触工作，均不追溯加入这些已冻结证明的前提。

## 6. 原始目标与下一条可验证义务

[完整题面](../input/problem.md)仍要求同一个固定纯幂指数 \(1/2<\Delta_\sigma<1\) 与固定常数 \(c>0\)、全部实数网格趋零、完整 \(\mathcal S'\) 分布律与所有 Schwartz 混合矩、非高斯性、指定全部 OS 性质、分离点光滑相关核以及完整 Möbius／SCT 协变。本批的同 SQ 观测结果和协方差层面谱定理没有完成这项联合命题，也没有严格否定它。

后续工作聚焦两个尚未支付、能直接影响原幅度的量：实际弱观测在正时间的偶源后验方差预算，以及原 FK／current 几何的同尺度正信息。已知初始 Hessian 界、确定性小方向外场界、有限图反例和固定次数界都应各守其范围。若采用 FK 质量偏置路线，必须付其自身的逃逸／附着预算；完整 sourced-plus-vacuum current 的空间包含尾不自动给出该 FK 法则。

[来源与采用审计](../input/total-dose-and-quotient-source-audit.md)、[精确清单](../input/total-dose-and-quotient-manifest.json)保留全部20个原冻结对象、八份逐字可逆采用文本和阅读／角色边界。[第92批实际发布回执](../input/publication-batch92.json)记录已发生的提交与全量复读。本报告写于本批发布之前；本批实际提交、条件更新及逐文件复读结果由随后真实发生的发布回执记录，不预写成功。
