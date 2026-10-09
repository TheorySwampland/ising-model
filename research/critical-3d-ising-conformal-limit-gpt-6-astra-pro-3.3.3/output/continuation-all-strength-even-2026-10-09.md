# AH/AE 接续：全部有限强度的中心化 Hessian 与实际偶后验二次响应

2026-10-09 UTC；unit 始终为 **Ising 3.3.3**。AH/AE 的完整正文、完整非作者审稿及两个限定来源接入均已实际接收。本文固定采用结果与边界；远端提交是否成功，须以条件更新和全部不可变全文读回后的实际回执判断，不能由采用准备推定。

本批围绕同一个实际完整 bulk Gaussian 观测接续两个相接接口：[AH](../work/all-strength-raw-hessian-via-innovations.md)通过真实创新扩散去掉旧 \(t<1\) 门槛；[AE](../work/all-strength-even-quadratic-prediction.md)保留原始偶后验的二次项，并把它转成实际最佳线性预测的中心化平方。当前远端第106批的 [IFP](../work/innovation-flow-poincare-and-centered-source-variance.md) 与 AH 在前一个数学合同上实质重合，完整常数也相同，故并列承认证明和各自已有审稿，不算两项不同的数学推进。两步都在原指定 SQ 且 \(\delta_R\to0\) 的条件分支上给出全部有限强度的上确界控制。这个分支的存在、正 Binder 幅度、一般 WA0 和原始共形极限均未因此证明。

## 1. 固定原模型、原源与原观测

[原始题面](../input/problem.md)仍要求实际三维临界自由最近邻零场 Ising、固定非零纯幂归一化、全部实 mesh 的唯一非零温和随机场、全部 Schwartz 混合矩、同一最终场的非高斯性、OS/欧氏/聚类、分离点光滑及完整 Möbius/SCT 协变。原题仍 OPEN。

在每个固定实 \(R\ge1\)，完整源及其响应是
\[
w_R(x)=e^{-|x|^2/(2R^2)},\quad X=\sum_xw_R(x)\sigma_x,\quad
W=\sum_xw_R(x),\quad V=EX^2,\quad
F_x=EX\sigma_x,\quad\lambda=F_0.
\]
取 \(\nu_x=w_R(x)/\lambda\)、\(S_x=\sqrt{\nu_x}\sigma_x\)、
\(u_x=\sqrt{\lambda w_R(x)}\)。原完整记录为
\[
Z_t=\sqrt t\,S+N,\qquad 0\le t<\infty.
\]
\(N\) 是原独立标准Gaussian噪声坐标族，不是 \(\ell^2\) 随机向量；各线性级数用实际 \(L^2\) 极限定义。

WS原卷积给 \(w_R\lambda\le F\le\lambda\)，故
\[
0\preceq K=D_{\sqrt\nu}G D_{\sqrt\nu}\preceq I,\quad
Ku\le u,\quad V=\langle u,Ku\rangle,\quad
1\le L_R=\lambda W/V\le L_*<\infty.
\tag{1}
\]
这些归一化在全部实 \(R\ge1\) 有效。它们不把后续原 SQ 上的收敛推广成全部实 mesh 收敛。

记实际后验量
\[
\mu_t=E[X\mid Z_t],\quad P_t=E\mu_t^2,\quad
H_t=\operatorname{Var}(X\mid Z_t)-V,\quad
Q_t=E[X^2\mid Z_t]-V.
\]
始终有
\[
EH_t=-P_t,\qquad Q_t=(\mu_t^2-P_t)+(H_t+P_t).
\tag{2}
\]
本批保留 (2) 中的两项；中心化 Hessian 消失不意味着原始偶后验消失。

## 2. AH：真实创新扩散的端点 Poincaré 估计

AH先在真实有限自由Ising与有限观测copy列表上证明。允许同一物理点的独立噪声副本，仍有
\[
\|S\|^2=\sum_i\nu_i
\]
为确定常数。令 \(A=E_0SS^\top\)、\(\rho=\|A\|_{\rm op}\)，观测过程为 \(Y_t=tS+W_t\)。端点充分性与恒定的信号模长使条件drift精确为
\[
m(y)=\nabla\log E_0e^{y\cdot S}.
\]
在真正观测过滤中，
\[
dY_t=m(Y_t)\,dt+d\widehat W_t,\quad Y_0=0.
\tag{3}
\]
这使用原Bayes/innovation恒等式，不换成参考密度平均。

DSS的任意实外场逐项 covariance ceiling 经 \(|v|\) 给
\(0\preceq Dm\preceq\rho I\)；没有宣称更强且一般不成立的
\(Dm\preceq A\)。有限维flow的Jacobian范数≤\(e^{\rho t}\)，其生成元
\(\tfrac12\Delta+m\cdot\nabla\) 的平方product rule系数为一。对应从确定点出发的端点不等式是
\[
\operatorname{Var}f(Z_t)
 \le \mathcal P(t,\rho)E|\nabla f(Z_t)|^2,\qquad
\mathcal P(t,\rho)=\int_0^1e^{2\rho tu}\,du
 =\frac{e^{2\rho t}-1}{2\rho t}.
\tag{4}
\]
\(\rho t=0\) 按连续值1解释；每个有限强度常数有限，包括旧curvature门槛及其以上。它的指数增长没有被删除。

全局spin flip使 \(H\) 偶、其一阶导数奇且均值零。将 (4) 用两次并保持两个原源槽，
\[
\operatorname{Var}H_I
 \le t^2\mathcal P(t,\rho_I)^2
 E\sum_{i,j\in I}|\kappa_4(X,X,S_i,S_j\mid Z_{t,I})|^2.
\tag{5}
\]
无后验四累积量符号假设。

## 3. 原完整 bulk、真实大强度尾与限序

AH使用既有RH source-slot收缩及其显式缺失源尾，先固定 \(R,t\) 完成观察窗口。PFT的强
\(L^2(\Omega;\ell^2)\) tensor极限识别实际完整张量；没有把仅下半连续误当等号，也没有在无限外场上直接套DSS。得到
\[
\Phi_R(t):=\frac{\operatorname{Var}H_t}{V^2}
 \le\frac32 L_R(e^{2t}-1)^2\mathcal Q^{\rm all}_{4,R}(t).
\tag{6}
\]
这是 \(E|(H_t+P_t)/V|^2\)，不包括非零的均值平方 \(P_t^2/V^2\)。

对于完整bulk，原观测提供可测的实际线性估计
\(t^{-1/2}u\cdot Z_t\)，噪声误差方差为 \(\lambda W/t\)。
DSS对非负源还给 \(0\le v_t=\operatorname{Var}(X\mid Z_t)\le V\)，所以
\[
\Phi_R(t)\le E v_t/V\le L_R/t.
\tag{7}
\]
(7)只用于完整bulk。任意不完整窗口缺少这里的源重构，不能继承这个尾界。

PAT已付同一原SQ上的
\(\epsilon_R(T)=\sup_{0\le t\le T}\mathcal Q^{\rm all}_{4,R}(t)\to0\)，每次 \(T<\infty\) 固定。AH由
\[
\sup_{0\le t<\infty}\Phi_R(t)
 \le L_R\max\left\{\frac32(e^{2T}-1)^2\epsilon_R(T),\,T^{-1}\right\}
\tag{8}
\]
先取同分支 \(R\to\infty\)，再取 \(T\to\infty\)，证明
\[
h_R:=\sup_{t<\infty}E|(H_t+P_t)/V|^2\longrightarrow0.
\tag{9}
\]
它是 \(\sup_t E\)，不是 \(E\sup_t\)；没有定义无穷强度的新实验或推出一个 \(\delta_R\) 的代数速率。

## 4. AE：把平方误差真正付到 \(L^2\)

原最佳线性预测为
\[
d=Ku,\quad b_t=(I+tK)^{-1}d,\quad
\mathcal L_t=\sqrt t\,b_t\cdot Z_t,\quad
p_t=E\mathcal L_t^2=t\langle d,(I+tK)^{-1}d\rangle.
\tag{10}
\]
原Hilbert投影给 \(0\le p_t\le P_t\le V\)。UT5早已证明相同完整bulk/源/分支下
\[
n_R:=\sup_{t<\infty}E|\mu_t-\mathcal L_t|^2/V\longrightarrow0.
\tag{11}
\]
(11)完整归属于旧UT，AE没有把它重新列为新成果。

新增支付点是 \(\mathcal L_t\) 的全有限强度高矩。DSS的signed-direction估计与独立原噪声给它的subGaussian方差代理
\[
(t^2+t)\|b_t\|^2\le\|u\|^2=\lambda W\le L_*V.
\tag{12}
\]
这是对 \(0\le k\le1\) 的谱乘子
\(t(t+1)k^2/(1+tk)^2\le1\)，不需要 \(K^{-1}\)，也没有假定最佳预测的物理系数全为非负。

\(\mu_t\) 经Jensen继承原 \(X\) 的subGaussian矩。因此二者之和的六阶矩统一为 \(O(V^3)\)。设 \(e=\mu_t-\mathcal L_t\)，Cauchy–Schwarz真正支付
\[
E|\mu_t^2-\mathcal L_t^2|^2
 \le (Ee^2)^{1/2}
    \{E(|\mu_t|+|\mathcal L_t|)^6\}^{1/2}
 \le C V^2\sqrt{n_R}.
\]
中心化是 \(L^2\) 收缩，再用 (2)、(9) 得
\[
a_R:=\sup_{t<\infty}
 E|Q_t-(\mathcal L_t^2-p_t)|^2/V^2
 \le2h_R+C\sqrt{n_R}\longrightarrow0.
\tag{13}
\]
(13)修补的是从线性误差到平方的实际 \(L^2\) 界，保留通常非零的中心化平方。

## 5. 实际原始偶后验的能量校准

AE进一步证明 \(\sup_t|\kappa_4(\mathcal L_t)|/V^2\to0\)。在每个固定 \(0\le t\le T\)，使用明确归属PAT的有限次数resolvent多项式机制；由 \(Ku\le u\) 取得近似物理源的 \(B_{n,T}w_R\) 包络。原零场全标号Lebowitz符号给
\[
|\kappa_4(\mathcal L_t^{(n)})|
 \le2B_{n,T}^4\delta_RV^2.
\]
保留同一个原概率空间的噪声系数，高矩及谱范数误差支付近似差；先 \(R\)，后 \(n\)，不从中虚构 \(n(R)\) 速率。

大强度使用原最佳线性预测的MMSE
\[
E|X-\mathcal L_t|^2=V-p_t\le\lambda W/t
\]
及统一六阶矩，得
\[
\sup_{t>T}|\kappa_4(\mathcal L_t)|/V^2
 \le2\delta_R+C(T^{-1/2}+T^{-1}).
\]
最后 \(T\to\infty\)。因
\(\operatorname{Var}(\mathcal L_t^2)=2p_t^2+\kappa_4(\mathcal L_t)\)，(13)给
\[
\sup_{t<\infty}
 \left|EQ_t^2/V^2-2(p_t/V)^2\right|\longrightarrow0.
\tag{14}
\]

(14)是实际原偶后验能量的二次校准，不声称完整输出变成独立Gaussian。
固定每个 \(R\) 后强观测极限为 \(p_t/V\to1\)、
\(H_t\to-V\) 及 \(EQ_t^2/V^2\to2-2\delta_R\)；它们与中心化误差消失一致。
这里的强度极限固定 \(R\)，不能将它与scale极限互换后抹去原响应。

## 6. 到真实 allocation quotient 的合法投影

两个独立原replica的完整坐标记录
\((|Z_x|,|Z'_x|,\operatorname{sgn}Z_x\operatorname{sgn}Z'_x)_x\)
及其source-independent garbling保持PAI给出的allocation-only核。只有在这个真实源插入Markov性质下，条件期望收缩才把 (13) 变成
\[
E[m-1\mid\mathcal O_t]
 \simeq E[(\mathcal L_t^2-p_t)/V\mid\mathcal O_t].
\tag{15}
\]
原完整magnitudes、隐藏共同方向和条件二次交叉项仍在；不能以独立bit多项式替代 (15) 的右侧。旧UT还给odd乘积的相应原投影，归属旧结果。

(15)没有支付右侧投影本身的小量、额外binary-time幂次或一般WA0空间系数。固定profile的BS受限结论保留原来较强的精确预算，本批不重命名为新定理。原native current history的强度上限、换权或无权费用也未从这个posterior接口自动获得。

## 7. 并发成果的具体重合与新增范围

[第106/107批完整限定接入](../input/all-strength-even-continuation/own106-107-intake/intake.md)固定于实际 head 9d7a97e419f894315d7f5bdb63cc441cda47dfc8、真实 tree 9658c00a29cbe8fb988defb3e9c86efb1c2a1e2e。head 标题已是第108批，但接入只读指定的第106/107批，不由标题采纳第108批数学正文。

IFP 的 Euler/product-Gaussian 推导与 AH 的可微流/semigroup 推导给出完全相同的 (4)，以及
\[
6t^2\mathcal P(t,1)^2L_R\mathcal Q_4
=\tfrac32 L_R(e^{2t}-1)^2\mathcal Q_4.
\]
两者还用相同的完整 bulk 估计器支付 \(L_R/t\) 尾，并按同一 SQ 限序得到中心化 Hessian 消失。发表时间、编号或当前代理身份都不赋予数学优先权；本批不作复制或先后判断。AE 冻结前仅引用 AH 的历史原串保持不变，新采用文字同时指明 IFP 的同等合同。

第106批另有 [WTC](../work/source-tail-posterior-tensors-in-partial-windows.md) 及其完整审稿。它在**同一个实际部分观察记录**内分解目标源，给
\[
\sqrt{\mathcal Q_w(t;I)}
\le\sqrt{864}\left[
\sqrt{\frac{\lambda\sum_{i\in I}w_i}{V(t+1/2)}}+
\sqrt{r_R(I)}\right],\qquad
r_R(I)=\operatorname{Var}(X_{w1_{I^c}})/V.
\]
因此原 SQ、\(\delta_R\to0\) 下，遗漏源方差 \(r_R(I)\to0\) 的确定窗口全类具有全强度绝对 tensor 消失。这个部分窗口增量与完整 bulk 的同结论不同；自然 microscopic plane、hard/native pins、观察值决定的窗口均不在其范围内。把它继续接到 AE 的平方/能量合同仍需支付实际源尾与二次误差，本文没有省略这些步骤后声称已经完成。

第107批 [SOC](../work/spin-operator-ceiling-for-direct-allocation-certificates.md) 则限制指定 direct-allocation 的线性证书：\(L_a\le A_a\le s_*\rho_a\)，在其两个实际 PS 域内给 \(O(R^{-1})\) 上界。完整 nonlinear odd 后验能量的方向相反，不能把线性证书上界变成原 deficit 上界。direct 的 \(e=b(r)\) 与 physical quotient 的 \(e=b(r)^2\) 及观察坐标都不同；SOC 不消除 (15) 的条件二次投影。SOC 既有审稿的冻结前实质概要接触已披露，本接入不改称盲审。

## 8. 来源、量词与实际完整接收

AH作者transport_review，完整非作者审者foundation_audit。AE作者foundation_audit，其独立来源准备由new_unit_intake在候选阅读前完成，随后审查完整新稿。root对两稿仅给研究方向及既有来源定位，并完整接收正文；root不为这两稿增加独审票。上游RH/PAT/PFT/UT/WS/RG/PAI、DSS和Lebowitz机制各按实际来源保留。

own102的[固定PAT接入](../input/all-strength-even-continuation/own102-intake/intake.md)同步归档，保留canonical/raw的两行导航精确逆映射、所有强度/窗口/源近似限序及原审稿身份。root完整阅读接入167 LF，没有借其代理原primary读取范围为自身加票。AE作者和独审者另完整只读了own104 EGC和own105 PQC主审，作为各自有界重合核对；root通过AE及其完整审稿接受这些明确的来源合同，不宣称自身本批全读EGC/PQC主审。

root实际完整接收 AH257+审稿189、AE273+审稿112，共831 LF；另完整接收PAT接入167及第106/107批接入123，共290 LF，合1121 LF。后一个接入者实际全文读六数学主审904 LF及两报告/审计420 LF，另选读AH228 LF；这份代理来源深度不加进root的1121 LF，也不转成新的IFP/WTC/SOC独审票。其12个raw对象的完整身份验证与六份canonical的两行导航精确逆映射保留；六份作者/审者元数据仅身份解析，不冒称语义全文读取。

原SQ列表及每份定理真正的固定family保持不变。all-real的 (1)、(4)、固定半径的矩与MMSE界，不等于all-real的缺陷塌缩或标度极限。任何改善仍须回到正幅度、固定纯幂归一化、全部实mesh唯一场、全部矩与完整共形协变。

本批来源原串、作者冻结时的待审文字、独立审稿与准备时点保持原字节。执行只作解析证明及metadata身份/导航/tree/full-body核验，收到的helper未运行；数学程序与外部对人消息为0。历史source内部的旧checker记录原样保留，不追改成未执行。

## 9. 冻结身份、完整审稿与条件发表

| 完整冻结包 | 实际文件数 | freeze SHA256 |
|---|---:|---|
| AH 作者 | 20 | e5bcad8ddbe899c9eb078cb591f07698d5cf11e93806249d30e334a11fca42ca |
| AH 完整独审 | 44 | 4d6bed45253905ca0dcec0fdd63fa895ef3718b47673a7df0e65477b2f0437fb |
| AE 作者 | 29 | 36c05a2ab0a3fa3b2f12f6e198460c3b0380e094e707735e1bbc1e2cbc3320d5 |
| AE 完整独审 | 56 | f61ea7a55ba6d0c19951b3d2fcffc040fc27aaa49549fa15589ddbd6a8afab44 |
| own102 PAT 接入 | 19 | 67018e88641ddc0d8277e328b0ac6976487f67136173e65a3a1face07c177138 |
| own106/107 接入 | 38 | a6c3b94c79676897a56f31c37b4ba1f5d67e387ad129909104f8945da1607941 |

共六个冻结包206件，另四份规范主审原字节采用。AH完整独审覆盖AH1–20及prose，AE完整独审覆盖AE1–27及prose，两者均PASS、零必改；这是两份新稿各自的一次完整非作者审查，不增加其祖先或IFP对应合同的票数。完整bytes/LF/CR/SHA256/Git blob与实际角色见[来源审计](../input/all-strength-even-source-audit.md)及[来源清单](../input/all-strength-even-source-manifest.json)。

前一UG/DG批实际成功commit为72b4c8a58579a906c0d7754eeac8136ab4c411ff，其159件完整不可变正文读回均已完成，[实际回执](../input/all-strength-even-continuation/unguarded-geometry-publication-receipt.json)原样归档。本批只在本unit新增档案与规范正文，三个导航以实际当前远端为底作可逆纯插入，所有其他unit和未声明路径保持。源接入时同unit后台至少已发布至第108批，不能假定已停止；后续parent刷新不自动增加未读数学正文的采用范围。

本批计划219个路径：216个新增、三个导航纯插入。实际成功回执只在非强制、expected-parent条件更新和全部不可变全文读回之后另行生成；本文不预报成功。原始问题继续OPEN。

